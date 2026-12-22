# TechPulse Hub (`technology_ai`)

面向 **IT · AI · 大模型 · 计算机视觉与制造业工程团队** 的三支柱、低耦合、可多人高速迭代的开源技术研发工作台：

1. **趋势追踪 (`Radar` · `src/tech_radar/`)**：每日自动采集 14 路免 Key 数据源（含 34 路官方博客/发版 RSS），提供全网四维趋势榜单、四象限雷达与 8 大技术频道，支持 Windows 原生托盘本地运行与 GitHub Pages 定时更新。
2. **深度调研 (`Research` · `research/`)**：单文件 YAML Frontmatter Markdown 专题研报，聚焦明确技术问题做最新、最火、最主流方案横向实证对比。
3. **开源实验 (`Labs` · `labs/`)**：每个实验自带独立依赖沙盒（独立 `pyproject.toml`、PEP 723 `# /// script` 或多语言清单），绝不污染根目录 `uv.lock`，沉淀可一键复现的实测基准。

> **协作与演进文档（改代码前必读）**：
> - 三支柱架构与多人协作硬规则（`HUB-01`～`HUB-08`）：[docs/HUB_ARCHITECTURE_AND_RULES.md](docs/HUB_ARCHITECTURE_AND_RULES.md)
> - 仓库全局审视硬规则与流程：[AGENTS.md](AGENTS.md)
> - 当前架构全景与 18 条已锁死红线（`INV-01`～`INV-18`）：[docs/ARCHITECTURE_INVARIANTS.md](docs/ARCHITECTURE_INVARIANTS.md)
> - 历次补丁与演进账本：[docs/PATCH_LOG.md](docs/PATCH_LOG.md)

### 2 分钟新增一篇深度调研或开源实验（零合并冲突）

```powershell
# 方式 A：直接复制模板文件（也支持直接在 GitHub 网页端新建 PR）
# - 调研：复制 research/_TEMPLATE.md -> research/<slug>.md
# - 实验：复制 labs/_TEMPLATE/       -> labs/<slug>/

# 方式 B：脚手架一键生成
uv run tech-hub new research <slug> --title "你的专题标题"
uv run tech-hub new labs <slug> --title "你的开源实验名称"

# 严格校验 + 原子重建静态索引（加 --include-local 可同时预览 .gitignore 忽略的 local/ 私密目录）
uv run tech-hub validate --strict
uv run tech-hub build --strict --include-local
```

---

## 1. 系统架构与分层边界

```text
[支柱1：趋势追踪 tech_radar (14路免Key源)]  [支柱2：深度调研 research/]        [支柱3：开源实验 labs/]
├─ GitHub Trending/Rising + HelloGitHub  ├─ 单文件 YAML Frontmatter (.md)   ├─ 每实验独立依赖 (pyproject / PEP 723)
├─ HF + HN + 4大官方论坛 + 34路 RSS      └─ 零共享索引手改，多人 PR 零冲突   └─ 禁提交权重/大文件与未清输出 .ipynb
├─ 跨源共振、净增速、8项自动质检(audit)               │                                   │
└─ radar-data 分支仅存每日雷达快照                    └──────▶ [薄聚合层 tech_hub] ◀──────┘
                                                              ├─ 读取 config/pillars.yaml (扩第4支柱0改代码)
                                                              ├─ 共用 config/domains.yaml (零导入 tech_radar)
                                                              ├─ markdown-it-py 安全 JSON AST (0 innerHTML)
                                                              └─ deploy-pages.yml 合并 main+radar-data 秒级上线
```

### 参考的 GitHub 成熟项目设计理念
- **`Thysrael/Horizon`**：多源抽象接口、`Profile` 化垂直筛选、纯 Markdown 情报沉淀与 AI 解读增强；
- **`sansan0/TrendRadar`**：GitHub Actions + GitHub Pages 零服务器定时托管、多渠道企业办公通知（飞书/钉钉/企微）；
- **`frankzch/ai-news-brief`**：SimHash/近重复去重与高频技术信噪比过滤；
- **`mvanhorn/last30days-skill`**：`dev.to` 免密钥技术文章共振、实体首词锚定（Entity Grounding，阻断合集贴与泛化多义词误吸）及社区限速/OAuth 采集规范；
- **`zalando/tech-radar`**：纯静态零构建交互式 SVG 象限与同心环雷达图；
- **显式排除的失效依赖**：
  - 不使用 **OSSInsight API**（官方已于 2026-11-20 公告将于 2026-12-04 停止公共 API），改用 GitHub Trending + GitHub Search + 跨运行净增速历史检查点自算真实趋势；
  - 不默认使用 **Nitter/XCancel 等失效公开镜像**，提供显式可配置且默认隔离公开导出的 X 适配器。

---

## 2. 全网四维大盘、四象限趋势雷达与 8 个关注频道

