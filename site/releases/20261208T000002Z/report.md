# TechPulse Radar 技术情报日报 (2026-12-08)

- **Run ID**: `20261208T000002Z`
- **基准时间 (UTC)**: `2026-12-08T00:00:02.845137+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 629 条
- **有效公开信号**: 629 条（制造/物理AI ≥30 分: 40 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 65 条 · LLM增强 0 条 · 中文翻译 129 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-08 技术情报雷达：覆盖 629 条公开技术信号**

- 增长最快 Top1：stablyai/orca（+3036.0/天 (实测24h)）
- 高关注 Top1：Qwen/Qwen4-35B-A3B（热度 76.0）
- 最新发布 Top1：AMD acquires robotics simulation developer Robotec.ai（发布 12-07 22:08 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 40 项，重点关注：opensetlabs/openset-llm、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [AMD acquires robotics simulation developer Robotec.ai](https://therobotreport.com/amd-acquires-robotics-simulation-developer-robotec-ai)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-07 22:08 UTC
- **概述**：Deal 将 Robotec.ai 的模拟技术与 AMD 计算相结合，以简化测试并帮助开发人员更快地将机器人推向市场。
- **核心与特点**：
  - 芯片制造商 Advanced Micro Devices (AMD) 收购了 Robotec.ai，这是一家位于波兰华沙的机器人仿真软件开发商。
  - AMD did not disclose the terms of the deal.
  - Robotec.ai 的工具可让开发人员测试机器人在虚拟环境中的行为。

#### 2. [A web app for running live transcription through Cohere Transcribe 2](https://simonwillison.net/2026/Dec/7/transcribe-2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 工业视觉、多模态与语音` · `watch` · 频道匹配 53 · 发布 12-07 21:46 UTC
- **概述**：我让 Claude Opus 5.5 帮助构建了一个 Web 应用程序来练习模型，并升级模型以处理实时转录。
- **核心与特点**：
  - 新模型在 Hugging Face OpenASR 排行榜上得分很高。
  - 完整型号为 4.32GB，而 Nano 型号仅为 933MB。
  - Cohere 正在这里进行现场演示。

#### 3. [Introducing training, model deployment, and observability capabilities for SageMaker HyperPod EKS in SageMaker Studio](https://aws.amazon.com/blogs/machine-learning/introducing-training-model-deployment-and-observability-capabilities-for-sagemaker-hyperpod-eks-in-sagemaker-studio)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / 机器学习与科学智能` · `watch` · 频道匹配 45 · 发布 12-07 21:20 UTC
- **概述**：Amazon SageMaker HyperPod 现在将训练作业提交、模型部署和可观察性引入 Amazon SageMaker Studio。
- **核心与特点**：
  - 数据科学家可以提交 PyTorch 和 Ray 训练作业、部署模型并通过单页表单和嵌入式指标诊断工作负载…

#### 4. [21-Year-Old Linux Kernel Flaw Enables Firewall Bypass via Crafted IPv6 Packets](https://news.ycombinator.com/item?id=50800830)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · HN 110 pts · 发布 12-07 21:20 UTC
- **概述**：CVE-2026-139281 允许精心设计的 IPv6 数据包绕过状态 Linux 防火墙规则。
- **核心与特点**：
  - 查看受影响的内核、发行版、补丁和解决方法。
  - 披露了一个严重漏洞（CVE-2026-139281，CVSS 9.1），影响 Linux 内核的 IPv6 连接跟踪子系统，允许…
  - 由于可能存在未经授权访问内部服务的可能性，建议立即修补。

#### 5. [Unprivileged users can hijack TCP ports on Linux kernels since 4.11](https://news.ycombinator.com/item?id=50800677)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 310 pts · 发布 12-07 21:06 UTC
- **概述**：我写这封信是为了通知您有关 CVE-2026-143532 的信息，这是 Linux 内核 TCP 实现中的一个漏洞，允许非特权用户劫持属于其他用户的端口。
- **核心与特点**：
  - 该缺陷是在 v4.11 (2017) 中通过性能优化引入的，该优化在某些情况下跳过了冲突检查；修复保持…
  - 下面提供了攻击概念的确定性证明。
  - 所有未打补丁的内核无论使用何种配置都会受到影响。

