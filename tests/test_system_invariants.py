"""System-wide invariant & regression tests across config, ingest, processing, and frontend."""

from __future__ import annotations

import re
from datetime import UTC, datetime, timedelta
from pathlib import Path

from tech_radar.adapters.translator import polish_technical_chinese
from tech_radar.config import load_app_config
from tech_radar.display.markdown_report import render_markdown_report
from tech_radar.models import (
    BoardEntry,
    CanonicalEntity,
    CheckpointEntityMeta,
    CheckpointFile,
    DomainMeta,
    EntityRelation,
    EntityType,
    ExecutiveBrief,
    HotTopic,
    MetricObservation,
    Platform,
    PublishedEntity,
    PublishStatus,
    RadarBundle,
    RawRecord,
    SignalTier,
    SourceRunStatus,
    SourceStatus,
    VelocityAssessment,
)
from tech_radar.process.audit import audit_bundle_invariants
from tech_radar.process.boards import build_boards_and_tiers, compute_hotness_and_frontier
from tech_radar.process.classifier import DomainClassifier
from tech_radar.process.grounding import (
    POLYSEMOUS_DOMAIN_KEYWORDS,
    has_unambiguous_tech_grounding,
)
from tech_radar.process.identity import resolve_identities
from tech_radar.process.topics import detect_hot_topics
from tech_radar.storage.checkpoint import stage_checkpoint

AS_OF = datetime(2026, 12, 19, 4, 0, tzinfo=UTC)


def test_config_cross_integrity_and_zero_duplicate_keywords() -> None:
    cfg = load_app_config(Path("config"))
    domain_keys = set(cfg.domains.domains.keys())

    # 1. Every domain_hint in RSS feeds & Discourse forums must reference a real domain key
    for feed in cfg.sources.rss_feeds.feeds:
        if feed.domain_hint:
            assert feed.domain_hint in domain_keys, f"Invalid RSS domain_hint: {feed.name}"
    for forum in cfg.sources.discourse_forums.forums:
        if forum.domain_hint:
            assert forum.domain_hint in domain_keys, (
                f"Invalid Discourse domain_hint: {forum.name}"
            )

    # 2. Zero duplicate keywords across strong/medium/weak within any domain
    for dkey, dom in cfg.domains.domains.items():
        s = {t.lower() for t in dom.strong_keywords}
        m = {t.lower() for t in dom.medium_keywords}
        w = {t.lower() for t in dom.weak_keywords}
        assert not (s & m), f"Domain {dkey} duplicates between strong & medium: {s & m}"
        assert not (s & w), f"Domain {dkey} duplicates between strong & weak: {s & w}"
        assert not (m & w), f"Domain {dkey} duplicates between medium & weak: {m & w}"

    # 3. GitHub Rising search queries must not contain nested parens or >4 OR operators
    for q_cfg in cfg.sources.github_rising.queries:
        q = q_cfg.q or ""
        assert "(" not in q and ")" not in q, f"Parens break GitHub Search API: {q}"
        assert len(re.findall(r"\bOR\b", q)) <= 4, f"Too many OR clauses in GitHub query: {q}"

    # 4. Publish gate core bar must be strict (>=5 of 7 core sources)
    pg = cfg.scoring.publish_gate
    assert pg.ok_min_sources >= 5
    assert pg.ok_min_sources <= len(pg.core_sources)


def test_frontend_backend_contract_parity() -> None:
    cfg = load_app_config(Path("config"))
    app_js = Path("site/assets/app.js").read_text(encoding="utf-8")
    index_html = Path("site/index.html").read_text(encoding="utf-8")

    # Every Platform enum value must have a localized display label in app.js
    for plat in Platform:
        assert re.search(rf"\b{re.escape(plat.value)}\s*:", app_js), (
            f"Platform '{plat.value}' missing from site/assets/app.js PLATFORM_NAMES"
        )

    # Every active RSS feed count matches UI copy
    feed_count = len(cfg.sources.rss_feeds.feeds)
    assert f"{feed_count} 路" in app_js, f"app.js rss_feeds label != {feed_count} feeds"
    assert f"{feed_count} 路" in index_html, f"index.html copy != {feed_count} feeds"

    # HF packaging regex parity (gsq, rco, exl[23], unbound present in both backend & frontend)
    for tok in ("gsq", "rco", "exl[23]", "unbound"):
        assert tok in app_js, f"HF packaging token '{tok}' missing from app.js"


