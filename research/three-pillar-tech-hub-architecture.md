---
title: "多人高速迭代的三支柱技术工作台架构选型（Radar + Research + Labs）"
summary: "围绕高内聚低耦合、零冲突多人协作与零服务器静态托管目标，经六维一手调研与双路独立对抗评审，确立声明式三支柱配置、单文件 Frontmatter、构建期安全 JSON AST 与实验沙盒强隔离方案。"
domains:
  - systems_devtools
  - ai_agent
date: "2026-12-22"
status: published
verdict: "采纳三支柱解耦架构（config/pillars.yaml + tech_hub 安全 AST + 独立实验沙盒）"
confidence: "高置信度（19 份一手证据 + 双独立对抗评审通过）"
authors:
  - mochaoxiong
tags:
  - architecture
  - monorepo
  - uv
  - markdown-ast
  - ci-cd
related_entries:
  - labs/markdown-ast-bench
related_urls:
  - https://docs.astral.sh/uv/concepts/projects/workspaces/
  - https://peps.python.org/pep-0723/
  - https://peps.python.org/pep-0751/
  - https://github.com/executablebooks/markdown-it-py
  - https://github.com/zensical/zensical
  - https://github.com/Pagefind/pagefind
---

# 多人高速迭代的三支柱技术工作台架构选型（Radar + Research + Labs）

> [!NOTE]
> 本报告是 `technology_ai` 从单一「每日趋势雷达」升级为「趋势追踪 + 深度调研 + 开源实验」三支柱研发工作台的完整架构选型记录，也是本仓第一篇按 `HUB-01`～`HUB-08` 规则落盘的实证调研报告。

## 1. 核心目标、主要矛盾与约束优先级

当仓库定位升级为**多人并行迭代**的三支柱平台时，最突出的 4 个工程矛盾依次为：

1. **P0 — 多人同时新增调研/实验时的 Git 合并冲突**：若手工维护集中索引文件或共用根锁文件，并行 PR 必然反复冲突。
2. **P1 — 开源实验重依赖与每日趋势采集的互相拖累**：实验常引入 `torch`、推理框架或 Node 工具，而现有 `src/tech_radar/` 仅依赖 6 个轻量包且每日自动跑云端采集与 12 条不变量守门。
3. **P2 — 零服务器部署与双端一致体验**：需同时支持 GitHub Pages（合并 PR 秒级上线）与 Windows 本机原生托盘 `127.0.0.1:8787` 离线预览，不引入重型后台或强锁死平台。
4. **P3 — 前端零 XSS 红线与公开/私密硬隔离**：沿用 `INV-10`（全站零 `innerHTML`、零动态 `<script>`/`<img>`/`<iframe>`）与 `INV-11`（公开 Git 历史绝不混入私密调研、密钥或大体积权重）。

## 2. 六维全景对比与核心实证

### 2.1 实验依赖隔离：`uv` 独立项目 + PEP 723 vs `uv` 统一 Workspace

| 维度 | 每个实验独立 `pyproject.toml` / PEP 723（采纳） | `uv` 根目录统一 Workspace（淘汰） | 未来观察（PEP 751） |
| :--- | :--- | :--- | :--- |
| 冲突依赖支持 | **完全隔离**：Lab A 与 Lab B 可装任意互斥版本 | **不可行**：`uv` 官方明确文档指出 Workspace 共用单一 `uv.lock`，不适合依赖冲突或独立虚拟环境场景 | `pylock.toml`（PEP 751，2025-03 正式标准）提供跨工具锁文件互操作 |
| 多人 PR 冲突 | **零冲突**：不碰根 `pyproject.toml` 与 `uv.lock` | **高冲突**：所有实验改动都争抢根 `uv.lock` | 各实验目录独立管理，零冲突 |
| 多语言扩展 | 原生兼容 `package.json` / `Cargo.toml` / `Dockerfile` | 仅限 Python 且强绑定根环境 | Python 生态标准化补充 |

### 2.2 文档与展示引擎：薄 Python AST 编译 vs SSG（Astro / VitePress / MkDocs / Zensical）

