"""Stage 2.5 structured content extractor (Overview + Features across Repos/Models/Papers)."""

from __future__ import annotations

import html
import json
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta

from bs4 import BeautifulSoup

from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.models import CanonicalEntity, CommunityEvidence, EntityType, Platform
from tech_radar.storage.sqlite_store import SqliteStore

EXTRACTOR_VERSION = "v14"
HN_COMMENT_PREFIX = "热评："
_HN_ITEM_ID_URL_RE = re.compile(r"[?&]id=(\d{5,12})\b")
_HN_COMMENT_NOISE_RE = re.compile(
    r"^(?:\[(?:deleted|dead|flagged)\]|flagged|duplicate|dupe|repost|thanks!?|thank you!?|"
    r"agreed\.?|this\.?|\+1|same here\.?)$",
    re.I,
)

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

_INLINE_INSTALL_RE = re.compile(
    r"`(?:pip3?|uv|npm|pnpm|yarn|bun|brew|cargo|cli-hub|docker|npx)\s+[^`]+`",
    re.I,
)
_LATEX_SUP2_RE = re.compile(r"\$\^2\$")
_LATEX_SUP3_RE = re.compile(r"\$\^3\$")
_LATEX_TIMES_RE = re.compile(r"\$\\times\$")
_LATEX_SIMPLE_RE = re.compile(r"\$([A-Za-z\\][A-Za-z0-9_^{}\\+-]{0,24})\$")
_EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\u200d\ufe0f]+")
_SUPERSCRIPT_AUTHOR_RE = re.compile(r"[A-Za-z\u4e00-\u9fff][¹²³⁴]|^\s*[¹²³⁴]\s*[A-Za-z]")
_TLDR_PREFIX_RE = re.compile(r"^(?:tl;dr|summary)\s*[:：,\-—]?\s*", re.I)
_EMPTY_PARENS_RE = re.compile(r"\(\s*\)")
_TRAILING_GH_SLUG_RE = re.compile(r"\s+-\s+[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\s*$")
_DANGLING_CLI_TAIL_RE = re.compile(r'["\']?\s*--\s*[A-Za-z0-9_-]{2,24}\s*:?\s*$')
_GENERIC_META_TAGLINE_RE = re.compile(
    r"(?:bits and bobs|personal blog|thoughts on|musings on|welcome to my)",
    re.I,
)

_NAV_WORD_PATTERN = (
    r"(?:English|Basic English|简体中文|繁體中文|中文|日本語|한국어|Español|Português|"
    r"Polski|Français|Deutsch|Русский|Tiếng Việt|Türkçe|Bahasa Indonesia|"
    r"Quick\s*Start|Getting\s*Started|Benchmarks?|MCP\s*Tools?|Analysis\s*Report|"
    r"Changelog|Paper|First\s*release|Experiment\s*logs?|Reproduce|Website|Gallery|"
    r"Docs|Documentation|Overview|About|Demo|FAQ|Pricing|Wiki)"
)
_INLINE_NAV_BAR_RE = re.compile(
    rf"{_NAV_WORD_PATTERN}(?:\s*[·|]\s*[A-Za-z0-9_\u4e00-\u9fff -]{{1,26}})*"
    rf"(?:\s*[·|]\s*{_NAV_WORD_PATTERN})+",
    re.I,
)

_NAV_TOKEN_SET = frozenset(
    {
        "english",
        "basic english",
        "简体中文",
        "繁體中文",
        "中文",
        "日本語",
        "한국어",
        "español",
        "français",
        "deutsch",
        "русский",
        "português",
        "polski",
        "tiếng việt",
        "türkçe",
        "bahasa indonesia",
        "quick start",
        "getting started",
        "benchmarks",
        "benchmark",
        "mcp tools",
        "analysis report",
        "changelog",
        "paper",
        "first release",
        "experiment logs",
        "experiment log",
        "reproduce",
        "website",
        "gallery",
        "about",
        "demo",
        "docs",
        "documentation",
        "faq",
        "pricing",
        "community",
        "sponsors",
        "license",
        "overview",
        "installation",
        "usage",
        "wiki",
    }
)

_LANG_NAMES = (
    "english",
    "简体中文",
    "繁體中文",
    "中文",
    "日本語",
    "한국어",
    "français",
    "español",
    "deutsch",
    "русский",
    "português",
    "polski",
    "türkçe",
    "tiếng việt",
)

_SKIP_HEADING_RE = re.compile(
    r"^(?:table of contents|toc|install(?:ation)?|setup|getting started|quick\s*start|"
    r"license|citation|bibtex|acknowledg(?:e)?ments?|star history|contributors|sponsors?|"
    r"backed by|partners|community|changelog|download|news|updates|pricing|"
    r"contributing|faq|references|contact|usage|prerequisites|building)\b",
    re.I,
)
_PRIORITY_HEADING_RE = re.compile(
    r"(?:features?|highlights?|capabilities|why|architecture|key|what(?:'s| is)\s*included|"
    r"what it does|core|benefits?|特性|核心|特点|亮点|简介|功能|优势|架构)",
    re.I,
)
_INTRO_HEADING_RE = re.compile(
    r"^(?:overview|about|introduction|summary|简介|概述)\b",
    re.I,
)

_RSS_BOILERPLATE_PATTERNS = (
    re.compile(r"The post .+? appeared first on .+?(?:\.|$)", re.I),
    re.compile(r"^Live Stream Date/Time:\s*[^.]*\.\s*", re.I),
    re.compile(r"^This article is brought to you by [^.]*\.\s*", re.I),
    re.compile(
        r"(?:Watch|Listen|Stream)\s+(?:on|at)\s+(?:Patreon|YouTube|Apple\s+Podcasts|Spotify|"
        r"Substack|LinkedIn|Zoom|Twitch|X)\b\s*[:：\-—]?\s*(?:https?://\S+\s*)?\.?\s*",
        re.I,
    ),
    re.compile(
        r"(?:^|(?<=[.!?。\n]\s)|(?<=\s))(?:This\s+(?:post|article|blog)\s+(?:was\s+)?)?"
        r"(?:Co-?authored\s+by|Authored\s+by|Written\s+by|Authors?\s*:|"
        r"By\s+Google\s+DeepMind)\b[^.。\n]*[.。]?\s*",
        re.I,
    ),
    re.compile(r"\s*Continue reading.*$", re.I),
    re.compile(r"\s*\[(?:\.{3}|…)\]\s*$"),
    re.compile(r"\(\s*https?://[^)\s]+\s*\)", re.I),
    re.compile(r"https?://[^\s)\]>\"',;。；]+", re.I),
)