def test_grounding_hygiene_and_non_tech_drama_blocked() -> None:
    # Regression guard against whitespace typos in polysemous keyword set
    for term in POLYSEMOUS_DOMAIN_KEYWORDS:
        assert term == term.strip() and term, (
            f"Whitespace bug in POLYSEMOUS_DOMAIN_KEYWORDS: {term!r}"
        )

    # Also verify grounding.py source has no accidental leading-space literal like '" enterprise"'
    grounding_src = Path("src/tech_radar/process/grounding.py").read_text(encoding="utf-8")
    assert '" enterprise"' not in grounding_src

    vibe_ent = CanonicalEntity(
        entity_id="discussion:hn:499999",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=499999",
        title="Ask HN: For those who vibecoded tools at work, how are they holding up?",
        platforms=[Platform.HACKERNEWS],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
    )
    assert has_unambiguous_tech_grounding(vibe_ent, vibe_ent.title)

    drama_ent = CanonicalEntity(
        entity_id="discussion:hn:499998",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=499998",
        title="Anna's Archive loses $160M lawsuit in federal court",
        platforms=[Platform.HACKERNEWS],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        relations=[
            EntityRelation(
                source_entity_id="discussion:hn:499998",
                relation="discusses",
                target_entity_id="discussion:lobsters:abc123",
            )
        ],
    )
    assert not has_unambiguous_tech_grounding(drama_ent, drama_ent.title)


