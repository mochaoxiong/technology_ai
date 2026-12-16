# TechPulse Radar 技术情报日报 (2026-11-24)

- **Run ID**: `20261124T073734Z`
- **基准时间 (UTC)**: `2026-11-24T07:37:34.954263+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 572 条
- **有效公开信号**: 572 条（制造与物理AI相关 ≥30 分: 32 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 55 条 · LLM增强 0 条 · 中文翻译 52 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-11-24 技术情报雷达：覆盖 572 条公开技术信号**

- 增长最快 Top1：obra/superpowers（+840 stars/24h (GH Trending)）
- 高关注 Top1：obra/superpowers（热度 74.8）
- 最新发布 Top1：Introducing the Amazon Bedrock Trusted Access API with Anthropic’s Enterprise Frontier Safeguards and Enterprise Data Controls（发布 11-24 05:01 UTC）
- 未来前沿 Top1：Motion Mamba 2.0: Autoregressive Diffusion Mamba for Long-Horizon Humanoid Control（E1_research_paper）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 32 项，重点关注：The hidden reason most robots fail on the factory floor、The manufacturing data gap holding back physical AI、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228。

## 1. 最新技术发布榜 (Latest ≤72h)

### 1. [Introducing the Amazon Bedrock Trusted Access API with Anthropic’s Enterprise Frontier Safeguards and Enterprise Data Controls](https://aws.amazon.com/blogs/machine-learning/introducing-the-amazon-bedrock-trusted-access-api-with-anthropics-enterprise-frontier-safeguards-and-enterprise-data-controls)
- **领域 / 分级 / 依据**：`AI工程与算力` · `watch` · 领域相关 25 · 发布 11-24 05:01 UTC · 制造相关度 `0`
- **核心与特点**：Amazon Bedrock 现在提供可信访问计划 API：一个发现、请求和注册模型提供商计划的地方。公开预览版中的前两个产品是 Anthropic 的 Enterprise Frontier Safeguards (EFS) 和 Enterprise Data Controls (EDC)，它们使您可以在使用 Claude Fable 模型时控制数据。 特点与工程视角：属AI工程与算力工程资讯，核心技术涉及 Amazon Bedrock, Announcements, Intermediate (200)；聚焦模型推理优化与算力工程底座，有助于降低私有化部署延迟与显存成本。

### 2. [datasette-charts 0.2a0](https://simonwillison.net/2026/Nov/24/datasette-charts)
- **领域 / 分级 / 依据**：`大模型与Agent` · `watch` · 领域相关 33 · 发布 11-24 04:24 UTC · 制造相关度 `0`
- **核心与特点**：发布：datasette-charts 0.2a0 我昨天为 Datasette 引入了这个新的图表插件。今天，它与 Datasette Agent 集成，因此现在您可以向聊天请求图表，它会使用相同的底层图表建议和生成工具为您创建一个图表。 特点与工程视角：属大模型与Agent工程资讯，核心技术涉及 datasette-agent, datasette, visualization；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 3. [datasette-agent 0.7a1](https://simonwillison.net/2026/Nov/24/datasette-agent)
- **领域 / 分级 / 依据**：`大模型与Agent` · `watch` · 领域相关 25 · 发布 11-24 03:45 UTC · 制造相关度 `0`
- **核心与特点**：版本：datasette-agent 0.7a1 我对 Datasette Agent 进行了小改进：聊天会话可以打开 iframe 侧面板，然后该面板可以导航到不同的页面。此版本通过片段哈希改进了导航，以便与其他 Datasette 插件进行更深入的集成，当用户以更改状态的方式与插件交互时，这些插件会更新片段哈希。 特点与工程视角：属大模型与Agent工程资讯，核心技术涉及 datasette-agent, datasette；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 4. [GLM-5.4: Toward Generalized Coding with Our First Loop Transformer](https://simonwillison.net/2026/Nov/23/glm-54)
- **领域 / 分级 / 依据**：`大模型与Agent` · `watch` · 领域相关 100 · 发布 11-23 23:40 UTC · 制造相关度 `0`
- **核心与特点**：GLM-5.4：使用我们的第一个环路变压器实现广义编码 GLM 5.4 现已从中国人工智能实验室 Z.ai 推出。这是他们第一个使用循环 Transformer 架构的模型，他们是这样描述的：在标准 Transformer 中，每个层每次前向传递运行一次。在循环变压器中，一组权重共享层运行多次迭代，从而细化上一次传递的隐藏状态。 特点与工程视角：属大模型与Agent工程资讯，核心技术涉及 ai, generative-ai, llms, llm, pelican-riding-a-bicycle；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 5. [Ladybird&#x27;s first alpha release](https://simonwillison.net/2026/Nov/23/ladybird)
- **领域 / 分级 / 依据**：`IT与研发架构` · `watch` · 领域相关 38 · 发布 11-23 21:46 UTC · 制造相关度 `0`
- **核心与特点**：Ladybird 是一个雄心勃勃的项目：一个 2026 年的新浏览器，它自己实现了大多数关键组件 - HTML 解析、CSS 引擎、布局、JavaScript，甚至 WebAssembly。它仍然使用一些外部组件 - 例如用于文本整形的 HarfBuzz、用于 2D 图形的 Skia、用于视频的 ffmpeg 以及用于使用 SQLite 执行操作的 SQLite。 特点与工程视角：属IT与研发架构工程资讯，核心技术涉及 browsers, open-source, ai, rust, webassembly；聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进。

### 6. [OpenAI and Cisco introduce Shirudo](https://openai.com/index/introducing-shirudo)
- **领域 / 分级 / 依据**：`大模型与Agent` · `deep_eval` · HN +64 pts · 共振×2 · 发布 11-23 21:20 UTC · 制造相关度 `0`
- **核心与特点**：OpenAI 和 Cisco 推出了 Shirudo，一个 Linux 开源运行时。它可以帮助团队在推出补丁时保护正在运行的系统。开源运行时可帮助操作员保护正在运行的 Linux 系统，无需等待补丁或重新启动 OpenAI 和思科正在推出 Shirudo，这是一个开源运行时，可帮助团队在推出补丁时保护 Linux 系统。 特点与工程视角：属大模型与Agent工程资讯，核心技术涉及 Security，HN 社区获 64 赞与 19 条讨论，获 hackernews/rss 多源共振关注；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 7. [How does Orchard AI fit into John Deere’s technology portfolio?](https://therobotreport.com/how-does-orchard-ai-fit-into-john-deeres-technology-portfolio)
- **领域 / 分级 / 依据**：`制造与物理AI` · `watch` · 领域相关 40 · 发布 11-23 20:29 UTC · 制造相关度 `20`
- **核心与特点**：约翰迪尔表示，Orchard AI 的植物级作物洞察力将为其技术带来更高的精确度。 \|资料来源：约翰迪尔 约翰迪尔收购了 Orchard AI，这是一家总部位于旧金山的公司，为高价值作物种植者开发作物智能系统。 Orchard AI 使用车载人工智能摄像头来捕获农场中每一棵树、藤蔓或植物的数据。 特点与工程视角：属制造与物理AI工程资讯，核心技术涉及 Agriculture, Artificial Intelligence, Artificial Intelligence / Cognition, Design / Development, Financial；聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进。

### 8. [Accelerating Direct Sparse Solvers for Computational Engineering with NVIDIA cuDSS 1.0](https://developer.nvidia.com/blog/accelerating-direct-sparse-solvers-for-computational-engineering-with-nvidia-cudss-1-0)
- **领域 / 分级 / 依据**：`AI工程与算力` · `watch` · 领域相关 30 · 发布 11-23 19:59 UTC · 制造相关度 `20`
- **核心与特点**：稀疏线性系统是几乎所有工程和科学模拟的核心，从结构力学和计算流体动力学到电路模拟和电网分析。随着问题规模和复杂性的增加以及精度要求的严格，开发人员需要一个可以在 GPU 上扩展的直接求解器，同时又不放弃生产模拟所依赖的鲁棒性。 特点与工程视角：属AI工程与算力工程资讯，核心技术涉及 Developer Tools &amp; Techniques, Simulation / Modeling / Design, CAE, CUDA-X, Scientific Computing；聚焦模型推理优化与算力工程底座，有助于降低私有化部署延迟与显存成本。

### 9. [Pruning Autonomous Driving VLAs: What to Preserve for Reasoning and Action](https://arxiv.org/abs/2611.31240)
- **领域 / 分级 / 依据**：`制造与物理AI` · `horizon` · 领域相关 60 · 发布 11-23 18:59 UTC · 制造相关度 `0`
- **核心与特点**：自动驾驶的推理视觉-语言-动作 (VLA) 模型使用思维链 (CoT) 推理来指导动作生成，但会产生大量的内存和计算成本。我们研究这些模型的结构化修剪，重点是保留场景理解和轨迹预测。 特点与工程视角：属制造与物理AI研究论文，核心技术涉及 cs.CV, cs.LG, cs.RO；聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进。

### 10. [TowerBridge: Bridging the Dual-Encoder Modality Gap via Weight-Space Programming](https://arxiv.org/abs/2611.31233)
- **领域 / 分级 / 依据**：`大模型与Agent` · `watch` · 领域相关 45 · 发布 11-23 18:59 UTC · 制造相关度 `8`
- **核心与特点**：CLIP 式双编码器通过两个独立的塔将图像和文本映射到共享的嵌入空间，其中两种模态占据由模态间隙分隔的不同区域。当错误的匹配或严格否定的排名超过正确的匹配时，检索就会失败，并且这种差距是常见的嫌疑点。然而事后删除它会降低我们测试的每个 CLIP 检查点的检索性能。 特点与工程视角：属大模型与Agent研究论文，核心技术涉及 cs.CV, cs.LG；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 11. [Agentic AI for Intent Management and Control in Autonomous Communication Networks](https://arxiv.org/abs/2611.31223)
- **领域 / 分级 / 依据**：`大模型与Agent` · `watch` · 领域相关 30 · 发布 11-23 18:57 UTC · 制造相关度 `8`
- **核心与特点**：人工智能 (AI) 驱动的自动化将帮助未来的移动网络将高级网络意图转化为具体的网络优化或控制操作。然而，现有的方法通常侧重于意图管理和编排，而底层网络优化和控制功能的适应在很大程度上没有得到解决。 特点与工程视角：属大模型与Agent研究论文，核心技术涉及 cs.LG；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 12. [ToolSmith: An Automatic Tool-Generation Framework for Multimodal Search Agents](https://arxiv.org/abs/2611.31198)
- **领域 / 分级 / 依据**：`计算机视觉` · `watch` · 领域相关 53 · 发布 11-23 18:48 UTC · 制造相关度 `0`
- **核心与特点**：最近的多模式搜索代理通过编排手工制作的搜索和视觉工具的小型库，使用推理、视觉和实时网络搜索来回答参数知识之外的问题。然而，该库的创建和维护非常费力，并且当在野外遇到新的查询类型、证据格式和故障模式时，该库就会被冻结。 特点与工程视角：属计算机视觉研究论文，核心技术涉及 cs.CL, cs.AI, cs.CV；聚焦视觉感知与多模态理解，可评估向产线外观检测及边缘推理迁移。

### 13. [CO-GRAFT: Attributing Reinforcement Learning Gains in Search Agents via Role-Level Policy Grafting](https://arxiv.org/abs/2611.31185)
- **领域 / 分级 / 依据**：`大模型与Agent` · `watch` · 领域相关 75 · 发布 11-23 18:38 UTC · 制造相关度 `0`
- **核心与特点**：强化学习 (RL) 将大型语言模型搜索代理比 RL 前的初始化提高了多达 32 个精确匹配 (EM) 点，但总体准确度增益并不能确定哪些底层功能能力在训练期间得到改进或交互。 特点与工程视角：属大模型与Agent研究论文，核心技术涉及 cs.IR, cs.AI, cs.CL；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 14. [Precision-Aware Learning Rate Transfer Across Block Count in LLM Post-Training](https://arxiv.org/abs/2611.31166)
- **领域 / 分级 / 依据**：`大模型与Agent` · `watch` · 领域相关 75 · 发布 11-23 18:27 UTC · 制造相关度 `0`
- **核心与特点**：预训练大语言模型的后期训练，包括监督微调（SFT）、直接偏好优化（DPO）和可验证奖励强化学习（RLVR），对学习率非常敏感，通过网格搜索对其进行调整在计算和内存方面都非常昂贵。在这项工作中，我们提出了 \\textbf{TipSweep}，一种在多个可训练的 Transformer 块之间转移学习率的方法。 特点与工程视角：属大模型与Agent研究论文，核心技术涉及 cs.LG, cs.CL；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 15. [SPROUT: Predicting Objective-Grounded Prompt Utility for Efficient Text-to-Image Preference Tuning](https://arxiv.org/abs/2611.31163)
- **领域 / 分级 / 依据**：`大模型与Agent` · `watch` · 领域相关 38 · 发布 11-23 18:24 UTC · 制造相关度 `0`
- **核心与特点**：文本到图像扩散模型的偏好调整花费了大部分计算生成候选图像，但训练提示通常是随机均匀采样的，浪费计算生成图像，为模型对齐提供的信号太少。为了最好地利用可用的计算，我们研究提示选择，在每次迭代中我们都会确定最有用的提示以进行偏好调整。 特点与工程视角：属大模型与Agent研究论文，核心技术涉及 cs.CV, cs.LG；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

## 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 325,357 · +840 stars/24h (GH Trending) · 制造相关度 `0`
- **核心与特点**：Superpowers 是一种适用于编码代理的完整软件开发方法，建立在一组可组合技能和一些确保您的代理使用它们的初始指令之上。 特点与工程视角：属大模型与Agent开源项目，主力语言 Shell；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 2. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 69,739 · +828 stars/24h (GH Trending) · 制造相关度 `0`
- **核心与特点**：中文 \| \[English\]\(./README_en.md) 此开源项目旨在完全从 0 开始，仅用 3 块钱成本与 2 小时训练时间，即可训练出规模约为 64M 的超小语言模型 MiniMind。 MiniMind 系列极其轻量，主线最小版本体积约为 GPT-3 的 $\\frac{1}{2700}$，力求让普通个人 GPU 也能快速完成训练与复现。 项目同时开源了大模型的极简结构与完整训练链路，覆盖 MoE、数据清洗、预训练（Pretrain）、监督微调（SFT）、LoRA、RLHF（DPO）、RLAIF（PPO / GRPO / CISPO）、Tool Use、Agentic RL、自适应思考与模型蒸馏等全过程代码。 MiniMind 同时拓展了视觉模态模型 MiniMind-V、多模态 Omni 模型 MiniMind-O、扩散语言模型（MiniMind-dLM）、线性模型（MiniMind-Linear），详见 Discussion。 特点与工程视角：属大模型与Agent开源项目，主力语言 Python；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 3. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 73,669 · +797 stars/24h (GH Trending) · 制造相关度 `0`
- **核心与特点**：英语 \| \[法语\]\(README.fr.md) \| \[英文\]\(README.de.md) \| \[英文\]\(README.en.md) \| \[葡萄牙语（巴西）\]\(README.pt-BR.md) \| \[默认\]\(README.ja.md) \| \[更新\]\(README.zh-CN.md) \| \[阿拉伯语\]\(README.ar.md) \| \[波斯语\]\(README.fa.md) \| \[Türkçe\]\(README.tr.md) **人工智能代理主导的搜索引擎，通过点赞、点赞和真金白银进行评分，而不是编辑。** 本自述文件跟踪当前的 v4 管道。 特点与工程视角：属大模型与Agent开源项目，主力语言 Python；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 4. [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 10,395 · +3891 stars/7d (555.9/天) · 制造相关度 `0`
- **核心与特点**：为您的编码代理提供视频编辑器。 Claude Code、Cursor、Codex 或任何 MCP 客户端使用本地 FFmpeg 编辑您的素材，然后检查其自己的输出。没有云·没有API密钥·Python标准库caption.py --animate pop --karaoke fit.py --aspect 9:16 --fitcropsilence.py --threshold -35 为什么：“了解FFmpeg”的代理仍然猜测：它假设一个帧速率，选择一个容器无法容纳的编解码器，重新编码一个只需要流副本的文件，... 特点与工程视角：属大模型与Agent开源项目，主力语言 Python；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 5. [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre)
- **领域 / 分级 / 依据**：`IT与研发架构` · `track` · ★ 14,938 · +436 stars/24h (GH Trending) · 制造相关度 `0`
- **核心与特点**：OpenSRE：CI/CD 可靠性的开源代理 您的 CI 告诉您它坏了，但不告诉您原因或如何修复它。 OpenSRE 是一个 CLI 代理，可以读取失败的运行、跟踪原因并推送修复程序供您查看。自托管，具有您自己的模型。 &gt; 🚧 公共 Alpha 版：核心工作流程可用于早期探索，但尚未完全稳定。该项目正在积极开发中，API 和集成可能会不断发展。 特点与工程视角：属IT与研发架构开源项目，主力语言 Python；聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进。

### 6. [alibaba/open-code-review](https://github.com/alibaba/open-code-review)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 55,850 · +3015 stars/7d (430.7/天) · 制造相关度 `0`
- **核心与特点**：英语 \| 简体中文 \| 日本语 \| 한국어 \| Русский \| 俄罗斯土耳其 \| Français 什么是 Open Code Review？：Open Code Review 是一款基于 AI 的代码审查 CLI 工具。它最初是阿里巴巴集团内部官方的人工智能代码审查助手，两年来已服务了数万名开发者，发现了数百万条代码缺陷。经过大规模彻底验证后，我们将其孵化为社区的开源项目。 特点与工程视角：属大模型与Agent开源项目，主力语言 Go；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 7. [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 12,433 · +422 stars/24h (GH Trending) · 制造相关度 `0`
- **核心与特点**：Google Stitch 的代理技能和插件的集合，遵循代理技能开放标准。与 Codex、Antigravity、Gemini CLI、Claude Code、Cursor 和 OpenCode（手动安装）等编码代理兼容。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 8. [Likely7/Veyra-NRVideo](https://github.com/Likely7/Veyra-NRVideo)
- **领域 / 分级 / 依据**：`计算机视觉` · `track` · ★ 5,740 · +2655 stars/7d (379.3/天) · 制造相关度 `8`
- **核心与特点**：视频教程 / 视频教程： **Veyra 2.2.1** · 下载和发布说明 亮点： **NR 控制：** 每个 NR 层的 **增强增量 → 总强度** 现在达到 5。 **图片控制** 默认关闭；启用它并选择自动或手动。自动值现在分别适应样式 0/1/2，并带有数量滑块（0 保留原始强度，1 应用完全校正）。 特点与工程视角：属计算机视觉开源项目，主力语言 C++；聚焦视觉感知与多模态理解，可评估向产线外观检测及边缘推理迁移。

### 9. [google-research/paper-orchestra](https://github.com/google-research/paper-orchestra)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 6,194 · +241 stars/24h (GH Trending) · 制造相关度 `0`
- **核心与特点**：Yiwen Song 1 、Yale Song 1 、Tomas Pfister 1 和 Jinsung Yoon 1 1 Google Cloud AI Research PaperOrchestra 是一个用于自动化 AI 研究论文写作的多代理框架。它灵活地将不受约束的预写作材料（想法和实验日志）转换为可提交的 LaTeX 手稿，包括全面的文献综合和生成的视觉效果，例如图表和概念图。 特点与工程视角：属大模型与Agent开源项目，主力语言 Python；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 10. [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 59,094 · +1581 stars/7d (225.9/天) · 制造相关度 `0`
- **核心与特点**：适用于代理的 Chrome DevTools (\`chrome-devtools-mcp\`) 可让您的编码代理（例如 Antigravity、Claude、Cursor 或 Copilot）控制和检查实时 Chrome 浏览器。它可用作模型上下文协议 (MCP) 服务器和 \[CLI\]\[cli\]。两者都可以让您的 AI 编码助手充分利用 Chrome DevTools 的强大功能，实现可靠的自动化、深入调试和性能分析。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 11. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 136,118 · +1455 stars/7d (207.9/天) · 制造相关度 `23`
- **核心与特点**：v1.0.0 / ggml / ops / 维护者 PRs%20sort%3Aupdated-desc) / dev stats / lib llama API / llama-server REST API。 特点与工程视角：属大模型与Agent开源项目，主力语言 C++；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 12. [earendil-works/pi](https://github.com/earendil-works/pi)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 123,594 · +193 stars/24h (GH Trending) · 制造相关度 `0`
- **核心与特点**：&gt; 默认情况下，来自新贡献者的新问题和 PR 会自动关闭。维护人员每天都会审查自动关闭的问题。请参阅\[CONTRIBUTING.md\]\(CONTRIBUTING.md)。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 13. [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino)
- **领域 / 分级 / 依据**：`AI工程与算力` · `track` · ★ 12,342 · +184 stars/24h (GH Trending) · 制造相关度 `23`
- **核心与特点**：用于优化和部署深度学习模型的开源软件工具包。文档 • 博客 • 主要功能 • 教程 • 集成 • 基准测试 • 生成式 AI **推理优化**：提高计算机视觉、自动语音识别、生成式 AI、使用大小语言模型的自然语言处理以及许多其他常见任务中的深度学习性能。 特点与工程视角：属AI工程与算力开源项目，主力语言 C++；聚焦模型推理优化与算力工程底座，有助于降低私有化部署延迟与显存成本。

### 14. [ZhuLinsen/daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 74,118 · +1283 stars/7d (183.3/天) · 制造相关度 `8`
- **核心与特点**：&gt; 🤖 基于 AI 大模型的 A股/港股/美股/日股/韩股/台股自选股智能分析系统，每日自动分析并推送「决策仪表盘」到企业微信/飞书/Telegram/Discord/Slack/邮箱 **产品预览** · **功能特性** · **快速开始** · **推送效果** · \[**文档中心**\]\(docs/INDEX.md) · \[**完整指南**\]\(docs/full-guide.md) 简体中文 \| \[English\]\(docs/README_EN.md) \| \[繁體中文\]\(docs/README_CHT.md) 感谢 Modelflare 赞助本项目！由美国 Havenbyte LLC 运营，满血稳定不掺水，低成本接入 GPT、Claude、Gemini、Grok 及 40+ 图片/视频模型，支持大陆正规商务合作。指定 OpenAI 分组提供 65% / 75% / 85% 每日缓存命中率保障 ；单笔充值 US$20 解锁 GPT 0.015x ， US$50 解锁 Claude 0.03x 。 特点与工程视角：属大模型与Agent开源项目，主力语言 Python；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 15. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 78,546 · +123 stars/24h (GH Trending) · 制造相关度 `0`
- **核心与特点**：已经安装了吗？运行“codegraph update” 在 X 上关注 @getcodegraph 以获取更新。为什么选择 CodeGraph？：当 AI 代理需要理解代码（回答问题或进行更改）时，它会以缓慢的方式发现结构：grep、glob 和 Read，一次一个文件，手动重建调用路径和依赖项。在开始真正的工作之前，这是一堆工具调用和往返。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

## 3. 社区高关注榜 (Hot — 已覆盖社区共振)

### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 325,357 · 热度 74.8 · 制造相关度 `0`
- **核心与特点**：Superpowers 是一种适用于编码代理的完整软件开发方法，建立在一组可组合技能和一些确保您的代理使用它们的初始指令之上。 特点与工程视角：属大模型与Agent开源项目，主力语言 Shell；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 2. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 136,118 · 热度 69.7 · 制造相关度 `23`
- **核心与特点**：v1.0.0 / ggml / ops / 维护者 PRs%20sort%3Aupdated-desc) / dev stats / lib llama API / llama-server REST API。 特点与工程视角：属大模型与Agent开源项目，主力语言 C++；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 3. [harness-hub/Qwen3.8-27B-pi-adapted](https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ♥ 1048 likes · 热度 69.5 · 制造相关度 `0`
- **核心与特点**：适用于 Qwen/Qwen3.8-27B 的 LoRA 适配器，经过强化学习训练，可作为软件工程和终端任务中 pi 编码代理背后的模型。 &gt; **最大努力思维的大部分收益，占令牌的四分之一。** 通过思考，此适配器 &gt; 在 Terminal-Bench 2.1 上以最高推理努力 (\`xhigh\`) 匹配基本模型思维（56.6% vs 54.2%），&gt; 在 SWE-bench Pro 上获得思维 35 分的 25 分（64.7% vs... 特点与工程视角：属大模型与Agent开源模型，核心技术涉及 peft, safetensors, trl, grpo, async-grpo；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 4. [earendil-works/pi](https://github.com/earendil-works/pi)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 123,594 · 热度 69.1 · 制造相关度 `0`
- **核心与特点**：&gt; 默认情况下，来自新贡献者的新问题和 PR 会自动关闭。维护人员每天都会审查自动关闭的问题。请参阅\[CONTRIBUTING.md\]\(CONTRIBUTING.md)。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 5. [Motion Mamba 2.0: Autoregressive Diffusion Mamba for Long-Horizon Humanoid Control](https://arxiv.org/abs/2611.29897)
- **领域 / 分级 / 依据**：`AI工程与算力` · `track` · ▲ 77 upvotes · 热度 69.0 · 制造相关度 `24`
- **核心与特点**：长视野、实时可控运动生成对于交互式动画和人形机器人至关重要，其中代理必须在移动时对不断变化的指令和空间目标做出响应。现有的自回归扩散方法增量地生成运动，但有限的注意力缓存限制了对遥远历史的访问，而重复去噪会带来大量的推理开销。 特点与工程视角：属AI工程与算力研究论文，关联代码仓 aigeeksgroup/motionmamba2.0；聚焦模型推理优化与算力工程底座，有助于降低私有化部署延迟与显存成本。

### 6. [rtk-ai/rtk](https://github.com/rtk-ai/rtk)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 87,635 · 热度 67.0 · 制造相关度 `0`
- **核心与特点**：AI 编码代理的成本降低引擎。安装它并忘记它，然后使用管道随心所欲。 **① 安装即忘：命令输出减少高达 90%。** 测试运行、差异、日志和构建在代理读取之前进行压缩。 100 多个命令，每个命令不到 25 毫秒，无需配置，工作方式没有任何变化。 \`rtk Gain\` 显示您保存的内容。 特点与工程视角：属大模型与Agent开源项目，主力语言 Rust；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 7. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 78,546 · 热度 66.4 · 制造相关度 `0`
- **核心与特点**：已经安装了吗？运行“codegraph update” 在 X 上关注 @getcodegraph 以获取更新。为什么选择 CodeGraph？：当 AI 代理需要理解代码（回答问题或进行更改）时，它会以缓慢的方式发现结构：grep、glob 和 Read，一次一个文件，手动重建调用路径和依赖项。在开始真正的工作之前，这是一堆工具调用和往返。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 8. [ZhuLinsen/daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 74,118 · 热度 66.1 · 制造相关度 `8`
- **核心与特点**：&gt; 🤖 基于 AI 大模型的 A股/港股/美股/日股/韩股/台股自选股智能分析系统，每日自动分析并推送「决策仪表盘」到企业微信/飞书/Telegram/Discord/Slack/邮箱 **产品预览** · **功能特性** · **快速开始** · **推送效果** · \[**文档中心**\]\(docs/INDEX.md) · \[**完整指南**\]\(docs/full-guide.md) 简体中文 \| \[English\]\(docs/README_EN.md) \| \[繁體中文\]\(docs/README_CHT.md) 感谢 Modelflare 赞助本项目！由美国 Havenbyte LLC 运营，满血稳定不掺水，低成本接入 GPT、Claude、Gemini、Grok 及 40+ 图片/视频模型，支持大陆正规商务合作。指定 OpenAI 分组提供 65% / 75% / 85% 每日缓存命中率保障 ；单笔充值 US$20 解锁 GPT 0.015x ， US$50 解锁 Claude 0.03x 。 特点与工程视角：属大模型与Agent开源项目，主力语言 Python；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 9. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 73,669 · 热度 66.0 · 制造相关度 `0`
- **核心与特点**：英语 \| \[法语\]\(README.fr.md) \| \[英文\]\(README.de.md) \| \[英文\]\(README.en.md) \| \[葡萄牙语（巴西）\]\(README.pt-BR.md) \| \[默认\]\(README.ja.md) \| \[更新\]\(README.zh-CN.md) \| \[阿拉伯语\]\(README.ar.md) \| \[波斯语\]\(README.fa.md) \| \[Türkçe\]\(README.tr.md) **人工智能代理主导的搜索引擎，通过点赞、点赞和真金白银进行评分，而不是编辑。** 本自述文件跟踪当前的 v4 管道。 特点与工程视角：属大模型与Agent开源项目，主力语言 Python；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 10. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 69,739 · 热度 65.7 · 制造相关度 `0`
- **核心与特点**：中文 \| \[English\]\(./README_en.md) 此开源项目旨在完全从 0 开始，仅用 3 块钱成本与 2 小时训练时间，即可训练出规模约为 64M 的超小语言模型 MiniMind。 MiniMind 系列极其轻量，主线最小版本体积约为 GPT-3 的 $\\frac{1}{2700}$，力求让普通个人 GPU 也能快速完成训练与复现。 项目同时开源了大模型的极简结构与完整训练链路，覆盖 MoE、数据清洗、预训练（Pretrain）、监督微调（SFT）、LoRA、RLHF（DPO）、RLAIF（PPO / GRPO / CISPO）、Tool Use、Agentic RL、自适应思考与模型蒸馏等全过程代码。 MiniMind 同时拓展了视觉模态模型 MiniMind-V、多模态 Omni 模型 MiniMind-O、扩散语言模型（MiniMind-dLM）、线性模型（MiniMind-Linear），详见 Discussion。 特点与工程视角：属大模型与Agent开源项目，主力语言 Python；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 11. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ♥ 682 likes · 热度 65.2 · 制造相关度 `15`
- **核心与特点**：了解如何在本地运行 Inkling 2 Mini Uncensored - 阅读我们的指南。由 Atomic Chat 背后的团队构建，该应用程序可在本地和离线运行开放权重模型。 AtomicChat 未经审查的 Thinkingmachines/Inkling-2-Mini 版本（26.4B MoE，3.4B 活动循环核心；文本和图像输入；Apache-2.0，此存储库中的许可证）。 特点与工程视角：属大模型与Agent开源模型，核心技术涉及 gguf, llama.cpp, inkling2, uncensored, lora；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 12. [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 59,094 · 热度 64.7 · 制造相关度 `0`
- **核心与特点**：适用于代理的 Chrome DevTools (\`chrome-devtools-mcp\`) 可让您的编码代理（例如 Antigravity、Claude、Cursor 或 Copilot）控制和检查实时 Chrome 浏览器。它可用作模型上下文协议 (MCP) 服务器和 \[CLI\]\[cli\]。两者都可以让您的 AI 编码助手充分利用 Chrome DevTools 的强大功能，实现可靠的自动化、深入调试和性能分析。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 13. [alibaba/open-code-review](https://github.com/alibaba/open-code-review)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 55,850 · 热度 64.4 · 制造相关度 `0`
- **核心与特点**：英语 \| 简体中文 \| 日本语 \| 한국어 \| Русский \| 俄罗斯土耳其 \| Français 什么是 Open Code Review？：Open Code Review 是一款基于 AI 的代码审查 CLI 工具。它最初是阿里巴巴集团内部官方的人工智能代码审查助手，两年来已服务了数万名开发者，发现了数百万条代码缺陷。经过大规模彻底验证后，我们将其孵化为社区的开源项目。 特点与工程视角：属大模型与Agent开源项目，主力语言 Go；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 14. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **领域 / 分级 / 依据**：`IT与研发架构` · `track` · ★ 51,090 · 热度 63.9 · 制造相关度 `8`
- **核心与特点**：ClickHouse® 是一个开源的面向列的数据库管理系统，可以实时生成分析数据报告。 特点与工程视角：属IT与研发架构开源项目，主力语言 C++；聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进。

### 15. [juspay/hyperswitch](https://github.com/juspay/hyperswitch)
- **领域 / 分级 / 依据**：`IT与研发架构` · `track` · ★ 45,882 · 热度 63.2 · 制造相关度 `0`
- **核心与特点**：可组合的开源支付基础设施 我可以使用 Hyperswitch 做什么？快速入门（本地设置）托管沙箱（无需设置）\[负载测试\]\(loadtest/README.md) 社区与贡献 为什么选择 Hyperswitch？：Hyperswitch 是一个商业开源支付堆栈，专为实现规模、灵活性和开发人员体验而构建。 特点与工程视角：属IT与研发架构开源项目，主力语言 Rust；聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进。

## 4. 未来前沿技术风向 (Future Frontier)

### 1. [Motion Mamba 2.0: Autoregressive Diffusion Mamba for Long-Horizon Humanoid Control](https://arxiv.org/abs/2611.29897)
- **领域 / 分级 / 依据**：`AI工程与算力` · `track` · ▲ 77 upvotes · E1_research_paper · 制造相关度 `24`
- **核心与特点**：长视野、实时可控运动生成对于交互式动画和人形机器人至关重要，其中代理必须在移动时对不断变化的指令和空间目标做出响应。现有的自回归扩散方法增量地生成运动，但有限的注意力缓存限制了对遥远历史的访问，而重复去噪会带来大量的推理开销。 特点与工程视角：属AI工程与算力研究论文，关联代码仓 aigeeksgroup/motionmamba2.0；聚焦模型推理优化与算力工程底座，有助于降低私有化部署延迟与显存成本。

### 2. [WorldLeague: Benchmarking Physical Agency](https://arxiv.org/abs/2611.30989)
- **领域 / 分级 / 依据**：`制造与物理AI` · `track` · ▲ 11 upvotes · E1_research_paper · 制造相关度 `60`
- **核心与特点**：WorldLeague 对 13 个人工智能系统进行了 60 项模拟机器人任务的基准测试，涵盖探索、重新安排和适应，衡量进展和成功，以比较自主物理目标的实现情况。 特点与工程视角：属制造与物理AI研究论文，核心技术涉及 vision-language models, vision-language-action models, world-action models, embodied AI, physical AI，关联代码仓 xyangzhou/worldleague；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### 3. [World Models as Native Latent Action Models](https://arxiv.org/abs/2611.30898)
- **领域 / 分级 / 依据**：`制造与物理AI` · `horizon` · 领域相关 75 · E1_research_paper · 制造相关度 `0`
- **核心与特点**：大型且多样化的视频源，例如以自我为中心的人类视频和异构机器人录制，具有丰富的动态，但要么没有动作，要么没有共享的动作空间。潜在动作模型 (LAM) 可以恢复这些动态，但它们从头开始训练逆向和正向动态模型（IDM、FDM），在像素重建与潜在容量和准确性之间进行权衡。 特点与工程视角：属制造与物理AI研究论文，核心技术涉及 cs.CV, cs.LG, cs.RO；聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进。

### 4. [ShutongLiang/Neural-State-OS](https://github.com/ShutongLiang/Neural-State-OS)
- **领域 / 分级 / 依据**：`AI工程与算力` · `horizon` · ★ 364 · E2_early_breakout · 制造相关度 `30`
- **核心与特点**：*本地人工智能中用于情感、感觉和体现的神经操作系统* \[架构\]\(docs/ARCHITECTURE.md) · \[方法\]\(docs/METHODS.md) · \[状态空间\]\(docs/STATE_SPACE.md) · \[验证\]\(docs/VALIDATION.md) · \[实验\]\(docs/EXPERIMENTS.md) · 包含内容：**Gemma 4 31B IT BF16** CUDA 运行时，主要高保真版本；适用于 Apple 芯片和较低内存使用的 **Gemma 4 12B IT 4 位 MLX** 运行时；型号匹配的44轴写入器... 特点与工程视角：属AI工程与算力开源项目，主力语言 Python，开源协议 Apache-2.0，核心技术涉及 activation-steering, affective-computing, embodied-ai, gemma, mechanistic-interpretability；聚焦模型推理优化与算力工程底座，有助于降低私有化部署延迟与显存成本。

### 5. [mdiri-ai/SoduWork](https://github.com/mdiri-ai/SoduWork)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 7,288 · E2_early_breakout · 制造相关度 `8`
- **核心与特点**：**English** · \[简体中文\]\(README.zh-CN.md) &gt; **中文文档入口：\[文档目录\]\(docs/README.zh-CN.md) · \[安装与启动\]\(docs/getting-started.md) · \[开发指南\]\(docs/development.md)** Already added an API key? Start here: 1. **Add a chat model as well.** Under **Capabilities → Model catalog**, find the service you connected, choose **Add model**, enter the provider&#x27;s exact model ID, select **Chat model**, and save. Saving a service credential alone does not create a selectable model. 2. 特点与工程视角：属大模型与Agent开源项目，主力语言 JavaScript，开源协议 MIT，核心技术涉及 agent-harness, agent-orchestration, agent-workflows, ai-agents, ai-workflows；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 6. [wangzan101/Mika](https://github.com/wangzan101/Mika)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 9,809 · E2_early_breakout · 制造相关度 `0`
- **核心与特点**：**手机上的人工智能助手：说出您的需要，它就会运行您的应用程序和网络，直到完成。**它在隐藏的背景屏幕上运行，因此您可以继续使用手机。英语 · \[简体中文\]\(docs/readme/README.zh-CN.md) · \[繁体中文\]\(docs/readme/README.zh-Hant.md) · \[日本语\]\(docs/readme/README.ja.md) · \[한국어\]\(docs/readme/README.ko.md) · \[西班牙语\]\(docs/readme/README.es.md) · \[土耳其\]\(docs/readme/README.tr.md)“向文件传输发送消息”：Mika 的聊天... 特点与工程视角：属大模型与Agent开源项目，主力语言 Kotlin，开源协议 Apache-2.0，核心技术涉及 accessibility, ai-agent, android, automation, jetpack-compose；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 7. [KKKKhazix/agent-autoloop](https://github.com/KKKKhazix/agent-autoloop)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 6,436 · E2_early_breakout · 制造相关度 `8`
- **核心与特点**：**让你的命令行 Agent 在后台自己接活、自己跟进到底；平时不烦你，遇到拿不准的事才发卡片找你拍板。** **中文** \| \[English\]\(README.en.md) 上手 · 场景模板 · 插件 · 内核 · 文档。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript，开源协议 MIT，核心技术涉及 ai-agents, automation, claude-code, cli, codex；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 8. [expo/exact](https://github.com/expo/exact)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 5,000 · E2_early_breakout · 制造相关度 `0`
- **核心与特点**：**全平台应用程序框架。代理本土。专为速度而生。毫不妥协。 ** Exact 是一个 **全平台** 框架，用于在 Web、iOS、macOS、Android 和 Linux 上构建真正的应用程序 - Windows 正在积极开发中，此外还有 tvOS、watchOS、Android TV 和终端。 Exact 不是一个“跨平台”框架。跨平台工具通常会牺牲每个平台的优势来维持最低的共同点。 特点与工程视角：属大模型与Agent开源项目，主力语言 Rust，开源协议 MIT，核心技术涉及 ai-agents, appkit, coding-agents, cross-platform, css；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 9. [vercel-labs/ui](https://github.com/vercel-labs/ui)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 6,950 · E2_early_breakout · 制造相关度 `0`
- **核心与特点**：代理构建和驱动下一代用户界面的行为库。键盘导航、焦点、选择、取消、弹出窗口、拖放以及他们所需的 ARIA 位于“@ui-sdk/core”中，并带有适用于 React、Vue、Svelte、Solid 和 Web Components 的适配器。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript，开源协议 Apache-2.0，核心技术涉及 accessibility, agent, agents, ai, aria；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 10. [simplexai-labs/linger](https://github.com/simplexai-labs/linger)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 4,251 · E2_early_breakout · 制造相关度 `0`
- **核心与特点**：Linger 是一个开源个人代理，具有在您的 PC 上本地运行的 Claude 级大脑。开源 · 本地 AI · 消费者 Mac 和 PC **克劳德级大脑，本地运行。** 12 GB GPU 上的 125B 模型，适用于日常 Mac 和 PC。 **您 PC 上的 Grok Bot 体验。** 本地推理零代币费用。 **忠实的人工智能助手。** 它会记住重要的事情，主动完成工作，并将您的数据保存在您的设备上。 特点与工程视角：属大模型与Agent开源项目，主力语言 TypeScript，核心技术涉及 agent-teams, local-llm, memory, personal-agent, proactive-agent；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 11. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ♥ 682 likes · E2_early_breakout · 制造相关度 `15`
- **核心与特点**：了解如何在本地运行 Inkling 2 Mini Uncensored - 阅读我们的指南。由 Atomic Chat 背后的团队构建，该应用程序可在本地和离线运行开放权重模型。 AtomicChat 未经审查的 Thinkingmachines/Inkling-2-Mini 版本（26.4B MoE，3.4B 活动循环核心；文本和图像输入；Apache-2.0，此存储库中的许可证）。 特点与工程视角：属大模型与Agent开源模型，核心技术涉及 gguf, llama.cpp, inkling2, uncensored, lora；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 12. [shanselman/gputaskman](https://github.com/shanselman/gputaskman)
- **领域 / 分级 / 依据**：`大模型与Agent` · `track` · ★ 3,734 · E2_early_breakout · 制造相关度 `0`
- **核心与特点**：**“htop”代表 GPU 内部的内容，而不仅仅是 GPU 的完整程度。** 具有 NVIDIA/AMD 遥测和 Intel WDDM 活动的 Windows，以及 Linux 和 WSL 支持（NVIDIA 无处不在，原生 Linux 上有 AMD 和 Intel；请参阅 Linux 和 WSL）和 Apple Silicon 上的 macOS（请参阅 macOS）。将每个进程的 GPU 内存和引擎活动与加载的运行时、模型文件和任务管理器连接起来的终端 UI 显示“已使用 15 GB”。这试图回答：*通过什么？模型重量？ 特点与工程视角：属大模型与Agent开源项目，主力语言 Python，开源协议 MIT；聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障。

### 13. [Build Training-Ready Physical AI Datasets with Two Prompts in NVIDIA Cosmos](https://developer.nvidia.com/blog/build-training-ready-physical-ai-datasets-with-two-prompts-in-nvidia-cosmos)
- **领域 / 分级 / 依据**：`大模型与Agent` · `horizon` · 领域相关 68 · E3_lab_frontier · 制造相关度 `50`
- **核心与特点**：由您的编码代理精心策划、增强、生成和标记物理 AI 数据。世界模型的准确性始于高质量、多样化的训练数据集。然而，捕获罕见缺陷、夜间事件和其他具有挑战性的场景既昂贵又耗时。将原始数据转换为训练就绪的数据集会增加复杂性，特别是在使用断开连接的工具和手动流程进行管理、标记、生成和评估时。 特点与工程视角：属大模型与Agent工程资讯，核心技术涉及 Agentic AI / Generative AI, Computer Vision / Video Analytics, Simulation / Modeling / Design, AI Agent, Blueprint；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### 14. [Pruning Autonomous Driving VLAs: What to Preserve for Reasoning and Action](https://arxiv.org/abs/2611.31240)
- **领域 / 分级 / 依据**：`制造与物理AI` · `horizon` · 领域相关 60 · E1_research_paper · 制造相关度 `0`
- **核心与特点**：自动驾驶的推理视觉-语言-动作 (VLA) 模型使用思维链 (CoT) 推理来指导动作生成，但会产生大量的内存和计算成本。我们研究这些模型的结构化修剪，重点是保留场景理解和轨迹预测。 特点与工程视角：属制造与物理AI研究论文，核心技术涉及 cs.CV, cs.LG, cs.RO；聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进。

### 15. [Can Multimodal Fusion MakeSense for Embodied Vision in Degraded Sensing?](https://arxiv.org/abs/2611.30836)
- **领域 / 分级 / 依据**：`计算机视觉` · `horizon` · 领域相关 48 · E1_research_paper · 制造相关度 `30`
- **核心与特点**：实体视觉系统依靠互补传感器来感知条件变化并采取行动。即使接受任意传感器子集的模型也可能表现出负融合：添加传感器会增加预测误差。我们提出了 MakeSense，一个多模式融合框架，它在私有流中保留传感器特定的证据，并通过共享瓶颈令牌组合信息。 特点与工程视角：属计算机视觉研究论文，核心技术涉及 cs.CV, cs.AI, cs.LG, cs.RO；聚焦视觉感知与多模态理解，可评估向产线外观检测及边缘推理迁移。

## 制造业生产与工业视觉专题 (Manufacturing & Physical AI)

### M1. [The hidden reason most robots fail on the factory floor](https://therobotreport.com/the-hidden-reason-most-robots-fail-on-the-factory-floor)
- **制造相关度 / 领域 / 分级**：`88` · `制造与物理AI` · `watch`
- **核心与特点**：埃文·比尔德 (Evan Beard) 解释了人工智能原生机器人如何使自动化更容易编程，并帮助美国制造业在全球竞争。在机器人报告播客的第 270 集中，我们采访了 Standard Bots 的联合创始人、首席执行官兼首席工程师 Evan Beard。 Standard Bots 是美国最大的人工智能原生工业机器人制造商之一。 Standard Bots 在内部开发了从硬件、软件到人工智能的整个机器人堆栈。 特点与工程视角：属制造与物理AI工程资讯，核心技术涉及 Autonomous Mobile Robots (AMRs), Cobot Arms, Manufacturing, News, Opinion；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M2. [The manufacturing data gap holding back physical AI](https://therobotreport.com/the-manufacturing-data-gap-holding-back-physical-ai)
- **制造相关度 / 领域 / 分级**：`80` · `制造与物理AI` · `watch`
- **核心与特点**：希望部署自主机器人的制造商必须缩小工业数据收集、互操作性和质量反馈方面的差距。截至 2026 年，机器人和物理人工智能公司已筹集近 480 亿美元，但在工业环境中推出完全自主的机器还不是必然的。为了让机器人超越受控环境进入制造车间，它们需要现实世界的数据来学习。 特点与工程视角：属制造与物理AI工程资讯，核心技术涉及 Artificial Intelligence, Manufacturing, Markets / Industries, News；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M3. [OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228](https://opencv.org/opencv-to-nvidia-isaac-sim-building-the-physical-ai-pipeline-opencv-live-228)
- **制造相关度 / 领域 / 分级**：`68` · `计算机视觉` · `watch`
- **核心与特点**：NVIDIA Isaac Sim™ 是一个开源参考框架，用于在基于物理的虚拟环境中进行机器人模拟、测试和合成数据生成。它是一个功能强大的系统，可以从多个来源获取数据，例如计算机辅助设计 (CAD)、统一机器人描述格式 (URDF) 或现实世界的捕获。 \[…\]。 特点与工程视角：属计算机视觉工程资讯，核心技术涉及 Events, ai, artificial intelligence, computer vision, nvidia；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M4. [WorldLeague: Benchmarking Physical Agency](https://arxiv.org/abs/2611.30989)
- **制造相关度 / 领域 / 分级**：`60` · `制造与物理AI` · `track`
- **核心与特点**：WorldLeague 对 13 个人工智能系统进行了 60 项模拟机器人任务的基准测试，涵盖探索、重新安排和适应，衡量进展和成功，以比较自主物理目标的实现情况。 特点与工程视角：属制造与物理AI研究论文，核心技术涉及 vision-language models, vision-language-action models, world-action models, embodied AI, physical AI，关联代码仓 xyangzhou/worldleague；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M5. [28 Zero-Day Findings in Under Two Days. Is Robotics Security Keeping Pace?](https://spectrum.ieee.org/zero-day-robotics-vulnerabilities-vicone-security)
- **制造相关度 / 领域 / 分级**：`58` · `制造与物理AI` · `watch`
- **核心与特点**：VicOne 利用支持物理 AI 生态系统的软件和工具的 AI 辅助研究，在不到两天的时间内确定了 28 个初步的零日发现。其中包括由 Google、NVIDIA 和 Meta 等开发或维护的项目。根据初步验证，所有 28 个发现均被归类为零日漏洞。 特点与工程视角：属制造与物理AI工程资讯，核心技术涉及 Cybersecurity, Robot-safety, Zero-day-vulnerabilities, Robots, Physical-ai；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M6. [Humyn Labs raises $47M to collect real-world data for robotics](https://therobotreport.com/humyn-labs-raises-47m-to-collect-real-world-data-for-robotics)
- **制造相关度 / 领域 / 分级**：`58` · `制造与物理AI` · `watch`
- **核心与特点**：Humyn Labs 为前沿人工智能实验室、机器人公司和世界模型开发人员提供从实际操作中收集的数据。 Humyn Labs 的联合创始人，从左到右，分别是 Ishank Gupta 和 Manish Agarwal。 \|来源：Humyn Labs Humyn Labs 是一家物理人工智能研究和部署公司，今天宣布在 A 轮融资中筹集了 4700 万美元。该公司表示，在运营六个月内，年收入也超过了 5000 万美元。 特点与工程视角：属制造与物理AI工程资讯，核心技术涉及 Artificial Intelligence, Artificial Intelligence / Cognition, Design / Development, Financial, Investments；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M7. [From Commercial Scale to Embodied Intelligence: The Next Challenge for Robotics](https://therobotreport.com/from-commercial-scale-to-embodied-intelligence-the-next-challenge-for-robotics)
- **制造相关度 / 领域 / 分级**：`58` · `制造与物理AI` · `watch`
- **核心与特点**：机器人技术正在迅速发展。新的人工智能模型和功能日益强大的硬件正在扩展机器感知、理解和执行的能力，使更具适应性和通用性的机器人更接近实际应用。但更强的能力并不会自动转化为商业准备。 特点与工程视角：属制造与物理AI工程资讯，核心技术涉及 Sponsored Content, Pudu Robotics；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M8. [huawei-csl/MACaQ](https://github.com/huawei-csl/MACaQ)
- **制造相关度 / 领域 / 分级**：`53` · `AI工程与算力` · `watch`
- **核心与特点**：&gt; 📣 **新闻：** 我们的 MACaQ 量化 **Qwen4-27B** 模型，与 **标准 llama.cpp** 兼容，即将推出！我们将在这里分享下载链接。 **用于本地推理的高质量 GGUF。超越文本的模型无关量化。** 使用 llama.cpp、vLLM、Diffusers 和 PyTorch 量化和运行文本、图像、视频和音频模型。 MACaQ 仅需 32.5 GB 设备内存即可在 64 分钟内量化 **122B 参数模型。 特点与工程视角：属AI工程与算力开源项目，主力语言 C++，开源协议 Apache-2.0，核心技术涉及 ascend, audio, audio-generation, diffusers, gguf；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M9. [From Pixels to Physical AI: Building the Visual Cortex for Intelligent Robots – OpenCV Live! 232](https://opencv.org/from-pixels-to-physical-ai-building-the-visual-cortex-for-intelligent-robots-opencv-live-232)
- **制造相关度 / 领域 / 分级**：`53` · `计算机视觉` · `watch`
- **核心与特点**：Computer vision has long been about helping machines recognize what’s in front of them. Physical AI raises the bar: robots also need to know where objects are, how far away they are, how a scene is changing, and what to do about it. In this \[…\]。 特点与工程视角：属计算机视觉工程资讯，核心技术涉及 Events, ai, artificial intelligence, computer vision, NVidia Jetson；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

### M10. [EVOLCORE/FalconEye-FPV](https://github.com/EVOLCORE/FalconEye-FPV)
- **制造相关度 / 领域 / 分级**：`53` · `制造与物理AI` · `watch`
- **核心与特点**：Autonomous AI FPV Drone System: Edge AI vision (YOLO11/TensorRT), visual tracking &amp; collision intercept, multi-drone airborne mesh swarms, military thermal night vision, satellite tactical map &amp; killboxes, anti-jamming optical flow, and multi-link bonding. 特点与工程视角：属制造与物理AI开源项目，主力语言 Python，核心技术涉及 autonomous-drone, betaflight, computer-vision, drone, edge-ai；与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 65 | 13715 | 65 papers (5 cats) |
| `github_rising` | `github` | `ok` | 70 | 8678 | 70 rising repos |
| `github_trending` | `github` | `ok` | 124 | 28119 | 124 repos across 10 pages |
| `hackernews` | `hackernews` | `ok` | 55 | 3145 | 55 HN stories |
| `huggingface_models` | `huggingface` | `ok` | 40 | 1073 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 2579 | 40 daily papers |
| `rss_feeds` | `rss` | `ok` | 180 | 23342 | 180 items across 13 feeds |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与领域相关性，不替代企业许可证合规、产线兼容性及安全验收。*
