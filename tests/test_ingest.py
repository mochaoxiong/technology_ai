"""Offline tests for all source ingest collectors."""

from __future__ import annotations

import json
from datetime import UTC, datetime

import httpx

from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.config import (
    ArxivConfig,
    DevToConfig,
    ExternalHotlistConfig,
    ExternalHotlistEndpointConfig,
    GitHubQueryConfig,
    GitHubRisingConfig,
    GitHubTrendingConfig,
    HackerNewsConfig,
    LobstersConfig,
    RedditConfig,
    RssFeedItemConfig,
    RssFeedsConfig,
    SimpleEndpointConfig,
    V2exHotConfig,
    XSourceConfig,
)
from tech_radar.ingest.arxiv import ArxivCollector
from tech_radar.ingest.community import (
    ExternalHotlistCollector,
    LobstersCollector,
    V2exHotCollector,
)
from tech_radar.ingest.devto import DevToCollector
from tech_radar.ingest.github_rising import GitHubRisingCollector
from tech_radar.ingest.github_trending import GitHubTrendingCollector
from tech_radar.ingest.hackernews import HackerNewsCollector
from tech_radar.ingest.huggingface import (
    HuggingFaceModelsCollector,
    HuggingFacePapersCollector,
    HuggingFaceSpacesCollector,
)
from tech_radar.ingest.reddit import RedditCollector
from tech_radar.ingest.rss_feeds import RssFeedsCollector
from tech_radar.ingest.x_collector import XCollector
from tech_radar.models import EntityType, Platform, RawRecord, SourceStatus
from tech_radar.process.identity import resolve_identities

AS_OF = datetime(2026, 11, 24, 4, 0, tzinfo=UTC)


def _pub_resolver(_host: str, _port: int) -> list[str]:
    return ["93.184.216.34"]


def _make_client(handler) -> PublicFetchClient:
    return PublicFetchClient(
        resolver=_pub_resolver,
        transport=httpx.MockTransport(handler),
        max_retries=0,
    )


def test_github_trending_daily_weekly_and_schema_changed() -> None:
    daily_html = """
    <html><body><main>
    <article class="Box-row">
      <h2><a href="/industrial-ai/defect-vision">industrial-ai / defect-vision</a></h2>
      <p>Industrial surface defect detection with TensorRT</p>
      <span itemprop="programmingLanguage">Python</span>
      <a href="/industrial-ai/defect-vision/stargazers">1,250</a>
      <a href="/industrial-ai/defect-vision/forks">140</a>
      <span class="d-inline-block float-sm-right">210 stars today</span>
    </article>
    </main></body></html>
    """
    weekly_html = """
    <html><body><main>
    <article class="Box-row">
      <h2><a href="/industrial-ai/defect-vision">industrial-ai / defect-vision</a></h2>
      <p>Industrial surface defect detection with TensorRT</p>
      <a href="/industrial-ai/defect-vision/stargazers">1,250</a>
      <span class="d-inline-block float-sm-right">840 stars this week</span>
    </article>
    </main></body></html>
    """

    def handler(req: httpx.Request) -> httpx.Response:
        if "since=daily" in str(req.url):
            return httpx.Response(200, text=daily_html)
        return httpx.Response(200, text=weekly_html)

    col = GitHubTrendingCollector(
        _make_client(handler),
        GitHubTrendingConfig(since=["daily", "weekly"], languages=[""]),
    )
    res = col.collect(AS_OF)
    assert res.status == SourceStatus.OK
    assert len(res.records) == 1
    rec = res.records[0]
    assert rec.github_slug == "industrial-ai/defect-vision"
    assert rec.metrics["stars_total"] == 1250.0
    assert rec.metrics["stars_24h"] == 210.0
    assert rec.metrics["stars_7d"] == 840.0

    # Schema changed counterexample: HTTP 200 without Box-row
    bad_col = GitHubTrendingCollector(
        _make_client(lambda _r: httpx.Response(200, text="<html><main>Changed DOM</main></html>")),
        GitHubTrendingConfig(since=["daily"], languages=[""]),
    )
    bad_res = bad_col.collect(AS_OF)
    assert bad_res.status == SourceStatus.SCHEMA_CHANGED


