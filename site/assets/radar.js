(function (global) {
  "use strict";

  const SVG_NS = "http://www.w3.org/2000/svg";
  const QUADRANTS = [
    { key: "rising", label: "开源飙升", shortLabel: "开源飙升", color: "#059669" },
    { key: "future", label: "论文与新星", shortLabel: "论文与新星", color: "#7c3aed" },
    { key: "latest", label: "新闻与讨论", shortLabel: "新闻与讨论", color: "#2563eb" },
    { key: "hot", label: "今日焦点", shortLabel: "今日焦点", color: "#d97706" }
  ];
  const RING_ORDER = ["deep_eval", "track", "watch", "horizon"];
  const RING_LABELS = {
    deep_eval: "重点评估",
    track: "持续跟踪",
    watch: "早期观察",
    horizon: "远期风向"
  };

  function getDisplayTitle(ent) {
    if (!ent) return "";
    if (ent.llm && ent.llm.zh_title && ent.llm.zh_title.trim()) return ent.llm.zh_title.trim();
    if (
      ["paper", "article", "discussion"].includes(ent.entity_type)
      && ent.zh_title
      && ent.zh_title.trim()
    ) {
      return ent.zh_title.trim();
    }
    return ent.title || "";
  }

  function svgEl(doc, tag, attrs) {
    const el = doc.createElementNS(SVG_NS, tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) {
        el.setAttribute(k, String(v));
      }
    }
    return el;
  }

  function hashDeterministic(str) {
    let h = 2166136261;
    for (let i = 0; i < str.length; i++) {
      h ^= str.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return (h >>> 0) / 4294967295;
  }

  function resolveQuadrantBuckets(bundle, channelBoards) {
    const byId = new Map((bundle.entities || []).map((e) => [e.entity_id, e]));
    const buckets = { rising: [], future: [], latest: [], hot: [] };
    const seen = new Set();

    const sourceBoards = channelBoards || (bundle.boards || {});
    for (let rankIdx = 0; rankIdx < 8; rankIdx++) {
      QUADRANTS.forEach((q) => {
        const list = sourceBoards[q.key] || [];
        if (rankIdx >= list.length) return;
        const entry = list[rankIdx];
        const ent = entry.entity || byId.get(entry.entity_id);
        if (!ent || seen.has(ent.entity_id)) return;
        seen.add(ent.entity_id);
        buckets[q.key].push({ ent, entry });
      });
    }
    return buckets;
  }

  function renderTechRadar(svg, bundle, onSelectEntity, tooltipEl, sideContainer, activeChannel, channelBoards) {
    if (!svg || !bundle) return;
    const doc = svg.ownerDocument;
    while (svg.firstChild) svg.removeChild(svg.firstChild);

    const cx = 430;
    const cy = 360;
    const maxR = 278;
    const ringRadii = [78, 144, 212, maxR];

    for (let i = ringRadii.length - 1; i >= 0; i--) {
      const r = ringRadii[i];
      svg.appendChild(svgEl(doc, "circle", {
        cx, cy, r,
        fill: i % 2 === 0 ? "var(--radar-fill-even)" : "var(--radar-fill-odd)",
        stroke: "var(--radar-grid)",
        "stroke-width": i === 0 ? 1.5 : 1,
        "stroke-dasharray": i === 3 ? "4 4" : "none"
      }));
      const lbl = svgEl(doc, "text", {
        x: cx + 8,
        y: cy - r + 18,
        fill: "var(--radar-ring-label, var(--muted))",
        "font-size": 13,
        "font-weight": 600
      });
      lbl.textContent = RING_LABELS[RING_ORDER[i]];
      svg.appendChild(lbl);
    }

    const sectorSpan = (Math.PI * 2) / QUADRANTS.length;
    const baseAngle = -Math.PI / 2;

    QUADRANTS.forEach((q, idx) => {
      const angle = baseAngle + idx * sectorSpan;
      const x2 = cx + Math.cos(angle) * maxR;
      const y2 = cy + Math.sin(angle) * maxR;
      svg.appendChild(svgEl(doc, "line", {
        x1: cx, y1: cy, x2: x2.toFixed(1), y2: y2.toFixed(1),
        stroke: "var(--radar-grid)", "stroke-width": 1
      }));

      const midAngle = angle + sectorSpan / 2;
      const lx = cx + Math.cos(midAngle) * (maxR + 48);
      const ly = cy + Math.sin(midAngle) * (maxR + 34);
      const label = svgEl(doc, "text", {
        x: lx.toFixed(1),
        y: ly.toFixed(1),
        fill: q.color,
        "font-size": 15,
        "font-weight": 700,
        "text-anchor": "middle"
      });
      label.textContent = q.label;
      svg.appendChild(label);
    });

    const domainNameMap = new Map((bundle.domains || []).map((d) => [d.key, d.display_name]));
    const buckets = resolveQuadrantBuckets(bundle, channelBoards);
    const placed = [];
    // Reserve bounding boxes for the 4 ring labels so blip labels never overlap them
    const placedLabels = ringRadii.map((r) => ({
      x1: cx + 4,
      y1: cy - r + 2,
      x2: cx + 72,
      y2: cy - r + 23
    }));
    const estimateLabelWidth = (txt) => {
      let w = 0;
      for (let i = 0; i < txt.length; i++) {
        w += txt.charCodeAt(i) > 127 ? 11.5 : 6.8;
      }
      return Math.max(24, w + 8);
    };
    const boxesOverlap = (a, b) => (
      a.x1 < b.x2 + 4 && a.x2 + 4 > b.x1 && a.y1 < b.y2 + 3 && a.y2 + 3 > b.y1
    );
    const blipMap = new Map();
    const sideBtnMap = new Map();
    const tooltipPos = (px, py) => {
      let scaleX = 1;
      let scaleY = 1;
      if (typeof svg.getBoundingClientRect === "function") {
        const rect = svg.getBoundingClientRect();
        if (rect && rect.width > 0 && rect.height > 0) {
          scaleX = rect.width / 860;
          scaleY = rect.height / 720;
        }
      }
      const xPx = px * scaleX;
      const yPx = py * scaleY;
      const maxLeft = Math.max(12, Math.round(860 * scaleX - 310));
      return {
        left: `${Math.round(Math.min(maxLeft, Math.max(12, xPx + 14)))}px`,
        top: `${Math.round(Math.max(12, yPx - 18))}px`
      };
    };

    const setHighlight = (eid, active) => {
      const blip = blipMap.get(eid);
      if (blip && blip.focusRing) {
        blip.focusRing.setAttribute("opacity", active ? "0.9" : "0");
      }
      const btn = sideBtnMap.get(eid);
      if (btn && btn.classList) {
        if (active) btn.classList.add("is-active");
        else btn.classList.remove("is-active");
      }
    };

    // Pass 1: Lay out all dots first and reserve every dot's bounding box so labels never cover dots
    const laidOut = [];
    QUADRANTS.forEach((q, sIdx) => {
      const qItems = buckets[q.key] || [];
      const totalQ = Math.max(1, qItems.length);
      qItems.forEach(({ ent, entry }, qIdx) => {
        const rIdx = Math.max(0, RING_ORDER.indexOf(ent.signal_tier));
        const innerR = rIdx === 0 ? 18 : ringRadii[rIdx - 1] + 10;
        const outerR = ringRadii[rIdx] - 10;
        const startA = baseAngle + sIdx * sectorSpan + 0.14;
        const endA = baseAngle + (sIdx + 1) * sectorSpan - 0.14;

        const h1 = hashDeterministic(ent.entity_id + ":" + q.key + ":r");
        const h2 = hashDeterministic(ent.entity_id + ":" + q.key + ":a");
        const rankRatio = qIdx / totalQ;
        const radialRatio = Math.min(0.95, Math.max(0.05, rankRatio * 0.7 + h1 * 0.3));
        let r = innerR + radialRatio * Math.max(8, outerR - innerR);
        let a = startA + h2 * Math.max(0.1, endA - startA);
        let px = cx + Math.cos(a) * r;
        let py = cy + Math.sin(a) * r;

        for (let step = 0; step < 26; step++) {
          const hit = placed.some((p) => ((p.x - px) ** 2 + (p.y - py) ** 2) < 340);
          if (!hit) break;
          a = startA + ((h2 + step * 0.17) % 1) * Math.max(0.1, endA - startA);
          r = innerR + ((radialRatio + step * 0.19) % 1) * Math.max(8, outerR - innerR);
          px = cx + Math.cos(a) * r;
          py = cy + Math.sin(a) * r;
        }
        const radius = ent.resonance_count >= 2 ? 7.5 : 5.5;
        const haloR = ent.resonance_count >= 2 ? 12 : 8.5;
        placed.push({ x: px, y: py, ent });
        placedLabels.push({
          x1: px - haloR,
          y1: py - haloR,
          x2: px + haloR,
          y2: py + haloR
        });
        laidOut.push({ q, ent, entry, qIdx, px, py, radius });
      });
    });

    // Pass 2: Render all blip dots first, then place top-3 quadrant labels avoiding all dots & labels
    const labelLayer = svgEl(doc, "g", { class: "radar-labels-layer" });
    laidOut.forEach(({ q, ent, entry, qIdx, px, py, radius }) => {
      const labelTitle = getDisplayTitle(ent);
      const g = svgEl(doc, "g", {
        style: "cursor:pointer",
        tabindex: "0",
        role: "button",
        "aria-label": `${q.shortLabel} ${RING_LABELS[ent.signal_tier] || ent.signal_tier}：${labelTitle}`
      });
      if (ent.resonance_count >= 2) {
        g.appendChild(svgEl(doc, "circle", {
          cx: px.toFixed(1),
          cy: py.toFixed(1),
          r: 11,
          fill: q.color,
          "fill-opacity": 0.16
        }));
      }
      const focusRing = svgEl(doc, "circle", {
        cx: px.toFixed(1),
        cy: py.toFixed(1),
        r: 15,
        fill: "none",
        stroke: q.color,
        "stroke-width": 2,
        opacity: 0
      });
      g.appendChild(focusRing);

      const circle = svgEl(doc, "circle", {
        cx: px.toFixed(1),
        cy: py.toFixed(1),
        r: radius,
        fill: q.color,
        stroke: "var(--surface)",
        "stroke-width": 1.6
      });
      g.appendChild(circle);
      blipMap.set(ent.entity_id, { g, focusRing });

      const showBlipTooltip = () => {
        setHighlight(ent.entity_id, true);
        if (!tooltipEl) return;
        tooltipEl.replaceChildren();
        const t1 = doc.createElement("strong");
        t1.textContent = labelTitle;
        const matchedNames = (ent.matched_domains || [])
          .slice(0, 2)
          .map((k) => domainNameMap.get(k) || k)
          .join(" / ") || "全网趋势";
        const mfgBit = (ent.manufacturing_score || 0) >= 30 ? ` · 制造 ${ent.manufacturing_score}` : "";
        const t2 = doc.createElement("div");
        t2.textContent = `${q.shortLabel} · ${RING_LABELS[ent.signal_tier] || ent.signal_tier} · ${matchedNames}${mfgBit}`;
        const t3 = doc.createElement("div");
        t3.textContent = `${entry.metric_summary || ""} · ${entry.basis_badge || ""}`.replace(/^ · | · $/g, "");
        tooltipEl.appendChild(t1);
        tooltipEl.appendChild(t2);
        tooltipEl.appendChild(t3);
        const pos = tooltipPos(px, py);
        tooltipEl.style.left = pos.left;
        tooltipEl.style.top = pos.top;
        tooltipEl.classList.remove("hidden");
      };
      const hideBlipTooltip = () => {
        setHighlight(ent.entity_id, false);
        if (tooltipEl) tooltipEl.classList.add("hidden");
      };

      g.addEventListener("mouseenter", showBlipTooltip);
      g.addEventListener("mouseleave", hideBlipTooltip);
      g.addEventListener("focus", showBlipTooltip);
      g.addEventListener("blur", hideBlipTooltip);
      g.addEventListener("click", () => {
        if (onSelectEntity) onSelectEntity(ent);
      });
      g.addEventListener("keydown", (ev) => {
        if (ev.key === "Enter" || ev.key === " ") {
          if (typeof ev.preventDefault === "function") ev.preventDefault();
          if (onSelectEntity) onSelectEntity(ent);
        }
      });
      svg.appendChild(g);

      if (qIdx < 3) {
        const rawShort = (
          labelTitle.includes("/") ? labelTitle.split("/").slice(-1)[0] : labelTitle
        ).trim();
        const shortLbl = rawShort.length > 11 ? `${rawShort.slice(0, 11)}…` : rawShort;
        const lblW = estimateLabelWidth(shortLbl);
        const lblH = 15;
        const natRight = px >= cx;
        const candidates = [];
        [0, -18, 18, -34, 34, -50, 50, -66, 66].forEach((dy) => {
          candidates.push({ right: natRight, dy, dx: 0 });
        });
        [-18, 18, -34, 34, -50, 50].forEach((dy) => {
          candidates.push({ right: !natRight, dy, dx: 0 });
        });
        [-26, 26, -44, 44].forEach((dy) => {
          candidates.push({ right: natRight, dy, dx: natRight ? 16 : -16 });
        });
        let chosen = null;
        for (let ci = 0; ci < candidates.length; ci++) {
          const c = candidates[ci];
          const tx = (c.right ? px + radius + 9 : px - radius - 9) + c.dx;
          const ty = py + 4 + c.dy;
          const box = {
            x1: c.right ? tx : tx - lblW,
            y1: ty - lblH + 3,
            x2: c.right ? tx + lblW : tx,
            y2: ty + 3
          };
          if (box.x1 < 14 || box.x2 > 846 || box.y1 < 20 || box.y2 > 704) continue;
          if (!placedLabels.some((b) => boxesOverlap(box, b))) {
            chosen = { tx, ty, dy: c.dy, dx: c.dx, right: c.right, box };
            break;
          }
        }
        if (chosen) {
          placedLabels.push(chosen.box);
          if (Math.abs(chosen.dy) >= 12 || Math.abs(chosen.dx) >= 8) {
            labelLayer.appendChild(svgEl(doc, "line", {
              x1: px.toFixed(1),
              y1: py.toFixed(1),
              x2: (chosen.right ? chosen.tx - 2 : chosen.tx + 2).toFixed(1),
              y2: (chosen.ty - 4).toFixed(1),
              stroke: q.color,
              "stroke-opacity": 0.48,
              "stroke-width": 1
            }));
          }
          const lblEl = svgEl(doc, "text", {
            x: chosen.tx.toFixed(1),
            y: chosen.ty.toFixed(1),
            fill: "var(--text)",
            stroke: "var(--surface)",
            "stroke-width": 3,
            "stroke-linejoin": "round",
            "paint-order": "stroke",
            "font-size": 11.5,
            "font-weight": 600,
            "text-anchor": chosen.right ? "start" : "end",
            style: "pointer-events:none"
          });
          lblEl.textContent = shortLbl;
          labelLayer.appendChild(lblEl);
        }
      }
    });
    svg.appendChild(labelLayer);

    const chDesc = activeChannel && activeChannel !== "all"
      ? (activeChannel === "__bookmarks__" ? "我的收藏" : (domainNameMap.get(activeChannel) || activeChannel))
      : "全网大盘";
    const heading = doc.getElementById("radar-heading");
    if (heading) {
      heading.textContent = `四象限趋势雷达（${chDesc} · ${placed.length} 项）`;
    }

    const legend = doc.getElementById("radar-legend");
    if (legend) {
      legend.replaceChildren();
      QUADRANTS.forEach((q) => {
        const span = doc.createElement("span");
        span.className = "pill pill-neutral";
        span.style.borderColor = q.color;
        span.style.color = q.color;
        span.textContent = q.shortLabel;
        legend.appendChild(span);
      });
    }

    if (sideContainer) {
      sideContainer.replaceChildren();
      QUADRANTS.forEach((q) => {
        const box = doc.createElement("div");
        box.className = "radar-sector-box";
        const h4 = doc.createElement("h4");
        h4.style.color = q.color;
        const items = buckets[q.key] || [];
        const shown = items.slice(0, 8);
        h4.textContent = items.length > shown.length
          ? `${q.label}（前 ${shown.length} / 共 ${items.length}）`
          : `${q.label}（${items.length}）`;
        box.appendChild(h4);

        const ul = doc.createElement("div");
        ul.style.display = "flex";
        ul.style.flexDirection = "column";
        ul.style.gap = "4px";
        shown.forEach(({ ent }) => {
          const btn = doc.createElement("button");
          btn.type = "button";
          btn.className = "radar-side-btn";
          btn.textContent = getDisplayTitle(ent);
          btn.addEventListener("mouseenter", () => setHighlight(ent.entity_id, true));
          btn.addEventListener("mouseleave", () => setHighlight(ent.entity_id, false));
          btn.addEventListener("click", () => onSelectEntity && onSelectEntity(ent));
          sideBtnMap.set(ent.entity_id, btn);
          ul.appendChild(btn);
        });
        if (items.length === 0) {
          const empty = doc.createElement("span");
          empty.style.fontSize = "12px";
          empty.style.color = "var(--muted)";
          empty.textContent = "该象限当前视角暂无达标信号";
          ul.appendChild(empty);
        }
        box.appendChild(ul);
        sideContainer.appendChild(box);
      });
    }
  }

  const exported = { renderTechRadar, RING_LABELS, QUADRANTS };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = exported;
  }
  global.TechRadarSVG = exported;
})(typeof window !== "undefined" ? window : globalThis);