def test_community_platform_labeling_and_hot_topic_grounding_gate() -> None:
    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)
    forum_ent = CanonicalEntity(
        entity_id="discussion:community:nvidia-1",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://forums.developer.nvidia.com/t/tensorrt-fp4-jetson/123",
        title="TensorRT FP4 inference speed on Jetson Orin",
        description="Deploying TensorRT FP4 LLM on Jetson Orin edge hardware",
        platforms=[Platform.COMMUNITY],
        source_names=["discourse_forums"],
        published_at_utc=AS_OF - timedelta(hours=8),
        event_at_utc=AS_OF - timedelta(hours=8),
        activity_at_utc=AS_OF - timedelta(hours=8),
        last_seen_utc=AS_OF,
        metrics={"points": 298.0, "num_comments": 42.0},
        domain_hints=["edge_inference"],
    )
    drama_ent = CanonicalEntity(
        entity_id="discussion:hn:999001",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=999001",
        title="Anna's Archive ordered to pay $160M damages",
        description="Court ruling in book piracy dispute",
        platforms=[Platform.HACKERNEWS],
        source_names=["hackernews"],
        published_at_utc=AS_OF - timedelta(hours=4),
        event_at_utc=AS_OF - timedelta(hours=4),
        activity_at_utc=AS_OF - timedelta(hours=4),
        last_seen_utc=AS_OF,
        metrics={"points": 620.0, "num_comments": 410.0},
        hot_topic="Anna's Archive",
    )
    stub_release = CanonicalEntity(
        entity_id="article:url:stub1",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://github.com/org/lib/releases/tag/v1.0.1",
        title="v1.0.1",
        description="Bump to v1.0.1",
        platforms=[Platform.RSS],
        source_names=["rss_feeds"],
        published_at_utc=AS_OF - timedelta(hours=2),
        event_at_utc=AS_OF - timedelta(hours=2),
        activity_at_utc=AS_OF - timedelta(hours=2),
        last_seen_utc=AS_OF,
        domain_hints=["systems_devtools"],
    )
    low_hn = CanonicalEntity(
        entity_id="discussion:hn:999002",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=999002",
        title="Show HN: Tiny Rust CLI for LLM prompt evaluation",
        description="Open-source Rust CLI for LLM benchmarking",
        platforms=[Platform.HACKERNEWS],
        source_names=["hackernews"],
        published_at_utc=AS_OF - timedelta(hours=3),
        event_at_utc=AS_OF - timedelta(hours=3),
        activity_at_utc=AS_OF - timedelta(hours=3),
        last_seen_utc=AS_OF,
        metrics={"points": 12.0, "num_comments": 2.0},
    )

    entities = [forum_ent, drama_ent, stub_release, low_hn]
    classifier.classify(entities)
    compute_hotness_and_frontier(entities, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(entities, AS_OF, cfg.scoring)

    # NVIDIA forum must show '论坛 298 互动', NEVER 'HN 298 pts'
    hot_by_id = {b.entity_id: b for b in boards["hot"]}
    assert forum_ent.entity_id in hot_by_id
    assert "论坛 298 互动" in hot_by_id[forum_ent.entity_id].metric_summary
    assert "HN " not in hot_by_id[forum_ent.entity_id].metric_summary

    # Non-tech drama must NOT hijack Hot even with hot_topic set
    assert drama_ent.entity_id not in hot_by_id

    # Low-substance release stub and <40pt HN item must be excluded from Latest
    latest_ids = {b.entity_id for b in boards["latest"]}
    assert stub_release.entity_id not in latest_ids
    assert low_hn.entity_id not in latest_ids


def test_github_releases_atom_does_not_create_fake_self_resonance() -> None:
    repo_rec = RawRecord(
        source_name="github_trending",
        platform=Platform.GITHUB,
        entity_type=EntityType.REPO,
        source_record_id="ollama/ollama",
        title="ollama/ollama",
        url="https://github.com/ollama/ollama",
        description="Run large language models locally",
        github_slug="ollama/ollama",
        published_at_utc=AS_OF - timedelta(days=200),
        fetched_at_utc=AS_OF,
        metrics={"stars_total": 120000.0},
    )
    release_rec = RawRecord(
        source_name="rss_feeds",
        platform=Platform.RSS,
        entity_type=EntityType.ARTICLE,
        source_record_id="ollama-v0.10.0",
        title="Ollama Releases: v0.10.0",
        url="https://github.com/ollama/ollama/releases/tag/v0.10.0",
        description="Added support for new GGUF quantized models and Vulkan backend",
        published_at_utc=AS_OF - timedelta(hours=6),
        fetched_at_utc=AS_OF,
    )
    ident = resolve_identities([repo_rec, release_rec], existing_aliases={}, as_of_utc=AS_OF)
    repo_ent = next(e for e in ident.entities if e.entity_type == EntityType.REPO)
    assert not any(ev.platform == Platform.RSS for ev in repo_ent.community_evidence)
    assert repo_ent.resonance_count == 1


def test_hot_topics_dedupes_family_prefixes_hf_clones_and_noise() -> None:
    def _ent(
        eid: str, etype: EntityType, title: str, plat: Platform, pts: float = 100.0
    ) -> CanonicalEntity:
        return CanonicalEntity(
            entity_id=eid,
            entity_type=etype,
            canonical_url=f"https://example.org/{eid}",
            title=title,
            platforms=[plat],
            source_names=[plat.value],
            published_at_utc=AS_OF - timedelta(hours=6),
            event_at_utc=AS_OF - timedelta(hours=6),
            activity_at_utc=AS_OF - timedelta(hours=6),
            last_seen_utc=AS_OF,
            hotness_score=75.0,
            metrics={"points": pts} if etype == EntityType.DISCUSSION else {"likes": pts},
        )

    entities = [
        _ent("m1", EntityType.MODEL, "Qwen/Qwen4-35B-A3B", Platform.HUGGINGFACE, 800),
        _ent("m2", EntityType.MODEL, "unsloth/Qwen4-35B-A3B-GGUF", Platform.HUGGINGFACE, 500),
        _ent(
            "m3",
            EntityType.MODEL,
            "mlx-community/Qwen4-35B-A3B-MLX-4bit",
            Platform.HUGGINGFACE,
            400,
        ),
        _ent(
            "d1",
            EntityType.DISCUSSION,
            "Qwen4-35B-A3B benchmarks on local GPUs",
            Platform.HACKERNEWS,
            320,
        ),
        _ent("a1", EntityType.ARTICLE, "Qwen4 release notes and architecture", Platform.RSS, 50),
        _ent(
            "d2",
            EntityType.DISCUSSION,
            "Gemini Helium multimodal live agent demo",
            Platform.HACKERNEWS,
            280,
        ),
        _ent(
            "a2",
            EntityType.ARTICLE,
            "Google introduces Gemini Helium model family",
            Platform.RSS,
            50,
        ),
        _ent(
            "r2",
            EntityType.REPO,
            "google-deepmind/gemini-helium-sdk",
            Platform.GITHUB,
            500,
        ),
        _ent(
            "d3",
            EntityType.DISCUSSION,
            "Anna's Archive court ruling updates",
            Platform.HACKERNEWS,
            400,
        ),
        _ent(
            "d4",
            EntityType.DISCUSSION,
            "Internet Archive vs publishers update",
            Platform.LOBSTERS,
            90,
        ),
        _ent(
            "d5",
            EntityType.DISCUSSION,
            "Archive format compression tradeoffs in backups",
            Platform.V2EX,
            40,
        ),
    ]
    entities[-4].description = "Official Gemini Helium SDK for multimodal agents"
    entities[-4].metrics = {"stars_total": 500.0}
    topics = detect_hot_topics(entities, as_of_utc=AS_OF)
    topic_names = [t.topic.lower() for t in topics]

    # Family subsumption: should NOT emit both 'qwen4' and 'qwen4-35b-a3b'
    qwen_topics = [t for t in topic_names if "qwen4" in t]
    assert len(qwen_topics) == 1, f"Expected single deduplicated Qwen4 topic, got {qwen_topics}"
    # Noise word 'archive' and single-word 'helium' must NOT appear, while 'Gemini Helium' survives
    assert "archive" not in topic_names
    assert "helium" not in topic_names
    assert any(t == "gemini helium" for t in topic_names)


def test_chinese_domain_and_vla_manufacturing_classification() -> None:
    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)
    zh_ent = CanonicalEntity(
        entity_id="article:url:zh1",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://example.org/zh-physical-ai",
        title="物理 AI 与具身智能机器人在工业制造产线落地实战",
        description="端侧视觉缺陷检测与工业质检模型部署到工厂边缘设备",
        platforms=[Platform.RSS],
        published_at_utc=AS_OF,
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
    )
    vla_ent = CanonicalEntity(
        entity_id="paper:arxiv:2612.99999",
        entity_type=EntityType.PAPER,
        canonical_url="https://arxiv.org/abs/2612.99999",
        title="DirectAct: Vision-Language-Action control for dexterous manipulation",
        description="Unified VLA policy for robot arm grasping",
        platforms=[Platform.ARXIV],
        published_at_utc=AS_OF,
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
    )
    classifier.classify([zh_ent, vla_ent])
    assert "manufacturing_physical_ai" in zh_ent.matched_domains
    assert zh_ent.manufacturing_score >= 30
    assert vla_ent.manufacturing_score >= 30


