"""Runtime data-quality invariant auditor run on every bundle before release."""

from __future__ import annotations

import re

from tech_radar.models import EntityType, Platform, RadarBundle, SourceStatus
from tech_radar.process.grounding import _CJK_TECH_ANCHOR_RE, _UNAMBIGUOUS_TECH_ANCHOR_RE

_HTML_ENTITY_LEAK_RE = re.compile(r"&(?:lt|gt|quot|apos|amp|#x?[0-9a-fA-F]+);")
_BANNED_SINGLE_TOPICS = frozenset(
    {"archive", "helium", "friends", "phone", "internet", "billing", "safeguards", "output"}
)
_OPTIONAL_SOURCES = frozenset({"reddit", "x", "external_hotlist"})
_SECRET_LEAK_RE = re.compile(r"\b(?:TECH_RADAR_LLM_API_KEY|OPENAI_API_KEY|X_BEARER_TOKEN)\b")


def audit_bundle_invariants(
    bundle: RadarBundle,
    *,
    report_md: str = "",
    checkpoint_bytes: int | None = None,
    max_checkpoint_bytes: int = 2_097_152,
) -> list[str]:
    """Check runtime invariants on an assembled bundle; returns human-readable warnings."""
    warnings: list[str] = []
    by_id = {e.entity_id: e for e in bundle.entities}

    # 1. Platform-label honesty & zero fake RSS self-resonance
    community_hn_leaks = 0
    rss_zero_res_leaks = 0
    for bkey, entries in bundle.boards.items():
        for entry in entries:
            ent = by_id.get(entry.entity_id)
            if (
                ent is not None
                and Platform.COMMUNITY in ent.platforms
                and Platform.HACKERNEWS not in ent.platforms
                and entry.metric_summary.startswith("HN ")
            ):
                community_hn_leaks += 1
            if "rss +0 pts" in entry.metric_summary.lower():
                rss_zero_res_leaks += 1
        # Check hot-topic concentration in Hot Top 20 (Page 1 diversity)
        if bkey == "hot":
            topic_counts: dict[str, int] = {}
            for entry in entries[:20]:
                ent = by_id.get(entry.entity_id)
                if ent and ent.hot_topic:
                    tk = ent.hot_topic.lower()
                    topic_counts[tk] = topic_counts.get(tk, 0) + 1
            over = [f"{k}({v})" for k, v in topic_counts.items() if v > 2]
            if over:
                warnings.append(f"Hot top-20 exceeded max_per_hot_topic=2: {', '.join(over)}")

    if community_hn_leaks:
        warnings.append(
            f"{community_hn_leaks} Platform.COMMUNITY board entries mislabeled with 'HN '"
        )
    if rss_zero_res_leaks:
        warnings.append(
            f"{rss_zero_res_leaks} board entries contain fake 'rss +0 pts' self-resonance"
        )

    # 2. Hot topics: banned generic single-word topics & prefix-family duplicates
    topic_keys = [ht.topic.strip().lower() for ht in bundle.hot_topics if ht.topic.strip()]
    banned_hits = [t for t in topic_keys if t in _BANNED_SINGLE_TOPICS]
    if banned_hits:
        warnings.append(f"Generic noise hot_topics detected: {', '.join(banned_hits)}")
    for i, a in enumerate(topic_keys):
        for b in topic_keys[i + 1 :]:
            short, long_ = (a, b) if len(a) <= len(b) else (b, a)
            if len(short) >= 4 and (
                long_.startswith(short + "-")
                or long_.startswith(short + " ")
                or long_.startswith(short + "_")
            ):
                warnings.append(f"Duplicate family hot_topics: '{short}' and '{long_}'")

    # 3. Raw HTML entity leaks in top-20 board items
    top_ids: set[str] = set()
    for entries in bundle.boards.values():
        for entry in entries[:20]:
            top_ids.add(entry.entity_id)
    entity_leaks = 0
    for eid in top_ids:
        ent = by_id.get(eid)
        if ent is None:
            continue
        texts = [ent.zh_title, ent.zh_overview, ent.overview, *ent.zh_features]
        if any(t and _HTML_ENTITY_LEAK_RE.search(t) for t in texts):
            entity_leaks += 1
    if entity_leaks:
        warnings.append(f"{entity_leaks} top-20 board entities contain unescaped HTML entities")

    # 4. Raw env-var secret hints in generated Markdown report
    if report_md and _SECRET_LEAK_RE.search(report_md):
        warnings.append("Generated Markdown report references internal secret env var name")

    # 5. Checkpoint capacity headroom
    if checkpoint_bytes is not None and max_checkpoint_bytes > 0:
        ratio = checkpoint_bytes / max_checkpoint_bytes
        if ratio >= 0.85:
            warnings.append(
                f"Checkpoint size {checkpoint_bytes:,}B is {ratio:.0%} "
                f"of {max_checkpoint_bytes:,}B cap"
            )

    # 6. Silent zero-yield enabled collectors
    empty_sources = [
        sr.source_name
        for sr in bundle.source_runs
        if sr.source_name not in _OPTIONAL_SOURCES
        and sr.status != SourceStatus.DISABLED
        and (sr.status == SourceStatus.OK_EMPTY or sr.fetched_count == 0)
    ]
    if empty_sources:
        warnings.append(f"Enabled collectors yielded 0 records: {', '.join(empty_sources)}")

    # 7. Ensure non-empty boards when entities exist
    visible_count = len(bundle.entities)
    if visible_count >= 20:
        empty_boards = [k for k, v in bundle.boards.items() if not v]
        if empty_boards:
            warnings.append(
                f"Empty boards despite {visible_count} entities: {', '.join(empty_boards)}"
            )

    # 8. Catch ungrounded non-tech discussions slipping into Hot via hot_topic
    for entry in bundle.boards.get("hot", [])[:20]:
        ent = by_id.get(entry.entity_id)
        if (
            ent is not None
            and ent.entity_type == EntityType.DISCUSSION
            and ent.primary_domain == "general_tech"
            and ent.domain_relevance == 0
            and ent.manufacturing_score == 0
        ):
            blob = f"{ent.title} {ent.description} {' '.join(ent.tags)}"
            if not (
                _UNAMBIGUOUS_TECH_ANCHOR_RE.search(blob) or _CJK_TECH_ANCHOR_RE.search(blob)
            ):
                warnings.append(
                    f"Ungrounded general_tech discussion in Hot top 20: {ent.title[:60]}"
                )

    return warnings
