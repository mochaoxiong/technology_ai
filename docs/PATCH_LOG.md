# TechPulse Radar 补丁与全局演进账本 (`PATCH_LOG.md`)

> **记录纪律**：按时间倒序追加。每一次功能修复、规则调整或体验升级都必须留下可追溯记录（触发问题 → 查证根因 → 全局审视与通用解法 → 核对未破旧规则 → 守门测试 → 遗留边界），避免“前面补了、后面忘掉或改坏”。

---

## 2026-12-22 — 升级为「趋势追踪 + 深度调研 + 开源实验」三支柱低耦合架构（多人高速迭代版）
- **触发需求**：用户重新定位仓库，保持现有「趋势追踪」不变，扩展「深度调研 (`Research`)」与「开源实验 (`Labs`)」两大支柱，要求高内聚、低耦合、简单可扩展、支持多人快速并行更新，并以高置信度实证对比选型并沉淀为严格规则文档。
- **调研实证与双路对抗评审**：
  - 完成六维一手调研并通过 `validate_research.py` 确定性校验（19 份一手证据，覆盖 `uv` 官方 Workspace 边界、PEP 723/751、Material for MkDocs 2027-05 EOL 与 Zensical/Astro/VitePress、`markdown-it-py` v4.4.0、OWASP DOM XSS、GitHub CODEOWNERS/Actions、Pagefind 与 ACM/IEEE 模块化论文）。
  - 经两位无历史上下文独立子代理（`egm-design` + `egm-zoom-out`）对抗审计，提前根治 6 个隐蔽工程陷阱：双分支 Pages 并发锁驱逐每日采集、`visibility: local` 进公开 Git 历史泄漏、顶层 `ci.yml paths:` 分支保护死锁、`meta.yaml` 双文件漂移、`markdown-it-py("gfm-like")` 缺 `linkify-it-py`、以及 820px 窄屏 6 Tab 溢出与 `.tab-btn` 选择器冲突。
- **全局架构与改动**：
  - **规则沉淀**：新增 [docs/HUB_ARCHITECTURE_AND_RULES.md](HUB_ARCHITECTURE_AND_RULES.md)（锁死 `HUB-01`～`HUB-08`），同步更新 [AGENTS.md](../AGENTS.md)、[docs/ARCHITECTURE_INVARIANTS.md](ARCHITECTURE_INVARIANTS.md)（新增 `INV-13`～`INV-18`）、[.github/CODEOWNERS](../.github/CODEOWNERS)、[.github/PULL_REQUEST_TEMPLATE.md](../.github/PULL_REQUEST_TEMPLATE.md) 与锚定 [.gitignore](../.gitignore)。
  - **薄聚合层（零跨包耦合）**：新增 [config/pillars.yaml](../config/pillars.yaml)（声明式支柱注册，扩第 4 支柱零改代码）与 `src/tech_hub/`（[models.py](../src/tech_hub/models.py)、[ast_compiler.py](../src/tech_hub/ast_compiler.py)、[builder.py](../src/tech_hub/builder.py)、[cli.py](../src/tech_hub/cli.py)），更新 [pyproject.toml](../pyproject.toml) 注册 `tech-hub` CLI 与 `markdown-it-py>=3.0`。
  - **模板与首批实证内容**：新增 [research/_TEMPLATE.md](../research/_TEMPLATE.md)、[labs/_TEMPLATE/](../labs/_TEMPLATE/)、首篇架构选型深度调研 [research/three-pillar-tech-hub-architecture.md](../research/three-pillar-tech-hub-architecture.md) 与首篇 PEP 723 隔离基准实验 [labs/markdown-ast-bench/](../labs/markdown-ast-bench/)（实测 100 篇 48.18 ms）。
  - **前端解耦与 CI 双并发域**：新增纯 DOM 零 `innerHTML` / 零动态 `<img>` 的 [site/assets/hub_render.js](../site/assets/hub_render.js) 与独立启动/Hash 路由的 [site/assets/hub_app.js](../site/assets/hub_app.js)，升级 [site/index.html](../site/index.html) 顶栏为一级支柱切换（雷达 4 视图下沉为子导航栏，零侵入 `app.js`）；拆分 [.github/workflows/radar-update.yml](../.github/workflows/radar-update.yml)（`radar-state-write`）与 [.github/workflows/deploy-pages.yml](../.github/workflows/deploy-pages.yml)（`github-pages-deploy`），加固 [.github/workflows/ci.yml](../.github/workflows/ci.yml)，并为 [scripts/run_daily.ps1](../scripts/run_daily.ps1) 与 [scripts/tray_app.ps1](../scripts/tray_app.ps1) 增加离线索引刷新。
