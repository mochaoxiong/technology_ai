# TechPulse Hub 仓库协作与迭代硬规则 (`AGENTS.md`)

> 本文件适用于所有在本仓库工作的 AI 助手（Antigravity、Codex、Claude Code 等）与人类协作者。
> 本仓库包含 **三大低耦合支柱**：**趋势追踪 (`Radar`)** + **深度调研 (`Research`)** + **开源实验 (`Labs`)**。
> 本项目允许持续演进、多人高速迭代，但**严禁“头疼医头、打完新补丁破坏旧修复”**，也**严禁破坏模块边界与依赖隔离**。

---

## 一、核心规则文档导航（动手前必读）

1. **[docs/HUB_ARCHITECTURE_AND_RULES.md](docs/HUB_ARCHITECTURE_AND_RULES.md)**：三支柱顶层架构、技术选型依据与 **`HUB-01`～`HUB-08`** 多人协作硬规则。
2. **[docs/ARCHITECTURE_INVARIANTS.md](docs/ARCHITECTURE_INVARIANTS.md)**：系统现状与 **`INV-01`～`INV-18`** 全仓锁死红线。
3. **[docs/PATCH_LOG.md](docs/PATCH_LOG.md)**：按时间倒序记录的历史根因与演进账本。

---

## 二、每次接到问题或需求时的 6 步强制流程（缺一不可）

每当用户指出漏抓内容、排名不合理、翻译怪异、界面异常，或提出调研/实验/平台架构改进需求时，**动手改代码前必须按顺序执行**：

1. **先读历史账本与架构硬规则，防止前后打架**
   - 必须先阅读 [docs/HUB_ARCHITECTURE_AND_RULES.md](docs/HUB_ARCHITECTURE_AND_RULES.md)、[docs/ARCHITECTURE_INVARIANTS.md](docs/ARCHITECTURE_INVARIANTS.md) 和 [docs/PATCH_LOG.md](docs/PATCH_LOG.md) 的最近记录。
   - 明确哪些历史规则已被锁死，新改动**严禁推翻或绕过**既有保护机制；如确需调整旧决策，必须说明替代方案并同步更新文档。
2. **先查真实数据，禁止拍脑袋猜测**
   - 趋势追踪问题：先查 `site/data/manifest.json`、对应 `bundle.json`、`data/radar.db` 或 `logs/`，精确定位到采集/过滤/算分/展示环节。
   - 调研与实验问题：先跑 `uv run tech-hub validate --strict` 并核查 `config/pillars.yaml`、`config/domains.yaml`、`site/data/hub/index.json`。
3. **做全链路横向审视，不做单点敷衍补丁**
   - 趋势追踪沿 6 层检查：采集层 → 过滤与去重层 → 分类与热词层 → 算分与榜单层 → 摘要/翻译/日报层 → 界面与运维层。
   - 调研与实验沿 4 层检查：Frontmatter 与文件隔离 → `src/tech_hub` 校验与安全 AST 编译 → 纯 DOM 前端渲染与路由 → CI/Pages 双并发域发布。
   - 发现的是**通用规则缺陷**就改通用机制；触及重大不可逆选型时先横向实证对比并拉独立子代理复核。
4. **修改时必须补防回归测试**
   - 趋势追踪改动补在 `tests/test_system_invariants.py` 或对应专项测试；
   - 三支柱 Hub 改动补在 `tests/test_tech_hub.py`（含架构零跨包耦合检查与真实 Node DOM XSS 校验）。
5. **双端实测验收，禁止只改不验**
   - 本地必须跑通：
     - `node --check site/assets/app.js`、`node --check site/assets/radar.js`、`node --check site/assets/hub_render.js`、`node --check site/assets/hub_app.js`
     - `uv run tech-hub validate --strict` 与 `uv run tech-hub build --include-local`
     - `uv run ruff check src tests` 与 `uv run pytest -v`
   - 改动涉及雷达采集/过滤/分类/算分/翻译时，必须执行 `scripts/run_daily.ps1 -NoToast` 实跑确认 `publish_status == "ok"` 且 `audit_warnings == []`。
   - 改动涉及页面展示或云端流程时，必须用真实浏览器验证本地 `http://127.0.0.1:8787/`（含桌面与 820px 窄屏、浅/深色、趋势/调研/实验三支柱，0 控制台报错、0 请求失败）及上线后验证外网 `https://mochaoxiong.github.io/technology_ai/`。
6. **必须同步更新文档账本后才能提交推送**
   - 每次有效修复或架构演进，**必须**在 [docs/PATCH_LOG.md](docs/PATCH_LOG.md) 顶部追加一条标准记录。
   - 若修改了架构边界、数据源、支柱契约或运维方式，**必须**同步更新 [docs/ARCHITECTURE_INVARIANTS.md](docs/ARCHITECTURE_INVARIANTS.md)（及必要时的 [docs/HUB_ARCHITECTURE_AND_RULES.md](docs/HUB_ARCHITECTURE_AND_RULES.md) 与 [README.md](README.md)）。

---

## 三、项目不可违背的硬红线

- **高内聚低耦合边界 (`HUB-03`)**：`src/tech_hub/` 严禁 `import tech_radar`；`src/tech_radar/` 不混入调研/实验业务逻辑；未来新增支柱优先通过 `config/pillars.yaml` 声明扩展。
- **实验沙盒隔离 (`HUB-04`)**：`labs/<slug>/` 必须独立声明依赖（独立 `pyproject.toml` / PEP 723 `# /// script` / 多语言 manifest），**严禁把实验重依赖写入根目录 `pyproject.toml` 或 `uv.lock`**；禁止提交 > 2 MB 文件、权重/数据集与未清空输出的 `.ipynb`。
- **零冲突协作 (`HUB-01`)**：严禁手工维护共享索引；`site/data/hub/` 由构建器原子重建且不提交至 `main`；`radar-data` 分支仅存雷达快照，不混存 Hub 产物。
- **外部目录隔离**：`D:\github_code\edge_ai` 严格只读，任何脚本或测试禁止修改。
- **数据契约向后兼容**：`RadarBundle.schema_version` 保持为 `1`；`HubIndex.schema_version` 与 `HubDocument.ast_version` 保持向后兼容。
- **前端安全红线 (`INV-10` / `HUB-06`)**：`site/assets/*.js` 严禁 `innerHTML`、`on*` 内联事件、动态 `<script>`/`<img>`/`<iframe>`；所有 `<a href>` 仅允许 `http://` / `https://`；必须通过 `tests/test_security_and_dom.py` 与 `tests/test_tech_hub.py` 真实 Node DOM 检查。
- **隐私与密钥零泄漏 (`INV-11` / `HUB-05`)**：私有仓、`export_restricted`、`personal_finance`、以及密钥变量名/Token 绝不可出现在公开页面、公开 Markdown 或 Git 跟踪目录中；私密调研/实验仅可放于 `.gitignore` 忽略的 `/local/` 目录，且 CI 环境下禁用 `--include-local`。
- **用户偏好锁定**：持续屏蔽网络安全/渗透/CVE/勒索软件/漏洞赏金类内容（见 `config/domains.yaml` `exclude_keywords`），不得擅自移除。
- **跨工具表达要求**：向用户汇报原因与方案时用正常人能一眼看懂的白话与具体例子，少用抽象黑话。
