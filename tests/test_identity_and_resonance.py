"""Offline tests for entity identity, slug->ghid upgrades, conflicts, and resonance."""

from __future__ import annotations

import random
from datetime import UTC, datetime, timedelta
from pathlib import Path

from tech_radar.config import load_app_config
from tech_radar.models import (
    EntityType,
    Platform,
    RawRecord,
)
from tech_radar.process.identity import resolve_identities
from tech_radar.process.velocity import compute_velocities
from tech_radar.storage.checkpoint import import_checkpoint, stage_checkpoint
from tech_radar.storage.sqlite_store import SqliteStore

AS_OF = datetime(2026, 11, 24, 4, 0, tzinfo=UTC)


def test_two_papers_same_repo_are_not_merged() -> None:
    p1 = RawRecord(
        source_name="huggingface_papers",
        platform=Platform.HUGGINGFACE,
        entity_type=EntityType.PAPER,
        source_record_id="2611.10001",
        title="Paper One on vLLM",
        url="https://huggingface.co/papers/2611.10001",
        arxiv_id="2611.10001",
        linked_github_url="https://github.com/vllm-project/vllm",
        published_at_utc=AS_OF - timedelta(hours=5),
        fetched_at_utc=AS_OF,
        metrics={"upvotes": 20},
    )
    p2 = RawRecord(
        source_name="huggingface_papers",
        platform=Platform.HUGGINGFACE,
        entity_type=EntityType.PAPER,
        source_record_id="2611.10002",
        title="Paper Two also referencing vLLM",
        url="https://huggingface.co/papers/2611.10002",
        arxiv_id="2611.10002",
        linked_github_url="https://github.com/vllm-project/vllm",
        published_at_utc=AS_OF - timedelta(hours=4),
        fetched_at_utc=AS_OF,
        metrics={"upvotes": 35},
    )
    repo = RawRecord(
        source_name="github_rising",
        platform=Platform.GITHUB,
        entity_type=EntityType.REPO,
        source_record_id="777",
        title="vllm-project/vllm",
        url="https://github.com/vllm-project/vllm",
        github_id=777,
        github_slug="vllm-project/vllm",
        created_at_utc=AS_OF - timedelta(days=10),
        fetched_at_utc=AS_OF,
        metrics={"stars_total": 45000},
    )
    res = resolve_identities([p1, p2, repo], {}, AS_OF)
    ids = {e.entity_id for e in res.entities}
    assert ids == {"paper:arxiv:2611.10001", "paper:arxiv:2611.10002", "repo:ghid:777"}
    assert len(res.relations) == 2
    assert all(r.target_entity_id == "repo:ghid:777" for r in res.relations)


