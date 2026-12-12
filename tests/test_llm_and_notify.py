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


def test_anthropic_protocol_and_dotenv_loading(tmp_path: Path, monkeypatch) -> None:
    import shutil

    from tech_radar.config import load_app_config

    captured_headers: dict[str, str] = {}
    captured_url: list[str] = []

    def anthropic_handler(req: httpx.Request) -> httpx.Response:
        captured_headers.update({k.lower(): v for k, v in req.headers.items()})
        captured_url.append(str(req.url))
        return httpx.Response(
            200,
            json={
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(
                            {
                                "zh_title": "Claude 测试项目",
                                "zh_summary": "支持工业缺陷检测。",
                                "manufacturing_takeaway": "适合部署于产线边缘节点。",
                            }
                        ),
                    }
                ]
            },
        )

    client = LlmClient(
        api_key="sk-ant-test",
        base_url="https://api.anthropic.com/v1",
        model="claude-3-5-sonnet-20241022",
        protocol="auto",
        max_retries=0,
        transport=httpx.MockTransport(anthropic_handler),
    )
    assert client.protocol == "anthropic"
    res = client.chat_json(system_prompt="sys", user_prompt="usr")
    assert res["zh_title"] == "Claude 测试项目"
    assert captured_url == ["https://api.anthropic.com/v1/messages"]
    assert captured_headers.get("x-api-key") == "sk-ant-test"
    assert captured_headers.get("anthropic-version") == "2023-06-01"

    # Test .env auto-loading without overriding explicit shell env vars
    cfg_dir = tmp_path / "config"
    shutil.copytree(Path("config"), cfg_dir)
    (tmp_path / ".env").write_text(
        'TECH_RADAR_LLM_MODEL="dotenv-model"\nTECH_RADAR_LLM_PROTOCOL=anthropic\n',
        encoding="utf-8",
    )
    monkeypatch.setenv("TECH_RADAR_LLM_MODEL", "shell-override-model")
    monkeypatch.delenv("TECH_RADAR_LLM_PROTOCOL", raising=False)
    loaded = load_app_config(cfg_dir)
    assert loaded.secrets.llm_model == "shell-override-model"
    assert loaded.secrets.llm_protocol == "anthropic"


def test_llm_http_402_fail_fast_with_deep_enrich_and_chinese_fallback(tmp_path: Path) -> None:
    from tech_radar.adapters.content_enricher import DeepContentEnricher
    from tech_radar.adapters.http_fetch import PublicFetchClient
    from tech_radar.adapters.translator import ChineseTranslator

    cfg = load_app_config(Path("config"))
    paths = PipelinePaths.from_root(tmp_path)
    llm_calls = [0]

    def llm_402_handler(_req: httpx.Request) -> httpx.Response:
        llm_calls[0] += 1
        return httpx.Response(402, json={"error": {"message": "Insufficient Balance"}})

    llm_402 = LlmClient(
        api_key="sk-empty",
        base_url="https://api.deepseek.com/v1",
        model="deepseek-chat",
        max_total_calls=56,
        max_retries=1,
        transport=httpx.MockTransport(llm_402_handler),
    )

    def net_handler(req: httpx.Request) -> httpx.Response:
        host = req.headers.get("host", "")
        if "raw.githubusercontent.com" in host:
            return httpx.Response(
                200,
                text="# VisionRepo\n\nReal-time TensorRT surface defect inspection for factories.",
            )
        if "translate.googleapis.com" in host:
            return httpx.Response(
                200,
                text=json.dumps(
                    [[["面向工厂的实时 TensorRT 表面缺陷检测框架。", "x", None, None, 3]]]
                ),
            )
        return httpx.Response(404)

    pub_client = PublicFetchClient(
        resolver=lambda _h, _p: ["93.184.216.34"],
        transport=httpx.MockTransport(net_handler),
        max_retries=0,
    )
    cols = [
        _SampleCollector("github_trending", Platform.GITHUB, 5),
        _SampleCollector("github_rising", Platform.GITHUB, 5),
        _SampleCollector("huggingface_papers", Platform.HUGGINGFACE, 5),
    ]
    out = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="r-402-fast",
        enable_llm=True,
        enable_deep_enrich=True,
        enable_translate=True,
        enable_notify=False,
        collectors=cols,
        content_enricher=DeepContentEnricher(pub_client),
        translator=ChineseTranslator(pub_client),
        llm_client=llm_402,
    )
    assert out.exit_code == 0
    # Crucial: fail-fast stops after exactly 1 HTTP 402 call (NOT 55!)
    assert llm_calls[0] == 1

    bundle = RadarBundle.model_validate_json(
        (paths.site_dir / "releases" / "r-402-fast" / "bundle.json").read_text(encoding="utf-8")
    )
    assert bundle.llm_telemetry.status == "error"
    assert "402" in bundle.llm_telemetry.message
    assert bundle.llm_telemetry.deep_context_fetched > 0
    assert bundle.llm_telemetry.translated_count > 0
    assert any("面向工厂的实时 TensorRT" in e.zh_excerpt for e in bundle.entities)

    report_md = (paths.site_dir / "releases" / "r-402-fast" / "report.md").read_text(
        encoding="utf-8"
    )
    assert "402" in report_md
    assert "面向工厂的实时 TensorRT 表面缺陷检测框架" in report_md