| 鉴别维度 | `tech_hub` + `markdown-it-py` 安全 AST（采纳） | Astro Starlight / VitePress（备选） | Material for MkDocs / Zensical（淘汰/观察） |
| :--- | :--- | :--- | :--- |
| 生态健康度（2026-12 实测） | `markdown-it-py` v4.4.0（MIT，100% CommonMark，0 天前更新） | Astro 7.5.3（64.8k★）/ VitePress v2-alpha（18.6k★） | Material for MkDocs 官方宣告 **2027-05-05 EOL**；继任者 Zensical 尚处 `v0.1.7` |
| 运行链与主题一致性 | **零 Node 构建**，复用现有 `site/` CSS 变量、深浅色与托盘预览 | 引入 Node/TS 第二构建链，界面割裂成两套站点 | 同样引入独立构建产物与双套导航体验 |
| `INV-10` 零 `innerHTML` 合规 | **原生达标**：构建期编译强类型 JSON 块，前端仅用 `createElement` + `textContent` | 默认生成静态 HTML，与现有单页 `TechPulse` 难以无缝融合 | 需 iframe 或独立子路径跳转 |
| 未来迁移成本 | **极低**：源文档为标准单文件 YAML Frontmatter Markdown，随时可无损迁往 Astro / Zensical / MyST-MD | 迁回困难（若混入 MDX/Vue 专属语法） | 兼容 MkDocs 语法 |

## 3. 独立对抗评审揪出的 5 个关键隐蔽坑（已全部根治）

在正式写代码前，通过两路无历史上下文的独立评审代理（架构敌对评审 + YAGNI 极简审计）发现了 5 个高危隐患并全部落入正式设计：

1. **GitHub Actions 并发锁驱逐每日采集**：若 PR 合并发版与每日 07:30 雷达采集共用 `github-pages-deploy` 并发组，连续 2 次 PR 合并会直接取消挂起中的每日采集。**解法**：拆分为 `radar-state-write`（仅雷达）与 `github-pages-deploy`（统一无状态 Pages 组装）两个并发域。
2. **跟踪目录内 `visibility: local` 仍会泄露进公开 Git 历史**：仅在 JSON 构建时过滤无法防止源码留在 Git 仓。**解法**：跟踪目录强制 `visibility: public`，私密内容只允许存放在 `.gitignore` 忽略的 `/local/`，且 CI 环境下禁用 `--include-local`。
3. **顶层 `ci.yml paths:` 过滤导致分支保护死锁**：PR 只改文档时跳过必检项会永久卡死。**解法**：保持单一常驻高速 `ci.yml`（全量校验 + 测试 < 30 秒）。
4. **双文件 `meta.yaml + report.md` 的协作摩擦**：GitHub 网页端无法自动渲染目录预览且易产生元数据漂移。**解法**：统一采用单文件 YAML Frontmatter（仅 3 个必填项：`summary`、`domains`、`date`），自动推断 `slug` 与 `# H1`。
5. **820px 窄屏顶栏溢出与 `markdown-it-py` 隐式依赖**：顶栏若平铺 6 个 Tab 在 820px 必然换行溢出；`MarkdownIt("gfm-like")` 会因缺少 `linkify-it-py` 报错。**解法**：顶栏只放一级支柱（反而比旧版更窄 43px），雷达 4 视图下沉为子导航栏；编译器显式采用 `MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])`。

## 4. 推翻前提与未来演进接口（Watch）

- **何时切换 Astro Starlight**：若未来语料超过 500 篇且明确需要交互式 MDX 组件或多语言 i18n 门户，可直接在现有单文件 Frontmatter Markdown 上无缝切换。
- **何时接入 Pagefind**：当前按 `index.json` 轻索引 + `?h=<hash>` 按需懒加载单篇 AST，若 `index.json` 超过 500 KB（约 200+ 篇），在前端检索层接入静态 WASM 引擎 Pagefind（v1.6.0，MIT）。
- **何时评估 MyST-MD / Quarto**：若深度调研未来需要 BibTeX 引文图谱或可执行计算报告，可在 `research/` 目录契约之后替换编译器。

## 5. 一手参考来源与对应实测

- [uv Official Docs — Workspaces](https://docs.astral.sh/uv/concepts/projects/workspaces/)（2026-12-22 核实）
- [PEP 723 — Inline script metadata (Final)](https://peps.python.org/pep-0723/)
- [PEP 751 — pylock.toml (Final)](https://peps.python.org/pep-0751/)
- [OWASP DOM based XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
- [executablebooks/markdown-it-py (v4.4.0, MIT)](https://github.com/executablebooks/markdown-it-py)
- [squidfunk/mkdocs-material EOL Notice](https://github.com/squidfunk/mkdocs-material/blob/HEAD/README.md) & [zensical/zensical](https://github.com/zensical/zensical)
- [Pagefind/pagefind (v1.6.0, MIT)](https://github.com/Pagefind/pagefind)
- [Potvin & Levenberg, CACM 2016 — Why Google Stores Billions of Lines of Code in a Single Repository](https://doi.org/10.1145/2854146)
- [Parnas, CACM 1972 — On the Criteria To Be Used in Decomposing Systems into Modules](https://doi.org/10.1145/361598.361623)
