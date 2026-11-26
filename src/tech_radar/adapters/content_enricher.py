"""Stage 2.5 deep content enricher (GitHub README, HF Model Card, Article Lead)."""

from __future__ import annotations

import html
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from bs4 import BeautifulSoup

from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.models import CanonicalEntity, EntityType
from tech_radar.storage.sqlite_store import SqliteStore

_WS_RE = re.compile(r"\s+")
_YAML_FM_RE = re.compile(r"^---\s*\n.*?\n---\s*(?:\n|$)", re.S)
_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
_CODE_FENCE_RE = re.compile(r"```.*?```", re.S)
_MD_BADGE_LINK_RE = re.compile(r"\[\s*!\[[^\]]*\]\([^)]*\)\s*\]\([^)]*\)")
_MD_REF_IMG_RE = re.compile(r"!\[[^\]]*\]\[[^\]]*\]")
_MD_IMG_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_MD_EMPTY_REF_LINK_RE = re.compile(r"\[\s*\]\[[^\]]*\]")
_MD_EMPTY_LINK_RE = re.compile(r"\[\s*\]\([^)]*\)")
_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
_MD_REF_LINK_RE = re.compile(r"\[([^\]]+)\]\[[^\]]*\]")
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_URL_ONLY_RE = re.compile(r"^https?://\S+$", re.I)
_LANG_SWITCHER_RE = re.compile(
    r"(?:English|简体中文|繁體中文|中文|日本語|한국어|Français|Español|Deutsch|Русский)"
    r".*\|.*(?:English|简体中文|繁體中文|中文|日本語|한국어|Français|Español|Deutsch|Русский)",
    re.I,
)

_SKIP_HEADING_RE = re.compile(
    r"^(?:table of contents|toc|install(?:ation)?|setup|getting started|quick\s*start|"
    r"license|citation|bibtex|acknowledg(?:e)?ments?|star history|contributors|sponsors?|"
    r"backed by|partners|community|changelog|download|news|updates|pricing|"
    r"contributing|faq|references|contact)\b",
    re.I,
)
_PRIORITY_HEADING_RE = re.compile(
    r"(?:overview|features|highlights|why|architecture|capabilities|key|about|what is|"
    r"introduction|summary|特性|核心|特点|亮点|简介|架构)",
    re.I,
)

_RSS_BOILERPLATE_PATTERNS = (
    re.compile(r"The post .+? appeared first on .+?(?:\.|$)", re.I),
    re.compile(r"^Live Stream Date/Time:\s*[^.]*\.\s*", re.I),
    re.compile(r"^This article is brought to you by [^.]*\.\s*", re.I),
    re.compile(r"\s*Continue reading.*$", re.I),
    re.compile(r"\s*\[(?:\.{3}|…)\]\s*$"),
    re.compile(r"https?://\S+", re.I),
)

_LINE_NOISE_MARKERS = (
    "new issues and prs from new contributors",
    "please see contributing",
    "table of contents",
    "star history",
    "sponsor this project",
    "thank our sponsor",
    "thanks to our sponsor",
    "sponsored by",
    "residential proxy",
    "residential ip",
    "proxy network",
    "swiftproxy",
    "modelflare",
    "follow @",
    "leave a star",
    "give it a star",
    "if you find this useful",
    "quick start",
    "getting started",
    "npx ",
    "pip install",
    "brew install",
    "curl -",
    "docker run",
    "住宅代理",
    "住宅 ip",
    "住宅ip",
    "赞助",
    "充值",
    "包月",
    "立减",
    "折扣",
    "中文文档入口",
)

_STALE_CACHE_MARKERS = (
    "<a href",
    "<i>",
    "swiftproxy",
    "residential ip",
    "住宅 ip",
    "blists-more",
    "powered by blists",
    "about | demo",
    "website · gallery",
    "赞助",
    "[![",
    "![",
    "][",
    "美人鱼",
    "archive.ph",
    "中文文档入口",
    "proxy network",
    "| library:",
    "| tags:",
)


def trim_sentence(text: str, max_chars: int = 460) -> str:
    cleaned = _WS_RE.sub(" ", (text or "").strip())
    if len(cleaned) <= max_chars:
        return cleaned
    window = cleaned[:max_chars]
    best_end = -1
    for sep in ("。", "！", "？", "；", ". ", "! ", "? "):
        idx = window.rfind(sep)
        if idx >= max_chars // 2:
            end_pos = idx + len(sep.rstrip())
            if end_pos > best_end:
                best_end = end_pos
    if best_end > 0:
        return window[:best_end].strip()
    sp = window.rfind(" ")
    if sp >= max_chars // 2:
        return window[:sp].strip() + "..."
    return window.strip() + "..."