_SENTENCE_NOISE_MARKERS = (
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
    "star the repo",
    "star this repo",
    "please star",
    "if you find this useful",
    "加注星标",
    "点个 star",
    "open a pr",
    "want to add your own",
    "the hub updates immediately",
    "还没装插件",
    "check installation method",
    "quick start",
    "getting started",
    "this readme tracks",
    "runtime skill spec lives in",
    "source of truth",
    "recommended —",
    "install it globally",
    "accompanies arxiv",
    "first research release",
    "version 2 and real-robot experiments in progress",
    "results released here are from simulation",
    "everything in one place, nothing watered down",
    "every downloader is fast on a good connection",
    "the real test is a bad one",
    "today's software serves humans",
    "tomorrow's users will be agents",
    "arxivlabs",
    "cornell university",
    "subscribe to our newsletter",
    "listen to the podcast",
    "podcast episode",
    "all rights reserved",
    "mit license",
    "apache 2.0 license",
    "zero subscriptions",
    "free, mit-licensed",
    "npx ",
    "pip install",
    "pip3 install",
    "npm install",
    "brew install",
    "uv add ",
    "cli-hub install",
    "curl -",
    "docker run",
    "git clone",
    "research artifact",
    "not maintained and does not accept",
    "does not accept contributions",
    "the title might",
    "check the article doesn't support",
    "this is just a short",
    "not too many new features",
    "while there are many things that could be improved",
    "i remember watching",
    "last night we",
    "i feel like my previous",
    "so i'm trying again",
    "so i'll try again",
    "join the developers, researchers",
    "title possibly signs checks",
    "pro forma project update",
    "not much new functionality",
    "i've been self-hosting things",
    "there were times when i was quite enthusiastic",
    "enthusiasm faded a bit",
    "lately, i'm observing that",
    "see also: recent news",
    "i think everyone understands that these times",
    "miscellaneous bits and bobs",
    "personal blog",
    "个人博客",
    "click the",
    "click on",
    "in the sidebar",
    "open the sidebar",
    "install the plugin",
    "install plugin",
    "official marketplace",
    "you should see",
    "add plugin",
    "install third-party",
    "单击侧栏",
    "打开「插件」",
    "点击「添加插件」",
    "点击「安装」",
    "安装第三方插件",
    "填入@",
    "tml-renderers",
    "cookbook and install",
    "qq 群",
    "qq群",
    "微信群",
    "邀请码",
    "交流论坛",
    "llms.txt",
    "started as a passion project",
    "initially started as",
    "as more functions are declared",
    "percentage of functions known",
    "total will also increase",
    "never really stopped self-hosting",
    "maintaining what i already had",
    "less inclined to experiment",
    "a couple of months have passed",
    "funded the project",
    "make me a diagram",
    "给我制作一个",
    "mailing list wiki",
    "powered by blists",
    "confused about mailing lists",
    "cookie policy",
    "subscribe to our",
    "all rights reserved",
    "住宅代理",
    "住宅 ip",
    "住宅ip",
    "赞助",
    "充值",
    "包月",
    "立减",
    "折扣",
    "中文文档入口",
    "check out the configuration reference",
    "see the configuration reference",
    "model weights are hosted in a separate",
    "model weights and configuration files",
    "this repository contains the model weights and configuration files",
    "do not use the",
    "wordmark",
    "logo or brand",
    "trademark",
    "请勿在您自己的项目中使用",
    "文字标记",
    "open settings",
    "open \"settings\"",
    "打开“设置”",
    "paste your key",
    "粘贴您的密钥",
    "docs/agent_setup",
    "claude mcp add",
    "在终端里运行",
    "单击交给",
    "co-written by",
    "jointly authored by",
    "共同撰写",
    "methodology and correction policy",
    "请参阅我们的研究方法",
    "release notes released on",
    "see today's video",
    "for details, see today's",
    "writeup & interactive demo",
    "gitleaks (mit)",
    "workbench/contrib/",
    "model weights and configuration files in hugging face transformers format",
    "not a release",
    "hi everyone, i'm",
    "hi everyone, i am",
    "hello everyone, i'm",
    "watch on patreon",
    "watch on youtube",
    "static quants of",
    "co-authored by",
    "these artifacts are compatible with",
    "compatible with hugging face",
    "for a convenient overview",
    "visit the model page",
    "disk space",
    "early release",
    "now running at",
    "cheapest price on",
    "distinguished engineer",
    "vp of research",
    "vice president of research",
    "head of global",
    "this post was written",
    "this article was written",
    "written jointly with",
    "meetup -",
    "kubecon",
    "join us on discord",
    "join us on wechat",
    "discord and wechat",
    "slack and telegram",
    "live chat with",
    "page last updated",
    "last updated at",
    "all checks have passed",
    "杰出工程师",
    "研究副总裁",
    "加入我们",
    "所有检查均已完成",
    "页面最后更新时间",
    "without infrastructure maintenance",
    "seeking managed, scalable inference",
    "api service is provided by",
    "is served under the model name",
    "for more information, please refer to",
    "directly via api",
    "directly via app",
    "webapp global:",
    "desktop global:",
)

_DOT_PROTECT_RE = re.compile(
    r"(?:\b(?:e\.g|i\.e|vs|etc|dr|prof|mr|ms|fig|et al)\."
    r"|(?<=\d)\.(?=\d)"
    r"|\b[a-z0-9-]+\.(?:com|org|net|io|dev|ai|cc|rs|app|edu|gov|md|py|js|ts|json|yaml|yml|zip|pdf|pgdb|wflite)\b"
    r"|\b\.(?:pgdb|wflite|git|env)\b)",
    re.I,
)
_SENT_BOUNDARY_RE = re.compile(
    r"(?<=[。！？；])\s*|(?<=[.!?])\s+(?=[A-Za-z0-9\u4e00-\u9fff\"'(\[`])"
)
_FEATURE_CUE_RE = re.compile(
    r"(?:\d+[%×x+]|\b(?:outperform|achiev|reduc|improv|enabl|support|integrat|"
    r"real-time|zero-shot|sub-\d+|local|self-host|quantiz|multi-agent|mcp|sdk|api|"
    r"latency|throughput|distill|benchmark|workflow|semantic|pipeline|architecture|"
    r"policy|dataset|open-weight|open-source|cross-platform|without)\b)",
    re.I,
)
_CHANGELOG_DATE_RE = re.compile(
    r"^(?:\[?\d{4}[/-]\d{1,2}[/-]\d{1,2}\b"
    r"|(?:update|news|changelog)\s*[\(\[]?\s*\d{4}[/-]\d{1,2}[/-]\d{1,2}\b)",
    re.I,
)
_PR_NUM_RE = re.compile(r"\(#\d{2,5}\)")
_PROMPT_QUOTE_RE = re.compile(
    r'^(?:\*|")*[“"\'].{0,80}(?:make me|generate|draw|给我制作|帮我画)',
    re.I,
)
_META_REF_FEATURE_RE = re.compile(
    r"(?:\bthis repo(?:sitory)?\b|\bbelow\b|\bfor more details\b|\bcheck out\b|"
    r"\bsee guide\b|以下指标|本仓|点击「|原因是)",
    re.I,
)
_DANGLING_TAIL_RE = re.compile(r"(?:\s*[+\-/,:：、，]|\s*(?:以及|和|与))\s*$")


@dataclass(frozen=True)
class StructuredContext:
    """Extracted structured technical summary + backward-compatible prose excerpt."""

    deep_text: str
    overview: str
    features: list[str] = field(default_factory=list)
    core_excerpt: str = ""
    fetched_ok: bool = True


@dataclass(frozen=True)
class DeepContextResult:
    """Batch output from Stage 2.5 deep content enricher."""

    deep_text_by_id: dict[str, str]
    core_excerpt_by_id: dict[str, str]
    overview_by_id: dict[str, str] = field(default_factory=dict)
    features_by_id: dict[str, list[str]] = field(default_factory=dict)
    fetched_count: int = 0
    cached_count: int = 0


def trim_sentence(text: str, max_chars: int = 460) -> str:
    """Trim prose cleanly at a sentence or word boundary without mid-word cuts."""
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
        head = _DANGLING_TAIL_RE.sub("", window[:sp].strip())
        return (head or window[:sp].strip()) + "..."
    head = _DANGLING_TAIL_RE.sub("", window.strip())
    return (head or window.strip()) + "..."


def _clean_latex_and_emoji(text: str) -> str:
    cleaned = _LATEX_SUP2_RE.sub("²", text)
    cleaned = _LATEX_SUP3_RE.sub("³", cleaned)
    cleaned = _LATEX_TIMES_RE.sub("×", cleaned)
    cleaned = _LATEX_SIMPLE_RE.sub(r"\1", cleaned)
    cleaned = _INLINE_INSTALL_RE.sub(" ", cleaned)
    cleaned = cleaned.replace("``", "")
    cleaned = _EMOJI_RE.sub(" ", cleaned)
    return _WS_RE.sub(" ", cleaned).strip()


def _strip_inline_nav_bars(text: str) -> str:
    cleaned = _INLINE_NAV_BAR_RE.sub(" ", text)
    return _WS_RE.sub(" ", cleaned).strip()


def clean_rss_boilerplate(text: str) -> str:
    """Strip Markdown links/images, HTML tags, URLs, LaTeX superscripts, and RSS boilerplate."""
    cleaned = (text or "").strip()
    cleaned = _MD_BADGE_LINK_RE.sub("", cleaned)
    cleaned = _MD_REF_IMG_RE.sub("", cleaned)
    cleaned = _MD_IMG_RE.sub("", cleaned)
    cleaned = _MD_EMPTY_REF_LINK_RE.sub("", cleaned)
    cleaned = _MD_EMPTY_LINK_RE.sub("", cleaned)
    cleaned = _MD_LINK_RE.sub(r"\1", cleaned)
    cleaned = _MD_REF_LINK_RE.sub(r"\1", cleaned)
    cleaned = _HTML_TAG_RE.sub(" ", cleaned)
    cleaned = html.unescape(html.unescape(cleaned))
    cleaned = re.sub(r"\\([-_*#\[\]().|])", r"\1", cleaned)
    for pat in _RSS_BOILERPLATE_PATTERNS:
        cleaned = pat.sub("", cleaned)
    cleaned = _clean_latex_and_emoji(cleaned)
    cleaned = _strip_inline_nav_bars(cleaned)
    cleaned = _EMPTY_PARENS_RE.sub("", cleaned)
    cleaned = _TRAILING_GH_SLUG_RE.sub("", cleaned)
    cleaned = _DANGLING_CLI_TAIL_RE.sub("", cleaned)
    if cleaned.count('"') == 1:
        cleaned = cleaned.replace('"', "")
    cleaned = re.sub(r"\s+([,.;:!?。，；：！？])", r"\1", cleaned)
    cleaned = cleaned.replace("`", "").replace("：。", "。").replace("（ 使用说明 ）", "")
    cleaned = re.sub(r"[_\*`]+\s*$", "", cleaned)
    cleaned = re.sub(r"[\(（]\s*[^\)）]{0,24}$", "", cleaned)
    # Strip duplicate English tagline after a Chinese lead (e.g. "中文简介 · English tagline").
    if " · " in cleaned:
        left, right = cleaned.split(" · ", 1)
        left_cjk = sum(1 for ch in left if "\u4e00" <= ch <= "\u9fff")
        right_cjk = sum(1 for ch in right if "\u4e00" <= ch <= "\u9fff")
        right_alpha = sum(1 for ch in right if ch.isascii() and ch.isalpha())
        if left_cjk >= 6 and right_cjk == 0 and right_alpha >= 20:
            cleaned = left
    return _WS_RE.sub(" ", cleaned).strip()


