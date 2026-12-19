(function (global) {
  "use strict";

  const SVG_NS = "http://www.w3.org/2000/svg";

  const TIER_LABELS = {
    deep_eval: "重点评估",
    track: "持续跟踪",
    watch: "早期观察",
    horizon: "远期风向"
  };

  const ENTITY_TYPE_LABELS = {
    repo: "开源项目",
    model: "开源模型",
    paper: "研究论文",
    space: "AI Space",
    article: "工程博客/发版",
    discussion: "社区讨论",
    post: "社交动态"
  };

  const RELATION_LABELS = {
    references_repo: "关联代码仓",
    referenced_by_paper: "被论文引用",
    referenced_by_article: "关联工程文章",
    discusses: "讨论指向"
  };

  const PLATFORM_NAMES = {
    github: "GitHub",
    huggingface: "Hugging Face",
    hackernews: "Hacker News",
    lobsters: "Lobsters",
    reddit: "Reddit",
    devto: "DEV.to",
    arxiv: "arXiv",
    rss: "工程博客/RSS",
    v2ex: "V2EX",
    community: "技术论坛",
    x: "X"
  };

  const GROUP_ORDER = [
    ["ai_models", "模型与智能体"],
    ["infra_data", "算力与工程"],
    ["industry_physical", "产业与物理"]
  ];

  const SHORT_DOMAIN_LABELS = {
    llm_foundation: "基础大模型",
    ai_agent: "AI Agent",
    multimodal_vision: "视觉与多模态",
    ml_dl_core: "机器学习",
    edge_inference: "端侧与推理",
    data_knowledge: "数据与检索",
    systems_devtools: "系统与工具",
    manufacturing_physical_ai: "制造与物理 AI"
  };

  function shortDomainLabel(dkey, fallback) {
    return SHORT_DOMAIN_LABELS[dkey] || fallback || dkey;
  }

  function formatCompactNumber(val) {
    const n = Number(val);
    if (!Number.isFinite(n)) return "";
    if (n >= 100000) return `${(n / 1000).toFixed(0)}k`;
    if (n >= 10000) return `${(n / 1000).toFixed(1)}k`;
    if (n >= 1000) return `${(n / 1000).toFixed(1)}k`;
    return String(Math.round(n));
  }

  const SOURCE_DISPLAY_NAMES = {
    github_trending: "GitHub 趋势榜",
    github_rising: "GitHub 增长榜",
    huggingface_models: "Hugging Face 模型",
    huggingface_papers: "Hugging Face 论文",
    huggingface_spaces: "Hugging Face Space",
    hackernews: "Hacker News",
    discourse_forums: "官方技术论坛 (Discourse)",
    hellogithub: "HelloGitHub 精选",
    v2ex_hot: "V2EX 技术节点",
    lobsters: "Lobsters 社区",
    devto: "DEV.to 社区",
    arxiv: "arXiv 论文",
    rss_feeds: "34 路工程博客与发版",
    reddit: "Reddit 社区",
    external_hotlist: "扩展热榜接口",
    x: "X / Twitter"
  };

  const STATUS_DISPLAY_NAMES = {
    ok: "正常",
    partial: "部分成功",
    disabled: "未启用",
    error: "异常",
    rate_limited: "限流",
    ok_empty: "无更新"
  };

  function formatDurationSec(ms) {
    const n = Number(ms);
    if (!Number.isFinite(n) || n <= 0) return "--";
    if (n < 1000) return `${Math.round(n)}ms`;
    return `${(n / 1000).toFixed(1)}s`;
  }

  function cleanSourceMessage(sr) {
    const msg = String((sr && sr.message) || "").trim();
    if (sr && sr.status === "disabled") return "可选扩展源（当前未启用）";
    if (/REDDIT_CLIENT_ID|X_BEARER_TOKEN|external_hotlist\.endpoints/i.test(msg)) {
      return "可选扩展源（当前未启用）";
    }
    if (!msg) return "--";
    let m;
    if ((m = msg.match(/^(\d+)\s+repos\s+across\s+(\d+)\s+pages$/i))) {
      return `共采集 ${m[1]} 个趋势项目（${m[2]} 页）`;
    }
    if ((m = msg.match(/^(\d+)\s+rising\s+repos$/i))) {
      return `共采集 ${m[1]} 个高增长项目`;
    }
    if ((m = msg.match(/^(\d+)\s+(?:HF\s+)?models$/i))) {
      return `共采集 ${m[1]} 个开源模型`;
    }
    if ((m = msg.match(/^(\d+)\s+(?:HF\s+)?daily\s+papers$/i))) {
      return `共采集 ${m[1]} 篇每日论文`;
    }
    if ((m = msg.match(/^(\d+)\s+(?:HF\s+)?spaces$/i))) {
      return `共采集 ${m[1]} 个热门 Space`;
    }
    if ((m = msg.match(/^(\d+)\s+HN\s+stories(?:\s*\(Firebase fallback(?:;\s*(.+))?\))?$/i))) {
      return m[2]
        ? `共采集 ${m[1]} 条 HN 讨论（已启用 Firebase 兜底）`
        : `共采集 ${m[1]} 条 HN 讨论`;
    }
    if ((m = msg.match(/^(\d+)\s+(?:forum\s+)?topics\s+across\s+(\d+)\s+(?:Discourse\s+sites|tech\s+forums)$/i))) {
      return `来自 ${m[2]} 个官方论坛共 ${m[1]} 条主题`;
    }
    if ((m = msg.match(/^(\d+)\s+HelloGitHub\s+picks$/i))) {
      return `共采集 ${m[1]} 个 HelloGitHub 精选项目`;
    }
    if ((m = msg.match(/^(\d+)\s+V2EX\s+(?:tech\s+)?topics(?:\s+across\s+(\d+)\s+feeds)?$/i))) {
      return m[2] ? `来自 ${m[2]} 个节点共 ${m[1]} 条讨论` : `共采集 ${m[1]} 条 V2EX 技术讨论`;
    }
    if ((m = msg.match(/^(\d+)\s+Lobsters\s+stories$/i))) {
      return `共采集 ${m[1]} 条 Lobsters 讨论`;
    }
    if ((m = msg.match(/^(\d+)\s+dev\.to\s+(?:posts|articles)(?:\s+across\s+(\d+)\s+tags)?$/i))) {
      return m[2] ? `覆盖 ${m[2]} 个标签共 ${m[1]} 篇技术文章` : `共采集 ${m[1]} 篇 DEV.to 技术文章`;
    }
    if ((m = msg.match(/^(\d+)\s+papers\s*\((\d+)\s+cats\)$/i))) {
      return `覆盖 ${m[2]} 个学科共 ${m[1]} 篇论文`;
    }
    if ((m = msg.match(/^(\d+)\s+items\s+across\s+(\d+)\s+feeds$/i))) {
      return `覆盖 ${m[2]} 路源共 ${m[1]} 篇更新`;
    }
    return msg;
  }

  function formatPrimaryRowMetric(ent, bkey, entry) {
    const m = (ent && ent.metrics) || {};
    const badge = (entry && entry.basis_badge) || "";
    if (bkey === "rising" || badge.includes("/天")) {
      const rate = ent && ent.velocity && ent.velocity.net_rate_per_day;
      const metricName = (ent && ent.velocity && ent.velocity.metric_name) || "";
      let unit = "★/天";
      if (metricName === "likes" || ent.entity_type === "model" || ent.entity_type === "space") {
        unit = "♥/天";
      } else if (metricName === "upvotes" || ent.entity_type === "paper") {
        unit = "▲/天";
      } else if (metricName === "points" || ent.entity_type === "discussion") {
        unit = "热度/天";
      }
      if (Number.isFinite(rate) && rate > 0) {
        const rounded = rate >= 100 ? Math.round(rate).toLocaleString() : rate.toFixed(1);
        return { text: `+${rounded} ${unit}`, isVelocity: true };
      }
      const cleanBadge = badge.replace(/\s*\([^)]*\)\s*/g, "").trim();
      return { text: cleanBadge || badge, isVelocity: true };
    }
    if (bkey === "latest") {
      const cleanDate = badge.replace(/^发布\s*/, "").replace(/\s*UTC$/, "").trim();
      return { text: cleanDate || formatUtcShort(ent.event_at_utc).replace(/^发布\s*/, "").replace(/\s*UTC$/, ""), isVelocity: false };
    }
    if (m.stars_total !== undefined && m.stars_total > 0) {
      return { text: `★ ${formatCompactNumber(m.stars_total)}`, isVelocity: false };
    }
    if (m.upvotes !== undefined && m.upvotes > 0) {
      return { text: `▲ ${Math.round(m.upvotes)}`, isVelocity: false };
    }
    if (m.likes !== undefined && m.likes > 0) {
      return { text: `♥ ${formatCompactNumber(m.likes)}`, isVelocity: false };
    }
    if (m.reactions !== undefined && m.reactions > 0) {
      return { text: `♥ ${formatCompactNumber(m.reactions)}`, isVelocity: false };
    }
    if (m.points !== undefined && m.points > 0) {
      const plats = (ent && ent.platforms) || [];
      if (plats.includes("hackernews")) {
        return { text: `HN ${Math.round(m.points)}`, isVelocity: false };
      }
      if (plats.includes("lobsters")) {
        return { text: `Lobsters ${Math.round(m.points)}`, isVelocity: false };
      }
      if (plats.includes("v2ex")) {
        return { text: `V2EX ${Math.round(m.points)}`, isVelocity: false };
      }
      if (plats.includes("community")) {
        return { text: `论坛 ${Math.round(m.points)}`, isVelocity: false };
      }
      return { text: `${Math.round(m.points)} 热度`, isVelocity: false };
    }
    if (Array.isArray(ent.community_evidence) && ent.community_evidence.length > 0) {
      const best = ent.community_evidence.reduce((a, b) => ((b.points || 0) > (a.points || 0) ? b : a));
      if (best && best.points > 0) {
        const lbl = best.platform === "lobsters"
          ? "Lobsters"
          : (best.platform === "reddit" ? "Reddit" : (best.platform === "community" ? "论坛" : "HN"));
        return { text: `${lbl} ${Math.round(best.points)}`, isVelocity: false };
      }
    }
    const cleanFallback = badge
      .replace(/\s*\([^)]*\)\s*/g, "")
      .replace(/E1_research_paper/g, "前沿论文")
      .replace(/E2_early_breakout/g, "早期新星")
      .replace(/E3_lab_frontier/g, "实验室前沿")
      .replace(/,\s*/g, " · ")
      .trim();
    return { text: cleanFallback, isVelocity: false };
  }

  function formatReleaseOptionLabel(r, dateCounts) {
    const d = r && r.report_date ? String(r.report_date) : "";
    if (!d) return (r && r.run_id) || "";
    if ((dateCounts.get(d) || 0) <= 1) return d;
    try {
      const dt = new Date(r.as_of_utc);
      if (!Number.isNaN(dt.getTime())) {
        const bj = new Date(dt.getTime() + 8 * 3600000);
        const hh = String(bj.getUTCHours()).padStart(2, "0");
        const mi = String(bj.getUTCMinutes()).padStart(2, "0");
        return `${d} ${hh}:${mi}`;
      }
    } catch (_e) {
      /* fallback */
    }
    return d;
  }

  const BOOKMARKS_KEY = "techpulse_bookmarks_v1";
  const BOOKMARK_SNAPSHOTS_KEY = "techpulse_bookmark_snapshots_v1";
  const READ_IDS_KEY = "techpulse_read_ids_v1";
  const PREFS_KEY = "techpulse_prefs_v1";

  function loadReadIds() {
    try {
      if (!global.localStorage) return new Set();
      const raw = global.localStorage.getItem(READ_IDS_KEY);
      if (!raw) return new Set();
      const parsed = JSON.parse(raw);
      return Array.isArray(parsed) ? new Set(parsed.map(String)) : new Set();
    } catch (_e) {
      return new Set();
    }
  }

  function saveReadIds(readSet) {
    try {
      if (!global.localStorage || !readSet) return;
      const arr = Array.from(readSet);
      global.localStorage.setItem(READ_IDS_KEY, JSON.stringify(arr.slice(-1000)));
    } catch (_e) {
      /* ignore quota errors */
    }
  }

  function getPrimaryTitleInfo(ent) {
    if (!ent) return { primary: "", orig: "" };
    if (ent.llm && ent.llm.zh_title && ent.llm.zh_title.trim()) {
      const zh = ent.llm.zh_title.trim();
      return { primary: zh, orig: zh !== ent.title ? ent.title : "" };
    }
    if (
      ["paper", "article", "discussion"].includes(ent.entity_type)
      && ent.zh_title
      && ent.zh_title.trim()
      && ent.zh_title.trim() !== ent.title
    ) {
      return { primary: ent.zh_title.trim(), orig: ent.title };
    }
    return { primary: ent.title || "", orig: "" };
  }
  const DEFAULT_CUSTOM_WEIGHTS = {
    hotness: 35,
    velocity: 30,
    resonance: 15,
    manufacturing: 15,
    frontier: 5
  };

  function clampInt(val, minVal, maxVal, fallback) {
    const n = Number(val);
    if (!Number.isFinite(n)) return fallback;
    return Math.min(maxVal, Math.max(minVal, Math.round(n)));
  }

  function sanitizeWeights(raw) {
    const src = raw && typeof raw === "object" ? raw : {};
    return {
      hotness: clampInt(src.hotness, 0, 100, DEFAULT_CUSTOM_WEIGHTS.hotness),
      velocity: clampInt(src.velocity, 0, 100, DEFAULT_CUSTOM_WEIGHTS.velocity),
      resonance: clampInt(src.resonance, 0, 100, DEFAULT_CUSTOM_WEIGHTS.resonance),
      manufacturing: clampInt(src.manufacturing, 0, 100, DEFAULT_CUSTOM_WEIGHTS.manufacturing),
      frontier: clampInt(src.frontier, 0, 100, DEFAULT_CUSTOM_WEIGHTS.frontier)
    };
  }

  const WEIGHT_PRESETS = {
    balanced: { hotness: 35, velocity: 30, resonance: 15, manufacturing: 15, frontier: 5 },
    agent_llm: { hotness: 30, velocity: 35, resonance: 20, manufacturing: 0, frontier: 15 },
    mfg_edge: { hotness: 20, velocity: 20, resonance: 15, manufacturing: 35, frontier: 10 }
  };

  function parseMutedKeywords(raw) {
    if (!raw) return [];
    const list = Array.isArray(raw) ? raw : String(raw).split(/[,，\n;；]/);
    return Array.from(new Set(list.map((s) => String(s).trim().toLowerCase()).filter(Boolean))).slice(0, 40);
  }

  function isMutedByUser(ent, mutedKeywords) {
    if (!ent || !Array.isArray(mutedKeywords) || mutedKeywords.length === 0) return false;
    const blob = [
      ent.title || "",
      ent.zh_title || "",
      ent.zh_overview || "",
      ent.overview || "",
      ent.description || "",
      (ent.tags || []).join(" "),
      (ent.llm && ent.llm.zh_title) || ""
    ].join(" ").toLowerCase();
    return mutedKeywords.some((kw) => kw && blob.includes(kw));
  }

  function buildMorningBriefText(bundle, mutedKeywords) {
    if (!bundle) return "";
    const muted = Array.isArray(mutedKeywords) ? mutedKeywords : [];
    const visible = (bundle.entities || []).filter((e) => !e.is_excluded && !isMutedByUser(e, muted));
    const byId = new Map(visible.map((e) => [e.entity_id, e]));
    const resCnt = visible.filter((e) => (e.resonance_count || 1) >= 2).length;
    const lines = [
      `📡 TechPulse Radar ${bundle.report_date} 技术情报早报（信号 ${visible.length} 条 · 跨源共振 ${resCnt} 条）`,
      ""
    ];
    const addTop = (title, bkey, n) => {
      const picked = ((bundle.boards && bundle.boards[bkey]) || [])
        .map((be) => ({ be, ent: byId.get(be.entity_id) }))
        .filter((x) => x.ent)
        .slice(0, n);
      if (!picked.length) return;
      lines.push(title);
      picked.forEach(({ be, ent }) => {
        const ov = trimSentence(pickStructuredSummary(ent).overview, 52);
        const badge = trimSentence(be.basis_badge || be.metric_summary || "", 28);
        const disp = getPrimaryTitleInfo(ent).primary;
        lines.push(`- #${be.rank} ${disp}${badge ? `（${badge}）` : ""}${ov ? `：${ov}` : ""}${ent.url ? ` ${ent.url}` : ""}`);
      });
      lines.push("");
    };
    addTop("🚀 增长最快 Top 3", "rising", 3);
    addTop("🔥 社区最火 Top 3", "hot", 3);
    const mfg = visible
      .filter((e) => (e.manufacturing_score || 0) >= 30 || ["manufacturing_physical_ai", "edge_inference", "multimodal_vision"].includes(e.primary_domain))
      .sort((a, b) => (b.manufacturing_score || 0) - (a.manufacturing_score || 0) || (b.hotness_score || 0) - (a.hotness_score || 0))
      .slice(0, 3);
    if (mfg.length) {
      lines.push("🏭 工业制造 / 端侧物理 AI 重点");
      mfg.forEach((ent) => {
        const note = trimSentence(ent.engineering_takeaway || pickStructuredSummary(ent).overview, 60);
        lines.push(`- ${getPrimaryTitleInfo(ent).primary}（制造 ${ent.manufacturing_score || 0}）：${note}${ent.url ? ` ${ent.url}` : ""}`);
      });
      lines.push("");
    }
    addTop("🔮 未来前沿 Top 2", "future", 2);
    return lines.join("\n").trim();
  }

  function loadPrefs() {
    const defaults = {
      boardPageSize: 20,
      explorerPageSize: 50,
      rankMode: "default",
      compareMode: "auto_7d",
      theme: null,
      expandAll: false,
      mutedKeywords: [],
      customWeights: { ...DEFAULT_CUSTOM_WEIGHTS }
    };
    try {
      if (!global.localStorage) return defaults;
      const raw = global.localStorage.getItem(PREFS_KEY);
      if (!raw) return defaults;
      const parsed = JSON.parse(raw);
      return {
        boardPageSize: [15, 20, 50, 100].includes(Number(parsed.boardPageSize))
          ? Number(parsed.boardPageSize)
          : defaults.boardPageSize,
        explorerPageSize: [20, 50, 100].includes(Number(parsed.explorerPageSize))
          ? Number(parsed.explorerPageSize)
          : defaults.explorerPageSize,
        rankMode: typeof parsed.rankMode === "string" ? parsed.rankMode : defaults.rankMode,
        compareMode: typeof parsed.compareMode === "string" ? parsed.compareMode : defaults.compareMode,
        theme: parsed.theme === "dark" || parsed.theme === "light" ? parsed.theme : null,
        expandAll: Boolean(parsed.expandAll),
        mutedKeywords: parseMutedKeywords(parsed.mutedKeywords),
        customWeights: sanitizeWeights(parsed.customWeights)
      };
    } catch (_e) {
      return defaults;
    }
  }

  function savePrefs(state) {
    try {
      if (!global.localStorage) return;
      global.localStorage.setItem(PREFS_KEY, JSON.stringify({
        boardPageSize: state.boardPageSize,
        explorerPageSize: state.explorerPageSize,
        rankMode: state.rankMode,
        compareMode: state.compareMode,
        theme: state.theme || null,
        expandAll: Boolean(state.expandAll),
        mutedKeywords: state.mutedKeywords || [],
        customWeights: state.customWeights
      }));
    } catch (_e) {
      /* ignore sandbox errors */
    }
  }

  function loadBookmarkSnapshots() {
    try {
      if (!global.localStorage) return new Map();
      const raw = global.localStorage.getItem(BOOKMARK_SNAPSHOTS_KEY);
      if (!raw) return new Map();
      const parsed = JSON.parse(raw);
      if (!parsed || typeof parsed !== "object") return new Map();
      return new Map(Object.entries(parsed));
    } catch (_e) {
      return new Map();
    }
  }

  function saveBookmarkSnapshots(snapMap) {
    try {
      if (!global.localStorage) return;
      const obj = {};
      let count = 0;
      snapMap.forEach((val, key) => {
        if (count < 200) {
          obj[key] = val;
          count += 1;
        }
      });
      global.localStorage.setItem(BOOKMARK_SNAPSHOTS_KEY, JSON.stringify(obj));
    } catch (_e) {
      /* ignore quota errors */
    }
  }

  function loadBookmarks() {
    try {
      if (!global.localStorage) return new Set();
      const raw = global.localStorage.getItem(BOOKMARKS_KEY);
      if (!raw) return new Set();
      const parsed = JSON.parse(raw);
      return Array.isArray(parsed) ? new Set(parsed.map(String)) : new Set();
    } catch (_e) {
      return new Set();
    }
  }

  function saveBookmarks(bookSet) {
    try {
      if (global.localStorage) {
        global.localStorage.setItem(BOOKMARKS_KEY, JSON.stringify(Array.from(bookSet)));
      }
    } catch (_e) {
      /* ignore quota/sandbox errors */
    }
  }

  function safeExternalUrl(raw) {
    if (!raw || typeof raw !== "string") return null;
    try {
      const parsed = new URL(raw.trim());
      if (parsed.protocol === "https:" || parsed.protocol === "http:") {
        return raw.trim();
      }
      return null;
    } catch (_err) {
      return null;
    }
  }

  function createEl(doc, tag, className, text) {
    const el = doc.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined && text !== null) el.textContent = String(text);
    return el;
  }

  function trimSentence(text, maxChars) {
    const cleaned = String(text || "").replace(/\s+/g, " ").trim();
    if (cleaned.length <= maxChars) return cleaned;
    const win = cleaned.slice(0, maxChars);
    for (const sep of ["。", "！", "？", ". ", "! ", "? "]) {
      const idx = win.lastIndexOf(sep);
      if (idx >= Math.floor(maxChars / 2)) {
        return win.slice(0, idx + sep.trimEnd().length).trim();
      }
    }
    const sp = win.lastIndexOf(" ");
    return (sp >= Math.floor(maxChars / 2) ? win.slice(0, sp) : win).trim() + "…";
  }

  function formatUtcShort(isoStr) {
    if (!isoStr) return "";
    try {
      const d = new Date(isoStr);
      const mm = String(d.getUTCMonth() + 1).padStart(2, "0");
      const dd = String(d.getUTCDate()).padStart(2, "0");
      const hh = String(d.getUTCHours()).padStart(2, "0");
      const mi = String(d.getUTCMinutes()).padStart(2, "0");
      return `发布 ${mm}-${dd} ${hh}:${mi} UTC`;
    } catch (_e) {
      return "";
    }
  }

  function createSafeLinkOrSpan(doc, title, url, className) {
    const safeUrl = safeExternalUrl(url);
    if (safeUrl) {
      const a = createEl(doc, "a", className, title);
      a.setAttribute("href", safeUrl);
      a.setAttribute("target", "_blank");
      a.setAttribute("rel", "noopener noreferrer");
      a.addEventListener("click", (ev) => ev.stopPropagation());
      return a;
    }
    return createEl(doc, "span", className, title);
  }

  function matchesChannel(ent, channelKey, bookmarksSet) {
    if (!channelKey || channelKey === "all") return true;
    if (channelKey === "__bookmarks__") {
      return Boolean(bookmarksSet && bookmarksSet.has(ent.entity_id));
    }
    const matched = Array.isArray(ent.matched_domains) ? ent.matched_domains : [];
    if (channelKey === "manufacturing_physical_ai") {
      return matched.includes(channelKey) || (ent.manufacturing_score || 0) >= 30;
    }
    return matched.includes(channelKey);
  }

  function matchesSearchQuery(ent, q) {
    if (!q) return true;
    const needle = String(q).trim().toLowerCase();
    if (!needle) return true;
    const hay = [
      ent.title,
      ent.zh_title,
      ent.description,
      ent.overview,
      ent.zh_overview,
      (ent.features || []).join(" "),
      (ent.zh_features || []).join(" "),
      ent.core_excerpt,
      ent.zh_excerpt,
      (ent.tags || []).join(" "),
      ent.llm && ent.llm.zh_title,
      ent.llm && ent.llm.zh_overview,
      ent.llm && Array.isArray(ent.llm.zh_features) ? ent.llm.zh_features.join(" ") : ""
    ].filter(Boolean).join(" ").toLowerCase();
    return hay.includes(needle);
  }

  function formatMetricSummary(ent) {
    const m = ent.metrics || {};
    const plats = ent.platforms || [];
    const parts = [];
    if (m.stars_total !== undefined) parts.push(`★ ${Math.round(m.stars_total).toLocaleString()}`);
    if (m.upvotes !== undefined) parts.push(`▲ ${Math.round(m.upvotes)} 赞`);
    if (m.likes !== undefined) parts.push(`♥ ${Math.round(m.likes)} 喜欢`);
    if (m.reactions !== undefined) parts.push(`♥ ${Math.round(m.reactions)} 反应`);
    if (m.points !== undefined) {
      const pts = Math.round(m.points);
      if (plats.includes("lobsters") && !plats.includes("hackernews")) {
        parts.push(`Lobsters ${pts} pts`);
      } else if (plats.includes("reddit") && !plats.includes("hackernews")) {
        parts.push(`Reddit ${pts} pts`);
      } else if (plats.includes("v2ex") && !plats.includes("hackernews")) {
        parts.push(`V2EX ${pts} 回复`);
      } else if (plats.includes("community") && !plats.includes("hackernews")) {
        parts.push(`论坛 ${pts} 互动`);
      } else {
        parts.push(`HN ${pts} pts`);
      }
    }
    if (Array.isArray(ent.community_evidence) && ent.community_evidence.length > 0) {
      const best = ent.community_evidence.reduce((a, b) => (b.points > a.points ? b : a));
      const lbl = best.platform === "lobsters"
        ? "Lobsters"
        : (best.platform === "reddit" ? "Reddit" : (best.platform === "community" ? "论坛" : "HN"));
      parts.push(`${lbl} +${best.points}`);
    }
    if ((ent.resonance_count || 1) > 1) {
      parts.push(`跨源共振×${ent.resonance_count}`);
    }
    return parts.join(" · ");
  }

  function pickDescriptionText(ent) {
    const zhSummary = ent.llm && (ent.llm.zh_overview || ent.llm.zh_summary)
      ? (ent.llm.zh_overview || ent.llm.zh_summary).trim()
      : "";
    if (zhSummary) return zhSummary;
    const zhOverview = (ent.zh_overview || "").trim();
    if (zhOverview) return zhOverview;
    const zhExcerpt = (ent.zh_excerpt || "").trim();
    if (zhExcerpt) return zhExcerpt;
    const overview = (ent.overview || "").trim();
    if (overview) return overview;
    const core = (ent.core_excerpt || "").trim();
    if (core) return core;
    const rawDesc = trimSentence(ent.description, 320);
    if (rawDesc) return rawDesc;
    const platNames = (ent.platforms || []).map((p) => PLATFORM_NAMES[p] || p).join("/");
    const tags = (ent.tags || []).slice(0, 4).join("、");
    if (tags) return `${platNames} 收录热点项目，核心涉及 ${tags}。`;
    return `${platNames || "公开社区"}高关注技术动态。`;
  }

  function pickStructuredSummary(ent) {
    const detTakeaway = (ent.engineering_takeaway || "").trim();
    if (ent.llm && (ent.llm.zh_overview || ent.llm.zh_summary)) {
      const ov = (ent.llm.zh_overview || ent.llm.zh_summary || "").trim();
      const feats = Array.isArray(ent.llm.zh_features)
        ? ent.llm.zh_features.map((s) => String(s || "").trim()).filter(Boolean)
        : [];
      return {
        overview: ov,
        features: feats.slice(0, 3),
        takeaway: (ent.llm.manufacturing_takeaway || "").trim() || detTakeaway
      };
    }
    const zhOv = (ent.zh_overview || "").trim();
    const zhFeats = Array.isArray(ent.zh_features)
      ? ent.zh_features.map((s) => String(s || "").trim()).filter(Boolean)
      : [];
    if (zhOv || zhFeats.length > 0) {
      return {
        overview: zhOv || pickDescriptionText(ent),
        features: zhFeats.slice(0, 3),
        takeaway: detTakeaway
      };
    }
    const ov = (ent.overview || "").trim();
    const feats = Array.isArray(ent.features)
      ? ent.features.map((s) => String(s || "").trim()).filter(Boolean)
      : [];
    if (ov || feats.length > 0) {
      return {
        overview: ov || pickDescriptionText(ent),
        features: feats.slice(0, 3),
        takeaway: detTakeaway
      };
    }
    return { overview: pickDescriptionText(ent), features: [], takeaway: detTakeaway };
  }

  function createSparklineSvg(doc, values, opts) {
    if (!Array.isArray(values) || values.length < 2) return null;
    const nums = values.map(Number).filter((n) => Number.isFinite(n));
    if (nums.length < 2) return null;
    const o = opts || {};
    const w = o.width || 62;
    const h = o.height || 18;
    const pad = o.pad || 2;
    const minV = Math.min(...nums);
    const maxV = Math.max(...nums);
    const span = maxV - minV;
    const pts = nums.map((val, idx) => {
      const x = pad + (idx / Math.max(1, nums.length - 1)) * (w - pad * 2);
      const y = span > 0
        ? h - pad - ((val - minV) / span) * (h - pad * 2)
        : h / 2;
      return [x, y];
    });
    const strokeColor = o.color || (nums[nums.length - 1] >= nums[0] ? "var(--green)" : "var(--amber)");
    const svg = doc.createElementNS(SVG_NS, "svg");
    svg.setAttribute("viewBox", `0 0 ${w} ${h}`);
    svg.setAttribute("width", String(w));
    svg.setAttribute("height", String(h));
    svg.setAttribute("class", o.className || "signal-sparkline");
    svg.setAttribute("aria-hidden", "true");
    const polyline = doc.createElementNS(SVG_NS, "polyline");
    polyline.setAttribute("fill", "none");
    polyline.setAttribute("stroke", strokeColor);
    polyline.setAttribute("stroke-width", String(o.strokeWidth || 1.6));
    polyline.setAttribute("stroke-linecap", "round");
    polyline.setAttribute("stroke-linejoin", "round");
    polyline.setAttribute("points", pts.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" "));
    svg.appendChild(polyline);
    const last = pts[pts.length - 1];
    const dot = doc.createElementNS(SVG_NS, "circle");
    dot.setAttribute("cx", last[0].toFixed(1));
    dot.setAttribute("cy", last[1].toFixed(1));
    dot.setAttribute("r", String(o.dotRadius || 2.1));
    dot.setAttribute("fill", strokeColor);
    svg.appendChild(dot);
    return svg;
  }

  function computeCustomScore(ent, weights) {
    if (!ent) return 0;
    const w = sanitizeWeights(weights);
    const totalW = w.hotness + w.velocity + w.resonance + w.manufacturing + w.frontier;
    if (totalW <= 0) return Number((ent.hotness_score || 0).toFixed(1));
    const hot = Number(ent.hotness_score || 0);
    const vel = ent.velocity && ent.velocity.velocity_score !== null && ent.velocity.velocity_score !== undefined
      ? Number(ent.velocity.velocity_score)
      : 0;
    const res = Math.min(100, Math.max(0, ((ent.resonance_count || 1) - 1) * 35));
    const mfg = Number(ent.manufacturing_score || 0);
    const fro = Number(ent.frontier_score || 0);
    const weighted = (hot * w.hotness + vel * w.velocity + res * w.resonance + mfg * w.manufacturing + fro * w.frontier) / totalW;
    return Math.round(weighted * 10) / 10;
  }

  function eventTimestampMs(ent) {
    const raw = (ent && (ent.event_at_utc || ent.published_at_utc || ent.activity_at_utc)) || "";
    const ms = Date.parse(raw);
    return Number.isFinite(ms) ? ms : 0;
  }

  function rankScoreForMode(ent, rankMode, customWeights) {
    if (!ent) return 0;
    if (rankMode === "balanced") return computeCustomScore(ent, DEFAULT_CUSTOM_WEIGHTS);
    if (rankMode === "custom") return computeCustomScore(ent, customWeights);
    if (rankMode === "velocity") {
      return (ent.velocity && ent.velocity.velocity_score !== null && ent.velocity.velocity_score !== undefined)
        ? Number(ent.velocity.velocity_score)
        : -1;
    }
    if (rankMode === "hotness") return Number(ent.hotness_score || 0);
    if (rankMode === "manufacturing") return Number(ent.manufacturing_score || 0);
    if (rankMode === "resonance") return Number(ent.resonance_count || 1);
    if (rankMode === "latest") return eventTimestampMs(ent);
    return Number(ent.hotness_score || 0);
  }

  function badgeForRankMode(ent, rankMode, customWeights, defaultBadge) {
    if (!rankMode || rankMode === "default") return defaultBadge || "";
    if (rankMode === "balanced") return `综合 ${computeCustomScore(ent, DEFAULT_CUSTOM_WEIGHTS).toFixed(1)}`;
    if (rankMode === "custom") return `自定义 ${computeCustomScore(ent, customWeights).toFixed(1)}`;
    if (rankMode === "manufacturing") return `制造 ${ent.manufacturing_score || 0} 分`;
    if (rankMode === "resonance") return `共振 ×${ent.resonance_count || 1}`;
    if (rankMode === "hotness") return `热度 ${(ent.hotness_score || 0).toFixed(1)}`;
    if (rankMode === "velocity") return (ent.velocity && ent.velocity.display_label) || "增速待积累";
    if (rankMode === "latest") return formatUtcShort(ent.event_at_utc || ent.published_at_utc) || "近期活跃";
    return defaultBadge || "";
  }

  function sortBoardEntries(entries, rankMode, customWeights) {
    if (!rankMode || rankMode === "default") {
      return entries.map((item, idx) => ({ ...item, rank: idx + 1 }));
    }
    const sorted = entries.slice().sort((a, b) => {
      const sa = rankScoreForMode(a.entity, rankMode, customWeights);
      const sb = rankScoreForMode(b.entity, rankMode, customWeights);
      if (sb !== sa) return sb - sa;
      if (rankMode === "velocity") {
        const ra = (a.entity.velocity && a.entity.velocity.net_rate_per_day) || 0;
        const rb = (b.entity.velocity && b.entity.velocity.net_rate_per_day) || 0;
        if (rb !== ra) return rb - ra;
      }
      const hd = (b.entity.hotness_score || 0) - (a.entity.hotness_score || 0);
      if (hd !== 0) return hd;
      return String(a.entity_id || "").localeCompare(String(b.entity_id || ""));
    });
    return sorted.map((item, idx) => ({
      ...item,
      rank: idx + 1,
      basis_badge: badgeForRankMode(item.entity, rankMode, customWeights, item.basis_badge)
    }));
  }

  function paginateItems(items, page, pageSize) {
    const list = Array.isArray(items) ? items : [];
    const safeSize = clampInt(pageSize, 1, 200, 20);
    const totalItems = list.length;
    const totalPages = Math.max(1, Math.ceil(totalItems / safeSize));
    const safePage = clampInt(page, 1, totalPages, 1);
    const startIdx = (safePage - 1) * safeSize;
    const endIdx = Math.min(totalItems, startIdx + safeSize);
    return {
      page: safePage,
      pageSize: safeSize,
      totalItems,
      totalPages,
      startIdx,
      endIdx,
      slice: list.slice(startIdx, endIdx)
    };
  }

  function pickCompareRelease(manifest, currentRunId, compareMode) {
    if (!manifest || !Array.isArray(manifest.releases) || !compareMode || compareMode === "none") {
      return null;
    }
    const valid = manifest.releases.filter((r) => r && r.run_id && r.publish_status !== "rejected");
    const current = valid.find((r) => r.run_id === currentRunId) || valid[0];
    if (!current) return null;
    const currMs = Date.parse(current.as_of_utc || "");
    const others = valid.filter((r) => r.run_id !== current.run_id);
    if (others.length === 0) return null;

    const older = others.filter((r) => {
      const ms = Date.parse(r.as_of_utc || "");
      return Number.isFinite(currMs) && Number.isFinite(ms) ? ms < currMs : true;
    });
    const candidates = older.length > 0 ? older : others;

    let chosen = null;
    let isFallback = false;
    if (compareMode === "auto_prev") {
      chosen = candidates[0];
    } else if (compareMode === "auto_7d") {
      const targetMs = 7 * 86400000;
      const diffDayPool = candidates.filter((r) => {
        const dt = currMs - Date.parse(r.as_of_utc || "");
        return (r.report_date && r.report_date !== current.report_date) || dt >= 12 * 3600000;
      });
      const pool = diffDayPool.length > 0 ? diffDayPool : candidates;
      chosen = pool.slice().sort((a, b) => {
        const da = Math.abs((currMs - Date.parse(a.as_of_utc || "")) - targetMs);
        const db = Math.abs((currMs - Date.parse(b.as_of_utc || "")) - targetMs);
        return da - db;
      })[0];
      const actualDays = Math.abs(currMs - Date.parse(chosen.as_of_utc || "")) / 86400000;
      isFallback = Math.abs(actualDays - 7) > 2;
    } else {
      chosen = others.find((r) => r.run_id === compareMode) || null;
    }
    if (!chosen) return null;
    const deltaMs = currMs - Date.parse(chosen.as_of_utc || "");
    const daysDiff = Number.isFinite(deltaMs) ? Math.max(0, Math.round((deltaMs / 86400000) * 10) / 10) : null;
    return {
      entry: chosen,
      daysDiff,
      isFallback,
      mode: compareMode
    };
  }

  function computeRankDiffMap(currentEntries, compareEntries) {
    const prevById = new Map();
    (compareEntries || []).forEach((item, idx) => {
      if (!item || !item.entity_id) return;
      const rec = {
        rank: item.rank || (idx + 1),
        entity: item.entity || null
      };
      if (!prevById.has(item.entity_id)) {
        prevById.set(item.entity_id, rec);
      }
      if (item.entity && item.entity.slug_alias && !prevById.has(item.entity.slug_alias)) {
        prevById.set(item.entity.slug_alias, rec);
      }
      if (item.entity && item.entity.entity_type === "repo" && item.entity.title && item.entity.title.includes("/")) {
        const legacyKey = `repo:slug:${String(item.entity.title).trim().toLowerCase()}`;
        if (!prevById.has(legacyKey)) prevById.set(legacyKey, rec);
      }
    });
    const map = new Map();
    (currentEntries || []).forEach((item, idx) => {
      if (!item || !item.entity_id) return;
      const currRank = item.rank || (idx + 1);
      let prev = prevById.get(item.entity_id);
      if (!prev && item.entity && item.entity.slug_alias) {
        prev = prevById.get(item.entity.slug_alias);
      }
      if (!prev && item.entity && item.entity.entity_type === "repo" && item.entity.title && item.entity.title.includes("/")) {
        prev = prevById.get(`repo:slug:${String(item.entity.title).trim().toLowerCase()}`);
      }
      if (!prev) {
        map.set(item.entity_id, {
          currRank,
          prevRank: null,
          delta: null,
          status: "new",
          starsDelta: null
        });
        return;
      }
      const delta = prev.rank - currRank;
      let starsDelta = null;
      const currStars = item.entity && item.entity.metrics && item.entity.metrics.stars_total;
      const prevStars = prev.entity && prev.entity.metrics && prev.entity.metrics.stars_total;
      if (typeof currStars === "number" && typeof prevStars === "number") {
        starsDelta = Math.round(currStars - prevStars);
      }
      map.set(item.entity_id, {
        currRank,
        prevRank: prev.rank,
        delta,
        status: delta > 0 ? "up" : (delta < 0 ? "down" : "same"),
        starsDelta
      });
    });
    return map;
  }

  function matchesEntityTypeFilter(ent, filterVal, onlyNewsCommunity) {
    if (!ent) return false;
    if (onlyNewsCommunity) {
      return ent.entity_type === "article" || ent.entity_type === "discussion";
    }
    if (!filterVal || filterVal === "all") return true;
    if (filterVal === "__news_community__") {
      return ent.entity_type === "article" || ent.entity_type === "discussion";
    }
    return ent.entity_type === filterVal;
  }

  function searchRelevanceScore(ent, q) {
    if (!ent || !q) return 0;
    const needle = String(q).trim().toLowerCase();
    if (!needle) return 0;
    const titles = [
      ent.title || "",
      ent.zh_title || "",
      (ent.llm && ent.llm.zh_title) || ""
    ].join(" ").toLowerCase();
    const esc = needle.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const boundaryRe = new RegExp(`(?<![a-z0-9])${esc}(?![a-z0-9])`, "i");
    let score = 0;
    if (boundaryRe.test(titles)) score += 120;
    else if (titles.includes(needle)) score += 90;
    if (ent.hot_topic && String(ent.hot_topic).toLowerCase() === needle) score += 70;
    else if (ent.hot_topic && String(ent.hot_topic).toLowerCase().includes(needle)) score += 45;
    if (score === 0) score += 20;
    return score + (Number(ent.hotness_score || 0) * 0.35);
  }

  function isOfficialLabArticle(ent) {
    if (!ent || ent.entity_type !== "article") return false;
    if (Array.isArray(ent.frontier_reasons) && ent.frontier_reasons.includes("E3_lab_frontier")) {
      return true;
    }
    const auth0 = ((ent.authors && ent.authors[0]) || "").toLowerCase();
    return [
      "openai news",
      "google deepmind",
      "google research blog",
      "hugging face blog",
      "pytorch blog",
      "nvidia developer blog"
    ].includes(auth0);
  }

  function matchesTopicFilter(ent, activeTopic) {
    if (!activeTopic) return true;
    if (!ent) return false;
    const needle = String(activeTopic).trim().toLowerCase();
    if (!needle) return true;
    if (ent.hot_topic && String(ent.hot_topic).toLowerCase() === needle) {
      return true;
    }
    const titles = [ent.title || "", ent.zh_title || "", (ent.llm && ent.llm.zh_title) || ""].join(" ");
    const esc = needle.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    const boundaryRe = new RegExp(`(?<![A-Za-z0-9])${esc}(?![A-Za-z0-9])`, "i");
    return boundaryRe.test(titles);
  }

  function buildChannelBoards(bundle, activeChannel, optionsOrBool) {
    const opts = typeof optionsOrBool === "boolean"
      ? { mfgOnly: optionsOrBool }
      : (optionsOrBool || {});
    const mfgOnly = Boolean(opts.mfgOnly);
    const onlyResonance = Boolean(opts.onlyResonance);
    const onlyNewsCommunity = Boolean(opts.onlyNewsCommunity);
    const onlyBookmarks = Boolean(opts.onlyBookmarks);
    const onlyStreak = Boolean(opts.onlyStreak);
    const onlyUnread = Boolean(opts.onlyUnread);
    const activeTopic = (opts.activeTopic || "").trim();
    const entityTypeFilter = opts.entityTypeFilter || "all";
    const signalTierFilter = opts.signalTierFilter || "all";
    const bookmarksSet = opts.bookmarksSet || null;
    const readIdsSet = opts.readIdsSet || null;
    const bookmarkSnapshots = opts.bookmarkSnapshots || null;
    const query = (opts.query || "").trim();
    const mutedKeywords = Array.isArray(opts.mutedKeywords) ? opts.mutedKeywords : [];
    const rankMode = opts.rankMode || "default";
    const customWeights = sanitizeWeights(opts.customWeights);

    const entityList = (bundle.entities || []).slice();
    const byId = new Map(entityList.map((e) => [e.entity_id, e]));
    if ((activeChannel === "__bookmarks__" || onlyBookmarks) && bookmarksSet && bookmarkSnapshots) {
      bookmarksSet.forEach((eid) => {
        if (!byId.has(eid) && bookmarkSnapshots.has(eid)) {
          const snap = bookmarkSnapshots.get(eid);
          if (snap && snap.entity_id) {
            byId.set(eid, snap);
            entityList.push(snap);
          }
        }
      });
    }

    if (
      activeChannel === "all"
      && !mfgOnly
      && !onlyResonance
      && !onlyNewsCommunity
      && !onlyBookmarks
      && !onlyStreak
      && !onlyUnread
      && !activeTopic
      && entityTypeFilter === "all"
      && signalTierFilter === "all"
      && !query
      && mutedKeywords.length === 0
      && rankMode === "default"
      && bundle.boards
    ) {
      const out = {};
      ["latest", "rising", "hot", "future"].forEach((k) => {
        out[k] = (bundle.boards[k] || []).map((entry, idx) => ({
          ...entry,
          rank: entry.rank || (idx + 1),
          entity: byId.get(entry.entity_id) || null
        })).filter((x) => x.entity);
      });
      return out;
    }

    const asOfMs = new Date(bundle.as_of_utc).getTime();
    const latestLowMs = asOfMs - 72 * 3600000;
    const latestHighMs = asOfMs + 3600000;
    const hotLowMs = asOfMs - 14 * 86400000;

    const boardEntityIds = new Set();
    if (bundle.boards) {
      ["latest", "rising", "hot", "future"].forEach((k) => {
        (bundle.boards[k] || []).forEach((b) => boardEntityIds.add(b.entity_id));
      });
    }

    const pool = entityList.filter((e) => {
      if (e.is_excluded) return false;
      if (isMutedByUser(e, mutedKeywords)) return false;
      if (!matchesChannel(e, activeChannel, bookmarksSet)) return false;
      if (!matchesEntityTypeFilter(e, entityTypeFilter, onlyNewsCommunity)) return false;
      if (!matchesTopicFilter(e, activeTopic)) return false;
      if (signalTierFilter !== "all" && e.signal_tier !== signalTierFilter) return false;
      if (onlyStreak && (!Array.isArray(e.metric_history) || e.metric_history.length < 3)) return false;
      if (onlyUnread && readIdsSet && readIdsSet.has(e.entity_id)) return false;
      if (activeChannel === "all" && !activeTopic && !query) {
        const m = e.metrics || {};
        const isTechRes = (e.resonance_count || 1) >= 2 && (
          e.entity_type !== "discussion" || (e.domain_relevance || 0) >= 15
        );
        const eligibleAll = boardEntityIds.has(e.entity_id)
          || Boolean(e.hot_topic)
          || (e.domain_relevance || 0) >= 25
          || isTechRes
          || (m.stars_total || 0) >= 500
          || (m.upvotes || 0) >= 10
          || (m.likes || 0) >= 50
          || ((onlyNewsCommunity || entityTypeFilter === "__news_community__")
            && (e.entity_type === "article" || e.entity_type === "discussion")
            && (e.domain_relevance || 0) >= 15);
        if (!eligibleAll) return false;
      }
      if (mfgOnly && (e.manufacturing_score || 0) < 30) return false;
      if (onlyResonance && (e.resonance_count || 1) < 2) return false;
      if (onlyBookmarks && !(bookmarksSet && bookmarksSet.has(e.entity_id))) return false;
      if (query && !matchesSearchQuery(e, query)) return false;
      return true;
    });

    const hfCloneFamilyKey = (e) => {
      if (!e) return null;
      if (e.entity_type === "model") {
        if (e.base_model && e.base_model_relation === "quantized") {
          return `hf:${String(e.base_model).trim().toLowerCase()}`;
        }
        const rawSlug = String(e.title || "").trim().toLowerCase();
        const namePart = rawSlug.includes("/") ? rawSlug.split("/").slice(1).join("/") : rawSlug;
        const stripped = namePart
          .replace(/[-_](?:gguf|fp8|fp4|nvfp4|awq|gptq|exl[23]|mlx|bnb|int4|int8|q[2-8]_[a-z0-9_]+|uncensored|abliterated|obliterated|heretic[-a-z0-9]*|gsq[-a-z0-9]*|rco[-a-z0-9]*|cloudroom|lookatmyquant[-0-9.a-z]*|strata|basalt|unbound|comfy|distilled)\b.*$/i, "")
          .replace(/[-_]+$/, "");
        if (stripped && stripped !== namePart) return `hf-base:${stripped}`;
        return `hf-base:${namePart}`;
      }
      return null;
    };

    const dedupEntitiesForChannel = (list) => {
      const poolIds = new Set(list.map((e) => e.entity_id));
      const seenHfFam = new Set();
      const seenMirrorSlug = new Set();
      const kept = [];
      const ordered = list.slice();
      for (const e of ordered) {
        if (
          e.entity_type === "discussion"
          && Array.isArray(e.relations)
          && e.relations.some((r) => r.relation === "discusses" && poolIds.has(r.target_entity_id))
        ) {
          continue;
        }
        const fam = hfCloneFamilyKey(e);
        if (fam) {
          if (seenHfFam.has(fam)) continue;
          seenHfFam.add(fam);
        }
        const normTitle = String(e.title || "").trim().toLowerCase();
        if ((e.entity_type === "repo" || e.entity_type === "model") && normTitle.includes("/")) {
          if (seenMirrorSlug.has(normTitle)) continue;
          seenMirrorSlug.add(normTitle);
        }
        kept.push(e);
      }
      return kept;
    };

    const isDomainChannel = activeChannel && activeChannel !== "all" && activeChannel !== "__bookmarks__";
    const domainBoost = (e) => (isDomainChannel && e.primary_domain === activeChannel ? 1 : 0);

    // True Global Search mode: search ALL matched entities across the full corpus ranked by
    // title/topic relevance first, so typing "Gemini Live" works from ANY active tab!
    if (query) {
      const searchMatched = dedupEntitiesForChannel(
        pool.slice().sort((a, b) => {
          const rd = searchRelevanceScore(b, query) - searchRelevanceScore(a, query);
          if (Math.abs(rd) > 0.01) return rd;
          return (b.hotness_score || 0) - (a.hotness_score || 0);
        })
      );
      const mapped = searchMatched.map((e, i) => ({
        entity_id: e.entity_id,
        rank: i + 1,
        metric_summary: formatMetricSummary(e),
        basis_badge: `热度 ${(e.hotness_score || 0).toFixed(1)}`,
        entity: e
      }));
      return { latest: mapped, rising: mapped, hot: mapped, future: mapped };
    }

    const latestEnts = dedupEntitiesForChannel(
      pool
        .filter((e) => {
          if (!e.event_at_utc) return false;
          const ts = new Date(e.event_at_utc).getTime();
          return ts >= latestLowMs && ts <= latestHighMs;
        })
        .sort((a, b) => {
          const td = new Date(b.event_at_utc).getTime() - new Date(a.event_at_utc).getTime();
          return td !== 0 ? td : (b.hotness_score || 0) - (a.hotness_score || 0);
        })
    );

    const risingEnts = dedupEntitiesForChannel(
      pool
        .filter((e) => e.velocity && (e.velocity.status === "measured_positive" || e.velocity.status === "source_period_positive") && e.velocity.velocity_score !== null)
        .sort((a, b) => {
          const pb = domainBoost(b) - domainBoost(a);
          if (pb !== 0) return pb;
          const vd = (b.velocity.velocity_score || 0) - (a.velocity.velocity_score || 0);
          return vd !== 0 ? vd : ((b.velocity.net_rate_per_day || 0) - (a.velocity.net_rate_per_day || 0));
        })
    );

    const hotEnts = dedupEntitiesForChannel(
      pool
        .filter((e) => Boolean(activeTopic) || (new Date(e.activity_at_utc).getTime() >= hotLowMs && (e.hotness_score || 0) > 0))
        .sort((a, b) => {
          if (activeTopic) {
            const labDiff = (isOfficialLabArticle(b) ? 1 : 0) - (isOfficialLabArticle(a) ? 1 : 0);
            if (labDiff !== 0) return labDiff;
          }
          const pb = domainBoost(b) - domainBoost(a);
          if (pb !== 0) return pb;
          const canonDiff = ((b.base_model_relation === "quantized" ? 0 : 1) - (a.base_model_relation === "quantized" ? 0 : 1));
          if (canonDiff !== 0 && Math.abs((b.hotness_score || 0) - (a.hotness_score || 0)) < 10) return canonDiff;
          const hd = (b.hotness_score || 0) - (a.hotness_score || 0);
          return hd !== 0 ? hd : (b.resonance_count || 1) - (a.resonance_count || 1);
        })
    );

    const futureEnts = dedupEntitiesForChannel(
      pool
        .filter((e) => Array.isArray(e.frontier_reasons) && e.frontier_reasons.length > 0)
        .sort((a, b) => {
          const pb = domainBoost(b) - domainBoost(a);
          if (pb !== 0) return pb;
          const fd = (b.frontier_score || 0) - (a.frontier_score || 0);
          return fd !== 0 ? fd : (b.hotness_score || 0) - (a.hotness_score || 0);
        })
    );

    const rawBoards = {
      latest: latestEnts.map((e, i) => ({
        entity_id: e.entity_id,
        rank: i + 1,
        metric_summary: formatMetricSummary(e),
        basis_badge: formatUtcShort(e.event_at_utc),
        entity: e
      })),
      rising: risingEnts.map((e, i) => ({
        entity_id: e.entity_id,
        rank: i + 1,
        metric_summary: formatMetricSummary(e),
        basis_badge: e.velocity.display_label,
        entity: e
      })),
      hot: hotEnts.map((e, i) => ({
        entity_id: e.entity_id,
        rank: i + 1,
        metric_summary: formatMetricSummary(e),
        basis_badge: `热度 ${(e.hotness_score || 0).toFixed(1)}`,
        entity: e
      })),
      future: futureEnts.map((e, i) => ({
        entity_id: e.entity_id,
        rank: i + 1,
        metric_summary: formatMetricSummary(e),
        basis_badge: (e.frontier_reasons || []).join(", "),
        entity: e
      }))
    };

    if (rankMode === "default") return rawBoards;
    return {
      latest: sortBoardEntries(rawBoards.latest, rankMode, customWeights),
      rising: sortBoardEntries(rawBoards.rising, rankMode, customWeights),
      hot: sortBoardEntries(rawBoards.hot, rankMode, customWeights),
      future: sortBoardEntries(rawBoards.future, rankMode, customWeights)
    };
  }

  function extractGithubSlug(url) {
    if (!url || typeof url !== "string") return null;
    try {
      const p = new URL(url.trim());
      if (p.hostname.toLowerCase() !== "github.com" && p.hostname.toLowerCase() !== "www.github.com") {
        return null;
      }
      const parts = p.pathname.split("/").filter(Boolean);
      if (parts.length >= 2) return `${parts[0]}/${parts[1].replace(/\.git$/i, "")}`;
      return null;
    } catch (_e) {
      return null;
    }
  }

  function appendChannelTagPills(doc, container, ent, domainMetaMap, maxPills) {
    const matched = (ent.matched_domains || []).slice(0, maxPills || 3);
    if (matched.length === 0) {
      container.appendChild(createEl(doc, "span", "pill pill-subtle", "全网趋势"));
      return;
    }
    matched.forEach((dkey) => {
      const dm = domainMetaMap.get(dkey);
      container.appendChild(createEl(doc, "span", "pill pill-subtle", shortDomainLabel(dkey, dm ? dm.display_name : dkey)));
    });
  }

  function buildCopyMarkdown(ent, summary) {
    const title = getPrimaryTitleInfo(ent).primary;
    const lines = [`### ${title}`];
    if (summary.overview) lines.push(`> 概述：${summary.overview}`);
    if (summary.features && summary.features.length > 0) {
      summary.features.forEach((f) => lines.push(`- ${f}`));
    }
    if (summary.takeaway) lines.push(`- 工程评估：${summary.takeaway}`);
    if (ent.url) lines.push(`链接：${ent.url}`);
    return lines.join("\n");
  }

  function openEntityDrawer(doc, bundle, ent, drawerOpts) {
    const opts = drawerOpts || {};
    const bookmarksSet = opts.bookmarksSet || null;
    const onToggleBookmark = opts.onToggleBookmark || null;
    const domainMetaMap = new Map((bundle.domains || []).map((d) => [d.key, d]));
    const byId = new Map((bundle.entities || []).map((e) => [e.entity_id, e]));
    const drawer = doc.getElementById("detail-drawer");
    const backdrop = doc.getElementById("drawer-backdrop");
    const titleEl = doc.getElementById("drawer-title");
    const bodyEl = doc.getElementById("drawer-body");
    if (!drawer || !bodyEl || !titleEl) return;

    const titleInfo = getPrimaryTitleInfo(ent);
    titleEl.textContent = titleInfo.primary;
    bodyEl.replaceChildren();
    if (titleInfo.orig) {
      bodyEl.appendChild(createEl(doc, "div", "signal-orig-title", titleInfo.orig));
    }

    const summary = pickStructuredSummary(ent);
    const actionsRow = createEl(doc, "div", "drawer-actions");
    const safeTargetUrl = safeExternalUrl(ent.target_url);
    const safeUrl = safeExternalUrl(ent.url);
    if (safeTargetUrl && safeTargetUrl !== safeUrl) {
      const targetVisit = createEl(doc, "a", "btn-primary", "打开目标项目/原文 ↗");
      targetVisit.setAttribute("href", safeTargetUrl);
      targetVisit.setAttribute("target", "_blank");
      targetVisit.setAttribute("rel", "noopener noreferrer");
      actionsRow.appendChild(targetVisit);
    }
    if (safeUrl) {
      const visitCls = (safeTargetUrl && safeTargetUrl !== safeUrl) ? "btn-ghost" : "btn-primary";
      const visitLbl = (safeTargetUrl && safeTargetUrl !== safeUrl) ? "查看源帖/出处 ↗" : "访问原文 ↗";
      const visit = createEl(doc, "a", visitCls, visitLbl);
      visit.setAttribute("href", safeUrl);
      visit.setAttribute("target", "_blank");
      visit.setAttribute("rel", "noopener noreferrer");
      actionsRow.appendChild(visit);
    }

    const copyBtn = createEl(doc, "button", "btn-ghost", "复制 Markdown 摘要");
    copyBtn.type = "button";
    copyBtn.addEventListener("click", async () => {
      const mdText = buildCopyMarkdown(ent, summary);
      try {
        if (global.navigator && global.navigator.clipboard && global.navigator.clipboard.writeText) {
          await global.navigator.clipboard.writeText(mdText);
        }
        copyBtn.textContent = "已复制 ✓";
        setTimeout(() => { copyBtn.textContent = "复制 Markdown 摘要"; }, 1600);
      } catch (_e) {
        copyBtn.textContent = "复制失败";
      }
    });
    actionsRow.appendChild(copyBtn);

    if (bookmarksSet) {
      const isSaved = bookmarksSet.has(ent.entity_id);
      const bmBtn = createEl(doc, "button", "btn-ghost", isSaved ? "★ 已收藏" : "☆ 收藏");
      bmBtn.type = "button";
      bmBtn.addEventListener("click", () => {
        if (onToggleBookmark) onToggleBookmark(ent.entity_id);
        bmBtn.textContent = bookmarksSet.has(ent.entity_id) ? "★ 已收藏" : "☆ 收藏";
      });
      actionsRow.appendChild(bmBtn);
    }

    const ghSlug = extractGithubSlug(ent.url);
    if (ghSlug) {
      const shLink = createSafeLinkOrSpan(
        doc,
        "Star History ↗",
        `https://star-history.com/#${ghSlug}`,
        "btn-ghost"
      );
      actionsRow.appendChild(shLink);
    }
    bodyEl.appendChild(actionsRow);

    const pills = createEl(doc, "div", "signal-meta-left");
    appendChannelTagPills(doc, pills, ent, domainMetaMap, 5);
    pills.appendChild(createEl(doc, "span", "pill pill-neutral", TIER_LABELS[ent.signal_tier] || ent.signal_tier));
    if ((ent.manufacturing_score || 0) >= 30) {
      pills.appendChild(createEl(doc, "span", "pill pill-ok", `制造业相关 ${ent.manufacturing_score}`));
    }
    if ((ent.resonance_count || 1) > 1) {
      pills.appendChild(createEl(doc, "span", "pill pill-warn", `多源共振 ×${ent.resonance_count}`));
    }
    bodyEl.appendChild(pills);

    const descSec = createEl(doc, "div", "drawer-section");
    descSec.appendChild(createEl(doc, "h4", "", "简介"));
    descSec.appendChild(createEl(doc, "div", "drawer-lead-card", summary.overview));
    if (summary.features.length > 0) {
      const fh = createEl(doc, "h4", "", "要点");
      fh.style.marginTop = "12px";
      descSec.appendChild(fh);
      const fUl = createEl(doc, "ul", "signal-features");
      summary.features.forEach((ft) => {
        fUl.appendChild(createEl(doc, "li", "", ft));
      });
      descSec.appendChild(fUl);
    }
    if (summary.takeaway) {
      const callout = createEl(doc, "div", "signal-fact-note");
      callout.style.marginTop = "10px";
      callout.textContent = `备注：${summary.takeaway}`;
      descSec.appendChild(callout);
    }
    bodyEl.appendChild(descSec);

    const velSec = createEl(doc, "div", "drawer-section");
    velSec.appendChild(createEl(doc, "h4", "", "数据与趋势"));
    if (Array.isArray(ent.metric_history) && ent.metric_history.length >= 2) {
      const hist = ent.metric_history.map(Number).filter((n) => Number.isFinite(n));
      if (hist.length >= 2) {
        const sparkBox = createEl(doc, "div", "drawer-sparkline-box");
        const metaCol = createEl(doc, "div", "drawer-sparkline-meta");
        const diffVal = Math.round(hist[hist.length - 1] - hist[0]);
        const sign = diffVal > 0 ? "+" : "";
        metaCol.appendChild(createEl(doc, "span", "drawer-stat-label", `近 ${hist.length} 个观测日轨迹`));
        metaCol.appendChild(
          createEl(
            doc,
            "span",
            "drawer-stat-val",
            `${Math.round(hist[0]).toLocaleString()} → ${Math.round(hist[hist.length - 1]).toLocaleString()} (${sign}${diffVal.toLocaleString()})`
          )
        );
        sparkBox.appendChild(metaCol);
        const bigSpark = createSparklineSvg(doc, hist, { width: 140, height: 34, dotRadius: 2.6, strokeWidth: 2 });
        if (bigSpark) sparkBox.appendChild(bigSpark);
        velSec.appendChild(sparkBox);
      }
    }
    const grid = createEl(doc, "div", "drawer-meta-grid");
    const fmtDrawerVel = formatPrimaryRowMetric(ent, "rising", {});
    const cleanVelLbl = (fmtDrawerVel && fmtDrawerVel.text && !/unknown|待积累/i.test(fmtDrawerVel.text))
      ? fmtDrawerVel.text
      : ((ent.velocity && ent.velocity.display_label && !/unknown|待积累/i.test(ent.velocity.display_label))
        ? ent.velocity.display_label
        : "暂无跨日增速");
    const langLicBits = [
      ent.language || "",
      (ent.license_name && ent.license_name.toUpperCase() !== "NOASSERTION") ? ent.license_name : ""
    ].filter(Boolean);
    const statItems = [
      ["热度 / 级别", `${ent.hotness_score} · ${TIER_LABELS[ent.signal_tier] || ent.signal_tier}`],
      ["近期增速", cleanVelLbl],
      ["语言 / 协议", langLicBits.length ? langLicBits.join(" · ") : "--"],
      ["首次发布", ent.published_at_utc ? formatUtcShort(ent.published_at_utc) : "未标注"]
    ];
    if (opts.rankDiff) {
      const rd = opts.rankDiff;
      const baseDateRaw = (opts.compareMeta && opts.compareMeta.entry && opts.compareMeta.entry.report_date) || "";
      const baseShort = baseDateRaw ? baseDateRaw.slice(5) : "基线";
      let diffText = `第 ${rd.currRank} 位 · `;
      if (rd.status === "new") {
        diffText += `新上榜（较 ${baseShort}）`;
      } else if (rd.status === "up") {
        diffText += `上升 ▲${rd.delta} 位（原 #${rd.prevRank}）`;
      } else if (rd.status === "down") {
        diffText += `下降 ▼${Math.abs(rd.delta)} 位（原 #${rd.prevRank}）`;
      } else {
        diffText += `持平（原 #${rd.prevRank}）`;
      }
      if (typeof rd.starsDelta === "number" && rd.starsDelta !== 0) {
        diffText += ` · ★ ${rd.starsDelta > 0 ? "+" : ""}${Math.round(rd.starsDelta).toLocaleString()}`;
      }
      statItems.push(["周期排名变化", diffText]);
    }
    statItems.forEach(([k, v]) => {
      const box = createEl(doc, "div", "drawer-stat-box");
      box.appendChild(createEl(doc, "span", "drawer-stat-label", k));
      box.appendChild(createEl(doc, "span", "drawer-stat-val", v));
      grid.appendChild(box);
    });
    velSec.appendChild(grid);
    bodyEl.appendChild(velSec);

    const domSec = createEl(doc, "div", "drawer-section");
    domSec.appendChild(createEl(doc, "h4", "", "领域归属"));
    const sortedDomains = (bundle.domains || []).slice().sort((a, b) => {
      const sa = (ent.domain_scores && ent.domain_scores[a.key]) || 0;
      const sb = (ent.domain_scores && ent.domain_scores[b.key]) || 0;
      return sb !== sa ? sb - sa : a.sector_index - b.sector_index;
    });
    sortedDomains.forEach((d) => {
      const score = (ent.domain_scores && ent.domain_scores[d.key]) || 0;
      if (score === 0) return;
      const row = createEl(doc, "div", "domain-bar-row");
      row.appendChild(createEl(doc, "span", "", shortDomainLabel(d.key, d.display_name)));
      const track = createEl(doc, "div", "domain-bar-track");
      const fill = createEl(doc, "div", "domain-bar-fill");
      fill.style.width = `${Math.min(100, Math.max(0, score))}%`;
      track.appendChild(fill);
      row.appendChild(track);
      row.appendChild(createEl(doc, "span", "", `${score}/100`));
      domSec.appendChild(row);
    });
    bodyEl.appendChild(domSec);

    if (ent.relations && ent.relations.length > 0) {
      const relSec = createEl(doc, "div", "drawer-section");
      relSec.appendChild(createEl(doc, "h4", "", "关联实体"));
      const relList = createEl(doc, "div", "relation-list");
      ent.relations.forEach((rel) => {
        const row = createEl(doc, "div", "relation-row");
        const relLabel = RELATION_LABELS[rel.relation] || rel.relation;
        row.appendChild(createEl(doc, "span", "pill pill-neutral", relLabel));
        const targetEnt = byId.get(rel.target_entity_id);
        if (targetEnt) {
          const jumpBtn = createEl(
            doc,
            "button",
            "relation-jump-btn",
            (targetEnt.llm && targetEnt.llm.zh_title) ? targetEnt.llm.zh_title : targetEnt.title
          );
          jumpBtn.type = "button";
          jumpBtn.addEventListener("click", () => {
            openEntityDrawer(doc, bundle, targetEnt, opts);
          });
          row.appendChild(jumpBtn);
        } else if (rel.target_entity_id.startsWith("repo:slug:")) {
          const slug = rel.target_entity_id.slice("repo:slug:".length);
          row.appendChild(createSafeLinkOrSpan(doc, slug, `https://github.com/${slug}`, "signal-title"));
        } else {
          row.appendChild(createEl(doc, "span", "", rel.target_entity_id));
        }
        relList.appendChild(row);
      });
      relSec.appendChild(relList);
      bodyEl.appendChild(relSec);
    }

    if (ent.community_evidence && ent.community_evidence.length > 0) {
      const evSec = createEl(doc, "div", "drawer-section");
      evSec.appendChild(createEl(doc, "h4", "", "社区讨论"));
      ent.community_evidence.forEach((ev) => {
        const line = createEl(doc, "div");
        const pLabel = PLATFORM_NAMES[ev.platform] || ev.platform;
        const ptsText = (ev.points || 0) > 0 ? `（${Math.round(ev.points)} 互动）` : "";
        line.appendChild(createSafeLinkOrSpan(doc, `[${pLabel}] ${ev.title}${ptsText}`, ev.discussion_url, "signal-title"));
        evSec.appendChild(line);
      });
      bodyEl.appendChild(evSec);
    }

    drawer.classList.remove("hidden");
    if (backdrop) backdrop.classList.remove("hidden");
    const closeBtn = doc.getElementById("drawer-close");
    if (closeBtn && typeof closeBtn.focus === "function") {
      closeBtn.focus();
    }
  }

  function applyBoardViewMode(doc, boardView) {
    const grid = doc.getElementById("boards-grid");
    if (!grid) return;
    if (boardView === "overview") {
      grid.className = "boards-grid mode-overview";
      doc.querySelectorAll(".board-col").forEach((col) => col.classList.add("active-board"));
    } else {
      grid.className = "boards-grid mode-single";
      doc.querySelectorAll(".board-col").forEach((col) => {
        const isTarget = col.getAttribute("data-board") === boardView;
        col.classList.toggle("active-board", isTarget);
      });
    }
    doc.querySelectorAll("#board-view-switcher .seg-btn").forEach((btn) => {
      btn.classList.toggle("active", btn.getAttribute("data-board-view") === boardView);
    });
  }

  function createRankDeltaBadge(doc, diff, compareMeta) {
    if (!diff) return null;
    const baseLabel = (compareMeta && compareMeta.entry)
      ? `对比 ${compareMeta.entry.report_date} (${compareMeta.entry.run_id})`
      : "对比期";
    let cls = "rank-delta-badge rank-delta-same";
    let txt = "—";
    let title = `${baseLabel}：排名持平 (#${diff.prevRank} → #${diff.currRank})`;
    if (diff.status === "new") {
      cls = "rank-delta-badge rank-delta-new";
      txt = "NEW";
      title = `${baseLabel}：本期新入榜 (#${diff.currRank})`;
    } else if (diff.status === "up") {
      cls = "rank-delta-badge rank-delta-up";
      txt = `▲+${diff.delta}`;
      title = `${baseLabel}：上升 ${diff.delta} 位 (#${diff.prevRank} → #${diff.currRank})`;
    } else if (diff.status === "down") {
      cls = "rank-delta-badge rank-delta-down";
      txt = `▼-${Math.abs(diff.delta)}`;
      title = `${baseLabel}：下降 ${Math.abs(diff.delta)} 位 (#${diff.prevRank} → #${diff.currRank})`;
    }
    const badge = createEl(doc, "span", cls, txt);
    badge.setAttribute("title", title);
    return badge;
  }

  function buildPageNumbers(currentPage, totalPages) {
    if (totalPages <= 7) {
      return Array.from({ length: totalPages }, (_, i) => i + 1);
    }
    const nums = [1];
    const lo = Math.max(2, currentPage - 1);
    const hi = Math.min(totalPages - 1, currentPage + 1);
    if (lo > 2) nums.push("…");
    for (let p = lo; p <= hi; p++) nums.push(p);
    if (hi < totalPages - 1) nums.push("…");
    nums.push(totalPages);
    return nums;
  }

  function renderPaginationBar(doc, containerEl, pageInfo, onPageChange) {
    if (!containerEl) return;
    containerEl.replaceChildren();
    if (!pageInfo || pageInfo.totalItems === 0) {
      containerEl.classList.add("hidden");
      return;
    }
    containerEl.classList.remove("hidden");

    const summary = createEl(
      doc,
      "span",
      "pagination-summary",
      `共 ${pageInfo.totalItems} 条 · 当前显示第 ${pageInfo.startIdx + 1}–${pageInfo.endIdx} 条 · 第 ${pageInfo.page}/${pageInfo.totalPages} 页`
    );
    containerEl.appendChild(summary);

    const controls = createEl(doc, "div", "pagination-pages");
    const addBtn = (label, targetPage, disabled, isActive) => {
      const btn = createEl(doc, "button", `page-btn${isActive ? " active" : ""}`, label);
      btn.type = "button";
      btn.disabled = Boolean(disabled);
      if (!disabled && !isActive && typeof onPageChange === "function") {
        btn.addEventListener("click", () => onPageChange(targetPage));
      }
      controls.appendChild(btn);
    };

    addBtn("首页", 1, pageInfo.page <= 1, false);
    addBtn("上一页", pageInfo.page - 1, pageInfo.page <= 1, false);
    if (pageInfo.totalPages > 1) {
      buildPageNumbers(pageInfo.page, pageInfo.totalPages).forEach((item) => {
        if (item === "…") {
          controls.appendChild(createEl(doc, "span", "page-ellipsis", "…"));
        } else {
          addBtn(String(item), item, false, item === pageInfo.page);
        }
      });
    }
    addBtn("下一页", pageInfo.page + 1, pageInfo.page >= pageInfo.totalPages, false);
    addBtn("末页", pageInfo.totalPages, pageInfo.page >= pageInfo.totalPages, false);
    containerEl.appendChild(controls);
  }

  function renderBundle(doc, bundle, state) {
    const currentState = state || {};
    const activeChannel = currentState.activeChannel || currentState.boardDomain || "all";
    const boardsMfgOnly = Boolean(currentState.boardsMfgOnly);
    const onlyResonance = Boolean(currentState.onlyResonance);
    const onlyNewsCommunity = Boolean(currentState.onlyNewsCommunity);
    const onlyBookmarks = Boolean(currentState.onlyBookmarks);
    const onlyMovers = Boolean(currentState.onlyMovers);
    const onlyStreak = Boolean(currentState.onlyStreak);
    const onlyUnread = Boolean(currentState.onlyUnread);
    const activeTopic = (currentState.activeTopic || "").trim();
    const entityTypeFilter = currentState.entityTypeFilter || "all";
    const signalTierFilter = currentState.signalTierFilter || "all";
    const bookmarksSet = currentState.bookmarksSet || null;
    const readIdsSet = currentState.readIdsSet || null;
    const bookmarkSnapshots = currentState.bookmarkSnapshots || null;
    const quickSearch = (currentState.quickSearch || "").trim();
    const mutedKeywords = Array.isArray(currentState.mutedKeywords) ? currentState.mutedKeywords : [];
    const boardView = currentState.boardView || "hot";
    const activeTab = currentState.activeTab || "boards";
    const rankMode = currentState.rankMode || "default";
    const customWeights = sanitizeWeights(currentState.customWeights);
    const boardPage = currentState.boardPage || 1;
    const boardPageSize = currentState.boardPageSize || 20;
    const compareBundle = currentState.compareBundle || null;
    const compareMeta = currentState.compareMeta || null;
    const domainMetaMap = new Map((bundle.domains || []).map((d) => [d.key, d]));
    const isTestEnv = Boolean(global.__TECH_RADAR_TEST__);

    const openDrawer = (ent, rankDiff) => {
      if (currentState.onMarkRead && ent && ent.entity_id) {
        currentState.onMarkRead(ent.entity_id);
      }
      if (currentState.onSelectEntity) {
        currentState.onSelectEntity(ent, rankDiff);
        return;
      }
      openEntityDrawer(doc, bundle, ent, {
        bookmarksSet,
        onToggleBookmark: currentState.onToggleBookmark,
        rankDiff,
        compareMeta
      });
    };

    const dateBadge = doc.getElementById("badge-report-date");
    if (dateBadge) dateBadge.textContent = `${bundle.report_date}`;

    const ageH = Math.max(0, (Date.now() - new Date(bundle.as_of_utc).getTime()) / 3600000);
    const freshBadge = doc.getElementById("badge-freshness");
    if (freshBadge) {
      freshBadge.textContent = ageH > 36 ? `滞后 ${Math.floor(ageH)}h` : `${Math.floor(ageH)}h前更新`;
    }

    const statusBadge = doc.getElementById("badge-publish-status");
    if (statusBadge) {
      const okText = ageH > 36 ? `滞后 ${Math.floor(ageH)}h` : "正常";
      statusBadge.textContent = bundle.publish_status === "ok"
        ? okText
        : (bundle.publish_status === "degraded" ? "部分降级" : "异常");
      statusBadge.className = bundle.publish_status === "ok"
        ? (ageH > 36 ? "status-indicator is-warn" : "status-indicator is-ok")
        : (bundle.publish_status === "degraded" ? "status-indicator is-warn" : "status-indicator is-err");
      statusBadge.setAttribute("title", `${bundle.report_date} · ${Math.floor(ageH)} 小时前更新 · ${bundle.publish_reason || ""}`);
    }

    const degBanner = doc.getElementById("degraded-banner");
    if (degBanner) {
      if (bundle.publish_status === "degraded") {
        degBanner.textContent = `降级运行提示：${bundle.publish_reason}。请前往“数据源”检查异常采集源。`;
        degBanner.classList.remove("hidden");
      } else {
        degBanner.classList.add("hidden");
      }
    }

    const briefTag = doc.getElementById("brief-source-tag");
    const briefHeadline = doc.getElementById("brief-headline");
    const briefList = doc.getElementById("brief-highlights");
    const briefMfg = doc.getElementById("brief-mfg-box");
    const briefMustReadEl = doc.getElementById("brief-must-read-grid");
    const briefPulseEl = doc.getElementById("brief-theme-pulse");
    const briefLegacyRow = doc.getElementById("brief-legacy-row");
    const entLookup = new Map((bundle.entities || []).map((e) => [e.entity_id, e]));
    if (bundle.executive_brief) {
      const genBy = String(bundle.executive_brief.generated_by || "");
      if (briefTag) {
        const isLlmBrief = Boolean(genBy && genBy !== "deterministic");
        briefTag.textContent = isLlmBrief ? "AI 总编" : "";
        if (isLlmBrief) briefTag.classList.remove("hidden");
        else briefTag.classList.add("hidden");
      }
      if (briefHeadline) briefHeadline.textContent = bundle.executive_brief.headline;
      const mustReads = (Array.isArray(bundle.executive_brief.must_read) ? bundle.executive_brief.must_read : []).slice(0, 4);
      if (briefMustReadEl) {
        briefMustReadEl.replaceChildren();
        mustReads.forEach((mr) => {
          const targetEnt = entLookup.get(mr.entity_id);
          const cardBtn = createEl(doc, "button", "must-read-card");
          cardBtn.type = "button";
          const topRow = createEl(doc, "div", "must-read-top");
          topRow.appendChild(createEl(doc, "span", "must-read-tag", mr.tag || "焦点"));
          if (mr.reason) topRow.appendChild(createEl(doc, "span", "must-read-reason", mr.reason));
          cardBtn.appendChild(topRow);
          cardBtn.appendChild(createEl(doc, "div", "must-read-title", mr.title || ""));
          cardBtn.appendChild(createEl(doc, "div", "must-read-summary", mr.summary || ""));
          if (targetEnt) {
            cardBtn.addEventListener("click", () => openDrawer(targetEnt, null));
          }
          briefMustReadEl.appendChild(cardBtn);
        });
        if (mustReads.length === 0) briefMustReadEl.classList.add("hidden");
        else briefMustReadEl.classList.remove("hidden");
      }
      const pulses = (Array.isArray(bundle.executive_brief.theme_pulse) ? bundle.executive_brief.theme_pulse : []).slice(0, 4);
      if (briefPulseEl) {
        briefPulseEl.replaceChildren();
        pulses.forEach((tp) => {
          const pBtn = createEl(doc, "button", "theme-pulse-chip");
          pBtn.type = "button";
          pBtn.appendChild(createEl(doc, "strong", "", tp.display_name || tp.domain_key));
          pBtn.appendChild(createEl(doc, "span", "", `${tp.count}条${tp.rising_count > 0 ? ` · 增长${tp.rising_count}` : ""}`));
          pBtn.addEventListener("click", () => {
            if (currentState.onSelectChannel && tp.domain_key) currentState.onSelectChannel(tp.domain_key);
          });
          briefPulseEl.appendChild(pBtn);
        });
        if (pulses.length === 0) briefPulseEl.classList.add("hidden");
        else briefPulseEl.classList.remove("hidden");
      }
      if (briefList) {
        briefList.replaceChildren();
        (bundle.executive_brief.highlights || []).forEach((h) => {
          briefList.appendChild(createEl(doc, "li", "", h));
        });
      }
      if (briefMfg) briefMfg.textContent = bundle.executive_brief.manufacturing_focus;
      if (briefLegacyRow) {
        if (mustReads.length > 0) briefLegacyRow.classList.add("hidden");
        else briefLegacyRow.classList.remove("hidden");
      }
    }

    const muteBadge = doc.getElementById("mute-count-badge");
    if (muteBadge) {
      const mutedCnt = mutedKeywords.length > 0
        ? (bundle.entities || []).filter((e) => !e.is_excluded && isMutedByUser(e, mutedKeywords)).length
        : 0;
      muteBadge.textContent = `已屏蔽 ${mutedCnt} 条`;
      if (mutedKeywords.length === 0) muteBadge.classList.add("hidden");
      else muteBadge.classList.remove("hidden");
    }

    const channelBoards = buildChannelBoards(bundle, activeChannel, {
      mfgOnly: boardsMfgOnly,
      onlyResonance,
      onlyNewsCommunity,
      onlyBookmarks,
      onlyStreak,
      onlyUnread,
      activeTopic,
      entityTypeFilter,
      signalTierFilter,
      bookmarksSet,
      readIdsSet,
      bookmarkSnapshots,
      query: quickSearch,
      mutedKeywords,
      rankMode,
      customWeights
    });
    currentState.lastChannelBoards = channelBoards;
    const compareBoards = (compareBundle && activeChannel !== "__bookmarks__")
      ? buildChannelBoards(compareBundle, activeChannel, {
          mfgOnly: boardsMfgOnly,
          onlyResonance,
          onlyNewsCommunity,
          onlyBookmarks,
          activeTopic,
          entityTypeFilter,
          signalTierFilter,
          bookmarksSet,
          bookmarkSnapshots,
          query: quickSearch,
          mutedKeywords,
          rankMode,
          customWeights
        })
      : null;

    const diffByBoard = {};
    ["latest", "rising", "hot", "future"].forEach((k) => {
      diffByBoard[k] = compareBoards
        ? computeRankDiffMap(channelBoards[k], compareBoards[k])
        : null;
    });

    const activeDom = domainMetaMap.get(activeChannel);

    if (briefHeadline) {
      if (activeChannel === "__bookmarks__") {
        briefHeadline.textContent = "我的收藏";
      } else if (activeChannel === "all") {
        briefHeadline.textContent = "全部趋势";
      } else {
        briefHeadline.textContent = activeDom ? activeDom.display_name : activeChannel;
      }
    }

    const chDescEl = doc.getElementById("active-channel-desc");
    if (chDescEl) {
      if (activeChannel === "__bookmarks__") {
        chDescEl.textContent = "收藏保存在当前浏览器本地。";
      } else if (activeChannel === "all") {
        chDescEl.textContent = `${bundle.report_date} 更新 · 跨源共振 ${(bundle.entities || []).filter((e) => (e.resonance_count || 1) >= 2).length} 条`;
      } else {
        chDescEl.textContent = activeDom && activeDom.description ? activeDom.description : "";
      }
    }

    const boardsHeadSec = doc.getElementById("boards-page-head");
    if (boardsHeadSec) {
      if (activeTab === "boards") boardsHeadSec.classList.remove("hidden");
      else boardsHeadSec.classList.add("hidden");
    }

    const cmpBarEl = doc.getElementById("compare-summary-bar");
    if (cmpBarEl) {
      cmpBarEl.replaceChildren();
      const targetBoardKey = boardView === "overview" ? "rising" : boardView;
      const activeDiffMap = diffByBoard[targetBoardKey];
      if (!compareBundle || !activeDiffMap || activeChannel === "__bookmarks__") {
        cmpBarEl.classList.add("hidden");
      } else {
        cmpBarEl.classList.remove("hidden");
        const baseEntry = compareMeta && compareMeta.entry;
        const baseDate = baseEntry ? `${baseEntry.report_date}` : compareBundle.report_date;
        let newCnt = 0;
        let upCnt = 0;
        let downCnt = 0;
        activeDiffMap.forEach((d) => {
          if (d.status === "new") newCnt += 1;
          else if (d.status === "up") upCnt += 1;
          else if (d.status === "down") downCnt += 1;
        });
        cmpBarEl.appendChild(createEl(doc, "span", "", `· 较 ${baseDate.slice(5)}`));
        cmpBarEl.appendChild(createEl(doc, "span", "cmp-num-new", `新 ${newCnt}`));
        cmpBarEl.appendChild(createEl(doc, "span", "cmp-num-up", `升 ${upCnt}`));
        cmpBarEl.appendChild(createEl(doc, "span", "cmp-num-down", `降 ${downCnt}`));
      }
    }

    const hotTopicsBar = doc.getElementById("hot-topics-bar");
    if (hotTopicsBar) {
      hotTopicsBar.replaceChildren();
      const topicsList = Array.isArray(bundle.hot_topics) ? bundle.hot_topics.slice(0, 5) : [];
      if (topicsList.length === 0 || activeChannel !== "all" || Boolean(quickSearch)) {
        hotTopicsBar.classList.add("hidden");
      } else {
        hotTopicsBar.classList.remove("hidden");
        hotTopicsBar.appendChild(createEl(doc, "span", "hot-topics-label", "本周热议"));
        topicsList.forEach((ht) => {
          const isCur = Boolean(activeTopic && activeTopic.toLowerCase() === String(ht.topic || "").toLowerCase());
          const chip = createEl(doc, "button", `hot-topic-chip${isCur ? " active" : ""}`);
          chip.type = "button";
          chip.setAttribute("data-hot-topic", ht.topic || "");
          chip.setAttribute("aria-pressed", isCur ? "true" : "false");
          chip.appendChild(createEl(doc, "span", "", `# ${ht.topic}`));
          chip.appendChild(createEl(doc, "span", "hot-topic-meta", `${ht.platform_count}平台`));
          chip.addEventListener("click", () => {
            if (currentState.onSelectTopic) currentState.onSelectTopic(ht.topic);
          });
          hotTopicsBar.appendChild(chip);
        });
        if (activeTopic) {
          const clearBtn = createEl(doc, "button", "hot-topic-clear", "返回全部 ✕");
          clearBtn.type = "button";
          clearBtn.addEventListener("click", () => {
            if (currentState.onSelectTopic) currentState.onSelectTopic(null);
          });
          hotTopicsBar.appendChild(clearBtn);
        }
      }
    }

    const searchModeBar = doc.getElementById("search-mode-bar");
    if (searchModeBar) {
      searchModeBar.replaceChildren();
      if (quickSearch) {
        const activeListKey = boardView === "overview" ? "hot" : boardView;
        const foundCnt = (channelBoards[activeListKey] || []).length;
        searchModeBar.appendChild(
          createEl(doc, "span", "", `全库搜索「${quickSearch}」· 找到 ${foundCnt} 条相关动态（按标题相关度排序）`)
        );
        const clrSearchBtn = createEl(doc, "button", "hot-topic-clear", "清除搜索 ✕");
        clrSearchBtn.type = "button";
        clrSearchBtn.addEventListener("click", () => {
          if (currentState.onClearSearch) currentState.onClearSearch();
        });
        searchModeBar.appendChild(clrSearchBtn);
        searchModeBar.classList.remove("hidden");
      } else {
        searchModeBar.classList.add("hidden");
      }
    }

    const chHintEl = doc.getElementById("channel-board-hint");
    if (chHintEl) {
      chHintEl.replaceChildren();
      const boardNameMap = { hot: "今日焦点", rising: "开源飙升", latest: "新闻与讨论", future: "论文与新星" };
      const curList = boardView !== "overview" ? (channelBoards[boardView] || []) : [];
      const otherBoards = ["hot", "latest", "future", "rising"]
        .filter((k) => k !== boardView && (channelBoards[k] || []).length > curList.length);
      if (
        !quickSearch
        && (activeChannel !== "all" || Boolean(activeTopic) || onlyNewsCommunity)
        && activeChannel !== "__bookmarks__"
        && boardView !== "overview"
        && curList.length <= 3
        && otherBoards.length > 0
      ) {
        const scopeLabel = activeTopic
          ? `话题 #${activeTopic}`
          : (onlyNewsCommunity
            ? "新闻与社区"
            : shortDomainLabel(activeChannel, activeDom ? activeDom.display_name : activeChannel));
        chHintEl.appendChild(createEl(doc, "span", "", `「${scopeLabel}」在「${boardNameMap[boardView] || boardView}」有 ${curList.length} 条，可切换查看：`));
        otherBoards.forEach((k) => {
          const btn = createEl(doc, "button", "btn-subtle", `${boardNameMap[k]} (${channelBoards[k].length})`);
          btn.type = "button";
          btn.addEventListener("click", () => {
            if (currentState.onSelectBoardView) currentState.onSelectBoardView(k);
          });
          chHintEl.appendChild(btn);
        });
        chHintEl.classList.remove("hidden");
      } else {
        chHintEl.classList.add("hidden");
      }
    }

    const chSumEl = doc.getElementById("boards-channel-summary");
    if (chSumEl) {
      const matchCount = (bundle.entities || []).filter((e) => matchesChannel(e, activeChannel, bookmarksSet)).length;
      const activeListKey = boardView === "overview" ? "hot" : boardView;
      const curBoardLen = (channelBoards[activeListKey] || []).length;
      if (quickSearch) {
        chSumEl.textContent = `全库命中 ${curBoardLen} 条`;
      } else if (activeTopic) {
        chSumEl.textContent = `#${activeTopic} · ${curBoardLen} 条相关`;
      } else {
        chSumEl.textContent = boardView === "overview"
          ? `共 ${matchCount} 条`
          : `共 ${matchCount} 条 · 当前 ${curBoardLen} 条`;
      }
    }

    const kpiGrid = doc.getElementById("kpi-grid");
    if (kpiGrid) {
      kpiGrid.replaceChildren();
      const allEnts = bundle.entities || [];
      const chPool = allEnts.filter((e) => matchesChannel(e, activeChannel, bookmarksSet));
      const mfgConsistentCnt = allEnts.filter((e) => matchesChannel(e, "manufacturing_physical_ai")).length;
      const kpis = activeChannel === "all"
        ? [
            ["收录", `${allEnts.length} 条`],
            ["重点评估", `${allEnts.filter((e) => e.signal_tier === "deep_eval").length} 条`],
            ["制造与物理 AI", `${mfgConsistentCnt} 条`],
            ["跨源讨论", `${allEnts.filter((e) => (e.resonance_count || 1) >= 2).length} 条`]
          ]
        : [
            ["当前领域", `${chPool.length} 条`],
            ["重点评估", `${chPool.filter((e) => e.signal_tier === "deep_eval").length} 条`],
            ["增长最快", `${channelBoards.rising.length} 条`],
            ["跨源讨论", `${chPool.filter((e) => (e.resonance_count || 1) >= 2).length} 条`]
          ];
      kpis.forEach(([label, val]) => {
        const chip = createEl(doc, "span", "kpi-chip");
        chip.appendChild(createEl(doc, "span", "kpi-chip-label", label));
        chip.appendChild(createEl(doc, "span", "kpi-chip-val", val));
        kpiGrid.appendChild(chip);
      });
    }

    if (typeof doc.querySelectorAll === "function") {
      applyBoardViewMode(doc, boardView);
    }

    let singleBoardPageInfo = null;
    ["latest", "rising", "hot", "future"].forEach((bkey) => {
      const listEl = doc.getElementById(`list-${bkey}`);
      if (!listEl) return;
      listEl.replaceChildren();
      const bDiffMap = diffByBoard[bkey];
      let entries = channelBoards[bkey] || [];
      if (onlyMovers && bDiffMap) {
        entries = entries.filter((entry) => {
          const d = bDiffMap.get(entry.entity_id);
          return d && (d.status === "new" || d.status === "up");
        });
      }

      if (entries.length === 0) {
        listEl.appendChild(createEl(doc, "li", "signal-overview", "当前视角或筛选条件下暂无匹配条目。"));
        return;
      }

      let visibleEntries = entries;
      if (boardView === "overview") {
        visibleEntries = entries.slice(0, 10);
      } else if (boardView === bkey) {
        const pageInfo = paginateItems(entries, boardPage, boardPageSize);
        if (currentState) currentState.boardPage = pageInfo.page;
        visibleEntries = pageInfo.slice;
        singleBoardPageInfo = pageInfo;
      } else {
        visibleEntries = entries.slice(0, 15);
      }

      const expandAllFlag = Boolean(currentState.expandAll);
      const expandedSet = currentState.expandedIdsSet || null;

      visibleEntries.forEach((entry) => {
        const ent = entry.entity;
        if (!ent) return;
        const rankDiff = bDiffMap ? bDiffMap.get(ent.entity_id) || null : null;
        const isRead = Boolean(readIdsSet && readIdsSet.has(ent.entity_id));
        const rowKey = `${bkey}:${ent.entity_id}`;
        const isExpanded = boardView !== "overview" && (expandAllFlag || Boolean(expandedSet && expandedSet.has(rowKey)));
        const li = createEl(
          doc,
          "li",
          `signal-item${entry.rank <= 3 ? " is-top3" : ""}${isRead ? " is-read" : ""}${isExpanded ? " is-expanded" : ""}`
        );
        const rankCol = createEl(doc, "div", "signal-rank-col");
        rankCol.appendChild(createEl(doc, "span", "signal-rank-num", String(entry.rank).padStart(2, "0")));
        const deltaBadge = createRankDeltaBadge(doc, rankDiff, compareMeta);
        if (deltaBadge) rankCol.appendChild(deltaBadge);
        li.appendChild(rankCol);

        const bodyCol = createEl(doc, "div", "signal-content-col");
        const top = createEl(doc, "div", "signal-top");
        const titleInfo = getPrimaryTitleInfo(ent);
        const titleWrap = createEl(doc, "div", "signal-title-wrap");
        const titleEl = createSafeLinkOrSpan(doc, titleInfo.primary, ent.url, "signal-title");
        if (titleEl.tagName === "a") {
          titleEl.addEventListener("click", () => {
            if (currentState.onMarkRead && ent.entity_id) currentState.onMarkRead(ent.entity_id);
          });
        }
        titleWrap.appendChild(titleEl);
        top.appendChild(titleWrap);

        const rightCol = createEl(doc, "div", "signal-right");
        const keyMetric = formatPrimaryRowMetric(ent, bkey, entry);
        if (keyMetric.text) {
          rightCol.appendChild(
            createEl(doc, "span", `signal-key-metric${keyMetric.isVelocity ? " is-velocity" : ""}`, keyMetric.text)
          );
        }

        const expandBtn = createEl(doc, "button", "btn-row-expand", isExpanded ? "收起 ▴" : "展开 ▾");
        expandBtn.type = "button";
        expandBtn.setAttribute("aria-expanded", isExpanded ? "true" : "false");
        const toggleRowExpand = (ev) => {
          if (ev && typeof ev.stopPropagation === "function") ev.stopPropagation();
          const nowOpen = !li.classList.contains("is-expanded");
          if (nowOpen) li.classList.add("is-expanded");
          else li.classList.remove("is-expanded");
          expandBtn.textContent = nowOpen ? "收起 ▴" : "展开 ▾";
          expandBtn.setAttribute("aria-expanded", nowOpen ? "true" : "false");
          if (expandedSet) {
            if (nowOpen) expandedSet.add(rowKey);
            else expandedSet.delete(rowKey);
          }
        };
        expandBtn.addEventListener("click", toggleRowExpand);
        rightCol.appendChild(expandBtn);

        if (bookmarksSet) {
          const isSaved = bookmarksSet.has(ent.entity_id);
          const bmBtn = createEl(doc, "button", `bookmark-btn${isSaved ? " is-bookmarked" : ""}`, isSaved ? "★" : "☆");
          bmBtn.type = "button";
          bmBtn.setAttribute("aria-label", isSaved ? "取消收藏" : "收藏");
          bmBtn.setAttribute("title", isSaved ? "取消收藏" : "收藏");
          bmBtn.addEventListener("click", (ev) => {
            ev.stopPropagation();
            if (currentState.onToggleBookmark) currentState.onToggleBookmark(ent.entity_id);
          });
          rightCol.appendChild(bmBtn);
        }
        top.appendChild(rightCol);
        bodyCol.appendChild(top);

        const summary = pickStructuredSummary(ent);
        const normTitle = String(titleInfo.primary || "").trim().toLowerCase();
        const normOv = String(summary.overview || "").trim().toLowerCase();
        if (summary.overview && normOv !== normTitle) {
          bodyCol.appendChild(createEl(doc, "p", "signal-overview", summary.overview));
        }

        // Quiet single-line metadata footer (no badge soup)
        const metaLine = createEl(doc, "div", "signal-meta-line");
        const m = ent.metrics || {};
        const metaItems = [];
        const primaryPlat = (ent.platforms || [])[0];
        if (primaryPlat) metaItems.push({ text: PLATFORM_NAMES[primaryPlat] || primaryPlat });
        if (ent.language) metaItems.push({ text: ent.language });
        if (bkey === "rising" && m.stars_total) {
          metaItems.push({ text: `★ ${formatCompactNumber(m.stars_total)}` });
        }
        const evMaxCmts = Array.isArray(ent.community_evidence) && ent.community_evidence.length > 0
          ? Math.max(...ent.community_evidence.map((ev) => Number(ev.comments || 0)))
          : 0;
        const cmtCount = Math.max(Number(m.num_comments || 0), evMaxCmts);
        if (cmtCount >= 10) {
          metaItems.push({ text: `${Math.round(cmtCount)} 条评论` });
        }
        if (Array.isArray(ent.metric_history) && ent.metric_history.length >= 3) {
          metaItems.push({ text: `连续 ${ent.metric_history.length} 天` });
        }
        const firstDom = (ent.matched_domains || [])[0];
        if (firstDom) {
          const dm = domainMetaMap.get(firstDom);
          metaItems.push({ text: shortDomainLabel(firstDom, dm ? dm.display_name : firstDom) });
        }
        if (ent.hot_topic) {
          metaItems.push({ text: `#${ent.hot_topic}`, cls: "meta-emph" });
        }
        if ((ent.resonance_count || 1) >= 2) {
          metaItems.push({ text: `跨 ${ent.resonance_count} 平台`, cls: "meta-emph" });
        } else if (ent.signal_tier === "deep_eval") {
          metaItems.push({ text: "重点评估", cls: "meta-emph" });
        }
        if ((ent.variant_count || 0) > 0) {
          metaItems.push({ text: `含 ${ent.variant_count} 量化版` });
        }
        if (isRead) {
          metaItems.push({ text: "已读", cls: "meta-read" });
        }
        metaItems.forEach((mi, idx) => {
          if (idx > 0) metaLine.appendChild(createEl(doc, "span", "meta-sep", "·"));
          metaLine.appendChild(createEl(doc, "span", mi.cls || "", mi.text));
        });
        bodyCol.appendChild(metaLine);

        // Inline expandable body (progressive disclosure: clean details + sparkline + actions)
        const expandBody = createEl(doc, "div", "signal-expand-body");
        if (titleInfo.orig) {
          expandBody.appendChild(createEl(doc, "div", "signal-orig-title", `原题：${titleInfo.orig}`));
        }
        if (summary.features.length > 0) {
          const featUl = createEl(doc, "ul", "signal-features");
          summary.features.slice(0, 3).forEach((ft) => {
            featUl.appendChild(createEl(doc, "li", "", ft));
          });
          expandBody.appendChild(featUl);
        }
        if (summary.takeaway) {
          expandBody.appendChild(createEl(doc, "div", "signal-fact-note", `注：${summary.takeaway}`));
        }

        const expandFoot = createEl(doc, "div", "signal-expand-foot");
        const tagsWrap = createEl(doc, "div", "signal-expand-tags");
        if (Array.isArray(ent.metric_history) && ent.metric_history.length >= 2) {
          const spSvg = createSparklineSvg(doc, ent.metric_history);
          if (spSvg) tagsWrap.appendChild(spSvg);
        }
        if (ent.license_name && ent.license_name.toUpperCase() !== "NOASSERTION") {
          tagsWrap.appendChild(createEl(doc, "span", "pill pill-subtle", ent.license_name));
        }
        (ent.matched_domains || []).slice(0, 3).forEach((dkey) => {
          const dm = domainMetaMap.get(dkey);
          const tagBtn = createEl(doc, "button", "pill", shortDomainLabel(dkey, dm ? dm.display_name : dkey));
          tagBtn.type = "button";
          tagBtn.addEventListener("click", (ev) => {
            ev.stopPropagation();
            if (currentState.onSelectChannel) currentState.onSelectChannel(dkey);
          });
          tagsWrap.appendChild(tagBtn);
        });
        expandFoot.appendChild(tagsWrap);

        const actionsWrap = createEl(doc, "div", "signal-expand-actions");
        const safeExt = safeExternalUrl(ent.target_url) || safeExternalUrl(ent.url);
        if (safeExt) {
          const extA = createEl(doc, "a", "inline-action-link", "打开原文 ↗");
          extA.setAttribute("href", safeExt);
          extA.setAttribute("target", "_blank");
          extA.setAttribute("rel", "noopener noreferrer");
          extA.addEventListener("click", (ev) => {
            ev.stopPropagation();
            if (currentState.onMarkRead && ent.entity_id) currentState.onMarkRead(ent.entity_id);
          });
          actionsWrap.appendChild(extA);
        }
        const detailBtn = createEl(doc, "button", "inline-action-link", "完整详情与关联");
        detailBtn.type = "button";
        detailBtn.addEventListener("click", (ev) => {
          ev.stopPropagation();
          openDrawer(ent, rankDiff);
        });
        actionsWrap.appendChild(detailBtn);

        const copyBtn = createEl(doc, "button", "inline-action-link inline-action-muted", "复制摘要");
        copyBtn.type = "button";
        copyBtn.addEventListener("click", async (ev) => {
          ev.stopPropagation();
          try {
            if (global.navigator && global.navigator.clipboard && typeof global.navigator.clipboard.writeText === "function") {
              await global.navigator.clipboard.writeText(buildCopyMarkdown(ent, summary));
            }
            copyBtn.textContent = "已复制";
            setTimeout(() => { copyBtn.textContent = "复制摘要"; }, 1400);
          } catch (_e) {
            copyBtn.textContent = "复制失败";
          }
        });
        actionsWrap.appendChild(copyBtn);

        const readBtn = createEl(doc, "button", "inline-action-link inline-action-muted", isRead ? "标为未读" : "标为已读");
        readBtn.type = "button";
        readBtn.addEventListener("click", (ev) => {
          ev.stopPropagation();
          if (currentState.onToggleRead && ent.entity_id) currentState.onToggleRead(ent.entity_id);
        });
        actionsWrap.appendChild(readBtn);

        expandFoot.appendChild(actionsWrap);
        expandBody.appendChild(expandFoot);
        expandBody.addEventListener("click", (ev) => ev.stopPropagation());
        bodyCol.appendChild(expandBody);

        li.appendChild(bodyCol);
        li.setAttribute("tabindex", "0");
        li.addEventListener("click", toggleRowExpand);
        li.addEventListener("keydown", (ev) => {
          if (ev.key === "Enter" || ev.key === " ") {
            if (typeof ev.preventDefault === "function") ev.preventDefault();
            toggleRowExpand(ev);
          }
        });
        listEl.appendChild(li);
      });

      if (boardView === "overview" && entries.length > 10) {
        const moreLi = createEl(doc, "li", "quadrant-more-row");
        const moreBtn = createEl(doc, "button", "btn-ghost quadrant-more-btn", `查看全部 ${entries.length} 条 →`);
        moreBtn.type = "button";
        moreBtn.addEventListener("click", () => {
          if (currentState.onSelectBoardView) currentState.onSelectBoardView(bkey);
        });
        moreLi.appendChild(moreBtn);
        listEl.appendChild(moreLi);
      }
    });

    const boardPagerEl = doc.getElementById("board-pagination");
    if (boardPagerEl) {
      if (boardView === "overview") {
        boardPagerEl.replaceChildren();
        boardPagerEl.classList.add("hidden");
      } else {
        renderPaginationBar(doc, boardPagerEl, singleBoardPageInfo, (targetPage) => {
          if (currentState.onBoardPageChange) currentState.onBoardPageChange(targetPage);
        });
      }
    }

    if ((isTestEnv || activeTab === "radar") && global.TechRadarSVG && typeof global.TechRadarSVG.renderTechRadar === "function") {
      global.TechRadarSVG.renderTechRadar(
        doc.getElementById("tech-radar-svg"),
        bundle,
        openDrawer,
        doc.getElementById("radar-tooltip"),
        doc.getElementById("radar-side-summary"),
        activeChannel,
        channelBoards
      );
    }

    if (isTestEnv || activeTab === "explorer") {
      renderExplorerTable(doc, bundle, openDrawer, bookmarksSet, currentState);
    }

    const healthBody = (isTestEnv || activeTab === "health") ? doc.getElementById("health-tbody") : null;
    if (healthBody) {
      healthBody.replaceChildren();
      (bundle.source_runs || []).forEach((sr) => {
        const tr = createEl(doc, "tr");
        tr.appendChild(createEl(doc, "td", "", SOURCE_DISPLAY_NAMES[sr.source_name] || sr.source_name));
        tr.appendChild(createEl(doc, "td", "", PLATFORM_NAMES[sr.platform] || sr.platform));
        const stTd = createEl(doc, "td");
        const stCls = sr.status === "ok" ? "pill-ok" : (sr.status === "disabled" ? "pill-neutral" : (sr.status === "partial" ? "pill-warn" : "pill-danger"));
        stTd.appendChild(createEl(doc, "span", `pill ${stCls}`, STATUS_DISPLAY_NAMES[sr.status] || sr.status));
        tr.appendChild(stTd);
        tr.appendChild(createEl(doc, "td", "nowrap-cell", sr.status === "disabled" ? "--" : String(sr.fetched_count)));
        tr.appendChild(createEl(doc, "td", "nowrap-cell", formatDurationSec(sr.duration_ms)));
        tr.appendChild(createEl(doc, "td", "", cleanSourceMessage(sr)));
        healthBody.appendChild(tr);
      });
      if (bundle.llm_telemetry) {
        const lt = bundle.llm_telemetry;
        const tr = createEl(doc, "tr");
        tr.appendChild(createEl(doc, "td", "", "正文提取与中文翻译"));
        tr.appendChild(createEl(doc, "td", "", "本地内置"));
        const stTd = createEl(doc, "td");
        const isOk = lt.status === "ok" || (lt.translated_count || 0) > 0;
        const stCls = isOk ? "pill-ok" : (lt.status === "disabled" ? "pill-neutral" : "pill-warn");
        stTd.appendChild(createEl(doc, "span", `pill ${stCls}`, isOk ? "正常" : (STATUS_DISPLAY_NAMES[lt.status] || lt.status)));
        tr.appendChild(stTd);
        tr.appendChild(createEl(doc, "td", "nowrap-cell", `正文 ${lt.deep_context_fetched || 0} / 译 ${lt.translated_count || 0}`));
        tr.appendChild(createEl(doc, "td", "nowrap-cell", "--"));
        tr.appendChild(createEl(doc, "td", "", lt.provider && lt.provider !== "disabled" ? `已启用 ${lt.provider} 摘要增强` : "零费用免费直译 + 本地缓存（无需配置 AI Key）"));
        healthBody.appendChild(tr);
      }
    }
  }

  function renderExplorerTable(doc, bundle, openDrawer, bookmarksSet, stateObj) {
    const tbody = doc.getElementById("explorer-tbody");
    if (!tbody) return;
    const st = stateObj || {};
    const q = (
      (st.quickSearch !== undefined ? st.quickSearch : "")
      || (doc.getElementById("search-input") && doc.getElementById("search-input").value)
      || ""
    ).trim().toLowerCase();
    const domVal = (doc.getElementById("filter-domain") && doc.getElementById("filter-domain").value) || "all";
    const typeVal = (doc.getElementById("filter-type") && doc.getElementById("filter-type").value) || "all";
    const tierVal = (doc.getElementById("filter-tier") && doc.getElementById("filter-tier").value) || "all";
    const platVal = (doc.getElementById("filter-platform") && doc.getElementById("filter-platform").value) || "all";
    const mfgOnly = Boolean(doc.getElementById("filter-mfg-only") && doc.getElementById("filter-mfg-only").checked);
    const showVariants = Boolean(doc.getElementById("filter-show-variants") && doc.getElementById("filter-show-variants").checked);
    const sortEl = doc.getElementById("select-explorer-sort");
    const sortMode = (sortEl && sortEl.value) || st.explorerSort || "default";
    const sizeEl = doc.getElementById("select-explorer-page-size");
    const expPageSize = clampInt((sizeEl && sizeEl.value) || st.explorerPageSize || 50, 10, 100, 50);
    const expPage = st.explorerPage || 1;
    const customWeights = sanitizeWeights(st.customWeights);
    const mutedKeywords = Array.isArray(st.mutedKeywords) ? st.mutedKeywords : [];

    const domainMetaMap = new Map((bundle.domains || []).map((d) => [d.key, d]));
    const filteredRows = (bundle.entities || []).filter((ent) => {
      if (isMutedByUser(ent, mutedKeywords)) return false;
      if (!showVariants && ent.entity_type === "model" && ent.base_model_relation === "quantized") return false;
      if (domVal !== "all" && !matchesChannel(ent, domVal, bookmarksSet)) return false;
      if (!matchesEntityTypeFilter(ent, typeVal, false)) return false;
      if (tierVal !== "all" && ent.signal_tier !== tierVal) return false;
      if (platVal !== "all" && !(ent.platforms || []).includes(platVal)) return false;
      if (mfgOnly && (ent.manufacturing_score || 0) < 30) return false;
      if (q && !matchesSearchQuery(ent, q)) return false;
      return true;
    }).slice().sort((a, b) => {
      if (q && sortMode === "default") {
        const rd = searchRelevanceScore(b, q) - searchRelevanceScore(a, q);
        if (Math.abs(rd) > 0.01) return rd;
      }
      if (sortMode === "default") {
        return (b.hotness_score + (b.resonance_count || 1) * 5) - (a.hotness_score + (a.resonance_count || 1) * 5);
      }
      const sa = rankScoreForMode(a, sortMode, customWeights);
      const sb = rankScoreForMode(b, sortMode, customWeights);
      if (sb !== sa) return sb - sa;
      return (b.hotness_score || 0) - (a.hotness_score || 0);
    });

    // Also collapse name-based HF packaging clones in Explorer when showVariants is off
    const rows = showVariants ? filteredRows : (() => {
      const seenFam = new Set();
      return filteredRows.filter((e) => {
        if (e.entity_type !== "model") return true;
        const raw = String(e.title || "").trim().toLowerCase();
        const leaf = raw.includes("/") ? raw.split("/").slice(1).join("/") : raw;
        const base = leaf.replace(/[-_](?:gguf|fp8|fp4|nvfp4|awq|gptq|exl[23]|mlx|bnb|int4|int8|q[2-8]_[a-z0-9_]+|uncensored|abliterated|obliterated|heretic[-a-z0-9]*|gsq[-a-z0-9]*|rco[-a-z0-9]*|lookatmyquant[-0-9.a-z]*|strata|unbound|comfy)\b.*$/i, "").replace(/[-_]+$/, "");
        if (!base) return true;
        if (seenFam.has(base)) return false;
        seenFam.add(base);
        return true;
      });
    })();

    const pageInfo = paginateItems(rows, expPage, expPageSize);
    st.explorerPage = pageInfo.page;

    tbody.replaceChildren();
    pageInfo.slice.forEach((ent) => {
      const tr = createEl(doc, "tr");
      const titleTd = createEl(doc, "td");
      const rowTitle = getPrimaryTitleInfo(ent);
      titleTd.appendChild(createSafeLinkOrSpan(doc, rowTitle.primary, ent.url, "signal-title"));
      if (rowTitle.orig) {
        titleTd.appendChild(createEl(doc, "div", "signal-orig-title", rowTitle.orig));
      }
      const subDesc = trimSentence(pickStructuredSummary(ent).overview, 110);
      if (subDesc && subDesc.trim().toLowerCase() !== String(rowTitle.primary || "").trim().toLowerCase()) {
        titleTd.appendChild(createEl(doc, "div", "explorer-sub-desc", subDesc));
      }
      tr.appendChild(titleTd);

      const chTd = createEl(doc, "td");
      const wrap = createEl(doc, "div", "signal-meta-left");
      appendChannelTagPills(doc, wrap, ent, domainMetaMap, 2);
      if ((ent.manufacturing_score || 0) >= 30 && !(ent.matched_domains || []).includes("manufacturing_physical_ai")) {
        wrap.appendChild(createEl(doc, "span", "pill pill-ok", `制造 ${ent.manufacturing_score}`));
      }
      chTd.appendChild(wrap);
      tr.appendChild(chTd);

      const tierCell = createEl(doc, "td", "nowrap-cell", TIER_LABELS[ent.signal_tier] || ent.signal_tier);
      tr.appendChild(tierCell);
      const expMetric = formatPrimaryRowMetric(ent, "hot", {});
      tr.appendChild(createEl(doc, "td", "nowrap-cell", expMetric.text || `热度 ${ent.hotness_score}`));
      const expVel = formatPrimaryRowMetric(ent, "rising", {});
      const cleanVel = (expVel && expVel.text && !/unknown|待积累/i.test(expVel.text))
        ? expVel.text
        : "--";
      tr.appendChild(createEl(doc, "td", "nowrap-cell", cleanVel));
      const platLabels = (ent.platforms || []).map((p) => PLATFORM_NAMES[p] || p).join(" / ");
      tr.appendChild(createEl(doc, "td", "", (ent.resonance_count || 1) >= 2 ? `${platLabels} ×${ent.resonance_count}` : platLabels));
      tr.addEventListener("click", () => openDrawer && openDrawer(ent));
      tbody.appendChild(tr);
    });

    const expPagerEl = doc.getElementById("explorer-pagination");
    if (expPagerEl) {
      renderPaginationBar(doc, expPagerEl, pageInfo, (targetPage) => {
        if (st.onExplorerPageChange) {
          st.onExplorerPageChange(targetPage);
        } else {
          st.explorerPage = targetPage;
          renderExplorerTable(doc, bundle, openDrawer, bookmarksSet, st);
        }
      });
    }
  }

  function populateFilterMenus(doc, bundle, state, onRerender) {
    const bookmarksSet = state.bookmarksSet || null;
    const domSelect = doc.getElementById("filter-domain");
    if (domSelect) {
      domSelect.replaceChildren();
      domSelect.appendChild(createEl(doc, "option", "", "全部视角（含通用趋势）")).setAttribute("value", "all");
      domSelect.appendChild(createEl(doc, "option", "", "我的收藏")).setAttribute("value", "__bookmarks__");
      (bundle.domains || []).forEach((d) => {
        const opt = createEl(doc, "option", "", d.display_name);
        opt.setAttribute("value", d.key);
        domSelect.appendChild(opt);
      });
      domSelect.value = state.activeChannel || "all";
    }

    const platSelect = doc.getElementById("filter-platform");
    if (platSelect) {
      platSelect.replaceChildren();
      platSelect.appendChild(createEl(doc, "option", "", "全部来源平台")).setAttribute("value", "all");
      const plats = Array.from(new Set((bundle.entities || []).flatMap((e) => e.platforms || []))).sort();
      plats.forEach((p) => {
        const opt = createEl(doc, "option", "", PLATFORM_NAMES[p] || p);
        opt.setAttribute("value", p);
        platSelect.appendChild(opt);
      });
    }

    const chBar = doc.getElementById("channel-bar");
    if (chBar) {
      chBar.replaceChildren();
      const totalCnt = (bundle.entities || []).length;
      const bmCount = bookmarksSet
        ? (bundle.entities || []).filter((e) => bookmarksSet.has(e.entity_id)).length
        : 0;

      const mkChip = (key, label, count) => {
        const active = (state.activeChannel || "all") === key;
        const btn = createEl(doc, "button", `channel-chip${active ? " active" : ""}`);
        btn.type = "button";
        btn.setAttribute("data-channel", key);
        btn.appendChild(createEl(doc, "span", "channel-chip-label", label));
        btn.appendChild(createEl(doc, "span", "channel-chip-count", String(count)));
        btn.addEventListener("click", () => {
          if (state.onSelectChannel) {
            state.onSelectChannel(key);
            return;
          }
          state.activeChannel = key;
          state.activeTopic = null;
          state.boardPage = 1;
          const explorerSel = doc.getElementById("filter-domain");
          if (explorerSel) explorerSel.value = key;
          populateFilterMenus(doc, bundle, state, onRerender);
          onRerender();
        });
        return btn;
      };

      const quickGroup = createEl(doc, "div", "sidebar-group");
      quickGroup.appendChild(mkChip("all", "全部趋势", totalCnt));
      quickGroup.appendChild(mkChip("__bookmarks__", "★ 收藏", bmCount));
      chBar.appendChild(quickGroup);

      const domains = (bundle.domains || []).slice().sort((a, b) => a.sector_index - b.sector_index);
      const hasGroups = domains.some((d) => Boolean(d.group));
      if (hasGroups) {
        const usedKeys = new Set();
        GROUP_ORDER.forEach(([gKey, defaultLabel]) => {
          const items = domains.filter((d) => d.group === gKey);
          if (items.length === 0) return;
          const grpEl = createEl(doc, "div", "sidebar-group");
          grpEl.appendChild(createEl(doc, "div", "sidebar-group-title", defaultLabel));
          items.forEach((d) => {
            usedKeys.add(d.key);
            const cnt = (bundle.entities || []).filter((e) => matchesChannel(e, d.key)).length;
            grpEl.appendChild(mkChip(d.key, shortDomainLabel(d.key, d.display_name), cnt));
          });
          chBar.appendChild(grpEl);
        });
        const leftovers = domains.filter((d) => !usedKeys.has(d.key));
        if (leftovers.length > 0) {
          const extraGrp = createEl(doc, "div", "sidebar-group");
          extraGrp.appendChild(createEl(doc, "div", "sidebar-group-title", "其他方向"));
          leftovers.forEach((d) => {
            const cnt = (bundle.entities || []).filter((e) => matchesChannel(e, d.key)).length;
            extraGrp.appendChild(mkChip(d.key, shortDomainLabel(d.key, d.display_name), cnt));
          });
          chBar.appendChild(extraGrp);
        }
      } else {
        const legacyGrp = createEl(doc, "div", "sidebar-group");
        legacyGrp.appendChild(createEl(doc, "div", "sidebar-group-title", "技术方向"));
        domains.forEach((d) => {
          const cnt = (bundle.entities || []).filter((e) => matchesChannel(e, d.key)).length;
          legacyGrp.appendChild(mkChip(d.key, shortDomainLabel(d.key, d.display_name), cnt));
        });
        chBar.appendChild(legacyGrp);
      }
    }
  }

  async function bootDashboard() {
    const doc = global.document;
    if (!doc) return;
    let activeBundle = null;
    let manifestData = null;
    const bundleCache = new Map();
    const prefs = loadPrefs();

    const state = {
      activeTab: "boards",
      activeChannel: "all",
      boardsMfgOnly: false,
      onlyResonance: false,
      onlyNewsCommunity: false,
      onlyBookmarks: false,
      onlyMovers: false,
      onlyStreak: false,
      onlyUnread: false,
      activeTopic: null,
      entityTypeFilter: "all",
      signalTierFilter: "all",
      boardView: "hot",
      boardPage: 1,
      boardPageSize: prefs.boardPageSize,
      explorerPage: 1,
      explorerPageSize: prefs.explorerPageSize,
      explorerSort: "default",
      rankMode: prefs.rankMode,
      compareMode: prefs.compareMode,
      theme: prefs.theme,
      expandAll: prefs.expandAll,
      expandedIdsSet: new Set(),
      mutedKeywords: prefs.mutedKeywords || [],
      customWeights: prefs.customWeights,
      compareBundle: null,
      compareMeta: null,
      lastChannelBoards: null,
      lastFocusedEl: null,
      quickSearch: "",
      bookmarksSet: loadBookmarks(),
      readIdsSet: loadReadIds(),
      bookmarkSnapshots: loadBookmarkSnapshots(),
      onSelectChannel: null,
      onToggleBookmark: null,
      onMarkRead: null,
      onToggleRead: null,
      onBoardPageChange: null,
      onExplorerPageChange: null,
      onSelectBoardView: null,
      onSelectTopic: null,
      onClearSearch: null
    };

    const debounce = (fn, delayMs) => {
      let timer = null;
      return (...args) => {
        if (timer) clearTimeout(timer);
        timer = setTimeout(() => fn(...args), delayMs);
      };
    };

    const rerender = () => {
      if (activeBundle) renderBundle(doc, activeBundle, state);
    };
    const rerenderDebounced = debounce(rerender, 120);

    const fetchBundleCached = async (relPath) => {
      const cleanRel = relPath.replace(/^\/+/, "");
      if (bundleCache.has(cleanRel)) return bundleCache.get(cleanRel);
      const cacheMode = cleanRel.startsWith("releases/") ? "default" : "no-store";
      const bResp = await fetch(`./${cleanRel}`, { cache: cacheMode });
      if (!bResp.ok) throw new Error(`bundle HTTP ${bResp.status}`);
      const data = await bResp.json();
      bundleCache.set(cleanRel, data);
      return data;
    };

    const syncCompareBundle = async () => {
      if (!activeBundle || !manifestData) {
        state.compareBundle = null;
        state.compareMeta = null;
        return;
      }
      const picked = pickCompareRelease(manifestData, activeBundle.run_id, state.compareMode);
      if (!picked) {
        state.compareBundle = null;
        state.compareMeta = null;
        return;
      }
      try {
        state.compareBundle = await fetchBundleCached(picked.entry.bundle_path);
        state.compareMeta = picked;
      } catch (_err) {
        state.compareBundle = null;
        state.compareMeta = null;
      }
    };

    state.onSelectChannel = (key) => {
      state.activeChannel = key;
      state.activeTopic = null;
      state.boardPage = 1;
      const explorerSel = doc.getElementById("filter-domain");
      if (explorerSel) explorerSel.value = key;
      if (activeBundle) {
        // Auto-avoid sparse dead-end views (e.g. clicking Manufacturing while on Rising with only 3 items)
        if (key !== "all" && key !== "__bookmarks__" && state.boardView !== "hot" && state.boardView !== "overview") {
          const probeBoards = buildChannelBoards(activeBundle, key, state);
          if ((probeBoards[state.boardView] || []).length < 5 && (probeBoards.hot || []).length >= 5) {
            state.boardView = "hot";
            applyBoardViewMode(doc, state.boardView);
          }
        }
        populateFilterMenus(doc, activeBundle, state, rerender);
        renderBundle(doc, activeBundle, state);
      }
    };

    state.onToggleBookmark = (eid) => {
      if (state.bookmarksSet.has(eid)) {
        state.bookmarksSet.delete(eid);
        state.bookmarkSnapshots.delete(eid);
      } else {
        state.bookmarksSet.add(eid);
        if (activeBundle && Array.isArray(activeBundle.entities)) {
          const found = activeBundle.entities.find((e) => e.entity_id === eid);
          if (found) state.bookmarkSnapshots.set(eid, found);
        }
      }
      saveBookmarks(state.bookmarksSet);
      saveBookmarkSnapshots(state.bookmarkSnapshots);
      if (activeBundle) {
        populateFilterMenus(doc, activeBundle, state, rerender);
        renderBundle(doc, activeBundle, state);
      }
    };

    state.onMarkRead = (eid) => {
      if (!eid || state.readIdsSet.has(eid)) return;
      state.readIdsSet.add(eid);
      saveReadIds(state.readIdsSet);
      rerender();
    };

    state.onToggleRead = (eid) => {
      if (!eid) return;
      if (state.readIdsSet.has(eid)) state.readIdsSet.delete(eid);
      else state.readIdsSet.add(eid);
      saveReadIds(state.readIdsSet);
      rerender();
    };

    state.onBoardPageChange = (targetPage) => {
      state.boardPage = targetPage;
      rerender();
      const tb = doc.querySelector(".board-toolbar");
      if (tb && typeof tb.scrollIntoView === "function") {
        tb.scrollIntoView({ block: "nearest", behavior: "smooth" });
      }
    };

    state.onExplorerPageChange = (targetPage) => {
      state.explorerPage = targetPage;
      if (activeBundle) {
        renderExplorerTable(
          doc,
          activeBundle,
          (ent) => openEntityDrawer(doc, activeBundle, ent, {
            bookmarksSet: state.bookmarksSet,
            onToggleBookmark: state.onToggleBookmark
          }),
          state.bookmarksSet,
          state
        );
      }
    };

    state.onSelectBoardView = (bkey) => {
      state.boardView = bkey || "hot";
      state.boardPage = 1;
      applyBoardViewMode(doc, state.boardView);
      rerender();
    };

    state.onSelectTopic = (topic) => {
      const next = (!topic || (state.activeTopic && state.activeTopic.toLowerCase() === String(topic).toLowerCase()))
        ? null
        : String(topic);
      state.activeTopic = next;
      state.boardPage = 1;
      if (next && state.boardView !== "hot") {
        state.boardView = "hot";
        applyBoardViewMode(doc, state.boardView);
      }
      rerender();
    };

    state.onClearSearch = () => {
      state.quickSearch = "";
      state.boardPage = 1;
      state.explorerPage = 1;
      const gs = doc.getElementById("global-search-input");
      const es = doc.getElementById("search-input");
      if (gs) gs.value = "";
      if (es) es.value = "";
      rerender();
    };

    const closeMoreMenu = () => {
      const m = doc.getElementById("more-tools-menu");
      if (m) m.open = false;
    };

    const boardOverviewBtn = doc.getElementById("btn-board-overview");
    if (boardOverviewBtn) {
      boardOverviewBtn.addEventListener("click", () => {
        state.boardView = state.boardView === "overview" ? "hot" : "overview";
        state.boardPage = 1;
        closeMoreMenu();
        applyBoardViewMode(doc, state.boardView);
        rerender();
      });
    }

    doc.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.getAttribute("data-tab") || "boards";
        state.activeTab = target;
        const moreMenu = doc.getElementById("more-tools-menu");
        if (moreMenu) moreMenu.open = false;
        doc.querySelectorAll(".tab-btn").forEach((b) => {
          const isCur = b === btn;
          b.classList.toggle("active", isCur);
          b.setAttribute("aria-selected", isCur ? "true" : "false");
        });
        doc.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
        const panel = doc.getElementById(`tab-${target}`);
        if (panel) panel.classList.add("active");
        rerender();
      });
    });

    const themeBtn = doc.getElementById("btn-theme");
    if (themeBtn) {
      const htmlEl = doc.documentElement;
      const prefersDark = Boolean(
        global.matchMedia && global.matchMedia("(prefers-color-scheme: dark)").matches
      );
      const initialTheme = prefs.theme || (prefersDark ? "dark" : "light");
      state.theme = initialTheme;
      htmlEl.setAttribute("data-theme", initialTheme);
      const syncThemeLabel = () => {
        const cur = htmlEl.getAttribute("data-theme") || "light";
        themeBtn.textContent = cur === "dark" ? "浅色" : "深色";
      };
      syncThemeLabel();
      themeBtn.addEventListener("click", () => {
        const nextTheme = htmlEl.getAttribute("data-theme") === "dark" ? "light" : "dark";
        htmlEl.setAttribute("data-theme", nextTheme);
        state.theme = nextTheme;
        savePrefs(state);
        syncThemeLabel();
      });
    }

    const toggleBriefBtn = doc.getElementById("btn-toggle-brief");
    const briefDetailsEl = doc.getElementById("brief-details");
    if (toggleBriefBtn && briefDetailsEl) {
      const syncBriefBtn = () => {
        const isOpen = Boolean(briefDetailsEl.open);
        toggleBriefBtn.textContent = isOpen ? "收起速览 ▴" : "今日速览 ▾";
        toggleBriefBtn.setAttribute("aria-expanded", isOpen ? "true" : "false");
        if (isOpen) toggleBriefBtn.classList.add("is-active");
        else toggleBriefBtn.classList.remove("is-active");
      };
      syncBriefBtn();
      toggleBriefBtn.addEventListener("click", () => {
        briefDetailsEl.open = !briefDetailsEl.open;
        const moreMenu = doc.getElementById("more-tools-menu");
        if (moreMenu) moreMenu.open = false;
        syncBriefBtn();
      });
    }

    const expandAllBtn = doc.getElementById("btn-expand-all");
    if (expandAllBtn) {
      const syncExpandAllBtn = () => {
        expandAllBtn.textContent = state.expandAll ? "收起全部" : "展开全部";
        expandAllBtn.setAttribute("aria-pressed", state.expandAll ? "true" : "false");
        if (state.expandAll) expandAllBtn.classList.add("is-active");
        else expandAllBtn.classList.remove("is-active");
      };
      syncExpandAllBtn();
      expandAllBtn.addEventListener("click", () => {
        state.expandAll = !state.expandAll;
        state.expandedIdsSet.clear();
        savePrefs(state);
        syncExpandAllBtn();
        rerender();
      });
    }

    doc.querySelectorAll("#board-view-switcher .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.boardView = btn.getAttribute("data-board-view") || "rising";
        state.boardPage = 1;
        applyBoardViewMode(doc, state.boardView);
        rerender();
      });
    });

    const closeDrawer = () => {
      const d = doc.getElementById("detail-drawer");
      const b = doc.getElementById("drawer-backdrop");
      if (d) d.classList.add("hidden");
      if (b) b.classList.add("hidden");
      if (state.lastFocusedEl && typeof state.lastFocusedEl.focus === "function") {
        state.lastFocusedEl.focus();
        state.lastFocusedEl = null;
      }
    };
    const origRenderOpenHook = () => {
      state.lastFocusedEl = doc.activeElement || null;
    };
    state.onSelectEntity = (ent, rankDiff) => {
      origRenderOpenHook();
      openEntityDrawer(doc, activeBundle, ent, {
        bookmarksSet: state.bookmarksSet,
        onToggleBookmark: state.onToggleBookmark,
        rankDiff,
        compareMeta: state.compareMeta
      });
    };
    const closeBtn = doc.getElementById("drawer-close");
    const backdrop = doc.getElementById("drawer-backdrop");
    if (closeBtn) closeBtn.addEventListener("click", closeDrawer);
    if (backdrop) backdrop.addEventListener("click", closeDrawer);

    doc.addEventListener("keydown", (ev) => {
      if (ev.key === "Escape") {
        closeDrawer();
        closeMoreMenu();
      } else if (ev.key === "/" && !ev.ctrlKey && !ev.metaKey && !ev.altKey) {
        const tag = (doc.activeElement && doc.activeElement.tagName || "").toLowerCase();
        if (tag !== "input" && tag !== "textarea" && tag !== "select") {
          const gs = doc.getElementById("global-search-input");
          if (gs) {
            ev.preventDefault();
            gs.focus();
          }
        }
      }
    });

    doc.addEventListener("click", (ev) => {
      const m = doc.getElementById("more-tools-menu");
      if (m && m.open && typeof m.contains === "function" && ev.target && !m.contains(ev.target)) {
        m.open = false;
      }
    });

    const entityTypeSel = doc.getElementById("select-entity-type");
    if (entityTypeSel) {
      entityTypeSel.addEventListener("change", () => {
        state.entityTypeFilter = entityTypeSel.value || "all";
        state.boardPage = 1;
        rerender();
      });
    }
    const signalTierSel = doc.getElementById("select-signal-tier");
    if (signalTierSel) {
      signalTierSel.addEventListener("change", () => {
        state.signalTierFilter = signalTierSel.value || "all";
        state.boardPage = 1;
        rerender();
      });
    }
    const streakToggle = doc.getElementById("toggle-boards-streak");
    if (streakToggle) {
      streakToggle.addEventListener("change", () => {
        state.onlyStreak = Boolean(streakToggle.checked);
        state.boardPage = 1;
        rerender();
      });
    }
    const unreadToggle = doc.getElementById("toggle-boards-unread");
    if (unreadToggle) {
      unreadToggle.addEventListener("change", () => {
        state.onlyUnread = Boolean(unreadToggle.checked);
        state.boardPage = 1;
        rerender();
      });
    }
    const markAllReadBtn = doc.getElementById("btn-mark-all-read");
    if (markAllReadBtn) {
      markAllReadBtn.addEventListener("click", () => {
        if (!activeBundle) return;
        const boards = state.lastChannelBoards || {};
        const bkey = state.boardView === "overview" ? "rising" : (state.boardView || "rising");
        const pageInfo = paginateItems(boards[bkey] || [], state.boardPage, state.boardPageSize);
        pageInfo.slice.forEach((item) => {
          if (item && item.entity_id) state.readIdsSet.add(item.entity_id);
        });
        saveReadIds(state.readIdsSet);
        const moreMenu = doc.getElementById("more-tools-menu");
        if (moreMenu) moreMenu.open = false;
        rerender();
      });
    }

    const exportCurrentBoard = (format) => {
      if (!activeBundle) return;
      const boards = state.lastChannelBoards || buildChannelBoards(activeBundle, state.activeChannel, state);
      const bkey = state.boardView === "overview" ? "rising" : (state.boardView || "rising");
      const list = boards[bkey] || [];
      let content = "";
      let mime = "text/markdown;charset=utf-8";
      let ext = "md";
      if (format === "csv") {
        mime = "text/csv;charset=utf-8";
        ext = "csv";
        const csvEsc = (v) => `"${String(v || "").replace(/"/g, '""')}"`;
        const rows = [["rank", "type", "title", "url", "domain", "tier", "hotness", "velocity", "overview"]];
        list.forEach((item) => {
          const ent = item.entity || {};
          const ov = pickStructuredSummary(ent).overview;
          rows.push([
            item.rank,
            ENTITY_TYPE_LABELS[ent.entity_type] || ent.entity_type,
            getPrimaryTitleInfo(ent).primary,
            ent.url || "",
            ent.primary_domain || "",
            TIER_LABELS[ent.signal_tier] || ent.signal_tier,
            ent.hotness_score,
            (ent.velocity && ent.velocity.display_label) || "",
            ov
          ].map(csvEsc).join(","));
        });
        content = "\ufeff" + rows.join("\r\n");
      } else {
        const lines = [
          `# TechPulse Radar 导出视图 (${activeBundle.report_date} · ${bkey})`,
          ""
        ];
        list.forEach((item) => {
          if (item.entity) {
            lines.push(buildCopyMarkdown(item.entity, pickStructuredSummary(item.entity)));
            lines.push("");
          }
        });
        content = lines.join("\n");
      }
      if (typeof global.Blob === "function" && global.URL && typeof global.URL.createObjectURL === "function") {
        const blob = new global.Blob([content], { type: mime });
        const url = global.URL.createObjectURL(blob);
        const a = doc.createElement("a");
        a.setAttribute("href", url);
        a.setAttribute("download", `techpulse_${activeBundle.report_date}_${bkey}.${ext}`);
        doc.body.appendChild(a);
        a.click();
        doc.body.removeChild(a);
        global.URL.revokeObjectURL(url);
      }
    };

    const btnExportMd = doc.getElementById("btn-export-md");
    if (btnExportMd) btnExportMd.addEventListener("click", () => { closeMoreMenu(); exportCurrentBoard("md"); });
    const btnExportCsv = doc.getElementById("btn-export-csv");
    if (btnExportCsv) btnExportCsv.addEventListener("click", () => { closeMoreMenu(); exportCurrentBoard("csv"); });
    const btnOpenReport = doc.getElementById("btn-open-report");
    if (btnOpenReport) {
      btnOpenReport.addEventListener("click", () => {
        closeMoreMenu();
        if (!activeBundle || !activeBundle.run_id) return;
        const safeRunId = String(activeBundle.run_id).replace(/[^A-Za-z0-9._-]/g, "");
        if (safeRunId && typeof global.open === "function") {
          global.open(`./releases/${safeRunId}/report.md`, "_blank", "noopener");
        }
      });
    }
    const btnCopyBrief = doc.getElementById("btn-copy-brief");
    if (btnCopyBrief) {
      btnCopyBrief.addEventListener("click", async () => {
        if (!activeBundle) return;
        const briefText = buildMorningBriefText(activeBundle, state.mutedKeywords);
        if (!briefText) return;
        try {
          if (global.navigator && global.navigator.clipboard && typeof global.navigator.clipboard.writeText === "function") {
            await global.navigator.clipboard.writeText(briefText);
          }
          btnCopyBrief.textContent = "已复制早报 ✓";
          setTimeout(() => { btnCopyBrief.textContent = "复制今日早报"; closeMoreMenu(); }, 900);
        } catch (_e) {
          btnCopyBrief.textContent = "复制失败";
          setTimeout(() => { btnCopyBrief.textContent = "复制今日早报"; }, 1800);
        }
      });
    }

    const mfgToggle = doc.getElementById("toggle-boards-mfg");
    if (mfgToggle) {
      mfgToggle.addEventListener("change", () => {
        state.boardsMfgOnly = Boolean(mfgToggle.checked);
        state.boardPage = 1;
        rerender();
      });
    }
    const resToggle = doc.getElementById("toggle-boards-resonance");
    if (resToggle) {
      resToggle.addEventListener("change", () => {
        state.onlyResonance = Boolean(resToggle.checked);
        state.boardPage = 1;
        rerender();
      });
    }
    const newsToggle = doc.getElementById("toggle-boards-news");
    if (newsToggle) {
      newsToggle.addEventListener("change", () => {
        state.onlyNewsCommunity = Boolean(newsToggle.checked);
        state.boardPage = 1;
        if (state.onlyNewsCommunity && state.boardView === "rising") {
          state.boardView = "hot";
          applyBoardViewMode(doc, state.boardView);
        }
        rerender();
      });
    }
    const bmToggle = doc.getElementById("toggle-boards-bookmarks");
    if (bmToggle) {
      bmToggle.addEventListener("change", () => {
        state.onlyBookmarks = Boolean(bmToggle.checked);
        state.boardPage = 1;
        rerender();
      });
    }
    const moversToggle = doc.getElementById("toggle-boards-movers");
    if (moversToggle) {
      moversToggle.addEventListener("change", () => {
        state.onlyMovers = Boolean(moversToggle.checked);
        state.boardPage = 1;
        rerender();
      });
    }

    const rankSel = doc.getElementById("select-rank-mode");
    const weightsPanel = doc.getElementById("custom-weights-panel");
    const toggleWeightsBtn = doc.getElementById("btn-toggle-weights");
    const syncWeightInputs = () => {
      ["hotness", "velocity", "resonance", "manufacturing", "frontier"].forEach((k) => {
        const inp = doc.getElementById(`weight-${k}`);
        const valEl = doc.getElementById(`weight-${k}-val`);
        const v = state.customWeights[k];
        if (inp) inp.value = String(v);
        if (valEl) valEl.textContent = String(v);
      });
      const hintEl = doc.getElementById("weights-formula-hint");
      if (hintEl) {
        const w = state.customWeights;
        const tot = Math.max(1, w.hotness + w.velocity + w.resonance + w.manufacturing + w.frontier);
        const pct = (x) => `${Math.round((x / tot) * 100)}%`;
        hintEl.textContent = `当前占比：热度 ${pct(w.hotness)} · 增速 ${pct(w.velocity)} · 共振 ${pct(w.resonance)} · 制造 ${pct(w.manufacturing)} · 前沿 ${pct(w.frontier)}`;
      }
    };
    syncWeightInputs();

    if (rankSel) {
      rankSel.value = state.rankMode;
      rankSel.addEventListener("change", () => {
        state.rankMode = rankSel.value || "default";
        state.boardPage = 1;
        savePrefs(state);
        if (state.rankMode === "custom" && weightsPanel) {
          weightsPanel.classList.remove("hidden");
        }
        rerender();
      });
    }
    if (toggleWeightsBtn && weightsPanel) {
      toggleWeightsBtn.addEventListener("click", () => {
        const willShow = weightsPanel.classList.contains("hidden");
        weightsPanel.classList.toggle("hidden", !willShow);
        closeMoreMenu();
      });
    }
    ["hotness", "velocity", "resonance", "manufacturing", "frontier"].forEach((k) => {
      const inp = doc.getElementById(`weight-${k}`);
      if (!inp) return;
      inp.addEventListener("input", () => {
        state.customWeights[k] = clampInt(inp.value, 0, 100, DEFAULT_CUSTOM_WEIGHTS[k]);
        state.rankMode = "custom";
        if (rankSel) rankSel.value = "custom";
        state.boardPage = 1;
        syncWeightInputs();
        savePrefs(state);
        rerenderDebounced();
      });
    });
    const resetWeightsBtn = doc.getElementById("btn-reset-weights");
    if (resetWeightsBtn) {
      resetWeightsBtn.addEventListener("click", () => {
        state.customWeights = { ...DEFAULT_CUSTOM_WEIGHTS };
        state.boardPage = 1;
        syncWeightInputs();
        savePrefs(state);
        rerender();
      });
    }
    if (typeof doc.querySelectorAll === "function") {
      const presetBtns = doc.querySelectorAll(".weight-preset-btn");
      presetBtns.forEach((pBtn) => {
        pBtn.addEventListener("click", () => {
          const pKey = pBtn.getAttribute("data-weight-preset");
          const preset = WEIGHT_PRESETS[pKey];
          if (!preset) return;
          state.customWeights = { ...preset };
          state.rankMode = "custom";
          if (rankSel) rankSel.value = "custom";
          state.boardPage = 1;
          presetBtns.forEach((b) => b.classList.toggle("is-active", b === pBtn));
          syncWeightInputs();
          savePrefs(state);
          rerender();
        });
      });
    }
    const muteInput = doc.getElementById("input-mute-keywords");
    const clearMutesBtn = doc.getElementById("btn-clear-mutes");
    if (muteInput) {
      muteInput.value = (state.mutedKeywords || []).join(", ");
      muteInput.addEventListener("input", () => {
        state.mutedKeywords = parseMutedKeywords(muteInput.value);
        state.boardPage = 1;
        state.explorerPage = 1;
        savePrefs(state);
        rerenderDebounced();
      });
    }
    if (clearMutesBtn) {
      clearMutesBtn.addEventListener("click", () => {
        state.mutedKeywords = [];
        if (muteInput) muteInput.value = "";
        state.boardPage = 1;
        state.explorerPage = 1;
        savePrefs(state);
        rerender();
      });
    }

    const pageSizeSel = doc.getElementById("select-board-page-size");
    if (pageSizeSel) {
      pageSizeSel.value = String(state.boardPageSize);
      pageSizeSel.addEventListener("change", () => {
        state.boardPageSize = clampInt(pageSizeSel.value, 15, 100, 20);
        state.boardPage = 1;
        savePrefs(state);
        rerender();
      });
    }

    const expSortSel = doc.getElementById("select-explorer-sort");
    if (expSortSel) expSortSel.value = state.explorerSort;
    const expPageSizeSel = doc.getElementById("select-explorer-page-size");
    if (expPageSizeSel) expPageSizeSel.value = String(state.explorerPageSize);

    const globalSearch = doc.getElementById("global-search-input");
    const explorerSearch = doc.getElementById("search-input");
    if (globalSearch) {
      globalSearch.addEventListener("input", () => {
        state.quickSearch = globalSearch.value || "";
        state.boardPage = 1;
        state.explorerPage = 1;
        if (explorerSearch) explorerSearch.value = state.quickSearch;
        rerenderDebounced();
      });
    }

    const renderExplorerDebounced = debounce(() => {
      if (activeBundle) {
        renderExplorerTable(
          doc,
          activeBundle,
          (ent) => openEntityDrawer(doc, activeBundle, ent, {
            bookmarksSet: state.bookmarksSet,
            onToggleBookmark: state.onToggleBookmark
          }),
          state.bookmarksSet,
          state
        );
      }
    }, 120);

    [
      "search-input",
      "filter-domain",
      "filter-type",
      "filter-tier",
      "filter-platform",
      "filter-mfg-only",
      "filter-show-variants",
      "select-explorer-sort",
      "select-explorer-page-size"
    ].forEach((id) => {
      const el = doc.getElementById(id);
      if (el) {
        el.addEventListener(id === "search-input" ? "input" : "change", () => {
          if (id === "search-input" && globalSearch) {
            state.quickSearch = el.value || "";
            globalSearch.value = state.quickSearch;
          }
          if (id === "select-explorer-sort") state.explorerSort = el.value || "default";
          if (id === "select-explorer-page-size") {
            state.explorerPageSize = clampInt(el.value, 20, 200, 50);
            savePrefs(state);
          }
          state.explorerPage = 1;
          if (id === "search-input") {
            renderExplorerDebounced();
          } else if (activeBundle) {
            renderExplorerTable(
              doc,
              activeBundle,
              (ent) => openEntityDrawer(doc, activeBundle, ent, {
                bookmarksSet: state.bookmarksSet,
                onToggleBookmark: state.onToggleBookmark
              }),
              state.bookmarksSet,
              state
            );
          }
        });
      }
    });

    try {
      const mResp = await fetch("./data/manifest.json", { cache: "no-store" });
      if (!mResp.ok) throw new Error(`manifest HTTP ${mResp.status}`);
      const manifest = await mResp.json();
      manifestData = manifest;

      const relList = manifest.releases || [];
      const dateCounts = new Map();
      relList.forEach((r) => {
        const d = r && r.report_date ? String(r.report_date) : "";
        dateCounts.set(d, (dateCounts.get(d) || 0) + 1);
      });

      const sel = doc.getElementById("select-release");
      if (sel) {
        sel.replaceChildren();
        relList.forEach((r) => {
          const opt = createEl(doc, "option", "", formatReleaseOptionLabel(r, dateCounts));
          opt.setAttribute("value", r.bundle_path);
          if (r.run_id === manifest.current_run_id) opt.selected = true;
          sel.appendChild(opt);
        });
      }

      const cmpSel = doc.getElementById("select-compare-release");
      const populateCompareMenu = (currentRunId) => {
        if (!cmpSel) return;
        cmpSel.replaceChildren();
        cmpSel.appendChild(createEl(doc, "option", "", "对比上周 (≈7天)")).setAttribute("value", "auto_7d");
        cmpSel.appendChild(createEl(doc, "option", "", "对比上次更新")).setAttribute("value", "auto_prev");
        cmpSel.appendChild(createEl(doc, "option", "", "不对比")).setAttribute("value", "none");
        relList.forEach((r) => {
          if (r.run_id === currentRunId) return;
          const opt = createEl(doc, "option", "", `对比 ${formatReleaseOptionLabel(r, dateCounts)}`);
          opt.setAttribute("value", r.run_id);
          cmpSel.appendChild(opt);
        });
        const hasVal = Array.from(cmpSel.options || []).some((o) => o.value === state.compareMode);
        cmpSel.value = hasVal ? state.compareMode : "auto_7d";
      };

      const loadBundle = async (relPath) => {
        const loaded = await fetchBundleCached(relPath);
        activeBundle = loaded;
        state.activeTopic = null;
        state.boardPage = 1;
        state.explorerPage = 1;
        state.compareBundle = null;
        state.compareMeta = null;
        populateCompareMenu(activeBundle.run_id);
        populateFilterMenus(doc, activeBundle, state, rerender);
        renderBundle(doc, activeBundle, state);
        // Non-blocking background load of comparison bundle after first paint
        syncCompareBundle().then(() => {
          if (activeBundle === loaded) {
            rerender();
          }
        });
      };

      if (sel) {
        sel.addEventListener("change", async () => {
          const errBanner = doc.getElementById("error-banner");
          try {
            if (errBanner) errBanner.classList.add("hidden");
            await loadBundle(sel.value);
          } catch (err) {
            if (errBanner) {
              errBanner.textContent = `切换历史快照失败 (${err.message})，请刷新重试。`;
              errBanner.classList.remove("hidden");
            }
          }
        });
      }
      if (cmpSel) {
        cmpSel.addEventListener("change", async () => {
          state.compareMode = cmpSel.value || "auto_7d";
          savePrefs(state);
          await syncCompareBundle();
          rerender();
        });
      }

      const currentEntry = (manifest.releases || []).find((r) => r.run_id === manifest.current_run_id)
        || (manifest.releases || [])[0];
      if (!currentEntry) throw new Error("manifest contains no releases");
      await loadBundle(currentEntry.bundle_path);
    } catch (err) {
      const errBanner = doc.getElementById("error-banner");
      if (errBanner) {
        errBanner.textContent = `无法加载发布数据 (${err.message})。请先运行 tech-radar run 生成发布包。`;
        errBanner.classList.remove("hidden");
      }
    }
  }

  const exported = {
    bootDashboard,
    renderBundle,
    openEntityDrawer,
    safeExternalUrl,
    trimSentence,
    buildChannelBoards,
    matchesChannel,
    pickStructuredSummary,
    getPrimaryTitleInfo,
    populateFilterMenus,
    DEFAULT_CUSTOM_WEIGHTS,
    computeCustomScore,
    sortBoardEntries,
    paginateItems,
    pickCompareRelease,
    computeRankDiffMap
  };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = exported;
  }
  global.TechPulseApp = exported;

  if (!global.__TECH_RADAR_TEST__ && typeof global.document !== "undefined") {
    global.document.addEventListener("DOMContentLoaded", bootDashboard);
  }
})(typeof window !== "undefined" ? window : globalThis);
