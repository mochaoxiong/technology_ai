"""Typed entity identity resolution, alias upgrades/conflicts, relations, and resonance."""

from __future__ import annotations

import hashlib
import re
import urllib.parse
from dataclasses import dataclass
from datetime import UTC, datetime

from tech_radar.ingest.huggingface import split_arxiv_id
from tech_radar.models import (
    CanonicalEntity,
    CommunityEvidence,
    EntityAlias,
    EntityRelation,
    EntityType,
    MetricObservation,
    Platform,
    RawRecord,
    SlugUpgrade,
)

_TRACKING_PARAMS = frozenset(
    {
        "utm_source",
        "utm_medium",
        "utm_campaign",
        "utm_term",
        "utm_content",
        "fbclid",
        "gclid",
        "mc_cid",
        "mc_eid",
        "ref",
        "si",
    }
)
_GITHUB_REPO_RE = re.compile(
    r"^/([^/]+)/([^/]+?)(?:\.git)?(?:/(?:tree|blob)/(?:main|master|HEAD))?/?$", re.I
)
_GITHUB_SLUG_URL_RE = re.compile(
    r"^/([^/]+)/([^/]+?)(?:\.git)?(?:/(?:tree|blob|releases|commits|issues|pulls|discussions|readme)(?:/.*)?)?/?$",
    re.I,
)
_ARXIV_PATH_RE = re.compile(r"^/(?:abs|pdf|html)/([^/]+?)(?:\.pdf)?$", re.I)
_HF_PAPER_PATH_RE = re.compile(r"^/papers/([^/]+?)/?$", re.I)
_TOKEN_RE = re.compile(r"[a-z0-9]{2,}", re.I)
_EXCLUDED_GH_SLUG_OWNERS = frozenset(
    {
        "topics",
        "trending",
        "explore",
        "search",
        "orgs",
        "users",
        "sponsors",
        "settings",
        "marketplace",
        "features",
        "about",
        "pricing",
        "security",
        "enterprise",
        "gist",
        "notifications",
        "login",
        "signup",
    }
)
CUMULATIVE_VELOCITY_METRICS = frozenset(
    {"stars_total", "upvotes", "likes", "points", "reactions"}
)
_HF_PACKAGING_SUFFIX_RE = re.compile(
    r"(?:[-_.]?(?:gguf|fp8|fp4|nvfp4|int4|int8|awq|gptq|exl2|exl3|mlx|bnb[-_]?4bit|imatrix|"
    r"gsq|rco|abliterated|uncensored|obliterated|heretic|unbound|distilled|comfy|comfyui|dynamic))+$",
    re.I,
)
_HF_PACKAGING_TAGS = frozenset(
    {"gguf", "awq", "gptq", "exl2", "mlx", "fp8", "bnb", "bitsandbytes"}
)


def infer_hf_base_model_lineage(
    model_id: str, tags: list[str]
) -> tuple[str | None, str | None]:
    """Extract (base_model_id_lower, relation) from HF Hub tags and model naming conventions."""
    explicit_rel: str | None = None
    base_candidates: list[str] = []
    low_tags = {t.lower() for t in tags}

    for raw_tag in tags:
        if not raw_tag.startswith("base_model:"):
            continue
        rest = raw_tag[len("base_model:") :].strip()
        if not rest:
            continue
        for rel_prefix in ("quantized:", "finetune:", "adapter:", "merge:"):
            if rest.lower().startswith(rel_prefix):
                explicit_rel = rel_prefix[:-1]
                target = rest[len(rel_prefix) :].strip().lower()
                if "/" in target:
                    base_candidates.insert(0, target)
                break
        else:
            target = rest.lower()
            if "/" in target:
                base_candidates.append(target)

    low_mid = model_id.strip().lower()
    base_id = next((c for c in base_candidates if c != low_mid), None)
    if base_id is None:
        return None, None

    if explicit_rel in {"quantized", "adapter", "merge"}:
        return base_id, explicit_rel

    # Distinguish packaging/quantization/abliteration re-uploads from genuine task fine-tunes
    model_leaf = low_mid.split("/", 1)[-1]
    base_leaf = base_id.split("/", 1)[-1]
    stripped_leaf = _HF_PACKAGING_SUFFIX_RE.sub("", model_leaf).strip("-_.")
    has_pkg_tag = bool(low_tags & _HF_PACKAGING_TAGS)
    has_pkg_suffix = bool(_HF_PACKAGING_SUFFIX_RE.search(model_leaf))

    if has_pkg_tag or has_pkg_suffix or stripped_leaf == base_leaf:
        return base_id, "quantized"
    return base_id, explicit_rel or "finetune"