def _is_nav_or_author_line(line: str) -> bool:
    s = line.strip()
    if not s:
        return True
    low = s.lower()
    if sum(1 for lang in _LANG_NAMES if lang in low) >= 2:
        return True
    if _SUPERSCRIPT_AUTHOR_RE.search(s) and ("·" in s or "university" in low or len(s) < 120):
        return True
    for sep in ("·", "|"):
        if sep in s:
            tokens = [t.strip() for t in s.split(sep) if t.strip()]
            if len(tokens) >= 2:
                nav_hits = sum(1 for t in tokens if t.lower() in _NAV_TOKEN_SET)
                if nav_hits >= 2 or (nav_hits >= 1 and nav_hits == len(tokens)):
                    return True
            if len(tokens) >= 4 and all(len(t) <= 22 for t in tokens):
                return True
    return False


_BYLINE_BIO_RE = re.compile(
    r"^(?:By\s+)?[A-Z][a-z]+\s+[A-Z][a-z]+,\s*"
    r"(?:Distinguished|Senior|Staff|Principal|VP|Vice President|Head|Director|Lead|Research)\b",
)
_RELEASE_HEADER_RE = re.compile(
    r"^(?:(?:Release\s+Notes(?:\s+Released\s+on\s+\d{4}-\d{2}-\d{2}\.?)?|"
    r"What'?s\s+Changed|New\s+Features?|Enhancements?|Highlights?|"
    r"Features?|Bug\s+Fixes?|Improvements?|Changes?)(?:\s*[:：\-·]\s*|\s+|$))+",
    re.I,
)
_RELEASE_PR_REF_RE = re.compile(
    r"(?:\s*by\s+@[A-Za-z0-9_-]+\s+in\s+(?:https?://\S+|#\d+)"
    r"|\s*\(\s*(?:[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)?#\d{2,6}\s*\)"
    r"|\s*#\d{2,6}\b)",
    re.I,
)


def _extract_release_notes_structured(raw_desc: str, title: str) -> StructuredContext:
    """Extract readable summary & top change bullets from GitHub Release Atom feeds."""
    cleaned = clean_rss_boilerplate(raw_desc)
    cleaned = re.split(r"\b(?:New Contributors|Full Changelog)\b", cleaned, maxsplit=1)[0]
    cleaned = _RELEASE_PR_REF_RE.sub("", cleaned)
    cleaned = _RELEASE_HEADER_RE.sub("", cleaned).strip(" :-·")
    cleaned = _WS_RE.sub(" ", cleaned).strip()
    if not cleaned:
        ov = trim_sentence(clean_rss_boilerplate(title), 180)
        return StructuredContext(deep_text=ov, overview=ov, features=[], core_excerpt=ov)
    raw_sents = _split_sentences(cleaned)
    good: list[str] = []
    for s in raw_sents:
        s_clean = _RELEASE_HEADER_RE.sub("", s).strip(" :-·")
        if len(s_clean) < 16:
            continue
        low = s_clean.lower()
        if any(m in low for m in ("full changelog", "new contributors", "checksum", "sha256")):
            continue
        good.append(s_clean)
    if not good:
        ov = trim_sentence(cleaned, 180)
        return StructuredContext(
            deep_text=cleaned[:1200], overview=ov, features=[], core_excerpt=ov
        )
    ov = trim_sentence(good[0], 180)
    feats = [
        trim_sentence(s, 145) for s in good[1:4] if not _is_near_duplicate(s, [ov])
    ]
    return StructuredContext(
        deep_text=cleaned[:1600],
        overview=ov,
        features=feats[:3],
        core_excerpt=_compose_excerpt(ov, feats[:3]),
    )


def _is_noise_sentence(sent: str) -> bool:
    s = sent.strip()
    if not s:
        return True
    if _BYLINE_BIO_RE.match(s):
        return True
    if _CHANGELOG_DATE_RE.match(s) or _PR_NUM_RE.search(s) or _PROMPT_QUOTE_RE.match(s):
        return True
    if len(re.findall(r"#\d{2,5}\b", s)) >= 2 or re.search(r"·\s*#\d{2,5}\b", s):
        return True
    if s.endswith((":", "：")):
        return True
    if "|" in s and len(s) < 52 and s.count("|") >= 1 and "." not in s and "。" not in s:
        return True
    if re.match(r"^(?:website|homepage|demo)\s*[:：]\s*\S+$", s, re.I):
        return True
    if _is_nav_or_author_line(s):
        return True
    low = s.lower().replace("’", "'")
    if any(m in low for m in _SENTENCE_NOISE_MARKERS):
        return True
    cjk = sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")
    if cjk >= 4:
        return False
    alpha = sum(1 for ch in s if ch.isalpha())
    return alpha < 8


def _is_terse_feature_stub(cand: str) -> bool:
    """Reject empty subheadings/stubs like 'Firecrawl Local' or 'Ask your databases' as features."""
    s = cand.strip()
    cjk = sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")
    if cjk == 0:
        return len(s) < 22
    return bool(cjk < 8 and not any(ch.isdigit() for ch in s) and len(s) < 20)


def _score_feature_candidate(sent: str) -> int:
    score = 0
    if _FEATURE_CUE_RE.search(sent):
        score += 3
    if any(ch.isdigit() for ch in sent):
        score += 2
    if 38 <= len(sent) <= 135:
        score += 1
    if _META_REF_FEATURE_RE.search(sent):
        score -= 3
    return score


def _is_informative_line(line: str) -> bool:
    s = line.strip()
    if not s or _URL_ONLY_RE.match(s):
        return False
    if set(s) <= set("-=|_*:•· "):
        return False
    if _is_nav_or_author_line(s):
        return False
    low = s.lower()
    if any(noise in low for noise in _SENTENCE_NOISE_MARKERS):
        return False
    if (
        s.count("|") >= 3
        or s.count(" · ") >= 4
        or s.count("•") >= 3
        or s.count(" / ") >= 4
    ):
        return False
    cjk_count = sum(1 for ch in s if "\u4e00" <= ch <= "\u9fff")
    if cjk_count >= 10:
        return True
    alpha_count = sum(1 for ch in s if ch.isalpha())
    return alpha_count >= 16 and len(s) >= 20


def _split_sentences(text: str) -> list[str]:
    """Split prose cleanly into standalone sentences while protecting dots in domains/versions."""
    s = _WS_RE.sub(" ", (text or "").strip())
    if not s:
        return []
    placeholder = "\x00"
    masked = _DOT_PROTECT_RE.sub(lambda m: m.group(0).replace(".", placeholder), s)
    parts = [p.replace(placeholder, ".").strip() for p in _SENT_BOUNDARY_RE.split(masked)]
    out: list[str] = []
    for p in parts:
        cleaned = _TLDR_PREFIX_RE.sub("", p).strip(" -:·|")
        if cleaned:
            out.append(cleaned)
    return out


def _dedup_tokens(text: str) -> set[str]:
    low = text.lower()
    words = {w for w in re.findall(r"[a-z0-9]{2,}", low)}
    cjk = re.findall(r"[\u4e00-\u9fff]", low)
    if len(cjk) >= 2:
        words.update("".join(cjk[i : i + 2]) for i in range(len(cjk) - 1))
    return words


