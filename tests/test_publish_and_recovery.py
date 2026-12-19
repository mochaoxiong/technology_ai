"""Offline tests for publish gate, crash/budget safety, lock contention, and rollback."""

from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from tech_radar.config import PublishGateConfig, load_app_config
from tech_radar.display.release_builder import (
    ReleaseExistsError,
    load_manifest,
    rollback_release,
    stage_release,
)
from tech_radar.ingest.base import SourceCollector
from tech_radar.models import (
    CheckpointEntityMeta,
    EntityType,
    MetricObservation,
    Platform,
    PublishStatus,
    RadarBundle,
    RawRecord,
    SourceResult,
    SourceRunStatus,
    SourceStatus,
)
from tech_radar.pipeline import PipelinePaths, evaluate_publish_gate, run_pipeline
from tech_radar.storage.checkpoint import (
    CheckpointBudgetError,
    CheckpointError,
    import_checkpoint,
    stage_checkpoint,
)
from tech_radar.storage.locks import LockBusyError, ProcessFileLock
from tech_radar.storage.sqlite_store import SqliteStore

AS_OF = datetime(2026, 11, 24, 4, 0, tzinfo=UTC)


class StubCollector(SourceCollector):
    def __init__(
        self, source_name: str, platform: Platform, status: SourceStatus, count: int
    ) -> None:
        self.name = source_name
        self.platform = platform
        self._status = status
        self._count = count

    def collect(self, as_of_utc: datetime) -> SourceResult:
        recs = [
            RawRecord(
                source_name=self.name,
                platform=self.platform,
                entity_type=EntityType.REPO,
                source_record_id=f"{self.name}-{i}",
                title=f"{self.name}/mfg-vision-{i}",
                url=f"https://github.com/{self.name}/mfg-vision-{i}",
                description="Industrial defect detection with TensorRT LLM agent",
                github_id=10000 + hash((self.name, i)) % 100000,
                github_slug=f"{self.name}/mfg-vision-{i}",
                created_at_utc=as_of_utc - timedelta(hours=8),
                published_at_utc=as_of_utc - timedelta(hours=8),
                fetched_at_utc=as_of_utc,
                metrics={"stars_total": float(100 + i), "stars_24h": float(20 + i)},
            )
            for i in range(self._count)
        ]
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=self._status,
            records=recs,
            duration_ms=10,
            message=self._status.value,
            started_at_utc=as_of_utc,
        )


def _core_runs(ok_count: int) -> list[SourceRunStatus]:
    names = [
        "github_trending",
        "github_rising",
        "huggingface_papers",
        "huggingface_models",
        "hackernews",
        "arxiv",
        "rss_feeds",
    ]
    return [
        SourceRunStatus(
            source_name=n,
            platform=Platform.GITHUB,
            status=SourceStatus.OK if idx < ok_count else SourceStatus.ERROR,
            fetched_count=5 if idx < ok_count else 0,
            duration_ms=10,
            message="test",
        )
        for idx, n in enumerate(names)
    ]


def test_publish_gate_gap_free_truth_table() -> None:
    gate = PublishGateConfig()
    assert evaluate_publish_gate(_core_runs(3), 10, gate)[0] == PublishStatus.OK
    assert evaluate_publish_gate(_core_runs(3), 7, gate)[0] == PublishStatus.DEGRADED
    assert evaluate_publish_gate(_core_runs(2), 5, gate)[0] == PublishStatus.DEGRADED
    assert evaluate_publish_gate(_core_runs(1), 20, gate)[0] == PublishStatus.REJECTED
    assert evaluate_publish_gate(_core_runs(5), 4, gate)[0] == PublishStatus.REJECTED


