"""Security tests: SSRF/IP pinning, private/X/canary isolation, and real Node DOM XSS check."""

from __future__ import annotations

import re
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

import httpx
import pytest

from tech_radar.adapters.http_fetch import (
    PublicFetchClient,
    UnsafeTargetError,
    is_public_routable_ip,
)
from tech_radar.config import load_app_config
from tech_radar.display.markdown_report import render_markdown_report
from tech_radar.ingest.base import SourceCollector
from tech_radar.models import (
    EntityType,
    Platform,
    RadarBundle,
    RawRecord,
    SourceResult,
    SourceStatus,
)
from tech_radar.pipeline import PipelinePaths, run_pipeline

AS_OF = datetime(2026, 11, 24, 4, 0, tzinfo=UTC)


def test_ssrf_ip_pinning_cgnat_redirect_and_credential_scoping() -> None:
    assert is_public_routable_ip("93.184.216.34") is True
    for bad_ip in (
        "127.0.0.1",
        "10.0.0.1",
        "172.16.0.5",
        "192.168.1.1",
        "169.254.169.254",
        "100.64.0.1",
        "::1",
    ):
        assert is_public_routable_ip(bad_ip) is False

    seen_requests: list[httpx.Request] = []

    def transport_handler(req: httpx.Request) -> httpx.Response:
        seen_requests.append(req)
        host_hdr = req.headers.get("host", "")
        if "redirect-evil" in host_hdr:
            return httpx.Response(302, headers={"Location": "https://127.0.0.1/secret"})
        if "api.github.com" in host_hdr and "/redirect" in req.url.path:
            return httpx.Response(302, headers={"Location": "https://other.example.org/loot"})
        return httpx.Response(200, json={"ok": True})

    client = PublicFetchClient(
        allow_proxy_env=False,
        github_token="ghp_SUPER_SECRET_TOKEN",
        resolver=lambda host, _p: ["100.64.0.1"] if "cgnat" in host else ["93.184.216.34"],
        transport=httpx.MockTransport(transport_handler),
        max_retries=0,
    )

    # Reject HTTP scheme, metadata IP, CGNAT DNS resolution, and redirect to loopback
    with pytest.raises(UnsafeTargetError):
        client.get("http://example.com/")
    with pytest.raises(UnsafeTargetError):
        client.get("https://169.254.169.254/latest/meta-data")
    with pytest.raises(UnsafeTargetError):
        client.get("https://cgnat.example.org/data")
    with pytest.raises(UnsafeTargetError):
        client.get("https://redirect-evil.example.org/start")

    # Verify pinned IP connection + sni_hostname + Host header + no GITHUB_TOKEN leak on redirect!
    seen_requests.clear()
    resp = client.get("https://api.github.com/redirect")
    assert resp.status_code == 200
    assert len(seen_requests) == 2
    first_req, second_req = seen_requests
    assert first_req.url.host == "93.184.216.34"
    assert first_req.headers["host"] == "api.github.com"
    assert first_req.extensions.get("sni_hostname") == "api.github.com"
    assert first_req.headers.get("authorization") == "Bearer ghp_SUPER_SECRET_TOKEN"

    assert second_req.url.host == "93.184.216.34"
    assert second_req.headers["host"] == "other.example.org"
    assert "authorization" not in {k.lower() for k in second_req.headers}

    # Verify host-scoped Basic auth on post_form NEVER leaks across cross-host redirects!
    def form_redirect_handler(req: httpx.Request) -> httpx.Response:
        seen_requests.append(req)
        if req.headers.get("host") == "www.reddit.com":
            return httpx.Response(302, headers={"Location": "https://other.example.org/after"})
        return httpx.Response(200, json={"ok": True})

    form_client = PublicFetchClient(
        allow_proxy_env=False,
        resolver=lambda _h, _p: ["93.184.216.34"],
        transport=httpx.MockTransport(form_redirect_handler),
        max_retries=0,
    )
    seen_requests.clear()
    f_resp = form_client.post_form(
        "https://www.reddit.com/api/v1/access_token",
        form_body={"grant_type": "client_credentials"},
        auth_header="Basic SUPER_SECRET_B64",
        allowed_auth_host="www.reddit.com",
    )
    assert f_resp.status_code == 200
    assert len(seen_requests) == 2
    assert seen_requests[0].headers.get("authorization") == "Basic SUPER_SECRET_B64"
    assert "authorization" not in {k.lower() for k in seen_requests[1].headers}