def _is_near_duplicate(candidate: str, existing: list[str]) -> bool:
    cand_norm = _WS_RE.sub(" ", candidate.lower()).strip(" .,。！？")
    if not cand_norm:
        return True
    cand_toks = _dedup_tokens(cand_norm)
    for prev in existing:
        prev_norm = _WS_RE.sub(" ", prev.lower()).strip(" .,。！？")
        if not prev_norm:
            continue
        if cand_norm in prev_norm or prev_norm in cand_norm:
            return True
        prev_toks = _dedup_tokens(prev_norm)
        if not cand_toks or not prev_toks:
            continue
        overlap = len(cand_toks & prev_toks) / max(1, min(len(cand_toks), len(prev_toks)))
        if overlap >= 0.55:
            return True
    return False


def _merge_short_clauses(sentences: list[str], max_chars: int = 145) -> list[str]:
    """Merge terse headline fragments (e.g. '52 diagram types. No shadows.') into crisp bullets."""
    merged: list[str] = []
    buf: list[str] = []
    for s in sentences:
        item = s.strip().rstrip(".。")
        if not item:
            continue
        if len(item) < 34:
            if buf and len(" · ".join([*buf, item])) > max_chars:
                merged.append(" · ".join(buf))
                buf = [item]
            else:
                buf.append(item)
        else:
            if buf:
                merged.append(" · ".join(buf))
                buf = []
            merged.append(trim_sentence(s.strip(), max_chars))
    if buf:
        merged.append(" · ".join(buf))
    return merged


def _compose_excerpt(overview: str, features: list[str], max_chars: int = 460) -> str:
    parts = [overview.strip()] if overview.strip() else []
    if features:
        parts.append("；".join(f.strip().rstrip("。.") for f in features[:3] if f.strip()) + "。")
    return trim_sentence(" ".join(parts).strip(), max_chars)


def _filter_clean_sentences(text: str) -> list[str]:
    cleaned = _strip_inline_nav_bars(_clean_latex_and_emoji(text))
    return [s for s in _split_sentences(cleaned) if not _is_noise_sentence(s)]


def extract_readme_structured(markdown: str) -> StructuredContext:
    """Extract clean positioning overview + concrete feature bullets from Markdown README."""
    if not markdown or not markdown.strip():
        return StructuredContext(deep_text="", overview="", features=[], core_excerpt="")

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

    # Track (heading, is_bullet, text)
    entries: list[tuple[str, bool, str]] = []
    cur_heading = "_intro"

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("#"):
            cur_heading = line.lstrip("#").strip()
            continue
        is_bullet = bool(re.match(r"^(?:[-*+•]+|\d+\.)\s+", line))
        cleaned_line = re.sub(r"^(?:[-*+•>]+|\d+\.)\s*", "", line)
        cleaned_line = re.sub(r"\\([-_*#\[\]().|])", r"\1", cleaned_line)
        cleaned_line = cleaned_line.replace("**", "").replace("__", "").replace("`", "")
        cleaned_line = cleaned_line.replace("：。", "。").replace("（ 使用说明 ）", "")
        cleaned_line = _strip_inline_nav_bars(_clean_latex_and_emoji(cleaned_line))
        if _is_informative_line(cleaned_line):
            entries.append((cur_heading, is_bullet, cleaned_line))

    intro_prose: list[str] = []
    feature_bullets: list[str] = []
    other_prose: list[str] = []
    deep_chunks: list[str] = []

    for heading, is_bullet, line_txt in entries:
        if heading != "_intro" and _SKIP_HEADING_RE.search(heading):
            continue
        clean_sents = _filter_clean_sentences(line_txt)
        if not clean_sents:
            continue
        joined = " ".join(clean_sents)
        deep_chunks.append(joined)

        is_intro = heading == "_intro" or bool(_INTRO_HEADING_RE.search(heading))
        is_feat_sec = bool(_PRIORITY_HEADING_RE.search(heading))

        if is_bullet or is_feat_sec:
            if is_bullet and len(joined) <= 165:
                feature_bullets.append(joined)
            else:
                feature_bullets.extend(_merge_short_clauses(clean_sents, max_chars=145))
        elif is_intro:
            intro_prose.extend(clean_sents)
        else:
            other_prose.extend(clean_sents)

    if not deep_chunks:
        return StructuredContext(deep_text="", overview="", features=[], core_excerpt="")

    overview = ""
    for pool in (intro_prose, other_prose, feature_bullets):
        for cand in pool:
            if len(cand) >= 22 and not _is_noise_sentence(cand):
                overview = trim_sentence(cand, 180)
                break
        if overview:
            break

    features: list[str] = []
    seen_against = [overview] if overview else []
    for cand_pool in (feature_bullets, intro_prose[1:], other_prose):
        ranked_pool = [
            cand
            for _sc, _idx, cand in sorted(
                (
                    (-_score_feature_candidate(raw_cand), idx, raw_cand)
                    for idx, raw_cand in enumerate(cand_pool)
                ),
                key=lambda item: (item[0], item[1]),
            )
        ]
        for raw_cand in ranked_pool:
            cand = trim_sentence(raw_cand, 145)
            if len(cand) < 14 or _is_noise_sentence(cand) or _is_terse_feature_stub(cand):
                continue
            if _is_near_duplicate(cand, [*seen_against, *features]):
                continue
            features.append(cand)
            if len(features) >= 4:
                break
        if len(features) >= 4:
            break

    deep_text = _WS_RE.sub(" ", " ".join(deep_chunks)).strip()[:2200]
    core_excerpt = _compose_excerpt(overview, features[:3])
    return StructuredContext(
        deep_text=deep_text,
        overview=overview,
        features=features,
        core_excerpt=core_excerpt,
    )


def extract_readme_context(markdown: str) -> tuple[str, str]:
    """Backward-compatible wrapper returning (deep_text, core_excerpt) from Markdown README."""
    ctx = extract_readme_structured(markdown)
    return ctx.deep_text, ctx.core_excerpt


def extract_article_structured(html_text: str) -> StructuredContext:
    """Extract readable positioning lead + key technical points from HTML article."""
    if not html_text or not html_text.strip():
        return StructuredContext(deep_text="", overview="", features=[], core_excerpt="")

    soup = BeautifulSoup(html_text, "html.parser")

    # arXiv /abs/* pages hold the paper abstract cleanly inside blockquote.abstract
    abs_block = soup.find("blockquote", class_="abstract")
    if abs_block is not None:
        raw_abs = abs_block.get_text(" ", strip=True)
        raw_abs = re.sub(r"^Abstract\s*:\s*", "", raw_abs, flags=re.I).strip()
        if len(raw_abs) >= 40:
            return _extract_paper_structured(raw_abs)

    meta_desc = ""
    for attrs in ({"name": "description"}, {"property": "og:description"}):
        tag = soup.find("meta", attrs=attrs)
        if tag and tag.get("content"):
            cand = clean_rss_boilerplate(str(tag["content"]))
            if len(cand) >= 36 and not _is_noise_sentence(cand):
                meta_desc = cand
                break

    for bad in soup(
        ["script", "style", "noscript", "nav", "header", "footer", "aside", "form", "svg"]
    ):
        bad.decompose()

    root = soup.find("article") or soup.find("main") or soup.body or soup
    paragraphs: list[str] = []
    seen_prefixes: set[str] = set()

    for p in root.find_all("p"):
        txt = clean_rss_boilerplate(p.get_text(" ", strip=True))
        if len(txt) < 32 or txt.count("|") >= 3 or _is_noise_sentence(txt):
            continue
        prefix = txt.lower()[:45]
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
            if len(pre_txt) >= 36:
                paragraphs.append(pre_txt[:1600])

    para_sents: list[str] = []
    for p in paragraphs:
        para_sents.extend(_filter_clean_sentences(p))

    all_sents: list[str] = []
    if meta_desc:
        para_blob = " ".join(paragraphs)
        use_meta = not para_sents or (
            not _GENERIC_META_TAGLINE_RE.search(meta_desc)
            and bool(_dedup_tokens(meta_desc) & _dedup_tokens(para_blob))
        )
        if use_meta:
            all_sents.extend(_filter_clean_sentences(meta_desc))
    all_sents.extend(para_sents)

    if not all_sents:
        return StructuredContext(deep_text="", overview="", features=[], core_excerpt="")

    overview = trim_sentence(all_sents[0], 200)
    features: list[str] = []
    for sent in all_sents[1:]:
        cand = trim_sentence(sent, 145)
        if len(cand) < 20 or _is_near_duplicate(cand, [overview, *features]):
            continue
        features.append(cand)
        if len(features) >= 3:
            break

    deep_src = _WS_RE.sub(" ", " ".join(paragraphs) or meta_desc).strip()
    return StructuredContext(
        deep_text=deep_src[:2000],
        overview=overview,
        features=features,
        core_excerpt=_compose_excerpt(overview, features),
    )


