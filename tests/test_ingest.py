"""Offline tests for all source ingest collectors."""

from __future__ import annotations

import json
from datetime import UTC, datetime

import httpx

from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.config import (
    ArxivConfig,
    ExternalHotlistConfig,
    ExternalHotlistEndpointConfig,
    GitHubQueryConfig,
    GitHubRisingConfig,
    GitHubTrendingConfig,
    HackerNewsConfig,
    LobstersConfig,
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
from tech_radar.ingest.github_rising import GitHubRisingCollector
from tech_radar.ingest.github_trending import GitHubTrendingCollector
from tech_radar.ingest.hackernews import HackerNewsCollector
from tech_radar.ingest.huggingface import (
    HuggingFaceModelsCollector,
    HuggingFacePapersCollector,
    HuggingFaceSpacesCollector,
)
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