def test_checkpoint_ephemeral_retention_and_compaction_tiers(tmp_path: Path) -> None:
    old_disc = CheckpointEntityMeta(
        entity_id="discussion:hn:111", last_seen_utc=AS_OF - timedelta(days=10)
    )
    fresh_repo = CheckpointEntityMeta(
        entity_id="repo:ghid:222", last_seen_utc=AS_OF - timedelta(days=15)
    )
    obs = [
        MetricObservation(
            entity_id="discussion:hn:111",
            metric_name="points",
            metric_unit="count",
            bucket_date_utc=(AS_OF - timedelta(days=10)).strftime("%Y-%m-%d"),
            observed_at_utc=AS_OF - timedelta(days=10),
            value=150.0,
        ),
        *[
            MetricObservation(
                entity_id="repo:ghid:222",
                metric_name="stars_total",
                metric_unit="count",
                bucket_date_utc=(AS_OF - timedelta(days=d)).strftime("%Y-%m-%d"),
                observed_at_utc=AS_OF - timedelta(days=d),
                value=float(1000 + d * 10),
            )
            for d in range(8)
        ],
    ]
    cp_out = tmp_path / "cp.json"
    stats = stage_checkpoint(
        entities_meta=[old_disc, fresh_repo],
        aliases=[],
        observations=obs,
        protected_entity_ids=set(),
        top_priority_ids=set(),
        as_of_utc=AS_OF,
        retention_days=30,
        max_entities=100,
        max_bytes=2_097_152,
        tmp_path=cp_out,
    )
    cp = CheckpointFile.model_validate_json(cp_out.read_text(encoding="utf-8"))
    kept_ids = {e.entity_id for e in cp.entities}
    # 10-day-old discussion pruned by 7d ephemeral retention, 15-day-old repo kept under 30d!
    assert "discussion:hn:111" not in kept_ids
    assert "repo:ghid:222" in kept_ids
    # Tier 0 caps observations per series at 5
    assert len(cp.observations) <= 5
    assert stats.byte_size < 2_097_152