def extract_article_context(html_text: str) -> tuple[str, str]:
    """Backward-compatible wrapper returning (deep_text, core_excerpt) from HTML."""
    ctx = extract_article_structured(html_text)
    return ctx.deep_text, ctx.core_excerpt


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


def _extract_chinese_lead_structured(lead: str) -> tuple[str, list[str]]:
    """Keep native Chinese repo description cleanly split into 1 overview + feature clauses."""
    # Strip trailing English mirror tagline appended after final CJK sentence boundary
    m = re.search(r"[。！？]", lead[::-1])
    trimmed = lead
    if m:
        split_idx = len(lead) - m.start()
        tail = lead[split_idx:].strip()
        if tail and sum(1 for ch in tail if "\u4e00" <= ch <= "\u9fff") == 0:
            trimmed = lead[:split_idx].strip()

    sents = [s for s in _split_sentences(trimmed) if not _is_noise_sentence(s)]
    if not sents:
        return trim_sentence(trimmed, 180), []

    if len(sents) >= 2 and len(sents[0]) < 24:
        first_part = sents[0].rstrip("。.")
        rest_first = sents[1]
        sub_clauses = [c.strip() for c in re.split(r"[，,；;]", rest_first) if c.strip()]
        if len(sub_clauses) >= 2 and len(sub_clauses[0]) <= 24:
            overview = f"{first_part}：{sub_clauses[0]}。"
            features = [trim_sentence(c, 120) for c in sub_clauses[1:] if len(c) >= 6]
            features.extend(trim_sentence(s, 120) for s in sents[2:])
            return overview, features[:3]
        overview = trim_sentence(f"{first_part}：{rest_first}", 180)
        return overview, [trim_sentence(s, 120) for s in sents[2:]][:3]

    overview = trim_sentence(sents[0], 180)
    if len(sents) == 1 and len(overview) > 48 and "，" in overview:
        sub_clauses = [c.strip() for c in re.split(r"[，,；;]", sents[0]) if c.strip()]
        if len(sub_clauses) >= 2 and len(sub_clauses[0]) >= 14:
            overview = sub_clauses[0].rstrip("。") + "。"
            feats = [trim_sentence(c, 120) for c in sub_clauses[1:] if len(c) >= 8]
            return overview, feats[:3]

    features = [trim_sentence(s, 120) for s in sents[1:] if len(s) >= 10]
    return overview, features[:3]


def _extract_repo_lead_structured(lead: str) -> tuple[str, list[str]]:
    """Split an English/bilingual GitHub repo description into positioning + initial features."""
    clean_lead = clean_rss_boilerplate(lead).strip(' "')
    if not clean_lead:
        return "", []

    cjk_cnt = sum(1 for ch in clean_lead if "\u4e00" <= ch <= "\u9fff")
    if cjk_cnt >= 14:
        return _extract_chinese_lead_structured(clean_lead)

    # Bilingual split like "中文简介---English description"
    if "---" in clean_lead:
        left, right = [x.strip() for x in clean_lead.split("---", 1)]
        if left and right:
            sep = "：" if len(left) < 28 else ". "
            clean_lead = f"{left}{sep}{right}"

    sents = [s for s in _split_sentences(clean_lead) if not _is_noise_sentence(s)]
    if not sents:
        return trim_sentence(clean_lead, 180), []

    first = sents[0]
    lead_features: list[str] = []
    # Split positioning from capability list at " - " / " — " / ": " when both sides are substantial
    for sep in (" - ", " — ", ": "):
        if sep in first:
            head, tail = first.split(sep, 1)
            min_len = 24 if sep == ": " else 22
            min_tail = 24 if sep == ": " else 18
            if len(head.strip()) >= min_len and len(tail.strip()) >= min_tail:
                first = head.strip()
                lead_features.append(trim_sentence(tail.strip(), 145))
                break

    overview = trim_sentence(first, 180)
    tail_merged = _merge_short_clauses(sents[1:], max_chars=145)
    for feat in [*lead_features, *tail_merged]:
        if (
            feat
            and feat not in lead_features
            and not _is_near_duplicate(feat, [overview, *lead_features])
        ):
            lead_features.append(feat)
    return overview, lead_features[:3]


def _score_paper_sentence(sent: str) -> int:
    score = 0
    if _FEATURE_CUE_RE.search(sent):
        score += 3
    if any(ch.isdigit() for ch in sent):
        score += 2
    if 40 <= len(sent) <= 150:
        score += 1
    return score


def _extract_paper_structured(abstract: str) -> StructuredContext:
    clean_abs = _strip_inline_nav_bars(_clean_latex_and_emoji(_WS_RE.sub(" ", abstract.strip())))
    sents = [s for s in _split_sentences(clean_abs) if not _is_noise_sentence(s)]
    if not sents:
        return StructuredContext(
            deep_text=clean_abs[:1800], overview="", features=[], core_excerpt=""
        )

    overview_idx = 0
    if len(sents[0]) < 35 and len(sents) > 1:
        overview_idx = 1
    overview = trim_sentence(sents[overview_idx], 220)

    candidates = [
        (idx, trim_sentence(s, 145), _score_paper_sentence(s))
        for idx, s in enumerate(sents)
        if idx > overview_idx and len(s) >= 24
    ]
    top_scored = sorted(candidates, key=lambda x: (-x[2], x[0]))[:4]
    ordered = sorted(top_scored, key=lambda x: x[0])

    features: list[str] = []
    for _idx, cand, _sc in ordered:
        if not _is_near_duplicate(cand, [overview, *features]):
            features.append(cand)
        if len(features) >= 3:
            break

    return StructuredContext(
        deep_text=clean_abs[:1800],
        overview=overview,
        features=features,
        core_excerpt=_compose_excerpt(overview, features),
    )


_HF_TASK_ZH: dict[str, str] = {
    "text-generation": "文本生成与指令推理",
    "text2text-generation": "文本生成与改写",
    "image-text-to-text": "视觉-语言多模态理解(VLM)",
    "video-text-to-text": "视频多模态理解",
    "any-to-any": "全模态交互生成",
    "automatic-speech-recognition": "自动语音识别(ASR)",
    "text-to-speech": "语音合成(TTS)",
    "text-to-image": "文生图扩散生成",
    "image-to-image": "图像编辑与重绘",
    "image-to-video": "图生视频生成",
    "text-to-video": "文生视频生成",
    "image-to-3d": "单图 3D 重建与生成",
    "text-to-3d": "文本生成 3D 资产",
    "object-detection": "目标检测",
    "image-segmentation": "图像分割",
    "image-feature-extraction": "图像特征提取",
    "mask-generation": "图像分割掩码生成",
    "image-classification": "图像分类",
    "zero-shot-image-classification": "零样本图像分类",
    "keypoint-detection": "关键点检测",
    "video-classification": "视频分类",
    "text-to-audio": "文本生成音频",
    "audio-to-audio": "音频转换与增强",
    "audio-classification": "音频分类",
    "translation": "多语言翻译",
    "summarization": "文本摘要",
    "question-answering": "问答与阅读理解",
    "visual-question-answering": "视觉问答(VQA)",
    "document-question-answering": "文档问答",
    "token-classification": "命名实体与词元标注",
    "fill-mask": "掩码语言建模",
    "depth-estimation": "单目/多视角深度估计",
    "feature-extraction": "向量表征与检索嵌入",
    "sentence-similarity": "语义相似度与重排",
    "robotics": "具身智能与机器人控制",
    "reinforcement-learning": "强化学习策略控制",
}


def _extract_hf_meta_details(fallback_clean: str) -> tuple[str, list[str]]:
    """Parse Task / Library / SDK / Tags metadata line into readable Chinese overview + features."""
    raw_task = ""
    stack: list[str] = []
    tags: list[str] = []
    skip_tags = {
        "en",
        "zh",
        "safetensors",
        "not-for-all-audiences",
        "endpoints_compatible",
        "region:us",
    }
    for p in (x.strip() for x in fallback_clean.split("|") if x.strip()):
        if p.startswith("Task:"):
            raw_task = p.removeprefix("Task:").strip().lower()
        elif p.startswith(("Library:", "SDK:")):
            val = p.split(":", 1)[1].strip()
            if val:
                stack.append(val)
        elif p.startswith("Tags:"):
            raw_tags = [t.strip() for t in p.removeprefix("Tags:").split(",")]
            tags = [
                t.replace("-", " ")
                for t in raw_tags
                if t and ":" not in t and t.lower() not in skip_tags
            ][:5]

    task_zh = _HF_TASK_ZH.get(raw_task, raw_task.replace("-", " ") if raw_task else "")
    feats: list[str] = []
    if task_zh:
        feats.append(f"核心任务：{task_zh}")
    if stack:
        feats.append(f"运行框架 / SDK：{' / '.join(stack)}")
    if tags:
        feats.append(f"关键能力标签：{', '.join(tags[:4])}")
    return task_zh, feats