- **核对未破旧规则**：`src/tech_radar/` 零修改，既有 63 项雷达/安全/不变量测试 100% 保持绿灯。
- **守门测试**：新增 [tests/test_tech_hub.py](../tests/test_tech_hub.py)（含零跨包导入静态 AST 检查、第 4 支柱 0 代码扩展、公开/私密硬墙、大文件与未清空 `.ipynb` 拦截、确定性原子构建与无僵尸残留、以及真实 Node DOM XSS 校验）。
- **遗留边界**：语料超 200 篇时按预设接口接入 Pagefind 静态搜索；如需内联本地 PNG 图表，按需在 `INV-10` 下启用同源栅格白名单并保持严禁 `.svg`。

---

## 2026-12-22 — 建立仓库级全局审视制度与补丁文档账本（本次提交）
- **触发问题**：用户反馈看不懂技术化的修复说明，且指出不能靠反复打补丁，必须把每次改动落盘记录，每次提问题都要做全局审视、持续进步。
- **根因诊断**：仓库根目录缺少跨工具规则文件 `AGENTS.md` 与结构化演进文档，导致历史设计决策散落在对话和 git log 中，`README.md` 仍停留在早期 16 路 RSS 与旧领域名状态。
- **全局审视与改动**：
  - 新增 [AGENTS.md](AGENTS.md)：固化 6 步强制审视流程（读账本 → 查真数 → 6 层横扫 → 补回归测试 → 双端实测 → 落盘文档）与项目硬红线。
  - 新增 [docs/ARCHITECTURE_INVARIANTS.md](docs/ARCHITECTURE_INVARIANTS.md)：汇总当前真实系统全景与 12 条已锁死不变量（`INV-01`～`INV-12`）。
  - 新增本账本 [docs/PATCH_LOG.md](docs/PATCH_LOG.md)，回补全部历史关键修复。
  - 更新 [README.md](README.md) 使其与 34 路 RSS、8 大真实频道及 Windows 原生托盘现状一致。
- **守门测试**：`tests/test_system_invariants.py::test_governance_docs_present_and_up_to_date`。
- **遗留边界**：当前仍在与用户确认下一阶段架构路线（保持 \$0 改为「高热默认放行 + 透明误杀清单」，还是接入小模型/Ollama 当总编辑）。

---

## 2026-12-22 (`181f8a9`) — 新开源模型生态热度、连字符品牌热词归并、对话模型自动分类与检查点 80% 软压缩
- **触发问题**：用户询问“怎么没有最近火起来的 `Muse`？”。
- **查证根因**：本机已抓到 13 条 Meta Muse 记录，但被 4 处通用规则漏洞压到第 2 页或拦掉：
  1. `boards.py` 算模型热度只看总赞数，未计入社区衍生量化数（`variant_count=7`）和 HF 实时趋势分（`1149`）；`Rising` 同分时拿原始星数和赞数直接比大小；
  2. `topics.py` 把连字符型号 `Muse-Glimmer-1.5` 当单一词处理，与 `Muse Spark`、`Muse` 无法跨平台汇聚，同时泛词 `Finance` 占了热议位；
  3. `classifier.py` 仅靠旧模型白名单归入「基础大模型」，漏掉带 `conversational` 标签的新多模态大模型；
  4. `grounding.py` 缺少 `Meta Muse` / `Opus` / `Sonnet` 锚点，拦截了 460 赞的 HN 帖；免费机翻误译 `Meta Spies on Muse` 和 `Opus 5.6 / Sonnet 5.6`。
- **全局审视与改动**：
  - [src/tech_radar/process/boards.py](src/tech_radar/process/boards.py)：规范模型衍生生态与 HF 趋势分加成（上限可控）；`Rising` 改按各平台基准倍率做同分排序。
  - [src/tech_radar/process/topics.py](src/tech_radar/process/topics.py)：提取连字符模型名时同步归并到非泛词大写品牌词根（顺带自动聚出 `# Muse` 与 `# Nemotron`）；屏蔽 `Finance`/`Banking` 等泛行业词。
  - [src/tech_radar/process/classifier.py](src/tech_radar/process/classifier.py)、[src/tech_radar/process/grounding.py](src/tech_radar/process/grounding.py)、[config/domains.yaml](config/domains.yaml)：带 `conversational` 标签的非纯视觉模型自动归入「基础大模型」；补齐相关锚点与领域词。
  - [src/tech_radar/adapters/translator.py](src/tech_radar/adapters/translator.py)、[src/tech_radar/storage/checkpoint.py](src/tech_radar/storage/checkpoint.py)、[src/tech_radar/process/audit.py](src/tech_radar/process/audit.py)：修 `Meta/Muse` 与 `Opus/Sonnet` 误译；检查点超过 80% 时提前触发 Tier 1 压缩（实测从 1.80 MB 压回 1.61 MB）；同步校准 `audit.py` 的技术锚点检查。
