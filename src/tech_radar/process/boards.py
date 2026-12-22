"""Deterministic 4-board selection, fixed-anchor hotness, and signal_tier assignment."""

from __future__ import annotations

import math
import re
from datetime import UTC, datetime, timedelta

from tech_radar.config import HotnessAnchors, ScoringConfig
from tech_radar.models import (
    BoardEntry,
    CanonicalEntity,
    EntityType,
    HotTopic,
    Platform,
    SignalTier,
    VelocityBasis,
    VelocityStatus,
)
from tech_radar.process.classifier import DomainClassifier
from tech_radar.process.grounding import has_unambiguous_tech_grounding
from tech_radar.process.identity import _HF_PACKAGING_SUFFIX_RE

_BASIS_PRIORITY = {
    VelocityBasis.MEASURED_DELTA: 0,
    VelocityBasis.STARS_24H: 1,
    VelocityBasis.STARS_7D: 2,
    VelocityBasis.NONE: 3,
}


_EV_LABELS: dict[Platform, str] = {
    Platform.HACKERNEWS: "HN",
    Platform.LOBSTERS: "Lobsters",
    Platform.REDDIT: "Reddit",
    Platform.DEVTO: "DEV.to",
    Platform.V2EX: "V2EX",
}

_PROFANITY_RANT_RE = re.compile(
    r"(?:\bfuck(?:ing)?\b|\bgoddamn\b|\bbullshit\b|该死的|他妈的)",
    re.I,
)
_QUOTA_CHATTER_RE = re.compile(
    r"(?:今早重置|重置了吗|额度大概|怎么如此困难|绑卡|拼车|封号|充值失败|买\s*plus)",
    re.I,
)


def _is_low_signal_chatter(ent: CanonicalEntity) -> bool:
    """Detect V2EX account-quota chit-chat or profanity-only rants so they never top boards."""
    if ent.entity_type != EntityType.DISCUSSION:
        return False
    blob = f"{ent.title} {ent.description[:160]}"
    if Platform.V2EX in ent.platforms and _QUOTA_CHATTER_RE.search(blob):
        return True
    return bool(
        Platform.V2EX in ent.platforms
        and not ent.target_url
        and len(ent.description.strip()) < 22
        and ent.metrics.get("points", 0.0) < 35.0
    )


def _is_profanity_rant(ent: CanonicalEntity) -> bool:
    if ent.entity_type != EntityType.DISCUSSION:
        return False
    return bool(_PROFANITY_RANT_RE.search(f"{ent.title} {ent.description[:220]}"))


def _is_anomalous_star_burst(ent: CanonicalEntity) -> bool:
    """Detect single-source, paperless, ultra-low-fork burst anomalies."""
    if ent.entity_type != EntityType.REPO or "forks" not in ent.metrics:
        return False
    stars = float(ent.metrics.get("stars_total", 0.0))
    forks = float(ent.metrics.get("forks", 0.0))
    rate = float(ent.velocity.net_rate_per_day or 0.0)
    if stars < 400.0 or rate < 150.0:
        return False
    if (forks / max(1.0, stars)) >= 0.008:
        return False
    if ent.resonance_count > 1 or ent.community_evidence:
        return False
    if any(r.relation == "referenced_by_paper" for r in ent.relations):
        return False
    return ent.language is None or forks <= 2.0


