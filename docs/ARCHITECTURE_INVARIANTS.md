# TechPulse Hub 架构现状与已锁死红线 (`ARCHITECTURE_INVARIANTS.md`)

> 本文档记录项目当前的真实架构状态，以及历史上与三支柱升级过程中锁死的 **18 条核心不变量（`INV-01`～`INV-18`）**。
> 任何后续修改动手前必须对照核查，**避免“修 B 破 A”**。多人协作与三支柱详细规范见 [docs/HUB_ARCHITECTURE_AND_RULES.md](HUB_ARCHITECTURE_AND_RULES.md)。

---

## 一、系统当前真实全景（截至 2026-12-22）

- **代码仓库**：`d:\github_code\technology_ai`（主分支 `main` 存代码与公开调研/实验源文件；`radar-data` 分支仅存每日雷达快照、日报与检查点）
- **三大独立支柱**：
  1. **趋势追踪 (`src/tech_radar/`)**：每日自动采集与四维趋势大盘（保持零破坏）。
  2. **深度调研 (`research/`)**：单文件 YAML Frontmatter Markdown 报告（支持 `research/<slug>.md` 或 `research/<slug>/README.md`）。
  3. **开源实验 (`labs/`)**：隔离沙盒实验目录（`labs/<slug>/README.md` + 独立 `pyproject.toml` / PEP 723 脚本 / 多语言清单）。
  4. **薄聚合引擎 (`src/tech_hub/`)**：零耦合驱动 `config/pillars.yaml`，负责模板脚手架、严格校验、确定性 AST 编译与静态索引输出。
- **访问入口**：
  - 本地预览：`http://127.0.0.1:8787/`（由 Windows 原生托盘 [scripts/tray_app.ps1](../scripts/tray_app.ps1) 托管启停，支持本地加载 `/local/` 私密调研/实验）
  - 外网访问：`https://mochaoxiong.github.io/technology_ai/`（`radar-update.yml` 每日北京时间 `07:30` 更新雷达数据；向 `main` 合并调研/实验/UI 改动后 `deploy-pages.yml` 自动 1 分钟内上线 Pages）
- **零费用默认模式（\$0）**：全流程无需付费 AI Key 即可运行；如需大模型做摘要精炼，支持 `.env` 配置 OpenAI/Anthropic 兼容 API 或本机 Ollama。
- **已启用的 14 路零 Key 雷达数据源**（配置于 `config/sources.yaml`）：
  1. `github_trending`（GitHub 日/周/月趋势榜）
  2. `github_rising`（GitHub 增长检索，含 90 天建仓 + 近 14 天活跃蓄力黑马窗）
  3. `hellogithub`（中文开源精选）
  4. `huggingface_models` / `huggingface_papers` / `huggingface_spaces`
  5. `hackernews`（Algolia 首页/72h/7 天高热/7 天 Ask HN + 官方 Firebase 兜底与高赞热评抓取）
  6. `discourse_forums`（NVIDIA / ROS / Hugging Face / PyTorch 4 大官方技术论坛）
  7. `v2ex_hot` / `lobsters` / `devto` / `arxiv`（cs.CV/CL/AI/RO/LG）
  8. `rss_feeds`（**34 路**官方实验室博客、中文媒体与核心框架发版源）
  - 可选扩展源（默认未启用）：`reddit`、`x`、`external_hotlist`。
- **全仓共享 3 层 8 大技术频道**（唯一真源 `config/domains.yaml`，被 Radar / Research / Labs 共用）：
  - 模型与智能体：`llm_foundation`（基础大模型）、`ai_agent`（AI Agent）、`multimodal_vision`（视觉与多模态）、`ml_dl_core`（机器学习）
  - 算力与工程：`edge_inference`（端侧与推理）、`data_knowledge`（数据与检索）、`systems_devtools`（系统与工具）
  - 产业与物理：`manufacturing_physical_ai`（制造与物理 AI）

---

## 二、趋势追踪已锁死的 12 条核心不变量（`INV-01`～`INV-12`）

