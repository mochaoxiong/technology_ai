"""SQLite WAL single source of truth for local observations, aliases, cache, and run logs."""

from __future__ import annotations

import json
import sqlite3
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

from tech_radar.models import (
    CanonicalEntity,
    CheckpointEntityMeta,
    EntityAlias,
    EntityRelation,
    LlmPresentation,
    MetricObservation,
    SlugUpgrade,
    SourceRunStatus,
)


def fmt_utc(dt: datetime) -> str:
    """Format datetime as fixed-width sortable UTC ISO-8601 string."""
    dt = dt.replace(tzinfo=UTC) if dt.tzinfo is None else dt.astimezone(UTC)
    return dt.strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def parse_utc(val: str) -> datetime:
    if val.endswith("Z"):
        val = val[:-1] + "+00:00"
    dt = datetime.fromisoformat(val)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


_SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS entities (
    entity_id TEXT PRIMARY KEY,
    entity_type TEXT NOT NULL,
    canonical_url TEXT NOT NULL,
    title TEXT NOT NULL,
    created_at_utc TEXT,
    published_at_utc TEXT,
    last_seen_utc TEXT NOT NULL,
    metadata_json TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS entity_aliases (
    alias_key TEXT NOT NULL,
    canonical_id TEXT NOT NULL,
    active INTEGER NOT NULL,
    bound_at_utc TEXT NOT NULL,
    created_at_utc TEXT,
    PRIMARY KEY (alias_key, canonical_id)
);
CREATE INDEX IF NOT EXISTS idx_alias_key ON entity_aliases(alias_key, active);

CREATE TABLE IF NOT EXISTS entity_relations (
    source_entity_id TEXT NOT NULL,
    relation TEXT NOT NULL,
    target_entity_id TEXT NOT NULL,
    PRIMARY KEY (source_entity_id, relation, target_entity_id)
);

CREATE TABLE IF NOT EXISTS metric_observations (
    entity_id TEXT NOT NULL,
    metric_name TEXT NOT NULL,
    metric_unit TEXT NOT NULL,
    bucket_date_utc TEXT NOT NULL,
    observed_at_utc TEXT NOT NULL,
    value REAL NOT NULL,
    PRIMARY KEY (entity_id, metric_name, metric_unit, bucket_date_utc)
);
CREATE INDEX IF NOT EXISTS idx_obs_entity ON metric_observations(entity_id, observed_at_utc);

CREATE TABLE IF NOT EXISTS source_runs (
    run_id TEXT NOT NULL,
    source_name TEXT NOT NULL,
    platform TEXT NOT NULL,
    status TEXT NOT NULL,
    fetched_count INTEGER NOT NULL,
    duration_ms INTEGER NOT NULL,
    message TEXT NOT NULL,
    started_at_utc TEXT NOT NULL,
    PRIMARY KEY (run_id, source_name)
);

CREATE TABLE IF NOT EXISTS llm_cache (
    entity_id TEXT NOT NULL,
    content_hash TEXT NOT NULL,
    provider TEXT NOT NULL,
    model TEXT NOT NULL,
    task TEXT NOT NULL,
    schema_version TEXT NOT NULL,
    payload_json TEXT NOT NULL,
    created_at_utc TEXT NOT NULL,
    PRIMARY KEY (entity_id, content_hash, provider, model, task, schema_version)
);

CREATE TABLE IF NOT EXISTS notification_log (
    run_id TEXT NOT NULL,
    channel TEXT NOT NULL,
    status TEXT NOT NULL,
    updated_at_utc TEXT NOT NULL,
    error_summary TEXT NOT NULL,
    PRIMARY KEY (run_id, channel)
);

CREATE TABLE IF NOT EXISTS content_cache (
    entity_id TEXT PRIMARY KEY,
    source_url TEXT NOT NULL,
    deep_text TEXT NOT NULL,
    core_excerpt TEXT NOT NULL,
    overview TEXT NOT NULL DEFAULT '',
    features_json TEXT NOT NULL DEFAULT '[]',
    extractor_version TEXT NOT NULL DEFAULT 'v1',
    fetched_at_utc TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS translation_cache (
    text_hash TEXT NOT NULL,
    target_lang TEXT NOT NULL,
    translated_text TEXT NOT NULL,
    provider TEXT NOT NULL,
    created_at_utc TEXT NOT NULL,
    PRIMARY KEY (text_hash, target_lang)
);
"""


class SqliteStore:
    """Manages SQLite persistence; never accessed by ingest/ or process/ directly."""

    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self._db_path), isolation_level=None)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._conn.execute("PRAGMA busy_timeout=5000")
        self._conn.execute("PRAGMA foreign_keys=ON")
        self._conn.executescript(_SCHEMA_SQL)
        self._ensure_content_cache_columns()

    def _ensure_content_cache_columns(self) -> None:
        cols = {
            str(r["name"])
            for r in self._conn.execute("PRAGMA table_info(content_cache)").fetchall()
        }
        migrations = (
            ("overview", "TEXT NOT NULL DEFAULT ''"),
            ("features_json", "TEXT NOT NULL DEFAULT '[]'"),
            ("extractor_version", "TEXT NOT NULL DEFAULT 'v1'"),
        )
        for col, col_def in migrations:
            if col not in cols:
                self._conn.execute(f"ALTER TABLE content_cache ADD COLUMN {col} {col_def}")

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> SqliteStore:
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()

    def load_aliases(self) -> dict[str, list[EntityAlias]]:
        rows = self._conn.execute(
            "SELECT alias_key, canonical_id, active, bound_at_utc, created_at_utc "
            "FROM entity_aliases ORDER BY alias_key, bound_at_utc DESC"
        ).fetchall()
        result: dict[str, list[EntityAlias]] = {}
        for r in rows:
            alias = EntityAlias(
                alias_key=r["alias_key"],
                canonical_id=r["canonical_id"],
                active=bool(r["active"]),
                bound_at_utc=parse_utc(r["bound_at_utc"]),
                created_at_utc=parse_utc(r["created_at_utc"]) if r["created_at_utc"] else None,
            )
            result.setdefault(alias.alias_key, []).append(alias)
        return result

    def load_observations(self, since_utc: datetime | None = None) -> list[MetricObservation]:
        if since_utc is not None:
            rows = self._conn.execute(
                "SELECT entity_id, metric_name, metric_unit, bucket_date_utc, "
                "observed_at_utc, value FROM metric_observations "
                "WHERE observed_at_utc >= ? "
                "ORDER BY entity_id, metric_name, observed_at_utc ASC",
                (fmt_utc(since_utc),),
            ).fetchall()
        else:
            rows = self._conn.execute(
                "SELECT entity_id, metric_name, metric_unit, bucket_date_utc, "
                "observed_at_utc, value FROM metric_observations "
                "ORDER BY entity_id, metric_name, observed_at_utc ASC"
            ).fetchall()
        return [
            MetricObservation(
                entity_id=r["entity_id"],
                metric_name=r["metric_name"],
                metric_unit=r["metric_unit"],
                bucket_date_utc=r["bucket_date_utc"],
                observed_at_utc=parse_utc(r["observed_at_utc"]),
                value=float(r["value"]),
            )
            for r in rows
        ]

    def load_entity_checkpoint_meta(self) -> list[CheckpointEntityMeta]:
        rows = self._conn.execute(
            "SELECT entity_id, last_seen_utc FROM entities ORDER BY entity_id ASC"
        ).fetchall()
        return [
            CheckpointEntityMeta(
                entity_id=r["entity_id"],
                last_seen_utc=parse_utc(r["last_seen_utc"]),
            )
            for r in rows
        ]

    def load_all_aliases_flat(self) -> list[EntityAlias]:
        rows = self._conn.execute(
            "SELECT alias_key, canonical_id, active, bound_at_utc, created_at_utc "
            "FROM entity_aliases ORDER BY alias_key ASC, canonical_id ASC"
        ).fetchall()
        return [
            EntityAlias(
                alias_key=r["alias_key"],
                canonical_id=r["canonical_id"],
                active=bool(r["active"]),
                bound_at_utc=parse_utc(r["bound_at_utc"]),
                created_at_utc=parse_utc(r["created_at_utc"]) if r["created_at_utc"] else None,
            )
            for r in rows
        ]

    def upsert_checkpoint_data(
        self,
        *,
        entities_meta: list[CheckpointEntityMeta],
        aliases: list[EntityAlias],
        observations: list[MetricObservation],
    ) -> None:
        self._conn.execute("BEGIN IMMEDIATE")
        try:
            for meta in entities_meta:
                etype = meta.entity_id.split(":", 1)[0] if ":" in meta.entity_id else "article"
                self._conn.execute(
                    """
                    INSERT INTO entities (
                        entity_id, entity_type, canonical_url, title,
                        created_at_utc, published_at_utc, last_seen_utc, metadata_json
                    ) VALUES (?, ?, '', ?, NULL, NULL, ?, '{}')
                    ON CONFLICT(entity_id) DO UPDATE SET
                        last_seen_utc = MAX(entities.last_seen_utc, excluded.last_seen_utc)
                    """,
                    (meta.entity_id, etype, meta.entity_id, fmt_utc(meta.last_seen_utc)),
                )
            for al in aliases:
                self._upsert_alias_cur(al)
            for obs in observations:
                self._upsert_observation_cur(obs)
            self._conn.execute("COMMIT")
        except Exception:
            self._conn.execute("ROLLBACK")
            raise

    def _upsert_alias_cur(self, al: EntityAlias) -> None:
        self._conn.execute(
            """
            INSERT INTO entity_aliases (
                alias_key, canonical_id, active, bound_at_utc, created_at_utc
            ) VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(alias_key, canonical_id) DO UPDATE SET
                active = CASE
                    WHEN excluded.bound_at_utc >= entity_aliases.bound_at_utc
                    THEN excluded.active
                    ELSE entity_aliases.active
                END,
                bound_at_utc = MAX(entity_aliases.bound_at_utc, excluded.bound_at_utc),
                created_at_utc = COALESCE(excluded.created_at_utc, entity_aliases.created_at_utc)
            """,
            (
                al.alias_key,
                al.canonical_id,
                1 if al.active else 0,
                fmt_utc(al.bound_at_utc),
                fmt_utc(al.created_at_utc) if al.created_at_utc else None,
            ),
        )

    def _upsert_observation_cur(self, obs: MetricObservation) -> None:
        obs_ts = fmt_utc(obs.observed_at_utc)
        self._conn.execute(
            """
            INSERT INTO metric_observations (
                entity_id, metric_name, metric_unit, bucket_date_utc, observed_at_utc, value
            ) VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(entity_id, metric_name, metric_unit, bucket_date_utc) DO UPDATE SET
                value = CASE
                    WHEN excluded.observed_at_utc > metric_observations.observed_at_utc
                        THEN excluded.value
                    WHEN excluded.observed_at_utc = metric_observations.observed_at_utc
                        THEN MAX(excluded.value, metric_observations.value)
                    ELSE metric_observations.value
                END,
                observed_at_utc = CASE
                    WHEN excluded.observed_at_utc > metric_observations.observed_at_utc
                        THEN excluded.observed_at_utc
                    ELSE metric_observations.observed_at_utc
                END
            """,
            (
                obs.entity_id,
                obs.metric_name,
                obs.metric_unit,
                obs.bucket_date_utc,
                obs_ts,
                float(obs.value),
            ),
        )

    def commit_rejected_attempt(
        self,
        *,
        run_id: str,
        started_at_utc: datetime,
        source_runs: list[SourceRunStatus],
    ) -> None:
        """Record ONLY source_runs telemetry on rejected runs; never mutate observations."""
        self._conn.execute("BEGIN IMMEDIATE")
        try:
            self._insert_source_runs_cur(run_id, started_at_utc, source_runs)
            self._conn.execute("COMMIT")
        except Exception:
            self._conn.execute("ROLLBACK")
            raise

    def _insert_source_runs_cur(
        self,
        run_id: str,
        started_at_utc: datetime,
        source_runs: list[SourceRunStatus],
    ) -> None:
        ts = fmt_utc(started_at_utc)
        for sr in source_runs:
            self._conn.execute(
                """
                INSERT OR REPLACE INTO source_runs (
                    run_id, source_name, platform, status,
                    fetched_count, duration_ms, message, started_at_utc
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    run_id,
                    sr.source_name,
                    sr.platform.value,
                    sr.status.value,
                    sr.fetched_count,
                    sr.duration_ms,
                    sr.message[:500],
                    ts,
                ),
            )

    def commit_run_state(
        self,
        *,
        run_id: str,
        started_at_utc: datetime,
        entities: list[CanonicalEntity],
        alias_updates: list[EntityAlias],
        slug_upgrades: list[SlugUpgrade],
        relations: list[EntityRelation],
        observations: list[MetricObservation],
        source_runs: list[SourceRunStatus],
    ) -> None:
        """Commit entities, slug->ghid rekeying, aliases, relations, observations, and runs."""
        self._conn.execute("BEGIN IMMEDIATE")
        try:
            # 1. Re-key any slug-only entity IDs upgraded to numeric ghid
            for upg in slug_upgrades:
                old_obs_rows = self._conn.execute(
                    "SELECT metric_name, metric_unit, bucket_date_utc, observed_at_utc, value "
                    "FROM metric_observations WHERE entity_id = ?",
                    (upg.old_entity_id,),
                ).fetchall()
                for row in old_obs_rows:
                    self._upsert_observation_cur(
                        MetricObservation(
                            entity_id=upg.new_entity_id,
                            metric_name=row["metric_name"],
                            metric_unit=row["metric_unit"],
                            bucket_date_utc=row["bucket_date_utc"],
                            observed_at_utc=parse_utc(row["observed_at_utc"]),
                            value=float(row["value"]),
                        )
                    )
                self._conn.execute(
                    "DELETE FROM metric_observations WHERE entity_id = ?",
                    (upg.old_entity_id,),
                )
                self._conn.execute(
                    "UPDATE OR IGNORE entity_relations SET source_entity_id = ? "
                    "WHERE source_entity_id = ?",
                    (upg.new_entity_id, upg.old_entity_id),
                )
                self._conn.execute(
                    "UPDATE OR IGNORE entity_relations SET target_entity_id = ? "
                    "WHERE target_entity_id = ?",
                    (upg.new_entity_id, upg.old_entity_id),
                )
                self._conn.execute(
                    "DELETE FROM entity_relations WHERE source_entity_id = ? "
                    "OR target_entity_id = ?",
                    (upg.old_entity_id, upg.old_entity_id),
                )
                self._conn.execute(
                    "UPDATE OR IGNORE content_cache SET entity_id = ? WHERE entity_id = ?",
                    (upg.new_entity_id, upg.old_entity_id),
                )
                self._conn.execute(
                    "DELETE FROM content_cache WHERE entity_id = ?",
                    (upg.old_entity_id,),
                )
                self._conn.execute(
                    "UPDATE OR IGNORE llm_cache SET entity_id = ? WHERE entity_id = ?",
                    (upg.new_entity_id, upg.old_entity_id),
                )
                self._conn.execute(
                    "DELETE FROM llm_cache WHERE entity_id = ?",
                    (upg.old_entity_id,),
                )
                self._conn.execute(
                    "DELETE FROM entities WHERE entity_id = ?",
                    (upg.old_entity_id,),
                )

            # 2. Upsert entities (strict public metadata summary only)
            for ent in entities:
                meta = {
                    "primary_domain": ent.primary_domain,
                    "platforms": [p.value for p in ent.platforms],
                    "signal_tier": ent.signal_tier.value,
                }
                self._conn.execute(
                    """
                    INSERT INTO entities (
                        entity_id, entity_type, canonical_url, title,
                        created_at_utc, published_at_utc, last_seen_utc, metadata_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(entity_id) DO UPDATE SET
                        canonical_url = excluded.canonical_url,
                        title = excluded.title,
                        created_at_utc = COALESCE(
                            excluded.created_at_utc, entities.created_at_utc
                        ),
                        published_at_utc = COALESCE(
                            entities.published_at_utc, excluded.published_at_utc
                        ),
                        last_seen_utc = MAX(entities.last_seen_utc, excluded.last_seen_utc),
                        metadata_json = excluded.metadata_json
                    """,
                    (
                        ent.entity_id,
                        ent.entity_type.value,
                        ent.canonical_url,
                        ent.title,
                        fmt_utc(ent.created_at_utc) if ent.created_at_utc else None,
                        fmt_utc(ent.published_at_utc) if ent.published_at_utc else None,
                        fmt_utc(ent.last_seen_utc),
                        json.dumps(meta, ensure_ascii=False),
                    ),
                )

            # 3. Upsert aliases, relations, observations, source runs
            for al in alias_updates:
                self._upsert_alias_cur(al)
            for rel in relations:
                self._conn.execute(
                    "INSERT OR IGNORE INTO entity_relations "
                    "(source_entity_id, relation, target_entity_id) VALUES (?, ?, ?)",
                    (rel.source_entity_id, rel.relation, rel.target_entity_id),
                )
            for obs in observations:
                self._upsert_observation_cur(obs)
            self._insert_source_runs_cur(run_id, started_at_utc, source_runs)
            self._prune_old_records_cur(started_at_utc)

            self._conn.execute("COMMIT")
        except Exception:
            self._conn.execute("ROLLBACK")
            raise

    def _prune_old_records_cur(self, as_of_utc: datetime, retention_days: int = 90) -> None:
        cutoff = fmt_utc(as_of_utc - timedelta(days=retention_days))
        self._conn.execute(
            "DELETE FROM metric_observations WHERE observed_at_utc < ? "
            "OR metric_name NOT IN ('stars_total', 'upvotes', 'likes', 'points', 'reactions')",
            (cutoff,),
        )
        self._conn.execute(
            "DELETE FROM content_cache WHERE fetched_at_utc < ?",
            (cutoff,),
        )

    def get_llm_cache(
        self,
        *,
        entity_id: str,
        content_hash: str,
        provider: str,
        model: str,
        task: str,
        schema_version: str,
    ) -> LlmPresentation | None:
        row = self._conn.execute(
            "SELECT payload_json FROM llm_cache WHERE entity_id = ? AND content_hash = ? "
            "AND provider = ? AND model = ? AND task = ? AND schema_version = ?",
            (entity_id, content_hash, provider, model, task, schema_version),
        ).fetchone()
        if not row:
            return None
        try:
            return LlmPresentation.model_validate_json(row["payload_json"])
        except Exception:
            return None

    def put_llm_cache(
        self,
        *,
        entity_id: str,
        content_hash: str,
        provider: str,
        model: str,
        task: str,
        schema_version: str,
        presentation: LlmPresentation,
        created_at_utc: datetime,
    ) -> None:
        self._conn.execute(
            """
            INSERT OR REPLACE INTO llm_cache (
                entity_id, content_hash, provider, model, task,
                schema_version, payload_json, created_at_utc
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entity_id,
                content_hash,
                provider,
                model,
                task,
                schema_version,
                presentation.model_dump_json(),
                fmt_utc(created_at_utc),
            ),
        )

    def get_content_cache(
        self,
        *,
        entity_id: str,
        min_fetched_at_utc: datetime,
    ) -> tuple[str, str] | None:
        row = self._conn.execute(
            "SELECT deep_text, core_excerpt FROM content_cache "
            "WHERE entity_id = ? AND fetched_at_utc >= ?",
            (entity_id, fmt_utc(min_fetched_at_utc)),
        ).fetchone()
        if not row:
            return None
        return str(row["deep_text"]), str(row["core_excerpt"])

    def put_content_cache(
        self,
        *,
        entity_id: str,
        source_url: str,
        deep_text: str,
        core_excerpt: str,
        fetched_at_utc: datetime,
    ) -> None:
        self._conn.execute(
            """
            INSERT OR REPLACE INTO content_cache (
                entity_id, source_url, deep_text, core_excerpt, fetched_at_utc
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (entity_id, source_url[:500], deep_text, core_excerpt, fmt_utc(fetched_at_utc)),
        )

    def get_structured_content_cache(
        self,
        *,
        entity_id: str,
        min_fetched_at_utc: datetime,
        expected_version: str = "v5",
    ) -> tuple[str, str, list[str], str] | None:
        row = self._conn.execute(
            "SELECT deep_text, overview, features_json, core_excerpt FROM content_cache "
            "WHERE entity_id = ? AND fetched_at_utc >= ? AND extractor_version = ?",
            (entity_id, fmt_utc(min_fetched_at_utc), expected_version),
        ).fetchone()
        if not row:
            return None
        try:
            raw_features = json.loads(row["features_json"] or "[]")
            features = (
                [str(x) for x in raw_features if str(x).strip()]
                if isinstance(raw_features, list)
                else []
            )
        except Exception:
            features = []
        return (
            str(row["deep_text"]),
            str(row["overview"]),
            features,
            str(row["core_excerpt"]),
        )

    def put_structured_content_cache(
        self,
        *,
        entity_id: str,
        source_url: str,
        deep_text: str,
        overview: str,
        features: list[str],
        core_excerpt: str,
        fetched_at_utc: datetime,
        extractor_version: str = "v5",
    ) -> None:
        self._conn.execute(
            """
            INSERT OR REPLACE INTO content_cache (
                entity_id, source_url, deep_text, core_excerpt,
                overview, features_json, extractor_version, fetched_at_utc
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                entity_id,
                source_url[:500],
                deep_text,
                core_excerpt,
                overview,
                json.dumps(features, ensure_ascii=False),
                extractor_version,
                fmt_utc(fetched_at_utc),
            ),
        )

    def get_translation_cache(self, text_hash: str, target_lang: str) -> str | None:
        row = self._conn.execute(
            "SELECT translated_text FROM translation_cache WHERE text_hash = ? AND target_lang = ?",
            (text_hash, target_lang),
        ).fetchone()
        return str(row["translated_text"]) if row else None

    def get_translation_cache_any(
        self, text_hash: str, target_langs: tuple[str, ...]
    ) -> str | None:
        """Look up translated_text across preferred target_lang versions in priority order."""
        for lang in target_langs:
            val = self.get_translation_cache(text_hash, lang)
            if val:
                return val
        return None

    def put_translation_cache(
        self,
        *,
        text_hash: str,
        target_lang: str,
        translated_text: str,
        provider: str,
        created_at_utc: datetime,
    ) -> None:
        self._conn.execute(
            """
            INSERT OR REPLACE INTO translation_cache (
                text_hash, target_lang, translated_text, provider, created_at_utc
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (text_hash, target_lang, translated_text, provider, fmt_utc(created_at_utc)),
        )

    def get_notification_status(self, run_id: str, channel: str) -> str | None:
        row = self._conn.execute(
            "SELECT status FROM notification_log WHERE run_id = ? AND channel = ?",
            (run_id, channel),
        ).fetchone()
        return str(row["status"]) if row else None

    def set_notification_status(
        self,
        *,
        run_id: str,
        channel: str,
        status: str,
        updated_at_utc: datetime,
        error_summary: str = "",
    ) -> None:
        self._conn.execute(
            """
            INSERT OR REPLACE INTO notification_log (
                run_id, channel, status, updated_at_utc, error_summary
            ) VALUES (?, ?, ?, ?, ?)
            """,
            (run_id, channel, status, fmt_utc(updated_at_utc), error_summary[:300]),
        )

    def get_latest_source_runs(self) -> list[dict[str, Any]]:
        row = self._conn.execute(
            "SELECT run_id FROM source_runs ORDER BY started_at_utc DESC LIMIT 1"
        ).fetchone()
        if not row:
            return []
        rows = self._conn.execute(
            "SELECT run_id, source_name, platform, status, fetched_count, "
            "duration_ms, message, started_at_utc FROM source_runs "
            "WHERE run_id = ? ORDER BY source_name ASC",
            (row["run_id"],),
        ).fetchall()
        return [dict(r) for r in rows]