def _compute_hf_packaging_families(entities: list[CanonicalEntity]) -> dict[str, str]:
    """Map HF packaging/quantization/abliteration models to a single canonical family key."""
    models = [e for e in entities if not e.is_excluded and e.entity_type == EntityType.MODEL]
    model_by_slug: dict[str, CanonicalEntity] = {
        e.title.strip().lower(): e for e in models
    }
    canon_by_full: dict[str, str] = {}
    canon_by_leaf: dict[str, str] = {}

    def _is_pkg_variant(ent: CanonicalEntity) -> bool:
        leaf = ent.title.strip().lower().split("/", 1)[-1]
        return (ent.base_model is not None and ent.base_model_relation == "quantized") or bool(
            _HF_PACKAGING_SUFFIX_RE.search(leaf)
        )

    def _resolve_pkg_root(ent: CanonicalEntity) -> str | None:
        cur = ent
        visited: set[str] = set()
        root_slug: str | None = None
        for _ in range(5):
            if not cur.base_model or not _is_pkg_variant(cur):
                break
            parent_slug = cur.base_model.strip().lower()
            if parent_slug in visited:
                break
            visited.add(parent_slug)
            root_slug = parent_slug
            parent_ent = model_by_slug.get(parent_slug)
            if parent_ent is None:
                break
            cur = parent_ent
        return root_slug

    for e in models:
        mid = e.title.strip().lower()
        leaf = mid.split("/", 1)[-1]
        if not _is_pkg_variant(e):
            canon_by_full[mid] = mid
            canon_by_leaf.setdefault(leaf, mid)

    fam_by_eid: dict[str, str] = {}
    fam_members: dict[str, list[CanonicalEntity]] = {}
    for e in models:
        mid = e.title.strip().lower()
        leaf = mid.split("/", 1)[-1]
        fam_key: str | None = _resolve_pkg_root(e)
        if fam_key is None and e.base_model is None:
            stripped = _HF_PACKAGING_SUFFIX_RE.sub("", leaf).strip("-_.")
            if _HF_PACKAGING_SUFFIX_RE.search(leaf):
                fam_key = (
                    canon_by_full.get(mid)
                    or canon_by_leaf.get(stripped)
                    or f"stem:{stripped}"
                )
            elif mid in canon_by_full:
                fam_key = mid
        elif fam_key is None and mid in canon_by_full:
            fam_key = mid

        if fam_key:
            fam_by_eid[e.entity_id] = fam_key
            fam_members.setdefault(fam_key, []).append(e)

    for e in models:
        e.variant_count = 0
    for fam_key, members in fam_members.items():
        if len(members) <= 1:
            continue
        pkg_count = sum(1 for m in members if m.title.strip().lower() != fam_key)
        if pkg_count <= 0:
            continue
        for m in members:
            if m.title.strip().lower() == fam_key or m is members[0]:
                m.variant_count = pkg_count
            else:
                m.variant_count = max(0, pkg_count - 1)

    return fam_by_eid


def _log_norm(value: float, anchor: float, weight: float) -> float:
    if value <= 0 or anchor <= 0:
        return 0.0
    return min(weight, weight * math.log1p(value) / math.log1p(anchor))


def _platform_points_anchor(platform: Platform, ha: HotnessAnchors) -> float:
    if platform == Platform.LOBSTERS:
        return ha.lobsters_points
    if platform == Platform.REDDIT:
        return ha.reddit_upvotes
    if platform == Platform.DEVTO:
        return ha.devto_reactions
    if platform == Platform.V2EX:
        return ha.v2ex_replies
    return ha.hn_points


def _discussion_anchor(platforms: list[Platform], ha: HotnessAnchors) -> float:
    if Platform.HACKERNEWS in platforms:
        return ha.hn_points
    if Platform.REDDIT in platforms:
        return ha.reddit_upvotes
    if Platform.LOBSTERS in platforms:
        return ha.lobsters_points
    if Platform.V2EX in platforms:
        return ha.v2ex_replies
    if Platform.COMMUNITY in platforms:
        return 100.0
    return ha.hn_points