#### 6. [Cohere Transcribe 2: Open-Weight Speech Recognition](https://news.ycombinator.com/item?id=50799662)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `track` · HN 202 pts · 发布 12-07 19:49 UTC
- **概述**：Cohere Transcribe 2：开放权重语音识别。
- **核心与特点**：「Cohere Transcribe 2: Open-Weight Speech Recognition」高关注技术动态。

#### 7. [The Winners of OpenCV AI Competition 2026](https://opencv.org/the-winners-of-opencv-ai-competition-2026)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `watch` · 频道匹配 83 · 发布 12-07 19:31 UTC
- **概述**：我们最近的竞赛要求团队使用 OpenCV 5 构建真实的东西并在 AWS 上运行。
- **核心与特点**：
  - 在 Devpost 上，有 6,337 人注册，团队在 8 月 26 日至 10 月 26 日为期两个月的构建阶段结束时提交了 522 个项目。
  - AWS 为 55 支团队提供云积分、Graviton 访问权限以及

#### 8. [Disruption with GitHub Actions](https://news.ycombinator.com/item?id=50799396)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 87 pts · 发布 12-07 19:30 UTC
- **概述**：获取提示、技术指南和最佳实践。
- **核心与特点**：
  - 就在您的收件箱中。

#### 9. [Inside Motional’s road to driverless robotaxis with Uber](https://therobotreport.com/inside-motionals-road-to-driverless-robotaxis-with-uber)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 30 · 发布 12-07 18:53 UTC
- **概述**：Motional 首席执行官 Laura Major 解释了该公司为何暂停商业部署、重新设计自动驾驶软件，并在没有安全驾驶员的情况下返回拉斯维加斯大道。
- **核心与特点**：
  - IONIQ 5 机器人出租车由 Motional 和现代汽车集团共同开发。 \|来源：动感
  - Motional 在拉斯维加斯的 Uber 上推出了首个完全无人驾驶的商业机器人出租车服务。
  - Motional 表示，它已在拉斯维加斯记录了超过 100 万英里的自动驾驶里程，其中一些配备了安全操作员。

#### 10. [Ask HN: Is Learning a Waste of Time?](https://news.ycombinator.com/item?id=50797973)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 241 pts · 发布 12-07 17:37 UTC
- **概述**：在过去 3 年左右的时间里，我花了约 3100 个小时构建了一个我一直希望存在的时间追踪器。
- **核心与特点**：
  - 我对放入应用程序中的计时器的小设计感到自豪，所以我在 Reddit 上分享了它。
  - 不久之后，尽管我只是真正询问了有关计时器设计的反馈，但有人进入线程并嘲笑该应用程序带走了我……

#### 11. [GitHub needs collective moderation primitives](https://news.ycombinator.com/item?id=50797440)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 172 pts · 发布 12-07 16:54 UTC
- **概述**：2026 年 12 月 7 日 标签： Dear-github, oss。
- **核心与特点**：
  - GitHub 目前让开源维护者很难集体调节（从而治愈）开源社区，部分原因是……
  - 为了加强公共性，GitHub 可以提供更好的原语，允许开源维护者进行协作和大规模应用审核……
  - GitHub 正面临严重的垃圾邮件问题。

#### 12. [Unify multi-service authentication for AI agents with AgentCore Gateway](https://aws.amazon.com/blogs/machine-learning/unify-multi-service-authentication-for-ai-agents-with-agentcore-gateway)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 90 · 发布 12-07 16:54 UTC
- **概述**：如果您构建可访问多个后端服务的AI Agent，则需要为每个后端服务使用不同的凭证。
- **核心与特点**：
  - Amazon Bedrock AgentCore Gateway 使用三种出站身份验证策略（3LO、2LO 和 IAM）将它们统一在单个 MCP 终端节点后面…

#### 13. [How Commonwealth Bank of Australia built agentic data lineage](https://aws.amazon.com/blogs/machine-learning/how-commonwealth-bank-of-australia-built-agentic-data-lineage)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-07 16:45 UTC
- **概述**：澳大利亚联邦银行和 AWS 生成 AI 创新中心在 Amazon Bedrock AgentCore 和 Amazon Neptune 上构建了 CommDataIQ，这是一个代理数据沿袭应用程序…。
- **核心与特点**：
  - 它回答有关银行数据资产的自然语言问题，并在几秒钟内模拟下游影响，从而将影响分析时间缩短…

