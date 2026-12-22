---
# 复制本目录 labs/_TEMPLATE/ 为 labs/<你的-slug>/（全小写字母+数字+连字符）
# 每个实验必须自带独立依赖（PEP 723 # /// script、独立 pyproject.toml、package.json 或 Dockerfile），严禁污染根目录 uv.lock
# 严禁提交 > 2MB 文件、模型权重（.gguf/.pt/.onnx）或未清空输出的 .ipynb
title: "在这里填写开源库实验名称"
summary: "用一句话概括测试的开源库、实验目标与核心实测结论（8～320字）。"
domains:
  - systems_devtools
date: "2026-12-22"
status: draft          # 改为 published 后进入静态构建
maturity: "POC 验证中"  # 例如：POC 验证中 / 可复现基准 / 已归档
stack:
  - Python 3.12
  - uv (PEP 723)
run_cmd: "uv run labs/_TEMPLATE/run.py"
authors:
  - your-handle
tags:
  - lab
related_entries: []
related_urls: []
---

# 在这里填写开源库实验名称

## 1. 实验目标与环境清单

- **评测开源库与版本**：
- **测试机器（CPU/GPU/OS）**：
- **依赖隔离方式**：PEP 723 内联依赖脚本（零污染根目录 `uv.lock`）

## 2. 一键复现步骤

```bash
uv run labs/<your-slug>/run.py
```

## 3. 实测数据与横向对比

| 场景 / 样本 | 指标 A | 指标 B | 备注 |
| :--- | ---: | ---: | :--- |
| 基线 | -- | -- | -- |

## 4. 关键发现与工程踩坑

- 
