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
    extract_article_structured,
    extract_readme_context,
    synthesize_local_structured,
)
from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.adapters.translator import (
    ChineseTranslator,
    needs_chinese_translation,
    polish_technical_chinese,
)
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
[![Downloads][atomgit-downloads-shield]][atomgit-downloads-url]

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
    assert "atomgit-downloads-url" not in deep
    assert "][" not in deep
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


def test_chinese_terminology_polish_sponsor_removal_and_discussion_target(tmp_path: Path) -> None:
    dirty = "使用火爬本地运行法学硕士与环路变压器，为座席生成无美人鱼污水的图表。"
    clean = polish_technical_chinese(dirty)
    assert "Firecrawl 本地版" in clean
    assert "大语言模型(LLM)" in clean
    assert "循环 Transformer" in clean
    assert "AI Agent" in clean
    assert "低质量 Mermaid 图表" in clean

    readme_with_sponsor = """
# FastDownloader
## Sponsors
Thanks to Swiftproxy residential proxy network providing 90M IPs for web scraping!
## Overview
High-speed multi-connection file downloader with HTTP/3 resume support and verification.
"""
    deep, excerpt = extract_readme_context(readme_with_sponsor)
    assert "Swiftproxy" not in deep
    assert "HTTP/3 resume support" in excerpt

    def handler(req: httpx.Request) -> httpx.Response:
        if "raw.githubusercontent.com" in req.headers.get("host", ""):
            return httpx.Response(200, text=readme_with_sponsor)
        return httpx.Response(
            200,
            text=(
                "<html><body><article><p>"
                "Technical breakdown of a pre-auth remote root flaw in the Linux NFS server."
                "</p></article></body></html>"
            ),
        )

    fetcher = PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(handler),
        max_retries=0,
    )
    enricher = DeepContentEnricher(fetcher)

    repo_with_desc = CanonicalEntity(
        entity_id="repo:ghid:901",
        entity_type=EntityType.REPO,
        canonical_url="https://github.com/acme/fast-dl",
        title="acme/fast-dl",
        description="Cross-platform accelerated HTTP/3 download manager in Python.",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.GITHUB],
    )
    hn_disc = CanonicalEntity(
        entity_id="discussion:hn:9001",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=9001",
        target_url="https://security.example.org/nfs2root",
        title="Nfs2root in Linux NFS server",
        description="",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
    )
    with SqliteStore(tmp_path / "radar.db") as store:
        res = enricher.enrich_candidates(
            candidates=[repo_with_desc, hn_disc],
            store=store,
            as_of_utc=AS_OF,
        )
        assert res.core_excerpt_by_id["repo:ghid:901"].startswith(
            "Cross-platform accelerated HTTP/3 download manager in Python."
        )
        assert "Swiftproxy" not in res.core_excerpt_by_id["repo:ghid:901"]
        assert "pre-auth remote root flaw" in res.core_excerpt_by_id["discussion:hn:9001"]