def clean_rss_boilerplate(text: str) -> str:
    cleaned = (text or "").strip()
    cleaned = _MD_BADGE_LINK_RE.sub("", cleaned)
    cleaned = _MD_REF_IMG_RE.sub("", cleaned)
    cleaned = _MD_IMG_RE.sub("", cleaned)
    cleaned = _MD_EMPTY_REF_LINK_RE.sub("", cleaned)
    cleaned = _MD_EMPTY_LINK_RE.sub("", cleaned)
    cleaned = _MD_LINK_RE.sub(r"\1", cleaned)
    cleaned = _MD_REF_LINK_RE.sub(r"\1", cleaned)
    cleaned = _HTML_TAG_RE.sub(" ", cleaned)
    cleaned = html.unescape(cleaned)
    for pat in _RSS_BOILERPLATE_PATTERNS:
        cleaned = pat.sub("", cleaned)
    return _WS_RE.sub(" ", cleaned).strip()


def _looks_stale_or_noisy(text: str, ent: CanonicalEntity) -> bool:
    low = (text or "").lower().strip()
    if low.startswith("tags:") or any(m in low for m in _STALE_CACHE_MARKERS):
        return True
    return bool(
        ent.entity_type == EntityType.DISCUSSION and ent.target_url and len(text.strip()) < 80
    )