- **核对未破旧规则**：`test_eight_pillar_edge_ai_taxonomy_and_cybersecurity_exclusion`（纯视觉模型与网络安全屏蔽）、`Anna's Archive` 拦截、62 项全量测试全绿。
- **守门测试**：`test_system_invariants.py::test_new_model_family_ecosystem_scoring_topic_convergence_and_llm_classification`。
- **遗留边界**：在零 LLM 模式下，免费机翻遇到未来全新的双关英文产品名仍可能偶发字面直译，需靠路线 A/B 架构升级根治。

---

## 2026-12-21 (`6347846`, `ce1e952`) — Windows 原生零依赖系统托盘接管本地服务
- **触发问题**：用户希望有右下角托盘图标，能直观看到状态、一键打开本地页面并干净退出本地服务。
- **查证根因**：原 `TechPulseRadarServer` 以隐藏计划任务静默常驻，用户无界面入口也无法干净停止；且实测发现用户本机传统 `Startup` 目录被系统重定向到 `C:\ProgramData\Venlnk`，命令行直接启动子进程会被 Windows Job Object 随终端退出回收。
- **全局审视与改动**：
  - 新增 [scripts/tray_app.ps1](scripts/tray_app.ps1)、[scripts/launch_tray.vbs](scripts/launch_tray.vbs)、[scripts/techpulse.ico](scripts/techpulse.ico)：基于 Windows 内置 `NotifyIcon`（零新增 Python 依赖），单实例 Mutex 防多开、双击打开、右键支持立即更新/重启/看日志/自启开关/退出同时停 8787 服务。
  - 修改 [scripts/install_windows_tasks.ps1](scripts/install_windows_tasks.ps1)：移除旧 `TechPulseRadarServer` 任务，改为标准 `HKCU\...\Run\TechPulseRadarTray` 开机自启 + 开始菜单快捷方式 + 通过 `explorer.exe` 脱离终端进程组持久拉起；保留每日 `08:00` 独立的 `TechPulseRadarDaily` 计划任务。
- **核对未破旧规则**：PowerShell 5.1 兼容（禁用 `.Kill($true)` 重载）、`-Stop` 仅按 PID 文件精确定位不误杀其他终端。
- **守门测试**：`test_system_invariants.py::test_windows_tray_assets_and_ps51_compat` + 本地启停/防多开/重启与浏览器实测。

---

## 2026-12-19 (`8c4f760`, `192c4ba`) — 全链路独立盲测体检、系统性根治与自动质检门禁
- **触发问题**：用户要求整体全面审视，不要总反复打补丁。
- **查证根因**：拉起独立架构审计子代理与独立浏览器 QA 盲测后，一次性定位出 5 大类系统性缺陷：检查点逼近 2 MB 上限且后两档压缩死代码、连接池并发关闭竞态、官方论坛错标成 `HN`、GitHub Release 刷假 `rss +0 pts` 共振、`Anna's Archive` 借热词和关联讨论钻进首页、正文抓取失败污染 72h 缓存、820px 窄屏顶栏溢出并遮挡侧边栏、弹出菜单不自动收起、权重按钮误改默认排序、雷达标签压住圆点、深色模式白底控件与光源表未全汉化。
- **全局审视与改动**：
  - 后端稳定性：[checkpoint.py](src/tech_radar/storage/checkpoint.py)、[http_fetch.py](src/tech_radar/adapters/http_fetch.py)、[scoring.yaml](config/scoring.yaml)（核心源门槛 3→5/7）、[radar-update.yml](.github/workflows/radar-update.yml)（SQLite 缓存 + 统一并发锁）、[deploy-pages.yml](.github/workflows/deploy-pages.yml)、[run_daily.ps1](scripts/run_daily.ps1)。
  - 榜单与语义：[boards.py](src/tech_radar/process/boards.py)、[identity.py](src/tech_radar/process/identity.py)、[grounding.py](src/tech_radar/process/grounding.py)、[topics.py](src/tech_radar/process/topics.py)、[domains.yaml](config/domains.yaml)（补中文词与 VLA 制造词）、[content_enricher.py](src/tech_radar/adapters/content_enricher.py)、[translator.py](src/tech_radar/adapters/translator.py)、[markdown_report.py](src/tech_radar/display/markdown_report.py)。
  - 前端体验：[styles.css](site/assets/styles.css)、[radar.js](site/assets/radar.js)（两轮防重叠）、[app.js](site/assets/app.js)、[index.html](site/index.html)。
  - 永久门禁：新增 [src/tech_radar/process/audit.py](src/tech_radar/process/audit.py)（每次运行自动核查 8 项数据不变量）、[tests/test_system_invariants.py](tests/test_system_invariants.py)、[.github/workflows/canary.yml](.github/workflows/canary.yml)（每周一数据源活性巡检）。
