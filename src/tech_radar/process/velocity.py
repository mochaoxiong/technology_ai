"""Auditable net velocity calculation separating measured deltas from bounded source deltas."""

from __future__ import annotations

import math
from datetime import UTC, datetime

from tech_radar.config import ScoringConfig
from tech_radar.models import (
    CanonicalEntity,
    EntityType,
    MetricObservation,
    SlugUpgrade,
    VelocityAssessment,
    VelocityBasis,
    VelocityStatus,
)

_PRIMARY_METRIC_BY_TYPE: dict[EntityType, tuple[str, str]] = {
    EntityType.REPO: ("stars_total", "stars"),
    EntityType.PAPER: ("upvotes", "upvotes"),
    EntityType.MODEL: ("likes", "likes"),
    EntityType.SPACE: ("likes", "likes"),
    EntityType.DISCUSSION: ("points", "points"),
    EntityType.ARTICLE: ("reactions", "reactions"),
}


def rekey_prior_observations(
    prior_observations: list[MetricObservation],
    slug_upgrades: list[SlugUpgrade],
) -> list[MetricObservation]:
    """Apply slug->ghid rekeying in memory so newly upgraded repos keep historical velocity."""
    upgrade_map = {u.old_entity_id: u.new_entity_id for u in slug_upgrades}
    if not upgrade_map:
        return list(prior_observations)

    dedup: dict[tuple[str, str, str, str], MetricObservation] = {}
    for obs in prior_observations:
        eid = upgrade_map.get(obs.entity_id, obs.entity_id)
        rekeyed = obs.model_copy(update={"entity_id": eid}) if eid != obs.entity_id else obs
        key = (rekeyed.entity_id, rekeyed.metric_name, rekeyed.metric_unit, rekeyed.bucket_date_utc)
        existing = dedup.get(key)
        if (
            existing is None
            or rekeyed.observed_at_utc > existing.observed_at_utc
            or (
                rekeyed.observed_at_utc == existing.observed_at_utc
                and rekeyed.value > existing.value
            )
        ):
            dedup[key] = rekeyed
    return list(dedup.values())


def _log_anchor_score(rate_per_day: float, anchor: float) -> float:
    if rate_per_day <= 0 or anchor <= 0:
        return 0.0
    score = 100.0 * math.log1p(rate_per_day) / math.log1p(anchor)
    return round(min(100.0, max(0.0, score)), 2)


def _anchor_for_metric(metric_name: str, scoring: ScoringConfig) -> float:
    a = scoring.velocity_anchors
    if metric_name in {"stars_total", "stars_24h", "stars_7d"}:
        return a.stars_per_day
    if metric_name == "upvotes":
        return a.upvotes_per_day
    if metric_name == "likes":
        return a.likes_per_day
    if metric_name == "points":
        return a.points_per_day
    if metric_name == "reactions":
        return max(30.0, scoring.hotness_anchors.devto_reactions)
    return a.stars_per_day


