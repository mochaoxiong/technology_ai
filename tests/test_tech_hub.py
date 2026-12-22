"""Architectural, security, privacy, extensibility, and Node DOM XSS tests for TechPulse Hub."""

from __future__ import annotations

import ast
import json
import subprocess
from pathlib import Path

import pytest

from tech_hub.ast_compiler import compile_markdown
from tech_hub.builder import (
    HubValidationError,
    build_hub,
    scaffold_entry,
    validate_and_compile,
)
from tech_hub.models import canonicalize_url


def _bootstrap_minimal_workspace(tmp_path: Path, pillars_yaml: str | None = None) -> Path:
    (tmp_path / "config").mkdir(parents=True, exist_ok=True)
    (tmp_path / "site" / "data").mkdir(parents=True, exist_ok=True)
    (tmp_path / "config" / "domains.yaml").write_text(
        """
tie_break_priority:
  - ai_agent
  - systems_devtools
domains:
  ai_agent:
    display_name: "AI Agent"
    group: "ai_models"
    group_label: "模型与智能体"
    sector_index: 0
  systems_devtools:
    display_name: "系统与工具"
    group: "infra_data"
    group_label: "算力与工程"
    sector_index: 1
""",
        encoding="utf-8",
    )
    default_pillars = """
schema_version: 1
pillars:
  - id: research
    label: "深度调研"
    dir: "research"
    entry_layout: "file_or_dir"
    require_runnable: false
    card_fields:
      - key: "verdict"
        label: "建议结论"
  - id: labs
    label: "开源实验"
    dir: "labs"
    entry_layout: "dir_readme"
    require_runnable: true
    card_fields:
      - key: "maturity"
        label: "状态"
      - key: "run_cmd"
        label: "命令"
"""
    (tmp_path / "config" / "pillars.yaml").write_text(
        pillars_yaml or default_pillars,
        encoding="utf-8",
    )
    return tmp_path


def test_tech_hub_zero_import_coupling_with_tech_radar() -> None:
    """INV-13 / HUB-03: src/tech_hub/ must never import tech_radar."""
    hub_root = Path("src/tech_hub")
    py_files = list(hub_root.rglob("*.py"))
    assert len(py_files) >= 4
    for py_file in py_files:
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert not alias.name.startswith("tech_radar"), (
                        f"Forbidden cross-pillar import in {py_file}: {alias.name}"
                    )
            elif isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                assert not mod.startswith("tech_radar"), (
                    f"Forbidden cross-pillar import in {py_file}: from {mod}"
                )


def test_declarative_fourth_pillar_zero_code_extensibility(tmp_path: Path) -> None:
    """INV-14 / HUB-01: Adding a 4th pillar via config/pillars.yaml requires 0 Python changes."""
    custom_pillars = """
schema_version: 1
pillars:
  - id: research
    label: "深度调研"
    dir: "research"
    entry_layout: "file_or_dir"
    require_runnable: false
  - id: benchmarks
    label: "性能基准"
    dir: "benchmarks"
    entry_layout: "file_or_dir"
    require_runnable: false
    card_fields:
      - key: "score"
        label: "实测跑分"
"""
    root = _bootstrap_minimal_workspace(tmp_path, pillars_yaml=custom_pillars)
    (root / "benchmarks").mkdir()
    (root / "benchmarks" / "vllm-fp8.md").write_text(
        """---
summary: "对比 vLLM 与 SGLang 在单卡 FP8 推理下的首字延迟与吞吐。"
domains:
  - systems_devtools
date: "2026-12-22"
score: "3,420 tok/s"
---

# vLLM vs SGLang FP8 基准测试

## 实测数据

| 引擎 | 吞吐 |
| :--- | ---: |
| vLLM | 3,420 tok/s |
""",
        encoding="utf-8",
    )

    report = build_hub(root, strict=True)
    assert report.ok
    assert report.pillar_counts["benchmarks"] == 1
    idx = json.loads((root / "site/data/hub/index.json").read_text(encoding="utf-8"))
    assert [p["id"] for p in idx["pillars"]] == ["research", "benchmarks"]
    assert idx["entries"][0]["id"] == "benchmarks/vllm-fp8"
    assert idx["entries"][0]["title"] == "vLLM vs SGLang FP8 基准测试"
    assert idx["entries"][0]["card_meta"]["score"] == "3,420 tok/s"
    assert (root / "site/data/hub/docs/benchmarks/vllm-fp8.json").is_file()


