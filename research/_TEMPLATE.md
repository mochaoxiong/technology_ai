---
# 复制本文件为 research/<你的-slug>.md（全小写字母+数字+连字符，例如 research/edge-slm-2026.md）
# 如需附带轻量数据/脚本，也可建目录 research/<你的-slug>/README.md（不要与单文件重名）
# 注意：本目录为公开 Git 跟踪目录，严禁写入内部密钥或未脱敏私密信息；私密调研请放 local/research/
title: "在这里填写你的专题调研标题"
summary: "用一句话说清核心问题、对比范围与最终结论（8～320字）。"
domains:
  - ai_agent           # 必填：有效领域见 config/domains.yaml（1～4个）
date: "2026-12-22"     # 必填：YYYY-MM-DD
status: draft          # 改为 published 才会进入静态构建；draft 自动跳过
verdict: "首选推荐结论"
confidence: "高置信度（多源实证）"
authors:
  - your-handle
tags:
  - deep-research
related_entries: []    # 可选：引用站内其他条目，例如 ["labs/markdown-ast-bench"]
related_urls: []       # 可选：关联 GitHub/论文/官方文档 URL（仅允许 http/https）
---

# 在这里填写你的专题调研标题

> [!NOTE]
> 这是一份单文件 YAML Frontmatter 深度调研模板。保存后运行 `uv run tech-hub validate --strict && uv run tech-hub build --include-local` 即可在 `http://127.0.0.1:8787/#/research` 预览。

## 1. 核心问题、优先级与硬约束

- **要解决的真实问题**：
- **目标优先级**：
- **硬约束与明确不做项**：

## 2. 技术路线全景与横向对比

| 鉴别性维度 | 候选方案 A | 候选方案 B | 未来观察项 C |
| :--- | :--- | :--- | :--- |
| 底层机制与上限 | -- | -- | -- |
| 开源活跃度与许可 | -- | -- | -- |
| 落地成本与坑点 | -- | -- | -- |

## 3. 最终建议、反例与推翻条件

- **生产首选（Adopt）**：
- **反例与失效边界**：
- **推翻条件（什么变化发生时应切换备选方案）**：

## 4. 一手参考来源

- [官方文档或开源仓](https://example.com)