def compute_velocities(
    entities: list[CanonicalEntity],
    prior_observations: list[MetricObservation],
    slug_upgrades: list[SlugUpgrade],
    as_of_utc: datetime,
    scoring: ScoringConfig,
) -> None:
    """Populate entity.velocity in-place using strict measured windows and bounded source deltas."""
    if as_of_utc.tzinfo is None:
        as_of_utc = as_of_utc.replace(tzinfo=UTC)
    rekeyed = rekey_prior_observations(prior_observations, slug_upgrades)

    prior_index: dict[tuple[str, str, str], list[MetricObservation]] = {}
    for obs in rekeyed:
        t = obs.observed_at_utc.astimezone(UTC)
        if t >= as_of_utc:
            continue
        prior_index.setdefault((obs.entity_id, obs.metric_name, obs.metric_unit), []).append(obs)
    for lst in prior_index.values():
        lst.sort(key=lambda o: o.observed_at_utc)

    min_h = scoring.boards.velocity_min_hours
    max_h = scoring.boards.velocity_max_hours

    for ent in entities:
        primary = _PRIMARY_METRIC_BY_TYPE.get(ent.entity_type)
        measured_resolved = False

        if primary is not None:
            mname, munit = primary
            if mname in ent.metrics:
                v_now = float(ent.metrics[mname])
                candidates = prior_index.get((ent.entity_id, mname, munit), [])

                # Build compact daily sparkline trajectory (up to 10 UTC daily buckets)
                daily_buckets: dict[str, float] = {}
                for cand in candidates:
                    daily_buckets[cand.bucket_date_utc] = float(cand.value)
                daily_buckets[as_of_utc.strftime("%Y-%m-%d")] = v_now
                ordered_vals = [daily_buckets[d] for d in sorted(daily_buckets)]
                if len(ordered_vals) >= 2:
                    ent.metric_history = [round(v, 2) for v in ordered_vals[-10:]]

                qualifying: list[tuple[MetricObservation, float]] = []
                for cand in candidates:
                    dt_hours = (
                        as_of_utc - cand.observed_at_utc.astimezone(UTC)
                    ).total_seconds() / 3600.0
                    if min_h <= dt_hours <= max_h:
                        qualifying.append((cand, dt_hours))

                best_prior: MetricObservation | None = None
                best_dt_h = 0.0
                if qualifying:
                    daily_window = [
                        pair for pair in qualifying if 18.0 <= pair[1] <= 36.0
                    ]
                    if daily_window:
                        best_prior, best_dt_h = min(
                            daily_window, key=lambda pair: abs(pair[1] - 24.0)
                        )
                    else:
                        best_prior, best_dt_h = qualifying[-1]

                if best_prior is not None:
                    measured_resolved = True
                    raw_delta = v_now - best_prior.value
                    net_rate = raw_delta / (best_dt_h / 24.0)
                    if net_rate > 0:
                        score = _log_anchor_score(net_rate, _anchor_for_metric(mname, scoring))
                        ent.velocity = VelocityAssessment(
                            status=VelocityStatus.MEASURED_POSITIVE,
                            basis=VelocityBasis.MEASURED_DELTA,
                            metric_name=mname,
                            net_rate_per_day=round(net_rate, 4),
                            raw_delta=round(raw_delta, 4),
                            dt_hours=round(best_dt_h, 4),
                            velocity_score=score,
                            display_label=f"+{net_rate:.1f}/天 (实测{best_dt_h:.0f}h)",
                        )
                    elif net_rate == 0:
                        ent.velocity = VelocityAssessment(
                            status=VelocityStatus.FLAT,
                            basis=VelocityBasis.MEASURED_DELTA,
                            metric_name=mname,
                            net_rate_per_day=0.0,
                            raw_delta=0.0,
                            dt_hours=round(best_dt_h, 4),
                            velocity_score=None,
                            display_label=f"零净增长 (实测{best_dt_h:.0f}h)",
                        )
                    else:
                        ent.velocity = VelocityAssessment(
                            status=VelocityStatus.DECLINING,
                            basis=VelocityBasis.MEASURED_DELTA,
                            metric_name=mname,
                            net_rate_per_day=round(net_rate, 4),
                            raw_delta=round(raw_delta, 4),
                            dt_hours=round(best_dt_h, 4),
                            velocity_score=None,
                            display_label=f"{net_rate:.1f}/天 (净下降)",
                        )

        if measured_resolved:
            continue

        # Bounded source period deltas ONLY (never HF trendingScore, never stars/age_days!)
        stars_24h = float(ent.metrics.get("stars_24h", 0.0))
        stars_7d = float(ent.metrics.get("stars_7d", 0.0))
        stars_tot = float(ent.metrics.get("stars_total", 0.0))
        if ent.entity_type == EntityType.REPO and not ent.metric_history and stars_tot > 0:
            if stars_7d > 0 and stars_24h > 0 and stars_7d >= stars_24h:
                ent.metric_history = [
                    round(max(0.0, stars_tot - stars_7d), 2),
                    round(max(0.0, stars_tot - stars_24h), 2),
                    round(stars_tot, 2),
                ]
            elif stars_24h > 0:
                ent.metric_history = [
                    round(max(0.0, stars_tot - stars_24h), 2),
                    round(stars_tot, 2),
                ]
            elif stars_7d > 0:
                ent.metric_history = [
                    round(max(0.0, stars_tot - stars_7d), 2),
                    round(stars_tot, 2),
                ]
        if ent.entity_type == EntityType.REPO and stars_24h > 0:
            score = _log_anchor_score(stars_24h, scoring.velocity_anchors.stars_per_day)
            ent.velocity = VelocityAssessment(
                status=VelocityStatus.SOURCE_PERIOD_POSITIVE,
                basis=VelocityBasis.STARS_24H,
                metric_name="stars_24h",
                net_rate_per_day=round(stars_24h, 4),
                raw_delta=round(stars_24h, 4),
                dt_hours=24.0,
                velocity_score=score,
                display_label=f"+{int(stars_24h)} stars/24h (GH Trending)",
            )
        elif ent.entity_type == EntityType.REPO and stars_7d > 0:
            rate = stars_7d / 7.0
            score = _log_anchor_score(rate, scoring.velocity_anchors.stars_per_day)
            ent.velocity = VelocityAssessment(
                status=VelocityStatus.SOURCE_PERIOD_POSITIVE,
                basis=VelocityBasis.STARS_7D,
                metric_name="stars_7d",
                net_rate_per_day=round(rate, 4),
                raw_delta=round(stars_7d, 4),
                dt_hours=168.0,
                velocity_score=score,
                display_label=f"+{int(stars_7d)} stars/7d ({rate:.1f}/天)",
            )
        else:
            ent.velocity = VelocityAssessment(
                status=VelocityStatus.UNKNOWN,
                basis=VelocityBasis.NONE,
                metric_name=None,
                net_rate_per_day=None,
                raw_delta=None,
                dt_hours=None,
                velocity_score=None,
                display_label="增速待积累 (unknown)",
            )