### 视角一：🌐 全网技术趋势大盘（不区分行业）
1. **最新发布 (`Latest`)**：仅收录有真实可验证发布时间且在最近 `72h` 内的技术动态（拒绝老仓上 Trending 或旧论文更新版 `v2` 冒充新品）。
2. **增长最快 (`Rising`)**：优先基于 SQLite/检查点历史基线在 `[12h, 168h]` 窗内的真实净增速（`measured_delta`，例：`+30.0 stars/day`），无基线时仅允许有界周期增量（`stars_24h` / `stars_7d`）；实测零增长或退星明确拒收，无基线直接显示 `unknown`。
3. **社区高关注 (`Hot`)**：反映“在已覆盖技术社区中受关注程度”（固定锚点对数归一化 + 跨独立平台共振加成，如 arXiv + HF + HN/Lobsters 计 `共振×3`，同平台多通道不重复计票）。
4. **未来前沿 (`Future Frontier`)**：要求命中显式前沿证据（`E1` 近期高赞或前沿范式论文、`E2` 近 30 天高增速新仓/趋势模型·Space、`E3` 前沿实验室 14 天内前沿发布）。
5. **四象限趋势雷达**：以 `增长最快 Rising / 当前最火 Hot / 最新发布 Latest / 未来前沿 Future` 为 4 象限，以 `重点评估 Deep-Eval / 持续跟踪 Track / 早期观察 Watch / 远期风向 Horizon` 为 4 环带；切换顶部关注频道时雷达与四维榜单同步重算刷新。

### 视角二：3 层 8 大可重叠关注频道（在 `config/domains.yaml` 可随时增删）
1. 🧠 `llm_foundation`（**基础大模型与推理**：基座模型、微调对齐 LoRA/DPO/GRPO、推理模型、MoE、新开源对话模型）
2. 🤖 `ai_agent`（**AI Agent 与 AI 编程工程**：多智能体编排、MCP/Skills、Coding Agent、Browser/Computer Use）
3. 👁️ `multimodal_vision`（**视觉、多模态与语音**：目标检测、分割、OCR、VLM、3D 重建、图像/视频/语音生成）
4. 📊 `ml_dl_core`（**机器学习与深度学习**：经典 ML/表格建模、时序预测、异常检测、GNN、强化学习、PyTorch）
5. 📱 `edge_inference`（**端侧部署与推理加速**：SLM/GGUF、量化剪枝、llama.cpp/vLLM/SGLang/OpenVINO/TensorRT、本地私有化推理）
6. 🕸️ `data_knowledge`（**数据检索与知识图谱**：Knowledge Graph、GraphRAG/LightRAG、本体建模、向量与混合检索、文档解析）
7. 🖥️ `systems_devtools`（**系统架构与开发工具**：云原生/K8s、数据库、Linux/桌面端、DevOps/SRE、工程工具链）
8. 🏭 `manufacturing_physical_ai`（**制造与物理 AI**：产线自动化、工业视觉质检、预测性维护、具身机器人/VLA、仿真、OPC-UA/PLC/MES）

> **诚实分级声明**：雷达图同心环（`deep_eval` / `track` / `watch` / `horizon`）仅反映公开技术信号强度与关注频道匹配度，不代表已通过企业开源许可证合规、产线软件兼容性或安全评审。

---

## 3. 快速开始（本地运行）

### 环境要求
- Python `>= 3.12`
- `uv`（或 `pip`）

```powershell
# 1. 创建虚拟环境并安装依赖
uv venv
uv pip install -e ".[dev]"

# 2. 复制环境变量模板（按需填写可选 Key）
copy .env.example .env

# 3. 执行一次完整本地运行（无密钥也可直接跑通；若使用本地代理可设 TECH_RADAR_ALLOW_PROXY=1）
$env:TECH_RADAR_ALLOW_PROXY = "1"
uv run tech-radar run --no-llm --checkpoint-out state/metrics_checkpoint.json

# 4. 启动本地只读预览面板
uv run tech-radar serve --port 8787
# 浏览器打开 http://127.0.0.1:8787/
```

### Windows 本机托盘与每日定时自动运行（免 AI Key）
- **无需 AI 也可完整运行**：默认情况下所有抓取、8 大支柱分类、评分、README/正文提取、中文翻译缓存、多维度排序与跨周期排名对比全部**零 LLM Token 消耗**完成；仅当你后续在 `.env` 中填入 `TECH_RADAR_LLM_API_KEY`（或接入本地 Ollama / `llama-server`）时才会自动启用可选的大模型点评精炼层。
- **一键安装托盘自启与每日定时任务**（默认每天 `08:00` 自动更新，并注册 Windows 原生托盘开机自启 `HKCU\...\Run\TechPulseRadarTray` 与开始菜单快捷方式，双击托盘图标打开页面，右键支持立即更新与一键连同 8787 服务干净退出）：
  ```powershell
  powershell -ExecutionPolicy Bypass -File scripts/install_windows_tasks.ps1 -StartNow
  # 可选修改时间 / 仅每日更新 / 卸载：
  # powershell -ExecutionPolicy Bypass -File scripts/install_windows_tasks.ps1 -DailyTime 09:00
  # powershell -ExecutionPolicy Bypass -File scripts/install_windows_tasks.ps1 -Uninstall
  ```