def test_llm_structured_overview_and_features(tmp_path: Path) -> None:
    cfg = load_app_config(Path("config"))
    cfg.scoring.llm.max_llm_items = 1
    cfg.scoring.llm.max_total_calls = 2

    def llm_handler(req: httpx.Request) -> httpx.Response:
        body = json.loads(req.content.decode("utf-8"))
        user_msg = body["messages"][1]["content"]
        if "<untrusted_item>" in user_msg:
            return httpx.Response(
                200,
                json={
                    "choices": [
                        {
                            "message": {
                                "content": json.dumps(
                                    {
                                        "zh_title": "产线 TensorRT 视觉引擎",
                                        "zh_overview": "面向工业产线的低延迟表面缺陷视觉检测框架。",
                                        "zh_features": [
                                            "基于 TensorRT INT8 量化实现 5ms 级边缘推理",
                                            "支持产线 OPC-UA 告警协议联动",
                                        ],
                                        "manufacturing_takeaway": (
                                            "适合部署在 SMT/机加工质检工控机。"
                                        ),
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
                                    "headline": "今日制造视觉结构化摘要",
                                    "highlights": ["重点1"],
                                    "manufacturing_focus": "关注边缘量化质检。",
                                }
                            )
                        }
                    }
                ]
            },
        )

    client = LlmClient(
        api_key="sk-test",
        base_url="https://api.openai.com/v1",
        model="gpt-4o-mini",
        max_total_calls=2,
        max_retries=0,
        transport=httpx.MockTransport(llm_handler),
    )
    cols = [
        _SampleCollector("github_trending", Platform.GITHUB, 4),
        _SampleCollector("github_rising", Platform.GITHUB, 4),
        _SampleCollector("huggingface_papers", Platform.HUGGINGFACE, 4),
    ]
    paths = PipelinePaths.from_root(tmp_path)
    out = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="r-struct-llm",
        enable_llm=True,
        enable_notify=False,
        collectors=cols,
        llm_client=client,
    )
    assert out.exit_code == 0

    bundle = RadarBundle.model_validate_json(
        (paths.site_dir / "releases" / "r-struct-llm" / "bundle.json").read_text(encoding="utf-8")
    )
    enriched = [e for e in bundle.entities if e.llm is not None]
    assert len(enriched) == 1
    llm_obj = enriched[0].llm
    assert llm_obj is not None
    assert llm_obj.zh_overview == "面向工业产线的低延迟表面缺陷视觉检测框架。"
    assert len(llm_obj.zh_features) == 2
    assert "TensorRT INT8" in llm_obj.zh_summary

    report_md = (paths.site_dir / "releases" / "r-struct-llm" / "report.md").read_text(
        encoding="utf-8"
    )
    assert "**概述**" in report_md
    assert "**核心与特点**" in report_md
    assert "TensorRT INT8 量化" in report_md