def test_github_rising_partial_and_rate_limited() -> None:
    payload = {
        "incomplete_results": True,
        "items": [
            {
                "id": 99001,
                "full_name": "factory-lab/opcua-agent",
                "html_url": "https://github.com/factory-lab/opcua-agent",
                "description": "OPC-UA edge predictive maintenance",
                "language": "Rust",
                "stargazers_count": 320,
                "forks_count": 18,
                "created_at": "2026-11-22T10:00:00Z",
                "pushed_at": "2026-11-24T01:00:00Z",
                "topics": ["manufacturing", "opc-ua"],
                "license": {"spdx_id": "Apache-2.0"},
                "private": False,
            }
        ],
    }
    col = GitHubRisingCollector(
        _make_client(lambda _r: httpx.Response(200, json=payload)),
        GitHubRisingConfig(queries=[GitHubQueryConfig(name="manufacturing", q="opc-ua")]),
    )
    res = col.collect(AS_OF)
    assert res.status == SourceStatus.PARTIAL
    assert len(res.records) == 1
    assert res.records[0].github_id == 99001

    rl_col = GitHubRisingCollector(
        _make_client(lambda _r: httpx.Response(429, text="rate limit exceeded")),
        GitHubRisingConfig(queries=[GitHubQueryConfig(name="ai", q="llm")]),
    )
    assert rl_col.collect(AS_OF).status == SourceStatus.RATE_LIMITED


def test_huggingface_papers_and_models() -> None:
    papers_json = [
        {
            "publishedAt": "2026-11-23T08:00:00Z",
            "paper": {
                "id": "2611.09999v1",
                "title": "Industrial VLM Inspection",
                "ai_summary": "Defect segmentation on factory lines",
                "publishedAt": "2026-11-23T08:00:00Z",
                "upvotes": 44,
                "githubRepo": "https://github.com/vision-org/ind-vlm",
                "ai_keywords": ["industrial vision", "vlm"],
                "authors": [{"name": "Alice"}],
            },
        }
    ]
    models_json = [
        {
            "id": "org/edge-vlm-7b",
            "likes": 250,
            "downloads": 9000,
            "trendingScore": 88.5,
            "private": False,
            "tags": ["vision"],
            "pipeline_tag": "image-text-to-text",
            "library_name": "transformers",
            "createdAt": "2026-11-21T00:00:00Z",
        },
        {
            "id": "secret/internal-model",
            "likes": 999,
            "private": True,
            "createdAt": "2026-11-21T00:00:00Z",
        },
    ]
    p_res = HuggingFacePapersCollector(
        _make_client(lambda _r: httpx.Response(200, json=papers_json)),
        SimpleEndpointConfig(url="https://huggingface.co/api/daily_papers"),
    ).collect(AS_OF)
    assert p_res.status == SourceStatus.OK
    assert p_res.records[0].arxiv_id == "2611.09999"
    assert p_res.records[0].linked_github_url == "https://github.com/vision-org/ind-vlm"

    m_res = HuggingFaceModelsCollector(
        _make_client(lambda _r: httpx.Response(200, json=models_json)),
        SimpleEndpointConfig(url="https://huggingface.co/api/models"),
    ).collect(AS_OF)
    assert m_res.status == SourceStatus.OK
    assert len(m_res.records) == 2
    assert m_res.records[1].is_private is True