def compute_hotness_and_frontier(
    entities: list[CanonicalEntity],
    classifier: DomainClassifier,
    as_of_utc: datetime,
    scoring: ScoringConfig,
    hot_topics: list[HotTopic] | None = None,
) -> None:
    if as_of_utc.tzinfo is None:
        as_of_utc = as_of_utc.replace(tzinfo=UTC)
    ha = scoring.hotness_anchors
    b_cfg = scoring.boards
    future_cutoff = as_of_utc - timedelta(days=b_cfg.future_window_days)
    future_upper = as_of_utc + timedelta(hours=b_cfg.latest_future_skew_hours)
    new_repo_cutoff = as_of_utc - timedelta(days=b_cfg.future_new_repo_days)
    topic_map = {t.topic: t for t in (hot_topics or [])}

    for ent in entities:
        ht = topic_map.get(ent.hot_topic) if ent.hot_topic else None
        # 1. Fixed-anchor hotness (immune to 1M-star outlier distortion!)
        base = 0.0
        if ent.entity_type == EntityType.REPO:
            stars = float(ent.metrics.get("stars_total", 0.0))
            base = _log_norm(stars, ha.github_stars, 76.0)
        elif ent.entity_type == EntityType.PAPER:
            upv = float(ent.metrics.get("upvotes", 0.0))
            base = _log_norm(upv, ha.hf_upvotes, 76.0)
        elif ent.entity_type in {EntityType.MODEL, EntityType.SPACE}:
            likes = float(ent.metrics.get("likes", 0.0))
            base = _log_norm(likes, ha.hf_likes, 76.0)
        elif ent.entity_type == EntityType.DISCUSSION:
            pts = float(ent.metrics.get("points", 0.0))
            is_v2ex_only = ent.platforms == [Platform.V2EX]
            if ht is not None:
                disc_cap = 56.0 if is_v2ex_only else 76.0
            else:
                disc_cap = 46.0 if is_v2ex_only else (58.0 if ent.domain_relevance < 20 else 76.0)
            base = _log_norm(pts, _discussion_anchor(ent.platforms, ha), disc_cap)
        elif ent.entity_type == EntityType.ARTICLE and ent.metrics.get("reactions", 0.0) > 0:
            reacts = float(ent.metrics.get("reactions", 0.0))
            devto_score = _log_norm(reacts, ha.devto_reactions, 72.0)
            rss_floor = min(35.0, ha.rss_base) if Platform.RSS in ent.platforms else 0.0
            base = max(rss_floor, devto_score)
        else:
            # Official AI lab announcements start higher than generic RSS stubs
            if ent.entity_type == EntityType.ARTICLE and ent.is_frontier_source:
                base = max(42.0, min(46.0, ha.rss_base + 12.0))
            else:
                base = min(35.0, ha.rss_base)

        if ent.community_evidence:
            best_boost = max(
                _log_norm(float(ev.points), _platform_points_anchor(ev.platform, ha), 24.0)
                for ev in ent.community_evidence
            )
            base = min(76.0, base + best_boost)

        is_generic_disc = (
            ent.entity_type == EntityType.DISCUSSION
            and ent.domain_relevance < 20
            and ht is None
        )
        res_step = 8.0 if is_generic_disc else 12.0
        resonance_bonus = min(24.0, max(0, ent.resonance_count - 1) * res_step)

        topic_bonus = 0.0
        if ht is not None:
            raw_tb = min(
                20.0,
                max(0, ht.platform_count - 1) * 6.0 + min(5, max(0, ht.entity_count - 2)) * 1.5,
            )
            is_major_topic_item = (
                ent.entity_type in {EntityType.REPO, EntityType.MODEL, EntityType.PAPER}
                or (ent.entity_type == EntityType.ARTICLE and ent.is_frontier_source)
                or (
                    ent.entity_type == EntityType.DISCUSSION
                    and Platform.HACKERNEWS in ent.platforms
                    and ent.metrics.get("points", 0.0) >= 100.0
                )
            )
            topic_bonus = raw_tb if is_major_topic_item else round(raw_tb * 0.65, 2)

        model_eco_bonus = 0.0
        if ent.entity_type == EntityType.MODEL and ent.base_model_relation != "quantized":
            variant_bonus = min(10.0, max(0, ent.variant_count) * 2.0)
            hf_trend = float(ent.metrics.get("hf_trending_score", 0.0))
            trending_bonus = _log_norm(hf_trend, 1000.0, 8.0) if hf_trend > 0.0 else 0.0
            model_eco_bonus = min(14.0, variant_bonus + trending_bonus)

        combined_boost = min(28.0, resonance_bonus + topic_bonus + model_eco_bonus)

        # Fresh breakout lift vs gentle aging for ancient evergreen repos (per-entity, outlier-safe)
        age_anchor = ent.created_at_utc or ent.published_at_utc or ent.event_at_utc
        recency_adj = 0.0
        if age_anchor is not None:
            age_hours = (as_of_utc - age_anchor.astimezone(UTC)).total_seconds() / 3600.0
            high_eng = (
                ent.metrics.get("stars_total", 0.0) >= 500.0
                or ent.metrics.get("points", 0.0) >= 120.0
                or ent.metrics.get("likes", 0.0) >= 150.0
                or ent.metrics.get("upvotes", 0.0) >= 25.0
                or (ent.entity_type == EntityType.ARTICLE and ent.is_frontier_source)
                or ht is not None
            )
            if 0.0 <= age_hours <= 72.0 and high_eng:
                is_viral_new_repo = (
                    ent.entity_type == EntityType.REPO
                    and ent.metrics.get("stars_total", 0.0) >= 1000.0
                )
                recency_adj = 10.0 if is_viral_new_repo else 6.0
            elif 72.0 < age_hours <= 168.0 and high_eng:
                recency_adj = 4.0
        is_evergreen_repo = (
            ent.entity_type == EntityType.REPO
            and ht is None
            and ent.metrics.get("stars_24h", 0.0) < 300.0
            and (ent.velocity.net_rate_per_day or 0.0) < 300.0
            and (
                (age_anchor is not None and age_hours >= 180.0 * 24.0)
                or (age_anchor is None and ent.metrics.get("stars_total", 0.0) >= 30000.0)
            )
        )
        if is_evergreen_repo and recency_adj == 0.0:
            recency_adj = -6.0

        hotness = max(0.0, min(100.0, base + combined_boost + recency_adj))
        if _is_anomalous_star_burst(ent):
            hotness = min(hotness, 56.0)
        if _is_low_signal_chatter(ent):
            hotness = min(hotness, 24.0)
        elif _is_profanity_rant(ent):
            hotness = min(hotness, 54.0)
        ent.hotness_score = round(hotness, 2)

        # 2. Explicit frontier criteria E1 / E2 / E3
        reasons: list[str] = []
        frontier_hits = classifier.count_frontier_hits(ent)
        pub = ent.published_at_utc.astimezone(UTC) if ent.published_at_utc else None
        created = ent.created_at_utc.astimezone(UTC) if ent.created_at_utc else None

        if (
            ent.entity_type == EntityType.PAPER
            and pub is not None
            and future_cutoff <= pub <= future_upper
            and (ent.metrics.get("upvotes", 0.0) >= 10.0 or frontier_hits >= 1)
        ):
            reasons.append("E1_research_paper")

        is_early_repo = (
            ent.entity_type == EntityType.REPO
            and created is not None
            and future_upper >= created >= new_repo_cutoff
            and ent.metrics.get("stars_total", 0.0) >= b_cfg.future_new_repo_min_stars
        )
        is_early_hf = (
            ent.entity_type in {EntityType.MODEL, EntityType.SPACE}
            and created is not None
            and future_upper >= created >= new_repo_cutoff
            and ent.metrics.get("hf_trending_score", 0.0) > 0.0
        )
        if is_early_repo or is_early_hf:
            reasons.append("E2_early_breakout")

        if (
            ent.is_frontier_source
            and ent.entity_type == EntityType.ARTICLE
            and pub is not None
            and future_cutoff <= pub <= future_upper
            and (frontier_hits >= 1 or bool(ent.hot_topic))
        ):
            reasons.append("E3_lab_frontier")

        ent.frontier_reasons = reasons
        if not reasons:
            ent.frontier_score = 0.0
        else:
            fscore = len(reasons) * 30.0 + min(30.0, frontier_hits * 12.0)
            if "E1_research_paper" in reasons:
                fscore += 18.0
            fscore += min(25.0, ent.metrics.get("upvotes", 0.0) * 0.5)
            if is_early_repo:
                fscore += min(25.0, _log_norm(ent.metrics.get("stars_total", 0.0), 5000.0, 25.0))
            if is_early_hf:
                fscore += min(
                    25.0, _log_norm(ent.metrics.get("hf_trending_score", 0.0), 500.0, 25.0)
                )
            ent.frontier_score = round(min(100.0, fscore), 2)


