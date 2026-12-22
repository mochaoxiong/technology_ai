## 变更类型
- [ ] 深度调研 (`research/`)
- [ ] 开源实验 (`labs/`)
- [ ] 趋势追踪 (`src/tech_radar/`)
- [ ] 平台聚合层 / 前端 (`src/tech_hub/`, `site/`)
- [ ] 架构规则 / 文档 (`docs/`, `AGENTS.md`)

## 改动摘要（1～3 句白话说明）
- 

## 自检清单（提交前必勾）
- [ ] 遵守 [docs/HUB_ARCHITECTURE_AND_RULES.md](docs/HUB_ARCHITECTURE_AND_RULES.md)（零冲突目录、单文件 Frontmatter、无共享索引手改）
- [ ] 开源实验未污染根目录 `pyproject.toml` / `uv.lock`，且无 >2MB 文件、权重二进制或未清空输出的 `.ipynb`
- [ ] 确认无任何内部密钥、Token、私密产线信息或 `visibility: local` 混入公开跟踪目录
- [ ] 已本地运行：`uv run tech-hub validate --strict && uv run pytest -v`
- [ ] 若涉及代码/架构演进，已同步更新 `docs/PATCH_LOG.md`（及必要时的 `docs/ARCHITECTURE_INVARIANTS.md`）