def test_single_file_frontmatter_validation_drafts_duplicates_and_links(tmp_path: Path) -> None:
    root = _bootstrap_minimal_workspace(tmp_path)
    (root / "research").mkdir()
    # Ignored template file
    (root / "research" / "_TEMPLATE.md").write_text("not frontmatter at all", encoding="utf-8")
    # Draft skipped cleanly
    (root / "research" / "wip-draft.md").write_text(
        """---
summary: "这是一篇尚未完成的草稿调研报告。"
domains: [ai_agent]
date: "2026-12-22"
status: draft
---
# Draft Title
""",
        encoding="utf-8",
    )
    # Valid published report with broken internal link
    (root / "research" / "good-report.md").write_text(
        """---
summary: "验证站内关联引用的完整性检查机制。"
domains: [ai_agent]
date: "2026-12-22"
related_entries:
  - labs/does-not-exist
---
# Good Report
""",
        encoding="utf-8",
    )
    report, _, _ = validate_and_compile(root, strict=True)
    assert not report.ok
    assert report.draft_skipped == 1
    assert any(e.code == "BROKEN_RELATED_ENTRY" for e in report.errors)

    # Duplicate slug between research/good-report.md and research/good-report/README.md
    (root / "research" / "good-report").mkdir()
    (root / "research" / "good-report" / "README.md").write_text(
        """---
summary: "与同名单文件冲突的目录版文档。"
domains: [ai_agent]
date: "2026-12-22"
---
# Duplicate
""",
        encoding="utf-8",
    )
    report2, _, _ = validate_and_compile(root, strict=True)
    assert any(e.code == "DUPLICATE_SLUG" for e in report2.errors)