def test_independent_platform_resonance_and_hn_evidence() -> None:
    # Paper on arxiv+HF+HN, X post across 3 channels, repo across 2 GH channels
    recs = [
        RawRecord(
            source_name="arxiv",
            platform=Platform.ARXIV,
            entity_type=EntityType.PAPER,
            source_record_id="2611.12345",
            title="Industrial Vision Foundation Model",
            url="https://arxiv.org/abs/2611.12345v2",
            arxiv_id="2611.12345",
            arxiv_version=2,
            published_at_utc=AS_OF - timedelta(days=10),
            fetched_at_utc=AS_OF,
        ),
        RawRecord(
            source_name="huggingface_papers",
            platform=Platform.HUGGINGFACE,
            entity_type=EntityType.PAPER,
            source_record_id="2611.12345",
            title="Industrial Vision Foundation Model",
            url="https://huggingface.co/papers/2611.12345",
            arxiv_id="2611.12345",
            published_at_utc=AS_OF - timedelta(days=2),
            fetched_at_utc=AS_OF,
            metrics={"upvotes": 50},
        ),
        RawRecord(
            source_name="hackernews",
            platform=Platform.HACKERNEWS,
            entity_type=EntityType.DISCUSSION,
            source_record_id="991",
            title="Show HN: Industrial Vision Foundation Model",
            url="https://news.ycombinator.com/item?id=991",
            target_url="https://arxiv.org/abs/2611.12345?utm_source=hn",
            hn_story_id="991",
            published_at_utc=AS_OF - timedelta(hours=6),
            fetched_at_utc=AS_OF,
            metrics={"points": 210, "num_comments": 42},
        ),
        RawRecord(
            source_name="github_trending",
            platform=Platform.GITHUB,
            entity_type=EntityType.REPO,
            source_record_id="org/vision-edge",
            title="org/vision-edge",
            url="https://github.com/org/vision-edge",
            github_slug="org/vision-edge",
            fetched_at_utc=AS_OF,
            metrics={"stars_total": 400, "stars_24h": 55},
        ),
        RawRecord(
            source_name="github_rising",
            platform=Platform.GITHUB,
            entity_type=EntityType.REPO,
            source_record_id="888",
            title="org/vision-edge",
            url="https://github.com/org/vision-edge",
            github_id=888,
            github_slug="org/vision-edge",
            created_at_utc=AS_OF - timedelta(days=5),
            fetched_at_utc=AS_OF,
            metrics={"stars_total": 410},
        ),
        RawRecord(
            source_name="x_api_v2",
            platform=Platform.X,
            entity_type=EntityType.POST,
            source_record_id="555",
            title="Edge AI post",
            url="https://x.com/u/status/555",
            x_tweet_id="555",
            fetched_at_utc=AS_OF,
        ),
        RawRecord(
            source_name="x_tavily",
            platform=Platform.X,
            entity_type=EntityType.POST,
            source_record_id="555",
            title="Edge AI post",
            url="https://x.com/u/status/555",
            x_tweet_id="555",
            fetched_at_utc=AS_OF,
        ),
        RawRecord(
            source_name="x_custom_rss",
            platform=Platform.X,
            entity_type=EntityType.POST,
            source_record_id="555",
            title="Edge AI post",
            url="https://x.com/u/status/555",
            x_tweet_id="555",
            fetched_at_utc=AS_OF,
        ),
        RawRecord(
            source_name="BlogA",
            platform=Platform.RSS,
            entity_type=EntityType.ARTICLE,
            source_record_id="a1",
            title="OpenAI releases next-generation industrial vision tool",
            url="https://example.com/a1?utm_source=x",
            fetched_at_utc=AS_OF,
        ),
        RawRecord(
            source_name="BlogB",
            platform=Platform.RSS,
            entity_type=EntityType.ARTICLE,
            source_record_id="a2",
            title="OpenAI releases next-generation industrial vision tool",
            url="https://other.example.org/a2",
            fetched_at_utc=AS_OF,
        ),
    ]

    res1 = resolve_identities(recs, {}, AS_OF)
    shuffled = list(recs)
    random.Random(42).shuffle(shuffled)
    res2 = resolve_identities(shuffled, {}, AS_OF)

    # Order-independent exact equality
    assert [e.model_dump() for e in res1.entities] == [e.model_dump() for e in res2.entities]

    by_id = {e.entity_id: e for e in res1.entities}
    paper = by_id["paper:arxiv:2611.12345"]
    assert paper.resonance_count == 3  # arxiv + huggingface + hackernews
    assert paper.published_at_utc == AS_OF - timedelta(days=10)  # earliest v1 kept!
    assert len(paper.community_evidence) == 1
    assert "discussion:hn:991" in by_id  # HN discussion preserved separately

    repo = by_id["repo:ghid:888"]
    assert repo.resonance_count == 1  # Trending + Rising both GitHub -> 1 vote!
    assert repo.metrics["stars_total"] == 410.0
    assert repo.metrics["stars_24h"] == 55.0

    xpost = by_id["post:x:555"]
    assert xpost.resonance_count == 1  # 3 X adapters -> 1 vote!

    articles = [e for e in res1.entities if e.entity_type == EntityType.ARTICLE]
    assert len(articles) == 2
    assert articles[1].entity_id in articles[0].near_duplicate_ids


