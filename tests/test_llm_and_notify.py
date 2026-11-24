"""Offline tests for LLM caching/budget/fallback/immutability and Webhook deduplication."""

from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

import httpx

from tech_radar.adapters.llm_client import LlmClient
from tech_radar.adapters.webhook_client import WebhookClient
from tech_radar.config import load_app_config
from tech_radar.ingest.base import SourceCollector
from tech_radar.models import (
    EntityType,
    Platform,
    RadarBundle,
    RawRecord,
    SourceResult,
    SourceStatus,
)
from tech_radar.notify.dispatcher import dispatch_notifications
from tech_radar.pipeline import PipelinePaths, run_pipeline
from tech_radar.storage.sqlite_store import SqliteStore

AS_OF = datetime(2026, 11, 24, 4, 0, tzinfo=UTC)


class _SampleCollector(SourceCollector):
    def __init__(self, source_name: str, platform: Platform, count: int) -> None:
        self.name = source_name
        self.platform = platform
        self._count = count

    def collect(self, as_of_utc: datetime) -> SourceResult:
        recs = [
            RawRecord(
                source_name=self.name,
                platform=self.platform,
                entity_type=EntityType.REPO,
                source_record_id=f"{self.name}-{i}",
                title=f"{self.name}/vision-trt-{i}",
                url=f"https://github.com/{self.name}/vision-trt-{i}",
                description="Industrial surface defect detection TensorRT",
                github_id=70000 + hash((self.name, i)) % 10000,
                github_slug=f"{self.name}/vision-trt-{i}",
                created_at_utc=as_of_utc - timedelta(hours=6),
                published_at_utc=as_of_utc - timedelta(hours=6),
                fetched_at_utc=as_of_utc,
                metrics={"stars_total": float(300 - i * 10), "stars_24h": float(50 - i)},
            )
            for i in range(self._count)
        ]
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=SourceStatus.OK,
            records=recs,
            duration_ms=5,
            message="ok",
            started_at_utc=as_of_utc,
        )


def test_llm_cache_budget_fallback_and_fact_immutability(tmp_path: Path) -> None:
    cfg = load_app_config(Path("config"))
    cfg.scoring.llm.max_llm_items = 2
    cfg.scoring.llm.max_total_calls = 3  # 2 items + 1 executive brief

    calls: list[dict] = []

    def llm_handler(req: httpx.Request) -> httpx.Response:
        body = json.loads(req.content.decode("utf-8"))
        calls.append(body)
        idx = len(calls)
        if idx == 1:
            # Invalid JSON -> triggers graceful fallback for item 1 without crashing!
            return httpx.Response(
                200,
                json={"choices": [{"message": {"content": "NOT_JSON{{{"}}]},
            )
        if idx == 2:
            return httpx.Response(
                200,
                json={
                    "choices": [
                        {
                            "message": {
                                "content": json.dumps(
                                    {
                                        "zh_title": "产线缺陷视觉检测框架",
                                        "zh_summary": "支持 TensorRT 边缘推理",
                                        "manufacturing_takeaway": "适合产线工控机部署",
                                    }
                                )
                            }
                        }
                    ]
                },
            )
        return httpx.Response(
            200,
            json={
                "choices": [
                    {
                        "message": {
                            "content": json.dumps(
                                {
                                    "headline": "今日制造视觉热点",
                                    "highlights": ["重点1", "重点2"],
                                    "manufacturing_focus": "关注边缘TensorRT推理",
                                }
                            )
                        }
                    }
                ]
            },
        )

    llm_client = LlmClient(
        api_key="sk-test",
        base_url="https://api.openai.com/v1",
        model="gpt-4o-mini",
        max_total_calls=3,
        max_retries=0,
        transport=httpx.MockTransport(llm_handler),
    )

    cols = [
        _SampleCollector("github_trending", Platform.GITHUB, 4),
        _SampleCollector("github_rising", Platform.GITHUB, 4),
        _SampleCollector("huggingface_papers", Platform.HUGGINGFACE, 4),
    ]
    paths = PipelinePaths.from_root(tmp_path)

    # First baseline without LLM to verify facts/rankings remain identical
    paths_nollm = PipelinePaths.from_root(tmp_path / "nollm")
    run_pipeline(
        cfg=cfg,
        paths=paths_nollm,
        as_of_utc=AS_OF,
        run_id="r-nollm",
        enable_llm=False,
        enable_notify=False,
        collectors=cols,
    )
    base_bundle = RadarBundle.model_validate_json(
        (paths_nollm.site_dir / "releases" / "r-nollm" / "bundle.json").read_text(encoding="utf-8")
    )

    # Run with LLM
    out1 = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="r-llm-1",
        enable_llm=True,
        enable_notify=False,
        collectors=cols,
        llm_client=llm_client,
    )
    assert out1.exit_code == 0
    assert len(calls) == 3

    llm_bundle = RadarBundle.model_validate_json(
        (paths.site_dir / "releases" / "r-llm-1" / "bundle.json").read_text(encoding="utf-8")
    )
    # Boards, rankings, entity IDs, metrics, and signal_tiers MUST remain identical!
    assert llm_bundle.boards == base_bundle.boards
    assert [
        (e.entity_id, e.hotness_score, e.signal_tier, e.metrics) for e in llm_bundle.entities
    ] == [(e.entity_id, e.hotness_score, e.signal_tier, e.metrics) for e in base_bundle.entities]

    # Run 2 with same items -> item #2 hits SQLite llm_cache (no duplicate LLM call for item #2!)
    calls_before_r2 = len(calls)
    llm_client2 = LlmClient(
        api_key="sk-test",
        base_url="https://api.openai.com/v1",
        model="gpt-4o-mini",
        max_total_calls=3,
        max_retries=0,
        transport=httpx.MockTransport(llm_handler),
    )
    run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF + timedelta(minutes=10),
        run_id="r-llm-2",
        enable_llm=True,
        enable_notify=False,
        collectors=cols,
        llm_client=llm_client2,
    )
    # Item 1 failed previously (1 call), Item 2 cached (0 calls), plus 1 brief = 2 calls
    assert len(calls) - calls_before_r2 == 2