def _has_positive_engagement(ent: CanonicalEntity) -> bool:
    for k in ("stars_total", "upvotes", "likes", "points", "reactions", "stars_24h", "stars_7d"):
        if ent.metrics.get(k, 0.0) > 0.0:
            return True
    return bool(ent.community_evidence and max(e.points for e in ent.community_evidence) > 0)


def _eligible_global(ent: CanonicalEntity, min_rel: int) -> bool:
    """Allow both focus-channel matches AND general industry-agnostic tech trends; reject spam."""
    if ent.is_excluded or _is_low_signal_chatter(ent):
        return False
    if ent.hot_topic:
        if ent.entity_type == EntityType.DISCUSSION:
            text = f"{ent.title} {ent.description} {' '.join(ent.tags)}"
            if ent.domain_relevance < 15 and not has_unambiguous_tech_grounding(ent, text):
                return False
        return True
    if ent.domain_relevance >= min_rel:
        return True
    if ent.resonance_count >= 2:
        if ent.entity_type == EntityType.DISCUSSION:
            text = f"{ent.title} {ent.description} {' '.join(ent.tags)}"
            if ent.domain_relevance < 15 and not has_unambiguous_tech_grounding(ent, text):
                return False
        return True
    if ent.entity_type == EntityType.ARTICLE and ent.is_frontier_source:
        return True
    m = ent.metrics
    if ent.entity_type == EntityType.REPO and (
        m.get("stars_total", 0.0) >= 500.0
        or m.get("stars_24h", 0.0) >= 30.0
        or m.get("stars_7d", 0.0) >= 100.0
    ):
        return True
    if ent.entity_type == EntityType.DISCUSSION:
        text = f"{ent.title} {ent.description} {' '.join(ent.tags)}"
        is_tech = ent.domain_relevance >= 15 or has_unambiguous_tech_grounding(ent, text)
        if not is_tech:
            return False
        if Platform.LOBSTERS in ent.platforms:
            return m.get("points", 0.0) >= 25.0
        if Platform.V2EX in ent.platforms:
            return m.get("points", 0.0) >= 20.0
        if Platform.REDDIT in ent.platforms:
            return m.get("points", 0.0) >= 50.0
        if Platform.COMMUNITY in ent.platforms:
            return m.get("points", 0.0) >= 8.0
        return m.get("points", 0.0) >= 60.0
    if (
        ent.entity_type == EntityType.ARTICLE
        and Platform.DEVTO in ent.platforms
        and m.get("reactions", 0.0) >= 35.0
    ):
        text = f"{ent.title} {ent.description} {' '.join(ent.tags)}"
        return ent.domain_relevance >= 15 or has_unambiguous_tech_grounding(ent, text)
    if ent.entity_type in {EntityType.MODEL, EntityType.SPACE} and (
        m.get("likes", 0.0) >= 50.0 or m.get("hf_trending_score", 0.0) >= 20.0
    ):
        return True
    return bool(ent.entity_type == EntityType.PAPER and m.get("upvotes", 0.0) >= 10.0)