def test_hackernews_arxiv_spacing_and_rss_html_rejection() -> None:
    hn_json = {
        "hits": [
            {
                "objectID": "42001",
                "title": "High-speed PCB defect detection with ONNX",
                "url": "https://arxiv.org/abs/2611.09999v2",
                "author": "bob",
                "points": 180,
                "num_comments": 45,
                "created_at": "2026-11-24T01:00:00Z",
            }
        ]
    }
    hn_res = HackerNewsCollector(
        _make_client(lambda _r: httpx.Response(200, json=hn_json)),
        HackerNewsConfig(),
    ).collect(AS_OF)
    assert hn_res.status in {SourceStatus.OK, SourceStatus.PARTIAL}
    assert hn_res.records[0].hn_story_id == "42001"

    # arXiv single-connection >= 3.1s spacing check via mock clock
    atom_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <feed xmlns="http://www.w3.org/2005/Atom">
      <entry>
        <id>http://arxiv.org/abs/2611.09999v2</id>
        <published>2026-11-23T08:00:00Z</published>
        <updated>2026-11-24T02:00:00Z</updated>
        <title>Industrial VLM Inspection</title>
        <summary>Edge vision inspection paper</summary>
        <author><name>Alice</name></author>
        <category term="cs.CV"/>
      </entry>
    </feed>"""
    now_t = [100.0]
    sleeps: list[float] = []

    def fake_clock() -> float:
        return now_t[0]

    def fake_sleep(sec: float) -> None:
        sleeps.append(sec)
        now_t[0] += sec

    arxiv_col = ArxivCollector(
        _make_client(lambda _r: httpx.Response(200, content=atom_xml.encode("utf-8"))),
        ArxivConfig(categories=["cs.CV", "cs.RO"], min_interval_seconds=3.1),
        clock=fake_clock,
        sleeper=fake_sleep,
    )
    ax_res = arxiv_col.collect(AS_OF)
    assert ax_res.status == SourceStatus.OK
    assert sleeps == [3.1]
    assert ax_res.records[0].arxiv_id == "2611.09999"
    assert ax_res.records[0].arxiv_version == 2

    # RSS must reject HTTP 200 HTML non-feed page
    rss_xml = """<?xml version="1.0"?><rss version="2.0"><channel><title>NV</title>
    <item><title>Jetson Thor Edge AI</title><link>https://developer.nvidia.com/blog/jetson/</link>
    <pubDate>Mon, 23 Nov 2026 10:00:00 GMT</pubDate><description>Robotics</description></item>
    </channel></rss>"""

    def rss_handler(req: httpx.Request) -> httpx.Response:
        if "nvidia" in str(req.headers.get("host", "")):
            return httpx.Response(200, content=rss_xml.encode("utf-8"))
        return httpx.Response(200, content=b"<html><body>Not an RSS feed</body></html>")

    rss_col = RssFeedsCollector(
        _make_client(rss_handler),
        RssFeedsConfig(
            feeds=[
                RssFeedItemConfig(name="NVIDIA", url="https://developer.nvidia.com/blog/feed/"),
                RssFeedItemConfig(name="BrokenHTML", url="https://example.org/html-page"),
            ]
        ),
    )
    rss_res = rss_col.collect(AS_OF)
    assert rss_res.status == SourceStatus.PARTIAL
    assert len(rss_res.records) == 1


def test_x_collector_disabled_and_adapters() -> None:
    dis = XCollector(_make_client(lambda _r: httpx.Response(200)), XSourceConfig()).collect(AS_OF)
    assert dis.status == SourceStatus.DISABLED

    tavily_resp = {
        "results": [
            {
                "url": "https://x.com/karpathy/status/1888999000",
                "title": "Test-time compute note",
                "content": "Reasoning scaling update",
            }
        ]
    }
    x_tav = XCollector(
        _make_client(lambda _r: httpx.Response(200, text=json.dumps(tavily_resp))),
        XSourceConfig(allow_public_export=False),
        tavily_api_key="tvly-test",
    ).collect(AS_OF)
    assert x_tav.status == SourceStatus.OK
    assert x_tav.records[0].export_restricted is True
    assert x_tav.records[0].x_tweet_id == "1888999000"


def test_huggingface_spaces_lobsters_v2ex_and_external_hotlists() -> None:
    spaces_json = [
        {
            "id": "lab/robot-demo",
            "likes": 410,
            "trendingScore": 145,
            "sdk": "gradio",
            "tags": ["robotics", "vlm"],
            "private": False,
            "createdAt": "2026-11-23T12:00:00Z",
        }
    ]
    sp_res = HuggingFaceSpacesCollector(
        _make_client(lambda _r: httpx.Response(200, json=spaces_json)),
        SimpleEndpointConfig(url="https://huggingface.co/api/spaces"),
    ).collect(AS_OF)
    assert sp_res.status == SourceStatus.OK
    assert sp_res.records[0].entity_type == EntityType.SPACE
    assert sp_res.records[0].url == "https://huggingface.co/spaces/lab/robot-demo"
    assert sp_res.records[0].metrics["hf_trending_score"] == 145.0

    lob_json = [
        {
            "short_id": "abc123",
            "created_at": "2026-11-23T10:00:00Z",
            "title": "Fast Rust Knowledge Graph Engine",
            "url": "https://github.com/org/kg-rust",
            "score": 55,
            "comment_count": 14,
            "tags": ["rust", "databases"],
            "submitter_user": "alice",
            "short_id_url": "https://lobste.rs/s/abc123",
        },
        {
            "short_id": "low1",
            "created_at": "2026-11-23T10:00:00Z",
            "title": "Low score story",
            "url": "https://example.org/low",
            "score": 2,
            "comment_count": 0,
        },
    ]
    lob_res = LobstersCollector(
        _make_client(lambda _r: httpx.Response(200, json=lob_json)),
        LobstersConfig(min_score=5),
    ).collect(AS_OF)
    assert lob_res.status == SourceStatus.OK
    assert len(lob_res.records) == 1
    assert lob_res.records[0].platform == Platform.LOBSTERS

    # Verify Lobsters discussion adds CommunityEvidence & resonance onto target GitHub repo
    repo_rec = RawRecord(
        source_name="github_trending",
        platform=Platform.GITHUB,
        entity_type=EntityType.REPO,
        source_record_id="org/kg-rust",
        title="org/kg-rust",
        url="https://github.com/org/kg-rust",
        github_slug="org/kg-rust",
        fetched_at_utc=AS_OF,
        metrics={"stars_total": 400.0},
    )
    resolved = resolve_identities([repo_rec, lob_res.records[0]], {}, AS_OF)
    by_id = {e.entity_id: e for e in resolved.entities}
    target_repo = by_id["repo:slug:org/kg-rust"]
    assert target_repo.resonance_count == 2
    assert len(target_repo.community_evidence) == 1
    assert target_repo.community_evidence[0].platform == Platform.LOBSTERS

    # V2EX optional collector
    v2_dis = V2exHotCollector(
        _make_client(lambda _r: httpx.Response(200)), V2exHotConfig()
    ).collect(AS_OF)
    assert v2_dis.status == SourceStatus.DISABLED
    v2_json = [
        {
            "id": 1001,
            "title": "MCP Server Architecture Discussion",
            "url": "https://www.v2ex.com/t/1001",
            "content": "Agent protocol notes",
            "replies": 42,
            "deleted": 0,
            "created": 1795573518,
            "node": {"name": "programmer"},
            "member": {"username": "dev1"},
        },
        {
            "id": 1002,
            "title": "Random chat",
            "url": "https://www.v2ex.com/t/1002",
            "replies": 99,
            "deleted": 0,
            "node": {"name": "random"},
        },
    ]
    v2_res = V2exHotCollector(
        _make_client(lambda _r: httpx.Response(200, json=v2_json)),
        V2exHotConfig(enabled=True, min_replies=10),
    ).collect(AS_OF)
    assert v2_res.status == SourceStatus.OK
    assert [r.source_record_id for r in v2_res.records] == ["1001"]

    # ExternalHotlist supports DailyHotApi & newsnow formats
    def hot_handler(req: httpx.Request) -> httpx.Response:
        if "dailyhot" in str(req.url):
            return httpx.Response(
                200,
                json={
                    "code": 200,
                    "data": [
                        {
                            "id": "d1",
                            "title": "Juejin GraphRAG Guide",
                            "desc": "Knowledge graph + LLM",
                            "url": "https://juejin.cn/post/1",
                            "hot": "1.5万",
                        }
                    ],
                },
            )
        return httpx.Response(
            200,
            json={
                "status": "success",
                "items": [
                    {
                        "id": "n1",
                        "title": "newsnow OpenVINO Edge News",
                        "url": "https://example.org/newsnow/1",
                        "extra": {"info": "320热度", "hover": "Edge inference benchmark"},
                    }
                ],
            },
        )

    ext_res = ExternalHotlistCollector(
        _make_client(hot_handler),
        ExternalHotlistConfig(
            enabled=True,
            endpoints=[
                ExternalHotlistEndpointConfig(name="dailyhot", url="https://agg.example.org/dailyhot"),
                ExternalHotlistEndpointConfig(name="newsnow", url="https://agg.example.org/newsnow"),
            ],
        ),
    ).collect(AS_OF)
    assert ext_res.status == SourceStatus.OK
    assert len(ext_res.records) == 2
    assert ext_res.records[0].metrics["points"] == 15000.0
    assert ext_res.records[1].metrics["points"] == 320.0


def test_devto_collector_filtering_grounding_and_resonance() -> None:
    llm_articles = [
        {
            "id": 5001,
            "title": "Benchmarking SGLang 0.4 KV Cache Quantization",
            "description": (
                "Full latency numbers for https://github.com/sgl-project/sglang "
                "compared against https://github.com/other-org/baseline-engine."
            ),
            "url": "https://dev.to/eng/benchmarking-sglang-04",
            "canonical_url": "https://dev.to/eng/benchmarking-sglang-04",
            "published_at": "2026-11-23T15:00:00Z",
            "positive_reactions_count": 48,
            "public_reactions_count": 52,
            "comments_count": 9,
            "tag_list": ["llm", "inference"],
            "user": {"username": "perf_eng"},
        },
        {
            "id": 5002,
            "title": "Tell us your beginner story on CodeNewbie!",
            "description": "Community thread",
            "url": "https://dev.to/staff/codenewbie-story",
            "canonical_url": "https://dev.to/staff/codenewbie-story",
            "published_at": "2026-11-23T12:00:00Z",
            "positive_reactions_count": 220,
            "comments_count": 88,
            "tag_list": ["ai", "codenewbie"],
            "user": {"username": "staff"},
        },
        {
            "id": 5003,
            "title": "Free AI Credits Promo",
            "description": "Sign up via https://bit.ly/spam-promo right now",
            "url": "https://dev.to/spam/promo",
            "canonical_url": "https://dev.to/spam/promo",
            "published_at": "2026-11-23T12:00:00Z",
            "positive_reactions_count": 95,
            "comments_count": 2,
            "tag_list": ["llm"],
        },
        {
            "id": 5004,
            "title": "Top 10 AI Repos You Must Know This Week",
            "description": (
                "Check out https://github.com/alpha-org/tool-one and "
                "https://github.com/beta-org/tool-two for workflows."
            ),
            "url": "https://dev.to/list/top-10-repos",
            "canonical_url": "https://dev.to/list/top-10-repos",
            "published_at": "2026-11-23T14:00:00Z",
            "positive_reactions_count": 30,
            "comments_count": 4,
            "tag_list": ["llm"],
        },
        {
            "id": 5005,
            "title": "MCP Server Sandboxing Patterns",
            "description": "Crossposted architecture guide for MCP agents.",
            "url": "https://dev.to/sec/mcp-sandboxing",
            "canonical_url": "https://simonwillison.net/2026/Nov/23/mcp-sandbox/",
            "published_at": "2026-11-23T16:00:00Z",
            "positive_reactions_count": 36,
            "comments_count": 6,
            "tag_list": "llm, mcp, security",
        },
    ]

    col = DevToCollector(
        _make_client(lambda _r: httpx.Response(200, json=llm_articles)),
        DevToConfig(tags=["llm", "ai"], min_reactions=10),
    )
    res = col.collect(AS_OF)
    assert res.status == SourceStatus.OK
    by_rec_id = {r.source_record_id: r for r in res.records}
    # 5002 dropped via excluded_tags, 5003 dropped via bit.ly shortener, deduped across 2 tags
    assert set(by_rec_id) == {"5001", "5004", "5005"}
    # 5001 grounded strictly to sgl-project/sglang (not baseline-engine!)
    assert by_rec_id["5001"].target_url == "https://github.com/sgl-project/sglang"
    assert by_rec_id["5001"].linked_github_url == "https://github.com/sgl-project/sglang"
    # 5004 multi-repo listicle MUST NOT bind an ungrounded target_url
    assert by_rec_id["5004"].target_url is None
    # 5005 preserves external blog canonical_url for cross-platform RSS deduplication
    assert by_rec_id["5005"].url == "https://simonwillison.net/2026/Nov/23/mcp-sandbox/"

    # Verify cross-source resonance: dev.to grounded article boosts sglang & merges with RSS blog
    sglang_repo = RawRecord(
        source_name="github_rising",
        platform=Platform.GITHUB,
        entity_type=EntityType.REPO,
        source_record_id="7701",
        title="sgl-project/sglang",
        url="https://github.com/sgl-project/sglang",
        github_id=7701,
        github_slug="sgl-project/sglang",
        fetched_at_utc=AS_OF,
        metrics={"stars_total": 18000.0},
    )
    rss_post = RawRecord(
        source_name="Simon Willison",
        platform=Platform.RSS,
        entity_type=EntityType.ARTICLE,
        source_record_id="rss-mcp-1",
        title="MCP Server Sandboxing Patterns",
        url="https://simonwillison.net/2026/Nov/23/mcp-sandbox/?utm_source=rss",
        fetched_at_utc=AS_OF,
    )
    resolved = resolve_identities([*res.records, sglang_repo, rss_post], {}, AS_OF)
    ents_by_id = {e.entity_id: e for e in resolved.entities}
    repo_ent = ents_by_id["repo:ghid:7701"]
    assert repo_ent.resonance_count == 2
    assert Platform.DEVTO in repo_ent.platforms
    assert repo_ent.community_evidence[0].platform == Platform.DEVTO
    assert repo_ent.community_evidence[0].points == 52

    merged_blogs = [
        e for e in resolved.entities if "simonwillison.net" in e.canonical_url
    ]
    assert len(merged_blogs) == 1
    assert merged_blogs[0].resonance_count == 2
    assert set(merged_blogs[0].platforms) == {Platform.DEVTO, Platform.RSS}


def test_reddit_collector_oauth_public_pacing_and_selfpost_grounding() -> None:
    # 1. Default auto mode without credentials and allow_public_json=False stays cleanly DISABLED
    dis = RedditCollector(
        _make_client(lambda _r: httpx.Response(500)),
        RedditConfig(mode="auto", allow_public_json=False),
    ).collect(AS_OF)
    assert dis.status == SourceStatus.DISABLED

    # 2. Official OAuth2 flow + strict credential scoping + self-post Entity Grounding
    seen_reqs: list[httpx.Request] = []
    listing_payload = {
        "kind": "Listing",
        "data": {
            "children": [
                {
                    "kind": "t3",
                    "data": {
                        "id": "rd101",
                        "subreddit": "LocalLLaMA",
                        "title": "[P] llama.cpp Vulkan FP8 inference backend benchmark",
                        "selftext": (
                            "We merged the FP8 kernel into https://github.com/ggml-org/llama.cpp "
                            "and compared memory against https://github.com/vllm-project/vllm."
                        ),
                        "is_self": True,
                        "permalink": "/r/LocalLLaMA/comments/rd101/llamacpp_vulkan_fp8/",
                        "ups": 340,
                        "num_comments": 82,
                        "created_utc": 1795480000,
                        "author": "ggml_dev",
                        "link_flair_text": "Resources",
                        "stickied": False,
                    },
                },
                {
                    "kind": "t3",
                    "data": {
                        "id": "rd_sticky",
                        "subreddit": "LocalLLaMA",
                        "title": "Weekly Megathread",
                        "is_self": True,
                        "ups": 900,
                        "num_comments": 500,
                        "stickied": True,
                    },
                },
                {
                    "kind": "t3",
                    "data": {
                        "id": "rd_meme",
                        "subreddit": "LocalLLaMA",
                        "title": "When your GPU runs out of VRAM",
                        "is_self": False,
                        "url_overridden_by_dest": "https://i.redd.it/meme.png",
                        "ups": 1200,
                        "num_comments": 95,
                        "link_flair_text": "Meme / Funny",
                    },
                },
            ]
        },
    }

    def oauth_handler(req: httpx.Request) -> httpx.Response:
        seen_reqs.append(req)
        host = req.headers.get("host", "")
        if host == "www.reddit.com" and req.url.path == "/api/v1/access_token":
            assert req.headers.get("authorization", "").startswith("Basic ")
            assert b"grant_type=client_credentials" in req.content
            return httpx.Response(
                200, json={"access_token": "rd_tok_secret", "token_type": "bearer"}
            )
        if host == "oauth.reddit.com":
            assert req.headers.get("authorization") == "Bearer rd_tok_secret"
            return httpx.Response(200, json=listing_payload)
        return httpx.Response(404)

    rd_oauth = RedditCollector(
        _make_client(oauth_handler),
        RedditConfig(subreddits=["LocalLLaMA"], min_upvotes=20),
        client_id="cid_test",
        client_secret="csec_test",
    ).collect(AS_OF)
    assert rd_oauth.status == SourceStatus.OK
    assert len(rd_oauth.records) == 1
    rec = rd_oauth.records[0]
    assert rec.source_record_id == "rd101"
    assert rec.target_url == "https://github.com/ggml-org/llama.cpp"
    assert rec.domain_hint == "edge_inference"
    assert "rd_tok_secret" not in rd_oauth.message

    # Verify Reddit discussion attaches CommunityEvidence & resonance to llama.cpp (and NOT vllm!)
    llama_repo = RawRecord(
        source_name="github_trending",
        platform=Platform.GITHUB,
        entity_type=EntityType.REPO,
        source_record_id="ggml-org/llama.cpp",
        title="ggml-org/llama.cpp",
        url="https://github.com/ggml-org/llama.cpp",
        github_slug="ggml-org/llama.cpp",
        fetched_at_utc=AS_OF,
        metrics={"stars_total": 85000.0},
    )
    vllm_repo = RawRecord(
        source_name="github_trending",
        platform=Platform.GITHUB,
        entity_type=EntityType.REPO,
        source_record_id="vllm-project/vllm",
        title="vllm-project/vllm",
        url="https://github.com/vllm-project/vllm",
        github_slug="vllm-project/vllm",
        fetched_at_utc=AS_OF,
        metrics={"stars_total": 45000.0},
    )
    res_id = resolve_identities([rec, llama_repo, vllm_repo], {}, AS_OF)
    by_eid = {e.entity_id: e for e in res_id.entities}
    assert by_eid["repo:slug:ggml-org/llama.cpp"].resonance_count == 2
    assert by_eid["repo:slug:ggml-org/llama.cpp"].community_evidence[0].platform == Platform.REDDIT
    assert by_eid["repo:slug:vllm-project/vllm"].resonance_count == 1

    # 3. Local public_json mode enforces >= 1.1s pacing across subreddits
    now_t = [50.0]
    sleeps: list[float] = []

    def fake_clock() -> float:
        return now_t[0]

    def fake_sleep(sec: float) -> None:
        sleeps.append(round(sec, 2))
        now_t[0] += sec

    rd_pub = RedditCollector(
        _make_client(lambda _r: httpx.Response(200, json=listing_payload)),
        RedditConfig(
            mode="auto",
            allow_public_json=True,
            subreddits=["LocalLLaMA", "PLC"],
            min_interval_seconds=1.1,
        ),
        clock=fake_clock,
        sleeper=fake_sleep,
    ).collect(AS_OF)
    assert rd_pub.status == SourceStatus.OK
    assert sleeps == [1.1]


def test_hn_firebase_fallback_and_rss_atom_link_grounding() -> None:
    def hn_fb_handler(req: httpx.Request) -> httpx.Response:
        u = str(req.url)
        if "hn.algolia.com" in str(req.headers.get("host", "")):
            return httpx.Response(503, text="algolia unavailable")
        if u.endswith("/topstories.json"):
            return httpx.Response(200, json=[7001])
        if "/item/7001.json" in u:
            return httpx.Response(
                200,
                json={
                    "id": 7001,
                    "type": "story",
                    "title": "Show HN: Hermes-AOI Vision Inspector",
                    "url": "https://github.com/factory-ai/hermes-aoi",
                    "score": 165,
                    "descendants": 28,
                    "time": 1795480000,
                    "by": "smt_eng",
                },
            )
        return httpx.Response(404)

    hn_fb_res = HackerNewsCollector(
        _make_client(hn_fb_handler),
        HackerNewsConfig(firebase_fallback_limit=5),
    ).collect(AS_OF)
    assert hn_fb_res.status == SourceStatus.OK
    assert "Firebase fallback" in hn_fb_res.message
    assert len(hn_fb_res.records) == 1
    assert hn_fb_res.records[0].target_url == "https://github.com/factory-ai/hermes-aoi"

    # RSS HTML <a href> grounding + GitHub releases.atom grounding + >30d staleness filtering
    atom_and_rss = """<?xml version="1.0"?><rss version="2.0"><channel><title>EngBlog</title>
    <item>
      <title>Deep dive into sglang KV cache kernels</title>
      <link>https://eng.example.org/posts/sglang-kv</link>
      <pubDate>Mon, 23 Nov 2026 09:00:00 GMT</pubDate>
      <description><![CDATA[<p>Read source at
        <a href="https://github.com/sgl-project/sglang">sglang repo</a>.</p>]]></description>
    </item>
    <item>
      <title>Old Webinar From Last Quarter</title>
      <link>https://eng.example.org/posts/old-webinar</link>
      <pubDate>Fri, 18 Sep 2026 09:00:00 GMT</pubDate>
      <description>Old event</description>
    </item>
    </channel></rss>"""

    gh_atom = """<?xml version="1.0" encoding="UTF-8"?>
    <feed xmlns="http://www.w3.org/2005/Atom">
      <title>Release notes from vllm</title>
      <entry>
        <id>tag:github.com,2008:Repository/1/v0.12.0</id>
        <updated>2026-11-23T18:00:00Z</updated>
        <link rel="alternate" type="text/html" href="https://github.com/vllm-project/vllm/releases/tag/v0.12.0"/>
        <title>v0.12.0</title>
        <content type="html">Faster quantized serving</content>
      </entry>
    </feed>"""

    def mixed_rss_handler(req: httpx.Request) -> httpx.Response:
        if "github.com" in str(req.headers.get("host", "")):
            return httpx.Response(200, content=gh_atom.encode("utf-8"))
        return httpx.Response(200, content=atom_and_rss.encode("utf-8"))

    rss_res = RssFeedsCollector(
        _make_client(mixed_rss_handler),
        RssFeedsConfig(
            max_age_days=30,
            max_workers=2,
            feeds=[
                RssFeedItemConfig(name="EngBlog", url="https://eng.example.org/feed.xml"),
                RssFeedItemConfig(
                    name="vLLM Releases",
                    url="https://github.com/vllm-project/vllm/releases.atom",
                    domain_hint="edge_inference",
                ),
            ],
        ),
    ).collect(AS_OF)
    assert rss_res.status == SourceStatus.OK
    by_src = {r.source_name: r for r in rss_res.records}
    assert len(rss_res.records) == 2  # Old webinar filtered out!
    assert by_src["EngBlog"].target_url == "https://github.com/sgl-project/sglang"
    assert by_src["vLLM Releases"].target_url == "https://github.com/vllm-project/vllm"
    assert "vllm-project/vllm" in by_src["vLLM Releases"].title


def test_v2ex_grounding_shortener_filter_and_cjk_digest() -> None:
    from tech_radar.config import V2exHotConfig
    from tech_radar.ingest.community import V2exHotCollector
    from tech_radar.models import CanonicalEntity
    from tech_radar.process.grounding import (
        extract_grounded_target_url,
        has_unambiguous_tech_grounding,
    )

    # Chinese digest roundup with 2 repos should not falsely bind target_url
    t_roundup, _ = extract_grounded_target_url(
        title="科技爱好者周刊（第 423 期）",
        body_text="https://github.com/a/one and https://github.com/b/two",
    )
    assert t_roundup is None

    # Chinese technical anchor check
    zh_disc = CanonicalEntity(
        entity_id="discussion:v2ex:1",
        entity_type=EntityType.DISCUSSION,
        canonical_url="https://www.v2ex.com/t/1",
        title="本地部署开源大模型量化与推理性能实测",
        activity_at_utc=AS_OF,
        last_seen_utc=AS_OF,
        platforms=[Platform.V2EX],
    )
    assert has_unambiguous_tech_grounding(zh_disc, zh_disc.title) is True

    v2ex_payload = [
        {
            "id": 9001,
            "title": "vLLM 端侧推理加速实践分享",
            "url": "https://www.v2ex.com/t/9001",
            "replies": 24,
            "created": 1795480000,
            "content": "参考仓库 https://github.com/vllm-project/vllm",
            "node": {"name": "ai"},
            "member": {"username": "edge_dev"},
        },
        {
            "id": 9002,
            "title": "短链广告贴",
            "url": "https://www.v2ex.com/t/9002",
            "replies": 50,
            "content": "点击 https://bit.ly/ad-spam",
            "node": {"name": "programmer"},
        },
        {
            "id": 9003,
            "title": "闲聊贴",
            "url": "https://www.v2ex.com/t/9003",
            "replies": 120,
            "node": {"name": "qna"},
        },
    ]
    res = V2exHotCollector(
        _make_client(lambda _r: httpx.Response(200, json=v2ex_payload)),
        V2exHotConfig(enabled=True, min_replies=8),
    ).collect(AS_OF)
    assert res.status == SourceStatus.OK
    assert len(res.records) == 1
    assert res.records[0].target_url == "https://github.com/vllm-project/vllm"
    assert res.records[0].linked_github_url == "https://github.com/vllm-project/vllm"
