# TechPulse Hub 三支柱架构与多人协作硬规则 (`HUB_ARCHITECTURE_AND_RULES.md`)

> 本文件是 `technology_ai` 升级为 **三支柱研发工作台（趋势追踪 Radar + 深度调研 Research + 开源实验 Labs）** 后的强制架构契约与多人协作规范。
> 任何人在本仓库新增调研、实验、代码或新支柱时，必须严格遵守以下规则；所有核心约束均有自动化校验与 CI 守门。

---

## 一、定位、主要矛盾与目标优先级

### 1. 仓库新定位（三大业务支柱）
1. **趋势追踪 (`Radar`，已有，保持不变)**：每日自动扫描全网最新、飙升与跨平台热议动态（广度输入），守住既有 12 条不变量（`INV-01`～`INV-12`）。
2. **深度调研 (`Research`，新增)**：围绕具体方向或技术难题，对最新、最火、最主流技术方案做系统调研、横向对比与高置信度结论沉淀（深度分析）。
3. **开源实验 (`Labs`，新增)**：针对有价值的开源库、模型或工具，构建隔离、可复现的最小代码实验与实测基准，输出真实参数、对比数据与踩坑记录（动手验证）。

三者形成自然的研发流：**趋势发现 → 深度调研 → 动手实验**，但**彼此不强绑定**——任何成员都可直接新建调研或直接新建开源实验。

### 2. 主要矛盾与优先级排序（冲突时按此顺序裁决）
1. **P0 — 多人高频并行迭代零冲突**：多位贡献者同时提交调研报告或开源实验时，绝不能因为手工改同一个索引文件、同一个 `uv.lock` 或同一个 140KB 前端大文件而频繁 Git 冲突。
2. **P1 — 实验重依赖隔离与趋势系统零破坏**：实验环境允许任意 Python/Node/Rust/ML 依赖，绝不能污染根目录 `pyproject.toml` / `uv.lock`、拖慢 CI 或破坏每日 07:30 趋势采集与发布。
3. **P2 — 极简可扩展与开放格式抗锁死**：纯 Markdown + YAML Frontmatter + Git，零后端服务器、零 Node 构建链；未来新增第 4 个支柱（如架构决策库 `adrs/` 或基准库 `benchmarks/`）只需改配置不改核心代码。
4. **P3 — 前端零 XSS 安全与公开/私密硬隔离**：沿用 `INV-10`（零 `innerHTML`、零动态 `<script>`/`<img>`/`<iframe>`）与 `INV-11`（公开仓绝不混入私密/密钥/大体积权重文件）。

---

## 二、技术选型调研结论与横向对比（2026-12-22 实证）

本次架构升级经过六维技术调研（官方文档、最佳实践、GitHub 实测健康度、社区信号、同行评审软件工程论文、未来演进）及双路无历史上下文独立对抗评审（`egm-design` + `egm-zoom-out`），结论如下：