#### 14. [Exit Signs: A deep dive into the backhaul infrastructure of residential proxies](https://news.ycombinator.com/item?id=50797112)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 148 pts · 发布 12-07 16:26 UTC
- **概述**：arXiv 论文 2612.07426 的摘要页面：退出标志：深入研究用户安装的住宅代理的回程基础设施。
- **核心与特点**：
  - arXivLabs 是一个框架，允许合作者直接在我们的网站上开发和共享新的 arXiv 功能。
  - 与 arXivLabs 合作的个人和组织都拥护并接受了我们开放、社区、卓越和用户的价值观……
  - arXiv 致力于这些价值观，并且只与遵守这些价值观的合作伙伴合作。

#### 15. [Phoenix AWS Quick User Group gets hands-on with agentic AI](https://aws.amazon.com/blogs/machine-learning/phoenix-aws-quick-user-group-gets-hands-on-with-agentic-ai)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-07 16:25 UTC
- **概述**：菲尼克斯地区 AWS 快速用户组在亚利桑那州坦佩的 Amazon PHX12 办公室举行了现场实践研讨会。
- **核心与特点**：
  - 与会者在 AWS Quick 中构建了代理、计划和工作流程，研究了最新版本，并分享了他们自己的用例。
  - 这篇文章回顾了这一天，并展示了如何在您所在的城市查找或创建用户组。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 163,175 · +3036.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 56,166 · +2393.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 3. [RinDig/icm-architect](https://github.com/RinDig/icm-architect)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 8,743 · +1480.0/天 (实测24h)
- **概述**：Agent 技能：将任何流程、想法或问题设计到 ICM 工作区（文件夹结构作为代理架构），或将现有文件夹重组为一个。
- **核心与特点**：
  - 论文：可解释的上下文方法：文件夹结构作为代理架构（Van Clief &amp; McDermott）
  - 没有 shell 的代理可以跳过它们。
  - 这些表格是它们的配方：管道、记录库、知识包（包括根据成绩单和研究构建的一个，每一个……

#### 4. [thesysdev/openui](https://github.com/thesysdev/openui)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 20,552 · +1294.0/天 (实测24h)
- **概述**：OpenUI 是一个全栈、与框架无关的生成式 UI 框架，围绕紧凑的流优先语言构建。
- **核心与特点**：
  - 令牌效率 - 与同等 JSON 相比，令牌数量最多减少 67%（请参阅基准）。
  - OpenUI Lang - 一种用于生成结构化 UI 的紧凑语言，专为流输出而设计。
  - 内置组件库 - 图表、表单、表格、布局等，可供使用或扩展。

#### 5. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 11,716 · +1122.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开放模型
  - 免费、私有、开源：无代币成本，没有任何东西离开您的机器，Apache 2.0

#### 6. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 136,796 · +1032.0/天 (实测24h)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 7. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 6452 likes · +626.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 8. [jesdga95/basalt](https://github.com/jesdga95/basalt)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `track` · ★ 4,004 · +612.0/天 (实测24h)
- **概述**：针对 NVIDIA Blackwell 优化的本地推理引擎。
- **核心与特点**：
  - 具有 AVX2 的 Linux x86-64，或具有 NVIDIA Blackwell GPU（计算能力 12.0）的 Windows 10 1903+ x64（平台）。
  - 或者 RTX Spark 笔记本电脑：Arm 上的 Windows，带有 N1X 的集成 Blackwell GPU (12.1)，从源代码 (Arm64) 构建。
  - CMake 3.24+ 和 Ninja、GCC 13+ (Linux)、Python 3.12+，以及足够的系统 RAM 供不适合 VRAM 的专家使用。

#### 9. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 4590 likes · +570.0/天 (实测24h)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 10. [andrewyng/openworker](https://github.com/andrewyng/openworker)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 21,913 · +570.0/天 (实测24h)
- **概述**：适用于日常工作的桌面应用程序。
- **核心与特点**：
  - 选择型号。打开设置 → 模型和密钥并连接提供商或本地模型。
  - 在 Mac 上，通过 macOS 内置的沙箱，无需安装任何内容即可获得相同的保护；在 Windows 上，通过隐藏的本地…
  - 选择您的工作文件夹。授予会话访问包含一些文本或 Markdown 注释的文件夹的权限。

#### 11. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 334,438 · +545.0/天 (实测24h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 12. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1422 likes · +354.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 13. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 2453 likes · +344.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 14. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 840 likes · +323.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 15. [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 550 likes · +255.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：Qwen4-35B-A3B 适用于分层。
- **核心与特点**：
  - 一个确定的词是指原始词的概率为 90% 或以上的词。
  - 36 个提示中最难的提示，Ultra 得分为 91.87%，Balanced 得分为 90.62%，Compact 得分为 75.62%。
  - 超级和平衡非常接近。当原文确定下一个单词时，Ultra 在 0.04% 的情况下会更改它，而 Balanced 在 0.13% 的情况下会更改它。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 6452 likes · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2717 likes · 热度 76.0
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 2453 likes · 热度 76.0
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 334,438 · 热度 75.0
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 5. [No Internet, No Problem: LoRa for an Off-Grid Alpine Hut](https://news.ycombinator.com/item?id=50793627)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 488 pts · 热度 73.5
- **概述**：使用 ESP32 和 EBYTE E32 在高山小屋和我父母的房子之间建立离网 LoRa 链路。
- **核心与特点**：
  - 我的家人在奥地利阿尔卑斯山拥有一间小小屋，没有互联网连接，仅由太阳能电池板供电。
  - 我想安装温度、太阳能输出和电池状态传感器并将其读数发送到仪表板，但我需要一种方法…
  - 幸运的是，我父母的家距离小屋直线距离只有3公里左右。

#### 6. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1422 likes · 热度 72.6 · 🏭 制造 `30`
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 7. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1399 likes · 热度 72.4 · 🏭 制造 `30`
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 8. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 217,990 · 热度 72.4
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 9. [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 213,688 · 热度 72.3
- **概述**：功能丰富的命令行音频/视频下载器。
- **核心与特点**：
  - brotli\\* 或 brotlicffi - Brotli 内容编码支持。均获得 MIT 1 2 许可
  - requests\\* - HTTP 库。用于 HTTPS 代理和持久连接支持。已获得 Apache-2.0 许可
  - mutagen\\* - 对于某些格式的“--embed-thumbnail”。根据 GPLv2+ 许可

#### 10. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 126 reactions · 热度 72.0
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 11. [avelino/awesome-go](https://github.com/avelino/awesome-go)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 198,193 · 热度 71.9
- **概述**：精选的精彩 Go 框架、库和软件列表。
- **核心与特点**：
  - 我们使用_Golang Bridge_社区Slack进行即时交流，请按照此处的表格加入。
  - AegisFlow - 用于路由、保护和监控 10 多个提供商之间的 LLM 流量的 AI 网关。
  - genieacs-mcp - MCP 服务器，让 AI 助手通过 GenieACS 搜索和管理 TR-069 路由器、ONT 和其他 CPE 设备。

#### 12. [kandinskylab/Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 1224 likes · 热度 71.1
- **概述**：用于原始分辨率增强 (×1) 和 ×2/×4 的漫射器捆绑包。
- **核心与特点**：
  - 25% 重叠，每次调用一个图块。
  - ComfyUI 设置指南中的示例工作流程。
  - BF16 变压器包括预先计算的零文本调节

#### 13. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 163,175 · 热度 70.7
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 14. [iptv-org/iptv](https://github.com/iptv-org/iptv)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 146,075 · 热度 70.1
- **概述**：来自世界各地的公开 IPTV 频道集合。
- **核心与特点**：
  - API 文档可以在 iptv-org/api 开源仓库中找到。
  - 只需将播放列表之一的链接粘贴到任何支持直播的视频播放器中，然后按_打开_。
  - 可以在 PLAYLISTS.md 文件中找到其他播放列表的链接。

#### 15. [ORGWorld: Benchmarking AI Agents as Collaborative Coworkers in Realistic Company Environments](https://arxiv.org/abs/2612.04464)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `track` · ▲ 82 upvotes · 热度 70.0
- **概述**：代理人能否在没有监督的情况下正确开展一整天的组织工作？
- **核心与特点**：
  - 我们推出 ORGWorld，这是 56 个模拟公司环境的基准，每个环境围绕九个业务系统构建了完整的九小时工作日…
  - 我们将专家评审和可解决性检查与业务成果、禁止行为和临时性的程序验证相结合…
  - 仅当完成所有必需的职责并且不发生禁止的行为时，工作日才算解决。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 4,616 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [What Transfers to Action: Linking VLM Capabilities to VLA Performance](https://arxiv.org/abs/2612.05699)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 工业制造、产线互联与物理 AI` · `track` · ▲ 21 upvotes · E1_research_paper
- **概述**：将视觉语言模型功能与下游视觉语言动作性能连接起来的系统框架表明，更强的 VLM 基准分数可以预测更高的闭环成功率，并且这些……。
- **核心与特点**：特点：标签 vision-language models, vision-language-action, VLA paradigm, VLM-VLA。

#### 3. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `track` · ★ 722 · E2_early_breakout
- **概述**：大语言模型(LLM)能否通过编辑权重来调试机器人？
- **核心与特点**：
  - 代码、65 行编辑、16 条实验日志和证据。
  - V2 和真实机器人实验正在进行中。
  - GPT-6 Astra 读取预训练的机器人策略的权重，并通过编辑 65 个Token 嵌入行来修复一类指令故障。

#### 4. [Denoising Predictive Coding: End-to-End Generative World Models](https://arxiv.org/abs/2612.07941)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 工业视觉、多模态与语音` · `deep_eval` · ▲ 14 upvotes · 共振×2 · E1_research_paper
- **概述**：世界模型根据过去的观察和行动预测环境如何演变，这是政策学习和规划的基础。
- **核心与特点**：
  - 然而，现有的随机世界模型以像素或在学习动态之前固定的面向重建的 VAE 特征进行预测。
  - 为了解决这个问题，我们提出了去噪预测编码（DPC），它将视频生成模型转变为联合嵌入预测……
  - 在现实世界的驾驶和导航中，DPC 改进了冻结表示和确定性预测。

#### 5. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 544 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 6. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 537 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 7. [FutureMLS-Lab/FlashStates](https://github.com/FutureMLS-Lab/FlashStates)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 423 · E2_early_breakout
- **概述**：为代理 LLM 推理解锁灵活的混合状态管理。
- **核心与特点**：
  - FlashStates 的 vLLM（FutureMLS-Lab/vllm、vLLM v0.33.0）和
  - 官方上的 GLM-5.3-Flash NVFP4、Qwen3.8-Flash-Next FP8 和 Nemotron 3 Super FP8 的 B200 镜像
  - 官方“vllm/vllm-openai:kimi-k31-cu134”映像上的 Kimi-K3.1-Pro 的 GB300 映像，带有 FlashStates 的 vLLM

#### 8. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 276 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 9. [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 284 · E2_early_breakout
- **概述**：AWS 上用于汽车索赔裁决的全栈多 Agent AI。
- **核心与特点**：
  - Bedrock、Strands 代理、QLoRA、RAG、MCP、AgentCore 内存、护栏、人类循环。
  - 当汽车损坏时，保险公司的索赔理算员（检查索赔的人）决定支付什么。

#### 10. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 160 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - 用于浏览器自动化的 Playwright MCP 服务器，具有 11 个工具（2,443 个模式令牌，或 1,714 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 11. [Aryan95614/anvil-rt](https://github.com/Aryan95614/anvil-rt)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `horizon` · ★ 155 · E2_early_breakout · 🏭 制造 `61`
- **概述**：Anvil-1：在 8GB Jetson Orin Nano、GeForce RTX 或 Mac 上，&lt;4.8GB 的物理智能 3.3B Pi0.5 VLA 策略的 Rust + CUDA / cuda-oxy 运行时间为 323.4ms。
- **核心与特点**：
  - LIBERO（普通）：\`96.0%\` vs \`97.5%\` Dev · \`95.5%\` vs \`95.5%\` 密封（\`191/200\` 平局，\`p = 1.000\`）
  - LIBERO-Plus（视觉/姿势/语言转变）：\`88.0%\` vs \`86.9%\` Dev · \`83.5%\` vs \`86.5%\` 密封

#### 12. [nhrbuilds/flashbrowse](https://github.com/nhrbuilds/flashbrowse)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 121 · E2_early_breakout
- **概述**：用于 AI Agent 的令牌压缩、AXTree 原生无头浏览器控制器和 MCP 服务器。
- **核心与特点**：
  - 纯 Rust 中的低于 100 毫秒的 CDP 自动化。
  - 用于 LLM 代理的单二进制浏览器控制器和令牌压缩引擎，

#### 13. [AI-Hypercomputer/tpu-codesign](https://github.com/AI-Hypercomputer/tpu-codesign)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 基础大模型与推理 / 端侧大模型与本地推理` · `horizon` · ★ 116 · E2_early_breakout
- **概述**：基于硬件的模型架构设计原则、MoE 协同设计模式、低精度数值以及用于在 Google Cloud TPU 上进行训练和服务的并行性指南。
- **核心与特点**：
  - Google 从头开始设计 TPU，以提高机器学习效率和总体拥有成本 (TCO) 的性能、交易……
  - 单页指南：\`docs/guide.md\`
  - 这本生活指南提供了实用的、基于硬件的架构设计原则、专家混合 (MoE) 协同设计模式……

#### 14. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 840 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 15. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1422 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 140 条 · 精选 Top 5）

#### 1. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +229.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +626.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +344.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · +570.0/天 (实测24h)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 5. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +168.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 🤖 AI Agent 与 AI 编程工程（匹配 133 条 · 精选 Top 5）

#### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `75.0` · 分级 `track` · +545.0/天 (实测24h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 2. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `72.4` · 分级 `track` · +74.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 3. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **信号指标**：热度 `72.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 4. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.7` · 分级 `track` · +3036.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 5. [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap)
- **信号指标**：热度 `70.5` · 分级 `track` · +41.0/天 (实测24h)
- **概述**：BFS \`bfs_head_v1_qwen_2.1\` 的头/脸交换演示。
- **核心与特点**：
  - LoRA on Qwen-Image-2.1, with an optional
  - Qwen-Image-2.1 和 Viggle Turbo LoRA 均获得 Qwen 研究许可（非商业）。
  - Viggle turbo 6-step mode.

#### 👁️ 工业视觉、多模态与语音（匹配 83 条 · 精选 Top 5）

#### 1. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +229.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +626.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +344.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · +570.0/天 (实测24h)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 5. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +169.0/天 (实测24h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 📊 机器学习与科学智能（匹配 51 条 · 精选 Top 5）

#### 1. [PramaLLC/BEN3](https://huggingface.co/PramaLLC/BEN3)
- **信号指标**：热度 `58.6` · 分级 `track` · +56.0/天 (实测24h)
- **概述**：BEN3（背景擦除网络）是我们的下一代图像和视频背景去除模型，由BackgroundErase / Prama LLC开发。
- **核心与特点**：
  - API：将完整的 BEN3 模型集成到您的应用程序和生产工作流程中。请参阅 API 文档。
  - 完整的 BEN3 管道引入了第二阶段融合网络，该网络联合处理输入图像和多个分割假设以…
  - 默认推理尺寸：1024×1024

#### 2. [The TorchTPU Book: A Free Guide to PyTorch on Cloud TPU, With Numbers You Can Check](https://dev.to/gde/the-torchtpu-book-a-free-guide-to-pytorch-on-cloud-tpu-with-numbers-you-can-check-28cj)
- **信号指标**：热度 `47.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：TorchTPU 书籍是一本免费的在线书籍，供 PyTorch 工程师将真实模型从 CUDA 迁移到云端…。
- **核心与特点**：
  - 标记为 pytorch、tpu、机器学习、googlecloud。
  - TorchTPU 是 Google Cloud TPU 的开源原生 PyTorch 后端，由 Google 与 Meta 的 PyTorch 团队共同构建。
  - 您将 torch.device(&quot;cuda&quot;) 更改为 torch.device(&quot;tpu&quot;) 并将 backend=&quot;nccl&quot; 更改为 backend=&quot;tpu_dist&quot;。

#### 3. [VideoPkg: Bringing Code-as-Action to Small Video Agents](https://arxiv.org/abs/2612.06392)
- **信号指标**：热度 `47.5` · 分级 `track` · 增速待积累 (unknown)
- **概述**：VideoPkg 和 Code-as-Action 视频线束使小型视觉语言代理能够通过可执行代码执行视频推理，并通过监督微调和强化学习提高长视频理解…。
- **核心与特点**：特点：标签 Code-as-Action, video agents, vision-language models, executable Python code，关联代码仓 hku-mmlab/videopkg。

#### 4. [GensPI/Vidu-S3](https://huggingface.co/GensPI/Vidu-S3)
- **信号指标**：热度 `46.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：在Studio中，S3-Director可以为Avatar提供驾驶语音和视频提示。
- **核心与特点**：
  - Vidu S3 offers two real-time video models.
  - 实时 1080p。两种型号都可以在多个消费级 GPU 上传输 1080p 视频。请参阅推理设置的技术报告。
  - Both also support offline inference.

#### 5. [TorchTPU Performance: Execution Modes, XProf and Pallas Kernels](https://dev.to/gde/torchtpu-performance-execution-modes-xprof-and-pallas-kernels-5995)
- **信号指标**：热度 `43.4` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Build the TPU mental model first (tiles, functional graphs, the deferred pipeline, cache tiers, MXU...
- **核心与特点**：特点：标签 pytorch, tpu, machinelearning, performance。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 62 条 · 精选 Top 5）

#### 1. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +344.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 2. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +76.0/天 (实测24h)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 3. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `72.6` · 分级 `track` · +354.0/天 (实测24h)
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 4. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `72.4` · 分级 `track` · +74.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 5. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `69.7` · 分级 `track` · +131.0/天 (实测24h)
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 🗄️ 数据工程、数据库与知识检索（匹配 32 条 · 精选 Top 5）

#### 1. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.4` · 分级 `track` · +404.0/天 (实测24h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 2. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.7` · 分级 `track` · +58.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 3. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：热度 `66.4` · 分级 `track` · +85.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 4. [microsoft/graphrag](https://github.com/microsoft/graphrag)
- **信号指标**：热度 `62.0` · 分级 `track` · +84 stars/24h (GH Trending)
- **概述**：基于模块化图的检索增强生成（RAG）系统。
- **核心与特点**：
  - The GraphRAG project is a data pipeline and transformation suite that is designed to extract meaningful, structured data from unstructured text…
  - 要了解我们的贡献指南，请参阅 CONTRIBUTING.md
  - 要开始开发 _GraphRAG_，请参阅 DEVELOPING.md

#### 5. [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **信号指标**：热度 `59.6` · 分级 `track` · +19 stars/24h (GH Trending)
- **概述**：每秒解析 GB 字节的 JSON。
- **核心与特点**：
  - used by Facebook/Meta Velox, the Node.js runtime, ClickHouse, WatermelonDB, Apache Doris, Milvus, StarRocks
  - 快速：比常用的生产级 JSON 解析器快 4 倍以上。
  - API contains the automatically generated API documentation.

#### 🖥️ 软件工程、桌面端与基础设施（匹配 111 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.7` · 分级 `track` · +3036.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.5` · 分级 `track` · +257.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 3. [Android 17 running in a browser tab on Linux compiled to WebAssembly (unkernel)](https://news.ycombinator.com/item?id=50792971)
- **信号指标**：热度 `67.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Android，完全在浏览器中运行：此选项卡中的真实 Android 17 手机 (LineageOS 24)，位于编译为 WebAssembly 的 Linux 内核上。
- **核心与特点**：「Android 17 running in a browser tab on Linux compiled to WebAssembly (unkernel)」高关注技术动态。

#### 4. [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute)
- **信号指标**：热度 `67.4` · 分级 `track` · +184.0/天 (实测24h)
- **概述**：每月约 11.7B 个免费代币。
- **核心与特点**：
  - 412 个提供商，其中 59 个可免费访问。
  - 278 个免费模型 · 一个兼容 OpenAI 的端点
  - 智能路由、配额感知回退、缓存、令牌压缩、加密密钥。

#### 5. [koala73/worldmonitor](https://github.com/koala73/worldmonitor)
- **信号指标**：热度 `67.3` · 分级 `track` · +50 stars/24h (GH Trending)
- **概述**：开源实时全球情报仪表板、REST API 和 MCP 服务器。
- **核心与特点**：
  - 实时地缘政治、冲突、航运瓶颈、市场和国家风险。
  - 实时全球情报仪表板 - 统一的人工智能驱动的新闻聚合、地缘政治监控和基础设施跟踪…
  - 本地 AI — 使用 Ollama 运行所有内容，无需 API 密钥

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 64 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `72.6` · 分级 `track` · +354.0/天 (实测24h)
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：制造相关 `30` · 热度 `72.4` · 分级 `track` · +74.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 3. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `67.8` · 分级 `track` · +167.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 4. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `67.3` · 分级 `track` · +323.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 5. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：制造相关 `30` · 热度 `66.4` · 分级 `track` · +85.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 59 | 13499 | 59 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 7797 | 35 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 56 | 11613 | 56 rising repos |
| `github_trending` | `github` | `ok` | 107 | 22931 | 107 repos across 10 pages |
| `hackernews` | `hackernews` | `partial` | 30 | 23498 | recent: deadline exceeded |
| `huggingface_models` | `huggingface` | `ok` | 40 | 1019 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1244 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 1031 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 17 | 979 | 17 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 26440 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
