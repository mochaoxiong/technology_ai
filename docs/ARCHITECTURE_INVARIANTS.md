# TechPulse Radar 架构现状与已锁死红线 (`ARCHITECTURE_INVARIANTS.md`)

> 本文档记录项目当前的真实架构状态，以及历史上通过踩坑锁死的 **12 条核心不变量（Invariants）**。
> 任何后续修改动手前必须对照核查，**避免“修 B 破 A”**。

---

## 一、系统当前真实全景（截至 2026-12-22）

- **代码仓库**：`d:\github_code\technology_ai`（主分支 `main`，数据与页面发布分支 `radar-data`）
- **访问入口**：
  - 本地预览：`http://127.0.0.1:8787/`（由 Windows 原生托盘 [scripts/tray_app.ps1](scripts/tray_app.ps1) 托管启停）
  - 外网访问：`https://mochaoxiong.github.io/technology_ai/`（GitHub Actions 每日北京时间 `07:30` 自动采集并部署）
- **零费用默认模式（\$0）**：全流程无需付费 AI Key 即可运行；如需大模型做摘要精炼，支持 `.env` 配置 OpenAI/Anthropic 兼容 API 或本机 Ollama。
- **已启用的 14 路零 Key 数据源**（配置于 `config/sources.yaml`）：
  1. `github_trending`（GitHub 日/周/月趋势榜）
  2. `github_rising`（GitHub 增长检索，含 90 天建仓 + 近 14 天活跃蓄力黑马窗）
  3. `hellogithub`（中文开源精选）
  4. `huggingface_models` / `huggingface_papers` / `huggingface_spaces`
  5. `hackernews`（Algolia 首页/72h/7 天高热/7 天 Ask HN + 官方 Firebase 兜底与高赞热评抓取）
  6. `discourse_forums`（NVIDIA / ROS / Hugging Face / PyTorch 4 大官方技术论坛）
  7. `v2ex_hot` / `lobsters` / `devto` / `arxiv`（cs.CV/CL/AI/RO/LG）
  8. `rss_feeds`（**34 路**官方实验室博客、中文媒体与核心框架发版源）
  - 可选扩展源（默认未启用）：`reddit`、`x`、`external_hotlist`。
- **3 层 8 大技术频道**（配置于 `config/domains.yaml`）：
  - 模型与智能体：`llm_foundation`（基础大模型）、`ai_agent`（AI Agent）、`multimodal_vision`（视觉与多模态）、`ml_dl_core`（机器学习）
  - 算力与工程：`edge_inference`（端侧与推理）、`data_knowledge`（数据与检索）、`systems_devtools`（系统与工具）
  - 产业与物理：`manufacturing_physical_ai`（制造与物理 AI）

---

## 二、已锁死的 12 条核心不变量（改动前必核）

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
| **INV-09** | **核心源发布门槛 ≥ 5/7，并启用 GitHub Actions SQLite 缓存与统一 Pages 部署并发锁** | 旧门槛 3/7 过松会掩盖半数采集挂掉；无缓存导致云端冷跑 2 分钟；两套工作流并发锁不统一有覆盖风险 | `scoring.yaml`、`radar-update.yml`、`deploy-pages.yml` |
| **INV-10** | **前端零 `innerHTML`、零控制台报错、820px 窄屏无横向溢出且表格容器内滚动、深色模式原生暗色控件、雷达两轮 0 重叠** | 此前 820px 窄屏顶栏撑爆页面并遮挡侧边栏、弹出菜单关不掉、打开权重面板误改默认排序、雷达文字盖住圆点 | `styles.css`、`app.js`、`radar.js`、`test_security_and_dom.py` |
| **INV-11** | **网络安全/渗透/CVE/色情/币圈持续排除；公开产物严禁泄漏内部密钥变量名与未反转 HTML 实体** | 用户明确不关注网络安全；日报与摘要曾泄漏 `TECH_RADAR_LLM_API_KEY`、`X_BEARER_TOKEN` 与 `&lt;` | `domains.yaml`、`translator.py`、`markdown_report.py`、`audit.py` |
| **INV-12** | **Windows 本机采用零依赖原生托盘（`HKCU\...\Run` 自启 + 独立每日 08:00 计划任务），单实例防多开且退出必停 8787 服务** | 旧隐藏计划任务看不见状态且关不掉；本机 Startup 目录被重定向至 `C:\ProgramData\Venlnk`；命令行直接拉起会被 Job Object 随终端退出回收 | `tray_app.ps1`、`launch_tray.vbs`、`install_windows_tasks.ps1`、`test_system_invariants.py` |
