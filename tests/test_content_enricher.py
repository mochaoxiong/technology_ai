"""Offline tests for Stage 2.5 deep content enricher and cached Chinese translator."""

from __future__ import annotations

import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

import httpx

from tech_radar.adapters.content_enricher import (
    DeepContentEnricher,
    clean_rss_boilerplate,
    extract_article_context,
    extract_readme_context,
)
from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.adapters.translator import ChineseTranslator, needs_chinese_translation
from tech_radar.models import CanonicalEntity, EntityType, Platform
from tech_radar.storage.sqlite_store import SqliteStore

AS_OF = datetime(2026, 11, 24, 8, 0, tzinfo=UTC)


def _pub_resolver(_host: str, _port: int) -> list[str]:
    return ["93.184.216.34"]


def test_readme_article_and_boilerplate_extractors() -> None:
    md = """---
base_model: Qwen/Qwen3-8B
license: apache-2.0
---
<!-- header comment -->
# DefectVision
[![Build](https://img.shields.io/badge/build-passing-green)](https://example.com)

High-throughput industrial surface defect inspection engine built on TensorRT and ONNX Runtime.

## Installation
```bash
pip install defectvision
```

## Key Features
- Sub-5ms inference latency on Jetson Orin industrial edge boxes.
- Supports zero-shot anomaly segmentation and OPC-UA PLC alarm triggers.
"""
    deep, excerpt = extract_readme_context(md)
    assert "img.shields.io" not in deep
    assert "pip install" not in deep
    assert "base_model:" not in deep
    assert "industrial surface defect inspection engine" in excerpt
    assert "Sub-5ms inference latency" in deep

    html_doc = """
    <html><head>
      <meta name="description" content="Edge robotics vision benchmark for manufacturing lines.">
      <script>alert(1)</script>
    </head><body>
      <nav>Home | Pricing | Cookie Policy</nav>
      <article>
        <p>Subscribe to our newsletter for weekly alerts.</p>
        <p>
          Modern factory vision pipelines combine high-speed line-scan cameras with quantized
          vision-language models to inspect PCB solder defects in real time.
        </p>
      </article>
    </body></html>
    """
    a_deep, a_excerpt = extract_article_context(html_doc)
    assert "alert(1)" not in a_deep
    assert "Cookie Policy" not in a_deep
    assert "PCB solder defects" in a_excerpt

    cleaned = clean_rss_boilerplate(
        "Live Stream Date/Time: Thursday @ 9am. NVIDIA Isaac Sim enables synthetic factory data. "
        "The post Demo appeared first on The Robot Report."
    )
    assert cleaned == "NVIDIA Isaac Sim enables synthetic factory data."


def test_deep_content_enricher_fetches_and_caches(tmp_path: Path) -> None:
    calls: list[str] = []

    def handler(req: httpx.Request) -> httpx.Response:
        host = req.headers.get("host", "")
        calls.append(f"{host}{req.url.path}")
        if "raw.githubusercontent.com" in host:
            return httpx.Response(
                200,
                text="# SuperTool\n\nProvides multi-agent workflow orchestration for factory QA.",
            )
        if "huggingface.co" in host:
            return httpx.Response(
                200,
                text=(
                    "---\nlicense: mit\n---\n# EdgeVLM\n\n"
                    "Quantized vision-language model for edge GPUs."
                ),
            )
        return httpx.Response(
            200,
            text=(
                "<html><body><article><p>"
                "Detailed technical analysis of industrial OPC-UA telemetry pipelines at scale."
                "</p></article></body></html>"
            ),
        )

    fetcher = PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(handler),
        max_retries=0,
    )
    enricher = DeepContentEnricher(fetcher)

    repo_ent = CanonicalEntity(
        entity_id="repo:ghid:101",
        entity_type=EntityType.REPO,
        canonical_url="https://github.com/acme/supertool",
        title="acme/supertool",
        description="short",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.GITHUB],
    )
    model_ent = CanonicalEntity(
        entity_id="model:hf:acme/edge-vlm",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/acme/edge-vlm",
        title="acme/edge-vlm",
        description="Task: vlm",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
    )
    art_ent = CanonicalEntity(
        entity_id="article:url:abc123",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://example.org/opcua-post",
        title="OPC-UA Telemetry",
        description="Short teaser...",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.RSS],
    )
    # SSRF target must be safely ignored without crashing
    ssrf_art = CanonicalEntity(
        entity_id="article:url:evil",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://127.0.0.1/internal",
        title="Evil",
        description="Short...",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.RSS],
    )

    with SqliteStore(tmp_path / "radar.db") as store:
        res1 = enricher.enrich_candidates(
            candidates=[repo_ent, model_ent, art_ent, ssrf_art],
            store=store,
            as_of_utc=AS_OF,
        )
        assert res1.fetched_count == 4
        assert "multi-agent workflow orchestration" in res1.core_excerpt_by_id["repo:ghid:101"]
        assert (
            "Quantized vision-language model" in res1.core_excerpt_by_id["model:hf:acme/edge-vlm"]
        )
        assert "industrial OPC-UA telemetry" in res1.core_excerpt_by_id["article:url:abc123"]
        assert len(calls) == 3  # ssrf_art was blocked before HTTP!

        # Second call within TTL hits SQLite content_cache with 0 HTTP requests
        calls.clear()
        res2 = enricher.enrich_candidates(
            candidates=[repo_ent, model_ent, art_ent],
            store=store,
            as_of_utc=AS_OF + timedelta(hours=1),
        )
        assert res2.cached_count == 3
        assert res2.fetched_count == 0
        assert calls == []


def test_chinese_translator_primary_fallback_and_cache(tmp_path: Path) -> None:
    assert needs_chinese_translation("Industrial defect vision model with TensorRT") is True
    assert needs_chinese_translation("这是一个全中文的工业缺陷视觉检测项目介绍。") is False

    calls: list[str] = []
    fail_gtx = [False]

    def handler(req: httpx.Request) -> httpx.Response:
        host = req.headers.get("host", "")
        calls.append(host)
        if "translate.googleapis.com" in host:
            if fail_gtx[0]:
                return httpx.Response(429, text="rate limited")
            return httpx.Response(
                200,
                text=json.dumps([[["用于产线检测的高速视觉模型。", "src", None, None, 3]]]),
            )
        if "api.mymemory.translated.net" in host:
            return httpx.Response(
                200,
                json={"responseData": {"translatedText": "基于回退接口翻译的工业视觉系统。"}},
            )
        return httpx.Response(404)

    fetcher = PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(handler),
        max_retries=0,
    )
    translator = ChineseTranslator(fetcher)

    with SqliteStore(tmp_path / "radar.db") as store:
        out1 = translator.translate_batch(
            items={"e1": "High-speed vision model for production line inspection."},
            store=store,
            now_utc=AS_OF,
        )
        assert out1["e1"] == "用于产线检测的高速视觉模型。"
        assert len(calls) == 1

        # Second run hits SQLite translation_cache (0 HTTP calls!)
        calls.clear()
        out_cached = translator.translate_batch(
            items={"e1": "High-speed vision model for production line inspection."},
            store=store,
            now_utc=AS_OF,
        )
        assert out_cached["e1"] == "用于产线检测的高速视觉模型。"
        assert calls == []

        # Primary fails -> automatic fallback to MyMemory!
        fail_gtx[0] = True
        out_fb = translator.translate_batch(
            items={"e2": "Industrial vision inspection system using fallback endpoint."},
            store=store,
            now_utc=AS_OF,
        )
        assert out_fb["e2"] == "基于回退接口翻译的工业视觉系统。"