def test_structured_repo_chinese_lead_nav_stripping_and_dedup(tmp_path: Path) -> None:
    readme_map = {
        "acme/autoclip": (
            "# AutoClip\n\n"
            "English · 简体中文 · 繁體中文 · 日本語 · Quick Start\n\n"
            "Free, MIT-licensed, zero subscriptions. If you find this useful, star the repo!\n\n"
            "## Features\n"
            "- 本地优先长视频智能高光提取与竖屏重构，自动生成多语言字幕。\n"
        ),
        "acme/diagram": (
            "# Diagram\n\n"
            "Website · Gallery\n\n"
            "- 52 diagram types.\n"
            "- Self-contained HTML + SVG output.\n"
            "- Automatic edge routing and responsive typography without external runtime.\n"
        ),
        "acme/noisy": (
            "# WeightDbg\n\n"
            "Jusheng Zhang¹ · Keze Wang² · Liang Lin¹\n"
            "¹ Stanford University · ² X-Era AI\n"
            "Paper · First release · Experiment logs · Reproduce · 中文\n\n"
            "English · 简体中文 · Quick Start · Benchmarks · MCP Tools · Changelog\n\n"
            "Edits 65 token embedding rows in pre-trained VLA weights to fix instruction faults.\n"
        ),
    }

    def handler(req: httpx.Request) -> httpx.Response:
        path = req.url.path
        for slug, body in readme_map.items():
            if f"/{slug}/" in path:
                return httpx.Response(200, text=body)
        return httpx.Response(500, text="upstream failed")

    fetcher = PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(handler),
        max_retries=0,
    )
    enricher = DeepContentEnricher(fetcher)

    cn_repo = CanonicalEntity(
        entity_id="repo:ghid:1001",
        entity_type=EntityType.REPO,
        canonical_url="https://github.com/acme/autoclip",
        title="acme/autoclip",
        description=(
            "AutoClip｜一个链接，一键出片。开源 AI 视频剪辑桌面工具，将播客、访谈等长视频"
            "自动剪成短视频，生成字幕和封面，适配抖音与 YouTube Shorts。"
            "Open-source AI video clipping & content repurposing."
        ),
        language="TypeScript",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.GITHUB],
    )
    dedup_repo = CanonicalEntity(
        entity_id="repo:ghid:1002",
        entity_type=EntityType.REPO,
        canonical_url="https://github.com/acme/diagram",
        title="acme/diagram",
        description=(
            "Editorial diagram design for coding agents. "
            "52 diagram types. Self-contained HTML + SVG. No shadows. No Mermaid slop."
        ),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.GITHUB],
    )
    noisy_repo = CanonicalEntity(
        entity_id="repo:ghid:1003",
        entity_type=EntityType.REPO,
        canonical_url="https://github.com/acme/noisy",
        title="acme/noisy",
        description="short",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.GITHUB],
    )
    dead_disc = CanonicalEntity(
        entity_id="discussion:hn:9999",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=9999",
        target_url="https://blocked.example.org/post",
        title="OpenAI cuts GPT-6.2 usage limits by 40%",
        description="",
        tags=["llm"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
    )

    with SqliteStore(tmp_path / "radar.db") as store:
        # Pre-seed stale v1 cache entry to confirm v3 automatically bypasses it
        store.put_content_cache(
            entity_id="repo:ghid:1001",
            source_url="https://github.com/acme/autoclip",
            deep_text="stale",
            core_excerpt="stale v1 excerpt",
            fetched_at_utc=AS_OF,
        )
        res = enricher.enrich_candidates(
            candidates=[cn_repo, dedup_repo, noisy_repo, dead_disc],
            store=store,
            as_of_utc=AS_OF,
        )

    assert "AutoClip｜一个链接，一键出片" in res.overview_by_id["repo:ghid:1001"]
    assert "content repurposing" not in res.overview_by_id["repo:ghid:1001"]
    assert "简体中文" not in " ".join(res.features_by_id["repo:ghid:1001"])

    assert res.overview_by_id["repo:ghid:1002"] == "Editorial diagram design for coding agents."
    diag_feats = res.features_by_id["repo:ghid:1002"]
    assert sum("52 diagram types" in f for f in diag_feats) == 1
    assert any("Automatic edge routing" in f for f in diag_feats)

    noisy_ov = res.overview_by_id["repo:ghid:1003"]
    assert "Edits 65 token embedding rows" in noisy_ov
    assert "Stanford University" not in noisy_ov
    assert "Quick Start" not in noisy_ov

    assert res.overview_by_id["discussion:hn:9999"] == "OpenAI cuts GPT-6.2 usage limits by 40%"
    assert res.features_by_id["discussion:hn:9999"]


def test_mixed_bilingual_translation_and_extended_polish(tmp_path: Path) -> None:
    # Bilingual slogan with dominant English prose must still trigger translation
    assert (
        needs_chinese_translation(
            "The only downloader you need. 下载器的集大成者。"
            "Smart chunking without file merging and real-browser TLS fingerprints."
        )
        is True
    )
    dirty = (
        "RoboEvo$^2$ 提供AI 代理错误搜寻与斜线命令，"
        "生成没有美人鱼的污点的图，降低令牌配额并基于 NASM 程序集运行。"
    )
    cleaned = polish_technical_chinese(dirty)
    assert "RoboEvo²" in cleaned
    assert "AI Agent" in cleaned
    assert "漏洞挖掘" in cleaned
    assert "斜杠命令" in cleaned
    assert "低质量 Mermaid 图表" in cleaned
    assert "Token 配额" in cleaned
    assert "NASM 汇编语言" in cleaned

    def handler(req: httpx.Request) -> httpx.Response:
        if "translate.googleapis.com" in req.headers.get("host", ""):
            q = httpx.QueryParams(req.url.query).get("q", "")
            if "\n" in q:
                return httpx.Response(
                    200,
                    text=json.dumps(
                        [
                            [
                                ["智能分块无合并高速下载器。\n", "src1", None, None, 3],
                                ["自动检测带宽。\n", "src2", None, None, 3],
                                ["真实浏览器 TLS 指纹防反爬。", "src3", None, None, 3],
                            ]
                        ]
                    ),
                )
        return httpx.Response(404)

    fetcher = PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(handler),
        max_retries=0,
    )
    translator = ChineseTranslator(fetcher)

    with SqliteStore(tmp_path / "radar.db") as store:
        res = translator.translate_structured_batch(
            items={
                "e1": (
                    "Smart chunking downloader without file merging.",
                    [
                        "Auto-detects bandwidth.",
                        "Real-browser TLS fingerprints.",
                    ],
                )
            },
            store=store,
            now_utc=AS_OF,
        )
    zh_ov, zh_feats = res["e1"]
    assert zh_ov == "智能分块无合并高速下载器。"
    assert zh_feats == ["自动检测带宽。", "真实浏览器 TLS 指纹防反爬。"]