def test_slug_to_ghid_upgrade_across_checkpoint_and_slug_reuse_rejection(tmp_path: Path) -> None:
    cfg = load_app_config(Path("config"))
    t1 = AS_OF - timedelta(hours=48)
    cp_path = tmp_path / "metrics_checkpoint.json"
    db1_path = tmp_path / "run1.db"

    # Run 1: slug-only Trending sees acme/vision-inspector with 100 stars
    rec_t1 = RawRecord(
        source_name="github_trending",
        platform=Platform.GITHUB,
        entity_type=EntityType.REPO,
        source_record_id="acme/vision-inspector",
        title="acme/vision-inspector",
        url="https://github.com/acme/vision-inspector",
        github_slug="acme/vision-inspector",
        fetched_at_utc=t1,
        metrics={"stars_total": 100.0},
    )
    id1 = resolve_identities([rec_t1], {}, t1)
    assert id1.entities[0].entity_id == "repo:slug:acme/vision-inspector"

    with SqliteStore(db1_path) as s1:
        s1.commit_run_state(
            run_id="r1",
            started_at_utc=t1,
            entities=id1.entities,
            alias_updates=id1.alias_updates,
            slug_upgrades=id1.slug_upgrades,
            relations=id1.relations,
            observations=id1.observations,
            source_runs=[],
        )
        stage_checkpoint(
            entities_meta=s1.load_entity_checkpoint_meta(),
            aliases=s1.load_all_aliases_flat(),
            observations=s1.load_observations(),
            protected_entity_ids={"repo:slug:acme/vision-inspector"},
            as_of_utc=t1,
            retention_days=30,
            max_entities=2000,
            max_bytes=262144,
            tmp_path=cp_path,
        )

    # Delete DB -> simulate stateless CI hydrating ONLY from checkpoint!
    db2_path = tmp_path / "run2_stateless.db"
    with SqliteStore(db2_path) as s2:
        import_checkpoint(s2, cp_path)
        aliases = s2.load_aliases()
        prior_obs = s2.load_observations()

        # Run 2: Search API sees numeric ghid=5050 with 160 stars -> 30.0 stars/day!
        rec_t2 = RawRecord(
            source_name="github_rising",
            platform=Platform.GITHUB,
            entity_type=EntityType.REPO,
            source_record_id="5050",
            title="acme/vision-inspector",
            url="https://github.com/acme/vision-inspector",
            github_id=5050,
            github_slug="acme/vision-inspector",
            created_at_utc=t1 - timedelta(days=3),
            fetched_at_utc=AS_OF,
            metrics={"stars_total": 160.0},
        )
        id2 = resolve_identities([rec_t2], aliases, AS_OF)
        assert len(id2.slug_upgrades) == 1
        assert id2.entities[0].entity_id == "repo:ghid:5050"
        compute_velocities(id2.entities, prior_obs, id2.slug_upgrades, AS_OF, cfg.scoring)
        assert id2.entities[0].velocity.net_rate_per_day == 30.0

        # Persist upgraded state then test SLUG REUSE CONFLICT (new ghid=9999)
        s2.commit_run_state(
            run_id="r2",
            started_at_utc=AS_OF,
            entities=id2.entities,
            alias_updates=id2.alias_updates,
            slug_upgrades=id2.slug_upgrades,
            relations=id2.relations,
            observations=id2.observations,
            source_runs=[],
        )

        # Also test repo rename (same ghid=5050 renamed to acme-ai/vision-inspector) keeps history!
        t3 = AS_OF + timedelta(hours=24)
        rec_renamed = RawRecord(
            source_name="github_rising",
            platform=Platform.GITHUB,
            entity_type=EntityType.REPO,
            source_record_id="5050",
            title="acme-ai/vision-inspector",
            url="https://github.com/acme-ai/vision-inspector",
            github_id=5050,
            github_slug="acme-ai/vision-inspector",
            created_at_utc=t1 - timedelta(days=3),
            fetched_at_utc=t3,
            metrics={"stars_total": 200.0},
        )
        rec_hijack_slug = RawRecord(
            source_name="github_rising",
            platform=Platform.GITHUB,
            entity_type=EntityType.REPO,
            source_record_id="9999",
            title="acme/vision-inspector",
            url="https://github.com/acme/vision-inspector",
            github_id=9999,
            github_slug="acme/vision-inspector",
            created_at_utc=t3 - timedelta(hours=2),
            fetched_at_utc=t3,
            metrics={"stars_total": 50.0},
        )
        id3 = resolve_identities([rec_renamed, rec_hijack_slug], s2.load_aliases(), t3)
        assert any("slug_reuse_conflict" in c for c in id3.conflicts)
        compute_velocities(id3.entities, s2.load_observations(), id3.slug_upgrades, t3, cfg.scoring)
        by_id3 = {e.entity_id: e for e in id3.entities}
        assert by_id3["repo:ghid:5050"].velocity.net_rate_per_day == 40.0  # 160 -> 200 in 24h!
        assert by_id3["repo:ghid:9999"].velocity.status.value == "unknown"