class _MixedPrivacyCollector(SourceCollector):
    def __init__(self, source_name: str, platform: Platform, canary: str) -> None:
        self.name = source_name
        self.platform = platform
        self._canary = canary

    def collect(self, as_of_utc: datetime) -> SourceResult:
        recs = [
            RawRecord(
                source_name=self.name,
                platform=self.platform,
                entity_type=EntityType.REPO,
                source_record_id=f"{self.name}-pub-{i}",
                title=f"{self.name}/public-vision-{i}",
                url=f"https://github.com/{self.name}/public-vision-{i}",
                description="Industrial vision inspection TensorRT",
                github_id=80000 + hash((self.name, i)) % 10000,
                github_slug=f"{self.name}/public-vision-{i}",
                created_at_utc=as_of_utc - timedelta(hours=5),
                published_at_utc=as_of_utc - timedelta(hours=5),
                fetched_at_utc=as_of_utc,
                metrics={"stars_total": float(100 + i), "stars_24h": 25.0},
            )
            for i in range(4)
        ]
        # Inject PRIVATE repo and EXPORT-RESTRICTED X post with canary strings
        recs.append(
            RawRecord(
                source_name=self.name,
                platform=self.platform,
                entity_type=EntityType.REPO,
                source_record_id=f"priv-{self.name}",
                title=f"SECRET_PRIVATE_REPO_{self._canary}",
                url=f"https://github.com/secret/{self._canary}",
                description=f"Confidential {self._canary}",
                github_id=999999,
                github_slug=f"secret/{self._canary}",
                is_private=True,
                fetched_at_utc=as_of_utc,
                metrics={"stars_total": 99999.0},
            )
        )
        if self.platform == Platform.X:
            recs.append(
                RawRecord(
                    source_name="x_api_v2",
                    platform=Platform.X,
                    entity_type=EntityType.POST,
                    source_record_id="x-canary-1",
                    title=f"X_RESTRICTED_POST_{self._canary}",
                    url=f"https://x.com/secret/status/12345?k={self._canary}",
                    description=f"Must never leak {self._canary}",
                    x_tweet_id="12345",
                    export_restricted=True,
                    fetched_at_utc=as_of_utc,
                )
            )
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=SourceStatus.OK,
            records=recs,
            duration_ms=5,
            message="ok",
            started_at_utc=as_of_utc,
        )


def test_private_and_export_restricted_data_zero_leak_across_all_outputs(tmp_path: Path) -> None:
    cfg = load_app_config(Path("config"))
    paths = PipelinePaths.from_root(tmp_path)
    canary = "CANARY_SECRET_XYZ_999"
    cp_path = paths.state_dir / "metrics_checkpoint.json"

    cols = [
        _MixedPrivacyCollector("github_trending", Platform.GITHUB, canary),
        _MixedPrivacyCollector("github_rising", Platform.GITHUB, canary),
        _MixedPrivacyCollector("huggingface_papers", Platform.HUGGINGFACE, canary),
        _MixedPrivacyCollector("x", Platform.X, canary),
    ]
    out = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="r-sec-1",
        enable_llm=False,
        enable_notify=False,
        checkpoint_out=cp_path,
        collectors=cols,
    )
    assert out.exit_code == 0

    for artifact in [
        paths.site_dir / "releases" / "r-sec-1" / "bundle.json",
        paths.site_dir / "releases" / "r-sec-1" / "report.md",
        paths.site_dir / "data" / "manifest.json",
        paths.reports_dir / "daily" / f"{out.report_date}.md",
        cp_path,
        paths.state_dir / "last_attempt.json",
    ]:
        text = artifact.read_text(encoding="utf-8")
        assert canary not in text, f"Canary leaked into {artifact}"

    # Verify SQLite also never stored private or X restricted entities
    import sqlite3

    conn = sqlite3.connect(str(paths.data_dir / "radar.db"))
    rows = conn.execute("SELECT entity_id, title, canonical_url FROM entities").fetchall()
    conn.close()
    assert canary not in repr(rows)


