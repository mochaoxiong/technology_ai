# TechPulse Radar 技术情报日报 (2026-12-09)

- **Run ID**: `20261209T000003Z`
- **基准时间 (UTC)**: `2026-12-09T00:00:03.066290+00:00`
- **发布状态**: `ok` — 核心源可用 6/7，公开实体 608 条
- **有效公开信号**: 608 条（制造/物理AI ≥30 分: 39 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 53 条 · LLM增强 0 条 · 中文翻译 133 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-09 技术情报雷达：覆盖 608 条公开技术信号**

- 增长最快 Top1：stablyai/orca（+3218.0/天 (实测24h)）
- 高关注 Top1：Qwen/Qwen4-35B-A3B（热度 76.0）
- 最新发布 Top1：Earshot: speech to text that stays on your device（发布 12-08 22:38 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 39 项，重点关注：opensetlabs/openset-llm、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [Earshot: speech to text that stays on your device](https://simonwillison.net/2026/Dec/8/earshot)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 端侧大模型与本地推理` · `watch` · 频道匹配 53 · 发布 12-08 22:38 UTC
- **概述**：Earshot：保留在设备上的语音到文本 我昨天写了一篇有关 Cohere Transcript 2 Nano 的文章，以及如何让它在我的 Mac 上进行实时转录。
- **核心与特点**：
  - 不过该模型仍然有 933MB，太大了，无法在浏览器中的 WebAssembly 中舒适地运行……
  - 至少我是这么想的。
  - Robert Wittams 使用 Opus 5.5 帮助将模型移植到 ONNX 并将其量化为 4 位，将其大小减小至约 290 MB。

#### 2. [Global models, local rivers: our flood forecasting pilot with the WMO](https://research.google/blog/global-models-local-rivers-our-flood-forecasting-pilot-with-the-wmo)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · 频道匹配 30 · 发布 12-08 22:34 UTC
- **概述**：谷歌研究院研究科学家 Gray Nearing 和欧洲、中东和非洲气候、天气和危机合作伙伴关系负责人 Stephanie Rees。
- **核心与特点**：
  - 我们与世界气象组织以及捷克、尼日利亚、乌拉圭和越南的国家洪水机构合作评估…
  - 气氛无国界；今天的大西洋风暴可能会影响几天后欧洲各地的降雨量。
  - 这种相互关联性就是数值天气预报依赖于捕获整个地球大气数据的全球模型的原因。

#### 3. [How CentralSquare builds and tests software with AI-driven development](https://aws.amazon.com/blogs/machine-learning/how-centralsquare-builds-and-tests-software-with-ai-driven-development)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-08 19:52 UTC
- **概述**：CentralSquare Technologies 在五个 AWS 实践研讨会上应用了人工智能驱动的开发生命周期，使用 Kiro 和 Claude 代码以及 Amazon 上的 Anthropic Claude 模型…。
- **核心与特点**：
  - 了解他们的工程团队将人工智能引入实际工作的实践，以及该方法不适合的地方。

#### 4. [Quoting Anthropic](https://simonwillison.net/2026/Dec/8/anthropic)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 68 · 发布 12-08 19:17 UTC
- **概述**：从今天开始，我们的使用政策将禁止使用Claude开发新颖或改进的方法来破解广泛使用的密码学，或解决其数学问题……。
- **核心与特点**：特点：标签 anthropic, claude, ai, llms。

#### 5. [Deploy AI agents with layered, policy-governed isolation using Strands Box on Amazon Bedrock AgentCore runtime](https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 75 · 发布 12-08 19:17 UTC
- **概述**：Strands Box 现在在 Amazon Bedrock AgentCore 上运行，因此您可以在本地和生产环境中的同一个受策略管理的沙箱中运行代理。
- **核心与特点**：
  - 这篇文章逐步介绍了使用 AgentCore CLI 构建代理、在本地测试它、通过网关添加 GitHub 工具以及部署它…

#### 6. [Google DeepMind Open-Sources CellGemma for Predicting Cell Responses](https://infoq.com/news/2026/12/cellgemma-google-deepmind)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 53 · 发布 12-08 18:47 UTC
- **概述**：Google DeepMind 开源了 CellGemma，这是一种生物基础模型，可以预测细胞的基因表达在药物、基因编辑、免疫信号或临床后如何变化……。
- **核心与特点**：
  - 这些权重在 Gemma 4 E4B 架构上的 Apache 2.0 下发布。
  - 谷歌 DeepMind 表示，其占用空间足够小，可以在单个工作站 GPU 上容纳大型虚拟屏幕，无需专用的训练集群。
  - 作者：罗伯特·克扎钦斯基

#### 7. [Burro’s mobile robots finding new fields of work](https://therobotreport.com/burro-mobile-robots-finding-new-fields-of-work)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 30 · 发布 12-08 18:44 UTC
- **概述**：布罗 (Burro) 正在让机器人在铁路站场和汽车停车场工作，同时继续为农场提供服务。
- **核心与特点**：
  - 它正在投资模拟来帮助测试机器人。
  - Burro Grande 44 移动机器人在农场里拉着一辆装载木材的拖车。 \|图片来源：布罗
  - Burro 计划于 2027 年进入欧洲，扩大其模拟能力，并在完成 3000 万美元的 C 轮融资后扩大其经销商网络。

#### 8. [Evaluating GPU Node Health in AI Factories with NVIDIA Health Validation](https://developer.nvidia.com/blog/evaluating-gpu-node-health-in-ai-factories-with-nvidia-health-validation)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 38 · 发布 12-08 18:23 UTC
- **概述**：在将工作负载分配给 GPU 节点或将已修复的节点返回服务之前，必须评估节点的运行状况。
- **核心与特点**：
  - 单个不健康的节点可以…
  - 当健康检查在配置脚本、调度程序挂钩和监控系统中单独维护时，它们的阈值和故障……
  - NVIDIA 健康验证支持 NVIDIA DSX 操作系统的健康状况和弹性功能，该操作系统是更广泛的 NVIDIA DSX AI 中的操作层…

#### 9. [Zig, C, Rust and Go: Which One for Which Job](https://lobste.rs/s/3z3qdb)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · Lobsters 22 pts · 发布 12-08 18:09 UTC
- **概述**：今年，我写了《为什么 Zig Over Rust 用于系统编程》、《Zig 还是 Go：我如何选择》以及为什么 Zig Over C 用于系统编程。
- **核心与特点**：
  - 每篇文章都将 Zig 与另一种语言进行比较，大多数时候 Zig 都领先，这可能看起来我认为 Zig 是……的答案。
  - 在这篇文章中，我将四种语言放在一起，并说明了我何时选择每种语言。
  - 当代码必须存在于已经用 C 编写的内容中时，我选择 C。

#### 10. [Reduce Reference Bias and Improve Splice Junction Detection with NVIDIA Parabricks and DeepSAP](https://developer.nvidia.com/blog/reduce-reference-bias-and-improve-splice-junction-detection-with-nvidia-parabricks-and-deepsap)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 30 · 发布 12-08 17:24 UTC
- **概述**：精准医学的基础是了解个体独特的基因特征如何改变。
- **核心与特点**：
  - 这些变化可以发生在整个中心法则中。
  - 更好地了解 DNA 和 RNA 的这些变化有助于创建强大的工具来进一步诊断和治疗发现。
  - 存在的一项空白是 DNA 分析。

#### 11. [Run Global Kilometer-Scale Weather Simulations with 50x More Energy Efficiency](https://developer.nvidia.com/blog/run-global-kilometer-scale-weather-simulations-with-50x-more-energy-efficiency)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 38 · 发布 12-08 17:00 UTC
- **概述**：雷暴、飑线和热带气旋的眼墙直径只有几公里，但它们却产生了世界上大部分的极端降雨。
- **核心与特点**：
  - STRATA 是一款用于解决风暴大气动力学问题的自回归 3D AI 模拟器，可将受内存限制的求解器转变为受计算限制的工作负载。
  - 它们还塑造了气候：随着地球变暖，云和对流如何变化仍然是最重要的不确定性来源之一……
  - 政府间未来预测中使用的大多数全球气候模型的分辨率为 25-100 公里。

#### 12. [Anneal : Formal verification for Rust programs in Lean 4](https://lobste.rs/s/kyccuk)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · Lobsters 9 pts · 发布 12-08 16:16 UTC
- **概述**：形式化方法长期以来一直被用来解决像黎曼假设这样的假设。
- **核心与特点**：
  - Anneal重构了形式化方法（即Lean 4）的工具来解决软件优化和验证的棘手问题。
  - 正如 Rust 格言所说，如果它能编译，它就能工作。
  - Anneal 的构建是为了将这句格言扩展到安全 Rust（到不安全 Rust）和内存安全（到其他安全或正确性属性）之外。

#### 13. [Scale Coding Agents with Amazon Ergo on NVIDIA Vera Rubin and NVIDIA Blackwell](https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 100 · 发布 12-08 15:33 UTC
- **概述**：借助 NVIDIA Vera Rubin NVL72 上的 Amazon Ergo，以相同的每用户令牌率提供更多编程 Agent 工作负载。
- **核心与特点**：
  - 长时间运行的编码任务需要代理跨源文件工作、查阅文档并重复编辑和测试其更改。
  - 为许多这样的代理提供服务意味着保持各个会话的响应能力，同时维持高总吞吐量。
  - Amazon Ergo 是 Amazon Frontier Model Research 推出的一种新的开放权重模型，专为软件工程和长期运行的代理工作流程而构建。

#### 14. [Amazon Releases Ergo, a 1.1T-Parameter Open-Weight Agentic Model](https://infoq.com/news/2026/12/amazon-ergo)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · 频道匹配 100 · 发布 12-08 15:00 UTC
- **概述**：亚马逊最近推出了他们的开放权重代理推理模型 Ergo。
- **核心与特点**：
  - Ergo 是一个 1.1T 参数混合专家 (MoE) 模型，其性能优于其他美国模型。
  - 在七个编码基准上的开放权重模型，并在四个基准上击败所有开放权重模型。
  - 安东尼·奥尔福德

#### 15. [EmbeddingGemma 2 on the Intel Xe GPU You Already Have](https://dev.to/gde/embeddinggemma-2-on-the-intel-xe-gpu-you-already-have-5e9c)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `watch` · ♥ 10 reactions · 发布 12-08 14:11 UTC
- **概述**：EmbeddingGemma 2 通过 llama.cpp 的 Vulkan 后端在 Core i5-1340P 笔记本电脑的 Iris Xe GPU 上运行。
- **核心与特点**：
  - 在启用 Flash Attention 的情况下，包含 6,898 Token的文档返回的结果与参考文献相似度为 73%，且没有错误。
  - 关闭该功能后，每个嵌入都会与 CPU 的速度一样接近地匹配参考，速度是 CPU 速度的 1.34 倍到 1.76 倍。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 166,393 · +3218.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 57,740 · +1574.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 3. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 13,025 · +1309.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开放模型
  - 免费、私有、开源：无代币成本，没有任何东西离开您的机器，Apache 2.0

#### 4. [RinDig/icm-architect](https://github.com/RinDig/icm-architect)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 10,009 · +1266.0/天 (实测24h)
- **概述**：Agent 技能：将任何流程、想法或问题设计到 ICM 工作区（文件夹结构作为代理架构），或将现有文件夹重组为一个。
- **核心与特点**：
  - 论文：可解释的上下文方法：文件夹结构作为代理架构（Van Clief &amp; McDermott）
  - 没有 shell 的代理可以跳过它们。
  - 这些表格是它们的配方：管道、记录库、知识包（包括根据成绩单和研究构建的一个，每一个……

#### 5. [thesysdev/openui](https://github.com/thesysdev/openui)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 21,519 · +967.0/天 (实测24h)
- **概述**：OpenUI 是一个全栈、与框架无关的生成式 UI 框架，围绕紧凑的流优先语言构建。
- **核心与特点**：
  - 令牌效率 - 与同等 JSON 相比，令牌数量最多减少 67%（请参阅基准）。
  - OpenUI Lang - 一种用于生成结构化 UI 的紧凑语言，专为流输出而设计。
  - 内置组件库 - 图表、表单、表格、布局等，可供使用或扩展。

#### 6. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 137,509 · +713.0/天 (实测24h)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 7. [jesdga95/basalt](https://github.com/jesdga95/basalt)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `track` · ★ 4,582 · +578.0/天 (实测24h)
- **概述**：针对 NVIDIA Blackwell 优化的本地推理引擎。
- **核心与特点**：
  - 具有 AVX2 的 Linux x86-64，或具有 NVIDIA Blackwell GPU（计算能力 12.0）的 Windows 10 1903+ x64（平台）。
  - 或者 RTX Spark 笔记本电脑：Arm 上的 Windows，带有 N1X 的集成 Blackwell GPU (12.1)，从源代码 (Arm64) 构建。
  - CMake 3.24+ 和 Ninja、GCC 13+ (Linux)、Python 3.12+，以及足够的系统 RAM 供不适合 VRAM 的专家使用。

#### 8. [flectar/mail](https://github.com/flectar/mail)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 3,551 · +577.0/天 (实测24h)
- **概述**：为了速度而从头开始构建。
- **核心与特点**：
  - Flectar Mail 提供本机性能、即时启动以及闲置时约 20 MB 的专用内存。
  - 电子邮件，再次变得快捷
  - Slint，为 Flectar 提供支持的本机 UI 工具包

#### 9. [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 32,754 · +577.0/天 (实测24h)
- **概述**：让任何网站成为您的 CLI 并为 AI Agent（Claude Code、Cursor、MCP）自动化您登录的 Chrome。
- **核心与特点**：
  - 170 多个内置站点适配器 + 通用浏览器原语。
  - 将任何网站转换为 CLI 并在登录的 Chrome 上运行浏览器使用。
  - Node API 错误/缺少 \`fetch\`/旧 Node 上的启动崩溃 — OpenCLI 需要 Node.js &gt;= 20.18.1。

#### 10. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 6979 likes · +527.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 11. [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 463 likes · +270.0/天 (实测24h)
- **概述**：Cohere Transcribe 2 是一种适用于 14 种语言的开放权重 2B 参数语音识别 (ASR) 模型，是“cohere-transcribe-03-2026”的后续版本。
- **核心与特点**：
  - Cohere API 的文档，其中模型为“transcribe-2.0”和“transcribe-2.0-nano”。
  - \`CrispASR\` — GGUF 为本地 CPU 和 GPU（2B，Nano）构建。
  - 小批量延迟较低（对于 2B 模型，在带有“fast-gpu-asr”的一台 B200 上，60 秒的音频为 0.14 秒），并且 vLLM 支持 VAD 分段…

#### 12. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1670 likes · +248.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 13. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 2697 likes · +244.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 14. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1042 likes · +202.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 15. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 118,751 · +748 stars/24h (GH Trending)
- **概述**：让您的AI Agent有一双能够看到整个互联网的眼睛。
- **核心与特点**：
  - 阅读和搜索 Twitter、Reddit、YouTube、GitHub、Bilibili、小红书 — 一个 CLI，零 API 费用。
  - 让 AI Agent 够得着它自己上不去的互联网
  - 干净的结构化数据：雪球行情、V2EX 帖子和回复、GitHub 仓库和 issue，拿到的是整理好的内容。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 6979 likes · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2817 likes · 热度 76.0
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 2697 likes · 热度 76.0
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 395,871 · 热度 75.9
- **概述**：真正做事的人工智能。
- **核心与特点**：
  - 任何平台·龙虾之路
  - OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack…
  - 网关是会话、工具、事件和通道连接的本地控制平面。

#### 5. [vinta/awesome-python](https://github.com/vinta/awesome-python)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 338,867 · 热度 75.0
- **概述**：回答“我想在 Python 中做 X”的明确列表，我应该使用哪个工具？
- **核心与特点**：
  - 关于最佳 Python 框架、库和工具的固执己见的指南。
  - stanza - 斯坦福 NLP 小组的官方 Python 库，支持 60 多种语言。
  - easyocr - 即用型 OCR，支持 80 多种语言。

#### 6. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1670 likes · 热度 74.2 · 🏭 制造 `30`
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 7. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 134 reactions · 热度 72.0
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 8. [I Wanted to Build Something Using AI... So I Made a Ninja Game That Learns From You](https://dev.to/necoz/i-wanted-to-build-something-using-ai-so-i-made-a-ninja-game-that-learns-from-you-2dpn)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 122 reactions · 热度 72.0
- **概述**：哟开发者！！
- **核心与特点**：
  - 所以，几天前，我正在考虑使用人工智能来构建一些东西。

#### 9. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 166,393 · 热度 70.8
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 10. [iptv-org/iptv](https://github.com/iptv-org/iptv)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 146,186 · 热度 70.1
- **概述**：来自世界各地的公开 IPTV 频道集合。
- **核心与特点**：
  - API 文档可以在 iptv-org/api 开源仓库中找到。
  - 只需将播放列表之一的链接粘贴到任何支持直播的视频播放器中，然后按_打开_。
  - 可以在 PLAYLISTS.md 文件中找到其他播放列表的链接。

#### 11. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 137,509 · 热度 69.7
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 12. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 134,077 · 热度 69.6
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 13. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1042 likes · 热度 69.5 · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 14. [nodejs/node](https://github.com/nodejs/node)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 123,739 · 热度 69.1
- **概述**：Node.js 是一个开源、跨平台的 JavaScript 运行时环境。
- **核心与特点**：
  - LTS：在长期支持下发布，重点关注稳定性
  - 每晚：当有情况时，每 24 小时构建一次来自“main”分支的代码
  - \`DD792F5973C6DE52C432CBDAC77ABFA00DDBF2B7\`

#### 15. [rust-lang/rust](https://github.com/rust-lang/rust)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 122,578 · 热度 69.0
- **概述**：使每个人都能构建可靠、高效的软件。
- **核心与特点**：
  - 这是 \[Rust\] 的主要源代码开源仓库。
  - 性能：快速且节省内存，适用于关键服务、嵌入式设备，并且易于与其他语言集成。
  - 可靠性：我们丰富的类型系统和所有权模型确保内存和线程安全，减少编译时的错误。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 4,884 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `track` · ★ 748 · E2_early_breakout
- **概述**：大语言模型(LLM)能否通过编辑权重来调试机器人？
- **核心与特点**：
  - 代码、65 行编辑、16 条实验日志和证据。
  - V2 和真实机器人实验正在进行中。
  - GPT-6 Astra 读取预训练的机器人策略的权重，并通过编辑 65 个Token 嵌入行来修复一类指令故障。

#### 3. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 546 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 4. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 541 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 5. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 311 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 6. [SyzygyResearch/Majorana-1](https://huggingface.co/SyzygyResearch/Majorana-1)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 112 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：Majorana 1 是 Inkling-2-Mini，每个权重为 1.716 位：26.07B 文本参数为 5.59 GB，。
- **核心与特点**：
  - Terminal-Bench 2.1：Terminus 2，每个任务 3 次试验，每个任务 4 小时。 54 项任务全部 3 项的通过率
  - τ³-Banking：tau2-bench 1.0.1，每个任务 5 次试验，GPT-5.4 mini 作为模拟用户和判断者。通过率超过
  - AutomationBench 1.0.6：跨 6 个领域的所有 600 个任务，每个任务最多 50 个步骤，由人工分析评分

#### 7. [FutureMLS-Lab/FlashStates](https://github.com/FutureMLS-Lab/FlashStates)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 423 · E2_early_breakout
- **概述**：为代理 LLM 推理解锁灵活的混合状态管理。
- **核心与特点**：
  - FlashStates 的 vLLM（FutureMLS-Lab/vllm、vLLM v0.33.0）和
  - 官方上的 GLM-5.3-Flash NVFP4、Qwen3.8-Flash-Next FP8 和 Nemotron 3 Super FP8 的 B200 镜像
  - 官方“vllm/vllm-openai:kimi-k31-cu134”映像上的 Kimi-K3.1-Pro 的 GB300 映像，带有 FlashStates 的 vLLM

#### 8. [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 283 · E2_early_breakout
- **概述**：AWS 上用于汽车索赔裁决的全栈多 Agent AI。
- **核心与特点**：
  - Bedrock、Strands 代理、QLoRA、RAG、MCP、AgentCore 内存、护栏、人类循环。
  - 当汽车损坏时，保险公司的索赔理算员（检查索赔的人）决定支付什么。

#### 9. [hugging-apps/inkling-2-mini-3d-coder](https://huggingface.co/spaces/hugging-apps/inkling-2-mini-3d-coder)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 68 likes · E2_early_breakout
- **概述**：描述 3D 场景和 ccore/Inkling-2-Mini-3D-Coder — LoRA。
- **核心与特点**：
  - Thinkingmachines/Inkling-2-Mini 的微调 — 写了一个
  - 在 llama.cpp 上运行 Q8_0 GGUF（为 Blackwell ZeroGPU 切片构建的 llama-cpp-python 0.3.38 CUDA 轮，来自
  - ehzawad/Inkling-2-Mini-GGUF-Chat)，带有模型卡

#### 10. [GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots](https://arxiv.org/abs/2612.02290)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `track` · ▲ 30 upvotes · E1_research_paper
- **概述**：开发用于长程(Long-Horizon)操作的可靠机器人控制器需要迭代调试、特定于任务的适应以及重用先前获得的功能。
- **核心与特点**：
  - 我们介绍 GigaEvo-Robotics，这是一种用于机器人控制器的自动化开发、改进和重用的代理进化框架。
  - 我们对 GigaEvo-Robotics 在长程(Long-Horizon)移动操作方面进行了广泛的评估，进化的规划器实现了平均任务级别……
  - 我们还评估不同机器人实施例之间的真实到模拟到真实的传输，并在内存密集型桌面任务上测试控制器……

#### 11. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 160 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - 用于浏览器自动化的 Playwright MCP 服务器，具有 11 个工具（2,443 个模式令牌，或 1,714 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 12. [Aryan95614/anvil-rt](https://github.com/Aryan95614/anvil-rt)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `horizon` · ★ 156 · E2_early_breakout · 🏭 制造 `61`
- **概述**：Anvil-1：在 8GB Jetson Orin Nano、GeForce RTX 或 Mac 上，&lt;4.8GB 的物理智能 3.3B Pi0.5 VLA 策略的 Rust + CUDA / cuda-oxy 运行时间为 323.4ms。
- **核心与特点**：
  - LIBERO（普通）：\`96.0%\` vs \`97.5%\` Dev · \`95.5%\` vs \`95.5%\` 密封（\`191/200\` 平局，\`p = 1.000\`）
  - LIBERO-Plus（视觉/姿势/语言转变）：\`88.0%\` vs \`86.9%\` Dev · \`83.5%\` vs \`86.5%\` 密封

#### 13. [AI-Hypercomputer/tpu-codesign](https://github.com/AI-Hypercomputer/tpu-codesign)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 基础大模型与推理 / 端侧大模型与本地推理` · `horizon` · ★ 116 · E2_early_breakout
- **概述**：基于硬件的模型架构设计原则、MoE 协同设计模式、低精度数值以及用于在 Google Cloud TPU 上进行训练和服务的并行性指南。
- **核心与特点**：
  - Google 从头开始设计 TPU，以提高机器学习效率和总体拥有成本 (TCO) 的性能、交易……
  - 单页指南：\`docs/guide.md\`
  - 这本生活指南提供了实用的、基于硬件的架构设计原则、专家混合 (MoE) 协同设计模式……

#### 14. [punit2911/Hirepanel](https://github.com/punit2911/Hirepanel)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 端侧大模型与本地推理` · `horizon` · ★ 115 · E2_early_breakout
- **概述**：多 Agent简历筛选器，其中每个分数都需要简历中经过验证的报价。
- **核心与特点**：
  - 在本地开源模型 (Ollama) 上运行。
  - 提示注入屏蔽、盲编辑、人工批准、n8n + Discord + 电子邮件自动化、MCP 服务器、FastAPI、Docker。
  - 屏幕恢复显示有证据支持的分数，阻止即时注入技巧，然后在 Discord 上提醒招聘人员，并仅在……之后才向候选人发送电子邮件。

#### 15. [DemoShift-Bench: Are In-Context Learning Robot Policies Ready Beyond Curated Demonstrations?](https://arxiv.org/abs/2612.08887)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程` · `horizon` · ▲ 2 upvotes · E1_research_paper
- **概述**：DemoShift-Bench 在人类演示的受控转变下评估上下文学习和视觉语言策略，暴露出基于视频的适应和跨模式推理的显着局限性。
- **核心与特点**：特点：标签 in-context learning (ICL), video-conditioned vision-language-action (VLA) policies, agentic vision-language model (VLM) policies, cross-modal conflicts，关联代码仓 mymy-young/demoshift-bench。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 142 条 · 精选 Top 5）

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +527.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +244.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +100.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 4. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +67.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 5. [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- **信号指标**：热度 `76.0` · 分级 `track` · +15.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 视觉语言理解：对图像和视频理解的本机支持，从 STEM 图表和文档到小时级视频。
  - Qwen3.8-27B具有以下增强功能

#### 🤖 AI Agent 与 AI 编程工程（匹配 121 条 · 精选 Top 5）

#### 1. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · +12.5/天 (实测48h)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行栈 / 框架：gradio
  - 关键能力标签：gradio, mcp server

#### 2. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **信号指标**：热度 `75.9` · 分级 `track` · +64.0/天 (实测48h)
- **概述**：真正做事的人工智能。
- **核心与特点**：
  - 任何平台·龙虾之路
  - OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack…
  - 网关是会话、工具、事件和通道连接的本地控制平面。

#### 3. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `72.6` · 分级 `track` · +30.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 4. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **信号指标**：热度 `72.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.8` · 分级 `track` · +3218.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 👁️ 工业视觉、多模态与语音（匹配 78 条 · 精选 Top 5）

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +527.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +244.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +117.0/天 (实测24h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 4. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +100.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 5. [black-forest-labs/flux-3-image-klein-comfy](https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy)
- **信号指标**：热度 `76.0` · 分级 `track` · +97.0/天 (实测48h)
- **概述**：用于图像到图像的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to image
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单文件、comfyui、图像生成、图像编辑

#### 📊 机器学习与科学智能（匹配 54 条 · 精选 Top 5）

#### 1. [prometheus/prometheus](https://github.com/prometheus/prometheus)
- **信号指标**：热度 `65.6` · 分级 `track` · +43 stars/24h (GH Trending)
- **概述**：Prometheus监控系统和时间序列数据库。
- **核心与特点**：
  - 访问 prometheus.io 获取完整文档，
  - 多种图形和仪表板支持模式
  - 支持分层和水平联合

#### 2. [dmlc/xgboost](https://github.com/dmlc/xgboost)
- **信号指标**：热度 `60.5` · 分级 `track` · +12 stars/24h (GH Trending)
- **概述**：可扩展、可移植和分布式梯度提升（GBDT、GBRT 或 GBM）库，适用于 Python、R、Java、Scala、C 等。
- **核心与特点**：
  - 可在单机、Hadoop、Spark、Dask、Flink 和 DataFlow 上运行
  - 陈天琪和卡洛斯·格斯特林。 XGBoost：可扩展的树增强系统。 2016 年第 22 届 SIGKDD 知识发现与数据挖掘会议
  - XGBoost 源自华盛顿大学的研究项目。

#### 3. [GensPI/Vidu-S3](https://huggingface.co/GensPI/Vidu-S3)
- **信号指标**：热度 `56.9` · 分级 `track` · +195.0/天 (实测24h)
- **概述**：在Studio中，S3-Director可以为Avatar提供驾驶语音和视频提示。
- **核心与特点**：
  - Vidu S3 offers two real-time video models.
  - 实时 1080p。两种型号都可以在多个消费级 GPU 上传输 1080p 视频。请参阅推理设置的技术报告。
  - Both also support offline inference.

#### 4. [The TorchTPU Book: A Free Guide to PyTorch on Cloud TPU, With Numbers You Can Check](https://dev.to/gde/the-torchtpu-book-a-free-guide-to-pytorch-on-cloud-tpu-with-numbers-you-can-check-28cj)
- **信号指标**：热度 `47.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：TorchTPU 书籍是一本免费的在线书籍，供 PyTorch 工程师将真实模型从 CUDA 迁移到云端…。
- **核心与特点**：
  - 标记为 pytorch、tpu、机器学习、googlecloud。
  - TorchTPU 是 Google Cloud TPU 的开源原生 PyTorch 后端，由 Google 与 Meta 的 PyTorch 团队共同构建。
  - 您将 torch.device(&quot;cuda&quot;) 更改为 torch.device(&quot;tpu&quot;) 并将 backend=&quot;nccl&quot; 更改为 backend=&quot;tpu_dist&quot;。

#### 5. [Understanding is Compression, Problem-Solving is Search, Intuition is Pattern-Matching](https://lobste.rs/s/biy6xo)
- **信号指标**：热度 `40.6` · 分级 `track` · 增速待积累 (unknown)
- **概述**：摘要：&gt; 为了发现深度学习缺失了什么，让我们看看深度学习缺失可以走多远。
- **核心与特点**：
  - AlexNot 是一个离散程序感应器，其灵感来自于全局工作空间理论和认知科学的 3 个通用原则：理解…

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 67 条 · 精选 Top 5）

#### 1. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +244.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `74.2` · 分级 `track` · +248.0/天 (实测24h)
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 3. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `72.6` · 分级 `track` · +30.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 4. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `69.5` · 分级 `track` · +202.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 5. [openbmb/MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
- **信号指标**：热度 `69.4` · 分级 `track` · +53.0/天 (实测24h)
- **概述**：MiniCPM5-15B-A2.5B 是一种稀疏专家混合 (MoE) 模型，专为本机设备上代理而设计。
- **核心与特点**：
  - 在AA-Index基准测试中，其得分为11，在20B以下机型中排名第一。
  - 架构：\`MiniCPM5MoEForCausalLM\`
  - Codex CLI / Desktop（OpenAI Responses 协议，具有“命名空间”多Agent 工具直通）

#### 🗄️ 数据工程、数据库与知识检索（匹配 30 条 · 精选 Top 5）

#### 1. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：热度 `67.4` · 分级 `track` · +78.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 2. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.7` · 分级 `track` · +51.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 3. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +26.8/天 (实测120h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日

#### 4. [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **信号指标**：热度 `63.0` · 分级 `track` · +40.0/天 (实测48h)
- **概述**：DuckDB是一个高性能分析数据库系统。
- **核心与特点**：
  - DuckDB 直接从本地磁盘或远程读取和写入各种文件格式，包括 CSV、Parquet、JSON 和 Excel…
  - 要测试性能，您可以运行“BUILD_BENCHMARK=1 BUILD_TPCH=1 make”，然后通过…从根目录执行多个标准基准测试。
  - 基准测试的详细信息请参阅我们的基准测试指南。

#### 5. [MariaDB/server](https://github.com/MariaDB/server)
- **信号指标**：热度 `53.5` · 分级 `track` · +5.0/天 (实测24h)
- **概述**：MariaDB 服务器是社区开发的 MySQL 服务器分支。
- **核心与特点**：
  - MariaDB 由原始 MySQL 团队的核心成员发起，积极与外部开发人员合作，提供功能最丰富、最稳定且…
  - MariaDB 由 MariaDB 基金会和 MariaDB plc 为您提供。
  - 最近邻索引 (HNSW)，自 MariaDB 11.8 起可用

#### 🖥️ 软件工程、桌面端与基础设施（匹配 111 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.8` · 分级 `track` · +3218.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.6` · 分级 `track` · +235.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 3. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)
- **信号指标**：热度 `68.8` · 分级 `track` · +748 stars/24h (GH Trending)
- **概述**：让您的AI Agent有一双能够看到整个互联网的眼睛。
- **核心与特点**：
  - 阅读和搜索 Twitter、Reddit、YouTube、GitHub、Bilibili、小红书 — 一个 CLI，零 API 费用。
  - 让 AI Agent 够得着它自己上不去的互联网
  - 干净的结构化数据：雪球行情、V2EX 帖子和回复、GitHub 仓库和 issue，拿到的是整理好的内容。

#### 4. [koala73/worldmonitor](https://github.com/koala73/worldmonitor)
- **信号指标**：热度 `67.3` · 分级 `track` · +84.0/天 (实测24h)
- **概述**：开源实时全球情报仪表板、REST API 和 MCP 服务器。
- **核心与特点**：
  - 实时地缘政治、冲突、航运瓶颈、市场和国家风险。
  - 实时全球情报仪表板 - 统一的人工智能驱动的新闻聚合、地缘政治监控和基础设施跟踪…
  - 本地 AI — 使用 Ollama 运行所有内容，无需 API 密钥

#### 5. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.7` · 分级 `track` · +51.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 59 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `74.2` · 分级 `track` · +248.0/天 (实测24h)
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：制造相关 `30` · 热度 `72.6` · 分级 `track` · +30.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `69.5` · 分级 `track` · +202.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 4. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `68.8` · 分级 `track` · +102.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 5. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：制造相关 `30` · 热度 `67.4` · 分级 `track` · +78.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 57 | 13479 | 57 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 7815 | 35 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 56 | 9928 | 56 rising repos |
| `github_trending` | `github` | `ok` | 114 | 24171 | 114 repos across 10 pages |
| `hackernews` | `hackernews` | `error` | 0 | 25726 | front_page: ReadTimeout: The read operation timed out; recent: deadline exceeded |
| `huggingface_models` | `huggingface` | `ok` | 40 | 1028 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1451 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 1012 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 22 | 1214 | 22 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 25138 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