def _metric_summary(ent: CanonicalEntity) -> str:
    parts: list[str] = []
    if "stars_total" in ent.metrics:
        parts.append(f"★ {int(ent.metrics['stars_total']):,}")
    if "upvotes" in ent.metrics:
        parts.append(f"▲ {int(ent.metrics['upvotes'])} upvotes")
    if "likes" in ent.metrics:
        parts.append(f"♥ {int(ent.metrics['likes'])} likes")
    elif "reactions" in ent.metrics:
        parts.append(f"♥ {int(ent.metrics['reactions'])} reactions")
    if "points" in ent.metrics:
        pts = int(ent.metrics["points"])
        if Platform.REDDIT in ent.platforms and Platform.HACKERNEWS not in ent.platforms:
            parts.append(f"Reddit {pts} pts")
        elif Platform.LOBSTERS in ent.platforms and Platform.HACKERNEWS not in ent.platforms:
            parts.append(f"Lobsters {pts} pts")
        elif Platform.V2EX in ent.platforms and Platform.HACKERNEWS not in ent.platforms:
            parts.append(f"V2EX {pts} 回复")
        elif Platform.COMMUNITY in ent.platforms and Platform.HACKERNEWS not in ent.platforms:
            parts.append(f"论坛 {pts} 互动")
        else:
            parts.append(f"HN {pts} pts")
    if ent.community_evidence:
        best_ev = max(ent.community_evidence, key=lambda ev: ev.points)
        ev_label = _EV_LABELS.get(best_ev.platform, best_ev.platform.value)
        parts.append(f"{ev_label} +{best_ev.points} pts")
    if ent.resonance_count > 1:
        parts.append(f"共振×{ent.resonance_count}")
    if ent.variant_count > 0:
        parts.append(f"聚合衍生×{ent.variant_count}")
    if parts:
        return " · ".join(parts)
    if ent.hot_topic:
        return f"热议 · {ent.hot_topic}"
    if ent.entity_type == EntityType.ARTICLE and ent.is_frontier_source:
        return "官方前沿发布"
    return f"频道匹配 {ent.domain_relevance}" if ent.matched_domains else "全网趋势"


