(function (global) {
  "use strict";

  const SVG_NS = "http://www.w3.org/2000/svg";
  const SECTOR_COLORS = ["#10b981", "#38bdf8", "#a78bfa", "#f59e0b", "#60a5fa"];
  const RING_ORDER = ["deep_eval", "track", "watch", "horizon"];
  const RING_LABELS = {
    deep_eval: "重点评估 Deep-Eval",
    track: "持续跟踪 Track",
    watch: "早期观察 Watch",
    horizon: "远期风向 Horizon"
  };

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

  function renderTechRadar(svg, bundle, onSelectEntity, tooltipEl, sideContainer) {
    if (!svg || !bundle) return;
    const doc = svg.ownerDocument;
    while (svg.firstChild) svg.removeChild(svg.firstChild);

    const cx = 430;
    const cy = 360;
    const maxR = 290;
    const ringRadii = [82, 152, 222, maxR];

    // Draw concentric rings
    for (let i = ringRadii.length - 1; i >= 0; i--) {
      const r = ringRadii[i];
      svg.appendChild(svgEl(doc, "circle", {
        cx, cy, r,
        fill: i % 2 === 0 ? "rgba(56,189,248,0.03)" : "rgba(148,163,184,0.03)",
        stroke: "#334155",
        "stroke-width": i === 0 ? 1.5 : 1,
        "stroke-dasharray": i === 3 ? "4 4" : "none"
      }));
      const lbl = svgEl(doc, "text", {
        x: cx + 6,
        y: cy - r + 14,
        fill: "#94a3b8",
        "font-size": 11,
        "font-weight": 600
      });
      lbl.textContent = RING_LABELS[RING_ORDER[i]];
      svg.appendChild(lbl);
    }

    const domains = (bundle.domains || []).slice().sort((a, b) => a.sector_index - b.sector_index);
    const sectorCount = Math.max(1, domains.length);
    const sectorSpan = (Math.PI * 2) / sectorCount;
    const baseAngle = -Math.PI / 2;

    // Sector dividers and outer labels
    domains.forEach((dom, idx) => {
      const angle = baseAngle + idx * sectorSpan;
      const x2 = cx + Math.cos(angle) * maxR;
      const y2 = cy + Math.sin(angle) * maxR;
      svg.appendChild(svgEl(doc, "line", {
        x1: cx, y1: cy, x2: x2.toFixed(1), y2: y2.toFixed(1),
        stroke: "#334155", "stroke-width": 1
      }));

      const midAngle = angle + sectorSpan / 2;
      const lx = cx + Math.cos(midAngle) * (maxR + 34);
      const ly = cy + Math.sin(midAngle) * (maxR + 28);
      const label = svgEl(doc, "text", {
        x: lx.toFixed(1),
        y: ly.toFixed(1),
        fill: SECTOR_COLORS[idx % SECTOR_COLORS.length],
        "font-size": 13,
        "font-weight": 700,
        "text-anchor": "middle"
      });
      label.textContent = dom.display_name;
      svg.appendChild(label);
    });

    // Plot up to top 60 relevant items cleanly with deterministic spiral collision avoidance
    const candidates = (bundle.entities || [])
      .filter((e) => (e.domain_relevance || 0) >= 25)
      .slice()
      .sort((a, b) => (b.hotness_score + b.manufacturing_score * 0.4) - (a.hotness_score + a.manufacturing_score * 0.4))
      .slice(0, 60);

    const domainIndex = new Map(domains.map((d, i) => [d.key, i]));
    const placed = [];

    candidates.forEach((ent) => {
      const sIdx = domainIndex.has(ent.primary_domain) ? domainIndex.get(ent.primary_domain) : 0;
      const rIdx = Math.max(0, RING_ORDER.indexOf(ent.signal_tier));
      const innerR = rIdx === 0 ? 18 : ringRadii[rIdx - 1] + 10;
      const outerR = ringRadii[rIdx] - 10;
      const startA = baseAngle + sIdx * sectorSpan + 0.12;
      const endA = baseAngle + (sIdx + 1) * sectorSpan - 0.12;

      const h1 = hashDeterministic(ent.entity_id + ":r");
      const h2 = hashDeterministic(ent.entity_id + ":a");
      let r = innerR + h1 * Math.max(8, outerR - innerR);
      let a = startA + h2 * Math.max(0.1, endA - startA);
      let px = cx + Math.cos(a) * r;
      let py = cy + Math.sin(a) * r;

      // Simple deterministic collision relaxation inside same sector/ring
      for (let step = 0; step < 18; step++) {
        const hit = placed.some((p) => ((p.x - px) ** 2 + (p.y - py) ** 2) < 196);
        if (!hit) break;
        a = startA + ((h2 + step * 0.17) % 1) * Math.max(0.1, endA - startA);
        r = innerR + ((h1 + step * 0.23) % 1) * Math.max(8, outerR - innerR);
        px = cx + Math.cos(a) * r;
        py = cy + Math.sin(a) * r;
      }
      placed.push({ x: px, y: py, ent });

      const color = SECTOR_COLORS[sIdx % SECTOR_COLORS.length];
      const g = svgEl(doc, "g", { style: "cursor:pointer" });
      const radius = ent.manufacturing_score >= 40 ? 7.5 : 5.5;
      const circle = svgEl(doc, "circle", {
        cx: px.toFixed(1),
        cy: py.toFixed(1),
        r: radius,
        fill: color,
        stroke: "#0b111b",
        "stroke-width": 1.5
      });
      g.appendChild(circle);

      g.addEventListener("mouseenter", () => {
        if (!tooltipEl) return;
        tooltipEl.replaceChildren();
        const t1 = doc.createElement("strong");
        t1.textContent = (ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title;
        const t2 = doc.createElement("div");
        t2.textContent = `${RING_LABELS[ent.signal_tier] || ent.signal_tier} · 制造度 ${ent.manufacturing_score} · 热度 ${ent.hotness_score}`;
        tooltipEl.appendChild(t1);
        tooltipEl.appendChild(t2);
        tooltipEl.style.left = `${Math.min(620, Math.max(12, px + 14))}px`;
        tooltipEl.style.top = `${Math.max(12, py - 18)}px`;
        tooltipEl.classList.remove("hidden");
      });
      g.addEventListener("mouseleave", () => {
        if (tooltipEl) tooltipEl.classList.add("hidden");
      });
      g.addEventListener("click", () => {
        if (onSelectEntity) onSelectEntity(ent);
      });
      svg.appendChild(g);
    });

    if (sideContainer) {
      sideContainer.replaceChildren();
      domains.forEach((dom, idx) => {
        const box = doc.createElement("div");
        box.className = "radar-sector-box";
        const h4 = doc.createElement("h4");
        h4.style.color = SECTOR_COLORS[idx % SECTOR_COLORS.length];
        const items = candidates.filter((e) => e.primary_domain === dom.key);
        h4.textContent = `${dom.display_name} (${items.length})`;
        box.appendChild(h4);

        const ul = doc.createElement("div");
        ul.style.display = "flex";
        ul.style.flexDirection = "column";
        ul.style.gap = "5px";
        items.slice(0, 6).forEach((ent) => {
          const btn = doc.createElement("button");
          btn.type = "button";
          btn.className = "btn-ghost";
          btn.style.textAlign = "left";
          btn.style.fontSize = "12px";
          btn.textContent = `[${ent.signal_tier}] ${(ent.llm && ent.llm.zh_title) ? ent.llm.zh_title : ent.title}`;
          btn.addEventListener("click", () => onSelectEntity && onSelectEntity(ent));
          ul.appendChild(btn);
        });
        if (items.length === 0) {
          const empty = doc.createElement("span");
          empty.style.fontSize = "12px";
          empty.style.color = "var(--muted)";
          empty.textContent = "本期暂无该扇区达标信号";
          ul.appendChild(empty);
        }
        box.appendChild(ul);
        sideContainer.appendChild(box);
      });
    }
  }

  const exported = { renderTechRadar, RING_LABELS, SECTOR_COLORS };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = exported;
  }
  global.TechRadarSVG = exported;
})(typeof window !== "undefined" ? window : globalThis);
