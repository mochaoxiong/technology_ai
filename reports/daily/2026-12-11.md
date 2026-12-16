# TechPulse Radar 技术情报日报 (2026-12-11)

- **Run ID**: `20261211T000003Z`
- **基准时间 (UTC)**: `2026-12-11T00:00:03.897705+00:00`
- **发布状态**: `ok` — 核心源可用 6/7，公开实体 596 条
- **有效公开信号**: 596 条（制造/物理AI ≥30 分: 37 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 66 条 · LLM增强 0 条 · 中文翻译 129 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-11 技术情报雷达：覆盖 596 条公开技术信号**

- 增长最快 Top1：stablyai/orca（+3315.0/天 (实测24h)）
- 高关注 Top1：Qwen/Qwen4-35B-A3B（热度 76.0）
- 最新发布 Top1：How Hai Robotics doubled its contracted robots in three months（发布 12-10 23:49 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 37 项，重点关注：opensetlabs/openset-llm、From Pixels to Physical AI: Building the Visual Cortex for Intelligent Robots – OpenCV Live! 232、Enable Reasoning-Based Robotic Navigation with NVIDIA Alpamayo。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [How Hai Robotics doubled its contracted robots in three months](https://therobotreport.com/how-hai-robotics-doubled-its-contracted-robots-in-three-months)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-10 23:49 UTC
- **概述**：HaiPick Climb 是一种简化的 ASRS，它使用高大的移动机器人，可以在狭窄的过道中拾取高达 12 米（39.4 英尺）的垃圾箱。
- **核心与特点**：
  - HaiPick Climb 在运动服饰公司安踏的仓库中投入使用。 \|来源：海机器人
  - Hai Robotics 本周宣布，截至 2019 年底，全球客户项目已签约超过 20,000 台 HaiClimber 机器人。
  - 这是 2026 年 8 月其 10,000 台机器人里程碑宣布的数字的两倍。

#### 2. [sqlite-utils migrations, for repeatably applying schema changes to a SQLite database (Advent Day 10)](https://simonwillison.net/2026/Dec/10/sqlite-utils-migrations)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `watch` · 频道匹配 45 · 发布 12-10 23:29 UTC
- **概述**：sqlite-utils 迁移，用于将架构更改重复应用到 SQLite 数据库（降临日 10） 我在 7 月的版本 4 中添加了数据库迁移到 sqlite-utils，然后今天我…。
- **核心与特点**：
  - 今天的视频展示了如何使用 CLI 工具创建和修改表，将这些更改记录在 migrations.py 文件中，然后可以…

#### 3. [sqlite-utils 4.3](https://simonwillison.net/2026/Dec/10/sqlite-utils)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `watch` · 频道匹配 45 · 发布 12-10 23:17 UTC
- **概述**：版本：sqlite-utils 4.3 正如本月越来越多的情况一样，在 sqlite-utils 中录制有关迁移的降临日历视频启发我添加一个新功能：您现在可以…。
- **核心与特点**：
  - 下面是一个示例： sqlite-utils create-tablecreatures.db\\creativesidintegernametext--pkid-Rsqlite-utilsadd-columncreatures.db\\…
  - 构建该文件后，您可以将这些迁移应用到数据库，如下所示：sqlite-utils migrate Creations.db 标签：sqlite-utils…

#### 4. [How Jamf built an agentic AI assistant with Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/how-jamf-built-an-agentic-ai-assistant-with-amazon-bedrock-agentcore)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 53 · 发布 12-10 22:29 UTC
- **概述**：Jamf 在 AWS 上构建了一个生产代理 AI 助手，让 IT 管理员可以用自然语言查询他们的 Apple 设备群。
- **核心与特点**：
  - 本文将介绍 Jamf 如何使用 Amazon Bedrock、Strands Agents SDK 和 Amazon Bedrock AgentCore 构建、迁移和扩展它，并…

#### 5. [Black Forest Labs acquires mimic robotics](https://therobotreport.com/black-forest-labs-acquires-mimic-robotics)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 75 · 发布 12-10 21:46 UTC · 🏭 制造 `53`
- **概述**：imit Robotics 将加入 Black Forest Labs，并作为该公司的专门机器人部门 Black Forest Labs Robotics 运营。
- **核心与特点**：
  - 模仿机器人公司表示，它专门为模仿人体解剖学而制造了机器人手。 \|来源：黑森林实验室
  - Black Forest Labs 收购了 Mitmic Robotics，这是一家总部位于苏黎世的全栈机器人公司，为工厂生产通用机器人。
  - imit 由苏黎世联邦理工学院的研究人员于 2024 年创立，为机器人创建视频动作模型，同时构建自己的全栈机器人系统……

#### 6. [Build conversational voice agents on WebRTC with Amazon IVS](https://aws.amazon.com/blogs/machine-learning/build-conversational-voice-agents-on-webrtc-with-amazon-ivs)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业视觉、多模态与语音 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-10 21:29 UTC
- **概述**：了解如何使用 Amazon IVS Real-Time Streaming 和 Amazon Nova 2.5 Sonic 在 WebRTC 上构建对话式语音代理。
- **核心与特点**：
  - 无头 Linux Go 服务加入 Amazon IVS 阶段，通过 WebRTC 接收浏览器音频，并通过 Amazon Bedrock 连接到 Nova 2.5 Sonic…

#### 7. [Anthropic Urges Developers to Strip Outdated Structure from Agent Harnesses](https://infoq.com/news/2026/12/anthropic-agent-harnesses)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · 频道匹配 60 · 发布 12-10 17:59 UTC
- **概述**：Anthropic 发布了“Unhobbling Agent Harnesses”。
- **核心与特点**：
  - 它认为Agent 工具应该消除旧的Claude模型所需的结构，因为前沿模型现在可以检查他们的工作并……
  - 这篇文章重点介绍了会增加成本而不提高准确性的反模式，并包括匹配提示审核和利用审核命令……
  - 作者：罗伯特·克扎钦斯基

#### 8. [Accelerate data preparation with the Amazon SageMaker AI optimizer](https://aws.amazon.com/blogs/machine-learning/accelerate-data-preparation-with-the-amazon-sagemaker-ai-optimizer)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-10 17:09 UTC
- **概述**：Amazon SageMaker AI 优化器是一种代理引导的体验，可将您从任务描述带到训练就绪的数据。
- **核心与特点**：
  - 这篇文章介绍了数据准备阶段：生成合成标记数据、对其质量进行评分、自信地标记……

#### 9. [From approval to enforcement: How Hyland and AWS built AI agent governance with AgentCore](https://aws.amazon.com/blogs/machine-learning/from-approval-to-enforcement-how-hyland-and-aws-built-ai-agent-governance-with-agentcore)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-10 17:02 UTC
- **概述**：Hyland 和 AWS 在 Amazon Bedrock AgentCore 上构建并测试了一个原型，为每个 AI Agent版本提供经过签名、委员会批准的通行证，并在每次调用时检查它。
- **核心与特点**：
  - 了解什么是通行证、呼叫如何通过两个治理检查点，以及如何在不停止其他代理版本的情况下暂停或撤销一个代理版本。

#### 10. [Develop NVIDIA OptiX Applications Faster with MockOptix](https://developer.nvidia.com/blog/develop-nvidia-optix-applications-faster-with-mockoptix)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 75 · 发布 12-10 17:00 UTC
- **概述**：AI 编程 Agent 可以快速重构您的 NVIDIA OptiX 应用程序或添加新功能。
- **核心与特点**：
  - 对 API 调用或复杂结构内容的更改可以……
  - NVIDIA OptiX 工具包提供 MockOptix、严格的基于 Google Mock 的测试以及可读的匹配器，可将应用程序的交互转变为…
  - 这篇文章向您展示如何使用 MockOptix 跨三个工作流程测试 AI 辅助的 OptiX 应用程序更改。

#### 11. [Meta and NVIDIA Accelerate a Muse Spark Open Pretraining Workload 4× on Vera Rubin NVL72 with TorchTitan](https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 基础大模型与推理` · `watch` · 频道匹配 45 · 发布 12-10 16:52 UTC
- **概述**：Meta 的 PyTorch 团队和 NVIDIA 在 NVIDIA Vera Rubin NVL72 上将基于 Muse Spark Open 预训练建模的工作负载速度比初始 NVIDIA GB300 NVL72 基准提高了 4 倍，其中…。
- **核心与特点**：
  - 结果反映了推进开放人工智能所需要的内容：开放模型、可以检查和扩展的培训软件开发人员以及为……构建的系统。
  - 这些结果是在 Meta 所支持的早期访问 Vera Rubin NVL72 系统上测量的。
  - 它们反映了深度的硬件-软件协同设计：机架级 NVL72 专为专家混合 (MoE) 培训和部署而构建。

#### 12. [Teradyne Robotics sues China’s Dobot over cobot patents](https://therobotreport.com/teradyne-robotics-sues-chinas-dobot-over-cobot-patents)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-10 16:27 UTC
- **概述**：泰瑞达丹麦子公司泰瑞达机器人公司 (Teradyne Robotics A/S) 正在起诉中国协作机器人制造商 Dobot 侵犯其专利。
- **核心与特点**：
  - 优傲机器人第 7 代协作机器人平台将于 2026 年 9 月推出。资料来源：优傲机器人
  - 该诉讼指控优傲机器人侵犯了其技术相关专利。
  - 泰瑞达 (Teradyne) 旗下的优傲机器人 (Universal Robots) 自 2005 年成立以来，已售出超过 100,000 个协作机器人手臂。

#### 13. [Unpatched critical vulnerabilities in orjson](https://lobste.rs/s/ovxbaa)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 34 pts · 发布 12-10 15:16 UTC
- **概述**：未修补的 orjson 缺陷可能会导致代码执行和 JSON 缓存中毒。
- **核心与特点**：
  - 我们解释风险、展示漏洞并提供迁移选项，包括meteorjson。
  - orjson（一个用于处理 JSON 的 Python 库）中未修补的漏洞可能允许在序列化不受信任的数据时执行任意代码…
  - Trail of Bits 和 OpenAI 独立发现了库中的漏洞，两个团队都在测试中展示了代码执行情况。

#### 14. [Your Fine-Tune Has a Partner. Ship Them Together or Not at All.](https://builder.aws.com/content/3MTc5WD4ClbLaeIk6hlbnGZTzT6/your-fine-tune-has-a-partner-ship-them-together-or-not-at-all)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · ♥ 10 reactions · 发布 12-10 14:45 UTC
- **概述**：经过微调的模型是针对一个系统提示进行训练的，并且该服务必须在每次调用时发送准确的文本。
- **核心与特点**：
  - 我的数据集构建器打破了这对，没有出现错误：它将旧存根烘焙成 2,956 行。
  - 这会构建一个检查，在您支付 Amazon Bedrock 上的训练费用之前证明这一对，并控制 GitHub Actions 中的每个更改：计算…
  - 代码、测试和示例数据都是公开的。

#### 15. [Audi Alteram Partem: What Readers Asked Cernis to Do Next](https://kenwalger.com/blog/seo-discoverability/audi-alteram-partem-what-readers-asked-cernis-to-do)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · ♥ 11 reactions · 发布 12-10 14:07 UTC
- **概述**：我最近发表了一篇审计文章，承认它看不到的东西，并询问读者下一步应该做什么。
- **核心与特点**：
  - 他们在一天之内就给出了答复，而且比我希望的要好。
  - 他们是这样说的……
  - Cernis 0.2.0 已发布。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 172,644 · +3315.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 16,428 · +1666.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开放模型
  - 免费、私有、开源：无代币成本，没有任何东西离开您的机器，Apache 2.0

#### 3. [hindsightai/hindsight](https://github.com/hindsightai/hindsight)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 69,639 · +1306.0/天 (实测24h)
- **概述**：Hindsight™ 是一种代理记忆系统，旨在创建能够随着时间的推移进行学习的智能代理。
- **核心与特点**：
  - 每个银行的选择加入策略，根据 45 种模式扫描每个保留的机密和 PII，然后编辑匹配…
  - 为您的 Agent添加事后诸葛亮 — LLM Wrapper · 集成 · 编程 Agent · MCP
  - 支持代理反思客户有当前产品文档无法解答的问题的机会。

#### 4. [XiaomingX/ai-money-maker-handbook](https://github.com/XiaomingX/ai-money-maker-handbook)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 10,949 · +1280.0/天 (实测24h)
- **概述**：ai副业赚钱大集合，教你如何利用ai做一些副业项目，赚取更多额外收益。
- **核心与特点**：
  - 第446章：利用 Agent 接入海外广告 API 赚取高额佣金
  - SaaS 化工具：针对特定开发痛点（如代码审查、API 模拟）的 AI 生产力工具。
  - 第444章：代客安装 OpenClaw 与 Claude Code 赚取服务费

#### 5. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 端侧大模型与本地推理` · `track` · ★ 21,720 · +1127.0/天 (实测24h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、知识库编排、插件系统 / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ / Matrix e.g.
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 6. [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / 工业视觉、多模态与语音 / AI Agent 与 AI 编程工程` · `track` · ★ 7,358 · +1058.0/天 (实测24h)
- **概述**：适用于桌面的一体化本地 AI 工作室。
- **核心与特点**：
  - 聊天、图像和视频生成以及编程 Agent 在一个免费的开源应用程序中。
  - 无需 Docker、无需终端、无需云。
  - 本地视频长达 15 秒，保持其颜色，并在渲染时进行预览

#### 7. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 59,776 · +966.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 8. [tt-a1i/archify](https://github.com/tt-a1i/archify)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 107,448 · +566.0/天 (实测24h)
- **概述**：将任何想法、计划或代码库转化为交互式图表或一页答案。
- **核心与特点**：
  - 10 种图表类型、架构诊断、故事视频和 PR 演练。
  - Claude代码、法典、光标等的特工技能。
  - 将您想要理解、计划或分享的任何内容转变为交互式视觉效果。

#### 9. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 138,691 · +559.0/天 (实测24h)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 10. [jesdga95/basalt](https://github.com/jesdga95/basalt)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `track` · ★ 5,659 · +554.0/天 (实测24h)
- **概述**：针对 NVIDIA Blackwell 优化的本地推理引擎。
- **核心与特点**：
  - 具有 AVX2 的 Linux x86-64，或具有 NVIDIA Blackwell GPU（计算能力 12.0）的 Windows 10 1903+ x64（平台）。
  - 或者 RTX Spark 笔记本电脑：带有 N1X 集成 Blackwell GPU (12.1) 和 CUDA 13.4+ (Arm64) 的 Windows on Arm。
  - CMake 3.24+ 和 Ninja、GCC 13+ (Linux)、Python 3.12+，以及足够的系统 RAM 供不适合 VRAM 的专家使用。

#### 11. [ethanplusai/sellbird](https://github.com/ethanplusai/sellbird)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 10,324 · +547.0/天 (实测24h)
- **概述**：塞尔伯德（原名哈维）。
- **核心与特点**：
  - 在您的 Claude 或 ChatGPT 计划上运行的开源外展平台。
  - 寻找公司和决策者，验证电子邮件，撰写个人冷电子邮件，发送并处理回复。
  - Sellbird 是一个可以端到端运行或在任何步骤停止的管道。

#### 12. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 7975 likes · +462.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 13. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2485 likes · +421.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 14. [ideogram-ai/Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `track` · ♥ 629 likes · +366.0/天 (实测24h)
- **概述**：用于图像到图像的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to image
  - 运行栈 / 框架：diffusers
  - 关键能力标签：diffusers, image to image, image editing, text to image

#### 15. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 95,853 · +1216 stars/24h (GH Trending)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行代理。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 如果没有明确表明您的项目是…，请勿在您自己的项目中使用 T3 代码名称、文字标记、徽标或品牌。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 7975 likes · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 3212 likes · 热度 76.0
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2485 likes · 热度 76.0 · 🏭 制造 `30`
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 4. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 270,205 · 热度 73.7
- **概述**：爱马仕代理\|爱马仕桌面。
- **核心与特点**：
  - 300 多个模型 — 使用 \`/model\` 选择其中任何一个
  - API 密钥 — 列入白名单的机密（Telegram、OpenRouter、OpenAI、Anthropic、ElevenLabs），仅适用于 \`--migrate-secrets\`
  - 但如果您不想为模型、网络搜索、图像生成、TTS 和云浏览器收集五个单独的 API 密钥，Nous Portal…

#### 5. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1424 likes · 热度 72.6 · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 6. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1348 likes · 热度 72.1 · 🏭 制造 `30`
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 7. [I Wanted to Build Something Using AI... So I Made a Ninja Game That Learns From You](https://dev.to/necoz/i-wanted-to-build-something-using-ai-so-i-made-a-ninja-game-that-learns-from-you-2dpn)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 145 reactions · 热度 72.0
- **概述**：哟开发者！！
- **核心与特点**：
  - 所以，几天前，我正在考虑使用人工智能来构建一些东西。

#### 8. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 136 reactions · 热度 72.0
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 9. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 172,644 · 热度 71.0
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 10. [Proofs for free](https://lobste.rs/s/rdrc21)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 86 pts · 热度 70.8
- **概述**：一种令人愉快的语言，具有友好的错误消息、出色的性能、较小的资源，并且没有运行时异常。
- **核心与特点**：特点：标签 programming。

#### 11. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 基础大模型与推理` · `track` · ★ 159,529 · 热度 70.6
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置“GRAPHIFY_QUERY_LOG_DISABLE=1”以选择退出，或设置“GRAPHIFY_QUERY_LOG=/dev/null”以静默而不禁用代码路径。

#### 12. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 158,862 · 热度 70.6
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行“claude”。

#### 13. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `track` · ★ 147,565 · 热度 70.1
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent创业投资分析

#### 14. [iptv-org/iptv](https://github.com/iptv-org/iptv)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 146,404 · 热度 70.1
- **概述**：来自世界各地的公开 IPTV 频道集合。
- **核心与特点**：
  - API 文档可以在 iptv-org/api 开源仓库中找到。
  - 只需将播放列表之一的链接粘贴到任何支持直播的视频播放器中，然后按_打开_。
  - 可以在 PLAYLISTS.md 文件中找到其他播放列表的链接。

#### 15. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 138,691 · 热度 69.8
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 5,255 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation](https://arxiv.org/abs/2612.14607)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 机器学习与科学智能 / 基础大模型与推理` · `track` · ▲ 12 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：SpatialRT 将物理与渲染分离，以实现大规模并发的真实感体现模拟，通过零镜头传输加速强化学习、模仿和世界动作模型训练…。
- **核心与特点**：特点：标签 generalist embodied agents, closed-loop interaction, online reinforcement learning, interactive imitation learning，关联代码仓 xkqin/spatialrt。

#### 3. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 475 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 4. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 550 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 5. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 543 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 6. [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 284 · E2_early_breakout
- **概述**：AWS 上用于汽车索赔裁决的全栈多 Agent AI。
- **核心与特点**：
  - Bedrock、Strands 代理、QLoRA、RAG、MCP、AgentCore 内存、护栏、人类循环。
  - 当汽车损坏时，保险公司的索赔理算员（检查索赔的人）决定支付什么。

#### 7. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 161 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - 用于浏览器自动化的 Playwright MCP 服务器，具有 11 个工具（2,443 个模式令牌，或 1,714 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 8. [Aryan95614/anvil-rt](https://github.com/Aryan95614/anvil-rt)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `horizon` · ★ 161 · E2_early_breakout · 🏭 制造 `61`
- **概述**：Anvil-1：在 8GB Jetson Orin Nano、GeForce RTX 或 Mac 上，&lt;4.8GB 的物理智能 3.3B Pi0.5 VLA 策略的 Rust + CUDA / cuda-oxy 运行时间为 323.4ms。
- **核心与特点**：
  - LIBERO（普通）：\`96.0%\` vs \`97.5%\` Dev · \`95.5%\` vs \`95.5%\` 密封（\`191/200\` 平局，\`p = 1.000\`）
  - LIBERO-Plus（视觉/姿势/语言转变）：\`88.0%\` vs \`86.9%\` Dev · \`83.5%\` vs \`86.5%\` 密封

#### 9. [punit2911/Hirepanel](https://github.com/punit2911/Hirepanel)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 端侧大模型与本地推理` · `horizon` · ★ 118 · E2_early_breakout
- **概述**：多 Agent简历筛选器，其中每个分数都需要简历中经过验证的报价。
- **核心与特点**：
  - 在本地开源模型 (Ollama) 上运行。
  - 提示注入屏蔽、盲编辑、人工批准、n8n + Discord + 电子邮件自动化、MCP 服务器、FastAPI、Docker。
  - 屏幕恢复显示有证据支持的分数，阻止即时注入技巧，然后在 Discord 上提醒招聘人员，并仅在……之后才向候选人发送电子邮件。

#### 10. [humanfia/qda](https://github.com/humanfia/qda)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 端侧大模型与本地推理 / 基础大模型与推理` · `horizon` · ★ 91 · E2_early_breakout · 🏭 制造 `30`
- **概述**：让编程 Agent设计 LLM 量化配方。
- **核心与特点**：
  - LLM量化配方，由代理人设计
  - 在 NVFP4 的 GLM-5.3-Flash 上，他们保留了 FP8 模型的 98.3%
  - 准确率，而最佳供应商检查点的准确率为 96.9%。

#### 11. [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 768 likes · E2_early_breakout
- **概述**：Cohere Transcribe 2 是一种适用于 14 种语言的开放权重 2B 参数语音识别 (ASR) 模型，是“cohere-transcribe-03-2026”的后续版本。
- **核心与特点**：
  - Cohere API 的文档，其中模型为“transcribe-2.0”和“transcribe-2.0-nano”。
  - \`CrispASR\` — GGUF 为本地 CPU 和 GPU（2B，Nano）构建。
  - 小批量延迟较低（对于 2B 模型，在带有“fast-gpu-asr”的一台 B200 上，60 秒的音频为 0.14 秒），并且 vLLM 支持 VAD 分段…

#### 12. [ideogram-ai/Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `track` · ♥ 629 likes · E2_early_breakout
- **概述**：用于图像到图像的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to image
  - 运行栈 / 框架：diffusers
  - 关键能力标签：diffusers, image to image, image editing, text to image

#### 13. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1424 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 14. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2485 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 15. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 7975 likes · E2_early_breakout
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 156 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +421.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +462.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +197.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +94.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 5. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +73.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 🤖 AI Agent 与 AI 编程工程（匹配 136 条 · 精选 Top 5）

#### 1. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · +9.0/天 (实测24h)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行栈 / 框架：gradio
  - 关键能力标签：gradio, mcp server

#### 2. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `72.1` · 分级 `track` · +165.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 3. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **信号指标**：热度 `72.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 4. [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap)
- **信号指标**：热度 `71.3` · 分级 `track` · +34.0/天 (实测24h)
- **概述**：BFS \`bfs_head_v1_qwen_2.1\` 的头/脸交换演示。
- **核心与特点**：
  - LoRA on Qwen-Image-2.1, with an optional
  - Qwen-Image-2.1 和 Viggle Turbo LoRA 均获得 Qwen 研究许可（非商业）。
  - Viggle turbo 6-step mode.

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.0` · 分级 `track` · +3315.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 👁️ 工业视觉、多模态与语音（匹配 76 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +421.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +462.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +197.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +135.0/天 (实测24h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 5. [facebook/sam3](https://huggingface.co/facebook/sam3)
- **信号指标**：热度 `76.0` · 分级 `track` · +106.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for mask generation.
- **核心与特点**：
  - 核心任务：mask generation
  - 运行栈 / 框架：transformers
  - 关键能力标签：transformers, sam3_video, feature extraction, sam3

#### 📊 机器学习与科学智能（匹配 52 条 · 精选 Top 5）

#### 1. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `57.4` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数 Transformer，它在 50,000 个开放权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。

#### 2. [Formal verification of Elixir&#x27;s set-theoretic types](https://lobste.rs/s/inzmh7)
- **信号指标**：热度 `54.9` · 分级 `track` · 增速待积累 (unknown)
- **概述**：我们使用 Lynx 和 Lean 正式验证了 Elixir 的类型系统实现满足文献中的 150 条定律，并在此过程中发现了十多个错误。
- **核心与特点**：
  - Elixir v1.21.0-rc.0 上周发布，通过它，我们正式验证了 Elixir 类型操作的实现满足 150…
  - 在此过程中，我们用精益的策略语言编写了超过 95,000 行代码（用于证明），并发现了十几个错误……
  - 这些法律是与 Lynx 一起制定的，这是我们上周宣布的一个项目。

#### 3. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `54.5` · 分级 `track` · 增速待积累 (unknown)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)

#### 4. [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting)
- **信号指标**：热度 `51.7` · 分级 `track` · +115 stars/7d (16.4/天)
- **概述**：Chronos：用于时间序列预测的预训练模型。
- **核心与特点**：
  - Chronos-2 在预训练模型中的 fev-bench、GIFT-Eval 和 Chronos Benchmark II 上实现了最佳性能。
  - Chronos-2：我们的第一个模型，为单变量、多变量和协变量预测任务提供零样本支持。
  - 在与 Chronos-Bolt 的正面对比中，它的胜率也超过 90%。

#### 5. [SpatialRT: Over 200x Acceleration for Photorealistic Embodied Simulation](https://arxiv.org/abs/2612.14607)
- **信号指标**：热度 `40.6` · 分级 `track` · 增速待积累 (unknown)
- **概述**：SpatialRT 将物理与渲染分离，以实现大规模并发的真实感体现模拟，通过零镜头传输加速强化学习、模仿和世界动作模型训练…。
- **核心与特点**：特点：标签 generalist embodied agents, closed-loop interaction, online reinforcement learning, interactive imitation learning，关联代码仓 xkqin/spatialrt。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 62 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +421.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +197.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `72.6` · 分级 `track` · +134.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 4. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `72.1` · 分级 `track` · +165.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 5. [openbmb/MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
- **信号指标**：热度 `71.1` · 分级 `track` · +51.0/天 (实测24h)
- **概述**：MiniCPM5-15B-A2.5B 是一种稀疏专家混合 (MoE) 模型，专为本机设备上代理而设计。
- **核心与特点**：
  - 在AA-Index基准测试中，其得分为11，在20B以下机型中排名第一。
  - 架构：\`MiniCPM5MoEForCausalLM\`
  - Codex CLI / Desktop（OpenAI Responses 协议，具有“命名空间”多Agent 工具直通）

#### 🗄️ 数据工程、数据库与知识检索（匹配 29 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `70.6` · 分级 `track` · +453 stars/24h (GH Trending)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置“GRAPHIFY_QUERY_LOG_DISABLE=1”以选择退出，或设置“GRAPHIFY_QUERY_LOG=/dev/null”以静默而不禁用代码路径。

#### 2. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：热度 `69.9` · 分级 `track` · +50.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 3. [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **信号指标**：热度 `63.0` · 分级 `track` · +43.5/天 (实测48h)
- **概述**：DuckDB是一个高性能分析数据库系统。
- **核心与特点**：
  - DuckDB 直接从本地磁盘或远程读取和写入各种文件格式，包括 CSV、Parquet、JSON 和 Excel…
  - 要测试性能，您可以运行“BUILD_BENCHMARK=1 BUILD_TPCH=1 make”，然后通过…从根目录执行多个标准基准测试。
  - 基准测试的详细信息请参阅我们的基准测试指南。

#### 4. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `61.8` · 分级 `track` · +469.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 5. [Bennettxai/FounderOS](https://github.com/Bennettxai/FounderOS)
- **信号指标**：热度 `43.8` · 分级 `track` · +19 stars/24h (GH Trending)
- **概述**：开源、单一运营商业务指挥中心。
- **核心与特点**：
  - 运营一家单人运营的公司，作为人工智能辅助部门（通信、漏斗、社交、财务、代理和知识图谱），从一个现场…
  - FounderOS 将小型企业的移动部分整合到一个地方：客户、
  - Bun 和 G-Brain CLI，用于本地知识搜索。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 106 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.0` · 分级 `track` · +3315.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `70.6` · 分级 `track` · +453 stars/24h (GH Trending)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置“GRAPHIFY_QUERY_LOG_DISABLE=1”以选择退出，或设置“GRAPHIFY_QUERY_LOG=/dev/null”以静默而不禁用代码路径。

#### 3. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `70.6` · 分级 `track` · +201 stars/24h (GH Trending)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行“claude”。

#### 4. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **信号指标**：热度 `70.1` · 分级 `track` · +123 stars/24h (GH Trending)
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent创业投资分析

#### 5. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.6` · 分级 `track` · +208.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 60 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `76.0` · 分级 `track` · +421.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `72.6` · 分级 `track` · +134.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 3. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `72.1` · 分级 `track` · +165.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 4. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：制造相关 `30` · 热度 `69.9` · 分级 `track` · +50.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 5. [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- **信号指标**：制造相关 `30` · 热度 `67.2` · 分级 `track` · +84.0/天 (实测24h)
- **概述**：Qwen4-35B-A3B 适用于分层。
- **核心与特点**：
  - 一个确定的词是指原始词的概率为 90% 或以上的词。
  - 36 个提示中最难的提示，Ultra 得分为 91.87%，Balanced 得分为 90.62%，Compact 得分为 75.62%。
  - 超级和平衡非常接近。当原文确定下一个单词时，Ultra 在 0.04% 的情况下会更改它，而 Balanced 在 0.13% 的情况下会更改它。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 59 | 13495 | 59 papers (5 cats) |
| `devto` | `devto` | `ok` | 30 | 7591 | 30 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 56 | 9694 | 56 rising repos |
| `github_trending` | `github` | `ok` | 104 | 21485 | 104 repos across 10 pages |
| `hackernews` | `hackernews` | `error` | 0 | 25650 | front_page: ReadTimeout: The read operation timed out; recent: deadline exceeded |
| `huggingface_models` | `huggingface` | `ok` | 40 | 985 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1377 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 968 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 22 | 1036 | 22 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 24390 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