def test_webhook_deduplication_and_failure_isolation(tmp_path: Path) -> None:
    cfg = load_app_config(Path("config"))
    paths = PipelinePaths.from_root(tmp_path)
    sent_payloads: list[dict] = []
    fail_mode = [False]

    def wh_handler(req: httpx.Request) -> httpx.Response:
        if fail_mode[0]:
            return httpx.Response(500, text="server error")
        sent_payloads.append(json.loads(req.content.decode("utf-8")))
        return httpx.Response(200, json={"ok": True})

    wh = WebhookClient(
        webhook_url="https://open.feishu.cn/open-apis/bot/v2/hook/test-hook",
        channel="feishu",
        transport=httpx.MockTransport(wh_handler),
    )
    # Bypass live DNS for offline mock transport
    wh._fetcher._resolver = lambda _h, _p: ["93.184.216.34"]  # noqa: SLF001

    cols = [
        _SampleCollector("github_trending", Platform.GITHUB, 4),
        _SampleCollector("github_rising", Platform.GITHUB, 4),
        _SampleCollector("huggingface_papers", Platform.HUGGINGFACE, 4),
    ]
    out = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="r-notify-1",
        enable_llm=False,
        enable_notify=True,
        collectors=cols,
        webhook_client=wh,
    )
    assert out.exit_code == 0
    assert out.notify_status == "sent"
    assert len(sent_payloads) == 1

    # Re-dispatching for the same run_id + channel MUST be skipped (deduplicated!)
    bundle = RadarBundle.model_validate_json(
        (paths.site_dir / "releases" / "r-notify-1" / "bundle.json").read_text(encoding="utf-8")
    )
    with SqliteStore(paths.data_dir / "radar.db") as store:
        dup = dispatch_notifications(
            store=store,
            client=wh,
            channel="feishu",
            bundle=bundle,
            report_md="# md",
            now_utc=AS_OF,
        )
        assert dup.status == "skipped"
        assert len(sent_payloads) == 1

    # Failed webhook on a new run must NOT fail or roll back the published release
    fail_mode[0] = True
    out2 = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF + timedelta(hours=1),
        run_id="r-notify-2",
        enable_llm=False,
        enable_notify=True,
        collectors=cols,
        webhook_client=wh,
    )
    assert out2.exit_code == 0
    assert out2.manifest_switched is True
    assert out2.notify_status == "failed"