def test_rejected_run_and_crash_before_switch_preserve_prior_manifest(tmp_path: Path) -> None:
    cfg = load_app_config(Path("config"))
    paths = PipelinePaths.from_root(tmp_path)
    cp_path = paths.state_dir / "metrics_checkpoint.json"

    # Run 1: healthy run establishes published release r1 + checkpoint
    cols_ok = [
        StubCollector("github_trending", Platform.GITHUB, SourceStatus.OK, 4),
        StubCollector("github_rising", Platform.GITHUB, SourceStatus.OK, 4),
        StubCollector("huggingface_papers", Platform.HUGGINGFACE, SourceStatus.OK, 4),
        StubCollector("hackernews", Platform.HACKERNEWS, SourceStatus.OK, 4),
        StubCollector("rss_feeds", Platform.RSS, SourceStatus.OK, 4),
    ]
    out1 = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF - timedelta(hours=24),
        run_id="run-001",
        enable_llm=False,
        enable_notify=False,
        checkpoint_out=cp_path,
        collectors=cols_ok,
    )
    assert out1.exit_code == 0
    assert out1.publish_status == PublishStatus.OK
    manifest_before = (paths.site_dir / "data" / "manifest.json").read_bytes()
    cp_before = cp_path.read_bytes()

    with SqliteStore(paths.data_dir / "radar.db") as store:
        obs_count_before = len(store.load_observations())

    # Run 2: only 1 RSS succeeds -> REJECTED; manifest, checkpoint, and SQLite stay untouched!
    cols_fail = [
        StubCollector("github_trending", Platform.GITHUB, SourceStatus.ERROR, 0),
        StubCollector("github_rising", Platform.GITHUB, SourceStatus.ERROR, 0),
        StubCollector("rss_feeds", Platform.RSS, SourceStatus.OK, 15),
    ]
    out2 = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="run-002-rejected",
        enable_llm=False,
        enable_notify=False,
        checkpoint_out=cp_path,
        collectors=cols_fail,
    )
    assert out2.exit_code == 2
    assert out2.publish_status == PublishStatus.REJECTED
    assert (paths.site_dir / "data" / "manifest.json").read_bytes() == manifest_before
    assert cp_path.read_bytes() == cp_before
    attempt = json.loads((paths.state_dir / "last_attempt.json").read_text(encoding="utf-8"))
    assert attempt["publish_status"] == "rejected"

    with SqliteStore(paths.data_dir / "radar.db") as store:
        assert len(store.load_observations()) == obs_count_before

    # Run 3: crash before manifest switch -> manifest & checkpoint stay byte-identical!
    def boom() -> None:
        raise RuntimeError("injected crash before manifest switch")

    with pytest.raises(RuntimeError, match="injected crash"):
        run_pipeline(
            cfg=cfg,
            paths=paths,
            as_of_utc=AS_OF + timedelta(hours=1),
            run_id="run-003-crash",
            enable_llm=False,
            enable_notify=False,
            checkpoint_out=cp_path,
            collectors=cols_ok,
            before_manifest_switch_hook=boom,
        )
    assert (paths.site_dir / "data" / "manifest.json").read_bytes() == manifest_before
    assert cp_path.read_bytes() == cp_before