| 架构问题 | 最终采纳方案（Adopt） | 淘汰方案与实证淘汰原因 | 未来演进预留（Watch） |
| :--- | :--- | :--- | :--- |
| **实验依赖隔离** | **每个实验独立依赖**：`labs/<slug>/` 自带独立 `pyproject.toml`、PEP 723 单文件内联脚本（`# /// script`）或多语言 manifest（`package.json`/`Cargo.toml`/`Dockerfile`），与根目录彻底隔离 | **淘汰 `uv` 根 Workspace 统一锁文件**：`uv` 官方文档明确指出 Workspace 共享单一 `uv.lock`，不适用于成员间存在依赖版本冲突或需要独立虚拟环境的场景 | **PEP 751 (`pylock.toml`)**（2025-03 正式标准），后续按需支持跨工具锁文件导出 |
| **内容元数据格式** | **单文件 YAML Frontmatter**（`research/<slug>.md` 或 `<slug>/README.md`；`labs/<slug>/README.md`），仅需 3 个必填项（`summary`/`domains`/`date`），`slug` 与 `# H1` 自动推断 | **淘汰 `meta.yaml` + `report.md` 双文件拆分**：双文件易漂移、GitHub 网页端无法自动渲染目录预览、Web 端新建 PR 步骤翻倍 | 100% 兼容 Obsidian / GitHub / Astro / VitePress / Zensical，零迁移成本 |
| **展示与文档编译** | **薄 Python 编译引擎 (`src/tech_hub`) + 预编译安全 JSON AST**：构建期用 `markdown-it-py`（MIT，`commonmark` + `table` + `strikethrough`，`html=False`）编译为强类型 JSON 块，前端纯 DOM `createElement`/`textContent` 渲染 | **淘汰 Material for MkDocs**（官方 README 已宣告 2027-05-05 EOL）；**暂不采纳 Zensical**（仍处 `v0.1.7` 早期）；**暂不采纳 Astro/VitePress 双栈**（引入 Node 构建链并割裂现有 `TechPulse` 主题与托盘本地预览） | 语料超 200 篇接入 **Pagefind** 静态 WASM 搜索；如需 BibTeX/可执行报告可迁移 **MyST-MD / Quarto**；实验笔记优先 `.py` / **Marimo** |
| **多人协作与发版** | **目录/文件即条目 + 声明式 `config/pillars.yaml` + 双并发域发布**：`radar-data` 只存雷达每日产物，`deploy-pages.yml` 合并 `main` + `radar-data` 秒级发版 | **淘汰单一并发锁与顶层 `ci.yml paths:`**：单并发锁会导致高频 PR 合并驱逐每日 07:30 雷达定时任务；顶层 `paths:` 会造成分支保护必检项永久卡死 | 随团队扩大可按目录细分 `.github/CODEOWNERS` |

---

## 三、严格遵从的 8 条架构与协作硬规则（`HUB-01` ～ `HUB-08`）