@dataclass
class IdentityResolutionResult:
    entities: list[CanonicalEntity]
    alias_updates: list[EntityAlias]
    slug_upgrades: list[SlugUpgrade]
    relations: list[EntityRelation]
    observations: list[MetricObservation]
    conflicts: list[str]


def canonicalize_url(url: str) -> str:
    try:
        p = urllib.parse.urlparse(url.strip())
    except Exception:
        return url.strip()
    scheme = (p.scheme or "https").lower()
    host = (p.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    port = f":{p.port}" if p.port and p.port not in (80, 443) else ""
    path = p.path or "/"
    if len(path) > 1 and path.endswith("/"):
        path = path.rstrip("/")

    if host == "github.com":
        m = _GITHUB_REPO_RE.match(path)
        if m:
            owner, repo = m.group(1), m.group(2)
            return f"https://github.com/{owner}/{repo}"
    if host == "arxiv.org":
        m = _ARXIV_PATH_RE.match(path)
        if m:
            base_id, _ = split_arxiv_id(m.group(1))
            if base_id:
                return f"https://arxiv.org/abs/{base_id}"
    if host == "huggingface.co":
        m = _HF_PAPER_PATH_RE.match(path)
        if m:
            base_id, _ = split_arxiv_id(m.group(1))
            if base_id:
                return f"https://huggingface.co/papers/{base_id}"

    q_items = urllib.parse.parse_qsl(p.query, keep_blank_values=False)
    filtered_q = [
        (k, v)
        for k, v in q_items
        if k.lower() not in _TRACKING_PARAMS and not k.lower().startswith("utm_")
    ]
    query = urllib.parse.urlencode(sorted(filtered_q))
    return urllib.parse.urlunparse((scheme, f"{host}{port}", path, "", query, ""))


def extract_github_slug_from_url(url: str | None) -> str | None:
    if not url:
        return None
    try:
        p = urllib.parse.urlparse(url.strip())
    except Exception:
        return None
    if (p.hostname or "").lower() not in {"github.com", "www.github.com"}:
        return None
    m = _GITHUB_SLUG_URL_RE.match(p.path or "")
    if not m:
        return None
    owner, repo = m.group(1), m.group(2)
    if owner.lower() in _EXCLUDED_GH_SLUG_OWNERS:
        return None
    return f"{owner}/{repo}"


def extract_arxiv_from_url(url: str | None) -> str | None:
    if not url:
        return None
    try:
        p = urllib.parse.urlparse(url.strip())
    except Exception:
        return None
    host = (p.hostname or "").lower()
    if host in {"arxiv.org", "www.arxiv.org", "export.arxiv.org"}:
        m = _ARXIV_PATH_RE.match(p.path or "")
        if m:
            base, _ = split_arxiv_id(m.group(1))
            return base
    if host in {"huggingface.co", "www.huggingface.co"}:
        m = _HF_PAPER_PATH_RE.match(p.path or "")
        if m:
            base, _ = split_arxiv_id(m.group(1))
            return base
    return None


def _simhash64(text: str) -> int:
    tokens = _TOKEN_RE.findall(text.lower())
    if not tokens:
        return 0
    weights = [0] * 64
    for tok in tokens:
        h = int(hashlib.blake2b(tok.encode("utf-8"), digest_size=8).hexdigest(), 16)
        for i in range(64):
            weights[i] += 1 if (h >> i) & 1 else -1
    out = 0
    for i in range(64):
        if weights[i] >= 0:
            out |= 1 << i
    return out


def _hamming(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def _jaccard_tokens(a: str, b: str) -> float:
    sa = set(_TOKEN_RE.findall(a.lower()))
    sb = set(_TOKEN_RE.findall(b.lower()))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def _metric_unit(metric_name: str) -> str:
    if metric_name == "stars_total":
        return "stars"
    if metric_name == "stars_24h":
        return "stars_24h"
    if metric_name == "stars_7d":
        return "stars_7d"
    if metric_name in {
        "forks",
        "upvotes",
        "likes",
        "downloads",
        "points",
        "num_comments",
        "reactions",
    }:
        return metric_name
    return "score"


_TITLE_MATCH_STOPWORDS = frozenset(
    {
        "the", "and", "for", "with", "from", "this", "that", "into", "over", "your", "our",
        "new", "how", "why", "what", "when", "where", "are", "was", "has", "have", "can",
        "will", "all", "more", "using", "introducing", "announcing", "meet", "blog", "post",
        "show", "ask", "tell", "news", "release", "releases", "update", "pushing", "frontier",
        "natural", "open", "source", "model", "models", "agent", "agents",
    }
)


def _distinctive_title_tokens(title: str) -> set[str]:
    low = re.sub(r"[^a-z0-9]+", " ", (title or "").lower())
    return {
        tok
        for tok in low.split()
        if (len(tok) >= 3 or (len(tok) == 2 and any(c.isdigit() for c in tok)))
        and tok not in _TITLE_MATCH_STOPWORDS
    }


def _find_title_matched_article(
    disc_ent: CanonicalEntity,
    entities_by_id: dict[str, CanonicalEntity],
) -> str | None:
    """Link a HN/Lobsters discussion to its official RSS article when hosts mirror
    (e.g. blog.google vs deepmind.google) using strict distinctive-token containment."""
    disc_toks = _distinctive_title_tokens(disc_ent.title)
    if len(disc_toks) < 3:
        return None
    disc_ts = disc_ent.published_at_utc or disc_ent.event_at_utc or disc_ent.activity_at_utc
    best_eid: str | None = None
    best_score = 0.0
    for eid, cand in entities_by_id.items():
        if cand.entity_type != EntityType.ARTICLE:
            continue
        cand_ts = cand.published_at_utc or cand.event_at_utc or cand.activity_at_utc
        if abs((disc_ts.astimezone(UTC) - cand_ts.astimezone(UTC)).total_seconds()) > 72 * 3600:
            continue
        art_toks = _distinctive_title_tokens(cand.title)
        if len(art_toks) < 3:
            continue
        shared = disc_toks & art_toks
        if len(shared) < 3:
            continue
        containment = len(shared) / min(len(disc_toks), len(art_toks))
        jaccard = len(shared) / len(disc_toks | art_toks)
        if containment >= 0.75 or jaccard >= 0.55:
            score = containment + (0.2 if cand.is_frontier_source else 0.0) + jaccard * 0.2
            if score > best_score:
                best_score = score
                best_eid = eid
    return best_eid


def resolve_identities(
    records: list[RawRecord],
    existing_aliases: dict[str, list[EntityAlias]],
    as_of_utc: datetime,
) -> IdentityResolutionResult:
    """Resolve typed entities, slug->ghid upgrades, and slug reuse conflicts deterministically."""
    # Deterministic pre-sort: non-discussions before discussions, ghid repos before slug-only repos
    sorted_records = sorted(
        records,
        key=lambda r: (
            1 if r.entity_type == EntityType.DISCUSSION else 0,
            0 if r.github_id is not None else 1,
            r.platform.value,
            r.source_name,
            r.source_record_id,
            r.url,
        ),
    )

    # Mutable view of active alias bindings for this resolution pass
    active_alias_target: dict[str, EntityAlias] = {}
    for alias_key, items in existing_aliases.items():
        active_items = [a for a in items if a.active]
        if active_items:
            best = max(active_items, key=lambda a: a.bound_at_utc)
            active_alias_target[alias_key] = best

    entities_by_id: dict[str, CanonicalEntity] = {}
    url_to_entity_id: dict[str, str] = {}
    alias_updates_map: dict[tuple[str, str], EntityAlias] = {}
    slug_upgrades_map: dict[tuple[str, str], SlugUpgrade] = {}
    relations_set: set[tuple[str, str, str]] = set()
    conflicts: list[str] = []

    def _record_alias(
        alias_key: str, canonical_id: str, active: bool, created_at: datetime | None
    ) -> None:
        al = EntityAlias(
            alias_key=alias_key,
            canonical_id=canonical_id,
            active=active,
            bound_at_utc=as_of_utc,
            created_at_utc=created_at,
        )
        alias_updates_map[(alias_key, canonical_id)] = al
        if active:
            active_alias_target[alias_key] = al

    def _resolve_repo_id(rec: RawRecord) -> str:
        slug = (
            rec.github_slug or extract_github_slug_from_url(rec.url) or rec.source_record_id
        ).strip("/")
        alias_key = f"repo:slug:{slug.lower()}"
        existing = active_alias_target.get(alias_key)

        if rec.github_id is not None:
            ghid_id = f"repo:ghid:{rec.github_id}"
            if existing is not None:
                if existing.canonical_id == ghid_id:
                    _record_alias(alias_key, ghid_id, True, rec.created_at_utc)
                elif existing.canonical_id.startswith("repo:slug:"):
                    # Legitimate slug-only -> ghid upgrade (verify created_at compatibility)
                    compatible = True
                    if existing.created_at_utc and rec.created_at_utc:
                        diff_s = abs((existing.created_at_utc - rec.created_at_utc).total_seconds())
                        if diff_s > 86400:
                            compatible = False
                    if compatible:
                        _record_alias(
                            alias_key, existing.canonical_id, False, existing.created_at_utc
                        )
                        _record_alias(alias_key, ghid_id, True, rec.created_at_utc)
                        slug_upgrades_map[(existing.canonical_id, ghid_id)] = SlugUpgrade(
                            old_entity_id=existing.canonical_id,
                            new_entity_id=ghid_id,
                            slug_alias_key=alias_key,
                        )
                        if existing.canonical_id in entities_by_id:
                            old_ent = entities_by_id.pop(existing.canonical_id)
                            entities_by_id[ghid_id] = old_ent.model_copy(
                                update={"entity_id": ghid_id}
                            )
                    else:
                        _record_alias(
                            alias_key, existing.canonical_id, False, existing.created_at_utc
                        )
                        _record_alias(alias_key, ghid_id, True, rec.created_at_utc)
                        conflicts.append(
                            f"slug_reuse_conflict:{alias_key}({existing.canonical_id}->{ghid_id})"
                        )
                elif (
                    existing.canonical_id.startswith("repo:ghid:")
                    and existing.canonical_id != ghid_id
                ):
                    # Slug reuse conflict: NEVER inherit old ghid observations!
                    _record_alias(alias_key, existing.canonical_id, False, existing.created_at_utc)
                    _record_alias(alias_key, ghid_id, True, rec.created_at_utc)
                    conflicts.append(
                        f"slug_reuse_conflict:{alias_key}({existing.canonical_id}->{ghid_id})"
                    )
            else:
                _record_alias(alias_key, ghid_id, True, rec.created_at_utc)
            return ghid_id

        # Slug-only record (e.g. GitHub Trending)
        if existing is not None:
            return existing.canonical_id
        slug_id = alias_key
        _record_alias(alias_key, slug_id, True, rec.created_at_utc)
        return slug_id

    def _resolve_non_discussion_id(rec: RawRecord) -> tuple[str, str]:
        canon_url = canonicalize_url(rec.url)
        if rec.entity_type == EntityType.REPO:
            return _resolve_repo_id(rec), canon_url
        if rec.entity_type == EntityType.PAPER:
            arxiv_base = rec.arxiv_id or extract_arxiv_from_url(canon_url)
            if arxiv_base:
                base, _ = split_arxiv_id(arxiv_base)
                return (
                    f"paper:arxiv:{base or arxiv_base}",
                    f"https://arxiv.org/abs/{base or arxiv_base}",
                )
            digest = hashlib.sha256(canon_url.encode("utf-8")).hexdigest()[:16]
            return f"paper:url:{digest}", canon_url
        if rec.entity_type == EntityType.MODEL:
            mid = (rec.hf_model_id or rec.source_record_id).lower()
            return f"model:hf:{mid}", canon_url
        if rec.entity_type == EntityType.SPACE:
            sid = (rec.hf_model_id or rec.source_record_id).lower()
            return f"space:hf:{sid}", canon_url
        if rec.entity_type == EntityType.POST:
            tid = rec.x_tweet_id or rec.source_record_id
            return f"post:x:{tid}", canon_url
        digest = hashlib.sha256(canon_url.encode("utf-8")).hexdigest()[:16]
        return f"article:url:{digest}", canon_url

    # Pass 1: all non-discussion records
    pending_discussions: list[RawRecord] = []
    pending_grounded_articles: list[tuple[str, str, RawRecord]] = []
    for rec in sorted_records:
        if rec.entity_type == EntityType.DISCUSSION:
            pending_discussions.append(rec)
            continue

        eid, canon_url = _resolve_non_discussion_id(rec)
        event_at = _infer_event_at(rec)
        activity_at = rec.updated_at_utc or event_at or rec.fetched_at_utc
        repo_slug_alias: str | None = None
        if rec.entity_type == EntityType.REPO:
            raw_slug = (
                rec.github_slug or extract_github_slug_from_url(rec.url) or rec.source_record_id
            ).strip("/")
            if "/" in raw_slug:
                repo_slug_alias = f"repo:slug:{raw_slug.lower()}"

        if eid not in entities_by_id:
            ent = CanonicalEntity(
                entity_id=eid,
                entity_type=rec.entity_type,
                canonical_url=canon_url,
                target_url=rec.target_url,
                slug_alias=repo_slug_alias,
                title=rec.title.strip(),
                description=rec.description.strip(),
                authors=list(dict.fromkeys(rec.authors)),
                tags=list(dict.fromkeys(rec.tags)),
                language=rec.language,
                license_name=rec.license_name,
                created_at_utc=rec.created_at_utc,
                published_at_utc=rec.published_at_utc,
                event_at_utc=event_at,
                activity_at_utc=activity_at,
                last_seen_utc=as_of_utc,
                platforms=[rec.platform],
                resonance_count=1,
                source_names=[rec.source_name],
                is_frontier_source=rec.is_frontier_source,
                domain_hints=[rec.domain_hint] if rec.domain_hint else [],
                latest_arxiv_version=rec.arxiv_version,
                metrics=dict(rec.metrics),
            )
            entities_by_id[eid] = ent
        else:
            ent = entities_by_id[eid]
            if repo_slug_alias and not ent.slug_alias:
                ent.slug_alias = repo_slug_alias
            if rec.target_url and not ent.target_url:
                ent.target_url = rec.target_url
            if rec.platform not in ent.platforms:
                ent.platforms.append(rec.platform)
                ent.platforms.sort(key=lambda p: p.value)
            ent.resonance_count = len(ent.platforms)
            if rec.source_name not in ent.source_names:
                ent.source_names.append(rec.source_name)
                ent.source_names.sort()
            if len(rec.description.strip()) > len(ent.description):
                ent.description = rec.description.strip()
            if rec.title.strip() and (
                len(rec.title.strip()) > len(ent.title) and ent.entity_type == EntityType.PAPER
            ):
                ent.title = rec.title.strip()
            for a in rec.authors:
                if a not in ent.authors:
                    ent.authors.append(a)
            for t in rec.tags:
                if t not in ent.tags:
                    ent.tags.append(t)
            ent.language = ent.language or rec.language
            ent.license_name = ent.license_name or rec.license_name
            ent.is_frontier_source = ent.is_frontier_source or rec.is_frontier_source
            if rec.domain_hint and rec.domain_hint not in ent.domain_hints:
                ent.domain_hints.append(rec.domain_hint)
            if rec.created_at_utc and (
                ent.created_at_utc is None or rec.created_at_utc < ent.created_at_utc
            ):
                ent.created_at_utc = rec.created_at_utc
            if rec.published_at_utc and (
                ent.published_at_utc is None or rec.published_at_utc < ent.published_at_utc
            ):
                ent.published_at_utc = rec.published_at_utc
            if event_at and (ent.event_at_utc is None or event_at < ent.event_at_utc):
                ent.event_at_utc = event_at
            if activity_at > ent.activity_at_utc:
                ent.activity_at_utc = activity_at
            if rec.arxiv_version is not None:
                ent.latest_arxiv_version = max(ent.latest_arxiv_version or 0, rec.arxiv_version)
            # Prefer canonical arxiv URL when merged with HF daily paper
            if eid.startswith("paper:arxiv:") and "arxiv.org/abs/" in canon_url:
                ent.canonical_url = canon_url
            elif eid.startswith("repo:ghid:") and "github.com/" in rec.url:
                ent.canonical_url = canonicalize_url(rec.url)
            for mname, mval in rec.metrics.items():
                if mname not in ent.metrics or mval > ent.metrics[mname]:
                    ent.metrics[mname] = mval

        # Register URL lookups for discussion linking (case-normalized fallback for GitHub URLs)
        url_to_entity_id[canon_url] = eid
        url_to_entity_id[canon_url.lower()] = eid
        raw_canon = canonicalize_url(rec.url)
        url_to_entity_id[raw_canon] = eid
        url_to_entity_id[raw_canon.lower()] = eid
        if eid.startswith("paper:arxiv:"):
            base_id = eid.split("paper:arxiv:", 1)[1]
            url_to_entity_id[f"https://arxiv.org/abs/{base_id}"] = eid
            url_to_entity_id[f"https://huggingface.co/papers/{base_id}"] = eid

        if ent.entity_type == EntityType.MODEL:
            b_id, b_rel = infer_hf_base_model_lineage(ent.title, ent.tags)
            if b_id:
                ent.base_model = b_id
                ent.base_model_relation = b_rel

        # Linked GitHub repo relation (ONLY relation, NEVER merge paper & repo!)
        if rec.linked_github_url:
            linked_slug = extract_github_slug_from_url(rec.linked_github_url)
            if linked_slug:
                alias_k = f"repo:slug:{linked_slug.lower()}"
                bound = active_alias_target.get(alias_k)
                target_id = bound.canonical_id if bound is not None else alias_k
                relations_set.add((eid, "references_repo", target_id))

        if rec.entity_type == EntityType.ARTICLE and rec.target_url:
            pending_grounded_articles.append((eid, canon_url, rec))

    def _lookup_target_entity_id(norm_target: str) -> str | None:
        target_eid = url_to_entity_id.get(norm_target) or url_to_entity_id.get(
            norm_target.lower()
        )
        if target_eid is None:
            ax = extract_arxiv_from_url(norm_target)
            if ax and f"paper:arxiv:{ax}" in entities_by_id:
                target_eid = f"paper:arxiv:{ax}"
        if target_eid is None:
            gs = extract_github_slug_from_url(norm_target)
            if gs:
                ak = f"repo:slug:{gs.lower()}"
                bound = active_alias_target.get(ak)
                cand = bound.canonical_id if bound is not None else ak
                if cand in entities_by_id:
                    target_eid = cand
        return target_eid

    def _attach_to_known_target(
        source_eid: str,
        target_eid: str,
        discussion_id: str,
        discussion_url: str,
        rec: RawRecord,
        *,
        add_discusses_relation: bool = True,
    ) -> str | None:
        if target_eid == source_eid or target_eid not in entities_by_id:
            return None
        target = entities_by_id[target_eid]
        if add_discusses_relation:
            relations_set.add((source_eid, "discusses", target_eid))
        pts_val = rec.metrics.get("points", rec.metrics.get("reactions", 0.0))
        ev = CommunityEvidence(
            platform=rec.platform,
            discussion_id=discussion_id,
            title=rec.title.strip(),
            discussion_url=discussion_url,
            points=int(pts_val),
            comments=int(rec.metrics.get("num_comments", 0)),
            created_at_utc=rec.published_at_utc,
        )
        if not any(
            existing_ev.platform == ev.platform and existing_ev.discussion_id == ev.discussion_id
            for existing_ev in target.community_evidence
        ):
            target.community_evidence.append(ev)
        if rec.platform not in target.platforms:
            target.platforms.append(rec.platform)
            target.platforms.sort(key=lambda p: p.value)
            target.resonance_count = len(target.platforms)
        return target_eid

    def _attach_community_target(
        source_eid: str,
        discussion_id: str,
        discussion_url: str,
        rec: RawRecord,
        *,
        add_discusses_relation: bool = True,
    ) -> str | None:
        if not rec.target_url:
            return None
        norm_target = canonicalize_url(rec.target_url)
        target_eid = _lookup_target_entity_id(norm_target)
        if target_eid is None:
            return None
        return _attach_to_known_target(
            source_eid,
            target_eid,
            discussion_id,
            discussion_url,
            rec,
            add_discusses_relation=add_discusses_relation,
        )

    # Pass 1.5: grounded articles (dev.to & RSS engineering blogs; exclude repo's own release Atom)
    for art_eid, art_canon_url, art_rec in pending_grounded_articles:
        if "/releases/tag/" in art_canon_url:
            continue
        _attach_community_target(
            art_eid,
            art_rec.source_record_id,
            art_canon_url,
            art_rec,
            add_discusses_relation=not bool(art_rec.linked_github_url),
        )

    # Pass 2: discussion records (preserve discussion entity AND attach CommunityEvidence)
    primary_discussion_by_target: dict[str, str] = {}
    for rec in pending_discussions:
        did = rec.hn_story_id or rec.source_record_id
        if rec.platform == Platform.HACKERNEWS:
            eid = f"discussion:hn:{did}"
        else:
            eid = f"discussion:{rec.platform.value}:{did}"
        canon_url = canonicalize_url(rec.url)
        event_at = rec.published_at_utc or rec.created_at_utc
        activity_at = event_at or rec.fetched_at_utc
        disc_ent = CanonicalEntity(
            entity_id=eid,
            entity_type=EntityType.DISCUSSION,
            canonical_url=canon_url,
            target_url=rec.target_url,
            title=rec.title.strip(),
            description=rec.description.strip(),
            authors=list(rec.authors),
            tags=list(rec.tags),
            created_at_utc=rec.created_at_utc,
            published_at_utc=rec.published_at_utc,
            event_at_utc=event_at,
            activity_at_utc=activity_at,
            last_seen_utc=as_of_utc,
            platforms=[rec.platform],
            resonance_count=1,
            source_names=[rec.source_name],
            domain_hints=[rec.domain_hint] if rec.domain_hint else [],
            metrics=dict(rec.metrics),
        )
        entities_by_id[eid] = disc_ent
        bound_target = _attach_community_target(eid, did, canon_url, rec)
        if bound_target is None and rec.platform in {Platform.HACKERNEWS, Platform.LOBSTERS}:
            title_target = _find_title_matched_article(disc_ent, entities_by_id)
            if title_target is not None:
                bound_target = _attach_to_known_target(eid, title_target, did, canon_url, rec)
        # Cross-discussion corroboration when HN + Lobsters/Reddit discuss the same external URL
        if bound_target is None and rec.target_url:
            norm_ext = canonicalize_url(rec.target_url).lower()
            lead_disc_id = primary_discussion_by_target.get(norm_ext)
            if lead_disc_id is None:
                primary_discussion_by_target[norm_ext] = eid
                url_to_entity_id[norm_ext] = eid
            elif lead_disc_id != eid:
                _attach_community_target(eid, did, canon_url, rec)

    # Attach relations sorted deterministically + bidirectional paper/article->repo resonance
    rels_by_source: dict[str, list[EntityRelation]] = {}
    all_relations = [
        EntityRelation(source_entity_id=s, relation=rel, target_entity_id=t)
        for s, rel, t in sorted(relations_set)
    ]
    for r_obj in all_relations:
        rels_by_source.setdefault(r_obj.source_entity_id, []).append(r_obj)
        if (
            r_obj.relation == "references_repo"
            and r_obj.source_entity_id in entities_by_id
            and r_obj.target_entity_id in entities_by_id
        ):
            src_ent = entities_by_id[r_obj.source_entity_id]
            tgt_ent = entities_by_id[r_obj.target_entity_id]
            for plat in src_ent.platforms:
                if plat not in tgt_ent.platforms:
                    tgt_ent.platforms.append(plat)
            tgt_ent.platforms.sort(key=lambda p: p.value)
            tgt_ent.resonance_count = len(tgt_ent.platforms)
            rev_rel = (
                "referenced_by_paper"
                if src_ent.entity_type == EntityType.PAPER
                else "referenced_by_article"
            )
            rels_by_source.setdefault(r_obj.target_entity_id, []).append(
                EntityRelation(
                    source_entity_id=r_obj.target_entity_id,
                    relation=rev_rel,
                    target_entity_id=r_obj.source_entity_id,
                )
            )
    for eid, rlist in rels_by_source.items():
        if eid in entities_by_id:
            dedup_rels = {
                (r.source_entity_id, r.relation, r.target_entity_id): r for r in rlist
            }
            entities_by_id[eid].relations = [
                dedup_rels[k] for k in sorted(dedup_rels)
            ]

    # Near-duplicate detection ONLY across article:url:* entities (never alters strong IDs!)
    articles = [
        ent
        for ent in sorted(entities_by_id.values(), key=lambda e: e.entity_id)
        if ent.entity_type == EntityType.ARTICLE
    ]
    article_hashes = {e.entity_id: _simhash64(e.title) for e in articles}
    for i, a1 in enumerate(articles):
        h1 = article_hashes[a1.entity_id]
        for a2 in articles[i + 1 :]:
            h2 = article_hashes[a2.entity_id]
            if _hamming(h1, h2) <= 3 or _jaccard_tokens(a1.title, a2.title) >= 0.75:
                if a2.entity_id not in a1.near_duplicate_ids:
                    a1.near_duplicate_ids.append(a2.entity_id)
                if a1.entity_id not in a2.near_duplicate_ids:
                    a2.near_duplicate_ids.append(a1.entity_id)

    for ent in entities_by_id.values():
        ent.near_duplicate_ids.sort()
        ent.community_evidence.sort(key=lambda ev: (ev.platform.value, ev.discussion_id))

    # Build MetricObservation rows for cumulative velocity-bearing metrics only
    bucket_date = as_of_utc.strftime("%Y-%m-%d")
    observations: list[MetricObservation] = []
    for eid in sorted(entities_by_id):
        ent = entities_by_id[eid]
        for mname in sorted(ent.metrics):
            if mname not in CUMULATIVE_VELOCITY_METRICS:
                continue
            observations.append(
                MetricObservation(
                    entity_id=eid,
                    metric_name=mname,
                    metric_unit=_metric_unit(mname),
                    bucket_date_utc=bucket_date,
                    observed_at_utc=as_of_utc,
                    value=float(ent.metrics[mname]),
                )
            )

    sorted_entities = [entities_by_id[k] for k in sorted(entities_by_id)]
    sorted_aliases = [alias_updates_map[k] for k in sorted(alias_updates_map)]
    sorted_upgrades = [slug_upgrades_map[k] for k in sorted(slug_upgrades_map)]

    return IdentityResolutionResult(
        entities=sorted_entities,
        alias_updates=sorted_aliases,
        slug_upgrades=sorted_upgrades,
        relations=all_relations,
        observations=observations,
        conflicts=sorted(conflicts),
    )


def _infer_event_at(rec: RawRecord) -> datetime | None:
    if rec.entity_type in {EntityType.REPO, EntityType.MODEL, EntityType.SPACE}:
        return rec.created_at_utc
    if rec.entity_type in {EntityType.PAPER, EntityType.ARTICLE, EntityType.POST}:
        return rec.published_at_utc
    return rec.published_at_utc or rec.created_at_utc