| 编号 | 锁死的规则 / 设计决定 | 为什么这么定（踩过的坑） | 自动化守门位置 |
| :--- | :--- | :--- | :--- |
| **INV-01** | **检查点必须有界且 80% 软上限提前压缩**（短期讨论/文章留 7 天，无观测实体不落盘，4 档逐级压缩 5→3→3→2） | 检查点曾涨到 1.74 MB（逼近 2 MB 硬上限且后两档压缩代码失效），险些导致每日发布崩溃 | `checkpoint.py`、`audit.py`、`test_system_invariants.py` |
| **INV-02** | **GitHub Search 查询禁止括号且单条 `OR ≤ 4`** | 5 条带括号或多 `OR` 的查询曾静默返回 HTTP 200 但 0 条结果，导致漏掉 `SAG-Wiki` 等黑马仓 | `github_rising.py`、`test_system_invariants.py` |
| **INV-03** | **不同来源平台严格独立标签与归一化**（官方论坛标 `论坛 X 互动`，绝不混标 `HN`；Rising 同分按各平台基准倍率排序） | NVIDIA/ROS 论坛曾错标为 `HN 298 pts`；高增速 HF 模型曾在 Rising 永远输给 GitHub 绝对星数 | `boards.py`、`app.js`、`audit.py`、`test_system_invariants.py` |
| **INV-04** | **禁止虚假跨源共振**（项目自己的 GitHub Release Atom 不向主仓挂 `CommunityEvidence`） | 曾给主仓刷出 `rss +0 pts · 共振×2`，虚高排名 | `identity.py`、`audit.py`、`test_system_invariants.py` |
| **INV-05** | **非技术八卦严禁借热词或关联讨论绕过过滤进入「今日焦点」** | `Anna's Archive` 曾借热词和 Lobsters→HN 的讨论关联两次钻进首页前 10 | `grounding.py`、`boards.py`、`audit.py`、`test_system_invariants.py` |
| **INV-06** | **跨平台热词自动合并连字符品牌与家族前缀、折叠 HF 量化复刻、屏蔽泛行业词** | 曾出现 `# Qwen4` 与 `# Qwen4-35B-A3B` 重复、`# Archive/# Anna/# Health/# Finance` 噪音、以及 `Muse-Glimmer`/`Muse Spark`/`Muse` 拆散无法汇聚 | `topics.py`、`audit.py`、`test_system_invariants.py` |
| **INV-07** | **开源模型热度计入衍生生态与趋势分；新对话模型自动归入「基础大模型」** | 仅看总赞数和旧模型白名单曾把 8 个衍生量化版、400 万下载的 `Muse-Glimmer-1.5-30B` 压到第 34 名并漏出「基础大模型」 | `boards.py`、`classifier.py`、`test_system_invariants.py` |
| **INV-08** | **正文抽取失败严禁写入 72h 脏缓存；细分频道预留正文配额** | 超时降级文本曾污染缓存 3 天；仅按总榜取 Top 曾饿死制造与数据频道的中文详情 | `content_enricher.py`、`pipeline.py`、`test_content_enricher.py` |
| **INV-09** | **核心源发布门槛 ≥ 5/7，启用 Actions SQLite 缓存，且分离 `radar-state-write` 与 `github-pages-deploy` 并发域** | 旧门槛 3/7 过松；共用单一并发锁会导致高频 PR 合并驱逐每日 07:30 雷达采集任务 | `scoring.yaml`、`radar-update.yml`、`deploy-pages.yml`、`test_tech_hub.py` |
| **INV-10** | **全站前端零 `innerHTML`、零动态 `<script>`/`<img>`/`<iframe>`、零控制台报错、820px 窄屏无横向溢出、深色模式原生暗色控件、雷达两轮 0 重叠** | 此前 820px 窄屏顶栏撑爆页面；Hub 顶栏采用一级支柱导航保证 820px 反而比旧版更宽裕，Markdown 预编译为安全 JSON AST 纯 DOM 渲染 | `styles.css`、`app.js`、`radar.js`、`hub_render.js`、`hub_app.js`、`test_security_and_dom.py`、`test_tech_hub.py` |
| **INV-11** | **网络安全/渗透/CVE/色情/币圈持续排除；公开产物与公开 Git 目录严禁泄漏内部密钥、Token、私密标记与未反转 HTML 实体** | 用户明确不关注网络安全；日报曾泄漏环境变量名；跟踪目录内放私密调研会永久污染公开 Git 历史 | `domains.yaml`、`translator.py`、`markdown_report.py`、`audit.py`、`tech_hub/builder.py`、`test_tech_hub.py` |
| **INV-12** | **Windows 本机采用零依赖原生托盘（`HKCU\...\Run` 自启 + 独立每日 08:00 计划任务），单实例防多开、退出必停 8787 服务，支持一键离线重建调研/实验索引** | 旧隐藏计划任务不可见；Startup 目录被重定向；命令行子进程会被 Job Object 回收；离线改 Markdown 需要免联网快速刷新本地索引 | `tray_app.ps1`、`launch_tray.vbs`、`install_windows_tasks.ps1`、`test_system_invariants.py` |