### `HUB-01`：零冲突文件即条目 + 声明式支柱注册
- 每篇深度调研是一个独立文件 `research/<slug>.md`（纯文本文档首选）或独立目录 `research/<slug>/README.md`（附带轻量数据/脚本时使用）；两类形式禁止出现同名 `slug`。
- 每个开源实验是一个独立目录 `labs/<slug>/`，以 `labs/<slug>/README.md` 为入口文档。
- **严禁任何人手工编辑全站目录索引文件**；`site/data/hub/` 下的全部 JSON 均由 `tech-hub build` 自动扫描并原子重建，且保持 `.gitignore` 不提交到 `main` 分支。
- 支柱列表统一声明在 [config/pillars.yaml](file:///d:/github_code/technology_ai/config/pillars.yaml)。未来新增第 4 个支柱只需追加 6 行 YAML + 模板 + `CODEOWNERS`，**零修改 Python 核心代码、零修改 `site/index.html`、零修改前端 JS**。

### `HUB-02`：极简开放 Frontmatter 契约（2 分钟可上手）
- 所有条目使用标准 YAML Frontmatter（文件顶部 `--- ... ---`），**仅 3 个必填字段**：
  - `summary`：一句话核心结论或摘要（10～220 字）。
  - `domains`：1～3 个领域 ID，必须是 [config/domains.yaml](file:///d:/github_code/technology_ai/config/domains.yaml) 中的有效键（全仓唯一分类真源）。
  - `date`：发布或主更新日期（`YYYY-MM-DD`）。
- 自动推断字段：`slug` 取自文件名/目录名（仅允许小写字母、数字、连字符 `^[a-z0-9][a-z0-9-]*$`）；若未写 `title`，自动取正文第一个 `# H1` 标题。
- 常用可选字段：`status`（默认 `published`；`draft` 自动跳过构建；`archived` 归档）、`authors`、`tags`、`verdict`、`confidence`（调研）、`maturity`、`stack`、`run_cmd`、`ci_smoke`（实验）、`related_entries`（如 `["labs/markdown-ast-bench"]`，校验器强制检查 0 死链）、`related_urls`（外部项目/论文 URL，自动规范化）。
- 下划线开头的文件或目录（如 `_TEMPLATE.md`、`_TEMPLATE/`）自动被扫描器忽略，作为多人复制样板。

### `HUB-03`：高内聚低耦合的代码边界（严格零跨包导入）
- `src/tech_radar/` **只管趋势追踪**，不引入任何调研/实验代码，所有历史快照契约（`RadarBundle.schema_version == 1`）与 12 条不变量保持不变。
- `src/tech_hub/` **严禁 `import tech_radar`**（由自动化单元测试静态扫描守门）；两者唯一共享的是纯声明式配置 `config/domains.yaml`。
- 前端按支柱隔离：原有 `site/assets/app.js` 与 `radar.js` 继续只负责「趋势追踪」；新增模块独立拆分为 `site/assets/hub_render.js`（安全 AST 渲染器）与 `site/assets/hub_app.js`（支柱路由与列表/阅读器），通过 `site/data/hub/index.json` 独立启动——**即使本地还没跑过 `tech-radar run`（缺少 `manifest.json`），贡献者也能直接预览 `#/research` 和 `#/labs`**。

### `HUB-04`：开源实验沙盒强隔离与可复现规范
- `labs/<slug>/` **严禁修改根目录 `pyproject.toml` 或 `uv.lock`**。
- 每个实验目录必须满足以下至少一项可执行声明（由 `tech-hub validate` 强制校验）：
  1. 独立的 `pyproject.toml`（通过 `uv run --directory labs/<slug> ...` 独立运行）；
  2. 包含 PEP 723 内联依赖块（`# /// script`）的 `.py` 文件（通过 `uv run labs/<slug>/<script>.py` 一键隔离运行）；
  3. 独立多语言清单（`package.json` / `Cargo.toml` / `Dockerfile` / `Makefile`）；
  4. 或在 Frontmatter 中明确声明 `run_cmd` 复现命令。
- **Notebook 政策**：优先写纯 `.py`（PEP 723 或 Marimo 响应式脚本）；若确需 `.ipynb`，提交前必须清空全部输出单元格，`tech-hub validate` 会直接拦截含非空 `outputs` 的 `.ipynb`。
- **防仓库膨胀红线**：`research/` 与 `labs/` 下任何被 Git 跟踪的文件单文件上限 **2 MB**，且严禁提交模型权重、压缩包与大数据集（`.gguf`/`.safetensors`/`.onnx`/`.pt`/`.pth`/`.ckpt`/`.h5`/`.bin`/`.parquet`/`.zip`/`.7z`/`.tar.gz`/`.whl`）。

### `HUB-05`：公开与本地私密硬隔离（防误泄露进 Git 历史）
- Git 跟踪目录（`research/`、`labs/`）**只允许公开内容**：若任何跟踪条目声明了 `visibility != "public"`，`tech-hub validate --strict` 直接报错阻断，防止私密文档混入公开 Git 历史。
- 涉及公司产线、内部评估或私人数据的调研与实验，**只能存放在被 `.gitignore` 忽略的 `/local/research/` 与 `/local/labs/` 目录**。
- `tech-hub build` 默认只构建公开内容；本地预览时可通过 `tech-hub build --include-local` 同时加载 `/local/`（网页自动显示「仅本机私密」标签）；若检测到 `CI=true` 或 `GITHUB_ACTIONS=true`，传入 `--include-local` 会直接抛致命错误中止构建。
- 所有公开条目自动过密钥与隐私红线扫描（拦截 `TECH_RADAR_LLM_API_KEY`、`OPENAI_API_KEY`、`X_BEARER_TOKEN`、`sk-`、`ghp_`、`github_pat_`、`AKIA`、`BEGIN ... PRIVATE KEY`、`personal_finance` 及提交的 `.env` 文件）。

### `HUB-06`：构建期安全 AST 与确定性交付
- Python 构建器使用 `MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])` + `SyntaxTreeNode` 白名单遍历（最大嵌套深度 16），输出带 `schema_version: 1`、`ast_version: 1` 的 JSON 块树；自动剔除 Markdown 中的 HTML 注释，并将表格单元格内的 `<br>` 规范化为换行节点。
- 前端渲染器 `hub_render.js` 严格遵守 `INV-10`：**零 `innerHTML`、零动态 `<script>`/`<img>`/`<iframe>`、零 `on*` 事件属性**；所有 `<a href>` 经 Python 与 JS 双重校验仅放行 `http://`/`https://`；文内目录跳转使用 `<button type="button">` + `scrollIntoView()`；Markdown 图片安全降级为附图引用块，彻底杜绝 `.svg` 同源存储型 XSS。
- 每次 `tech-hub build` 必须先清空并原子替换 `site/data/hub/`（杜绝已删文档残留），输出按 slug/键确定性排序，并为每篇文档附带 8 位 SHA-256 `content_hash`，前端按 `?h=<hash>` 懒加载正文解决 GitHub Pages 缓存陈旧问题；单篇编译后 JSON 上限 `512 KB`。

### `HUB-07`：无死锁 CI 与双并发域秒级发布
- `.github/workflows/ci.yml` 不设顶层 `paths:` 过滤（防止 GitHub 分支保护必检项永久挂起），每次 PR 均快速执行：`ruff`、`tech-hub validate --strict`、`tech-hub build`、`node --check` 全部前端脚本、`pytest -v`（含雷达与 Hub 双套 Node DOM XSS 检查），并输出可读 PR 摘要到 GitHub Job Summary。
- `radar-data` 分支只负责保存每日雷达产物（`state/metrics_checkpoint.json`、`site/data/manifest.json`、`site/releases/`、`reports/daily/`），绝不混存 `site/data/hub/`。
- `radar-update.yml` 独占并发组 `radar-state-write`，采集提交后通过 `workflow_call` 触发统一无状态的 `deploy-pages.yml`（独占 `github-pages-deploy` 并发组）。成员向 `main` 合并新调研或实验后，`deploy-pages.yml` 自动拉取 `main` + `radar-data` 最新雷达数据 + 运行 `tech-hub build --strict` 并在 1 分钟内上线 Pages，且绝不驱逐每日雷达定时采集。

### `HUB-08`：2 分钟极速贡献流程与扩展第 4 支柱步骤
- **新增一篇深度调研（< 2 分钟）**：
  1. 复制 `research/_TEMPLATE.md` 为 `research/<你的-slug>.md`（或用 `uv run tech-hub new research <slug>`）；
  2. 填写 `summary`、`domains`、`date` 和正文；
  3. 运行 `uv run tech-hub validate --strict && uv run tech-hub build --include-local`，浏览器打开 `http://127.0.0.1:8787/#/research/<slug>` 验收后提 PR。
- **新增一个开源实验（< 2 分钟）**：
  1. 复制 `labs/_TEMPLATE/` 为 `labs/<你的-slug>/`（或用 `uv run tech-hub new labs <slug>`）；
  2. 在目录内放入独立 `pyproject.toml` 或 PEP 723 脚本，记录实测数据到 `README.md`；
  3. 用 `uv run labs/<slug>/run.py`（或 `--directory`）本地实测通过后，跑 `uv run tech-hub validate --strict` 提 PR。
- **未来扩展第 4 个支柱（3 步零核心代码改动）**：
  1. 在 `config/pillars.yaml` 追加 6 行新支柱配置；
  2. 新建 `<dir>/_TEMPLATE.md`；
  3. 在 `.github/CODEOWNERS` 与 `.github/workflows/deploy-pages.yml` 的 `paths` 中追加 `<dir>/**`。