def _humanize_hf_structured(ent: CanonicalEntity, fallback_clean: str) -> StructuredContext:
    """Create native-Chinese overview + features when Hugging Face item lacks a prose card."""
    is_space = ent.entity_type == EntityType.SPACE
    meta_prefixes = ("Task:", "SDK:", "Tags:", "Library:")
    if not fallback_clean.startswith(meta_prefixes) and len(fallback_clean) >= 24:
        ov = trim_sentence(fallback_clean, 180)
        return StructuredContext(
            deep_text=fallback_clean[:1200],
            overview=ov,
            features=[],
            core_excerpt=ov,
        )

    task_zh, meta_feats = _extract_hf_meta_details(fallback_clean)
    feats = list(meta_feats)
    if ent.base_model:
        if ent.base_model_relation == "quantized":
            lineage_txt = f"衍生量化/打包版本：基于 {ent.base_model}"
        else:
            lineage_txt = f"模型血缘：基于 {ent.base_model} 微调/适配"
        if lineage_txt not in feats:
            feats.insert(0, lineage_txt)

    likes = int(ent.metrics.get("likes", 0.0))
    downloads = int(ent.metrics.get("downloads", 0.0))
    if likes > 0 or downloads > 0:
        stat_bits: list[str] = []
        if likes > 0:
            stat_bits.append(f"社区喜欢 {likes:,}")
        if downloads > 0:
            stat_bits.append(f"近期下载 {downloads:,}")
        feats.append(f"Hub 热度与采纳：{' · '.join(stat_bits)}")

    if is_space:
        ov = f"Hugging Face 在线交互演示（Space）{f'，用于{task_zh}' if task_zh else ''}。"
    elif ent.base_model_relation == "quantized" and ent.base_model:
        ov = f"基于 {ent.base_model} 的社区量化版本，适合本地低显存推理。"
    elif task_zh:
        ov = f"开源权重模型，用于{task_zh}。"
    else:
        ov = "Hugging Face 开源权重模型，支持本地推理部署与微调。"

    return StructuredContext(
        deep_text=fallback_clean[:1200] or ov,
        overview=ov,
        features=feats[:3],
        core_excerpt=_compose_excerpt(ov, feats[:3]),
    )


def synthesize_local_structured(ent: CanonicalEntity) -> StructuredContext:
    """Zero-HTTP deterministic structuring fallback for entities outside network budget."""
    fallback_clean = clean_rss_boilerplate(ent.description)
    if ent.entity_type == EntityType.PAPER:
        return _extract_paper_structured(ent.description or ent.title)
    if ent.entity_type in {EntityType.MODEL, EntityType.SPACE}:
        return _humanize_hf_structured(ent, fallback_clean)
    if ent.entity_type == EntityType.REPO:
        ov, feats = _extract_repo_lead_structured(fallback_clean)
        if not ov:
            ov = trim_sentence(clean_rss_boilerplate(ent.title), 180)
        if not feats and ent.language:
            lic = (
                f" · {ent.license_name} 协议"
                if ent.license_name and ent.license_name.upper() != "NOASSERTION"
                else ""
            )
            feats = [f"开源项目 · 主力语言 {ent.language}{lic}"]
        elif not feats:
            comm = _format_community_feature(ent)
            if comm:
                feats = [comm]
        return StructuredContext(
            deep_text=fallback_clean[:1200] or ov,
            overview=ov,
            features=feats[:3],
            core_excerpt=_compose_excerpt(ov, feats[:3]),
        )
    if ent.entity_type == EntityType.ARTICLE and "/releases/tag/" in ent.canonical_url:
        return _extract_release_notes_structured(ent.description, ent.title)
    sents = (
        _filter_clean_sentences(fallback_clean)
        if (fallback_clean and not fallback_clean.lower().startswith("tags:"))
        else []
    )
    # Skip ultra-short rhetorical teasers (e.g. "怎么开的？") when a real next sentence exists
    if len(sents) >= 2 and len(sents[0]) < 14:
        sents = sents[1:]
    ov = (
        trim_sentence(sents[0], 180)
        if sents
        else trim_sentence(clean_rss_boilerplate(ent.title), 180)
    )
    feats = [trim_sentence(s, 145) for s in sents[1:4] if not _is_near_duplicate(s, [ov])]
    if not feats:
        comm = _format_community_feature(ent)
        if comm:
            feats = [comm]
    return StructuredContext(
        deep_text=fallback_clean[:1200] or ov,
        overview=ov,
        features=feats[:3],
        core_excerpt=_compose_excerpt(ov, feats[:3]),
    )


def _format_community_feature(ent: CanonicalEntity) -> str | None:
    if ent.community_evidence:
        best: CommunityEvidence = max(ent.community_evidence, key=lambda ev: ev.points)
        plat = {
            Platform.HACKERNEWS: "Hacker News",
            Platform.LOBSTERS: "Lobsters",
            Platform.V2EX: "V2EX",
        }.get(best.platform, best.platform.value)
        return f"{plat} 社区关注：{best.points} 赞 / {best.comments} 条评论"
    if ent.tags:
        return f"涉及方向：{', '.join(ent.tags[:4])}"
    return None


def _extract_hn_item_id(ent: CanonicalEntity) -> str | None:
    """Return numeric HN item ID if entity is an HN discussion or has high-heat HN evidence."""
    if ent.entity_id.startswith("discussion:hn:"):
        cand = ent.entity_id.removeprefix("discussion:hn:").strip()
        if cand.isdigit():
            return cand
    if "news.ycombinator.com/item" in (ent.canonical_url or ""):
        m = _HN_ITEM_ID_URL_RE.search(ent.canonical_url)
        if m:
            return m.group(1)
    return None


def _clean_hn_comment_html(raw_html: str) -> str:
    """Extract a crisp, self-contained takeaway from an HN comment HTML body."""
    if not raw_html or not raw_html.strip():
        return ""
    # Replace paragraph breaks with sentence separators before stripping tags
    normalized = re.sub(r"</?p\b[^>]*>", "\n", raw_html, flags=re.I)
    soup = BeautifulSoup(html.unescape(normalized), "html.parser")
    for a_tag in soup.find_all("a"):
        txt = a_tag.get_text(" ", strip=True)
        if txt.startswith(("http://", "https://")):
            a_tag.replace_with(" ")
    raw_lines = [ln.strip() for ln in soup.get_text("\n").splitlines()]
    # Drop quoted parent lines ("> ...") and bare URL lines
    kept_lines: list[str] = []
    for ln in raw_lines:
        if not ln or ln.startswith(">") or _URL_ONLY_RE.match(ln):
            continue
        cleaned_ln = re.sub(r"https?://\S+", "", ln)
        cleaned_ln = _WS_RE.sub(" ", cleaned_ln).strip()
        if cleaned_ln:
            kept_lines.append(cleaned_ln)
    if not kept_lines:
        return ""
    joined = " ".join(kept_lines)
    joined = re.sub(r"\s+([,.;:!?])", r"\1", joined).strip()
    if len(joined) < 55 or _HN_COMMENT_NOISE_RE.match(joined):
        return ""
    return trim_sentence(joined, 165)


