# TechPulse Radar (`technology_ai`)

面向 **IT · AI · 大模型 · 计算机视觉 · 制造业生产环节 Team Leader** 的轻量、可长期自动运行开源技术情报雷达。

按照 **输入 (Ingest) → 处理 (Process) → 展示 (Display)** 严格分层设计，支持本地运行与 GitHub Actions + GitHub Pages 零服务器定时自动更新。

---

## 1. 系统架构与分层边界

```text
[层1：输入 Ingest]                     [层2：处理 Process]                    [层3：展示 Display]
├─ GitHub Trending (daily/weekly)     ├─ 隐私与导出隔离 (private/X硬隔离)      ├─ 不可变发布包 (site/releases/<run_id>/)
├─ GitHub Search Rising (30天新仓)     ├─ 强类型实体身份 & 跨源共振计数         ├─ 单一原子指针 (site/data/manifest.json)
├─ HF Daily Papers & Trending Models  ├─ 可审计净增速 (实测delta/有界周期)      ├─ 五扇区交互式 SVG 雷达 + 四维榜单仪表盘
├─ Hacker News Algolia                ├─ 5大领域 + 制造业场景相关性打分         ├─ 转义安全的每日 Markdown 报告
├─ arXiv Atom (cv/cl/ai/ro/lg, ≥3.1s) ├─ 4大独立榜单 + 诚实信号分级            └─ 发布后可选通知 (飞书/钉钉/企微)
├─ 官方工程/视觉/制造 RSS (13源)        └─ 可选 LLM 只读摘要增强 (不改事实排序)
└─ 可插拔 X (Twitter) 适配器
```

### 参考的 GitHub 成熟项目设计理念
- **`Thysrael/Horizon`**：多源抽象接口、`Profile` 化垂直筛选、纯 Markdown 情报沉淀与 AI 解读增强；
- **`sansan0/TrendRadar`**：GitHub Actions + GitHub Pages 零服务器定时托管、多渠道企业办公通知（飞书/钉钉/企微）；
- **`frankzch/ai-news-brief`**：SimHash/近重复去重与高频技术信噪比过滤；
- **`zalando/tech-radar`**：纯静态零构建交互式 SVG 象限与同心环雷达图；
- **显式排除的失效依赖**：
  - 不使用 **OSSInsight API**（官方已于 2026-11-20 公告将于 2026-12-04 停止公共 API），改用 GitHub Trending + GitHub Search + 跨运行净增速历史检查点自算真实趋势；
  - 不默认使用 **Nitter/XCancel 等失效公开镜像**，提供显式可配置且默认隔离公开导出的 X 适配器。

---

## 2. 四维榜单与五扇区说明

### 四张独立榜单（各自拥有明确时间窗、准入资格与排序键）
1. **最新发布 (`Latest`)**：仅收录有真实可验证发布时间且在最近 `72h` 内的技术动态（拒绝老仓上 Trending 或旧论文更新版 `v2` 冒充新品）。
2. **增长最快 (`Rising`)**：优先基于 SQLite/检查点历史基线在 `[12h, 168h]` 窗内的真实净增速（`measured_delta`，例：`+30.0 stars/day`），无基线时仅允许有界周期增量（`stars_24h` / `stars_7d`）；实测零增长或退星明确拒收，无基线直接显示 `unknown`。
3. **社区高关注 (`Hot`)**：反映“在已覆盖技术社区中受关注程度”（固定锚点对数归一化 + 跨独立平台共振加成，如 arXiv + HF + HN 计 `共振×3`，同平台多通道不重复计票）。
4. **未来前沿 (`Future Frontier`)**：要求命中显式前沿证据（`E1` 近期高赞或前沿范式论文、`E2` 近 30 天高增速新仓/趋势模型、`E3` 前沿实验室 14 天内前沿发布）。

### 五大领域（与 SVG 雷达 5 扇区 1:1 映射）
1. `manufacturing_physical_ai`（制造与物理AI：缺陷检测、表面质检、预测性维护、具身机器人、OPC-UA/MES/SCADA、边缘计算）
2. `computer_vision`（计算机视觉：目标检测、分割、OCR、VLM、3D 重建、TensorRT/ONNX/OpenVINO）
3. `llm_agent`（大模型与 Agent：推理模型、RAG、微调、MCP、Tool Use）
4. `ai_infra`（AI 工程与算力：vLLM、SGLang、量化、评测、MLOps）
5. `it_engineering`（IT 与研发架构：云原生、Kubernetes、数据库、安全、研发效能）

> **诚实分级声明**：雷达图同心环（`deep_eval` / `track` / `watch` / `horizon`）仅反映公开技术信号与领域相关性，不代表已通过企业开源许可证合规、产线软件兼容性或安全评审。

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

### 常用 CLI 命令
```powershell
tech-radar run [--no-llm] [--no-notify] [--checkpoint-in PATH] [--checkpoint-out PATH]
tech-radar ingest
tech-radar serve [--port 8787] [--base-path /technology_ai]
tech-radar status
tech-radar rollback --run-id <RUN_ID>
```

---

## 4. X (Twitter) 与 LLM / Webhook 可选配置

- **X 适配器**：在 `config/sources.yaml` 配置 `x.mode: auto`，按优先级支持 `X_BEARER_TOKEN`（官方按量计费 API v2）、`TAVILY_API_KEY`（索引检索，无完整时间线或可比互动指标）或自定义合规 `custom_rss_urls`。默认 `allow_public_export: false`，即使本地启用也不写入公开网页或 Git 归档。
- **LLM 只读增强**：设置 `TECH_RADAR_LLM_API_KEY`、`TECH_RADAR_LLM_BASE_URL`（支持 OpenAI / DeepSeek / Qwen / 本地 Ollama 配合 `TECH_RADAR_ALLOW_LOCAL_LLM=1`）和 `TECH_RADAR_LLM_MODEL`。仅补充中文摘要与产线评估视角，绝不篡改排名、指标或分级。
- **Webhook 推送**：设置 `TECH_RADAR_WEBHOOK_URL` 与 `TECH_RADAR_WEBHOOK_CHANNEL`（`feishu` / `dingtalk` / `wecom` / `generic`），仅在发布指针原子切换成功后触发，按 `(run_id, channel)` 去重。

---

## 5. GitHub 同步与 GitHub Pages 上线指引（Phase B）

1. 在 GitHub 创建空仓库 `mochaoxiong/technology_ai`，并将本地 `main` 分支推送：
   ```powershell
   git push -u origin main
   ```
2. 进入仓库 **Settings → Pages → Build and deployment → Source**，选择 **`GitHub Actions`**。
3. （可选）在 **Settings → Secrets and variables → Actions** 添加 `TECH_RADAR_LLM_API_KEY` 等密钥。
4. 进入 **Actions → Daily TechPulse Radar Update → Run workflow** 手动触发首轮运行（系统将自动初始化 `radar-data` 数据分支并部署 GitHub Pages）；若需校验跨日净增速，在间隔 ≥12 小时后或每日定时（UTC 23:30 / 北京时间 07:30）运行第二轮即可激活 `measured_delta` 实测增速榜。
5. 若遇到定时调度延迟或 Pages artifact 过期，可手动触发 `.github/workflows/deploy-pages.yml` 直接基于 `radar-data` 最新状态重部署页面。
