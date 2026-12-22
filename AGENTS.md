# TechPulse Radar 仓库协作与迭代硬规则 (`AGENTS.md`)

> 本文件适用于所有在本仓库工作的 AI 助手（Antigravity、Codex、Claude Code 等）与开发者。
> 本项目允许持续演进、逐步完善，但**严禁“头疼医头、打完新补丁破坏旧修复”**。

---

## 一、每次接到问题或需求时的 6 步强制流程（缺一不可）

每当用户指出漏抓内容、排名不合理、翻译怪异、界面异常或提出改进需求时，**动手改代码前必须按顺序执行**：

1. **先读历史账本，防止前后打架**
   - 必须先阅读 [docs/ARCHITECTURE_INVARIANTS.md](docs/ARCHITECTURE_INVARIANTS.md) 和 [docs/PATCH_LOG.md](docs/PATCH_LOG.md) 的最近记录。
   - 明确哪些历史规则已被锁死，新改动**严禁推翻或绕过**既有保护机制；如确需调整旧决策，必须说明替代方案并同步更新两份文档。
2. **先查真实数据，禁止拍脑袋猜测**
   - 必须先检查本机最新 `site/data/manifest.json`、对应 `bundle.json`、`data/radar.db` 或 `logs/`，把问题精确定位到具体环节：
     - 根本没抓到（采集源/查询词/时间窗问题）
     - 抓到了但被拦掉（过滤/非技术判定/去重问题）
     - 抓到了但被压低（算分/榜单名额/热词拆分问题）
     - 抓到了但没看懂（正文抓取/翻译/前端展示问题）
3. **做一次 6 层全链路横向审视，不做单点敷衍补丁**
   - 把用户的具体例子当作**检验线索**而非唯一要修的对象，顺着以下 6 层横向检查同类隐患：
     1. **采集层**：数据源活性、查询语法、时间窗、限流与兜底、超时缓存。
     2. **过滤与去重层**：黑名单、非技术防误杀、HF 量化版折叠、跨源共振真实性。
     3. **分类与热词层**：8 大领域边界、中文识别、跨平台热词合并、新品牌/新模型泛化能力。
     4. **算分与榜单层**：今日焦点 / 开源飙升 / 新闻与讨论 / 论文与新星 的平衡与跨平台可比性。
     5. **摘要、翻译与日报层**：正文抽取、缓存污染防护、术语清晰度、HTML 符号与隐私脱敏。
     6. **界面与运维层**：桌面/820px 窄屏/深色模式、雷达防重叠、Windows 托盘、GitHub Actions/Pages、检查点体积。
   - 发现的是**通用规则缺陷**，就改通用机制；如触及路线取舍（例如免费规则天花板 vs 接入 LLM），先用白话把利弊对比讲清楚，让用户拍板再大改。
4. **修改时必须补防回归测试**
   - 每一个修掉的根因，都必须在 `tests/`（优先 [tests/test_system_invariants.py](tests/test_system_invariants.py) 或对应专项测试）补上自动化回归测试，防止未来改动把它带回来。
5. **双端实测验收，禁止只改不验**
   - 本地必须跑通：`node --check site/assets/app.js`、`node --check site/assets/radar.js`、`uv run ruff check src tests`、`uv run pytest -v`。
   - 改动涉及采集/过滤/分类/算分/翻译时，必须执行 `scripts/run_daily.ps1 -NoToast` 实跑确认 `publish_status == "ok"` 且 `audit_warnings == []`。
   - 改动涉及页面展示或云端流程时，必须用真实浏览器验证本地 `http://127.0.0.1:8787/` 与外网 `https://mochaoxiong.github.io/technology_ai/`（0 控制台报错、0 请求失败）。
6. **必须同步更新文档账本后才能提交推送**
   - 每次有效修复或功能演进，**必须**在 [docs/PATCH_LOG.md](docs/PATCH_LOG.md) 顶部追加一条标准记录（触发问题、查证根因、全局审视与改动、已核对未破坏的旧规则、新增回归测试、遗留边界）。
   - 若修改了架构边界、数据源数量、评分/过滤机制或运维方式，**必须**同步更新 [docs/ARCHITECTURE_INVARIANTS.md](docs/ARCHITECTURE_INVARIANTS.md)（及必要时的 [README.md](README.md)）。

---

## 二、项目不可违背的硬红线

- **外部目录隔离**：`D:\github_code\edge_ai` 严格只读，任何脚本或测试禁止修改。
- **数据契约向后兼容**：`RadarBundle.schema_version` 保持为 `1`；新增字段必须带默认值，不得破坏历史快照回放。
- **前端安全红线**：`site/assets/*.js` 严禁 `innerHTML`、`on*` 内联事件、动态 `<script>`/`<img>`/`<iframe>`；所有外链仅允许 `http://` / `https://`；必须通过 `tests/test_security_and_dom.py` 真实 Node DOM 检查。
- **隐私与密钥零泄漏**：私有仓、`export_restricted`（如 X 数据）、以及 `TECH_RADAR_LLM_API_KEY` / `X_BEARER_TOKEN` / `REDDIT_CLIENT_ID` 等内部变量名绝不可出现在公开页面或 Markdown 日报中。
- **用户偏好锁定**：持续屏蔽网络安全/渗透/CVE/勒索软件/漏洞赏金类内容（见 `config/domains.yaml` `exclude_keywords`），不得擅自移除。
- **跨工具表达要求**：向用户汇报原因与方案时用正常人能一眼看懂的白话与具体例子，少用抽象黑话。