def test_translator_polish_and_markdown_no_secret_leak() -> None:
    raw = "双子座氦气与本地型号测试：延迟 &amp;lt;6ms，内置线束适配器，支持精益证明。"
    cleaned = polish_technical_chinese(raw)
    assert "Gemini Helium" in cleaned
    assert "本地模型" in cleaned
    assert "<6ms" in cleaned and "&lt;" not in cleaned
    assert "框架适配器" in cleaned
    assert "Lean 形式化证明" in cleaned

    bundle = RadarBundle(
        run_id="r-test-audit",
        as_of_utc=AS_OF,
        report_date="2026-12-19",
        publish_status=PublishStatus.OK,
        publish_reason="ok",
        domains=[
            DomainMeta(
                key="llm_foundation",
                display_name="基础大模型",
                group="ai_models",
                sector_index=0,
            )
        ],
        executive_brief=ExecutiveBrief(headline="今日速览"),
        boards={
            "hot": [
                BoardEntry(
                    entity_id="discussion:community:1",
                    rank=1,
                    basis_badge="论坛 120 互动",
                    metric_summary="论坛 120 互动",
                )
            ],
            "rising": [],
            "latest": [],
            "future": [],
        },
        hot_topics=[HotTopic(topic="Qwen4", entity_count=3, platform_count=2)],
        entities=[
            PublishedEntity(
                entity_id="discussion:community:1",
                entity_type=EntityType.DISCUSSION,
                title="NVIDIA Forum Thread",
                zh_title="NVIDIA 论坛主题",
                url="https://forums.developer.nvidia.com/t/1",
                description="TensorRT FP4 forum discussion",
                authors=["nvidia_dev"],
                tags=["tensorrt"],
                language=None,
                license_name=None,
                published_at_utc=AS_OF,
                created_at_utc=AS_OF,
                event_at_utc=AS_OF,
                activity_at_utc=AS_OF,
                last_seen_utc=AS_OF,
                platforms=[Platform.COMMUNITY],
                resonance_count=1,
                domain_scores={"llm_foundation": 60},
                primary_domain="llm_foundation",
                matched_domains=["llm_foundation"],
                domain_relevance=60,
                manufacturing_score=0,
                hotness_score=80.0,
                frontier_score=10.0,
                frontier_reasons=[],
                velocity=VelocityAssessment(),
                metrics={"points": 120.0},
                relations=[],
                community_evidence=[],
                near_duplicate_ids=[],
                signal_tier=SignalTier.TRACK,
                zh_overview="实测推理延迟 <6ms。",
            )
        ],
        source_runs=[
            SourceRunStatus(
                source_name="discourse_forums",
                platform=Platform.COMMUNITY,
                status=SourceStatus.OK,
                fetched_count=10,
                duration_ms=100,
                message="10 forum topics",
            )
        ],
        stats={"total_entities": 1},
    )
    md = render_markdown_report(bundle)
    assert "TECH_RADAR_LLM_API_KEY" not in md
    assert "NVIDIA 论坛主题" in md
    assert audit_bundle_invariants(bundle, report_md=md, checkpoint_bytes=500_000) == []

    # Verify auditor catches injected regressions!
    bad_bundle = bundle.model_copy(
        update={
            "boards": {
                **bundle.boards,
                "hot": [
                    BoardEntry(
                        entity_id="discussion:community:1",
                        rank=1,
                        basis_badge="HN 120 pts",
                        metric_summary="HN 120 pts · rss +0 pts",
                    )
                ],
            },
            "hot_topics": [
                HotTopic(topic="Qwen4", entity_count=3, platform_count=2),
                HotTopic(topic="Qwen4-35B-A3B", entity_count=2, platform_count=2),
            ],
        }
    )
    warns = audit_bundle_invariants(
        bad_bundle, report_md=md, checkpoint_bytes=1_950_000, max_checkpoint_bytes=2_097_152
    )
    assert any("Platform.COMMUNITY" in w for w in warns)
    assert any("rss +0 pts" in w for w in warns)
    assert any("Duplicate family hot_topics" in w for w in warns)
    assert any("Checkpoint size" in w for w in warns)