def test_v4_cleanup_lobsters_tags_generic_meta_and_failed_translate(tmp_path: Path) -> None:
    assert (
        clean_rss_boilerplate("The proof is based on Alpoege's, with Claude (https://alpo.ge/p.pdf).")
        == "The proof is based on Alpoege's, with Claude."
    )
    assert (
        clean_rss_boilerplate(
            '"CLI-Anything: Making ALL Software Agent-Native" -- CLI-Hub: https://clianything.cc/'
        )
        == "CLI-Anything: Making ALL Software Agent-Native"
    )
    assert (
        clean_rss_boilerplate("A short Lean 4 proof of GRH - lsernau/grh-lean")
        == "A short Lean 4 proof of GRH"
    )

    blog_html = """
    <html><head>
      <meta name="description" content="Miscellaneous bits and bobs from the tech world">
    </head><body><article>
      <p>The custom llama-cpp-rdna-boosts fork raises AMD decode speed from 35 to 55 tokens/s.</p>
    </article></body></html>
    """
    _, blog_excerpt = extract_article_context(blog_html)
    assert "bits and bobs" not in blog_excerpt.lower()
    assert "35 to 55 tokens/s" in blog_excerpt

    def fail_handler(_req: httpx.Request) -> httpx.Response:
        return httpx.Response(503, text="unavailable")

    fetcher = PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(fail_handler),
        max_retries=0,
    )
    enricher = DeepContentEnricher(fetcher)
    lob_disc = CanonicalEntity(
        entity_id="discussion:lob:123",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://lobste.rs/s/abc",
        target_url="https://broken.example.org/ansible",
        title="Ansible Fails waiting for privilege escalation on Ubuntu 26",
        description="Tags: devops, linux",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.LOBSTERS],
    )
    with SqliteStore(tmp_path / "radar.db") as store:
        eres = enricher.enrich_candidates(candidates=[lob_disc], store=store, as_of_utc=AS_OF)
        assert eres.overview_by_id["discussion:lob:123"] == (
            "Ansible Fails waiting for privilege escalation on Ubuntu 26"
        )
        assert eres.features_by_id["discussion:lob:123"] == ["涉及方向：devops, linux"]

        # Failed translation on English text must NOT emit untranslated English as zh_overview
        translator = ChineseTranslator(fetcher)
        tres = translator.translate_structured_batch(
            items={"discussion:lob:123": ("English discussion title", ["Feature one"])},
            store=store,
            now_utc=AS_OF,
        )
        assert tres == {}