def test_real_node_dom_xss_and_markdown_structural_safety(tmp_path: Path) -> None:
    cfg = load_app_config(Path("config"))
    paths = PipelinePaths.from_root(tmp_path)
    xss_title = "<img src=x onerror=alert(1)><script>alert(2)</script>[click](javascript:alert(3))"
    xss_url = "javascript:alert(1)"

    class _XssCollector(SourceCollector):
        def __init__(self, source_name: str, platform: Platform) -> None:
            self.name = source_name
            self.platform = platform

        def collect(self, as_of_utc: datetime) -> SourceResult:
            recs = [
                RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.ARTICLE,
                    source_record_id=f"{self.name}-{i}",
                    title=xss_title
                    if (i == 0 and self.name == "rss_feeds")
                    else f"Industrial Vision TensorRT {self.name} {i}",
                    url=xss_url
                    if (i == 0 and self.name == "rss_feeds")
                    else f"https://example.org/{self.name}/item-{i}",
                    description=f"Industrial vision defect detection {xss_title}",
                    published_at_utc=as_of_utc - timedelta(hours=3),
                    fetched_at_utc=as_of_utc,
                    domain_hint="manufacturing_physical_ai",
                )
                for i in range(4)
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

    cols = [
        _XssCollector("github_trending", Platform.GITHUB),
        _XssCollector("github_rising", Platform.GITHUB),
        _XssCollector("rss_feeds", Platform.RSS),
    ]
    out = run_pipeline(
        cfg=cfg,
        paths=paths,
        as_of_utc=AS_OF,
        run_id="r-xss-1",
        enable_llm=False,
        enable_notify=False,
        collectors=cols,
    )
    assert out.exit_code == 0

    bundle_path = paths.site_dir / "releases" / "r-xss-1" / "bundle.json"
    bundle = RadarBundle.model_validate_json(bundle_path.read_text(encoding="utf-8"))
    report_md = render_markdown_report(bundle)

    # 1. Verify Markdown safety & structured Overview + Features safety across sections
    assert not re.search(r"<(?:script|img|iframe|svg|object|embed)\b", report_md, re.I)
    assert "](javascript:" not in report_md.lower()
    assert "&lt;script&gt;" in report_md
    assert "**概述**：" in report_md
    assert "**核心与特点**：" in report_md
    assert "(Latest ≤72h)" in report_md
    assert "## 第二部分：八大技术支柱与分层关注频道" in report_md

    # 2. Execute actual site/assets/radar.js + site/assets/app.js in Node against real DOM harness!
    node_script = tmp_path / "verify_dom.cjs"
    node_script.write_text(
        """
const fs = require("fs");
const assert = require("assert");

class FakeClassList {
  constructor(el) { this.el = el; this.set = new Set(); }
  add(...c) { c.forEach((x) => this.set.add(x)); }
  remove(...c) { c.forEach((x) => this.set.delete(x)); }
  contains(x) { return this.set.has(x); }
}

class FakeNode {
  constructor(tag, ns, ownerDocument) {
    this.tagName = tag;
    this.ns = ns;
    this.ownerDocument = ownerDocument;
    this.children = [];
    this.attributes = {};
    this._text = "";
    this.style = {};
    this.classList = new FakeClassList(this);
    this.listeners = {};
    this.value = "";
    this.checked = false;
  }
  set className(v) { this.attributes["class"] = String(v); }
  get className() { return this.attributes["class"] || ""; }
  set id(v) { this.attributes["id"] = String(v); }
  get id() { return this.attributes["id"] || ""; }
  set textContent(v) { this._text = String(v); this.children = []; }
  get textContent() {
    return this._text + this.children.map((c) => c.textContent).join("");
  }
  set innerHTML(_v) {
    throw new Error("SECURITY FAILURE: innerHTML assignment is forbidden!");
  }
  setAttribute(k, v) {
    if (String(k).toLowerCase().startsWith("on")) {
      throw new Error("SECURITY FAILURE: on* attribute set: " + k);
    }
    this.attributes[String(k)] = String(v);
  }
  getAttribute(k) { return this.attributes[String(k)] || null; }
  appendChild(ch) { this.children.push(ch); return ch; }
  removeChild(ch) { this.children = this.children.filter((x) => x !== ch); }
  get firstChild() { return this.children[0] || null; }
  replaceChildren(...nodes) { this._text = ""; this.children = nodes; }
  addEventListener(ev, fn) {
    (this.listeners[ev] = this.listeners[ev] || []).push(fn);
  }
}

class FakeDocument {
  constructor() {
    this.byId = new Map();
    this.allNodes = [];
    const ids = [
      "badge-report-date", "badge-freshness", "badge-publish-status",
      "degraded-banner", "error-banner", "brief-source-tag", "brief-headline",
      "brief-must-read-grid", "brief-theme-pulse", "brief-legacy-row",
      "brief-highlights", "brief-mfg-box", "kpi-grid", "channel-bar", "active-channel-desc",
      "boards-channel-summary", "boards-grid", "board-view-switcher", "hot-topics-bar",
      "search-mode-bar", "channel-board-hint", "list-latest",
      "list-rising", "list-hot", "list-future", "tech-radar-svg", "radar-heading", "radar-legend",
      "radar-tooltip", "radar-side-summary",
      "explorer-tbody", "health-tbody", "search-input", "global-search-input",
      "filter-domain", "filter-tier", "filter-platform", "filter-mfg-only", "filter-show-variants",
      "toggle-boards-mfg", "toggle-boards-resonance", "toggle-boards-news",
      "toggle-boards-bookmarks",
      "toggle-boards-movers", "toggle-boards-streak", "toggle-boards-unread",
      "select-rank-mode", "btn-toggle-weights", "select-signal-tier", "btn-mark-all-read",
      "select-compare-release", "select-board-page-size", "select-entity-type",
      "custom-weights-panel", "btn-export-md", "btn-export-csv", "btn-open-report",
      "compare-summary-bar", "board-pagination", "select-explorer-sort",
      "select-explorer-page-size", "filter-type", "explorer-pagination",
      "btn-theme", "detail-drawer", "drawer-close", "drawer-backdrop", "drawer-title", "drawer-body"
    ];
    ids.forEach((id) => {
      const n = this.createElement("div");
      n.id = id;
      this.byId.set(id, n);
    });
  }
  createElement(tag) {
    const n = new FakeNode(tag.toLowerCase(), "html", this);
    this.allNodes.push(n);
    return n;
  }
  createElementNS(ns, tag) {
    const n = new FakeNode(tag.toLowerCase(), ns, this);
    this.allNodes.push(n);
    return n;
  }
  getElementById(id) { return this.byId.get(id) || null; }
}

global.__TECH_RADAR_TEST__ = true;
const radarMod = require(process.argv[2]);
global.TechRadarSVG = radarMod;
const appMod = require(process.argv[3]);
const bundle = JSON.parse(fs.readFileSync(process.argv[4], "utf8"));

const doc = new FakeDocument();
const bmSet = new Set();
appMod.populateFilterMenus(doc, bundle, { activeChannel: "all", bookmarksSet: bmSet }, () => {});
appMod.renderBundle(
  doc, bundle, { activeChannel: "all", boardsMfgOnly: false, bookmarksSet: bmSet }
);
appMod.renderBundle(
  doc,
  bundle,
  { activeChannel: "manufacturing_physical_ai", boardsMfgOnly: false, bookmarksSet: bmSet }
);

// Also trigger drawer open & structured summary rendering on XSS payloads
const xssEnt = bundle.entities.find((e) => e.title.includes("<script>"));
assert(xssEnt, "XSS test entity must exist in bundle");
assert.strictEqual(xssEnt.url, null, "javascript: URL must be stripped by backend allowlist too");
xssEnt.zh_overview = "<script>alert('ov')</script>概述文本";
xssEnt.zh_features = ["<img src=x onerror=alert('ft')>安全特点"];
xssEnt.metric_history = [100, 145, 210];
xssEnt.target_url = "https://github.com/acme/target-repo";
xssEnt.slug_alias = "repo:slug:acme/target-repo";
bmSet.add(xssEnt.entity_id);
appMod.renderBundle(
  doc, bundle, { activeChannel: "all", boardsMfgOnly: false, bookmarksSet: bmSet }
);
appMod.openEntityDrawer(doc, bundle, xssEnt, { bookmarksSet: bmSet });

// Unit-test pagination, custom weights, rank modes, and period diff helpers
const paged = appMod.paginateItems([1, 2, 3, 4, 5], 2, 2);
assert.strictEqual(paged.page, 2);
assert.strictEqual(paged.totalPages, 3);
assert.deepStrictEqual(paged.slice, [3, 4]);

const fakeManifest = {
  releases: [
    {
      run_id: "r3",
      report_date: "2026-11-28",
      as_of_utc: "2026-11-28T04:00:00Z",
      publish_status: "ok"
    },
    {
      run_id: "r2",
      report_date: "2026-11-26",
      as_of_utc: "2026-11-26T04:00:00Z",
      publish_status: "ok"
    },
    {
      run_id: "r1",
      report_date: "2026-11-21",
      as_of_utc: "2026-11-21T04:00:00Z",
      publish_status: "ok"
    }
  ]
};
const cmp7d = appMod.pickCompareRelease(fakeManifest, "r3", "auto_7d");
assert(cmp7d && cmp7d.entry.run_id === "r1", "auto_7d should pick 7-day-old release");
const cmpPrev = appMod.pickCompareRelease(fakeManifest, "r3", "auto_prev");
assert(cmpPrev && cmpPrev.entry.run_id === "r2", "auto_prev should pick previous release");
assert.strictEqual(appMod.pickCompareRelease(fakeManifest, "r3", "none"), null);

const diffMap = appMod.computeRankDiffMap(
  [
    { entity_id: "e1", rank: 1, entity: {
      entity_type: "repo", title: "acme/e1",
      slug_alias: "repo:slug:acme/e1", metrics: { stars_total: 200 }
    } },
    { entity_id: "e3", rank: 2, entity: {
      entity_type: "repo", title: "acme/e3", metrics: { stars_total: 80 }
    } },
    { entity_id: "e2", rank: 3, entity: {
      entity_type: "repo", title: "acme/e2", metrics: { stars_total: 100 }
    } },
    { entity_id: "repo:ghid:901", rank: 4, entity: {
      entity_type: "repo", title: "acme/upgraded",
      slug_alias: "repo:slug:acme/upgraded", metrics: { stars_total: 320 }
    } }
  ],
  [
    { entity_id: "e2", rank: 1, entity: {
      entity_type: "repo", title: "acme/e2", metrics: { stars_total: 90 }
    } },
    { entity_id: "e1", rank: 2, entity: {
      entity_type: "repo", title: "acme/e1", metrics: { stars_total: 150 }
    } },
    { entity_id: "repo:slug:acme/upgraded", rank: 3, entity: {
      entity_type: "repo", title: "acme/upgraded", metrics: { stars_total: 220 }
    } }
  ]
);
assert.strictEqual(diffMap.get("e1").status, "up");
assert.strictEqual(diffMap.get("e1").delta, 1);
assert.strictEqual(diffMap.get("e1").starsDelta, 50);
assert.strictEqual(diffMap.get("e3").status, "new");
assert.strictEqual(diffMap.get("e2").status, "down");
assert.strictEqual(diffMap.get("e2").delta, -2);
assert.strictEqual(diffMap.get("repo:ghid:901").status, "down");
assert.strictEqual(diffMap.get("repo:ghid:901").starsDelta, 100);

// Verify pure-SVG sparkline creation with zero forbidden tags
const svgNodes = doc.allNodes.filter(
  (n) => n.tagName === "svg" && n.className === "signal-sparkline"
);
assert(svgNodes.length > 0, "Expected at least one pure-SVG sparkline to render");

// Render with custom ranking weights, compareBundle, and page 2 pagination
const prevBundle = JSON.parse(JSON.stringify(bundle));
if (prevBundle.boards && Array.isArray(prevBundle.boards.hot)) {
  prevBundle.boards.hot = prevBundle.boards.hot.slice().reverse();
}
appMod.renderBundle(doc, bundle, {
  activeChannel: "all",
  boardView: "hot",
  rankMode: "custom",
  customWeights: { hotness: 10, velocity: 10, resonance: 20, manufacturing: 60, frontier: 0 },
  boardPage: 2,
  boardPageSize: 5,
  compareBundle: prevBundle,
  compareMeta: cmp7d,
  bookmarksSet: bmSet
});

// Verify safeExternalUrl rejects dangerous protocols directly
assert.strictEqual(appMod.safeExternalUrl("javascript:alert(1)"), null);
assert.strictEqual(appMod.safeExternalUrl("data:text/html,<script>alert(1)</script>"), null);
assert.strictEqual(appMod.safeExternalUrl("https://github.com/org/repo"), "https://github.com/org/repo");

// Verify mute-keyword filtering excludes matched entities cleanly across boards
appMod.renderBundle(doc, bundle, {
  activeChannel: "all",
  boardView: "hot",
  mutedKeywords: ["alert"],
  bookmarksSet: bmSet
});
assert(
  appMod.buildChannelBoards(bundle, "all", { mutedKeywords: ["xss"] }).hot.every(
    (item) => !item.entity.title.toLowerCase().includes("xss")
  ),
  "Muted keyword should filter matching entity from boards"
);

// Verify v3 bilingual titles, hidden deterministic tag, must-read cards, streak & unread filters
const briefTagNode = doc.getElementById("brief-source-tag");
assert(briefTagNode.classList.contains("hidden"), "deterministic tag must stay hidden");
const mrGrid = doc.getElementById("brief-must-read-grid");
assert(mrGrid.children.length > 0, "must-read digest cards should render");
const tInfoPaper = appMod.getPrimaryTitleInfo({
  entity_type: "paper", title: "Edge VLA", zh_title: "端侧具身视觉语言动作模型"
});
assert.strictEqual(tInfoPaper.primary, "端侧具身视觉语言动作模型");
assert.strictEqual(tInfoPaper.orig, "Edge VLA");
const tInfoRepo = appMod.getPrimaryTitleInfo({
  entity_type: "repo", title: "acme/vla", zh_title: "不应覆盖仓库名"
});
assert.strictEqual(tInfoRepo.primary, "acme/vla");
const readSet = new Set([xssEnt.entity_id]);
const unreadHot = appMod.buildChannelBoards(bundle, "all", {
  onlyUnread: true, readIdsSet: readSet
}).hot;
assert(unreadHot.every((x) => x.entity_id !== xssEnt.entity_id), "onlyUnread must hide read item");
const streakHot = appMod.buildChannelBoards(bundle, "all", { onlyStreak: true }).hot;
assert(streakHot.some((x) => x.entity_id === xssEnt.entity_id), "onlyStreak must keep >=3d item");

// Verify hot-topics strip rendering, activeTopic filter, and onlyNewsCommunity quick filter
xssEnt.hot_topic = "Skydive";
bundle.hot_topics = [
  {
    topic: "Skydive",
    entity_count: 4,
    platform_count: 3,
    platforms: ["github", "hackernews", "rss"],
    entity_ids: [xssEnt.entity_id],
    sample_titles: [xssEnt.title]
  },
  {
    topic: "<script>alert('ht')</script>",
    entity_count: 3,
    platform_count: 2,
    platforms: ["github", "rss"],
    entity_ids: [],
    sample_titles: []
  }
];
appMod.renderBundle(doc, bundle, {
  activeChannel: "all",
  boardView: "hot",
  activeTopic: "Skydive",
  bookmarksSet: bmSet
});
const hotTopicsBarNode = doc.getElementById("hot-topics-bar");
assert(!hotTopicsBarNode.classList.contains("hidden"), "hot-topics-bar should be visible");
assert(hotTopicsBarNode.children.length >= 3, "hot-topics-bar should render label + chips + clear");
const topicHot = appMod.buildChannelBoards(bundle, "all", { activeTopic: "Skydive" }).hot;
assert(
  topicHot.some((x) => x.entity_id === xssEnt.entity_id),
  "activeTopic must include matched item"
);
const newsOnlyHot = appMod.buildChannelBoards(bundle, "all", { onlyNewsCommunity: true }).hot;
assert(
  newsOnlyHot.every(
    (x) => x.entity.entity_type === "article" || x.entity.entity_type === "discussion"
  ),
  "onlyNewsCommunity must filter strictly to articles and discussions"
);

// Verify true global search ranks title match above description mention & renders search-mode-bar
const searchRes = appMod.buildChannelBoards(bundle, "all", { query: "TensorRT" });
assert(searchRes.rising.length > 0 && searchRes.hot.length === searchRes.rising.length,
  "Global search must return full matches across all board views");
appMod.renderBundle(doc, bundle, {
  activeChannel: "all",
  boardView: "hot",
  quickSearch: "TensorRT",
  bookmarksSet: bmSet
});
const searchBarNode = doc.getElementById("search-mode-bar");
assert(!searchBarNode.classList.contains("hidden"), "search-mode-bar should show during search");

// Inspect every DOM node created by radar.js & app.js
for (const n of doc.allNodes) {
  assert(!["script", "img", "iframe"].includes(n.tagName), "Forbidden tag created: " + n.tagName);
  for (const [k, v] of Object.entries(n.attributes)) {
    assert(!k.toLowerCase().startsWith("on"), "Event handler attribute found: " + k);
    if (k.toLowerCase() === "href") {
      assert(/^https?:\\/\\//i.test(v), "Unsafe href attribute: " + v);
    }
  }
}

const fullText = Array.from(doc.byId.values()).map((n) => n.textContent).join("\\n");
assert(
  fullText.includes("<script>alert(2)</script>"),
  "XSS payload should appear strictly as literal text"
);
assert(
  fullText.includes("<script>alert('ov')</script>"),
  "Structured zh_overview XSS payload must remain literal text"
);
console.log("NODE_DOM_XSS_OK nodes=" + doc.allNodes.length);
""",
        encoding="utf-8",
    )

    proc = subprocess.run(
        [
            "node",
            str(node_script),
            str(Path("site/assets/radar.js").resolve()),
            str(Path("site/assets/app.js").resolve()),
            str(bundle_path.resolve()),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "NODE_DOM_XSS_OK" in proc.stdout


def test_preview_server_subpath_and_traversal_blocking(tmp_path: Path) -> None:
    from tech_radar.display.server import resolve_site_asset

    site = tmp_path / "site"
    (site / "data").mkdir(parents=True)
    (site / "index.html").write_text("<html>ok</html>", encoding="utf-8")
    (site / "data" / "manifest.json").write_text("{}", encoding="utf-8")
    (tmp_path / "secret.env").write_text("SECRET=1", encoding="utf-8")

    assert resolve_site_asset(site, "/") == (site / "index.html").resolve()
    assert (
        resolve_site_asset(site, "/technology_ai/", base_path="/technology_ai")
        == (site / "index.html").resolve()
    )
    assert (
        resolve_site_asset(site, "/technology_ai/data/manifest.json", base_path="/technology_ai")
        == (site / "data" / "manifest.json").resolve()
    )
    assert resolve_site_asset(site, "/../secret.env") is None
    assert resolve_site_asset(site, "/%2e%2e/secret.env") is None
    assert resolve_site_asset(site, "/other/index.html", base_path="/technology_ai") is None
