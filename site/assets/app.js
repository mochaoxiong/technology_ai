(function (global) {
  "use strict";

  const TIER_LABELS = {
    deep_eval: "重点评估",
    track: "持续跟踪",
    watch: "早期观察",
    horizon: "远期风向"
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
    community: "社区热榜",
    x: "X"
  };

  const GROUP_ORDER = [
    ["ai_models", "AI 模型与智能体"],
    ["infra_data", "算力、数据与工程"],
    ["industry_physical", "产业与物理世界"]
  ];

  const BOOKMARKS_KEY = "techpulse_bookmarks_v1";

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
      } else {
        parts.push(`HN ${pts} pts`);
      }
    }
    if (Array.isArray(ent.community_evidence) && ent.community_evidence.length > 0) {
      const best = ent.community_evidence.reduce((a, b) => (b.points > a.points ? b : a));
      const lbl = best.platform === "lobsters" ? "Lobsters" : (best.platform === "reddit" ? "Reddit" : "HN");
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
    if (ent.llm && (ent.llm.zh_overview || ent.llm.zh_summary)) {
      const ov = (ent.llm.zh_overview || ent.llm.zh_summary || "").trim();
      const feats = Array.isArray(ent.llm.zh_features)
        ? ent.llm.zh_features.map((s) => String(s || "").trim()).filter(Boolean)
        : [];
      return {
        overview: ov,
        features: feats.slice(0, 3),
        takeaway: (ent.llm.manufacturing_takeaway || "").trim()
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
        takeaway: ""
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
        takeaway: ""
      };
    }
    return { overview: pickDescriptionText(ent), features: [], takeaway: "" };
  }

  function buildChannelBoards(bundle, activeChannel, optionsOrBool) {
    const opts = typeof optionsOrBool === "boolean"
      ? { mfgOnly: optionsOrBool }
      : (optionsOrBool || {});
    const mfgOnly = Boolean(opts.mfgOnly);
    const onlyResonance = Boolean(opts.onlyResonance);
    const onlyBookmarks = Boolean(opts.onlyBookmarks);
    const bookmarksSet = opts.bookmarksSet || null;
    const query = (opts.query || "").trim();

    const byId = new Map((bundle.entities || []).map((e) => [e.entity_id, e]));
    if (
      activeChannel === "all"
      && !mfgOnly
      && !onlyResonance
      && !onlyBookmarks
      && !query
      && bundle.boards
    ) {
      const out = {};
      ["latest", "rising", "hot", "future"].forEach((k) => {
        out[k] = (bundle.boards[k] || []).map((entry) => ({
          ...entry,
          entity: byId.get(entry.entity_id) || null
        })).filter((x) => x.entity);
      });
      return out;
    }

    const asOfMs = new Date(bundle.as_of_utc).getTime();
    const latestLowMs = asOfMs - 72 * 3600000;
    const latestHighMs = asOfMs + 3600000;
    const hotLowMs = asOfMs - 14 * 86400000;

    const pool = (bundle.entities || []).filter((e) => {
      if (!matchesChannel(e, activeChannel, bookmarksSet)) return false;
      if (mfgOnly && (e.manufacturing_score || 0) < 30) return false;
      if (onlyResonance && (e.resonance_count || 1) < 2) return false;
      if (onlyBookmarks && !(bookmarksSet && bookmarksSet.has(e.entity_id))) return false;
      if (query && !matchesSearchQuery(e, query)) return false;
      return true;
    });

    const latestEnts = pool
      .filter((e) => {
        if (!e.event_at_utc) return false;
        const ts = new Date(e.event_at_utc).getTime();
        return ts >= latestLowMs && ts <= latestHighMs;
      })
      .sort((a, b) => {
        const td = new Date(b.event_at_utc).getTime() - new Date(a.event_at_utc).getTime();
        return td !== 0 ? td : (b.hotness_score || 0) - (a.hotness_score || 0);
      })
      .slice(0, 30);

    const risingEnts = pool
      .filter((e) => e.velocity && (e.velocity.status === "measured_positive" || e.velocity.status === "source_period_positive") && e.velocity.velocity_score !== null)
      .sort((a, b) => {
        const vd = (b.velocity.velocity_score || 0) - (a.velocity.velocity_score || 0);
        return vd !== 0 ? vd : ((b.velocity.net_rate_per_day || 0) - (a.velocity.net_rate_per_day || 0));
      })
      .slice(0, 30);

    const hotEnts = pool
      .filter((e) => new Date(e.activity_at_utc).getTime() >= hotLowMs && (e.hotness_score || 0) > 0)
      .sort((a, b) => {
        const hd = (b.hotness_score || 0) - (a.hotness_score || 0);
        return hd !== 0 ? hd : (b.resonance_count || 1) - (a.resonance_count || 1);
      })
      .slice(0, 30);

    const futureEnts = pool
      .filter((e) => Array.isArray(e.frontier_reasons) && e.frontier_reasons.length > 0)
      .sort((a, b) => {
        const fd = (b.frontier_score || 0) - (a.frontier_score || 0);
        return fd !== 0 ? fd : (b.hotness_score || 0) - (a.hotness_score || 0);
      })
      .slice(0, 30);

    return {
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
      container.appendChild(createEl(doc, "span", "pill pill-accent", dm ? dm.display_name : dkey));
    });
  }

  function buildCopyMarkdown(ent, summary) {
    const title = (ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title;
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
    const drawer = doc.getElementById("detail-drawer");
    const backdrop = doc.getElementById("drawer-backdrop");
    const titleEl = doc.getElementById("drawer-title");
    const bodyEl = doc.getElementById("drawer-body");
    if (!drawer || !bodyEl || !titleEl) return;

    titleEl.textContent = (ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title;
    bodyEl.replaceChildren();

    const summary = pickStructuredSummary(ent);
    const actionsRow = createEl(doc, "div", "drawer-actions");
    const safeUrl = safeExternalUrl(ent.url);
    if (safeUrl) {
      const visit = createEl(doc, "a", "btn-primary", "访问原文 ↗");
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
    descSec.appendChild(createEl(doc, "h4", "", "核心定位"));
    descSec.appendChild(createEl(doc, "div", "drawer-lead-card", summary.overview));
    if (summary.features.length > 0) {
      const fh = createEl(doc, "h4", "", "核心特点与亮点");
      fh.style.marginTop = "12px";
      descSec.appendChild(fh);
      const fUl = createEl(doc, "ul", "drawer-features");
      summary.features.forEach((ft) => {
        fUl.appendChild(createEl(doc, "li", "", ft));
      });
      descSec.appendChild(fUl);
    }
    if (summary.takeaway) {
      const callout = createEl(doc, "div", "mfg-inline-callout");
      callout.style.marginTop = "10px";
      callout.textContent = `工程与产线评估：${summary.takeaway}`;
      descSec.appendChild(callout);
    }
    bodyEl.appendChild(descSec);

    const velSec = createEl(doc, "div", "drawer-section");
    velSec.appendChild(createEl(doc, "h4", "", "指标与溯源审计"));
    const grid = createEl(doc, "div", "drawer-meta-grid");
    const statItems = [
      ["热度 / 优先级", `${ent.hotness_score} / ${TIER_LABELS[ent.signal_tier] || ent.signal_tier}`],
      ["增速实测", ent.velocity ? ent.velocity.display_label : "unknown"],
      ["主力语言 / 协议", `${ent.language || "--"} · ${ent.license_name || "--"}`],
      ["首次发布 (UTC)", ent.published_at_utc ? formatUtcShort(ent.published_at_utc) : "未提供（非最新发布）"]
    ];
    statItems.forEach(([k, v]) => {
      const box = createEl(doc, "div", "drawer-stat-box");
      box.appendChild(createEl(doc, "span", "drawer-stat-label", k));
      box.appendChild(createEl(doc, "span", "drawer-stat-val", v));
      grid.appendChild(box);
    });
    velSec.appendChild(grid);
    bodyEl.appendChild(velSec);

    const domSec = createEl(doc, "div", "drawer-section");
    domSec.appendChild(createEl(doc, "h4", "", "九大技术支柱匹配度"));
    const sortedDomains = (bundle.domains || []).slice().sort((a, b) => {
      const sa = (ent.domain_scores && ent.domain_scores[a.key]) || 0;
      const sb = (ent.domain_scores && ent.domain_scores[b.key]) || 0;
      return sb !== sa ? sb - sa : a.sector_index - b.sector_index;
    });
    sortedDomains.forEach((d) => {
      const score = (ent.domain_scores && ent.domain_scores[d.key]) || 0;
      const row = createEl(doc, "div", `domain-bar-row${score === 0 ? " is-zero" : ""}`);
      row.appendChild(createEl(doc, "span", "", d.display_name));
      const track = createEl(doc, "div", "domain-bar-track");
      const fill = createEl(doc, "div", "domain-bar-fill");
      fill.style.width = `${Math.min(100, Math.max(0, score))}%`;
      track.appendChild(fill);
      row.appendChild(track);
      row.appendChild(createEl(doc, "span", "", String(score)));
      domSec.appendChild(row);
    });
    bodyEl.appendChild(domSec);

    if (ent.relations && ent.relations.length > 0) {
      const relSec = createEl(doc, "div", "drawer-section");
      relSec.appendChild(createEl(doc, "h4", "", "关联实体"));
      ent.relations.forEach((rel) => {
        relSec.appendChild(createEl(doc, "div", "", `${rel.relation} -> ${rel.target_entity_id}`));
      });
      bodyEl.appendChild(relSec);
    }

    if (ent.community_evidence && ent.community_evidence.length > 0) {
      const evSec = createEl(doc, "div", "drawer-section");
      evSec.appendChild(createEl(doc, "h4", "", "外部社区讨论证据"));
      ent.community_evidence.forEach((ev) => {
        const line = createEl(doc, "div");
        line.appendChild(createSafeLinkOrSpan(doc, `[${ev.platform}] ${ev.title} (${ev.points} pts)`, ev.discussion_url, "signal-title"));
        evSec.appendChild(line);
      });
      bodyEl.appendChild(evSec);
    }

    drawer.classList.remove("hidden");
    if (backdrop) backdrop.classList.remove("hidden");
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

  function renderBundle(doc, bundle, state) {
    const currentState = state || {};
    const activeChannel = currentState.activeChannel || currentState.boardDomain || "all";
    const boardsMfgOnly = Boolean(currentState.boardsMfgOnly);
    const onlyResonance = Boolean(currentState.onlyResonance);
    const onlyBookmarks = Boolean(currentState.onlyBookmarks);
    const bookmarksSet = currentState.bookmarksSet || null;
    const quickSearch = (currentState.quickSearch || "").trim();
    const boardView = currentState.boardView || "rising";
    const domainMetaMap = new Map((bundle.domains || []).map((d) => [d.key, d]));

    const openDrawer = (ent) => {
      if (currentState.onSelectEntity) {
        currentState.onSelectEntity(ent);
        return;
      }
      openEntityDrawer(doc, bundle, ent, {
        bookmarksSet,
        onToggleBookmark: currentState.onToggleBookmark
      });
    };

    const dateBadge = doc.getElementById("badge-report-date");
    if (dateBadge) dateBadge.textContent = `${bundle.report_date}`;

    const freshBadge = doc.getElementById("badge-freshness");
    if (freshBadge) {
      const ageH = Math.max(0, (Date.now() - new Date(bundle.as_of_utc).getTime()) / 3600000);
      freshBadge.textContent = ageH > 36 ? `滞后 ${Math.floor(ageH)}h` : `${Math.floor(ageH)}h前更新`;
      freshBadge.className = ageH > 36 ? "meta-badge pill-warn" : "meta-badge pill-ok";
    }

    const statusBadge = doc.getElementById("badge-publish-status");
    if (statusBadge) {
      statusBadge.textContent = bundle.publish_status === "ok" ? "采集正常" : `状态: ${bundle.publish_status}`;
      statusBadge.className = bundle.publish_status === "ok"
        ? "meta-badge pill-ok"
        : (bundle.publish_status === "degraded" ? "meta-badge pill-warn" : "meta-badge pill-danger");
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
    if (bundle.executive_brief) {
      if (briefTag) briefTag.textContent = bundle.executive_brief.generated_by;
      if (briefHeadline) briefHeadline.textContent = bundle.executive_brief.headline;
      if (briefList) {
        briefList.replaceChildren();
        (bundle.executive_brief.highlights || []).forEach((h) => {
          briefList.appendChild(createEl(doc, "li", "", h));
        });
      }
      if (briefMfg) briefMfg.textContent = bundle.executive_brief.manufacturing_focus;
    }

    const channelBoards = buildChannelBoards(bundle, activeChannel, {
      mfgOnly: boardsMfgOnly,
      onlyResonance,
      onlyBookmarks,
      bookmarksSet,
      query: quickSearch
    });
    const activeDom = domainMetaMap.get(activeChannel);

    const chDescEl = doc.getElementById("active-channel-desc");
    if (chDescEl) {
      if (activeChannel === "__bookmarks__") {
        chDescEl.textContent = "已收藏的技术项目、论文与社区讨论（本地浏览器持久化保存）。";
      } else if (activeChannel === "all") {
        chDescEl.textContent = "全网大盘不限行业，聚焦增长最快、最火、最新发布与未来前沿；左侧栏可切换 3 层 × 9 大技术支柱。";
      } else {
        chDescEl.textContent = activeDom && activeDom.description ? `${activeDom.display_name}：${activeDom.description}` : "";
      }
    }

    const chSumEl = doc.getElementById("boards-channel-summary");
    if (chSumEl) {
      const lbl = activeChannel === "__bookmarks__"
        ? "我的收藏"
        : (activeDom ? activeDom.display_name : "全网大盘");
      const matchCount = (bundle.entities || []).filter((e) => matchesChannel(e, activeChannel, bookmarksSet)).length;
      chSumEl.textContent = `${lbl} · ${matchCount} 条信号`;
    }

    const kpiGrid = doc.getElementById("kpi-grid");
    if (kpiGrid) {
      kpiGrid.replaceChildren();
      const stats = bundle.stats || {};
      const chPool = (bundle.entities || []).filter((e) => matchesChannel(e, activeChannel, bookmarksSet));
      const kpis = activeChannel === "all"
        ? [
            ["公开信号", String(stats.total_entities || 0)],
            ["制造聚焦", String(stats.manufacturing_relevant_count || 0)],
            ["增长最快", String(stats.rising_count || 0)],
            ["最新 / 前沿", `${stats.latest_count || 0} / ${stats.future_count || 0}`]
          ]
        : [
            ["频道命中", String(chPool.length)],
            ["多源共振", String(chPool.filter((e) => (e.resonance_count || 1) >= 2).length)],
            ["增长最快", String(channelBoards.rising.length)],
            ["最新 / 前沿", `${channelBoards.latest.length} / ${channelBoards.future.length}`]
          ];
      kpis.forEach(([label, val]) => {
        const chip = createEl(doc, "div", "kpi-chip");
        chip.appendChild(createEl(doc, "span", "kpi-chip-label", label));
        chip.appendChild(createEl(doc, "span", "kpi-chip-val", val));
        kpiGrid.appendChild(chip);
      });
    }

    if (typeof doc.querySelectorAll === "function") {
      applyBoardViewMode(doc, boardView);
    }

    ["latest", "rising", "hot", "future"].forEach((bkey) => {
      const listEl = doc.getElementById(`list-${bkey}`);
      if (!listEl) return;
      listEl.replaceChildren();
      const entries = channelBoards[bkey] || [];
      if (entries.length === 0) {
        listEl.appendChild(createEl(doc, "li", "signal-overview", "当前视角或筛选条件下暂无匹配条目。"));
        return;
      }
      entries.slice(0, 15).forEach((entry) => {
        const ent = entry.entity;
        if (!ent) return;
        const li = createEl(doc, "li", `signal-item${entry.rank <= 3 ? " is-top3" : ""}`);
        li.appendChild(createEl(doc, "div", "signal-rank-col", String(entry.rank).padStart(2, "0")));

        const bodyCol = createEl(doc, "div", "signal-content-col");
        const top = createEl(doc, "div", "signal-top");
        const titleText = (ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title;
        top.appendChild(createSafeLinkOrSpan(doc, titleText, ent.url, "signal-title"));

        const rightMetrics = createEl(doc, "div", "signal-metrics-right");
        if (entry.basis_badge) {
          const isGrowth = bkey === "rising" || entry.basis_badge.includes("/天");
          rightMetrics.appendChild(
            createEl(doc, "span", `metric-chip ${isGrowth ? "metric-chip-growth" : "metric-chip-muted"}`, entry.basis_badge)
          );
        }
        if (entry.metric_summary && !entry.metric_summary.startsWith("频道匹配")) {
          rightMetrics.appendChild(createEl(doc, "span", "metric-chip metric-chip-muted", entry.metric_summary));
        }
        if (bookmarksSet) {
          const isSaved = bookmarksSet.has(ent.entity_id);
          const bmBtn = createEl(doc, "button", `signal-bookmark-btn${isSaved ? " is-saved" : ""}`, isSaved ? "★" : "☆");
          bmBtn.type = "button";
          bmBtn.setAttribute("aria-label", isSaved ? "取消收藏" : "收藏信号");
          bmBtn.setAttribute("title", isSaved ? "取消收藏" : "收藏信号");
          bmBtn.addEventListener("click", (ev) => {
            ev.stopPropagation();
            if (currentState.onToggleBookmark) currentState.onToggleBookmark(ent.entity_id);
          });
          rightMetrics.appendChild(bmBtn);
        }
        top.appendChild(rightMetrics);
        bodyCol.appendChild(top);

        const summary = pickStructuredSummary(ent);
        bodyCol.appendChild(createEl(doc, "p", "signal-overview", summary.overview));

        if (summary.features.length > 0) {
          const featUl = createEl(doc, "ul", "signal-features");
          summary.features.slice(0, 3).forEach((ft) => {
            featUl.appendChild(createEl(doc, "li", "", ft));
          });
          bodyCol.appendChild(featUl);
        }

        if (summary.takeaway) {
          bodyCol.appendChild(createEl(doc, "p", "signal-takeaway", `工程评估：${summary.takeaway}`));
        }

        const metaLine = createEl(doc, "div", "signal-meta-line");
        const metaLeft = createEl(doc, "div", "signal-meta-left");
        const platLabel = (ent.platforms || []).map((p) => PLATFORM_NAMES[p] || p).join(" + ");
        const metaBits = [];
        if (platLabel) metaBits.push(platLabel);
        if (ent.language) metaBits.push(ent.language);
        metaBits.push(TIER_LABELS[ent.signal_tier] || ent.signal_tier);
        metaLeft.appendChild(createEl(doc, "span", "", metaBits.join(" · ")));

        (ent.matched_domains || []).slice(0, 2).forEach((dkey) => {
          const dm = domainMetaMap.get(dkey);
          const tagBtn = createEl(doc, "button", "meta-tag-btn", dm ? dm.display_name : dkey);
          tagBtn.type = "button";
          tagBtn.addEventListener("click", (ev) => {
            ev.stopPropagation();
            if (currentState.onSelectChannel) currentState.onSelectChannel(dkey);
          });
          metaLeft.appendChild(tagBtn);
        });
        if ((ent.manufacturing_score || 0) >= 30) {
          metaLeft.appendChild(createEl(doc, "span", "meta-mfg-badge", `· 制造相关 ${ent.manufacturing_score}`));
        }

        metaLine.appendChild(metaLeft);
        metaLine.appendChild(createEl(doc, "span", "signal-detail-cue", "详情 →"));
        bodyCol.appendChild(metaLine);

        li.appendChild(bodyCol);
        li.addEventListener("click", () => openDrawer(ent));
        listEl.appendChild(li);
      });
    });

    if (global.TechRadarSVG && typeof global.TechRadarSVG.renderTechRadar === "function") {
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

    renderExplorerTable(doc, bundle, openDrawer, bookmarksSet);

    const healthBody = doc.getElementById("health-tbody");
    if (healthBody) {
      healthBody.replaceChildren();
      (bundle.source_runs || []).forEach((sr) => {
        const tr = createEl(doc, "tr");
        tr.appendChild(createEl(doc, "td", "", sr.source_name));
        tr.appendChild(createEl(doc, "td", "", sr.platform));
        const stTd = createEl(doc, "td");
        const stCls = sr.status === "ok" ? "pill-ok" : (sr.status === "disabled" ? "pill-neutral" : (sr.status === "partial" ? "pill-warn" : "pill-danger"));
        stTd.appendChild(createEl(doc, "span", `pill ${stCls}`, sr.status));
        tr.appendChild(stTd);
        tr.appendChild(createEl(doc, "td", "", String(sr.fetched_count)));
        tr.appendChild(createEl(doc, "td", "", String(sr.duration_ms)));
        tr.appendChild(createEl(doc, "td", "", sr.message || "--"));
        healthBody.appendChild(tr);
      });
      if (bundle.llm_telemetry) {
        const lt = bundle.llm_telemetry;
        const tr = createEl(doc, "tr");
        tr.appendChild(createEl(doc, "td", "", "content_and_llm"));
        tr.appendChild(createEl(doc, "td", "", lt.provider || "builtin"));
        const stTd = createEl(doc, "td");
        const stCls = lt.status === "ok" ? "pill-ok" : (lt.status === "disabled" ? "pill-neutral" : (lt.status === "partial" ? "pill-warn" : "pill-danger"));
        stTd.appendChild(createEl(doc, "span", `pill ${stCls}`, lt.status));
        tr.appendChild(stTd);
        tr.appendChild(createEl(doc, "td", "", `${lt.enriched_count || 0} / 译${lt.translated_count || 0}`));
        tr.appendChild(createEl(doc, "td", "", `正文${lt.deep_context_fetched || 0}`));
        tr.appendChild(createEl(doc, "td", "", lt.message || "--"));
        healthBody.appendChild(tr);
      }
    }
  }

  function renderExplorerTable(doc, bundle, openDrawer, bookmarksSet) {
    const tbody = doc.getElementById("explorer-tbody");
    if (!tbody) return;
    const q = ((doc.getElementById("search-input") && doc.getElementById("search-input").value) || "").trim().toLowerCase();
    const domVal = (doc.getElementById("filter-domain") && doc.getElementById("filter-domain").value) || "all";
    const tierVal = (doc.getElementById("filter-tier") && doc.getElementById("filter-tier").value) || "all";
    const platVal = (doc.getElementById("filter-platform") && doc.getElementById("filter-platform").value) || "all";
    const mfgOnly = Boolean(doc.getElementById("filter-mfg-only") && doc.getElementById("filter-mfg-only").checked);

    const domainMetaMap = new Map((bundle.domains || []).map((d) => [d.key, d]));
    const rows = (bundle.entities || []).filter((ent) => {
      if (domVal !== "all" && !matchesChannel(ent, domVal, bookmarksSet)) return false;
      if (tierVal !== "all" && ent.signal_tier !== tierVal) return false;
      if (platVal !== "all" && !(ent.platforms || []).includes(platVal)) return false;
      if (mfgOnly && (ent.manufacturing_score || 0) < 30) return false;
      if (q && !matchesSearchQuery(ent, q)) return false;
      return true;
    }).slice().sort((a, b) => (b.hotness_score + (b.resonance_count || 1) * 5) - (a.hotness_score + (a.resonance_count || 1) * 5));

    tbody.replaceChildren();
    rows.slice(0, 120).forEach((ent) => {
      const tr = createEl(doc, "tr");
      const titleTd = createEl(doc, "td");
      titleTd.appendChild(createSafeLinkOrSpan(doc, (ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title, ent.url, "signal-title"));
      const subDesc = trimSentence(pickStructuredSummary(ent).overview, 110);
      if (subDesc) {
        titleTd.appendChild(createEl(doc, "div", "explorer-sub-desc", subDesc));
      }
      tr.appendChild(titleTd);

      const chTd = createEl(doc, "td");
      const wrap = createEl(doc, "div", "signal-meta-left");
      appendChannelTagPills(doc, wrap, ent, domainMetaMap, 3);
      if ((ent.manufacturing_score || 0) >= 30) {
        wrap.appendChild(createEl(doc, "span", "pill pill-ok", `制造 ${ent.manufacturing_score}`));
      }
      chTd.appendChild(wrap);
      tr.appendChild(chTd);

      tr.appendChild(createEl(doc, "td", "", TIER_LABELS[ent.signal_tier] || ent.signal_tier));
      tr.appendChild(createEl(doc, "td", "", String(ent.hotness_score)));
      tr.appendChild(createEl(doc, "td", "", ent.velocity ? ent.velocity.display_label : "unknown"));
      tr.appendChild(createEl(doc, "td", "", `${(ent.platforms || []).join(", ")} (×${ent.resonance_count})`));
      tr.addEventListener("click", () => openDrawer && openDrawer(ent));
      tbody.appendChild(tr);
    });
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
        const opt = createEl(doc, "option", "", p);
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
        btn.appendChild(createEl(doc, "span", "channel-count", String(count)));
        btn.addEventListener("click", () => {
          state.activeChannel = key;
          const explorerSel = doc.getElementById("filter-domain");
          if (explorerSel) explorerSel.value = key;
          populateFilterMenus(doc, bundle, state, onRerender);
          onRerender();
        });
        return btn;
      };

      const quickGroup = createEl(doc, "div", "sidebar-group");
      quickGroup.appendChild(createEl(doc, "div", "sidebar-group-title", "全局视图"));
      quickGroup.appendChild(mkChip("all", "全网大盘", totalCnt));
      quickGroup.appendChild(mkChip("__bookmarks__", "★ 我的收藏", bmCount));
      chBar.appendChild(quickGroup);

      const domains = (bundle.domains || []).slice().sort((a, b) => a.sector_index - b.sector_index);
      const hasGroups = domains.some((d) => Boolean(d.group));
      if (hasGroups) {
        const usedKeys = new Set();
        GROUP_ORDER.forEach(([gKey, defaultLabel]) => {
          const items = domains.filter((d) => d.group === gKey);
          if (items.length === 0) return;
          const grpEl = createEl(doc, "div", "sidebar-group");
          grpEl.appendChild(createEl(doc, "div", "sidebar-group-title", items[0].group_label || defaultLabel));
          items.forEach((d) => {
            usedKeys.add(d.key);
            const cnt = (bundle.entities || []).filter((e) => matchesChannel(e, d.key)).length;
            grpEl.appendChild(mkChip(d.key, d.display_name, cnt));
          });
          chBar.appendChild(grpEl);
        });
        const leftovers = domains.filter((d) => !usedKeys.has(d.key));
        if (leftovers.length > 0) {
          const extraGrp = createEl(doc, "div", "sidebar-group");
          extraGrp.appendChild(createEl(doc, "div", "sidebar-group-title", "技术支柱"));
          leftovers.forEach((d) => {
            const cnt = (bundle.entities || []).filter((e) => matchesChannel(e, d.key)).length;
            extraGrp.appendChild(mkChip(d.key, d.display_name, cnt));
          });
          chBar.appendChild(extraGrp);
        }
      } else {
        const legacyGrp = createEl(doc, "div", "sidebar-group");
        legacyGrp.appendChild(createEl(doc, "div", "sidebar-group-title", "技术支柱"));
        domains.forEach((d) => {
          const cnt = (bundle.entities || []).filter((e) => matchesChannel(e, d.key)).length;
          legacyGrp.appendChild(mkChip(d.key, d.display_name, cnt));
        });
        chBar.appendChild(legacyGrp);
      }
    }
  }

  async function bootDashboard() {
    const doc = global.document;
    if (!doc) return;
    let activeBundle = null;

    const state = {
      activeChannel: "all",
      boardsMfgOnly: false,
      onlyResonance: false,
      onlyBookmarks: false,
      boardView: "rising",
      quickSearch: "",
      bookmarksSet: loadBookmarks(),
      onSelectChannel: null,
      onToggleBookmark: null
    };

    const rerender = () => {
      if (activeBundle) renderBundle(doc, activeBundle, state);
    };

    state.onSelectChannel = (key) => {
      state.activeChannel = key;
      const explorerSel = doc.getElementById("filter-domain");
      if (explorerSel) explorerSel.value = key;
      if (activeBundle) {
        populateFilterMenus(doc, activeBundle, state, rerender);
        renderBundle(doc, activeBundle, state);
      }
    };

    state.onToggleBookmark = (eid) => {
      if (state.bookmarksSet.has(eid)) state.bookmarksSet.delete(eid);
      else state.bookmarksSet.add(eid);
      saveBookmarks(state.bookmarksSet);
      if (activeBundle) {
        populateFilterMenus(doc, activeBundle, state, rerender);
        renderBundle(doc, activeBundle, state);
      }
    };

    doc.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.getAttribute("data-tab");
        doc.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
        doc.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
        btn.classList.add("active");
        const panel = doc.getElementById(`tab-${target}`);
        if (panel) panel.classList.add("active");
      });
    });

    const themeBtn = doc.getElementById("btn-theme");
    if (themeBtn) {
      const syncThemeLabel = () => {
        const cur = doc.documentElement.getAttribute("data-theme") || "light";
        themeBtn.textContent = cur === "dark" ? "浅色模式" : "深色模式";
      };
      syncThemeLabel();
      themeBtn.addEventListener("click", () => {
        const html = doc.documentElement;
        html.setAttribute("data-theme", html.getAttribute("data-theme") === "dark" ? "light" : "dark");
        syncThemeLabel();
      });
    }

    doc.querySelectorAll("#board-view-switcher .seg-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.boardView = btn.getAttribute("data-board-view") || "rising";
        applyBoardViewMode(doc, state.boardView);
      });
    });

    const closeDrawer = () => {
      const d = doc.getElementById("detail-drawer");
      const b = doc.getElementById("drawer-backdrop");
      if (d) d.classList.add("hidden");
      if (b) b.classList.add("hidden");
    };
    const closeBtn = doc.getElementById("drawer-close");
    const backdrop = doc.getElementById("drawer-backdrop");
    if (closeBtn) closeBtn.addEventListener("click", closeDrawer);
    if (backdrop) backdrop.addEventListener("click", closeDrawer);

    doc.addEventListener("keydown", (ev) => {
      if (ev.key === "Escape") {
        closeDrawer();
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

    const mfgToggle = doc.getElementById("toggle-boards-mfg");
    if (mfgToggle) {
      mfgToggle.addEventListener("change", () => {
        state.boardsMfgOnly = Boolean(mfgToggle.checked);
        rerender();
      });
    }
    const resToggle = doc.getElementById("toggle-boards-resonance");
    if (resToggle) {
      resToggle.addEventListener("change", () => {
        state.onlyResonance = Boolean(resToggle.checked);
        rerender();
      });
    }
    const bmToggle = doc.getElementById("toggle-boards-bookmarks");
    if (bmToggle) {
      bmToggle.addEventListener("change", () => {
        state.onlyBookmarks = Boolean(bmToggle.checked);
        rerender();
      });
    }

    const globalSearch = doc.getElementById("global-search-input");
    const explorerSearch = doc.getElementById("search-input");
    if (globalSearch) {
      globalSearch.addEventListener("input", () => {
        state.quickSearch = globalSearch.value || "";
        if (explorerSearch) explorerSearch.value = state.quickSearch;
        rerender();
      });
    }

    ["search-input", "filter-domain", "filter-tier", "filter-platform", "filter-mfg-only"].forEach((id) => {
      const el = doc.getElementById(id);
      if (el) {
        el.addEventListener(id === "search-input" ? "input" : "change", () => {
          if (id === "search-input" && globalSearch) {
            state.quickSearch = el.value || "";
            globalSearch.value = state.quickSearch;
          }
          if (activeBundle) {
            renderExplorerTable(
              doc,
              activeBundle,
              (ent) => openEntityDrawer(doc, activeBundle, ent, {
                bookmarksSet: state.bookmarksSet,
                onToggleBookmark: state.onToggleBookmark
              }),
              state.bookmarksSet
            );
          }
        });
      }
    });

    try {
      const mResp = await fetch("./data/manifest.json", { cache: "no-store" });
      if (!mResp.ok) throw new Error(`manifest HTTP ${mResp.status}`);
      const manifest = await mResp.json();

      const sel = doc.getElementById("select-release");
      if (sel) {
        sel.replaceChildren();
        (manifest.releases || []).forEach((r) => {
          const opt = createEl(doc, "option", "", `${r.report_date} (${r.run_id})`);
          opt.setAttribute("value", r.bundle_path);
          if (r.run_id === manifest.current_run_id) opt.selected = true;
          sel.appendChild(opt);
        });
        sel.addEventListener("change", async () => {
          await loadBundle(sel.value);
        });
      }

      const loadBundle = async (relPath) => {
        const cleanRel = relPath.replace(/^\/+/, "");
        const bResp = await fetch(`./${cleanRel}`, { cache: "no-store" });
        if (!bResp.ok) throw new Error(`bundle HTTP ${bResp.status}`);
        activeBundle = await bResp.json();
        populateFilterMenus(doc, activeBundle, state, rerender);
        renderBundle(doc, activeBundle, state);
      };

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
    populateFilterMenus
  };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = exported;
  }
  global.TechPulseApp = exported;

  if (!global.__TECH_RADAR_TEST__ && typeof global.document !== "undefined") {
    global.document.addEventListener("DOMContentLoaded", bootDashboard);
  }
})(typeof window !== "undefined" ? window : globalThis);