def test_v5_capability_scoring_noise_rejection_and_polish() -> None:
    from tech_radar.adapters.content_enricher import (
        extract_readme_structured,
        trim_sentence,
    )

    noisy_readme = """
# SuperEngine
High-throughput MCP server and web crawling engine for enterprise AI agents.

## Updates & Community
- 2026-05-30 Added Hermes skill (#320) for installation tracking.
- Click the plugin icon in the sidebar and open the sidebar marketplace.
- QQ 群 1108766989 · 邀请码 CESFAVBR · llms.txt

## Key Features
- Firecrawl Local
- "Make me a diagram of my application architecture."
- Delivers 5ms latency structured extraction across 550+ data providers with local caching.
- Integrates natively as a zero-dependency MCP server supporting hybrid vector and graph search.
"""
    ctx = extract_readme_structured(noisy_readme)
    assert "High-throughput MCP server" in ctx.overview
    feats_blob = " ".join(ctx.features)
    assert "2026-05-30" not in feats_blob
    assert "#320" not in feats_blob
    assert "sidebar" not in feats_blob
    assert "1108766989" not in feats_blob
    assert "Make me a diagram" not in feats_blob
    assert "Firecrawl Local" not in ctx.features
    assert any("550+ data providers" in f for f in ctx.features)
    assert any("MCP server" in f for f in ctx.features)

    # Dangling connector cleanup during truncation
    trimmed = trim_sentence("涵盖 24 个核心漏洞类别的披露模式以及企业身份 + 基础设施", 28)
    assert not trimmed.endswith("+...")
    assert not trimmed.endswith(" +...")

    # Short English prose triggers translation & extended polish cleans ZWS + MT glitches
    assert needs_chinese_translation("No LLM API key needed") is True
    dirty = (
        "Adob\u200b\u200be 发布多模式模型，支持错误查找与精益 4 证明以及基于变形金刚的代币生成。"
    )
    polished = polish_technical_chinese(dirty)
    assert "\u200b" not in polished
    assert "Adobe" in polished
    assert "多模态模型" in polished
    assert "漏洞挖掘" in polished
    assert "Lean 4" in polished
    assert "Transformers" in polished
    assert "Token 生成" in polished

    # New v5 terminology fixes & arXiv blockquote extraction & native Chinese HF metadata
    v5_dirty = (
        "支持第三方代理商与拥抱面部空间的无代币成本推理，"
        "并在评估线束中设置单独令牌限制和每个银行的记忆银行。"
    )
    v5_clean = polish_technical_chinese(v5_dirty)
    assert "第三方代理商" in v5_clean
    assert "AI Agent商" not in v5_clean
    assert "Hugging Face Spaces" in v5_clean
    assert "无 Token 成本" in v5_clean
    assert "独立 Token 限制" in v5_clean
    assert "Token 限制" in v5_clean
    assert "记忆库(Memory Bank)" in v5_clean

    arxiv_html = """<html><body>
    <blockquote class="abstract mathjax">
      <span class="descriptor">Abstract:</span>A novel Vision-Language-Action controller
      reduces cycle latency by 42% in robotic assembly.
    </blockquote>
    <footer>arXivLabs is a framework that allows collaborators to develop features.</footer>
    </body></html>"""
    ax_ctx = extract_article_structured(arxiv_html)
    assert "Vision-Language-Action controller" in ax_ctx.overview
    assert "arXivLabs" not in ax_ctx.overview
    assert all("arXivLabs" not in f for f in ax_ctx.features)

    hf_ent = CanonicalEntity(
        entity_id="model:hf:org/edge-vlm",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/org/edge-vlm",
        title="org/edge-vlm",
        description="Task: image-text-to-text | Library: transformers | Tags: vlm, vision",
        base_model="Qwen/Qwen4-7B",
        base_model_relation="finetune",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
        metrics={"likes": 120.0, "downloads": 5000.0},
    )
    hf_ctx = synthesize_local_structured(hf_ent)
    assert "视觉-语言多模态理解(VLM)" in hf_ctx.overview
    assert "Trending Hugging Face" not in hf_ctx.overview
    assert any("Qwen/Qwen4-7B" in f for f in hf_ctx.features)


