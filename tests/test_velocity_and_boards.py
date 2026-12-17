"""Offline tests for velocity boundaries, outlier stability, domain tie-break, and 4 boards."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from tech_radar.config import load_app_config
from tech_radar.models import (
    CanonicalEntity,
    EntityType,
    MetricObservation,
    Platform,
    VelocityStatus,
)
from tech_radar.process.boards import build_boards_and_tiers, compute_hotness_and_frontier
from tech_radar.process.classifier import DomainClassifier
from tech_radar.process.velocity import compute_velocities

AS_OF = datetime(2026, 11, 24, 4, 0, tzinfo=UTC)


def _repo(
    eid: str,
    title: str,
    desc: str,
    *,
    stars: float,
    created_at: datetime | None,
    stars_24h: float | None = None,
    domain_hints: list[str] | None = None,
) -> CanonicalEntity:
    metrics = {"stars_total": stars}
    if stars_24h is not None:
        metrics["stars_24h"] = stars_24h
    return CanonicalEntity(
        entity_id=eid,
        entity_type=EntityType.REPO,
        canonical_url=f"https://github.com/{title}",
        title=title,
        description=desc,
        created_at_utc=created_at,
        published_at_utc=created_at,
        event_at_utc=created_at,
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.GITHUB],
        domain_hints=domain_hints or [],
        metrics=metrics,
    )


def test_velocity_exact_rate_boundaries_and_decline_disqualification() -> None:
    cfg = load_app_config(Path("config"))
    r48 = _repo(
        "repo:ghid:1",
        "ai/r48",
        "LLM inference engine vLLM",
        stars=160.0,
        created_at=AS_OF - timedelta(days=5),
    )
    r12 = _repo(
        "repo:ghid:2",
        "ai/r12",
        "LLM inference engine vLLM",
        stars=130.0,
        created_at=AS_OF - timedelta(days=5),
    )
    r11 = _repo(
        "repo:ghid:3",
        "ai/r11",
        "LLM inference engine vLLM",
        stars=130.0,
        created_at=AS_OF - timedelta(days=5),
    )
    r168 = _repo(
        "repo:ghid:4",
        "ai/r168",
        "LLM inference engine vLLM",
        stars=240.0,
        created_at=AS_OF - timedelta(days=10),
    )
    r169 = _repo(
        "repo:ghid:5",
        "ai/r169",
        "LLM inference engine vLLM",
        stars=240.0,
        created_at=AS_OF - timedelta(days=10),
    )
    r_single = _repo(
        "repo:ghid:6",
        "ai/single",
        "LLM inference engine vLLM",
        stars=500.0,
        created_at=AS_OF - timedelta(days=2),
    )
    r_decline = _repo(
        "repo:ghid:7",
        "ai/decline",
        "LLM inference engine vLLM",
        stars=150.0,
        created_at=AS_OF - timedelta(days=5),
        stars_24h=200.0,  # Stale trending positive MUST NOT override measured net decline!
    )

    prior = [
        MetricObservation(
            entity_id="repo:ghid:1",
            metric_name="stars_total",
            metric_unit="stars",
            bucket_date_utc=(AS_OF - timedelta(hours=48)).strftime("%Y-%m-%d"),
            observed_at_utc=AS_OF - timedelta(hours=48),
            value=100.0,
        ),
        MetricObservation(
            entity_id="repo:ghid:2",
            metric_name="stars_total",
            metric_unit="stars",
            bucket_date_utc=(AS_OF - timedelta(hours=12)).strftime("%Y-%m-%d"),
            observed_at_utc=AS_OF - timedelta(hours=12),
            value=100.0,
        ),
        MetricObservation(
            entity_id="repo:ghid:3",
            metric_name="stars_total",
            metric_unit="stars",
            bucket_date_utc=(AS_OF - timedelta(hours=11.9)).strftime("%Y-%m-%d"),
            observed_at_utc=AS_OF - timedelta(hours=11.9),
            value=100.0,
        ),
        MetricObservation(
            entity_id="repo:ghid:4",
            metric_name="stars_total",
            metric_unit="stars",
            bucket_date_utc=(AS_OF - timedelta(hours=168)).strftime("%Y-%m-%d"),
            observed_at_utc=AS_OF - timedelta(hours=168),
            value=100.0,
        ),
        MetricObservation(
            entity_id="repo:ghid:5",
            metric_name="stars_total",
            metric_unit="stars",
            bucket_date_utc=(AS_OF - timedelta(hours=168.1)).strftime("%Y-%m-%d"),
            observed_at_utc=AS_OF - timedelta(hours=168.1),
            value=100.0,
        ),
        MetricObservation(
            entity_id="repo:ghid:7",
            metric_name="stars_total",
            metric_unit="stars",
            bucket_date_utc=(AS_OF - timedelta(hours=48)).strftime("%Y-%m-%d"),
            observed_at_utc=AS_OF - timedelta(hours=48),
            value=160.0,
        ),
    ]

    ents = [r48, r12, r11, r168, r169, r_single, r_decline]
    compute_velocities(ents, prior, [], AS_OF, cfg.scoring)

    assert r48.velocity.status == VelocityStatus.MEASURED_POSITIVE
    assert r48.velocity.net_rate_per_day == pytest.approx(30.0)
    assert r12.velocity.status == VelocityStatus.MEASURED_POSITIVE
    assert r11.velocity.status == VelocityStatus.UNKNOWN  # < 12h
    assert r168.velocity.status == VelocityStatus.MEASURED_POSITIVE
    assert r169.velocity.status == VelocityStatus.UNKNOWN  # > 168h
    assert r_single.velocity.status == VelocityStatus.UNKNOWN
    assert r_single.velocity.velocity_score is None
    assert r_decline.velocity.status == VelocityStatus.DECLINING
    assert r_decline.velocity.velocity_score is None

    classifier = DomainClassifier(cfg.domains)
    classifier.classify(ents)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)
    rising_ids = {b.entity_id for b in boards["rising"]}
    assert "repo:ghid:1" in rising_ids
    assert "repo:ghid:7" not in rising_ids
    assert "repo:ghid:6" not in rising_ids


def test_latest_rejects_old_trending_and_v2_papers_and_outlier_stability() -> None:
    cfg = load_app_config(Path("config"))
    # Old repo on GitHub Trending (without recent created_at) -> rejected by Latest
    old_trending = _repo(
        "repo:slug:old/framework",
        "old/framework",
        "Kubernetes DevOps cloud native platform engineering",
        stars=25000.0,
        created_at=None,
        stars_24h=120.0,
    )
    # Brand-new industrial defect vision repo (24h old) -> Latest + Future(E2) + Rising
    new_mfg = _repo(
        "repo:ghid:202",
        "factory/surface-defect-trt",
        "Industrial vision surface defect detection on assembly line with TensorRT and ONNX",
        stars=120.0,
        created_at=AS_OF - timedelta(hours=24),
        stars_24h=80.0,
    )
    # Old v2 paper (initial published_at 10 days ago, updated today) -> rejected by Latest
    old_paper = CanonicalEntity(
        entity_id="paper:arxiv:2611.00010",
        entity_type=EntityType.PAPER,
        canonical_url="https://arxiv.org/abs/2611.00010",
        title="World Model for Embodied Robotics",
        description="Physical AI world model sim2real",
        published_at_utc=AS_OF - timedelta(days=10),
        event_at_utc=AS_OF - timedelta(days=10),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.ARXIV],
        latest_arxiv_version=2,
        metrics={"upvotes": 25.0},
    )
    # HF Trending model must NOT enter Rising solely from trendingScore
    hf_model = CanonicalEntity(
        entity_id="model:hf:acme/mfg-vlm",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/acme/mfg-vlm",
        title="acme/mfg-vlm",
        description="Vision language model for manufacturing defect detection",
        created_at_utc=AS_OF - timedelta(days=5),
        published_at_utc=AS_OF - timedelta(days=5),
        event_at_utc=AS_OF - timedelta(days=5),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
        metrics={"likes": 180.0, "hf_trending_score": 450.0},
    )
    # Crypto spam noise -> rejected by domain relevance
    noise = _repo(
        "repo:ghid:999",
        "spam/crypto-airdrop",
        "Cryptocurrency memecoin airdrop NFT wallet",
        stars=5000.0,
        created_at=AS_OF - timedelta(hours=6),
    )

    base_ents = [old_trending, new_mfg, old_paper, hf_model, noise]
    classifier = DomainClassifier(cfg.domains)
    compute_velocities(base_ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(base_ents)
    compute_hotness_and_frontier(base_ents, classifier, AS_OF, cfg.scoring)
    boards_base = build_boards_and_tiers(base_ents, AS_OF, cfg.scoring)

    assert [b.entity_id for b in boards_base["latest"]] == ["repo:ghid:202"]
    assert "paper:arxiv:2611.00010" not in {b.entity_id for b in boards_base["latest"]}
    assert "repo:slug:old/framework" not in {b.entity_id for b in boards_base["latest"]}
    assert "model:hf:acme/mfg-vlm" not in {b.entity_id for b in boards_base["rising"]}
    assert "model:hf:acme/mfg-vlm" in {b.entity_id for b in boards_base["future"]}
    assert "repo:ghid:999" not in {b.entity_id for lst in boards_base.values() for b in lst}
    assert new_mfg.primary_domain == "manufacturing_physical_ai"
    assert new_mfg.manufacturing_score >= 60

    # Outlier stability: inject 1,000,000-star repo -> existing hotness_scores MUST NOT change!
    scores_before = {e.entity_id: e.hotness_score for e in base_ents}
    mega = _repo(
        "repo:ghid:1000000",
        "mega/cloud-os",
        "Kubernetes cloud native architecture",
        stars=1_000_000.0,
        created_at=AS_OF - timedelta(days=200),
    )
    with_mega = [e.model_copy(deep=True) for e in base_ents] + [mega]
    compute_velocities(with_mega, [], [], AS_OF, cfg.scoring)
    classifier.classify(with_mega)
    compute_hotness_and_frontier(with_mega, classifier, AS_OF, cfg.scoring)
    scores_after = {e.entity_id: e.hotness_score for e in with_mega if e.entity_id in scores_before}
    assert scores_before == scores_after

    # Hot board separates 50k vs 150k vs 300k star repos cleanly
    r50k = _repo(
        "repo:ghid:50",
        "ai/r50k",
        "LLM inference vLLM",
        stars=50_000.0,
        created_at=AS_OF - timedelta(days=5),
    )
    r150k = _repo(
        "repo:ghid:150",
        "ai/r150k",
        "LLM inference vLLM",
        stars=150_000.0,
        created_at=AS_OF - timedelta(days=5),
    )
    r300k = _repo(
        "repo:ghid:300",
        "ai/r300k",
        "LLM inference vLLM",
        stars=300_000.0,
        created_at=AS_OF - timedelta(days=5),
    )
    hot_group = [r50k, r150k, r300k]
    compute_velocities(hot_group, [], [], AS_OF, cfg.scoring)
    classifier.classify(hot_group)
    compute_hotness_and_frontier(hot_group, classifier, AS_OF, cfg.scoring)
    hot_boards = build_boards_and_tiers(hot_group, AS_OF, cfg.scoring)
    assert [b.entity_id for b in hot_boards["hot"]] == [
        "repo:ghid:300",
        "repo:ghid:150",
        "repo:ghid:50",
    ]
    assert r300k.hotness_score > r150k.hotness_score > r50k.hotness_score


def test_overlapping_focus_channels_and_industry_agnostic_global_boards() -> None:
    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)

    llama_cpp = _repo(
        "repo:ghid:701",
        "ggml-org/llama.cpp",
        "LLM and MLLM local inference in C/C++ with GGUF quantization",
        stars=136_000.0,
        created_at=AS_OF - timedelta(days=500),
        stars_24h=220.0,
    )
    graph_rag = _repo(
        "repo:ghid:702",
        "org/graphrag-agent",
        "Knowledge Graph GraphRAG ontology hybrid search for LLM and AI agent orchestration",
        stars=12_000.0,
        created_at=AS_OF - timedelta(days=20),
        stars_24h=310.0,
    )
    shirudo = CanonicalEntity(
        entity_id="article:url:shirudo",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://openai.com/index/introducing-shirudo",
        title="OpenAI and Cisco introduce Shirudo",
        description="An open-source Linux runtime security patch protection for cloud servers",
        published_at_utc=AS_OF - timedelta(hours=10),
        event_at_utc=AS_OF - timedelta(hours=10),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.RSS, Platform.HACKERNEWS],
        resonance_count=2,
        tags=["Security"],
    )
    timeseries_ml = _repo(
        "repo:ghid:703",
        "ml-lab/tab-ts",
        "Machine learning deep learning time series forecasting and anomaly detection with PyTorch",
        stars=4_500.0,
        created_at=AS_OF - timedelta(hours=20),
        stars_24h=180.0,
    )
    factory_cv = _repo(
        "repo:ghid:704",
        "factory/aoi-trt",
        "Industrial vision defect detection and physical AI with TensorRT on assembly line",
        stars=800.0,
        created_at=AS_OF - timedelta(hours=12),
        stars_24h=95.0,
    )
    viral_untagged = _repo(
        "repo:ghid:705",
        "acme/serif-typeface",
        "Open-source expressive serif typeface and web font glyphs",
        stars=28_000.0,
        created_at=AS_OF - timedelta(days=200),
        stars_24h=620.0,
    )
    crypto_spam = _repo(
        "repo:ghid:706",
        "spam/airdrop-coin",
        "Cryptocurrency memecoin airdrop NFT wallet presale",
        stars=99_000.0,
        created_at=AS_OF - timedelta(hours=4),
        stars_24h=900.0,
    )

    ents = [llama_cpp, graph_rag, shirudo, timeseries_ml, factory_cv, viral_untagged, crypto_spam]
    compute_velocities(ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(ents)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)

    assert "edge_inference" in llama_cpp.matched_domains
    assert {"data_knowledge", "llm_foundation", "ai_agent"} <= set(graph_rag.matched_domains)
    assert "systems_devtools" in shirudo.matched_domains
    assert "ai_agent" not in shirudo.matched_domains
    assert "ml_dl_core" in timeseries_ml.matched_domains
    assert {"manufacturing_physical_ai", "multimodal_vision", "edge_inference"} <= set(
        factory_cv.matched_domains
    )

    # Industry-agnostic general trending repo enters Global Hot & Rising cleanly
    assert viral_untagged.matched_domains == []
    assert viral_untagged.primary_domain == "general_tech"
    assert viral_untagged.entity_id in {b.entity_id for b in boards["hot"]}
    assert viral_untagged.entity_id in {b.entity_id for b in boards["rising"]}

    # Crypto spam stays strictly excluded even with huge star metrics
    assert crypto_spam.is_excluded is True
    assert crypto_spam.entity_id not in {b.entity_id for lst in boards.values() for b in lst}


def test_global_boards_filter_non_tech_discussions() -> None:
    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)

    off_topic_hn = CanonicalEntity(
        entity_id="discussion:hn:8801",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=8801",
        title="72-hour fasting can reset your immune system, study shows",
        description="",
        published_at_utc=AS_OF - timedelta(hours=3),
        event_at_utc=AS_OF - timedelta(hours=3),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
        metrics={"points": 210.0, "num_comments": 95.0},
    )
    tech_hn = CanonicalEntity(
        entity_id="discussion:hn:8802",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=8802",
        title="Nfs2root: A 12-year-old pre-auth remote root in the Linux kernel NFS server",
        description="",
        published_at_utc=AS_OF - timedelta(hours=3),
        event_at_utc=AS_OF - timedelta(hours=3),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
        metrics={"points": 84.0, "num_comments": 18.0},
    )

    ents = [off_topic_hn, tech_hn]
    compute_velocities(ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(ents)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)

    latest_ids = {b.entity_id for b in boards["latest"]}
    hot_ids = {b.entity_id for b in boards["hot"]}
    assert "discussion:hn:8801" not in latest_ids
    assert "discussion:hn:8801" not in hot_ids
    assert "discussion:hn:8802" in latest_ids
    assert "discussion:hn:8802" in hot_ids


def test_polysemous_entity_grounding_and_multi_platform_community_scoring() -> None:
    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)

    # Counterexample 1: hits "agents" + "memory" + "skills" (45 raw pts in ai_agent), but non-tech!
    real_estate_polysemy = CanonicalEntity(
        entity_id="discussion:hn:9901",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=9901",
        title="Why top real estate agents rely on memory skills during house tours",
        description="Negotiation workflow and planning tips for property brokers.",
        published_at_utc=AS_OF - timedelta(hours=4),
        event_at_utc=AS_OF - timedelta(hours=4),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
        metrics={"points": 260.0, "num_comments": 110.0},
    )
    # Counterexample 2: hits "vision" + "visual" + "tracking" + "camera" in non-tech sports context
    eye_therapy_polysemy = CanonicalEntity(
        entity_id="article:url:eye9902",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://dev.to/health/eye-tracking-drills",
        title="Daily vision exercises for visual tracking and memory",
        description="Simple eye focus habits away from your desk.",
        published_at_utc=AS_OF - timedelta(hours=5),
        event_at_utc=AS_OF - timedelta(hours=5),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.DEVTO],
        metrics={"reactions": 90.0, "num_comments": 12.0},
    )
    # Positive 1: same words ("memory", "sandbox", "agents") grounded by "coding" + GitHub target!
    grounded_agent_disc = CanonicalEntity(
        entity_id="discussion:reddit:rd501",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://www.reddit.com/r/LocalLLaMA/comments/rd501/agent_sandbox/",
        target_url="https://github.com/acme/agent-sandbox",
        title="Memory sandbox for autonomous coding agents",
        description=" isolated Linux container runtime for local tool execution.",
        published_at_utc=AS_OF - timedelta(hours=4),
        event_at_utc=AS_OF - timedelta(hours=4),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.REDDIT],
        metrics={"points": 180.0, "num_comments": 45.0},
    )
    # Positive 2: DEV.to engineering benchmark with high reactions
    devto_rag = CanonicalEntity(
        entity_id="article:url:devto_rag1",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://dev.to/ai/graphrag-pgvector-benchmark",
        title="Hybrid GraphRAG with pgvector and Neo4j in production",
        description="Latency and recall evaluation across 1M technical documents.",
        published_at_utc=AS_OF - timedelta(hours=6),
        event_at_utc=AS_OF - timedelta(hours=6),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.DEVTO],
        tags=["rag", "postgres"],
        metrics={"reactions": 85.0, "num_comments": 14.0},
    )

    ents = [real_estate_polysemy, eye_therapy_polysemy, grounded_agent_disc, devto_rag]
    compute_velocities(ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(ents)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)

    assert real_estate_polysemy.domain_relevance == 0
    assert real_estate_polysemy.matched_domains == []
    assert eye_therapy_polysemy.domain_relevance == 0
    assert eye_therapy_polysemy.matched_domains == []

    assert "ai_agent" in grounded_agent_disc.matched_domains
    assert "data_knowledge" in devto_rag.matched_domains
    assert devto_rag.hotness_score > 50.0

    all_board_ids = {b.entity_id for lst in boards.values() for b in lst}
    assert "discussion:hn:9901" not in all_board_ids
    assert "article:url:eye9902" not in all_board_ids
    assert "discussion:reddit:rd501" in all_board_ids
    assert "article:url:devto_rag1" in all_board_ids

    hot_map = {b.entity_id: b for b in boards["hot"]}
    assert "Reddit 180 pts" in hot_map["discussion:reddit:rd501"].metric_summary
    assert "♥ 85 reactions" in hot_map["article:url:devto_rag1"].metric_summary


def test_eight_pillar_edge_ai_taxonomy_and_cybersecurity_exclusion() -> None:
    cfg = load_app_config(Path("config"))
    assert len(cfg.domains.domains) == 8
    assert "security_safety" not in cfg.domains.domains
    classifier = DomainClassifier(cfg.domains)

    qwen_model = CanonicalEntity(
        entity_id="model:hf:Qwen/Qwen3.8-27B",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/Qwen/Qwen3.8-27B",
        title="Qwen/Qwen3.8-27B",
        description="",
        tags=["transformers", "safetensors", "qwen3_5", "image-text-to-text"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
    )
    depth_model = CanonicalEntity(
        entity_id="model:hf:apple/DepthPro2",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/apple/DepthPro2",
        title="apple/DepthPro2",
        description="",
        tags=["depth-estimation", "metric-depth", "monocular-depth"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
    )
    tts_space = CanonicalEntity(
        entity_id="space:hf:Qwen/Qwen3-TTS",
        entity_type=EntityType.SPACE,
        canonical_url="https://huggingface.co/spaces/Qwen/Qwen3-TTS",
        title="Qwen/Qwen3-TTS",
        description="Text-to-speech full-duplex voice generation demo",
        tags=["gradio"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
    )
    sec_incident = CanonicalEntity(
        entity_id="discussion:hn:9910",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=9910",
        title="1Password Security Incident",
        description="Cybersecurity bug bounty and penetration testing incident report",
        published_at_utc=AS_OF - timedelta(hours=3),
        event_at_utc=AS_OF - timedelta(hours=3),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
        metrics={"points": 320.0, "num_comments": 95.0},
    )
    firecrawl_repo = _repo(
        "repo:ghid:9911",
        "firecrawl/firecrawl",
        (
            "Knowledge infrastructure to make agents smarter. "
            "Search and scrape web data into markdown."
        ),
        stars=90_000.0,
        created_at=AS_OF - timedelta(days=300),
    )
    smt_aoi = _repo(
        "repo:ghid:9912",
        "smt-ai/hermes-aoi-inspector",
        (
            "SMT automated optical inspection and thermal camera defect detection "
            "with IPC-HERMES and Modbus PLC integration"
        ),
        stars=420.0,
        created_at=AS_OF - timedelta(hours=10),
        stars_24h=75.0,
    )
    agent_workstation = _repo(
        "repo:ghid:9913",
        "workstation/pydantic-mcp-ui",
        (
            "Domain-native AI agent orchestrator built with Pydantic-AI, MCP tools, "
            "FastAPI desktop shell, and Playwright UI automation"
        ),
        stars=950.0,
        created_at=AS_OF - timedelta(days=3),
        stars_24h=140.0,
    )
    edge_gateway = _repo(
        "repo:ghid:9914",
        "edge/llama-lan-gateway",
        (
            "Desktop LLM and llama.cpp server LAN OpenAI-compatible gateway "
            "running GGUF quantized small language models offline"
        ),
        stars=680.0,
        created_at=AS_OF - timedelta(days=4),
        stars_24h=85.0,
    )

    ents = [
        qwen_model,
        depth_model,
        tts_space,
        sec_incident,
        firecrawl_repo,
        smt_aoi,
        agent_workstation,
        edge_gateway,
    ]
    compute_velocities(ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(ents)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)

    assert {"llm_foundation", "multimodal_vision"} <= set(qwen_model.matched_domains)
    assert "multimodal_vision" in depth_model.matched_domains
    assert "multimodal_vision" in tts_space.matched_domains
    assert sec_incident.is_excluded is True
    assert sec_incident.entity_id not in {b.entity_id for lst in boards.values() for b in lst}
    assert "data_knowledge" in firecrawl_repo.matched_domains
    assert {"manufacturing_physical_ai", "multimodal_vision"} <= set(smt_aoi.matched_domains)
    assert smt_aoi.manufacturing_score >= 60
    assert {"ai_agent", "systems_devtools"} <= set(agent_workstation.matched_domains)
    assert "edge_inference" in edge_gateway.matched_domains
    # Pure GGUF + llama.cpp without mfg_strong MUST stay below manufacturing threshold (<30)
    assert edge_gateway.manufacturing_score < 30


def test_hf_packaging_collapse_discussion_folding_and_spam_filter() -> None:
    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)

    base_model = CanonicalEntity(
        entity_id="model:hf:qwen/qwen4-35b-a3b",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/Qwen/Qwen4-35B-A3B",
        title="Qwen/Qwen4-35B-A3B",
        description="Task: text-generation | Library: transformers",
        tags=["transformers", "qwen4"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
        metrics={"likes": 1200.0},
    )
    gguf_1 = CanonicalEntity(
        entity_id="model:hf:unsloth/qwen4-35b-a3b-gguf",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF",
        title="unsloth/Qwen4-35B-A3B-GGUF",
        base_model="qwen/qwen4-35b-a3b",
        base_model_relation="quantized",
        description="Task: text-generation | Tags: gguf",
        tags=["gguf", "qwen4"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
        metrics={"likes": 850.0},
    )
    gguf_2 = CanonicalEntity(
        entity_id="model:hf:bartowski/qwen4-35b-a3b-gguf",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF",
        title="bartowski/Qwen4-35B-A3B-GGUF",
        base_model="qwen/qwen4-35b-a3b",
        base_model_relation="quantized",
        description="Task: text-generation | Tags: gguf",
        tags=["gguf", "qwen4"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
        metrics={"likes": 620.0},
    )
    gguf_hop2 = CanonicalEntity(
        entity_id="model:hf:openuncensored/qwen4-35b-a3b-uncensored-gguf",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/openuncensored/Qwen4-35B-A3B-Uncensored-GGUF",
        title="openuncensored/Qwen4-35B-A3B-Uncensored-GGUF",
        base_model="unsloth/qwen4-35b-a3b-gguf",
        base_model_relation="quantized",
        description="Task: text-generation | Tags: gguf",
        tags=["gguf", "qwen4"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
        metrics={"likes": 510.0},
    )
    gui_finetune = CanonicalEntity(
        entity_id="model:hf:steelmanlabs/dexter-1-0.8b",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/SteelmanLabs/Dexter-1-0.8B",
        title="SteelmanLabs/Dexter-1-0.8B",
        base_model="qwen/qwen4-35b-a3b",
        base_model_relation="finetune",
        description="GUI manipulator AI agent fine-tuned for computer use",
        tags=["ai agent", "gui agent"],
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
        metrics={"likes": 410.0},
    )
    side_hustle = _repo(
        "repo:ghid:9950",
        "spam/ai-money-maker-handbook",
        "AI副业赚钱大集合 make money with side hustle",
        stars=12000.0,
        created_at=AS_OF - timedelta(hours=5),
        stars_24h=950.0,
    )
    from tech_radar.models import EntityRelation

    rss_article = CanonicalEntity(
        entity_id="article:url:openai1",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://openai.com/news/astra",
        title="Introducing GPT-6.3 Astra",
        description="Reasoning model benchmark update",
        published_at_utc=AS_OF - timedelta(hours=3),
        event_at_utc=AS_OF - timedelta(hours=3),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.RSS, Platform.HACKERNEWS],
        resonance_count=2,
    )
    bound_hn = CanonicalEntity(
        entity_id="discussion:hn:5085",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=5085",
        target_url="https://openai.com/news/astra",
        title="Introducing GPT-6.3 Astra",
        published_at_utc=AS_OF - timedelta(hours=3),
        event_at_utc=AS_OF - timedelta(hours=3),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
        metrics={"points": 600.0},
        relations=[
            EntityRelation(
                source_entity_id="discussion:hn:5085",
                relation="discusses",
                target_entity_id="article:url:openai1",
            )
        ],
    )

    ents = [base_model, gguf_1, gguf_2, gguf_hop2, gui_finetune, side_hustle, rss_article, bound_hn]
    compute_velocities(ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(ents)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)
    hot_ids = [b.entity_id for b in boards["hot"]]

    # Canonical parent kept with variant_count=3 (incl 2-hop), clones collapsed, fine-tune kept!
    assert "model:hf:qwen/qwen4-35b-a3b" in hot_ids
    assert "model:hf:unsloth/qwen4-35b-a3b-gguf" not in hot_ids
    assert "model:hf:bartowski/qwen4-35b-a3b-gguf" not in hot_ids
    assert "model:hf:openuncensored/qwen4-35b-a3b-uncensored-gguf" not in hot_ids
    assert "model:hf:steelmanlabs/dexter-1-0.8b" in hot_ids
    assert base_model.variant_count == 3
    # Bound HN discussion folded when target article is already ranked on Hot!
    assert "article:url:openai1" in hot_ids
    assert "discussion:hn:5085" not in hot_ids
    # Side hustle excluded
    assert side_hustle.is_excluded is True
    assert "repo:ghid:9950" not in hot_ids


def test_v3_taxonomy_boundaries_nsfw_block_latest_cap_and_non_parrot_brief() -> None:
    from tech_radar.models import SignalTier
    from tech_radar.process.presenter import (
        build_deterministic_brief,
        build_deterministic_engineering_takeaway,
    )

    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)

    # 1. DeepSeek-V4.1-Flash with incidental image-text-to-text tag stays llm_foundation
    deepseek_model = CanonicalEntity(
        entity_id="model:hf:deepseek-ai/deepseek-v4.1-flash",
        entity_type=EntityType.MODEL,
        canonical_url="https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash",
        title="deepseek-ai/DeepSeek-V4.1-Flash",
        description="Task: image-text-to-text | Library: transformers | Open-weight reasoning LLM",
        tags=["image-text-to-text", "text-generation", "deepseek", "open-weight"],
        created_at_utc=AS_OF - timedelta(hours=10),
        published_at_utc=AS_OF - timedelta(hours=10),
        event_at_utc=AS_OF - timedelta(hours=10),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HUGGINGFACE],
        metrics={"likes": 1200.0},
    )
    # 2. NousResearch/hermes-agent grounds into ai_agent cleanly
    hermes_repo = _repo(
        "repo:ghid:8810",
        "NousResearch/hermes-agent",
        "Autonomous personal coding assistant with persistent memory",
        stars=45_000.0,
        created_at=AS_OF - timedelta(days=30),
        stars_24h=950.0,
    )
    # 3. Adult/NSFW spam repo is strictly excluded even with huge velocity
    nsfw_repo = _repo(
        "repo:ghid:8811",
        "spam/adult-hub",
        "成人内容 porn aggregator and NSFW collection",
        stars=8_000.0,
        created_at=AS_OF - timedelta(hours=5),
        stars_24h=800.0,
    )
    # 4. 5 fresh articles from same RSS author -> Latest top 25 caps at <= 2
    aws_articles = [
        CanonicalEntity(
            entity_id=f"article:url:aws-{i}",
            entity_type=EntityType.ARTICLE,
            canonical_url=f"https://aws.amazon.com/blogs/ml/post-{i}",
            title=f"Scaling LLM Inference with Bedrock Pattern {i}",
            zh_title=f"使用 Bedrock 扩展大模型推理模式 {i}",
            description="High-throughput inference serving benchmark on GPUs",
            authors=["AWS ML Blog"],
            published_at_utc=AS_OF - timedelta(hours=i + 1),
            event_at_utc=AS_OF - timedelta(hours=i + 1),
            activity_at_utc=AS_OF,
            last_seen_utc=AS_OF,
            platforms=[Platform.RSS],
        )
        for i in range(5)
    ]
    # 5. Generic systems repo with no special cues -> empty takeaway (no parrot slogan!)
    plain_repo = _repo(
        "repo:ghid:8812",
        "acme/tiny-cli",
        "Small developer command-line utility in Go",
        stars=120.0,
        created_at=AS_OF - timedelta(days=20),
    )

    ents = [deepseek_model, hermes_repo, nsfw_repo, plain_repo, *aws_articles]
    compute_velocities(ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(ents)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)

    assert deepseek_model.primary_domain == "llm_foundation"
    assert hermes_repo.primary_domain == "ai_agent"
    assert nsfw_repo.is_excluded is True
    assert "repo:ghid:8811" not in {b.entity_id for lst in boards.values() for b in lst}

    aws_in_latest = [b for b in boards["latest"] if b.entity_id.startswith("article:url:aws-")]
    assert len(aws_in_latest) <= 2

    # High-momentum core item reaches DEEP_EVAL even without HN
    assert hermes_repo.signal_tier == SignalTier.DEEP_EVAL

    # Zero AI-slop slogans: ordinary repos stay clean (""), only objective facts emit notes
    tk_hermes = build_deterministic_engineering_takeaway(hermes_repo, cfg.domains)
    tk_plain = build_deterministic_engineering_takeaway(plain_repo, cfg.domains)
    assert "聚焦" not in tk_hermes
    assert tk_plain == ""
    gpl_repo = hermes_repo.model_copy(
        update={"license_name": "GPL-3.0", "resonance_count": 2}
    )
    tk_gpl = build_deterministic_engineering_takeaway(gpl_repo, cfg.domains)
    assert "GPL-3.0 协议" in tk_gpl
    assert "跨 2 个平台讨论" in tk_gpl

    # Executive brief populates clickable must_read and theme_pulse
    brief = build_deterministic_brief(ents, boards, "2026-11-24", domains_cfg=cfg.domains)
    assert len(brief.must_read) >= 2
    assert len({m.entity_id for m in brief.must_read}) == len(brief.must_read)
    assert len(brief.theme_pulse) >= 1
    assert any("大模型推理模式" in m.title for m in brief.must_read if m.tag == "最新动态")


def test_cross_platform_hot_topics_official_lab_floor_and_hot_recency_balance() -> None:
    from tech_radar.adapters.translator import polish_technical_chinese
    from tech_radar.process.presenter import build_deterministic_brief
    from tech_radar.process.topics import detect_hot_topics

    cfg = load_app_config(Path("config"))
    classifier = DomainClassifier(cfg.domains)

    # Simulate a brand-new cross-platform product launch ("VortexOS") without hardcoding
    official_launch = CanonicalEntity(
        entity_id="article:url:lab-vortex",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://openai.com/index/meet-vortexos",
        title="Meet VortexOS",
        description="Real-time voice control and screen control desktop companion.",
        authors=["OpenAI News"],
        published_at_utc=AS_OF - timedelta(hours=36),
        event_at_utc=AS_OF - timedelta(hours=36),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.RSS],
        is_frontier_source=True,
    )
    zh_news = CanonicalEntity(
        entity_id="article:url:qbit-vortex",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://www.qbitai.com/vortexos-reverse",
        title="OpenAI VortexOS刚发就被逆向！GitHub光速冲上万星",
        description="实测 VortexOS 实时操控电脑表现",
        authors=["QbitAI 量子位"],
        published_at_utc=AS_OF - timedelta(hours=14),
        event_at_utc=AS_OF - timedelta(hours=14),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.RSS],
    )
    hn_hit = CanonicalEntity(
        entity_id="discussion:hn:99101",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=99101",
        title="OpenVortex – Open-source alternative to OpenAI VortexOS",
        description="",
        published_at_utc=AS_OF - timedelta(hours=16),
        event_at_utc=AS_OF - timedelta(hours=16),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS],
        metrics={"points": 412.0, "num_comments": 106.0},
    )
    v2ex_hit = CanonicalEntity(
        entity_id="discussion:v2ex:99102",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://www.v2ex.com/t/99102",
        title="VortexOS 成功操作微信，大家体验如何？",
        description="实测语音操控",
        published_at_utc=AS_OF - timedelta(hours=12),
        event_at_utc=AS_OF - timedelta(hours=12),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.V2EX],
        metrics={"points": 55.0},
    )
    viral_repo = _repo(
        "repo:ghid:99103",
        "dev/vortex-clone",
        "The #1 open-source alternative to OpenAI VortexOS. Real-time voice control.",
        stars=18_500.0,
        created_at=AS_OF - timedelta(hours=48),
    )
    # 8-year-old evergreen repo with 45k stars & low daily velocity
    ancient_repo = _repo(
        "repo:ghid:99104",
        "org/ancient-db",
        "Distributed ClickHouse style analytical database in C++",
        stars=45_000.0,
        created_at=AS_OF - timedelta(days=2500),
    )
    # Single-platform mentions must NOT trigger a cross-platform HotTopic
    single_plat_repos = [
        _repo(
            f"repo:ghid:9920{i}",
            f"org/lonetok-{i}",
            "Standalone utility for Zylophonex rendering",
            stars=400.0,
            created_at=AS_OF - timedelta(hours=20),
        )
        for i in range(4)
    ]
    # Non-tech dual-platform webcomic / consumer post (res=2, rel=0) must NOT enter Hot
    xkcd_disc = CanonicalEntity(
        entity_id="discussion:hn:99301",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=99301",
        target_url="https://xkcd.com/3338/",
        title="Internet Friends",
        description="",
        published_at_utc=AS_OF - timedelta(hours=6),
        event_at_utc=AS_OF - timedelta(hours=6),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS, Platform.LOBSTERS],
        resonance_count=2,
        metrics={"points": 320.0},
    )
    phone_disc = CanonicalEntity(
        entity_id="discussion:hn:99302",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://news.ycombinator.com/item?id=99302",
        target_url="https://www.ownyourphone.org/",
        title="Own Your Phone Initiative",
        description="",
        published_at_utc=AS_OF - timedelta(hours=6),
        event_at_utc=AS_OF - timedelta(hours=6),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.HACKERNEWS, Platform.LOBSTERS],
        resonance_count=2,
        metrics={"points": 600.0},
    )

    ents = [
        official_launch,
        zh_news,
        hn_hit,
        v2ex_hit,
        viral_repo,
        ancient_repo,
        xkcd_disc,
        phone_disc,
        *single_plat_repos,
    ]
    compute_velocities(ents, [], [], AS_OF, cfg.scoring)
    classifier.classify(ents)
    hot_topics = detect_hot_topics(ents, AS_OF)
    compute_hotness_and_frontier(ents, classifier, AS_OF, cfg.scoring, hot_topics=hot_topics)
    boards = build_boards_and_tiers(ents, AS_OF, cfg.scoring)

    assert len(hot_topics) >= 1
    assert hot_topics[0].topic == "VortexOS"
    assert hot_topics[0].platform_count == 4
    assert hot_topics[0].entity_count == 5
    # Generic company/tech tokens & single-platform tokens MUST NOT be flagged
    detected_names = {t.topic.lower() for t in hot_topics}
    assert "openai" not in detected_names
    assert "zylophonex" not in detected_names

    hot_ids = [b.entity_id for b in boards["hot"]]
    latest_ids = [b.entity_id for b in boards["latest"]]
    future_ids = [b.entity_id for b in boards["future"]]

    # Official lab launch, breaking Chinese news, HN hit, V2EX thread, and viral repo all surface!
    assert "article:url:lab-vortex" in hot_ids
    assert "article:url:lab-vortex" in latest_ids
    assert "article:url:lab-vortex" in future_ids
    assert "article:url:qbit-vortex" in latest_ids
    assert "discussion:hn:99101" in hot_ids
    assert "discussion:v2ex:99102" in hot_ids
    # Fresh 18.5k-star viral breakout & 412-pt HN hit outrank 8-year-old evergreen repo on Hot
    assert hot_ids.index("repo:ghid:99103") < hot_ids.index("repo:ghid:99104")
    assert hot_ids.index("discussion:hn:99101") < hot_ids.index("repo:ghid:99104")
    # Non-tech dual-platform xkcd / consumer phone petition stay out of global boards
    assert xkcd_disc.is_excluded is True
    assert "discussion:hn:99301" not in hot_ids
    assert "discussion:hn:99302" not in hot_ids

    # Deterministic brief highlights #1 cross-platform hot topic
    brief = build_deterministic_brief(
        ents, boards, "2026-11-24", domains_cfg=cfg.domains, hot_topics=hot_topics
    )
    assert any("VortexOS" in h for h in brief.highlights)
    assert any(m.tag == "全网热议" for m in brief.must_read)

    # Translation polish protects Skydive product name & fixes common MT glitches
    assert polish_technical_chinese("认识跳伞") == "OpenAI 发布 Skydive"
    assert polish_technical_chinese("将装备智能用于任何型号的培训管道") == (
        "将具身智能用于任意模型的训练流程"
    )

    # Cross-host HN<->RSS merging (e.g. blog.google vs deepmind.google) & release note extraction
    from tech_radar.adapters.content_enricher import (
        extract_readme_structured,
        synthesize_local_structured,
    )
    from tech_radar.models import RawRecord
    from tech_radar.process.identity import resolve_identities

    dm_rec = RawRecord(
        source_name="rss_feeds",
        platform=Platform.RSS,
        entity_type=EntityType.ARTICLE,
        source_record_id="dm-gemini-live",
        title=(
            "Pushing the frontier of natural conversations with "
            "Gemini Live 1 and Gemini Live Duplex 1"
        ),
        url="https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1",
        description="Google introduces Gemini Live 1 for real-time full-duplex audio and video.",
        authors=["Google DeepMind"],
        published_at_utc=AS_OF - timedelta(hours=3),
        fetched_at_utc=AS_OF,
        is_frontier_source=True,
    )
    hn_rec = RawRecord(
        source_name="hackernews",
        platform=Platform.HACKERNEWS,
        entity_type=EntityType.DISCUSSION,
        source_record_id="50925298",
        hn_story_id="50925298",
        title="Gemini Live 1 and Gemini Live Duplex 1",
        url="https://news.ycombinator.com/item?id=50925298",
        target_url="https://blog.google/innovation-and-ai/gemini-live-duplex-1/",
        published_at_utc=AS_OF - timedelta(hours=2),
        fetched_at_utc=AS_OF,
        metrics={"points": 220.0, "num_comments": 91.0},
    )
    ident_res = resolve_identities([dm_rec, hn_rec], {}, AS_OF)
    dm_ent = next(e for e in ident_res.entities if e.entity_type == EntityType.ARTICLE)
    assert dm_ent.resonance_count == 2
    assert any(ev.points == 220 for ev in dm_ent.community_evidence)

    # Boilerplate compatibility / meetup / byline rejection + GitHub release note extraction
    readme_ctx = extract_readme_structured(
        "These artifacts are compatible with Hugging Face Transformers, vLLM, and SGLang.\n\n"
        "ClickHouse Meetup - Seattle: Real-time analytics in production - Nov 19, 2026.\n\n"
        "Qwen4-35B-A3B is a sparse MoE language model built on hybrid linear "
        "and sparse attention.\n"
    )
    assert "sparse MoE" in readme_ctx.overview
    assert "compatible with" not in readme_ctx.overview.lower()

    rel_ent = CanonicalEntity(
        entity_id="article:url:ollama-rel",
        entity_type=EntityType.ARTICLE,
        canonical_url="https://github.com/ollama/ollama/releases/tag/v0.40.23",
        title="ollama/ollama 发布 v0.40.23",
        description=(
            "What's Changed Features Nemotron 3.5 Decision 8B is now supported locally in Ollama "
            "by @dev in #16521. Full Changelog: https://github.com/ollama/ollama/compare/v1...v2"
        ),
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.RSS],
    )
    rel_ctx = synthesize_local_structured(rel_ent)
    assert "Nemotron 3.5 Decision 8B" in rel_ctx.overview
    assert "#16521" not in rel_ctx.overview
