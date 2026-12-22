"""Explicit CI checkpoint import, budget-enforced compaction, and staging."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path

from pydantic import ValidationError

from tech_radar.models import (
    CheckpointEntityMeta,
    CheckpointFile,
    EntityAlias,
    MetricObservation,
)
from tech_radar.process.identity import CUMULATIVE_VELOCITY_METRICS
from tech_radar.storage.sqlite_store import SqliteStore


class CheckpointError(RuntimeError):
    """Raised when a checkpoint file is corrupt, unreadable, or has an unsupported schema."""


class CheckpointBudgetError(CheckpointError):
    """Raised when even compacted protected entities exceed max_bytes or max_entities."""


@dataclass(frozen=True)
class CheckpointStats:
    byte_size: int
    entity_count: int
    alias_count: int
    observation_count: int
    evicted_entities_count: int
    compacted: bool


def create_empty_checkpoint(as_of_utc: datetime, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    cp = CheckpointFile(schema_version=1, as_of_utc=as_of_utc)
    path.write_text(cp.model_dump_json(), encoding="utf-8")


def import_checkpoint(store: SqliteStore, path: Path) -> int:
    """Validate and idempotently hydrate a checkpoint into SQLite."""
    if not path.exists():
        raise CheckpointError(f"Checkpoint file does not exist: {path}")
    try:
        raw_text = path.read_text(encoding="utf-8")
        raw_obj = json.loads(raw_text)
    except Exception as exc:
        raise CheckpointError(f"Corrupt checkpoint JSON at {path}: {exc}") from exc

    if not isinstance(raw_obj, dict) or raw_obj.get("schema_version") != 1:
        raise CheckpointError(
            f"Unsupported checkpoint schema_version: "
            f"{raw_obj.get('schema_version') if isinstance(raw_obj, dict) else type(raw_obj)}"
        )

    try:
        cp = CheckpointFile.model_validate(raw_obj)
    except ValidationError as exc:
        raise CheckpointError(f"Checkpoint schema validation failed: {exc}") from exc

    store.upsert_checkpoint_data(
        entities_meta=cp.entities,
        aliases=cp.aliases,
        observations=cp.observations,
    )
    return len(cp.observations)


_RING_ANCHOR_HOURS: tuple[float, ...] = (24.0, 72.0, 168.0, 336.0)


def _compact_observations_for_entity(
    obs_list: list[MetricObservation],
    as_of_utc: datetime,
    *,
    min_hours: float = 12.0,
    max_hours: float = 168.0,
    max_anchors: int = 5,
) -> list[MetricObservation]:
    """Keep a 5-anchor ring buffer ([T, ~1d, ~3d, ~7d, ~14d]) or 2-point minimal baseline."""
    by_metric: dict[tuple[str, str], list[MetricObservation]] = {}
    for o in obs_list:
        if o.metric_name not in CUMULATIVE_VELOCITY_METRICS:
            continue
        by_metric.setdefault((o.metric_name, o.metric_unit), []).append(o)

    kept: list[MetricObservation] = []
    for key in sorted(by_metric):
        series = sorted(by_metric[key], key=lambda x: x.observed_at_utc)
        latest = series[-1]
        selected_by_bucket: dict[str, MetricObservation] = {latest.bucket_date_utc: latest}
        prior_cands = series[:-1]

        # Always secure a qualifying [min_hours, max_hours] velocity baseline first
        best_prior: MetricObservation | None = None
        for cand in reversed(prior_cands):
            dt_hours = (latest.observed_at_utc - cand.observed_at_utc).total_seconds() / 3600.0
            if min_hours <= dt_hours <= max_hours:
                best_prior = cand
                break
        if best_prior is not None:
            selected_by_bucket[best_prior.bucket_date_utc] = best_prior

        if max_anchors > 2 and prior_cands:
            for target_h in _RING_ANCHOR_HOURS:
                if len(selected_by_bucket) >= max_anchors:
                    break
                best_ring = min(
                    prior_cands,
                    key=lambda c: abs(
                        ((latest.observed_at_utc - c.observed_at_utc).total_seconds() / 3600.0)
                        - target_h
                    ),
                )
                dt_ring = (
                    latest.observed_at_utc - best_ring.observed_at_utc
                ).total_seconds() / 3600.0
                if dt_ring >= min_hours:
                    selected_by_bucket.setdefault(best_ring.bucket_date_utc, best_ring)

        kept.extend(
            sorted(selected_by_bucket.values(), key=lambda x: x.observed_at_utc)
        )
    return kept


def _serialize_checkpoint(
    as_of_utc: datetime,
    entities: list[CheckpointEntityMeta],
    aliases: list[EntityAlias],
    observations: list[MetricObservation],
) -> bytes:
    cp = CheckpointFile(
        schema_version=1,
        as_of_utc=as_of_utc,
        entities=sorted(entities, key=lambda e: e.entity_id),
        aliases=sorted(aliases, key=lambda a: (a.alias_key, a.canonical_id)),
        observations=sorted(
            observations,
            key=lambda o: (o.entity_id, o.metric_name, o.metric_unit, o.bucket_date_utc),
        ),
    )
    return cp.model_dump_json().encode("utf-8")


def stage_checkpoint(
    *,
    entities_meta: list[CheckpointEntityMeta],
    aliases: list[EntityAlias],
    observations: list[MetricObservation],
    protected_entity_ids: set[str],
    top_priority_ids: set[str] | None = None,
    as_of_utc: datetime,
    retention_days: int,
    max_entities: int,
    max_bytes: int,
    tmp_path: Path,
) -> CheckpointStats:
    """Stage a strictly bounded checkpoint file to tmp_path before public manifest switch."""
    if as_of_utc.tzinfo is None:
        as_of_utc = as_of_utc.replace(tzinfo=UTC)
    cutoff = as_of_utc - timedelta(days=retention_days)
    ephemeral_cutoff = as_of_utc - timedelta(days=min(7, retention_days))
    top_ids = top_priority_ids or set()

    def _is_ephemeral(eid: str) -> bool:
        return eid.startswith(("discussion:", "article:", "post:"))

    # Filter observations inside per-type retention window and strictly to cumulative metrics
    kept_obs = [
        o
        for o in observations
        if o.metric_name in CUMULATIVE_VELOCITY_METRICS
        and o.observed_at_utc.astimezone(UTC)
        >= (ephemeral_cutoff if _is_ephemeral(o.entity_id) else cutoff)
    ]
    obs_by_entity: dict[str, list[MetricObservation]] = {}
    for o in kept_obs:
        obs_by_entity.setdefault(o.entity_id, []).append(o)

    # Prune stale aliases and index active/recent aliases
    kept_aliases = [
        al
        for al in aliases
        if al.active or al.bound_at_utc.astimezone(UTC) >= cutoff
    ]
    aliased_entity_ids = {al.canonical_id for al in kept_aliases}

    # Drop zero-metric, zero-alias non-protected entities (e.g. arXiv papers / RSS without velocity)
    meta_by_id: dict[str, CheckpointEntityMeta] = {}
    for m in entities_meta:
        eff_cutoff = ephemeral_cutoff if _is_ephemeral(m.entity_id) else cutoff
        if m.last_seen_utc.astimezone(UTC) < eff_cutoff and m.entity_id not in protected_entity_ids:
            continue
        if (
            m.entity_id not in protected_entity_ids
            and m.entity_id not in obs_by_entity
            and m.entity_id not in aliased_entity_ids
        ):
            continue
        meta_by_id[m.entity_id] = m
    for eid, olist in obs_by_entity.items():
        if eid not in meta_by_id:
            latest_ts = max(o.observed_at_utc for o in olist)
            meta_by_id[eid] = CheckpointEntityMeta(entity_id=eid, last_seen_utc=latest_ts)

    # Aliases only for known entities (plus protected)
    aliases_by_entity: dict[str, list[EntityAlias]] = {}
    for al in kept_aliases:
        if al.canonical_id in meta_by_id or al.canonical_id in protected_entity_ids:
            aliases_by_entity.setdefault(al.canonical_id, []).append(al)

    # Ensure every protected entity has metadata entry
    for pid in protected_entity_ids:
        if pid not in meta_by_id:
            meta_by_id[pid] = CheckpointEntityMeta(entity_id=pid, last_seen_utc=as_of_utc)

    if len(protected_entity_ids) > max_entities:
        raise CheckpointBudgetError(
            f"Protected entities count ({len(protected_entity_ids)}) "
            f"exceeds max_entities={max_entities}"
        )

    # Sort non-protected entities: evict ephemeral discussions/articles BEFORE repo/model baselines
    non_protected = sorted(
        [m for eid, m in meta_by_id.items() if eid not in protected_entity_ids],
        key=lambda m: (
            0 if _is_ephemeral(m.entity_id) else 1,
            m.last_seen_utc.astimezone(UTC),
            m.entity_id,
        ),
    )
    active_ids = set(meta_by_id.keys())
    evicted = 0

    # Step 1: Enforce max_entities by evicting oldest non-protected entities
    while len(active_ids) > max_entities and non_protected:
        victim = non_protected.pop(0)
        active_ids.discard(victim.entity_id)
        evicted += 1

    def gather_payload(
        compacted_tier: int = 0,
    ) -> tuple[list[CheckpointEntityMeta], list[EntityAlias], list[MetricObservation], bytes]:
        e_list = [meta_by_id[eid] for eid in active_ids]
        a_list: list[EntityAlias] = []
        o_list: list[MetricObservation] = []
        for eid in active_ids:
            a_list.extend(aliases_by_entity.get(eid, []))
            raw_obs = obs_by_entity.get(eid, [])
            if compacted_tier >= 3 or _is_ephemeral(eid):
                o_list.extend(
                    _compact_observations_for_entity(raw_obs, as_of_utc, max_anchors=2)
                )
            elif compacted_tier == 2 or (compacted_tier == 1 and eid not in top_ids):
                o_list.extend(
                    _compact_observations_for_entity(raw_obs, as_of_utc, max_anchors=3)
                )
            else:
                # Tier 0: cap per-entity history to 5-anchor ring buffer so size stays O(N)
                o_list.extend(
                    _compact_observations_for_entity(raw_obs, as_of_utc, max_anchors=5)
                )
        blob = _serialize_checkpoint(as_of_utc, e_list, a_list, o_list)
        return e_list, a_list, o_list, blob

    e_list, a_list, o_list, blob = gather_payload(compacted_tier=0)

    # Step 2: Evict remaining non-protected entities if over max_bytes
    while len(blob) > max_bytes and non_protected:
        # Evict in batches if very large, then 1-by-1 near boundary
        batch = max(1, len(non_protected) // 4) if len(blob) > max_bytes * 1.5 else 1
        for _ in range(min(batch, len(non_protected))):
            victim = non_protected.pop(0)
            active_ids.discard(victim.entity_id)
            evicted += 1
        e_list, a_list, o_list, blob = gather_payload(compacted_tier=0)

    compacted = False
    # Step 3: Proactively compact non-top-priority observations once above 80% of max_bytes
    if len(blob) > int(max_bytes * 0.80):
        compacted = True
        e_list, a_list, o_list, blob = gather_payload(compacted_tier=1)

    # Step 4: Compact ALL protected entities to 5-anchor ring buffer if still over max_bytes
    if len(blob) > max_bytes:
        compacted = True
        e_list, a_list, o_list, blob = gather_payload(compacted_tier=2)

    # Step 5: Emergency 2-point minimal baseline before raising CheckpointBudgetError
    if len(blob) > max_bytes:
        compacted = True
        e_list, a_list, o_list, blob = gather_payload(compacted_tier=3)

    if len(blob) > max_bytes:
        raise CheckpointBudgetError(
            f"Protected entities exceed checkpoint max_bytes={max_bytes} even after compaction "
            f"(actual={len(blob)} bytes)"
        )

    tmp_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path.write_bytes(blob)
    # Round-trip validation
    CheckpointFile.model_validate_json(tmp_path.read_text(encoding="utf-8"))

    return CheckpointStats(
        byte_size=len(blob),
        entity_count=len(e_list),
        alias_count=len(a_list),
        observation_count=len(o_list),
        evicted_entities_count=evicted,
        compacted=compacted,
    )