def test_v7_boilerplate_stripping_v6_translator_fixes_and_title_batch(tmp_path: Path) -> None:
    from tech_radar.adapters.content_enricher import extract_readme_structured

    # 1. Strip podcast watch links & co-author bylines & HF model-weights boilerplate
    raw_rss = (
        "New open robotics stack for warehouse automation. "
        "Watch on Patreon: https://patreon.com/demo Watch on YouTube: https://youtu.be/abc "
        "Co-authored by Alice, Bob, Carol."
    )
    cleaned = clean_rss_boilerplate(raw_rss)
    assert "Patreon" not in cleaned
    assert "YouTube" not in cleaned
    assert "Co-authored by" not in cleaned
    assert "open robotics stack" in cleaned

    hf_noisy = (
        "# MyModel\n"
        "This repository contains model weights and configuration files "
        "for the post-trained model in Hugging Face Transformers format.\n"
        "See the configuration reference for advanced options.\n\n"
        "## Capabilities\n"
        "- Do not use the Demo wordmark, logo or brand in derivative forks.\n"
        "- `workbench/contrib/webview` · #595, #444, #414\n"
        "- Native 128K context window with FP8 KV-cache quantization for edge GPUs.\n"
    )
    hf_ctx = extract_readme_structured(hf_noisy)
    assert "model weights and configuration files" not in hf_ctx.overview.lower()
    assert "configuration reference" not in " ".join(hf_ctx.features).lower()
    assert "wordmark" not in " ".join(hf_ctx.features).lower()
    assert "#595" not in " ".join(hf_ctx.features)
    assert any("128K context window" in t for t in [hf_ctx.overview, *hf_ctx.features])

    assert (
        clean_rss_boilerplate(
            "现代 Windows 任务管理器 · A modern task manager for Windows, built with Rust and GPUI."
        )
        == "现代 Windows 任务管理器"
    )
    dev_mt = polish_technical_chinese("Claude代码、法典、光标等的特工技能，含 3B 活动参数。")
    assert "Claude Code" in dev_mt
    assert "Codex" in dev_mt
    assert "Cursor 等" in dev_mt
    assert "Agent 技能" in dev_mt
    assert "激活参数" in dev_mt

    # 2. v6 technical terminology fixes
    bad_zh = (
        "爱马仕代理与爱马仕桌面支持光标插件，可在搅拌机中运行一组机器人，"
        "紧凑代理模型具备爆炸半径感知并取消代理限制数量。"
    )
    fixed = polish_technical_chinese(bad_zh)
    assert "Hermes Agent" in fixed
    assert "Hermes Desktop" in fixed
    assert "Cursor 插件" in fixed
    assert "Blender" in fixed
    assert "编排运行多个编程 Agent" in fixed
    assert "紧凑型 Agent 模型" in fixed
    assert "变更影响面感知" in fixed
    assert "Agent 额度上限" in fixed

    # 3. Batched title translation caches to SQLite cleanly
    calls: list[str] = []

    def gtx_handler(req: httpx.Request) -> httpx.Response:
        calls.append(str(req.url))
        return httpx.Response(
            200,
            text=json.dumps(
                [
                    [
                        [
                            "面向端侧推理的高速视觉模型\n面向具身机器人的世界模型",
                            "src",
                            None,
                            None,
                            3,
                        ]
                    ]
                ]
            ),
        )

    fetcher = PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(gtx_handler),
        max_retries=0,
    )
    translator = ChineseTranslator(fetcher)
    with SqliteStore(tmp_path / "radar.db") as store:
        t_out = translator.translate_titles_batch(
            titles={
                "p1": "Fast Vision Model for Edge Inference",
                "p2": "World Models for Embodied Robotics",
            },
            store=store,
            now_utc=AS_OF,
        )
        assert t_out["p1"] == "面向端侧推理的高速视觉模型"
        assert t_out["p2"] == "面向具身机器人的世界模型"
        assert len(calls) == 1

        calls.clear()
        t_cached = translator.translate_titles_batch(
            titles={
                "p1": "Fast Vision Model for Edge Inference",
                "p2": "World Models for Embodied Robotics",
            },
            store=store,
            now_utc=AS_OF,
        )
        assert t_cached == t_out
        assert calls == []