def _is_informative_line(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    if _URL_ONLY_RE.match(s) or _LANG_SWITCHER_RE.search(s):
        return False
    if set(s) <= set("-=|_*:•· "):
        return False
    low = s.lower()
    if any(noise in low for noise in _LINE_NOISE_MARKERS):
        return False
    if (
        s.count("|") >= 3
        or s.count(" · ") >= 3
        or s.count("·") >= 5
        or s.count("•") >= 3
        or s.count(" / ") >= 4
    ):
        return False
    cjk_count = sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")
    if cjk_count >= 10:
        return True
    alpha_count = sum(1 for ch in s if ch.isalpha())
    return alpha_count >= 18 and len(s) >= 24


def extract_readme_context(markdown: str) -> tuple[str, str]:
    """Extract clean technical overview & features from GitHub/HF README markdown."""
    if not markdown or not markdown.strip():
        return "", ""
    text = markdown.replace("\r\n", "\n").lstrip("\ufeff")
    text = _YAML_FM_RE.sub("", text, count=1)
    text = _HTML_COMMENT_RE.sub(" ", text)
    text = _CODE_FENCE_RE.sub("\n", text)
    text = _MD_BADGE_LINK_RE.sub("", text)
    text = _MD_REF_IMG_RE.sub("", text)
    text = _MD_IMG_RE.sub("", text)
    text = _MD_EMPTY_REF_LINK_RE.sub("", text)
    text = _MD_EMPTY_LINK_RE.sub("", text)
    text = _MD_LINK_RE.sub(r"\1", text)
    text = _MD_REF_LINK_RE.sub(r"\1", text)
    text = _HTML_TAG_RE.sub(" ", text)
    text = html.unescape(text)

    sections: list[tuple[str, list[str]]] = []
    cur_heading = "_intro"
    cur_lines: list[str] = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line.startswith("#"):
            if cur_lines:
                sections.append((cur_heading, cur_lines))
            cur_heading = line.lstrip("#").strip()
            cur_lines = []
            continue
        cleaned_line = _WS_RE.sub(" ", re.sub(r"^(?:[-*+>]+|\d+\.)\s*", "", line)).strip()
        cleaned_line = cleaned_line.replace("**", "").strip()
        if _is_informative_line(cleaned_line):
            cur_lines.append(cleaned_line)
    if cur_lines:
        sections.append((cur_heading, cur_lines))

    intro_chunks: list[str] = []
    priority_chunks: list[str] = []
    other_chunks: list[str] = []

    for idx, (heading, lines) in enumerate(sections):
        if heading != "_intro" and _SKIP_HEADING_RE.search(heading):
            continue
        joined = " ".join(lines[:6])
        if heading == "_intro" or (idx == 0 and not intro_chunks):
            intro_chunks.append(joined)
        elif _PRIORITY_HEADING_RE.search(heading):
            priority_chunks.append(f"{heading}: {joined}")
        else:
            other_chunks.append(joined)

    ordered = intro_chunks + priority_chunks + other_chunks
    combined = _WS_RE.sub(" ", " ".join(ordered)).strip()
    if not combined:
        return "", ""
    deep_text = combined[:2200]
    core_src = " ".join(intro_chunks + priority_chunks) or combined
    core_excerpt = trim_sentence(core_src, 460)
    return deep_text, core_excerpt


def extract_article_context(html_text: str) -> tuple[str, str]:
    """Extract main readable article lead & technical paragraphs from HTML."""
    if not html_text or not html_text.strip():
        return "", ""
    soup = BeautifulSoup(html_text, "html.parser")

    meta_desc = ""
    for attrs in ({"name": "description"}, {"property": "og:description"}):
        tag = soup.find("meta", attrs=attrs)
        if tag and tag.get("content"):
            cand = clean_rss_boilerplate(str(tag["content"]))
            if len(cand) >= 40:
                meta_desc = cand
                break

    for bad in soup(
        ["script", "style", "noscript", "nav", "header", "footer", "aside", "form", "svg"]
    ):
        bad.decompose()

    root = soup.find("article") or soup.find("main") or soup.body or soup
    paragraphs: list[str] = []
    seen_prefixes: set[str] = set()
    noise_markers = (
        "cookie",
        "subscribe",
        "newsletter",
        "privacy policy",
        "all rights reserved",
        "powered by blists",
        "mailing list wiki",
        "confused about mailing lists",
    )

    for p in root.find_all("p"):
        txt = clean_rss_boilerplate(p.get_text(" ", strip=True))
        if len(txt) < 45 or txt.count("|") >= 3:
            continue
        low = txt.lower()
        if any(m in low for m in noise_markers):
            continue
        prefix = low[:45]
        if prefix in seen_prefixes:
            continue
        seen_prefixes.add(prefix)
        paragraphs.append(txt)
        if sum(len(x) for x in paragraphs) >= 2100:
            break

    if not paragraphs:
        pre = root.find("pre")
        if pre:
            lines = [
                clean_rss_boilerplate(ln)
                for ln in pre.get_text("\n").splitlines()
                if ln.strip()
                and not ln.lstrip().startswith(("Date:", "From:", "To:", "Subject:", "Cc:"))
            ]
            pre_txt = " ".join(ln for ln in lines if _is_informative_line(ln))
            if len(pre_txt) >= 45:
                paragraphs.append(pre_txt[:1600])

    if meta_desc:
        m_prefix = meta_desc.lower()[:45]
        if m_prefix not in seen_prefixes:
            paragraphs.insert(0, meta_desc)

    combined = _WS_RE.sub(" ", " ".join(paragraphs)).strip()
    if not combined:
        return "", ""
    return combined[:2000], trim_sentence(combined, 460)


@dataclass(frozen=True)
class DeepContextResult:
    deep_text_by_id: dict[str, str]
    core_excerpt_by_id: dict[str, str]
    fetched_count: int
    cached_count: int


def _extract_github_owner_repo(url_or_title: str) -> str | None:
    try:
        p = urllib.parse.urlparse(url_or_title.strip())
        if (p.hostname or "").lower() in {"github.com", "www.github.com"}:
            parts = [x for x in p.path.strip("/").split("/") if x]
            non_repo_roots = {"topics", "trending", "explore", "orgs"}
            if len(parts) >= 2 and parts[0].lower() not in non_repo_roots:
                return f"{parts[0]}/{parts[1].removesuffix('.git')}"
    except Exception:
        pass
    return None


def _combine_lead_and_readme(lead: str, readme_excerpt: str, max_chars: int = 420) -> str:
    clean_lead = lead.strip()
    clean_readme = readme_excerpt.strip()
    if len(clean_lead) < 18:
        return trim_sentence(clean_readme, max_chars) if clean_readme else clean_lead
    if not clean_readme:
        return trim_sentence(clean_lead, max_chars)
    if clean_lead.lower()[:32] in clean_readme.lower():
        return trim_sentence(clean_readme, max_chars)
    sep = "" if clean_lead[-1] in ".!?。！？" else ". "
    return trim_sentence(f"{clean_lead}{sep}{clean_readme}", max_chars)


def _humanize_hf_fallback(ent: CanonicalEntity, fallback_clean: str) -> str:
    """Turn dry Hugging Face metadata into readable prose when Model/Space Card lacks overview."""
    meta_prefixes = ("Task:", "SDK:", "Tags:", "Library:")
    if not fallback_clean.startswith(meta_prefixes):
        return fallback_clean
    kind = (
        "interactive AI Space application"
        if ent.entity_type == EntityType.SPACE
        else "open-weight AI model"
    )
    parts = [p.strip() for p in fallback_clean.split("|") if p.strip()]
    task = ""
    stack: list[str] = []
    tags: list[str] = []
    skip_tags = {"en", "safetensors", "not-for-all-audiences", "endpoints_compatible"}
    for p in parts:
        if p.startswith("Task:"):
            task = p.removeprefix("Task:").strip().replace("-", " ")
        elif p.startswith(("Library:", "SDK:")):
            stack.append(p.split(":", 1)[1].strip())
        elif p.startswith("Tags:"):
            raw_tags = [t.strip() for t in p.removeprefix("Tags:").split(",")]
            tags = [
                t.replace("-", " ")
                for t in raw_tags
                if t and ":" not in t and t.lower() not in skip_tags
            ][:4]
    clauses = [f"Trending Hugging Face {kind}"]
    if task:
        clauses.append(f"for {task}")
    if stack:
        clauses.append(f"built with {' / '.join(stack)}")
    if tags:
        clauses.append(f"covering {', '.join(tags)}")
    if len(clauses) == 1:
        return f"{clauses[0]} (see repository card on Hugging Face for architecture details)."
    return " ".join(clauses) + "."


class DeepContentEnricher:
    """Fetches and caches README / Model Card / Article body for top ranked candidates."""

    def __init__(self, fetcher: PublicFetchClient) -> None:
        self._fetcher = fetcher

    def _fetch_repo_readme(
        self, slug: str, deadline_monotonic: float
    ) -> tuple[str, str, str] | None:
        for branch in ("HEAD", "main", "master"):
            url = f"https://raw.githubusercontent.com/{slug}/{branch}/README.md"
            try:
                resp = self._fetcher.get(url, deadline_monotonic=deadline_monotonic)
            except Exception:
                break
            if resp.status_code == 200 and resp.content:
                deep, excerpt = extract_readme_context(resp.text)
                if excerpt:
                    return url, deep, excerpt
            elif resp.status_code != 404:
                break
        return None

    def _fetch_single(
        self, ent: CanonicalEntity, deadline_monotonic: float
    ) -> tuple[str, str, str]:
        """Return (source_url, deep_text, core_excerpt) for a single entity."""
        fallback_clean = clean_rss_boilerplate(ent.description)

        if ent.entity_type == EntityType.PAPER:
            clean_abs = _WS_RE.sub(" ", ent.description.strip())
            return ent.canonical_url, clean_abs[:1800], trim_sentence(clean_abs, 460)

        if ent.entity_type == EntityType.REPO:
            slug = _extract_github_owner_repo(ent.canonical_url) or (
                ent.title.strip() if "/" in ent.title and " " not in ent.title.strip() else None
            )
            if slug:
                found = self._fetch_repo_readme(slug, deadline_monotonic)
                if found is not None:
                    url, deep, excerpt = found
                    merged_deep = (
                        f"Repo summary: {fallback_clean}\nREADME: {deep}"
                        if fallback_clean
                        else deep
                    )
                    merged_excerpt = _combine_lead_and_readme(fallback_clean, excerpt)
                    return url, merged_deep[:2200], merged_excerpt
            return ent.canonical_url, fallback_clean[:1200], trim_sentence(fallback_clean, 460)

        if ent.entity_type in {EntityType.MODEL, EntityType.SPACE}:
            hf_id = ent.entity_id.removeprefix("model:hf:").removeprefix("space:hf:")
            url = (
                f"https://huggingface.co/spaces/{hf_id}/raw/main/README.md"
                if ent.entity_type == EntityType.SPACE
                else f"https://huggingface.co/{hf_id}/raw/main/README.md"
            )
            label = "Space Card" if ent.entity_type == EntityType.SPACE else "Model Card"
            try:
                resp = self._fetcher.get(url, deadline_monotonic=deadline_monotonic)
                if resp.status_code == 200 and resp.content:
                    deep, excerpt = extract_readme_context(resp.text)
                    if excerpt:
                        merged_deep = (
                            f"{label} meta: {fallback_clean}\n{label}: {deep}"
                            if fallback_clean
                            else deep
                        )
                        return url, merged_deep[:2200], excerpt
            except Exception:
                pass
            readable = _humanize_hf_fallback(ent, fallback_clean)
            return ent.canonical_url, readable[:1200], trim_sentence(readable, 460)

        if ent.entity_type == EntityType.DISCUSSION and ent.target_url:
            target = ent.target_url.strip()
            if target.startswith("https://"):
                gh_slug = _extract_github_owner_repo(target)
                if gh_slug:
                    found = self._fetch_repo_readme(gh_slug, deadline_monotonic)
                    if found is not None:
                        url, deep, excerpt = found
                        return url, deep[:2000], trim_sentence(excerpt, 420)
                host = (urllib.parse.urlparse(target).hostname or "").lower()
                skip_hosts = {
                    "news.ycombinator.com",
                    "lobste.rs",
                    "x.com",
                    "twitter.com",
                    "archive.ph",
                }
                if host and host not in skip_hosts:
                    try:
                        resp = self._fetcher.get(target, deadline_monotonic=deadline_monotonic)
                        if resp.status_code == 200 and resp.content:
                            deep, excerpt = extract_article_context(resp.text)
                            if len(excerpt) >= 40:
                                return target, deep, excerpt
                    except Exception:
                        pass
            return ent.canonical_url, fallback_clean[:1200], trim_sentence(fallback_clean, 460)

        if ent.entity_type == EntityType.ARTICLE:
            needs_fetch = (
                len(fallback_clean) < 220
                or fallback_clean.endswith("...")
                or fallback_clean.endswith("…")
            )
            if needs_fetch and ent.canonical_url.startswith("https://"):
                try:
                    resp = self._fetcher.get(
                        ent.canonical_url, deadline_monotonic=deadline_monotonic
                    )
                    if resp.status_code == 200 and resp.content:
                        deep, excerpt = extract_article_context(resp.text)
                        if len(excerpt) > len(fallback_clean):
                            return ent.canonical_url, deep, excerpt
                except Exception:
                    pass
            return ent.canonical_url, fallback_clean[:1600], trim_sentence(fallback_clean, 460)

        return ent.canonical_url, fallback_clean[:1200], trim_sentence(fallback_clean, 460)

    def enrich_candidates(
        self,
        *,
        candidates: list[CanonicalEntity],
        store: SqliteStore,
        as_of_utc: datetime,
        deadline_seconds: float = 35.0,
        cache_hours: int = 72,
    ) -> DeepContextResult:
        if as_of_utc.tzinfo is None:
            as_of_utc = as_of_utc.replace(tzinfo=UTC)
        cutoff = as_of_utc - timedelta(hours=cache_hours)

        deep_text_by_id: dict[str, str] = {}
        core_excerpt_by_id: dict[str, str] = {}
        to_fetch: list[CanonicalEntity] = []
        cached_count = 0

        # Check SQLite cache on the main thread before concurrent fetching
        for ent in candidates:
            hit = store.get_content_cache(entity_id=ent.entity_id, min_fetched_at_utc=cutoff)
            if hit is not None and hit[1].strip() and not _looks_stale_or_noisy(hit[1], ent):
                deep_text_by_id[ent.entity_id] = hit[0]
                core_excerpt_by_id[ent.entity_id] = hit[1]
                cached_count += 1
            else:
                to_fetch.append(ent)

        if not to_fetch:
            return DeepContextResult(
                deep_text_by_id=deep_text_by_id,
                core_excerpt_by_id=core_excerpt_by_id,
                fetched_count=0,
                cached_count=cached_count,
            )

        deadline = time.monotonic() + deadline_seconds
        fetched_records: list[tuple[str, str, str, str]] = []
        max_workers = max(1, min(6, len(to_fetch)))

        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            fut_map = {pool.submit(self._fetch_single, ent, deadline): ent for ent in to_fetch}
            for fut in as_completed(fut_map):
                ent = fut_map[fut]
                try:
                    src_url, deep_t, excerpt = fut.result()
                except Exception:
                    cleaned = clean_rss_boilerplate(ent.description)
                    src_url, deep_t, excerpt = (
                        ent.canonical_url,
                        cleaned[:1200],
                        trim_sentence(cleaned, 460),
                    )
                deep_text_by_id[ent.entity_id] = deep_t
                core_excerpt_by_id[ent.entity_id] = excerpt
                if excerpt:
                    fetched_records.append((ent.entity_id, src_url, deep_t, excerpt))

        for eid, src_url, deep_t, excerpt in fetched_records:
            store.put_content_cache(
                entity_id=eid,
                source_url=src_url,
                deep_text=deep_t,
                core_excerpt=excerpt,
                fetched_at_utc=as_of_utc,
            )

        return DeepContextResult(
            deep_text_by_id=deep_text_by_id,
            core_excerpt_by_id=core_excerpt_by_id,
            fetched_count=len(fetched_records),
            cached_count=cached_count,
        )
