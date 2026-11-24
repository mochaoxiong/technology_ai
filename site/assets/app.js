(function (global) {
  "use strict";

  const TIER_LABELS = {
    deep_eval: "重点评估",
    track: "持续跟踪",
    watch: "早期观察",
    horizon: "远期风向"
  };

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
    return (sp >= Math.floor(maxChars / 2) ? win.slice(0, sp) : win).trim() + "...";
  }

  function formatShanghaiTime(isoStr) {
    if (!isoStr) return "--";
    try {
      const d = new Date(isoStr);
      return d.toLocaleString("zh-CN", { timeZone: "Asia/Shanghai", hour12: false });
    } catch (_e) {
      return isoStr;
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

  function openEntityDrawer(doc, bundle, ent) {
    const domainNameMap = new Map((bundle.domains || []).map((d) => [d.key, d.display_name]));
    const drawer = doc.getElementById("detail-drawer");
    const backdrop = doc.getElementById("drawer-backdrop");
    const titleEl = doc.getElementById("drawer-title");
    const bodyEl = doc.getElementById("drawer-body");
    if (!drawer || !bodyEl || !titleEl) return;

    titleEl.textContent = (ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title;
    bodyEl.replaceChildren();

    const linkRow = createEl(doc, "div");
    linkRow.appendChild(createSafeLinkOrSpan(doc, ent.url || ent.entity_id, ent.url, "signal-title"));
    bodyEl.appendChild(linkRow);

    const pills = createEl(doc, "div", "signal-meta");
    pills.appendChild(createEl(doc, "span", "pill pill-accent", domainNameMap.get(ent.primary_domain) || ent.primary_domain));
    pills.appendChild(createEl(doc, "span", "pill pill-neutral", TIER_LABELS[ent.signal_tier] || ent.signal_tier));
    pills.appendChild(createEl(doc, "span", "pill pill-ok", `制造度 ${ent.manufacturing_score}`));
    if (ent.resonance_count > 1) {
      pills.appendChild(createEl(doc, "span", "pill pill-warn", `多源共振 ×${ent.resonance_count}`));
    }
    bodyEl.appendChild(pills);

    const descSec = createEl(doc, "div", "drawer-section");
    descSec.appendChild(createEl(doc, "h4", "", "核心与特点 / 产线视角"));
    const drawerSummary = (ent.llm && ent.llm.zh_summary)
      || ent.zh_excerpt
      || ent.core_excerpt
      || ent.description
      || "暂无详细描述";
    descSec.appendChild(createEl(doc, "p", "", drawerSummary));
    if (ent.llm && ent.llm.manufacturing_takeaway) {
      descSec.appendChild(createEl(doc, "div", "mfg-callout", `产线评估：${ent.llm.manufacturing_takeaway}`));
    }
    bodyEl.appendChild(descSec);

    const velSec = createEl(doc, "div", "drawer-section");
    velSec.appendChild(createEl(doc, "h4", "", "热度与增速审计"));
    const velText = ent.velocity
      ? `状态: ${ent.velocity.status} | 依据: ${ent.velocity.basis} | ${ent.velocity.display_label}`
      : "unknown";
    velSec.appendChild(createEl(doc, "div", "", velText));
    velSec.appendChild(createEl(doc, "div", "", `发布时间 (UTC): ${ent.published_at_utc || "未提供"} | 实体ID: ${ent.entity_id}`));
    bodyEl.appendChild(velSec);

    const domSec = createEl(doc, "div", "drawer-section");
    domSec.appendChild(createEl(doc, "h4", "", "五大领域匹配分"));
    (bundle.domains || []).forEach((d) => {
      const score = (ent.domain_scores && ent.domain_scores[d.key]) || 0;
      const row = createEl(doc, "div", "domain-bar-row");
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

  function renderBundle(doc, bundle, state) {
    const currentState = state || {
      boardDomain: "all",
      boardsMfgOnly: false,
      onSelectEntity: null
    };
    const byId = new Map((bundle.entities || []).map((e) => [e.entity_id, e]));
    const domainNameMap = new Map((bundle.domains || []).map((d) => [d.key, d.display_name]));

    const openDrawer = (ent) => {
      if (currentState.onSelectEntity) {
        currentState.onSelectEntity(ent);
        return;
      }
      openEntityDrawer(doc, bundle, ent);
    };

    // Header badges
    const dateBadge = doc.getElementById("badge-report-date");
    if (dateBadge) dateBadge.textContent = `日报 ${bundle.report_date}`;

    const freshBadge = doc.getElementById("badge-freshness");
    if (freshBadge) {
      const ageH = Math.max(0, (Date.now() - new Date(bundle.as_of_utc).getTime()) / 3600000);
      freshBadge.textContent = ageH > 36 ? `数据滞后 ${Math.floor(ageH)}h` : `新鲜度 ${Math.floor(ageH)}h`;
      freshBadge.className = ageH > 36 ? "pill pill-warn" : "pill pill-ok";
    }

    const statusBadge = doc.getElementById("badge-publish-status");
    if (statusBadge) {
      statusBadge.textContent = `发布状态: ${bundle.publish_status}`;
      statusBadge.className = bundle.publish_status === "ok"
        ? "pill pill-ok"
        : (bundle.publish_status === "degraded" ? "pill pill-warn" : "pill pill-danger");
    }

    const degBanner = doc.getElementById("degraded-banner");
    if (degBanner) {
      if (bundle.publish_status === "degraded") {
        degBanner.textContent = `降级运行提示：${bundle.publish_reason}。请前往“数据源健康度”检查异常采集源。`;
        degBanner.classList.remove("hidden");
      } else {
        degBanner.classList.add("hidden");
      }
    }

    // Executive Brief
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
      if (briefMfg) briefMfg.textContent = `制造业与产线聚焦：${bundle.executive_brief.manufacturing_focus}`;
    }

    // KPI Grid
    const kpiGrid = doc.getElementById("kpi-grid");
    if (kpiGrid) {
      kpiGrid.replaceChildren();
      const stats = bundle.stats || {};
      const kpis = [
        ["公开信号总量", String(stats.total_entities || 0), `基准时间 ${formatShanghaiTime(bundle.as_of_utc)}`],
        ["制造与视觉聚焦", String(stats.manufacturing_relevant_count || 0), "制造相关度 ≥ 30 分"],
        ["增长最快 (Rising)", String(stats.rising_count || 0), "实测净增速 / 有界增量"],
        ["最新 & 前沿", `${stats.latest_count || 0} / ${stats.future_count || 0}`, "72h新发布 / 前沿研究与新仓"]
      ];
      kpis.forEach(([label, val, sub]) => {
        const box = createEl(doc, "div", "kpi-card");
        box.appendChild(createEl(doc, "div", "kpi-label", label));
        box.appendChild(createEl(doc, "div", "kpi-val", val));
        box.appendChild(createEl(doc, "div", "kpi-sub", sub));
        kpiGrid.appendChild(box);
      });
    }

    // Render 4 Boards
    ["latest", "rising", "hot", "future"].forEach((bkey) => {
      const listEl = doc.getElementById(`list-${bkey}`);
      if (!listEl) return;
      listEl.replaceChildren();
      const entries = (bundle.boards && bundle.boards[bkey]) || [];
      const filtered = entries.filter((entry) => {
        const ent = byId.get(entry.entity_id);
        if (!ent) return false;
        if (currentState.boardDomain !== "all" && ent.primary_domain !== currentState.boardDomain) return false;
        if (currentState.boardsMfgOnly && ent.manufacturing_score < 30) return false;
        return true;
      });
      if (filtered.length === 0) {
        listEl.appendChild(createEl(doc, "li", "signal-desc", "当前筛选条件下暂无条目。"));
        return;
      }
      filtered.slice(0, 15).forEach((entry) => {
        const ent = byId.get(entry.entity_id);
        const li = createEl(doc, "li", "signal-item");
        const top = createEl(doc, "div", "signal-top");
        const titleWrap = createEl(doc, "div");
        titleWrap.appendChild(createEl(doc, "span", "signal-rank", `#${entry.rank}`));
        const titleText = (ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title;
        titleWrap.appendChild(createSafeLinkOrSpan(doc, titleText, ent.url, "signal-title"));
        top.appendChild(titleWrap);
        top.appendChild(createEl(doc, "span", "pill pill-subtle", TIER_LABELS[ent.signal_tier] || ent.signal_tier));
        li.appendChild(top);

        const descText = (ent.llm && ent.llm.zh_summary)
          || ent.zh_excerpt
          || ent.core_excerpt
          || trimSentence(ent.description, 320);
        if (descText) {
          li.appendChild(createEl(doc, "p", "signal-desc", descText));
        }
        if (ent.llm && ent.llm.manufacturing_takeaway) {
          li.appendChild(createEl(doc, "p", "signal-takeaway", `产线视角：${ent.llm.manufacturing_takeaway}`));
        }

        const meta = createEl(doc, "div", "signal-meta");
        meta.appendChild(createEl(doc, "span", "pill pill-accent", domainNameMap.get(ent.primary_domain) || ent.primary_domain));
        meta.appendChild(createEl(doc, "span", "pill pill-neutral", entry.basis_badge));
        meta.appendChild(createEl(doc, "span", "pill pill-subtle", entry.metric_summary));
        if (ent.manufacturing_score >= 30) {
          meta.appendChild(createEl(doc, "span", "pill pill-ok", `制造 ${ent.manufacturing_score}`));
        }
        li.appendChild(meta);
        li.addEventListener("click", () => openDrawer(ent));
        listEl.appendChild(li);
      });
    });

    // Render SVG Tech Radar
    if (global.TechRadarSVG && typeof global.TechRadarSVG.renderTechRadar === "function") {
      global.TechRadarSVG.renderTechRadar(
        doc.getElementById("tech-radar-svg"),
        bundle,
        openDrawer,
        doc.getElementById("radar-tooltip"),
        doc.getElementById("radar-side-summary")
      );
    }

    // Populate Explorer Table
    renderExplorerTable(doc, bundle, openDrawer);

    // Populate Source Health Table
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

  function renderExplorerTable(doc, bundle, openDrawer) {
    const tbody = doc.getElementById("explorer-tbody");
    if (!tbody) return;
    const q = ((doc.getElementById("search-input") && doc.getElementById("search-input").value) || "").trim().toLowerCase();
    const domVal = (doc.getElementById("filter-domain") && doc.getElementById("filter-domain").value) || "all";
    const tierVal = (doc.getElementById("filter-tier") && doc.getElementById("filter-tier").value) || "all";
    const platVal = (doc.getElementById("filter-platform") && doc.getElementById("filter-platform").value) || "all";
    const mfgOnly = Boolean(doc.getElementById("filter-mfg-only") && doc.getElementById("filter-mfg-only").checked);

    const domainNameMap = new Map((bundle.domains || []).map((d) => [d.key, d.display_name]));
    const rows = (bundle.entities || []).filter((ent) => {
      if (domVal !== "all" && ent.primary_domain !== domVal) return false;
      if (tierVal !== "all" && ent.signal_tier !== tierVal) return false;
      if (platVal !== "all" && !(ent.platforms || []).includes(platVal)) return false;
      if (mfgOnly && ent.manufacturing_score < 30) return false;
      if (q) {
        const hay = `${ent.title} ${ent.description} ${ent.core_excerpt || ""} ${ent.zh_excerpt || ""} ${(ent.tags || []).join(" ")} ${(ent.llm && ent.llm.zh_title) || ""}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    }).slice().sort((a, b) => (b.hotness_score + b.manufacturing_score * 0.5) - (a.hotness_score + a.manufacturing_score * 0.5));

    tbody.replaceChildren();
    rows.slice(0, 120).forEach((ent) => {
      const tr = createEl(doc, "tr");
      const titleTd = createEl(doc, "td");
      titleTd.appendChild(createSafeLinkOrSpan(doc, (ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title, ent.url, "signal-title"));
      tr.appendChild(titleTd);
      tr.appendChild(createEl(doc, "td", "", domainNameMap.get(ent.primary_domain) || ent.primary_domain));
      tr.appendChild(createEl(doc, "td", "", TIER_LABELS[ent.signal_tier] || ent.signal_tier));
      tr.appendChild(createEl(doc, "td", "", String(ent.manufacturing_score)));
      tr.appendChild(createEl(doc, "td", "", String(ent.hotness_score)));
      tr.appendChild(createEl(doc, "td", "", ent.velocity ? ent.velocity.display_label : "unknown"));
      tr.appendChild(createEl(doc, "td", "", `${(ent.platforms || []).join(", ")} (×${ent.resonance_count})`));
      tr.addEventListener("click", () => openDrawer && openDrawer(ent));
      tbody.appendChild(tr);
    });
  }

  function populateFilterMenus(doc, bundle, state, onRerender) {
    const domSelect = doc.getElementById("filter-domain");
    if (domSelect) {
      domSelect.replaceChildren();
      domSelect.appendChild(createEl(doc, "option", "", "全部领域 (5大扇区)")).setAttribute("value", "all");
      (bundle.domains || []).forEach((d) => {
        const opt = createEl(doc, "option", "", d.display_name);
        opt.setAttribute("value", d.key);
        domSelect.appendChild(opt);
      });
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

    const pills = doc.getElementById("board-domain-filters");
    if (pills) {
      pills.replaceChildren();
      const mkChip = (key, label) => {
        const b = createEl(doc, "button", `filter-chip${state.boardDomain === key ? " active" : ""}`, label);
        b.type = "button";
        b.addEventListener("click", () => {
          state.boardDomain = key;
          populateFilterMenus(doc, bundle, state, onRerender);
          onRerender();
        });
        return b;
      };
      pills.appendChild(mkChip("all", "全部领域"));
      (bundle.domains || []).forEach((d) => pills.appendChild(mkChip(d.key, d.display_name)));
    }
  }

  async function bootDashboard() {
    const doc = global.document;
    if (!doc) return;
    const state = { boardDomain: "all", boardsMfgOnly: false };
    let activeBundle = null;

    // Tab switching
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

    // Theme toggle
    const themeBtn = doc.getElementById("btn-theme");
    if (themeBtn) {
      themeBtn.addEventListener("click", () => {
        const html = doc.documentElement;
        html.setAttribute("data-theme", html.getAttribute("data-theme") === "dark" ? "light" : "dark");
      });
    }

    // Drawer close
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

    const rerender = () => {
      if (activeBundle) renderBundle(doc, activeBundle, state);
    };

    const mfgToggle = doc.getElementById("toggle-boards-mfg");
    if (mfgToggle) {
      mfgToggle.addEventListener("change", () => {
        state.boardsMfgOnly = Boolean(mfgToggle.checked);
        rerender();
      });
    }

    ["search-input", "filter-domain", "filter-tier", "filter-platform", "filter-mfg-only"].forEach((id) => {
      const el = doc.getElementById(id);
      if (el) {
        el.addEventListener(id === "search-input" ? "input" : "change", () => {
          if (activeBundle) {
            renderExplorerTable(doc, activeBundle, (ent) => openEntityDrawer(doc, activeBundle, ent));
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

  if (typeof global.window !== "undefined" && global.document && !global.__TECH_RADAR_TEST__) {
    global.document.addEventListener("DOMContentLoaded", bootDashboard);
  }

  const exported = { safeExternalUrl, renderBundle, renderExplorerTable, populateFilterMenus };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = exported;
  }
  global.TechRadarApp = exported;
})(typeof window !== "undefined" ? window : globalThis);