def _select_board_candidates(
    sorted_cands: list[CanonicalEntity],
    *,
    limit: int,
    hf_families: dict[str, str],
    max_per_rss_author_top: int | None = None,
    max_per_rss_author_total: int | None = None,
    max_per_hot_topic: int | None = None,
) -> list[CanonicalEntity]:
    """Fold bound discussions, dedup articles, cap HF clones, topic floods & single-blog floods."""
    cand_ids = {e.entity_id for e in sorted_cands}
    # If canonical HF parent model is present in candidate pool, track it so clones don't win first
    canonical_present_fams: set[str] = {
        hf_families[e.entity_id]
        for e in sorted_cands
        if e.entity_id in hf_families and e.title.strip().lower() == hf_families[e.entity_id]
    }
    selected: list[CanonicalEntity] = []
    selected_ids: set[str] = set()
    deferred_topic_overflow: list[CanonicalEntity] = []
    used_hf_fams: set[str] = set()
    used_adapter_bases: set[str] = set()
    rss_author_counts: dict[str, int] = {}
    topic_counts: dict[str, int] = {}

    for e in sorted_cands:
        if e.entity_type == EntityType.DISCUSSION and any(
            r.relation == "discusses" and r.target_entity_id in cand_ids for r in e.relations
        ):
            continue
        if (
            e.entity_type == EntityType.ARTICLE
            and any(dup_id in selected_ids for dup_id in e.near_duplicate_ids)
        ):
            continue
        if (
            max_per_hot_topic is not None
            and e.hot_topic
            and len(selected) < 20
            and topic_counts.get(e.hot_topic, 0) >= max_per_hot_topic
        ):
            deferred_topic_overflow.append(e)
            continue
        if (
            e.entity_type == EntityType.ARTICLE
            and Platform.RSS in e.platforms
            and e.authors
            and (max_per_rss_author_top is not None or max_per_rss_author_total is not None)
        ):
            src_key = e.authors[0].strip().lower()
            cur_cnt = rss_author_counts.get(src_key, 0)
            is_release_feed = src_key.endswith("releases")
            top_cap = 1 if is_release_feed else max_per_rss_author_top
            if top_cap is not None and len(selected) < 25 and cur_cnt >= top_cap:
                continue
            if max_per_rss_author_total is not None and cur_cnt >= max_per_rss_author_total:
                continue
        if e.base_model_relation == "adapter" and e.base_model:
            ab_key = e.base_model.strip().lower()
            if ab_key in used_adapter_bases:
                continue
            used_adapter_bases.add(ab_key)
        fam_key = hf_families.get(e.entity_id)
        if fam_key:
            if fam_key in used_hf_fams:
                continue
            # Prefer canonical parent model over packaging clone when both qualify on this board
            if fam_key in canonical_present_fams and e.title.strip().lower() != fam_key:
                continue
            used_hf_fams.add(fam_key)
        selected.append(e)
        selected_ids.add(e.entity_id)
        if e.hot_topic:
            topic_counts[e.hot_topic] = topic_counts.get(e.hot_topic, 0) + 1
        if e.entity_type == EntityType.ARTICLE and Platform.RSS in e.platforms and e.authors:
            src_key = e.authors[0].strip().lower()
            rss_author_counts[src_key] = rss_author_counts.get(src_key, 0) + 1
        if len(selected) >= limit:
            break
    # Append deferred hot-topic overflow items after Top-20 diversity slots are filled
    for e in deferred_topic_overflow:
        if len(selected) >= limit:
            break
        if e.entity_id in selected_ids:
            continue
        if (
            e.entity_type == EntityType.ARTICLE
            and any(dup_id in selected_ids for dup_id in e.near_duplicate_ids)
        ):
            continue
        fam_key = hf_families.get(e.entity_id)
        if fam_key:
            if fam_key in used_hf_fams:
                continue
            used_hf_fams.add(fam_key)
        selected.append(e)
        selected_ids.add(e.entity_id)
    return selected