def test_v12_changelog_skip_markdown_unescape_release_word_boundary_and_mt_polish() -> None:
    from tech_radar.adapters.content_enricher import (
        _extract_release_notes_structured,
        extract_readme_structured,
    )

    # 1. Update (YYYY/MM/DD) date-stamped patch note is skipped in favor of real architecture lead
    card = (
        "# Qwen4-35B-A3B\n\n"
        "Update (2026/12/07): The Multi-Token Prediction (MTP) module now supports FP8.\n\n"
        "Built on a hybrid of linear attention and sparse attention, MiniMax\\-H3 and Qwen4 "
        "achieve fast long-context inference on consumer GPUs.\n"
    )
    ctx = extract_readme_structured(card)
    assert "Update (2026/12/07)" not in ctx.overview
    assert "Built on a hybrid of linear attention" in ctx.overview
    assert "MiniMax-H3" in ctx.overview
    assert "MiniMax\\-H3" not in ctx.overview

    # 2. Release header regex respects word boundaries ("Changed" stays intact!)
    rel = _extract_release_notes_structured(
        "What's Changed Changed docstring formatting for agent tools by @dev in #1234. "
        "Add support for local CUDA Graph execution by @dev in #1235.",
        "pydantic-ai v2.82.0",
    )
    assert rel.overview.startswith("Changed docstring formatting")
    assert not rel.overview.startswith("d ")

    # 3. Technical MT polish catches newly observed literal errors
    polished = polish_technical_chinese(
        "面向端侧的微型变压器现已普遍可用，并内置 CUDA 图形加速，堪称编码领域的野兽。"
    )
    assert "微型 Transformer" in polished
    assert "正式全面开放" in polished
    assert "CUDA Graph" in polished
    assert "领域的强悍表现" in polished