def test_checkpoint_errors_compaction_budget_and_rollback(tmp_path: Path) -> None:
    cfg = load_app_config(Path("config"))
    paths = PipelinePaths.from_root(tmp_path)

    # 1. Corrupt & unsupported checkpoint must raise CheckpointError
    bad_json = tmp_path / "bad.json"
    bad_json.write_text("{not valid json", encoding="utf-8")
    bad_ver = tmp_path / "v99.json"
    bad_ver.write_text(
        json.dumps({"schema_version": 99, "as_of_utc": AS_OF.isoformat()}), encoding="utf-8"
    )
    with SqliteStore(paths.data_dir / "test.db") as store:
        with pytest.raises(CheckpointError):
            import_checkpoint(store, bad_json)
        with pytest.raises(CheckpointError):
            import_checkpoint(store, bad_ver)

    # 2. Protected entities alone exceeding impossible max_bytes raises CheckpointBudgetError
    prot_obs = [
        MetricObservation(
            entity_id=f"repo:ghid:{i}",
            metric_name="stars_total",
            metric_unit="stars",
            bucket_date_utc="2026-11-24",
            observed_at_utc=AS_OF,
            value=100.0 + i,
        )
        for i in range(50)
    ]
    prot_meta = [
        CheckpointEntityMeta(entity_id=f"repo:ghid:{i}", last_seen_utc=AS_OF) for i in range(50)
    ]
    with pytest.raises(CheckpointBudgetError):
        stage_checkpoint(
            entities_meta=prot_meta,
            aliases=[],
            observations=prot_obs,
            protected_entity_ids={f"repo:ghid:{i}" for i in range(50)},
            as_of_utc=AS_OF,
            retention_days=30,
            max_entities=2000,
            max_bytes=500,  # impossible for 50 protected items
            tmp_path=tmp_path / "cp_fail.tmp",
        )

    # 3. Non-protected oldest-first eviction + protected 2-point compaction succeeds cleanly
    many_obs = list(prot_obs[:3]) + [
        MetricObservation(
            entity_id=f"repo:ghid:{i}",
            metric_name="stars_total",
            metric_unit="stars",
            bucket_date_utc=f"2026-11-{10 + d:02d}",
            observed_at_utc=AS_OF - timedelta(days=14 - d),
            value=float(10 + d),
        )
        for i in range(100, 140)
        for d in range(5)
    ]
    many_meta = list(prot_meta[:3]) + [
        CheckpointEntityMeta(
            entity_id=f"repo:ghid:{i}",
            last_seen_utc=AS_OF - timedelta(days=150 - i),
        )
        for i in range(100, 140)
    ]
    stats = stage_checkpoint(
        entities_meta=many_meta,
        aliases=[],
        observations=many_obs,
        protected_entity_ids={"repo:ghid:0", "repo:ghid:1", "repo:ghid:2"},
        as_of_utc=AS_OF,
        retention_days=30,
        max_entities=2000,
        max_bytes=2000,
        tmp_path=tmp_path / "cp_ok.tmp",
    )
    assert stats.byte_size <= 2000
    assert stats.evicted_entities_count > 0

    # 4. Two runs -> rollback leaves checkpoint untouched and switches manifest back!
    cp_path = paths.state_dir / "metrics_checkpoint.json"
    cols = [
        StubCollector("github_trending", Platform.GITHUB, SourceStatus.OK, 4),
        StubCollector("github_rising", Platform.GITHUB, SourceStatus.OK, 4),
        StubCollector("huggingface_papers", Platform.HUGGINGFACE, SourceStatus.OK, 4),
    ]
    run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF - timedelta(hours=24),
        run_id="rel-a",
        enable_llm=False,
        enable_notify=False,
        checkpoint_out=cp_path,
        collectors=cols,
    )
    run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="rel-b",
        enable_llm=False,
        enable_notify=False,
        checkpoint_out=cp_path,
        collectors=cols,
    )
    cp_after_b = cp_path.read_bytes()
    assert load_manifest(paths.site_dir).current_run_id == "rel-b"

    rolled = rollback_release(paths.site_dir, "rel-a", now_utc=AS_OF + timedelta(minutes=5))
    assert rolled.current_run_id == "rel-a"
    assert cp_path.read_bytes() == cp_after_b  # checkpoint NEVER regresses!

    # 5. Immutable run_id guard
    bundle_a = RadarBundle.model_validate_json(
        (paths.site_dir / "releases" / "rel-a" / "bundle.json").read_text(encoding="utf-8")
    )
    with pytest.raises(ReleaseExistsError):
        stage_release(paths.site_dir, bundle_a, "# dup")


def test_process_lock_contention(tmp_path: Path) -> None:
    lock_file = tmp_path / ".radar.lock"
    with ProcessFileLock(lock_file):
        second = ProcessFileLock(lock_file)
        with pytest.raises(LockBusyError):
            second.acquire()