def test_bidirectional_paper_repo_resonance_and_hf_lineage() -> None:
    paper = RawRecord(
        source_name="huggingface_papers",
        platform=Platform.HUGGINGFACE,
        entity_type=EntityType.PAPER,
        source_record_id="2612.88888",
        title="Edge Defect Vision",
        url="https://huggingface.co/papers/2612.88888",
        arxiv_id="2612.88888",
        linked_github_url="https://github.com/org/edge-defect/tree/main",
        published_at_utc=AS_OF - timedelta(hours=6),
        fetched_at_utc=AS_OF,
        metrics={"upvotes": 42},
    )
    repo = RawRecord(
        source_name="github_rising",
        platform=Platform.GITHUB,
        entity_type=EntityType.REPO,
        source_record_id="77001",
        title="org/edge-defect",
        url="https://github.com/org/edge-defect",
        github_id=77001,
        github_slug="org/edge-defect",
        created_at_utc=AS_OF - timedelta(days=2),
        fetched_at_utc=AS_OF,
        metrics={"stars_total": 350.0, "forks": 24.0},
    )
    gguf_clone = RawRecord(
        source_name="huggingface_models",
        platform=Platform.HUGGINGFACE,
        entity_type=EntityType.MODEL,
        source_record_id="unsloth/qwen4-35b-a3b-gguf",
        title="unsloth/Qwen4-35B-A3B-GGUF",
        url="https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF",
        hf_model_id="unsloth/qwen4-35b-a3b-gguf",
        tags=["gguf", "base_model:quantized:Qwen/Qwen4-35B-A3B"],
        fetched_at_utc=AS_OF,
        metrics={"likes": 120.0},
    )
    task_finetune = RawRecord(
        source_name="huggingface_models",
        platform=Platform.HUGGINGFACE,
        entity_type=EntityType.MODEL,
        source_record_id="steelmanlabs/dexter-1-0.8b",
        title="SteelmanLabs/Dexter-1-0.8B",
        url="https://huggingface.co/SteelmanLabs/Dexter-1-0.8B",
        hf_model_id="steelmanlabs/dexter-1-0.8b",
        tags=["transformers", "base_model:finetune:Qwen/Qwen4-35B-A3B"],
        fetched_at_utc=AS_OF,
        metrics={"likes": 90.0},
    )
    res = resolve_identities([paper, repo, gguf_clone, task_finetune], {}, AS_OF)
    by_id = {e.entity_id: e for e in res.entities}
    target_repo = by_id["repo:ghid:77001"]
    assert target_repo.slug_alias == "repo:slug:org/edge-defect"
    assert target_repo.resonance_count == 2
    assert Platform.HUGGINGFACE in target_repo.platforms
    assert any(
        r.relation == "referenced_by_paper" and r.target_entity_id == "paper:arxiv:2612.88888"
        for r in target_repo.relations
    )
    assert by_id["model:hf:unsloth/qwen4-35b-a3b-gguf"].base_model == "qwen/qwen4-35b-a3b"
    assert by_id["model:hf:unsloth/qwen4-35b-a3b-gguf"].base_model_relation == "quantized"
    assert by_id["model:hf:steelmanlabs/dexter-1-0.8b"].base_model == "qwen/qwen4-35b-a3b"
    assert by_id["model:hf:steelmanlabs/dexter-1-0.8b"].base_model_relation == "finetune"
    # Non-cumulative metrics (e.g. forks) are excluded from checkpoint observations
    assert all(obs.metric_name != "forks" for obs in res.observations)