def test_webhook_auto_channel_wecom_cap_and_morning_digest(tmp_path: Path) -> None:
    from tech_radar.adapters.webhook_client import infer_webhook_channel
    from tech_radar.notify.dispatcher import build_notification_digest

    feishu_u = "https://open.feishu.cn/open-apis/bot/v2/hook/abc"
    lark_u = "https://open.larksuite.com/open-apis/bot/v2/hook/abc"
    ding_u = "https://oapi.dingtalk.com/robot/send?access_token=abc"
    wecom_u = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=abc"
    assert infer_webhook_channel(feishu_u) == "feishu"
    assert infer_webhook_channel(lark_u) == "feishu"
    assert infer_webhook_channel(ding_u) == "dingtalk"
    assert infer_webhook_channel(wecom_u) == "wecom"
    assert infer_webhook_channel(wecom_u, "dingtalk") == "dingtalk"

    # WeCom UTF-8 truncation (< 4096 bytes) & errcode rejection guard
    err_resp = {"errcode": 93000, "errmsg": "bad key"}
    wecom_client = WebhookClient(
        webhook_url="https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=test",
        transport=httpx.MockTransport(lambda _r: httpx.Response(200, json=err_resp)),
    )
    wecom_client._fetcher._resolver = lambda _h, _p: ["93.184.216.34"]  # noqa: SLF001
    assert wecom_client.channel == "wecom"
    huge_payload = wecom_client.format_payload("日报", "中文" * 3000, {})
    assert len(huge_payload["markdown"]["content"].encode("utf-8")) <= 3950
    try:
        wecom_client.send("日报", "测试", {})
        raise AssertionError("Expected RuntimeError on IM errcode != 0")
    except RuntimeError as exc:
        assert "code=93000" in str(exc)

    # Feishu rich multi-paragraph payload includes dashboard hyperlink
    feishu_client = WebhookClient(
        webhook_url="https://open.feishu.cn/open-apis/bot/v2/hook/test-auto",
        transport=httpx.MockTransport(lambda _r: httpx.Response(200, json={"code": 0})),
    )
    assert feishu_client.channel == "feishu"
    f_payload = feishu_client.format_payload(
        "TechPulse 每日早报",
        "第一行摘要\n第二行焦点",
        {"dashboard_url": "https://mochaoxiong.github.io/technology_ai/"},
    )
    rows = f_payload["content"]["post"]["zh_cn"]["content"]
    assert any(cell.get("tag") == "a" for row in rows for cell in row)

    # Morning brief generation fits IM payload caps cleanly & CLI notify-test works offline
    cfg = load_app_config(Path("config"))
    paths = PipelinePaths.from_root(tmp_path)
    cols = [
        _SampleCollector("github_trending", Platform.GITHUB, 4),
        _SampleCollector("github_rising", Platform.GITHUB, 4),
        _SampleCollector("huggingface_papers", Platform.HUGGINGFACE, 4),
    ]
    out = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="r-brief-1",
        enable_llm=False,
        enable_notify=False,
        collectors=cols,
    )
    assert out.exit_code == 0
    latest_brief = paths.reports_dir / "daily" / "latest_brief.md"
    assert latest_brief.is_file()
    bundle = RadarBundle.model_validate_json(
        (paths.site_dir / "releases" / "r-brief-1" / "bundle.json").read_text(encoding="utf-8")
    )
    digest = build_notification_digest(bundle, dashboard_url="http://127.0.0.1:8787/")
    assert len(digest.encode("utf-8")) <= 2600
    assert "技术情报早报" in digest
    assert "http://127.0.0.1:8787/" in digest