class DeepContentEnricher:
    """Fetches and caches structured overview + features for top ranked candidates."""

    def __init__(self, fetcher: PublicFetchClient) -> None:
        self._fetcher = fetcher

    def _fetch_hn_top_comments(
        self,
        hn_id: str,
        *,
        max_comments: int,
        deadline_monotonic: float,
    ) -> list[str]:
        """Fetch top upvote-ranked root comments via official HN Firebase API."""
        if not hn_id.isdigit() or max_comments <= 0:
            return []
        if time.monotonic() >= deadline_monotonic - 1.5:
            return []
        story_url = f"https://hacker-news.firebaseio.com/v0/item/{hn_id}.json"
        try:
            resp = self._fetcher.get(
                story_url,
                deadline_monotonic=min(deadline_monotonic, time.monotonic() + 4.0),
            )
            if resp.status_code != 200 or not resp.content:
                return []
            story = json.loads(resp.text)
        except Exception:
            return []
        if not isinstance(story, dict):
            return []
        raw_kids = story.get("kids")
        if not isinstance(raw_kids, list) or not raw_kids:
            return []

        kid_ids = [
            str(k)
            for k in raw_kids[: min(8, max_comments * 3 + 2)]
            if isinstance(k, int) or (isinstance(k, str) and k.isdigit())
        ]
        comments: list[str] = []
        for kid in kid_ids:
            if len(comments) >= max_comments or time.monotonic() >= deadline_monotonic - 1.0:
                break
            c_url = f"https://hacker-news.firebaseio.com/v0/item/{kid}.json"
            try:
                c_resp = self._fetcher.get(
                    c_url,
                    deadline_monotonic=min(deadline_monotonic, time.monotonic() + 3.0),
                )
                if c_resp.status_code != 200 or not c_resp.content:
                    continue
                c_data = json.loads(c_resp.text)
            except Exception:
                continue
            if (
                not isinstance(c_data, dict)
                or c_data.get("deleted")
                or c_data.get("dead")
                or c_data.get("type") != "comment"
            ):
                continue
            cleaned = _clean_hn_comment_html(str(c_data.get("text") or ""))
            if not cleaned or _is_noise_sentence(cleaned):
                continue
            if _is_near_duplicate(cleaned, [c.removeprefix(HN_COMMENT_PREFIX) for c in comments]):
                continue
            comments.append(f"{HN_COMMENT_PREFIX}{cleaned}")
        return comments

    def _fetch_repo_readme(
        self, slug: str, deadline_monotonic: float
    ) -> tuple[str, StructuredContext] | None:
        for branch in ("HEAD", "main", "master"):
            url = f"https://raw.githubusercontent.com/{slug}/{branch}/README.md"
            try:
                resp = self._fetcher.get(url, deadline_monotonic=deadline_monotonic)
            except Exception:
                break
            if resp.status_code == 200 and resp.content:
                ctx = extract_readme_structured(resp.text)
                if ctx.overview or ctx.features:
                    return url, ctx
            elif resp.status_code != 404:
                break
        return None

    def _fetch_single_structured(
        self, ent: CanonicalEntity, deadline_monotonic: float
    ) -> tuple[str, StructuredContext]:
        """Return (source_url, StructuredContext) for a single entity."""
        fallback_clean = clean_rss_boilerplate(ent.description)

        if ent.entity_type == EntityType.PAPER:
            ctx = _extract_paper_structured(ent.description)
            return ent.canonical_url, ctx

        if ent.entity_type == EntityType.REPO:
            lead_cjk = sum(1 for ch in fallback_clean if "\u4e00" <= ch <= "\u9fff")
            lead_overview, lead_features = _extract_repo_lead_structured(fallback_clean)

            slug = _extract_github_owner_repo(ent.canonical_url) or (
                ent.title.strip() if "/" in ent.title and " " not in ent.title.strip() else None
            )
            readme_ctx: StructuredContext | None = None
            src_url = ent.canonical_url
            if slug:
                found = self._fetch_repo_readme(slug, deadline_monotonic)
                if found is not None:
                    src_url, readme_ctx = found

            # Prefer native Chinese GitHub description when rich; replace short marketing slogans
            is_short_slogan = len(lead_overview) < 38 or (
                len(fallback_clean) < 42 and lead_cjk < 14
            )
            if lead_cjk >= 14:
                overview = lead_overview
                merged_features = list(lead_features)
                if readme_ctx and len(merged_features) < 2:
                    for rf in readme_ctx.features:
                        if (
                            sum(1 for ch in rf if "\u4e00" <= ch <= "\u9fff") >= 4
                            and not _is_near_duplicate(rf, [overview, *merged_features])
                        ):
                            merged_features.append(rf)
                        if len(merged_features) >= 3:
                            break
                if len(merged_features) < 2 and ent.language:
                    lang_feat = f"主力开发语言 {ent.language}" + (
                        f" · {ent.license_name} 协议"
                        if ent.license_name and ent.license_name.upper() != "NOASSERTION"
                        else ""
                    )
                    if lang_feat not in merged_features:
                        merged_features.append(lang_feat)
            else:
                overview = (
                    (readme_ctx.overview if readme_ctx and readme_ctx.overview else "")
                    if is_short_slogan
                    else lead_overview
                ) or (readme_ctx.overview if readme_ctx else "")
                merged_features = list(lead_features)
                if readme_ctx:
                    if (
                        is_short_slogan
                        and lead_overview
                        and not _is_near_duplicate(lead_overview, [overview])
                    ):
                        pass
                    for rf in [readme_ctx.overview, *readme_ctx.features]:
                        if not rf or _is_near_duplicate(rf, [overview, *merged_features]):
                            continue
                        merged_features.append(trim_sentence(rf, 145))
                        if len(merged_features) >= 3:
                            break
                if not overview:
                    overview = trim_sentence(fallback_clean or ent.title, 180)

            merged_deep = (
                f"Repo summary: {fallback_clean}\nREADME: {readme_ctx.deep_text}"
                if (readme_ctx and fallback_clean)
                else (readme_ctx.deep_text if readme_ctx else fallback_clean[:1200])
            )
            dedup_feats: list[str] = []
            for f in merged_features:
                if (
                    f
                    and not _is_terse_feature_stub(f)
                    and not _is_near_duplicate(f, [overview, *dedup_feats])
                ):
                    dedup_feats.append(f)
            if not dedup_feats:
                if ent.language:
                    lic = (
                        f" · {ent.license_name} 协议"
                        if ent.license_name and ent.license_name.upper() != "NOASSERTION"
                        else ""
                    )
                    dedup_feats.append(f"开源项目 · 主力语言 {ent.language}{lic}")
                else:
                    comm = _format_community_feature(ent)
                    if comm:
                        dedup_feats.append(comm)
            feats = dedup_feats[:3]
            return src_url, StructuredContext(
                deep_text=merged_deep[:2200],
                overview=overview,
                features=feats,
                core_excerpt=_compose_excerpt(overview, feats),
            )

        if ent.entity_type in {EntityType.MODEL, EntityType.SPACE}:
            hf_id = ent.entity_id.removeprefix("model:hf:").removeprefix("space:hf:")
            url = (
                f"https://huggingface.co/spaces/{hf_id}/raw/main/README.md"
                if ent.entity_type == EntityType.SPACE
                else f"https://huggingface.co/{hf_id}/raw/main/README.md"
            )
            label = "Space Card" if ent.entity_type == EntityType.SPACE else "Model Card"
            _, meta_feats = _extract_hf_meta_details(fallback_clean)
            try:
                resp = self._fetcher.get(url, deadline_monotonic=deadline_monotonic)
                if resp.status_code == 200 and resp.content:
                    ctx = extract_readme_structured(resp.text)
                    if ctx.overview or ctx.features:
                        feats = list(ctx.features)
                        for mf in meta_feats:
                            if len(feats) >= 3:
                                break
                            if not _is_near_duplicate(mf, [ctx.overview, *feats]):
                                feats.append(mf)
                        merged_deep = (
                            f"{label} meta: {fallback_clean}\n{label}: {ctx.deep_text}"
                            if fallback_clean
                            else ctx.deep_text
                        )
                        return url, StructuredContext(
                            deep_text=merged_deep[:2200],
                            overview=ctx.overview or trim_sentence(fallback_clean, 180),
                            features=feats[:3],
                            core_excerpt=_compose_excerpt(ctx.overview, feats[:3]),
                        )
            except Exception:
                pass
            return ent.canonical_url, _humanize_hf_structured(ent, fallback_clean)

        if ent.entity_type == EntityType.DISCUSSION:
            hn_id = _extract_hn_item_id(ent)
            hn_pts = float(ent.metrics.get("points", 0.0))
            hn_cmts = float(ent.metrics.get("num_comments", 0.0))
            is_ask_or_tell = ent.title.strip().lower().startswith(("ask hn:", "tell hn:"))
            target = (ent.target_url or "").strip()
            ext_ctx: tuple[str, StructuredContext] | None = None

            if target.startswith("https://"):
                gh_slug = _extract_github_owner_repo(target)
                if gh_slug:
                    found = self._fetch_repo_readme(gh_slug, deadline_monotonic)
                    if found is not None:
                        src_url, ctx = found
                        ext_ctx = (
                            src_url,
                            StructuredContext(
                                deep_text=ctx.deep_text[:2000],
                                overview=ctx.overview or trim_sentence(ent.title, 180),
                                features=ctx.features[:3],
                                core_excerpt=ctx.core_excerpt,
                            ),
                        )
                if ext_ctx is None:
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
                                ctx = extract_article_structured(resp.text)
                                if len(ctx.overview) >= 24:
                                    ext_ctx = (target, ctx)
                        except Exception:
                            pass

            if ext_ctx is not None:
                src_url, ctx = ext_ctx
                # Enrich high-discussion external-link HN threads with top 2 community reactions
                if hn_id and hn_pts >= 150.0 and hn_cmts >= 40.0:
                    hn_comments = self._fetch_hn_top_comments(
                        hn_id, max_comments=2, deadline_monotonic=deadline_monotonic
                    )
                    if hn_comments:
                        merged_feats = [
                            *ctx.features[:1],
                            *hn_comments[:2],
                        ][:3]
                        merged_deep = (
                            f"{ctx.deep_text[:1400]}\nTop HN Comments:\n" + "\n".join(hn_comments)
                        )
                        return src_url, StructuredContext(
                            deep_text=merged_deep[:2200],
                            overview=ctx.overview,
                            features=merged_feats,
                            core_excerpt=_compose_excerpt(ctx.overview, merged_feats),
                        )
                return src_url, ctx

            # Self-post (Ask HN / Tell HN) or fallback without external article
            is_tags_meta = fallback_clean.lower().startswith("tags:")
            sents = (
                _filter_clean_sentences(fallback_clean)
                if (fallback_clean and not is_tags_meta)
                else []
            )
            ov = (
                trim_sentence(sents[0], 180)
                if sents
                else trim_sentence(clean_rss_boilerplate(ent.title), 180)
            )
            hn_comments: list[str] = []
            if hn_id and (
                (hn_pts >= 60.0 and hn_cmts >= 15.0) or (is_ask_or_tell and hn_cmts >= 10.0)
            ):
                hn_comments = self._fetch_hn_top_comments(
                    hn_id, max_comments=3, deadline_monotonic=deadline_monotonic
                )
            if hn_comments:
                feats = hn_comments[:3]
                deep_body = (
                    f"{fallback_clean[:900]}\nTop HN Comments:\n" + "\n".join(hn_comments)
                ).strip()
                return ent.canonical_url, StructuredContext(
                    deep_text=deep_body[:2200],
                    overview=ov,
                    features=feats,
                    core_excerpt=_compose_excerpt(ov, feats),
                )
            feats = [trim_sentence(s, 145) for s in sents[1:3]]
            if is_tags_meta:
                raw_tags = fallback_clean[5:].strip()
                if raw_tags:
                    feats.append(f"涉及方向：{raw_tags}")
            if not feats:
                comm = _format_community_feature(ent)
                if comm:
                    feats.append(comm)
            return ent.canonical_url, StructuredContext(
                deep_text=fallback_clean[:1200] or ov,
                overview=ov,
                features=feats[:3],
                core_excerpt=_compose_excerpt(ov, feats[:3]),
            )

        if ent.entity_type == EntityType.ARTICLE:
            if "/releases/tag/" in ent.canonical_url:
                return ent.canonical_url, _extract_release_notes_structured(
                    ent.description, ent.title
                )
            art_ctx: StructuredContext | None = None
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
                        ctx = extract_article_structured(resp.text)
                        if len(ctx.overview) >= 24:
                            art_ctx = ctx
                except Exception:
                    pass
            if art_ctx is None:
                sents = _filter_clean_sentences(fallback_clean) if fallback_clean else []
                if len(sents) >= 2 and len(sents[0]) < 14:
                    sents = sents[1:]
                ov = (
                    trim_sentence(sents[0], 180)
                    if sents
                    else trim_sentence(clean_rss_boilerplate(ent.title), 180)
                )
                feats = [
                    trim_sentence(s, 145) for s in sents[1:4] if not _is_near_duplicate(s, [ov])
                ]
                art_ctx = StructuredContext(
                    deep_text=fallback_clean[:1600] or ov,
                    overview=ov,
                    features=feats[:3],
                    core_excerpt=_compose_excerpt(ov, feats[:3]),
                )

            # Append 1 top HN comment when a major article sparked heavy HN discussion
            hn_evs = [
                ev
                for ev in ent.community_evidence
                if ev.platform == Platform.HACKERNEWS
                and ev.points >= 200
                and ev.comments >= 50
                and ev.discussion_id.isdigit()
            ]
            if hn_evs:
                top_ev = max(hn_evs, key=lambda ev: ev.points)
                hn_comments = self._fetch_hn_top_comments(
                    top_ev.discussion_id, max_comments=1, deadline_monotonic=deadline_monotonic
                )
                if hn_comments:
                    merged_feats = [*art_ctx.features[:2], hn_comments[0]][:3]
                    merged_deep = f"{art_ctx.deep_text[:1600]}\nTop HN Comments:\n{hn_comments[0]}"
                    return ent.canonical_url, StructuredContext(
                        deep_text=merged_deep[:2200],
                        overview=art_ctx.overview,
                        features=merged_feats,
                        core_excerpt=_compose_excerpt(art_ctx.overview, merged_feats),
                    )
            return ent.canonical_url, art_ctx

        ov = trim_sentence(fallback_clean or ent.title, 180)
        return ent.canonical_url, StructuredContext(
            deep_text=fallback_clean[:1200] or ov,
            overview=ov,
            features=[],
            core_excerpt=ov,
        )

    def enrich_candidates(
        self,
        *,
        candidates: list[CanonicalEntity],
        store: SqliteStore,
        as_of_utc: datetime,
        deadline_seconds: float = 35.0,
        cache_hours: int = 72,
    ) -> DeepContextResult:
        """Fetch or load structured context (overview + features + deep_text) with cache."""
        if as_of_utc.tzinfo is None:
            as_of_utc = as_of_utc.replace(tzinfo=UTC)
        cutoff = as_of_utc - timedelta(hours=cache_hours)

        deep_text_by_id: dict[str, str] = {}
        core_excerpt_by_id: dict[str, str] = {}
        overview_by_id: dict[str, str] = {}
        features_by_id: dict[str, list[str]] = {}
        to_fetch: list[CanonicalEntity] = []
        cached_count = 0

        # Check SQLite v3 structured cache on the main thread before concurrent fetching
        for ent in candidates:
            hit = store.get_structured_content_cache(
                entity_id=ent.entity_id,
                min_fetched_at_utc=cutoff,
                expected_version=EXTRACTOR_VERSION,
            )
            if hit is not None and (hit[1].strip() or hit[3].strip()):
                deep_text_by_id[ent.entity_id] = hit[0]
                overview_by_id[ent.entity_id] = hit[1]
                features_by_id[ent.entity_id] = hit[2]
                core_excerpt_by_id[ent.entity_id] = hit[3]
                cached_count += 1
            else:
                to_fetch.append(ent)

        if not to_fetch:
            return DeepContextResult(
                deep_text_by_id=deep_text_by_id,
                core_excerpt_by_id=core_excerpt_by_id,
                overview_by_id=overview_by_id,
                features_by_id=features_by_id,
                fetched_count=0,
                cached_count=cached_count,
            )

        deadline = time.monotonic() + deadline_seconds
        fetched_records: list[tuple[str, str, StructuredContext]] = []
        max_workers = max(1, min(6, len(to_fetch)))

        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            fut_map = {
                pool.submit(self._fetch_single_structured, ent, deadline): ent for ent in to_fetch
            }
            for fut in as_completed(fut_map):
                ent = fut_map[fut]
                try:
                    src_url, ctx = fut.result()
                except Exception:
                    cleaned = clean_rss_boilerplate(ent.description)
                    ov = trim_sentence(cleaned or clean_rss_boilerplate(ent.title), 180)
                    ctx = StructuredContext(
                        deep_text=cleaned[:1200] or ov,
                        overview=ov,
                        features=[],
                        core_excerpt=ov,
                        fetched_ok=False,
                    )
                    src_url = ent.canonical_url
                deep_text_by_id[ent.entity_id] = ctx.deep_text
                overview_by_id[ent.entity_id] = ctx.overview
                features_by_id[ent.entity_id] = ctx.features
                core_excerpt_by_id[ent.entity_id] = ctx.core_excerpt
                if ctx.fetched_ok and (ctx.overview or ctx.core_excerpt):
                    fetched_records.append((ent.entity_id, src_url, ctx))

        for eid, src_url, ctx in fetched_records:
            store.put_structured_content_cache(
                entity_id=eid,
                source_url=src_url,
                deep_text=ctx.deep_text,
                overview=ctx.overview,
                features=ctx.features,
                core_excerpt=ctx.core_excerpt,
                fetched_at_utc=as_of_utc,
                extractor_version=EXTRACTOR_VERSION,
            )

        return DeepContextResult(
            deep_text_by_id=deep_text_by_id,
            core_excerpt_by_id=core_excerpt_by_id,
            overview_by_id=overview_by_id,
            features_by_id=features_by_id,
            fetched_count=len(fetched_records),
            cached_count=cached_count,
        )