- **守门测试**：全套 60 项 pytest + 16 项浏览器回归全过 + 双端 0 控制台报错 + 质检 0 告警。

---

## 2026-12-18 (`f776f34`) — Hacker News 7 天高热/Ask HN 补全与官方高赞热评抓取
- **触发问题**：HN 427 赞关于 `vibecoded` 制造业内部工具的高价值讨论未进库且缺少评论精华。
- **查证根因**：HN 仅查 72h 窗口且 `grounding.py` 未识别 `vibecoded` / `internal tools` / `workflow automation`；此前也未抓取 HN 帖内高赞评论。
- **全局审视与改动**：[hackernews.py](src/tech_radar/ingest/hackernews.py) 增加 7 天高热与 7 天 `Ask HN` 检索；[content_enricher.py](src/tech_radar/adapters/content_enricher.py) 接入官方 Firebase 抓取帖内高赞一级评论并翻译为 `热评：...`；更新 `grounding.py` 与 `domains.yaml`。
- **守门测试**：`test_content_enricher.py::test_hn_top_comments_enrichment_vibecoded_grounding_and_prefix_translation`。

---

## 2026-12-17～12-18 (`976f6b6`, `1733d0f`, `81736b0`) — GitHub Search 静默 0 结果修复、蓄力黑马窗与 CI 发布排障
- **触发问题**：漏抓 `Zleap-AI/SAG-Wiki` 等黑马仓；GitHub Actions 每日发布流程报错 `Failed`。
- **查证根因**：① GitHub Search 5 条查询含括号或多 `OR` 导致静默返回 0 结果，且只查 7 天新仓漏掉 90 天内近期爆发的蓄力仓；② Actions `publish-state` 中 `checkout` 清空了提前下载的 `staged/`，且 Actions runner 将 `api.github.com` 解析到回环代理 `127.0.0.2` 被 SSRF 校验误拦。
- **全局审视与改动**：重写 `github_rising` 查询并新增 90d 建仓 + 14d 活跃窗与 0 结果告警；新增零 Key 中文开源源 [hellogithub.py](src/tech_radar/ingest/hellogithub.py)；移除失效 Qwen 旧博客源；修复 `radar-update.yml` 产物目录到 `runner.temp`；在 `http_fetch.py` 允许 GitHub Actions 官方 `api.github.com` 系统路由。
- **守门测试**：`test_ingest.py::test_github_rising_pushed_within_days_zero_result_guard_and_config_syntax`、`test_hellogithub_collector_and_repo_resonance`。

---

## 2026-12-16～12-17 (`f4ff3b2` → `0b3de7b`) — 去 AI 味界面重构、跨平台热议发现（Skydive 检验）与默认「今日焦点」
- **触发问题**：用户反馈界面丑、字体小、有 AI 模板味、描述看不懂，且漏掉全网热议的 `Skydive`。
- **查证根因**：原首页默认落「开源飙升」导致讨论/官方发布不可见；无跨平台自动热词聚合；描述直接生硬拼凑且字号偏小。
- **全局审视与改动**：彻底重做极简编辑风界面（支持行内展开、放大中文字号、全局搜索、跨源去重）；新增零 LLM 跨平台热议聚合模块 [topics.py](src/tech_radar/process/topics.py)；首页默认切至「今日焦点」；接入 GitHub Pages 外网托管与缓存版本号。
- **守门测试**：`test_velocity_and_boards.py::test_cross_platform_hot_topics_official_lab_floor_and_hot_recency_balance`、`test_security_and_dom.py`。