def build_boards_and_tiers(
    entities: list[CanonicalEntity],
    as_of_utc: datetime,
    scoring: ScoringConfig,
) -> dict[str, list[BoardEntry]]:
    """Build all 4 independent boards and assign non-conflicting signal_tier."""
    if as_of_utc.tzinfo is None:
        as_of_utc = as_of_utc.replace(tzinfo=UTC)
    b = scoring.boards
    min_rel = b.min_domain_relevance
    latest_low = as_of_utc - timedelta(hours=b.latest_window_hours)
    latest_high = as_of_utc + timedelta(hours=b.latest_future_skew_hours)
    hot_low = as_of_utc - timedelta(days=b.hot_window_days)
    hf_families = _compute_hf_packaging_families(entities)

    # 1. Latest board: strict verified event_at_utc inside [as_of-72h, as_of+1h]
    def _is_low_value_release_stub(ent: CanonicalEntity) -> bool:
        if ent.entity_type != EntityType.ARTICLE or "/releases/tag/" not in ent.canonical_url:
            return False
        desc = re.sub(r"\s+", " ", (ent.description or "").strip())
        return bool(len(desc) < 28 or re.match(r"^(?:bump\s+to|release)\s+v?\d", desc, re.I))

    latest_cands = [
        e
        for e in entities
        if _eligible_global(e, min_rel)
        and not _is_profanity_rant(e)
        and not _is_low_value_release_stub(e)
        and e.event_at_utc is not None
        and latest_low <= e.event_at_utc.astimezone(UTC) <= latest_high
        and not (
            e.entity_type == EntityType.DISCUSSION
            and Platform.HACKERNEWS in e.platforms
            and e.metrics.get("points", 0.0) < 40.0
            and e.resonance_count < 2
        )
    ]
    latest_cands.sort(
        key=lambda e: (
            -(e.event_at_utc.astimezone(UTC).timestamp() if e.event_at_utc else 0.0),
            -e.domain_relevance,
            -e.hotness_score,
            e.entity_id,
        )
    )
    latest_picked = _select_board_candidates(
        latest_cands,
        limit=b.board_size,
        hf_families=hf_families,
        max_per_rss_author_top=2,
        max_per_rss_author_total=5,
    )
    latest_board = [
        BoardEntry(
            entity_id=e.entity_id,
            rank=idx + 1,
            metric_summary=_metric_summary(e),
            basis_badge=f"发布 {e.event_at_utc.astimezone(UTC).strftime('%m-%d %H:%M')} UTC"
            if e.event_at_utc
            else "",
        )
        for idx, e in enumerate(latest_picked)
    ]

    # 2. Hot board
    hot_model_low = as_of_utc - timedelta(days=max(30, b.hot_window_days))
    hot_cands = [
        e
        for e in entities
        if _eligible_global(e, min_rel)
        and (
            e.activity_at_utc.astimezone(UTC) >= hot_low
            or (
                e.entity_type == EntityType.MODEL
                and e.base_model_relation != "quantized"
                and e.metrics.get("likes", 0.0) >= 1500.0
                and e.activity_at_utc.astimezone(UTC) >= hot_model_low
            )
        )
        and (
            _has_positive_engagement(e)
            or e.resonance_count >= 2
            or bool(e.hot_topic)
            or (e.entity_type == EntityType.ARTICLE and e.is_frontier_source)
        )
    ]
    hot_cands.sort(
        key=lambda e: (
            -e.hotness_score,
            -e.resonance_count,
            -max(
                e.metrics.get("stars_total", 0.0),
                e.metrics.get("points", 0.0),
                e.metrics.get("upvotes", 0.0),
                e.metrics.get("likes", 0.0),
                e.metrics.get("reactions", 0.0),
            ),
            -e.activity_at_utc.astimezone(UTC).timestamp(),
            e.entity_id,
        )
    )
    hot_picked = _select_board_candidates(
        hot_cands, limit=b.board_size, hf_families=hf_families, max_per_hot_topic=2
    )
    hot_board = [
        BoardEntry(
            entity_id=e.entity_id,
            rank=idx + 1,
            metric_summary=_metric_summary(e),
            basis_badge=f"热度 {e.hotness_score:.1f}",
        )
        for idx, e in enumerate(hot_picked)
    ]

    # 3. Rising board (strictly measured_positive or bounded source_period_positive)
    rising_cands = [
        e
        for e in entities
        if _eligible_global(e, min_rel)
        and e.velocity.status
        in {VelocityStatus.MEASURED_POSITIVE, VelocityStatus.SOURCE_PERIOD_POSITIVE}
        and e.velocity.velocity_score is not None
    ]
    va = scoring.velocity_anchors

    def _normalized_vel_ratio(ent: CanonicalEntity) -> float:
        rate = ent.velocity.net_rate_per_day or 0.0
        if rate <= 0.0:
            return 0.0
        mname = ent.velocity.metric_name or ""
        if mname == "likes":
            anchor = va.likes_per_day
        elif mname == "upvotes":
            anchor = va.upvotes_per_day
        elif mname == "points":
            anchor = va.points_per_day
        else:
            anchor = va.stars_per_day
        return rate / max(1.0, anchor)

    rising_cands.sort(
        key=lambda e: (
            -(
                (e.velocity.velocity_score or 0.0)
                * (0.55 if _is_anomalous_star_burst(e) else 1.0)
            ),
            _BASIS_PRIORITY.get(e.velocity.basis, 9),
            -_normalized_vel_ratio(e),
            e.entity_id,
        )
    )
    rising_picked = _select_board_candidates(
        rising_cands, limit=b.board_size, hf_families=hf_families
    )
    rising_board = [
        BoardEntry(
            entity_id=e.entity_id,
            rank=idx + 1,
            metric_summary=_metric_summary(e),
            basis_badge=e.velocity.display_label,
        )
        for idx, e in enumerate(rising_picked)
    ]

    # 4. Future board
    future_cands = [
        e for e in entities if _eligible_global(e, min_rel) and bool(e.frontier_reasons)
    ]
    future_cands.sort(
        key=lambda e: (
            -e.frontier_score,
            -e.domain_relevance,
            -e.activity_at_utc.astimezone(UTC).timestamp(),
            e.entity_id,
        )
    )
    future_picked = _select_board_candidates(
        future_cands, limit=b.board_size, hf_families=hf_families, max_per_hot_topic=2
    )
    future_board = [
        BoardEntry(
            entity_id=e.entity_id,
            rank=idx + 1,
            metric_summary=_metric_summary(e),
            basis_badge=", ".join(e.frontier_reasons),
        )
        for idx, e in enumerate(future_picked)
    ]

    future_ids = {b_item.entity_id for b_item in future_board}

    # Assign deterministic non-conflicting signal_tier top-down
    for ent in entities:
        vscore = ent.velocity.velocity_score or 0.0
        if ent.is_excluded:
            ent.signal_tier = SignalTier.WATCH
            continue
        is_high_momentum_core = (
            ent.domain_relevance >= 30
            and ent.entity_type in {EntityType.REPO, EntityType.MODEL, EntityType.PAPER}
            and ((vscore >= 76.0 and ent.hotness_score >= 55.0) or ent.hotness_score >= 76.0)
        )
        if (
            (
                ent.domain_relevance >= 35
                and (ent.manufacturing_score >= 50 or ent.resonance_count >= 2)
                and (ent.hotness_score >= 45.0 or vscore >= 45.0)
            )
            or (ent.resonance_count >= 2 and (ent.hotness_score >= 52.0 or vscore >= 52.0))
            or is_high_momentum_core
        ):
            ent.signal_tier = SignalTier.DEEP_EVAL
        elif (
            ent.entity_id in future_ids
            and ent.frontier_score >= 55.0
            and ent.hotness_score < 62.0
        ):
            ent.signal_tier = SignalTier.HORIZON
        elif ent.hotness_score >= 38.0 or vscore >= 40.0:
            ent.signal_tier = SignalTier.TRACK
        elif ent.entity_id in future_ids and ent.frontier_score >= 45.0:
            ent.signal_tier = SignalTier.HORIZON
        else:
            ent.signal_tier = SignalTier.WATCH

    return {
        "latest": latest_board,
        "hot": hot_board,
        "rising": rising_board,
        "future": future_board,
    }