- **手动触发与日志**：右键托盘点「立即更新今日数据」，或运行 `powershell -ExecutionPolicy Bypass -File scripts/run_daily.ps1`，日志保存在 `logs/daily_YYYY-MM-DD.log`（自动保留近 30 天）与 `logs/tray.log`。

### 常用 CLI 命令
```powershell
tech-radar run [--no-llm] [--no-notify] [--checkpoint-in PATH] [--checkpoint-out PATH]
tech-radar ingest
tech-radar serve [--port 8787] [--base-path /technology_ai]
tech-radar status
tech-radar rollback --run-id <RUN_ID>
```

---

## 4. 社区热榜、X (Twitter) 与 LLM / Webhook 可选配置

- **可选社区与热榜适配器**：在 `config/sources.yaml` 中默认启用 `v2ex_hot`（中文开发者技术节点白名单 + 中文实体接地保护）、`lobsters`（JSON 热榜）、`devto`（Forem 公开免 Key API，自动剔除新手水贴与短链垃圾并做跨源代码仓共振锚定）以及美团技术博客、量子位（QbitAI）、阮一峰技术周刊等中文技术/工程 RSS；同时内置 `reddit`（支持 GitHub Actions 安全的 `REDDIT_CLIENT_ID` + `REDDIT_CLIENT_SECRET` 官方 OAuth2 模式）及 `external_hotlist`（兼容自部署 `DailyHotApi` / `newsnow` JSON 接口）。
- **X 适配器**：在 `config/sources.yaml` 配置 `x.mode: auto`，按优先级支持 `X_BEARER_TOKEN`（官方按量计费 API v2）、`TAVILY_API_KEY`（索引检索，无完整时间线或可比互动指标）或自定义合规 `custom_rss_urls`。默认 `allow_public_export: false`，即使本地启用也不写入公开网页或 Git 归档。
- **Stage 2.5 中文增强与 LLM 只读精炼**：默认内置 GitHub README / HF Model·Space Card / 文章正文提取及 SQLite 缓存中文翻译；配置 `.env` 中的 `TECH_RADAR_LLM_API_KEY`、`TECH_RADAR_LLM_BASE_URL`、`TECH_RADAR_LLM_MODEL` 与 `TECH_RADAR_LLM_PROTOCOL`（支持 OpenAI 兼容与 Anthropic `/v1/messages` 双协议，或本地 Ollama 配合 `TECH_RADAR_ALLOW_LOCAL_LLM=1`）即可由大模型精炼高管级中文点评，仅补充表达层摘要，绝不篡改排名、指标或分级。
- **Webhook 与桌面主动通知**：在 `.env` 设置 `TECH_RADAR_WEBHOOK_URL` 即可自动识别通道（`feishu` / `dingtalk` / `wecom`，可配 `TECH_RADAR_PUBLIC_URL` 附上可点击控制台链接），仅在发布指针原子切换成功后发送 `< 2600` 字节精炼早报，按 `(run_id, channel)` 去重；可通过 `tech-radar notify-test --dry-run` 随时预览或演练推送效果；Windows 每日任务完跑还会触发系统桌面 Toast 提醒（传 `-NoToast` 可关闭）。

---

## 5. GitHub 同步与 GitHub Pages 上线指引（Phase B）

1. 打开 https://github.com/new 创建空仓库 `mochaoxiong/technology_ai`（不要勾选 README/License），或准备好 `GITHUB_TOKEN` 后在本地执行一键同步脚本（自动推送 `main`、将本地 13+ 天历史快照与检查点种子同步到 `radar-data` 分支以保留 7 日排名对比，并在传入 Token 时自动开启 Pages）：
   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts/publish_github.ps1
   ```
2. 若未传 `GITHUB_TOKEN`，可在推送完成后进入仓库 **Settings → Pages → Build and deployment → Source**，选择 **`GitHub Actions`**，并在 **Actions → Recover / Redeploy GitHub Pages from radar-data → Run workflow** 手动触发一次部署即可立即上线。
3. （可选）在 **Settings → Secrets and variables → Actions** 添加 `TECH_RADAR_WEBHOOK_URL`（群机器人推送）、`REDDIT_CLIENT_ID` / `REDDIT_CLIENT_SECRET` 或 `TECH_RADAR_LLM_API_KEY` 等密钥。
4. 每天 UTC 23:30（北京时间 07:30）将自动运行 `.github/workflows/radar-update.yml` 续跑更新并部署最新 Pages。
