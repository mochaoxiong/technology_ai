---
title: "markdown-it-py 构建期安全 AST 编译与 XSS 拦截基准实验"
summary: "以 PEP 723 独立脚本验证 markdown-it-py（commonmark + table + strikethrough，html=False）的解析吞吐、嵌套深度防护与典型 DOM-XSS 攻击载荷中和效果。"
domains:
  - systems_devtools
date: "2026-12-22"
status: published
maturity: "可复现基准"
stack:
  - Python 3.12
  - markdown-it-py
  - uv (PEP 723)
run_cmd: "uv run labs/markdown-ast-bench/bench.py"
authors:
  - mochaoxiong
tags:
  - markdown
  - security
  - xss
  - benchmark
  - pep-723
related_entries:
  - research/three-pillar-tech-hub-architecture
related_urls:
  - https://github.com/executablebooks/markdown-it-py
  - https://peps.python.org/pep-0723/
---

# markdown-it-py 构建期安全 AST 编译与 XSS 拦截基准实验

> [!TIP]
> 本实验演示 **HUB-04 沙盒隔离范式**：依赖仅声明在 `bench.py` 顶部的 PEP 723 `# /// script` 注释块中，无需改根目录 `uv.lock`，任何协作者一条 `uv run` 命令即可原样复现。

## 1. 实验目标与验证项

验证在「零 `innerHTML`、零 Node 构建链」约束下，采用 `markdown-it-py` 的 `commonmark` 预设加 `table` / `strikethrough` 扩展编译安全 JSON 块树是否满足以下 3 个工程门槛：

1. **零额外隐式依赖**：确认不使用 `"gfm-like"` 时无需安装 `linkify-it-py`。
2. **吞吐满足多人高速构建**：100 篇中等体量技术研报（每篇约 4 KB 含表格、代码块与列表）总编译耗时 < 1 秒。
3. **XSS 载荷 100% 静态中和**：确认 `<script>`、`javascript:` 链接、`onerror` HTML 属性与 `<!-- 注释 -->` 均无法以可执行形式进入 AST。

## 2. 一键复现命令

```bash
uv run labs/markdown-ast-bench/bench.py
```

## 3. 实测结论摘要

| 验证维度 | 测试样本 | 实测结果 | 工程结论 |
| :--- | :--- | :--- | :--- |
| 预设兼容性 | `MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])` | **无需 `linkify-it-py`**，表格与删除线正常解析 | 彻底避开 `gfm-like` 的 `ModuleNotFoundError` 陷阱 |
| 编译吞吐 | 100 次含表格/代码块/列表样本解析（本机实测） | **总计 48.18 ms（单篇 0.482 ms）** | 轻松满足 CI 秒级校验与本地离线秒刷 |
| 安全中和 | `<script>alert(1)</script>`、`[x](javascript:alert(1))`、`![p](x.svg)` | `html=False` 拦截原始标签；链接白名单剔除 `javascript:`；图片降级为纯文本引用 | 与 `INV-10` 零 `innerHTML` / 零动态 `<img>` 完全一致 |

## 4. 关键踩坑记录

- **不要使用 `MarkdownIt("gfm-like")`**：该预设默认开启 `linkify` 规则，若未显式安装 `linkify-it-py` 会直接抛出 `ModuleNotFoundError`。
- **优先遍历 `SyntaxTreeNode`**：`md.parse()` 返回的是扁平的 `*_open` / `*_close` Token 序列，手写栈状态机极易在嵌套列表或表格单元格内丢节点；使用内置 `markdown_it.tree.SyntaxTreeNode` 可大幅简化代码并避免嵌套错位。
- **HTML 注释与表格内 `<br>`**：`html=False` 会把 `<!-- todo -->` 原样当普通文本输出，需在解析前（代码块之外）做一次轻量预处理剔除注释并将表格中的 `<br>` 转为换行节点。