def test_privacy_hard_wall_ci_guard_and_secret_hygiene(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """INV-15 & INV-16: Public/private hard wall, CI lock, secrets, binaries, unstripped ipynb."""
    root = _bootstrap_minimal_workspace(tmp_path)
    (root / "research").mkdir()
    (root / "labs" / "leaky-lab").mkdir(parents=True)

    # 1. visibility: local inside tracked dir MUST fail
    (root / "research" / "internal-leak.md").write_text(
        """---
summary: "不应出现在公开 Git 仓库中的内部文档。"
domains: [ai_agent]
date: "2026-12-22"
visibility: local
---
# Internal Leak
""",
        encoding="utf-8",
    )
    # 2. Lab with secret env var, forbidden binary, committed .env, and unstripped .ipynb
    (root / "labs" / "leaky-lab" / "README.md").write_text(
        """---
summary: "测试安全与体积门禁的实验样例目录。"
domains: [systems_devtools]
date: "2026-12-22"
run_cmd: "uv run labs/leaky-lab/run.py"
---
# Leaky Lab
Do not leak OPENAI_API_KEY or personal_finance data!
""",
        encoding="utf-8",
    )
    (root / "labs" / "leaky-lab" / ".env").write_text("SECRET=1", encoding="utf-8")
    (root / "labs" / "leaky-lab" / "model.gguf").write_bytes(b"fake")
    (root / "labs" / "leaky-lab" / "exp.ipynb").write_text(
        json.dumps({"cells": [{"cell_type": "code", "outputs": [{"text": "leaked"}]}]}),
        encoding="utf-8",
    )

    report, _, _ = validate_and_compile(root, strict=True)
    codes = {e.code for e in report.errors}
    assert "PRIVATE_IN_TRACKED_DIR" in codes
    assert "SECRET_OR_PRIVACY_LEAK" in codes
    assert "SECRET_ENV_FILE" in codes
    assert "FORBIDDEN_BINARY" in codes
    assert "UNSTRIPPED_IPYNB" in codes

    # 3. Clean tracked dir + private entry under gitignored local/
    (root / "research" / "internal-leak.md").unlink()
    (root / "labs" / "leaky-lab" / ".env").unlink()
    (root / "labs" / "leaky-lab" / "model.gguf").unlink()
    (root / "labs" / "leaky-lab" / "exp.ipynb").unlink()
    (root / "labs" / "leaky-lab" / "README.md").write_text(
        """---
summary: "已脱敏并通过全部安全检查的开源实验。"
domains: [systems_devtools]
date: "2026-12-22"
run_cmd: "uv run labs/leaky-lab/run.py"
---
# Clean Lab
""",
        encoding="utf-8",
    )
    (root / "local" / "research").mkdir(parents=True)
    (root / "local" / "research" / "factory-private.md").write_text(
        """---
summary: "仅限本机 127.0.0.1 预览的内部产线调研。"
domains: [ai_agent]
date: "2026-12-22"
visibility: local
---
# Factory Private Study
""",
        encoding="utf-8",
    )

    # Public build omits local/
    pub_report = build_hub(root, include_local=False, strict=True)
    assert pub_report.total_published == 1
    assert pub_report.local_count == 0

    # Local build includes local/ marked is_local=True
    monkeypatch.delenv("CI", raising=False)
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    loc_report = build_hub(root, include_local=True, strict=True)
    assert loc_report.total_published == 2
    assert loc_report.local_count == 1
    assert any(e.is_local and e.slug == "factory-private" for e in loc_report.entries)

    # CI environment MUST reject --include-local
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    with pytest.raises(RuntimeError, match="Refusing --include-local"):
        build_hub(root, include_local=True, strict=True)


def test_lab_runnable_manifest_and_scaffold(tmp_path: Path) -> None:
    root = _bootstrap_minimal_workspace(tmp_path)
    (root / "labs" / "no-manifest").mkdir(parents=True)
    (root / "labs" / "no-manifest" / "README.md").write_text(
        """---
summary: "缺少任何隔离依赖清单和运行命令的非法实验。"
domains: [systems_devtools]
date: "2026-12-22"
---
# Missing Manifest Lab
""",
        encoding="utf-8",
    )
    with pytest.raises(HubValidationError) as exc_info:
        build_hub(root, strict=True)
    assert any(e.code == "MISSING_RUNNABLE_SPEC" for e in exc_info.value.report.errors)

    # Scaffold creates valid PEP 723 lab (draft by default)
    created = scaffold_entry(root, "labs", "demo-bench", title="Demo Bench")
    assert created.is_file()
    assert (root / "labs" / "demo-bench" / "run.py").is_file()
    assert "# /// script" in (root / "labs" / "demo-bench" / "run.py").read_text(encoding="utf-8")


def test_ast_compiler_security_determinism_and_atomic_deletion(tmp_path: Path) -> None:
    """INV-17 / HUB-06: Safe AST compilation, deterministic bytes, zero zombie docs on delete."""
    md = """# Title H1

<!-- secret author todo comment -->

Literal inline code example: `<!-- keep inside inline code -->`.

> [!WARNING]
> Pay attention to `uv.lock` isolation.

## 对比矩阵

| 项 | 说明 |
| :--- | :--- |
| A | 第一行<br>第二行 |

## 对比矩阵

- XSS tag: <script>alert("xss")</script>
- Bad link: [click](javascript:alert(1))
- Good link: [Astral](https://docs.astral.sh/uv/)

![Architecture](./assets/arch.svg)
"""
    compiled = compile_markdown(md, strip_first_h1=True)
    assert compiled.first_h1 == "Title H1"
    # Duplicate heading IDs disambiguated cleanly
    assert len(compiled.toc) == 2
    assert compiled.toc[0].id != compiled.toc[1].id

    dump = json.dumps(compiled.blocks, ensure_ascii=False)
    assert "secret author todo comment" not in dump
    assert "<!-- keep inside inline code -->" in dump
    assert '"callout": "WARNING"' in dump
    assert '"type": "hardbreak"' in dump
    assert '"type": "figure_ref"' in dump
    # Dangerous javascript: link must NEVER emit a link node with an href
    assert '"href": "javascript:' not in dump
    assert '"href": "https://docs.astral.sh/uv/"' in dump

    # Canonical URL helper normalizes GitHub & arXiv cleanly
    assert (
        canonicalize_url("https://github.com/Astral-SH/uv.git/")
        == "https://github.com/astral-sh/uv"
    )
    assert (
        canonicalize_url("https://arxiv.org/pdf/2501.12345v2.pdf")
        == "https://arxiv.org/abs/2501.12345"
    )

    # Deterministic rebuild & clean orphan removal
    root = _bootstrap_minimal_workspace(tmp_path)
    (root / "research").mkdir()
    doc_a = root / "research" / "alpha.md"
    doc_b = root / "research" / "beta.md"
    doc_a.write_text(
        "---\nsummary: '第一篇用于确定性对比测试的调研报告。'\n"
        "domains: [ai_agent]\ndate: '2026-12-22'\n---\n# Alpha\nBody A\n",
        encoding="utf-8",
    )
    doc_b.write_text(
        "---\nsummary: '第二篇随后将被删除以验证无僵尸残留的报告。'\n"
        "domains: [ai_agent]\ndate: '2026-12-21'\n---\n# Beta\nBody B\n",
        encoding="utf-8",
    )
    build_hub(root, strict=True)
    idx_bytes_1 = (root / "site/data/hub/index.json").read_bytes()
    doc_bytes_1 = (root / "site/data/hub/docs/research/alpha.json").read_bytes()

    build_hub(root, strict=True)
    assert (root / "site/data/hub/index.json").read_bytes() == idx_bytes_1
    assert (root / "site/data/hub/docs/research/alpha.json").read_bytes() == doc_bytes_1

    # Delete beta.md -> stale beta.json MUST vanish cleanly
    doc_b.unlink()
    build_hub(root, strict=True)
    assert not (root / "site/data/hub/docs/research/beta.json").exists()
    assert (root / "site/data/hub/docs/research/alpha.json").exists()


def test_hub_frontend_real_node_dom_xss_and_routing(tmp_path: Path) -> None:
    """INV-10 / INV-14: Real Node DOM harness verifying 0 innerHTML, 0 <img>, & 4th pillar."""
    node_script = tmp_path / "verify_hub_dom.js"
    node_script.write_text(
        r"""
const assert = require("assert");
const hubRender = require(process.argv[2]);
const hubApp = require(process.argv[3]);

class MockClassList {
  constructor() { this.set = new Set(); }
  add(...c) { c.forEach((x) => this.set.add(x)); }
  remove(...c) { c.forEach((x) => this.set.delete(x)); }
  toggle(x, f) {
    if (f === undefined) {
      if (this.set.has(x)) this.set.delete(x); else this.set.add(x);
    } else if (f) this.set.add(x); else this.set.delete(x);
  }
  contains(x) { return this.set.has(x); }
}

class MockNode {
  constructor(tag, isText = false) {
    this.tagName = String(tag).toLowerCase();
    this.isText = isText;
    this.children = [];
    this.attributes = {};
    this.classList = new MockClassList();
    this._text = "";
    this.value = "";
    this.type = "";
  }
  set className(v) {
    this.classList = new MockClassList();
    String(v || "").split(/\s+/).filter(Boolean).forEach((c) => this.classList.add(c));
  }
  get className() { return Array.from(this.classList.set).join(" "); }
  set innerHTML(_v) { throw new Error("SECURITY FAILURE: innerHTML forbidden!"); }
  set outerHTML(_v) { throw new Error("SECURITY FAILURE: outerHTML forbidden!"); }
  insertAdjacentHTML() { throw new Error("SECURITY FAILURE: insertAdjacentHTML forbidden!"); }
  set textContent(v) { this._text = String(v); }
  get textContent() { return this._text + this.children.map((c) => c.textContent).join(""); }
  setAttribute(k, v) { this.attributes[String(k)] = String(v); }
  getAttribute(k) { return this.attributes[String(k)] || null; }
  appendChild(c) { this.children.push(c); return c; }
  replaceChildren(...nodes) { this.children = []; nodes.forEach((n) => this.appendChild(n)); }
  addEventListener() {}
  querySelectorAll(sel) {
    const out = [];
    const cls = sel.startsWith(".") ? sel.slice(1) : null;
    const walk = (n) => {
      if (cls && n.classList && n.classList.contains(cls)) out.push(n);
      (n.children || []).forEach(walk);
    };
    walk(this);
    return out;
  }
}

class MockDoc {
  constructor() {
    this.allNodes = [];
    this.byId = new Map();
    const nav = this.createElement("nav");
    nav.setAttribute("id", "pillar-nav");
    const b1 = this.createElement("button");
    b1.className = "pillar-btn";
    b1.setAttribute("data-pillar", "radar");
    nav.appendChild(b1);
    this.byId.set("pillar-nav", nav);
  }
  createElement(tag) {
    const n = new MockNode(tag, false);
    this.allNodes.push(n);
    return n;
  }
  createTextNode(txt) {
    const n = new MockNode("#text", true);
    n.textContent = txt;
    this.allNodes.push(n);
    return n;
  }
  getElementById(id) { return this.byId.get(id) || null; }
}

global.__TECH_RADAR_TEST__ = true;
global.TechHubRender = hubRender;

const doc = new MockDoc();
const hubIndex = {
  schema_version: 1,
  ast_version: 1,
  pillars: [
    {
      id: "research",
      label: "深度调研",
      short_label: "深度调研",
      dir: "research",
      card_fields: [{ key: "verdict", label: "建议" }]
    },
    { id: "benchmarks", label: "性能基准", short_label: "基准", dir: "benchmarks", card_fields: [] }
  ],
  domains: [{ key: "ai_agent", display_name: "AI Agent" }],
  entries: [
    {
      id: "research/xss-study",
      pillar: "research",
      slug: "xss-study",
      title: "<script>alert('title')</script> Safe Study",
      summary: "<img src=x onerror=alert(1)> summary text",
      date: "2026-12-22",
      status: "published",
      domains: ["ai_agent"],
      tags: ["<script>tag</script>"],
      headings: ["Sec 1"],
      card_meta: { verdict: "Adopt safely" },
      run_cmd: "uv run demo.py",
      related_entries: [],
      related_urls: ["javascript:alert(1)", "https://example.com/spec"],
      reading_minutes: 3,
      content_hash: "12345678",
      source_path: "research/xss-study.md",
      is_local: true
    }
  ]
};

const hubDoc = {
  ...hubIndex.entries[0],
  toc: [{ id: "sec-1", level: 2, text: "<script>toc</script>" }],
  blocks: [
    {
      type: "heading",
      level: 2,
      id: "sec-1",
      text: "<script>sec</script>",
      inlines: [{ type: "text", text: "<script>sec</script>" }]
    },
    { type: "paragraph", inlines: [
      { type: "text", text: "Check " },
      { type: "link", href: "javascript:alert(2)", children: [{ type: "text", text: "evil" }] },
      { type: "link", href: "https://example.com/safe", children: [{ type: "text", text: "good" }] }
    ] },
    { type: "figure_ref", alt: "SVG XSS", url: "javascript:alert(3)", src_hint: "./evil.svg" },
    {
      type: "table",
      headers: [{ inlines: [{ type: "text", text: "Col" }], align: "left" }],
      rows: [[{ inlines: [{ type: "text", text: "<img src=x>" }], align: "left" }]]
    }
  ]
};

// 1. Dynamic 4th pillar auto-mounts into #pillar-nav
hubApp.syncPillarNavButtons(doc, hubIndex.pillars, "benchmarks", () => {});
const navBtns = doc.getElementById("pillar-nav").querySelectorAll(".pillar-btn");
assert.strictEqual(navBtns.length, 3, "Expected radar + research + dynamic benchmarks button");

// 2. Render both list and reader views with XSS payloads
const listContainer = doc.createElement("section");
const listState = { pillar: "research", domain: "all", query: "" };
hubApp.renderHubList(doc, listContainer, hubIndex, listState, {});
const readerContainer = doc.createElement("section");
hubApp.renderHubReader(doc, readerContainer, hubIndex, hubDoc, {});

// 3. Hash route parsing & filtering
assert.deepStrictEqual(
  hubApp.parseHashRoute("#/research/xss-study"),
  { pillar: "research", slug: "xss-study" }
);
assert.deepStrictEqual(hubApp.parseHashRoute(""), { pillar: "radar", slug: "" });
const hits = hubApp.filterEntries(hubIndex.entries, "research", { query: "adopt" });
assert.strictEqual(hits.length, 1);

// 4. Exhaustive DOM security invariant scan (INV-10)
for (const n of doc.allNodes) {
  if (n.isText) continue;
  assert(!["script", "img", "iframe"].includes(n.tagName), "Forbidden tag created: " + n.tagName);
  for (const [k, v] of Object.entries(n.attributes)) {
    assert(!k.toLowerCase().startsWith("on"), "Forbidden event attribute: " + k);
    if (k.toLowerCase() === "href") {
      assert(/^https?:\/\//i.test(v), "Unsafe href attribute: " + v);
    }
  }
}

assert(
  readerContainer.textContent.includes("<script>sec</script>"),
  "XSS text must stay literal text"
);
console.log("NODE_HUB_DOM_XSS_OK nodes=" + doc.allNodes.length);
""",
        encoding="utf-8",
    )

    proc = subprocess.run(
        [
            "node",
            str(node_script),
            str(Path("site/assets/hub_render.js").resolve()),
            str(Path("site/assets/hub_app.js").resolve()),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "NODE_HUB_DOM_XSS_OK" in proc.stdout


def test_repo_live_hub_validate_and_workflow_governance_invariants() -> None:
    """Verify real repo entries, governance docs, split CI concurrency, and non-colliding HTML."""
    root = Path(".")
    report, _, _ = validate_and_compile(root, include_local=False, strict=True)
    assert report.ok, f"Live repo validation errors: {report.errors}"
    assert report.pillar_counts.get("research", 0) >= 1
    assert report.pillar_counts.get("labs", 0) >= 1

    # Required governance & template files
    for rel in (
        "docs/HUB_ARCHITECTURE_AND_RULES.md",
        "config/pillars.yaml",
        ".github/CODEOWNERS",
        ".github/PULL_REQUEST_TEMPLATE.md",
        "research/_TEMPLATE.md",
        "labs/_TEMPLATE/README.md",
        "labs/_TEMPLATE/run.py",
    ):
        assert (root / rel).is_file(), f"Missing required hub asset: {rel}"

    # CI/Pages governance: ci.yml has no top-level paths filter; concurrency groups decoupled
    ci_txt = (root / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "tech-hub validate --strict" in ci_txt
    assert "paths:" not in ci_txt

    radar_wf = (root / ".github/workflows/radar-update.yml").read_text(encoding="utf-8")
    pages_wf = (root / ".github/workflows/deploy-pages.yml").read_text(encoding="utf-8")
    assert "group: radar-state-write" in radar_wf
    assert "uses: ./.github/workflows/deploy-pages.yml" in radar_wf
    assert "group: github-pages-deploy" in pages_wf
    assert "tech-hub build --strict" in pages_wf

    # HTML parity: hub scripts wired & pillar-nav buttons lack .tab-btn (no app.js collision)
    html_txt = (root / "site/index.html").read_text(encoding="utf-8")
    assert "hub_render.js" in html_txt and "hub_app.js" in html_txt
    assert 'class="pillar-btn active" data-pillar="radar"' in html_txt
    assert 'class="tab-btn pillar-btn' not in html_txt
