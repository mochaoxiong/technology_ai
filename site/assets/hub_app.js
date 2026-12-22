(function (global) {
  "use strict";

  function createEl(doc, tag, className, text) {
    const el = doc.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined && text !== null) el.textContent = String(text);
    return el;
  }

  function getRenderApi() {
    if (global.TechHubRender) return global.TechHubRender;
    if (typeof require === "function") {
      try {
        return require("./hub_render.js");
      } catch (_e) {
        return null;
      }
    }
    return null;
  }

  function parseHashRoute(rawHash) {
    const cleaned = String(rawHash || "").replace(/^#\/?/, "").trim();
    if (!cleaned || cleaned === "radar") {
      return { pillar: "radar", slug: "" };
    }
    const parts = cleaned.split("/").filter(Boolean);
    const pillar = decodeURIComponent(parts[0] || "radar").toLowerCase();
    const slug = parts[1] ? decodeURIComponent(parts[1]).toLowerCase() : "";
    return { pillar, slug };
  }

  function filterEntries(entries, pillarId, opts) {
    const o = opts || {};
    const dom = o.domain || "all";
    const q = String(o.query || "").trim().toLowerCase();
    return (Array.isArray(entries) ? entries : []).filter((e) => {
      if (!e || e.pillar !== pillarId) return false;
      if (dom !== "all" && !(Array.isArray(e.domains) && e.domains.includes(dom))) {
        return false;
      }
      if (!q) return true;
      const haystack = [
        e.title,
        e.summary,
        e.slug,
        (e.tags || []).join(" "),
        (e.headings || []).join(" "),
        Object.values(e.card_meta || {}).join(" "),
        e.run_cmd || ""
      ]
        .join(" ")
        .toLowerCase();
      return haystack.includes(q);
    });
  }

  function buildDomainLabelMap(domains) {
    const map = new Map();
    (Array.isArray(domains) ? domains : []).forEach((d) => {
      if (d && d.key) map.set(d.key, d.display_name || d.key);
    });
    return map;
  }

  function buildCopyBar(doc, cmdText) {
    const wrap = createEl(doc, "div", "hub-cmd-bar");
    wrap.appendChild(createEl(doc, "code", "hub-cmd-code", cmdText));
    const btn = createEl(doc, "button", "hub-copy-btn", "复制命令");
    btn.type = "button";
    btn.addEventListener("click", async (ev) => {
      ev.stopPropagation();
      try {
        if (global.navigator && global.navigator.clipboard && typeof global.navigator.clipboard.writeText === "function") {
          await global.navigator.clipboard.writeText(cmdText);
          btn.textContent = "已复制";
          setTimeout(() => { btn.textContent = "复制命令"; }, 1400);
        }
      } catch (_e) {
        btn.textContent = "复制失败";
      }
    });
    wrap.appendChild(btn);
    return wrap;
  }

  function renderHubList(doc, container, hubIndex, state, callbacks) {
    const cb = callbacks || {};
    container.replaceChildren();

    const pillars = (hubIndex && hubIndex.pillars) || [];
    const pillar = pillars.find((p) => p.id === state.pillar);
    if (!pillar) {
      const box = createEl(doc, "div", "surface-block hub-empty-box");
      box.appendChild(createEl(doc, "h2", "page-title", `未找到工作区：${state.pillar}`));
      box.appendChild(createEl(doc, "p", "hub-empty-desc", "请在 config/pillars.yaml 中注册该支柱后重新运行 tech-hub build。"));
      container.appendChild(box);
      return;
    }

    const allPillarEntries = ((hubIndex && hubIndex.entries) || []).filter((e) => e.pillar === pillar.id);
    const filtered = filterEntries(hubIndex.entries, pillar.id, {
      domain: state.domain,
      query: state.query
    });
    const domainMap = buildDomainLabelMap(hubIndex.domains);

    const shell = createEl(doc, "div", "workspace-shell hub-shell");

    // Left domain rail (reusing TechPulse's exact sidebar rhythm)
    const aside = createEl(doc, "aside", "sidebar-rail");
    aside.setAttribute("aria-label", `${pillar.label}领域筛选`);
    const pillsWrap = createEl(doc, "div", "channel-pills");
    const quickGrp = createEl(doc, "div", "sidebar-group");

    const mkFilterChip = (key, label, count) => {
      const isAct = (state.domain || "all") === key;
      const btn = createEl(doc, "button", `channel-chip${isAct ? " active" : ""}`);
      btn.type = "button";
      btn.appendChild(createEl(doc, "span", "channel-chip-label", label));
      btn.appendChild(createEl(doc, "span", "channel-chip-count", String(count)));
      btn.addEventListener("click", () => {
        if (cb.onSelectDomain) cb.onSelectDomain(key);
      });
      return btn;
    };

    quickGrp.appendChild(mkFilterChip("all", `全部${pillar.label}`, allPillarEntries.length));
    pillsWrap.appendChild(quickGrp);

    const domainCounts = new Map();
    allPillarEntries.forEach((e) => {
      (e.domains || []).forEach((dk) => {
        domainCounts.set(dk, (domainCounts.get(dk) || 0) + 1);
      });
    });

    const domGrp = createEl(doc, "div", "sidebar-group");
    domGrp.appendChild(createEl(doc, "div", "sidebar-group-title", "技术领域"));
    (hubIndex.domains || []).forEach((d) => {
      const cnt = domainCounts.get(d.key) || 0;
      domGrp.appendChild(mkFilterChip(d.key, d.display_name || d.key, cnt));
    });
    pillsWrap.appendChild(domGrp);
    aside.appendChild(pillsWrap);
    shell.appendChild(aside);

    // Right main column
    const main = createEl(doc, "div", "workspace-main hub-main");
    const head = createEl(doc, "section", "page-head hub-page-head");
    const headRow = createEl(doc, "div", "page-head-row");

    const titleGroup = createEl(doc, "div", "page-title-group");
    titleGroup.appendChild(createEl(doc, "h2", "page-title", pillar.label));
    titleGroup.appendChild(createEl(doc, "span", "page-meta-text", `共 ${filtered.length} 篇`));
    headRow.appendChild(titleGroup);

    const searchWrap = createEl(doc, "div", "hub-search-wrap");
    const searchInput = createEl(doc, "input", "text-input hub-search-input");
    searchInput.type = "search";
    searchInput.value = state.query || "";
    searchInput.setAttribute("placeholder", `在${pillar.label}中搜索标题、结论或标签…`);
    searchInput.setAttribute("aria-label", `搜索${pillar.label}`);
    searchInput.addEventListener("input", () => {
      if (cb.onSearchChange) cb.onSearchChange(searchInput.value || "");
    });
    searchWrap.appendChild(searchInput);
    headRow.appendChild(searchWrap);
    head.appendChild(headRow);

    if (pillar.description) {
      head.appendChild(createEl(doc, "p", "hub-pillar-desc", pillar.description));
    }
    main.appendChild(head);

    if (filtered.length === 0) {
      const emptyBox = createEl(doc, "div", "surface-block hub-empty-box");
      const emptyTitle = allPillarEntries.length === 0
        ? `还没有已发布的${pillar.label}`
        : "没有匹配当前筛选条件的条目";
      emptyBox.appendChild(createEl(doc, "h3", "hub-empty-title", emptyTitle));
      if (pillar.empty_hint) {
        emptyBox.appendChild(createEl(doc, "p", "hub-empty-desc", pillar.empty_hint));
      }
      main.appendChild(emptyBox);
    } else {
      const listEl = createEl(doc, "div", "surface-block hub-entry-list");
      const fieldSpecs = Array.isArray(pillar.card_fields) ? pillar.card_fields : [];

      filtered.forEach((entry) => {
        const row = createEl(doc, "article", "hub-entry-row");
        const top = createEl(doc, "div", "hub-entry-top");

        const titleBtn = createEl(doc, "button", "hub-entry-title-btn", entry.title);
        titleBtn.type = "button";
        titleBtn.addEventListener("click", () => {
          if (cb.onOpenEntry) cb.onOpenEntry(entry.pillar, entry.slug);
        });
        top.appendChild(titleBtn);

        const rightMeta = createEl(doc, "div", "hub-entry-right");
        if (entry.is_local) {
          rightMeta.appendChild(createEl(doc, "span", "pill pill-warn", "仅本机私密"));
        }
        if (entry.status === "archived") {
          rightMeta.appendChild(createEl(doc, "span", "pill pill-subtle", "已归档"));
        }
        rightMeta.appendChild(createEl(doc, "span", "hub-entry-date", entry.date));
        rightMeta.appendChild(createEl(doc, "span", "hub-entry-readtime", `${entry.reading_minutes || 1} 分钟`));
        top.appendChild(rightMeta);
        row.appendChild(top);

        row.appendChild(createEl(doc, "p", "hub-entry-summary", entry.summary));

        // Structured card metadata declared by config/pillars.yaml
        const metaFacts = [];
        fieldSpecs.forEach((spec) => {
          if (spec.key === "run_cmd") return;
          const v = entry.card_meta && entry.card_meta[spec.key];
          if (v) metaFacts.push({ label: spec.label, value: v });
        });
        if (metaFacts.length > 0) {
          const factsWrap = createEl(doc, "div", "hub-entry-facts");
          metaFacts.forEach((f) => {
            const chip = createEl(doc, "span", "hub-fact-chip");
            chip.appendChild(createEl(doc, "span", "hub-fact-label", `${f.label}：`));
            chip.appendChild(createEl(doc, "strong", "hub-fact-val", f.value));
            factsWrap.appendChild(chip);
          });
          row.appendChild(factsWrap);
        }

        if (entry.run_cmd) {
          row.appendChild(buildCopyBar(doc, entry.run_cmd));
        }

        const foot = createEl(doc, "div", "hub-entry-foot");
        const tagsCol = createEl(doc, "div", "hub-entry-tags");
        (entry.domains || []).forEach((dk) => {
          tagsCol.appendChild(createEl(doc, "span", "pill", domainMap.get(dk) || dk));
        });
        (entry.tags || []).slice(0, 5).forEach((tg) => {
          tagsCol.appendChild(createEl(doc, "span", "pill pill-subtle", `#${tg}`));
        });
        foot.appendChild(tagsCol);

        const actionCol = createEl(doc, "div", "hub-entry-actions");
        if (Array.isArray(entry.related_entries) && entry.related_entries.length > 0) {
          actionCol.appendChild(createEl(doc, "span", "hub-rel-badge", `关联 ${entry.related_entries.length} 项`));
        }
        const readBtn = createEl(doc, "button", "inline-action-link", "阅读全文 →");
        readBtn.type = "button";
        readBtn.addEventListener("click", () => {
          if (cb.onOpenEntry) cb.onOpenEntry(entry.pillar, entry.slug);
        });
        actionCol.appendChild(readBtn);
        foot.appendChild(actionCol);
        row.appendChild(foot);

        listEl.appendChild(row);
      });
      main.appendChild(listEl);
    }

    shell.appendChild(main);
    container.appendChild(shell);
  }

  function renderHubReader(doc, container, hubIndex, hubDoc, callbacks) {
    const cb = callbacks || {};
    const renderApi = getRenderApi();
    container.replaceChildren();

    const pillars = (hubIndex && hubIndex.pillars) || [];
    const pillar = pillars.find((p) => p.id === hubDoc.pillar);
    const pillarLabel = pillar ? pillar.label : hubDoc.pillar;
    const domainMap = buildDomainLabelMap((hubIndex && hubIndex.domains) || []);
    const entriesById = new Map(((hubIndex && hubIndex.entries) || []).map((e) => [e.id, e]));

    const wrap = createEl(doc, "div", "hub-reader-shell");

    // Top navigation bar
    const navBar = createEl(doc, "div", "hub-reader-nav");
    const backBtn = createEl(doc, "button", "btn-subtle", `← 返回${pillarLabel}`);
    backBtn.type = "button";
    backBtn.addEventListener("click", () => {
      if (cb.onBackToList) cb.onBackToList(hubDoc.pillar);
    });
    navBar.appendChild(backBtn);

    const navRight = createEl(doc, "div", "hub-reader-nav-right");
    navRight.appendChild(createEl(doc, "span", "hub-source-path", hubDoc.source_path || ""));
    const copyLinkBtn = createEl(doc, "button", "btn-subtle", "复制链接");
    copyLinkBtn.type = "button";
    copyLinkBtn.addEventListener("click", async () => {
      try {
        const href = global.location ? global.location.href : `#/${hubDoc.pillar}/${hubDoc.slug}`;
        if (global.navigator && global.navigator.clipboard && typeof global.navigator.clipboard.writeText === "function") {
          await global.navigator.clipboard.writeText(href);
          copyLinkBtn.textContent = "已复制";
          setTimeout(() => { copyLinkBtn.textContent = "复制链接"; }, 1400);
        }
      } catch (_e) {
        copyLinkBtn.textContent = "复制失败";
      }
    });
    navRight.appendChild(copyLinkBtn);
    navBar.appendChild(navRight);
    wrap.appendChild(navBar);

    const grid = createEl(doc, "div", "hub-reader-grid");
    const article = createEl(doc, "article", "surface-block hub-article");

    // Header
    const head = createEl(doc, "header", "hub-article-head");
    const metaStrip = createEl(doc, "div", "hub-article-meta");
    metaStrip.appendChild(createEl(doc, "span", "pill", pillarLabel));
    if (hubDoc.is_local) {
      metaStrip.appendChild(createEl(doc, "span", "pill pill-warn", "仅本机私密（不会发布到公网）"));
    }
    metaStrip.appendChild(createEl(doc, "span", "hub-entry-date", hubDoc.date));
    metaStrip.appendChild(createEl(doc, "span", "hub-entry-readtime", `约 ${hubDoc.reading_minutes || 1} 分钟`));
    if (Array.isArray(hubDoc.authors) && hubDoc.authors.length > 0) {
      metaStrip.appendChild(createEl(doc, "span", "hub-entry-authors", `作者：${hubDoc.authors.join(", ")}`));
    }
    head.appendChild(metaStrip);

    head.appendChild(createEl(doc, "h1", "hub-article-title", hubDoc.title));
    head.appendChild(createEl(doc, "p", "hub-article-summary", hubDoc.summary));

    const fieldSpecs = (pillar && Array.isArray(pillar.card_fields)) ? pillar.card_fields : [];
    const metaPairs = [];
    fieldSpecs.forEach((spec) => {
      if (spec.key === "run_cmd") return;
      const v = hubDoc.card_meta && hubDoc.card_meta[spec.key];
      if (v) metaPairs.push({ label: spec.label, value: v });
    });
    if (metaPairs.length > 0) {
      const kvGrid = createEl(doc, "div", "hub-kv-grid");
      metaPairs.forEach((mp) => {
        const box = createEl(doc, "div", "hub-kv-item");
        box.appendChild(createEl(doc, "span", "hub-kv-label", mp.label));
        box.appendChild(createEl(doc, "strong", "hub-kv-val", mp.value));
        kvGrid.appendChild(box);
      });
      head.appendChild(kvGrid);
    }

    if (hubDoc.run_cmd) {
      const runBox = createEl(doc, "div", "hub-run-box");
      runBox.appendChild(createEl(doc, "div", "hub-run-label", "一键复现命令"));
      runBox.appendChild(buildCopyBar(doc, hubDoc.run_cmd));
      head.appendChild(runBox);
    }

    const tagRow = createEl(doc, "div", "hub-entry-tags");
    (hubDoc.domains || []).forEach((dk) => {
      tagRow.appendChild(createEl(doc, "span", "pill", domainMap.get(dk) || dk));
    });
    (hubDoc.tags || []).forEach((tg) => {
      tagRow.appendChild(createEl(doc, "span", "pill pill-subtle", `#${tg}`));
    });
    head.appendChild(tagRow);
    article.appendChild(head);

    // Body rendered strictly via safe DOM AST renderer
    const prose = createEl(doc, "div", "hub-prose");
    if (renderApi) {
      renderApi.renderAstBlocks(doc, prose, hubDoc.blocks || []);
    }
    article.appendChild(prose);

    // Cross-pillar internal links & external references
    const relEntries = Array.isArray(hubDoc.related_entries) ? hubDoc.related_entries : [];
    const relUrls = Array.isArray(hubDoc.related_urls) ? hubDoc.related_urls : [];
    if (relEntries.length > 0 || relUrls.length > 0) {
      const relSec = createEl(doc, "section", "hub-related-box");
      if (relEntries.length > 0) {
        relSec.appendChild(createEl(doc, "h3", "hub-related-title", "站内关联调研 / 实验"));
        const relList = createEl(doc, "div", "hub-related-list");
        relEntries.forEach((refId) => {
          const target = entriesById.get(refId);
          const parts = String(refId).split("/");
          const refPillar = parts[0] || "";
          const refSlug = parts[1] || "";
          const label = target ? `${target.title} (${refId})` : refId;
          const btn = createEl(doc, "button", "relation-jump-btn hub-rel-jump", `↗ ${label}`);
          btn.type = "button";
          btn.addEventListener("click", () => {
            if (cb.onOpenEntry && refPillar && refSlug) cb.onOpenEntry(refPillar, refSlug);
          });
          relList.appendChild(btn);
        });
        relSec.appendChild(relList);
      }
      if (relUrls.length > 0 && renderApi) {
        relSec.appendChild(createEl(doc, "h3", "hub-related-title", "关联外部仓库 / 文档"));
        const ul = createEl(doc, "ul", "hub-rel-urls");
        relUrls.forEach((rawU) => {
          const safe = renderApi.safeExternalUrl(rawU);
          if (!safe) return;
          const li = doc.createElement("li");
          const a = createEl(doc, "a", "hub-ext-link", `${safe} ↗`);
          a.setAttribute("href", safe);
          a.setAttribute("target", "_blank");
          a.setAttribute("rel", "noopener noreferrer");
          li.appendChild(a);
          ul.appendChild(li);
        });
        relSec.appendChild(ul);
      }
      article.appendChild(relSec);
    }

    grid.appendChild(article);

    // Sticky TOC sidebar
    const tocAside = createEl(doc, "aside", "hub-toc-rail");
    const hasToc = renderApi && renderApi.renderTocNav(doc, tocAside, hubDoc.toc || []);
    if (hasToc) {
      grid.appendChild(tocAside);
    } else {
      grid.classList.add("no-toc");
    }

    wrap.appendChild(grid);
    container.appendChild(wrap);
  }

  function syncPillarNavButtons(doc, pillars, activePillar, onSwitchPillar) {
    const nav = doc.getElementById("pillar-nav");
    if (!nav) return;

    // Dynamically ensure every pillar declared in config/pillars.yaml has a topbar button (INV-14)
    const existingIds = new Set();
    nav.querySelectorAll(".pillar-btn").forEach((b) => {
      existingIds.add(b.getAttribute("data-pillar") || "");
    });
    (Array.isArray(pillars) ? pillars : []).forEach((p) => {
      if (!p || !p.id || existingIds.has(p.id)) return;
      const btn = createEl(doc, "button", "pillar-btn", p.short_label || p.label || p.id);
      btn.type = "button";
      btn.setAttribute("role", "tab");
      btn.setAttribute("data-pillar", p.id);
      btn.setAttribute("aria-selected", "false");
      btn.addEventListener("click", () => onSwitchPillar(p.id));
      nav.appendChild(btn);
      existingIds.add(p.id);
    });

    nav.querySelectorAll(".pillar-btn").forEach((btn) => {
      const pid = btn.getAttribute("data-pillar") || "radar";
      const isAct = pid === activePillar;
      btn.classList.toggle("active", isAct);
      btn.setAttribute("aria-selected", isAct ? "true" : "false");
    });
  }

  async function bootHub() {
    const doc = global.document;
    if (!doc) return;
    const radarView = doc.getElementById("pillar-radar");
    const hubView = doc.getElementById("pillar-hub");
    const pillarNav = doc.getElementById("pillar-nav");
    if (!radarView || !hubView || !pillarNav) return;

    const state = {
      pillar: "radar",
      slug: "",
      domain: "all",
      query: "",
      hubIndex: null,
      indexError: "",
      docCache: new Map()
    };

    const navigateTo = (pillar, slug) => {
      const targetHash = pillar === "radar"
        ? "#/radar"
        : slug ? `#/${pillar}/${slug}` : `#/${pillar}`;
      if (global.location && global.location.hash !== targetHash) {
        global.location.hash = targetHash;
      } else {
        applyRoute(pillar, slug || "");
      }
    };

    const ensureHubIndex = async () => {
      if (state.hubIndex) return state.hubIndex;
      try {
        const resp = await fetch("./data/hub/index.json", { cache: "no-store" });
        if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
        state.hubIndex = await resp.json();
        state.indexError = "";
        syncPillarNavButtons(doc, state.hubIndex.pillars || [], state.pillar, (pid) => navigateTo(pid, ""));
        return state.hubIndex;
      } catch (err) {
        state.indexError = err && err.message ? err.message : "unknown error";
        return null;
      }
    };

    const loadHubDoc = async (pillar, slug, entryMeta) => {
      const key = `${pillar}/${slug}`;
      if (state.docCache.has(key)) return state.docCache.get(key);
      const hashQuery = entryMeta && entryMeta.content_hash ? `?h=${encodeURIComponent(entryMeta.content_hash)}` : "";
      const url = `./data/hub/docs/${encodeURIComponent(pillar)}/${encodeURIComponent(slug)}.json${hashQuery}`;
      const resp = await fetch(url, { cache: hashQuery ? "default" : "no-store" });
      if (!resp.ok) throw new Error(`文档加载失败 (HTTP ${resp.status})`);
      const data = await resp.json();
      state.docCache.set(key, data);
      return data;
    };

    const renderCurrentHub = async () => {
      const idx = await ensureHubIndex();
      if (!idx) {
        hubView.replaceChildren();
        const errBox = createEl(doc, "div", "workspace-shell hub-shell");
        const card = createEl(doc, "div", "surface-block hub-empty-box");
        card.appendChild(createEl(doc, "h2", "page-title", "尚未构建调研与实验索引"));
        card.appendChild(createEl(doc, "p", "hub-empty-desc", `加载 ./data/hub/index.json 失败（${state.indexError}）。请运行 uv run tech-hub build --include-local 后刷新页面。`));
        errBox.appendChild(card);
        hubView.appendChild(errBox);
        return;
      }

      if (state.slug) {
        const entryMeta = (idx.entries || []).find(
          (e) => e.pillar === state.pillar && e.slug === state.slug
        );
        try {
          const loadedDoc = await loadHubDoc(state.pillar, state.slug, entryMeta);
          renderHubReader(doc, hubView, idx, loadedDoc, {
            onBackToList: (p) => navigateTo(p, ""),
            onOpenEntry: (p, s) => navigateTo(p, s)
          });
          if (typeof global.scrollTo === "function") global.scrollTo(0, 0);
        } catch (err) {
          hubView.replaceChildren();
          const box = createEl(doc, "div", "hub-reader-shell");
          const card = createEl(doc, "div", "surface-block hub-empty-box");
          card.appendChild(createEl(doc, "h2", "page-title", "未找到该文档"));
          card.appendChild(createEl(doc, "p", "hub-empty-desc", `${state.pillar}/${state.slug}：${err.message}`));
          const backBtn = createEl(doc, "button", "btn-subtle", "返回列表");
          backBtn.type = "button";
          backBtn.addEventListener("click", () => navigateTo(state.pillar, ""));
          card.appendChild(backBtn);
          box.appendChild(card);
          hubView.appendChild(box);
        }
        return;
      }

      renderHubList(doc, hubView, idx, state, {
        onSelectDomain: (domKey) => {
          state.domain = domKey;
          renderCurrentHub();
        },
        onSearchChange: (q) => {
          state.query = q;
          renderCurrentHub();
          const inp = hubView.querySelector(".hub-search-input");
          if (inp && typeof inp.focus === "function") {
            inp.focus();
            if (typeof inp.setSelectionRange === "function") {
              const len = inp.value.length;
              inp.setSelectionRange(len, len);
            }
          }
        },
        onOpenEntry: (p, s) => navigateTo(p, s)
      });
    };

    const applyRoute = async (pillar, slug) => {
      const changedPillar = state.pillar !== pillar;
      state.pillar = pillar || "radar";
      state.slug = slug || "";
      if (changedPillar) {
        state.domain = "all";
        state.query = "";
      }

      if (doc.body) {
        doc.body.setAttribute("data-pillar", state.pillar);
      }
      syncPillarNavButtons(doc, (state.hubIndex && state.hubIndex.pillars) || [], state.pillar, (pid) => navigateTo(pid, ""));

      if (state.pillar === "radar") {
        radarView.classList.remove("hidden");
        hubView.classList.add("hidden");
      } else {
        radarView.classList.add("hidden");
        hubView.classList.remove("hidden");
        await renderCurrentHub();
      }
    };

    // Wire initial static pillar buttons
    pillarNav.querySelectorAll(".pillar-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const pid = btn.getAttribute("data-pillar") || "radar";
        navigateTo(pid, "");
      });
    });

    global.addEventListener("hashchange", () => {
      const r = parseHashRoute(global.location ? global.location.hash : "");
      applyRoute(r.pillar, r.slug);
    });

    // Non-blocking preload of pillar registry so any future 4th pillar appears immediately in topbar
    ensureHubIndex();

    const initial = parseHashRoute(global.location ? global.location.hash : "");
    await applyRoute(initial.pillar, initial.slug);
  }

  const exported = {
    parseHashRoute,
    filterEntries,
    renderHubList,
    renderHubReader,
    syncPillarNavButtons,
    bootHub
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = exported;
  }
  global.TechHubApp = exported;

  if (!global.__TECH_RADAR_TEST__ && typeof global.document !== "undefined") {
    global.document.addEventListener("DOMContentLoaded", bootHub);
  }
})(typeof window !== "undefined" ? window : globalThis);