def test_windows_tray_assets_and_ps51_compat() -> None:
    tray_ps1 = Path("scripts/tray_app.ps1")
    launcher_vbs = Path("scripts/launch_tray.vbs")
    ico_file = Path("scripts/techpulse.ico")
    install_ps1 = Path("scripts/install_windows_tasks.ps1")

    assert tray_ps1.exists() and launcher_vbs.exists() and install_ps1.exists()
    assert ico_file.exists() and ico_file.read_bytes()[:4] == b"\x00\x00\x01\x00"

    tray_src = tray_ps1.read_text(encoding="utf-8")
    # PowerShell 5.1 (.NET Framework 4.8) Process.Kill() does not accept a boolean overload
    assert ".Kill($true)" not in tray_src
    assert "Local\\TechPulseRadarTray_Port_" in tray_src
    assert "NotifyIcon" in tray_src


def test_new_model_family_ecosystem_scoring_topic_convergence_and_llm_classification() -> None:
    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)

    # Brand-new conversational multimodal model family (not relying on old hardcoded names)
    new_model = CanonicalEntity(
        entity_id="model:hf:acme-lab/zephyrion-2-30b",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/acme-lab/Zephyrion-2-30B",
        title="acme-lab/Zephyrion-2-30B",
        description="Task: image-text-to-text | Library: transformers",
        tags=["transformers", "safetensors", "image-text-to-text", "conversational"],
        platforms=[Platform.HUGGINGFACE],
        source_names=["huggingface_models"],
        published_at_utc=AS_OF - timedelta(days=10),
        event_at_utc=AS_OF - timedelta(days=10),
        activity_at_utc=AS_OF - timedelta(hours=2),
        last_seen_utc=AS_OF,
        variant_count=7,
        metrics={"likes": 1300.0, "hf_trending_score": 1100.0},
        velocity=VelocityAssessment(
            status="measured_positive",
            basis="measured_delta",
            metric_name="likes",
            net_rate_per_day=246.0,
            velocity_score=100.0,
            display_label="+246.0/天 (实测24h)",
        ),
    )
    hn_thread = CanonicalEntity(
        entity_id="discussion:hn:599901",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=599901",
        title="Meta Spies on Muse Conversations",
        description="",
        platforms=[Platform.HACKERNEWS],
        source_names=["hackernews"],
        published_at_utc=AS_OF - timedelta(hours=8),
        event_at_utc=AS_OF - timedelta(hours=8),
        activity_at_utc=AS_OF - timedelta(hours=8),
        last_seen_utc=AS_OF,
        metrics={"points": 453.0, "num_comments": 165.0},
    )
    zeph_hn = CanonicalEntity(
        entity_id="discussion:hn:599902",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=599902",
        title="Running Zephyrion locally on consumer GPU",
        description="LLM inference benchmarks for Zephyrion",
        platforms=[Platform.HACKERNEWS],
        source_names=["hackernews"],
        published_at_utc=AS_OF - timedelta(hours=6),
        event_at_utc=AS_OF - timedelta(hours=6),
        activity_at_utc=AS_OF - timedelta(hours=6),
        last_seen_utc=AS_OF,
        metrics={"points": 380.0, "num_comments": 120.0},
    )
    zeph_blog = CanonicalEntity(
        entity_id="article:url:zeph-blog",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://pytorch.org/blog/zephyrion-pretraining",
        title="Accelerating Zephyrion Spark Pretraining 4x",
        description="PyTorch TorchTitan pretraining guide for Zephyrion",
        platforms=[Platform.RSS],
        source_names=["rss_feeds"],
        is_frontier_source=True,
        published_at_utc=AS_OF - timedelta(days=5),
        event_at_utc=AS_OF - timedelta(days=5),
        activity_at_utc=AS_OF - timedelta(days=5),
        last_seen_utc=AS_OF,
    )
    mid_repo = CanonicalEntity(
        entity_id="repo:ghid:599903",
        entity_type=EntityType.REPO,
        canonical_url="https://github.com/org/mid-tool",
        title="org/mid-tool",
        description="CLI tool for LLM prompts",
        platforms=[Platform.GITHUB],
        source_names=["github_rising"],
        published_at_utc=AS_OF - timedelta(days=2),
        event_at_utc=AS_OF - timedelta(days=2),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        metrics={"stars_total": 1000.0},
        velocity=VelocityAssessment(
            status="measured_positive",
            basis="measured_delta",
            metric_name="stars_total",
            net_rate_per_day=510.0,
            velocity_score=100.0,
            display_label="+510.0/天 (实测24h)",
        ),
    )

    ents = [new_model, hn_thread, zeph_hn, zeph_blog, mid_repo]
    classifier.classify(ents)
    hot_topics = detect_hot_topics(ents, as_of_utc=AS_OF)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring, hot_topics=hot_topics)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)

    # 1. Conversational multimodal model automatically classified into llm_foundation
    assert "llm_foundation" in new_model.matched_domains
    assert new_model.primary_domain == "llm_foundation"

    # 2. Hyphenated HF model + HN + Blog converge on brand root "Zephyrion"
    assert any(t.topic.lower() == "zephyrion" for t in hot_topics)
    assert new_model.hotness_score >= 85.0

    # 3. Meta Muse HN discussion passes tech grounding and enters Hot & Latest
    assert has_unambiguous_tech_grounding(hn_thread, hn_thread.title)
    assert hn_thread.entity_id in {b.entity_id for b in boards["hot"]}
    assert hn_thread.entity_id in {b.entity_id for b in boards["latest"]}

    # 4. Anchor-normalized velocity tie-break: +246 likes/d (1.23x) beats +510 stars/d (1.02x)
    rising_ids = [b.entity_id for b in boards["rising"]]
    assert rising_ids.index(new_model.entity_id) < rising_ids.index(mid_repo.entity_id)

    # 5. Polish fixes Meta/Muse mistranslation
    assert polish_technical_chinese("元间谍对缪斯对话") == "Meta 被指监听 Muse 对话"


def test_governance_docs_present_and_up_to_date() -> None:
    agents_md = Path("AGENTS.md")
    inv_md = Path("docs/ARCHITECTURE_INVARIANTS.md")
    patch_md = Path("docs/PATCH_LOG.md")
    readme_md = Path("README.md")

    for p in (agents_md, inv_md, patch_md, readme_md):
        assert p.exists(), f"Missing required governance document: {p}"

    agents_txt = agents_md.read_text(encoding="utf-8")
    assert "docs/PATCH_LOG.md" in agents_txt
    assert "docs/ARCHITECTURE_INVARIANTS.md" in agents_txt

    inv_txt = inv_md.read_text(encoding="utf-8")
    assert "INV-01" in inv_txt and "INV-12" in inv_txt

    patch_txt = patch_md.read_text(encoding="utf-8")
    assert "181f8a9" in patch_txt and "8c4f760" in patch_txt and "6347846" in patch_txt