def test_hn_top_comments_enrichment_vibecoded_grounding_and_prefix_translation(
    tmp_path: Path,
) -> None:
    from tech_radar.adapters.content_enricher import HN_COMMENT_PREFIX
    from tech_radar.config import load_app_config
    from tech_radar.process.boards import build_boards_and_tiers, compute_hotness_and_frontier
    from tech_radar.process.classifier import DomainClassifier
    from tech_radar.process.grounding import has_unambiguous_tech_grounding
    from tech_radar.process.velocity import compute_velocities

    # 1. Ask HN vibecoded discussion passes tech grounding, domain classification, and boards
    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)
    vibecoded_hn = CanonicalEntity(
        entity_id="discussion:hn:50908326",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=50908326",
        title="Ask HN: Are you using your co-workers vibecoded tools?",
        description=(
            "I'm sitting through demos of vibecoded internal tools to automate workflows, "
            "but nobody is using anyone else's tools."
        ),
        published_at_utc=AS_OF - timedelta(hours=6),
        event_at_utc=AS_OF - timedelta(hours=6),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
        metrics={"points": 429.0, "num_comments": 344.0},
    )
    classroom_hn = CanonicalEntity(
        entity_id="discussion:hn:50915069",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=50915069",
        title="I figured out how to handle cell phones in my classroom",
        description="A teacher story about student focus in high school.",
        published_at_utc=AS_OF - timedelta(hours=4),
        event_at_utc=AS_OF - timedelta(hours=4),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
        metrics={"points": 674.0, "num_comments": 537.0},
    )
    assert has_unambiguous_tech_grounding(
        vibecoded_hn, f"{vibecoded_hn.title} {vibecoded_hn.description}"
    )
    assert not has_unambiguous_tech_grounding(
        classroom_hn, f"{classroom_hn.title} {classroom_hn.description}"
    )
    ents = [vibecoded_hn, classroom_hn]
    compute_velocities(ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(ents)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)
    assert "ai_agent" in vibecoded_hn.matched_domains
    assert "discussion:hn:50908326" in {b.entity_id for b in boards["hot"]}
    assert "discussion:hn:50908326" in {b.entity_id for b in boards["latest"]}
    assert "discussion:hn:50915069" not in {b.entity_id for b in boards["hot"]}

    # 2. Enricher fetches top-ranked Firebase kids, strips quotes & short noise, prefixes 热评：
    fb_items = {
        "/v0/item/50908326.json": {
            "id": 50908326,
            "type": "story",
            "kids": [101, 102, 103, 104],
        },
        "/v0/item/101.json": {
            "id": 101,
            "type": "comment",
            "text": "Agreed.",
        },
        "/v0/item/102.json": {
            "id": 102,
            "type": "comment",
            "text": (
                "&gt; nobody uses anyone else's tools<p>"
                "Half of AI-written scripts turn into fragile one-person utilities that break "
                "on teammates' machines."
            ),
        },
        "/v0/item/103.json": {
            "id": 103,
            "type": "comment",
            "text": (
                "When it takes 20 minutes to build your own script, learning a coworker's "
                "quirky internal tool has higher friction."
            ),
        },
        "/v0/item/104.json": {
            "id": 104,
            "type": "comment",
            "deleted": True,
        },
    }

    def fb_handler(req: httpx.Request) -> httpx.Response:
        if req.url.path in fb_items:
            return httpx.Response(200, json=fb_items[req.url.path])
        return httpx.Response(404)

    fetcher = PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(fb_handler),
        max_retries=0,
    )
    enricher = DeepContentEnricher(fetcher)
    with SqliteStore(tmp_path / "radar.db") as store:
        res = enricher.enrich_candidates(
            candidates=[vibecoded_hn],
            store=store,
            as_of_utc=AS_OF,
        )
        feats = res.features_by_id["discussion:hn:50908326"]
        assert len(feats) == 2
        assert all(f.startswith(HN_COMMENT_PREFIX) for f in feats)
        assert "fragile one-person utilities" in feats[0]
        assert "nobody uses anyone else's tools" not in feats[0]  # quote stripped!
        assert "learning a coworker's" in feats[1]

        # 3. Translator preserves 热评： prefix and normalizes Ask HN / vibecoded terms
        def gtx_handler(req: httpx.Request) -> httpx.Response:
            return httpx.Response(
                200,
                text=json.dumps(
                    [
                        [
                            [
                                "很多人都在展示 Vibe Coding 内部工具，但没人用同事写的。\n"
                                "一半的 AI 脚本最终沦为只能在作者本机跑的脆弱工具。\n"
                                "当自己写一个只要二十分钟时，学同事工具的摩擦成本更高。",
                                "src",
                                None,
                                None,
                                3,
                            ]
                        ]
                    ]
                ),
            )

        trans_fetcher = PublicFetchClient(
            resolver=_pub_resolver,
            transport=httpx.MockTransport(gtx_handler),
            max_retries=0,
        )
        translator = ChineseTranslator(trans_fetcher)
        out = translator.translate_structured_batch(
            items={"discussion:hn:50908326": (res.overview_by_id["discussion:hn:50908326"], feats)},
            store=store,
            now_utc=AS_OF,
        )
        zh_ov, zh_feats = out["discussion:hn:50908326"]
        assert "Vibe Coding" in zh_ov
        assert len(zh_feats) == 2
        assert zh_feats[0].startswith("热评：")
        assert zh_feats[1].startswith("热评：")
        assert polish_technical_chinese("询问 HN：您是否使用同事的 vivicoded 工具？") == (
            "Ask HN：您是否使用同事的 Vibe Coding 工具？"
        )