---

## 三、三支柱 Hub 新增锁死红线（`INV-13`～`INV-18`）

| 编号 | 锁死的规则 / 设计决定 | 为什么这么定 | 自动化守门位置 |
| :--- | :--- | :--- | :--- |
| **INV-13** | **代码包严格零跨导入**：`src/tech_hub/` 严禁 `import tech_radar`，仅共读声明式 `config/domains.yaml` | 保持高内聚低耦合，改动追踪模块不会拖坏调研/实验，反之亦然 | `test_tech_hub.py::test_tech_hub_zero_import_coupling_with_tech_radar` |
| **INV-14** | **声明式支柱扩展**：支柱配置统一在 `config/pillars.yaml`，新增第 4 支柱无需改动 Python/HTML/JS 核心逻辑 | 支持团队高速演进新业务板块（如基准测试、架构决策库），避免多处硬编码 | `config/pillars.yaml`、`tech_hub/builder.py`、`hub_app.js`、`test_tech_hub.py` |
| **INV-15** | **实验沙盒依赖与体积隔离**：`labs/<slug>/` 自带独立依赖清单或 PEP 723 脚本，不碰根 `uv.lock`；跟踪文件 ≤ 2 MB，禁权重二进制与未清空输出的 `.ipynb` | `uv` 官方确认单锁文件 Workspace 不支持冲突依赖；防止实验重包拖垮每日 CI 与撑爆 Git 克隆 | `tech_hub/builder.py`、`.gitignore`、`test_tech_hub.py` |
| **INV-16** | **公开/私密硬墙**：跟踪目录强制 `visibility: public`；私密调研/实验只能放 `/local/`；CI 环境下 `--include-local` 强制报错 | 避免误将内部产线或私人内容提交进公开 Git 历史或误打包到 GitHub Pages | `tech_hub/builder.py`、`.gitignore`、`test_tech_hub.py` |
| **INV-17** | **确定性原子构建与缓存失效**：`tech-hub build` 总是清空并原子替换 `site/data/hub/`，输出按 slug/键确定性排序并附 8 位 `content_hash`，单篇 AST ≤ 512 KB | 杜绝已删除文档从 `radar-data` 复活成僵尸文件，消除 GitHub Pages 600s 缓存陈旧问题 | `tech_hub/builder.py`、`tech_hub/ast_compiler.py`、`test_tech_hub.py` |
| **INV-18** | **无死锁 CI 与离线可预览**：`ci.yml` 不设顶层 `paths:` 过滤；前端 `hub_app.js` 独立于 `manifest.json` 启动并支持 Hash 永久链接（`#/research/<slug>`） | 防止 PR 必检项永久挂起；新协作者克隆后无需先跑 60s 雷达抓取即可直接本地预览调研与实验页面 | `.github/workflows/ci.yml`、`hub_app.js`、`test_tech_hub.py` |
