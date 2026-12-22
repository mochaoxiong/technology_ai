(function (global) {
  "use strict";

  function safeExternalUrl(raw) {
    if (!raw || typeof raw !== "string") return null;
    const trimmed = raw.trim();
    if (!/^https?:\/\//i.test(trimmed)) return null;
    try {
      const parsed = new URL(trimmed);
      if (parsed.protocol !== "http:" && parsed.protocol !== "https:") return null;
      return parsed.href;
    } catch (_e) {
      return null;
    }
  }

  function createEl(doc, tag, className, text) {
    const el = doc.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined && text !== null) el.textContent = String(text);
    return el;
  }

  const CALLOUT_LABELS = {
    NOTE: "说明",
    TIP: "建议",
    IMPORTANT: "重点",
    WARNING: "注意",
    CAUTION: "警示"
  };

  function renderInlineNodes(doc, container, inlines) {
    const list = Array.isArray(inlines) ? inlines : [];
    list.forEach((node) => {
      if (!node || typeof node !== "object") return;
      const t = node.type;
      if (t === "text") {
        container.appendChild(doc.createTextNode(String(node.text || "")));
        return;
      }
      if (t === "code") {
        container.appendChild(createEl(doc, "code", "hub-inline-code", node.text || ""));
        return;
      }
      if (t === "hardbreak") {
        container.appendChild(doc.createElement("br"));
        return;
      }
      if (t === "strong" || t === "em" || t === "del") {
        const el = doc.createElement(t);
        renderInlineNodes(doc, el, node.children);
        container.appendChild(el);
        return;
      }
      if (t === "link") {
        const safe = safeExternalUrl(node.href);
        if (safe) {
          const a = createEl(doc, "a", "hub-ext-link");
          a.setAttribute("href", safe);
          a.setAttribute("target", "_blank");
          a.setAttribute("rel", "noopener noreferrer");
          renderInlineNodes(doc, a, node.children);
          container.appendChild(a);
        } else {
          renderInlineNodes(doc, container, node.children);
        }
        return;
      }
      if (t === "figure_inline") {
        const alt = String(node.alt || "附图");
        const safe = safeExternalUrl(node.url);
        if (safe) {
          const a = createEl(doc, "a", "hub-ext-link", `[附图：${alt}]`);
          a.setAttribute("href", safe);
          a.setAttribute("target", "_blank");
          a.setAttribute("rel", "noopener noreferrer");
          container.appendChild(a);
        } else {
          container.appendChild(createEl(doc, "span", "hub-figure-inline", `[附图：${alt}]`));
        }
      }
    });
  }

  function renderBlock(doc, block) {
    if (!block || typeof block !== "object") return null;
    const t = block.type;

    if (t === "heading") {
      const lvl = Math.max(2, Math.min(6, Number(block.level) || 2));
      const h = createEl(doc, `h${lvl}`, `hub-h hub-h${lvl}`);
      if (block.id) h.setAttribute("id", `hub-sec-${block.id}`);
      if (Array.isArray(block.inlines) && block.inlines.length > 0) {
        renderInlineNodes(doc, h, block.inlines);
      } else {
        h.textContent = String(block.text || "");
      }
      return h;
    }

    if (t === "paragraph") {
      const p = createEl(doc, "p", "hub-p");
      renderInlineNodes(doc, p, block.inlines);
      return p;
    }

    if (t === "code") {
      const wrap = createEl(doc, "div", "hub-code-block");
      const head = createEl(doc, "div", "hub-code-head");
      head.appendChild(createEl(doc, "span", "hub-code-lang", block.lang || "text"));
      const copyBtn = createEl(doc, "button", "hub-copy-btn", "复制");
      copyBtn.type = "button";
      const codeStr = String(block.text || "");
      copyBtn.addEventListener("click", async () => {
        try {
          if (global.navigator && global.navigator.clipboard && typeof global.navigator.clipboard.writeText === "function") {
            await global.navigator.clipboard.writeText(codeStr);
            copyBtn.textContent = "已复制";
            setTimeout(() => { copyBtn.textContent = "复制"; }, 1400);
          }
        } catch (_e) {
          copyBtn.textContent = "复制失败";
        }
      });
      head.appendChild(copyBtn);
      wrap.appendChild(head);

      const pre = createEl(doc, "pre", "hub-pre");
      pre.appendChild(createEl(doc, "code", "", codeStr));
      wrap.appendChild(pre);
      return wrap;
    }

    if (t === "list") {
      const tag = block.ordered ? "ol" : "ul";
      const listEl = createEl(doc, tag, "hub-list-block");
      if (block.ordered && Number(block.start) > 1) {
        listEl.setAttribute("start", String(block.start));
      }
      (block.items || []).forEach((itemBlocks) => {
        const li = createEl(doc, "li", "hub-list-item");
        (itemBlocks || []).forEach((sub) => {
          const childNode = renderBlock(doc, sub);
          if (childNode) li.appendChild(childNode);
        });
        listEl.appendChild(li);
      });
      return listEl;
    }

    if (t === "blockquote") {
      const callout = String(block.callout || "").toUpperCase();
      const cls = callout
        ? `hub-callout hub-callout-${callout.toLowerCase()}`
        : "hub-blockquote";
      const bq = createEl(doc, "blockquote", cls);
      if (callout) {
        bq.appendChild(createEl(doc, "div", "hub-callout-title", CALLOUT_LABELS[callout] || callout));
      }
      (block.blocks || []).forEach((sub) => {
        const childNode = renderBlock(doc, sub);
        if (childNode) bq.appendChild(childNode);
      });
      return bq;
    }

    if (t === "table") {
      const wrap = createEl(doc, "div", "table-wrap hub-table-wrap");
      const table = createEl(doc, "table", "hub-table");
      if (Array.isArray(block.headers) && block.headers.length > 0) {
        const thead = doc.createElement("thead");
        const tr = doc.createElement("tr");
        block.headers.forEach((cell) => {
          const th = createEl(doc, "th", cell && cell.align ? `align-${cell.align}` : "");
          renderInlineNodes(doc, th, cell ? cell.inlines : []);
          tr.appendChild(th);
        });
        thead.appendChild(tr);
        table.appendChild(thead);
      }
      const tbody = doc.createElement("tbody");
      (block.rows || []).forEach((row) => {
        const tr = doc.createElement("tr");
        (row || []).forEach((cell) => {
          const td = createEl(doc, "td", cell && cell.align ? `align-${cell.align}` : "");
          renderInlineNodes(doc, td, cell ? cell.inlines : []);
          tr.appendChild(td);
        });
        tbody.appendChild(tr);
      });
      table.appendChild(tbody);
      wrap.appendChild(table);
      return wrap;
    }

    if (t === "figure_ref") {
      const box = createEl(doc, "div", "hub-figure-ref");
      const alt = String(block.alt || "附图");
      box.appendChild(createEl(doc, "span", "hub-figure-label", "附图"));
      const safe = safeExternalUrl(block.url);
      if (safe) {
        const a = createEl(doc, "a", "hub-ext-link", `${alt} ↗`);
        a.setAttribute("href", safe);
        a.setAttribute("target", "_blank");
        a.setAttribute("rel", "noopener noreferrer");
        box.appendChild(a);
      } else {
        const hint = block.src_hint ? `（${block.src_hint}）` : "";
        box.appendChild(createEl(doc, "span", "hub-figure-caption", `${alt}${hint}`));
      }
      return box;
    }

    if (t === "hr") {
      return createEl(doc, "hr", "hub-hr");
    }

    return null;
  }

  function renderAstBlocks(doc, container, blocks) {
    container.replaceChildren();
    (Array.isArray(blocks) ? blocks : []).forEach((blk) => {
      const node = renderBlock(doc, blk);
      if (node) container.appendChild(node);
    });
  }

  function renderTocNav(doc, container, tocItems, onJump) {
    container.replaceChildren();
    const items = Array.isArray(tocItems) ? tocItems : [];
    if (items.length === 0) return false;
    container.appendChild(createEl(doc, "div", "hub-toc-title", "目录"));
    const ul = createEl(doc, "ul", "hub-toc-list");
    items.forEach((item) => {
      const li = createEl(doc, "li", item.level >= 3 ? "hub-toc-item is-sub" : "hub-toc-item");
      const btn = createEl(doc, "button", "hub-toc-btn", item.text || "");
      btn.type = "button";
      btn.addEventListener("click", () => {
        if (typeof onJump === "function") {
          onJump(item.id);
          return;
        }
        const target = doc.getElementById(`hub-sec-${item.id}`);
        if (target && typeof target.scrollIntoView === "function") {
          target.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      });
      li.appendChild(btn);
      ul.appendChild(li);
    });
    container.appendChild(ul);
    return true;
  }

  const exported = {
    safeExternalUrl,
    renderInlineNodes,
    renderAstBlocks,
    renderTocNav
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = exported;
  }
  global.TechHubRender = exported;
})(typeof window !== "undefined" ? window : globalThis);
