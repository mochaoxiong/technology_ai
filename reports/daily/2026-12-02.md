# TechPulse Radar 技术情报日报 (2026-12-02)

- **Run ID**: `20261202T000002Z`
- **基准时间 (UTC)**: `2026-12-02T00:00:02.563057+00:00`
- **发布状态**: `ok` — 核心源可用 5/7，公开实体 569 条
- **有效公开信号**: 569 条（制造/物理AI ≥30 分: 28 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 121 条 · LLM增强 0 条 · 中文翻译 133 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-02 技术情报雷达：覆盖 569 条公开技术信号**

- 增长最快 Top1：XiaoYouChR/Ghost-Downloader-3（+794.9/天 (实测46h)）
- 高关注 Top1：unsloth/Inkling-2-Mini-GGUF（热度 75.5）
- 最新发布 Top1：Top 10 robotics stories of November 2026（发布 12-01 19:59 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 28 项，重点关注：opensetlabs/openset-llm、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [Top 10 robotics stories of November 2026](https://therobotreport.com/top-10-robotics-stories-of-november-2026)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-01 19:59 UTC
- **概述**：本月，收购、大型公开发行、新的人形机器人开发吸引了我们读者的注意力。
- **核心与特点**：
  - 2026 年 11 月给机器人行业带来了很多重大发展。
  - 一家著名的美国人形机器人开发商在纳斯达克上市，而另一笔大型收购则被中国监管机构阻止。
  - 以下是机器人报告上个月最热门的 10 篇文章。

#### 2. [AWS Strands Team Open Sources Factory Agents for Autonomously Driven Engineering Work](https://infoq.com/news/2026/12/aws-strands-rust-preview)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-01 19:50 UTC
- **概述**：AWS 的 Strands 团队开源了 Strands Factory，这是一个基于 Strands Harness 和 Harness SDK 构建的软件工厂的参考架构。
- **核心与特点**：
  - Arron Bailiss 和 Murat Kaan Meral 将其描述为一个自主 Agent系统，用于日常工程工作，例如分类问题……
  - 作者：罗伯特·克扎钦斯基

#### 3. [NVIDIA Space Computing Platform Expands Computing in Orbit and Accelerates Geospatial Agents](https://developer.nvidia.com/blog/nvidia-space-computing-platform-expands-computing-in-orbit-and-accelerates-geospatial-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `watch` · 频道匹配 90 · 发布 12-01 19:40 UTC · 🏭 制造 `38`
- **概述**：全栈平台将人工智能计算能力扩展到地球之外，并加速卫星到洞察的工作流程，帮助保护我们的星球。
- **核心与特点**：
  - 麦肯锡公司预计，到 2035 年，全球太空经济将达到 1.8 万亿美元。
  - 随着天基应用和服务的扩展，不断增长的卫星星座收集更多的图像、雷达和其他传感器数据。
  - 这为加速计算和地理空间AI Agent创造了新的机会，将这些数据转化为环境情报……

#### 4. [Scaling Data Processing for Agentic Workloads with NVIDIA Reference Architecture](https://developer.nvidia.com/blog/scaling-data-processing-for-agentic-workloads-with-nvidia-reference-architecture)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 100 · 发布 12-01 19:00 UTC
- **概述**：为了完成有用的工作，AI Agent需要获取公司知识以及据此采取行动的工具。
- **核心与特点**：
  - 分布在企业应用程序、数据库中的专有数据……
  - 然而，代理工作负载需求给企业数据平台带来了越来越大的压力——带来更大的数据量、更高的并发……
  - 只有当更广泛的系统（尤其是存储系统）跟上时，更快的计算才有帮助，而今天的部署留下了重要的……

#### 5. [NVIDIA Aerial Sense: Unlocking High-Fidelity Sensing in Cellular Networks](https://developer.nvidia.com/blog/nvidia-aerial-sense-unlocking-high-fidelity-sensing-in-cellular-networks)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 30 · 发布 12-01 19:00 UTC
- **概述**：蜂窝网络不断与设备交换无线电信号。
- **核心与特点**：
  - 这些信号还会从车辆、建筑物和移动物体上反射。
  - 集成传感和通信 (ISAC) 是一种无线技术，它使用此信息将传感功能添加到无线…
  - 开发人员可以使用这些传感功能来构建碰撞警告、工业自动化和其他空间感知应用程序…

#### 6. [ty 1.0: an extremely fast Python type checker and language server](https://lobste.rs/s/iwhqyc)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 44 pts · 发布 12-01 17:11 UTC
- **概述**：ty，Astral 的 Python 类型检查器和语言服务器，现已稳定并可供生产使用。
- **核心与特点**：
  - ty 是一个非常快的 Python 类型检查器和语言服务器，用 Rust 编写，被设计为 mypy、Pyright 等工具的替代品……
  - 今天，我们宣布 ty 的 1.0 版本发布。
  - ty 现在是 OpenAI 默认且部署最广泛的类型检查器，覆盖了数百万行关键 Python。

#### 7. [Proception takes hands-first approach with Pro-1 robot](https://therobotreport.com/proception-takes-hands-first-approach-with-pro-1-robot)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 30 · 发布 12-01 17:08 UTC
- **概述**：Proception 价值 65,000 美元的 Pro-1 研究机器人结合了肌腱驱动的灵巧手、触觉传感等，以推进双手操作。
- **核心与特点**：
  - 灵巧的操作仍然是机器人技术中最困难和最昂贵的挑战之一。
  - Proception is looking to make the technology more accessible to developers with the introduction of Pro-1, a two-armed research robot designed…
  - 这家总部位于加利福尼亚州山景城的初创公司今天推出了售价 65,000 美元的 Pro-1，其中包括一对肌腱驱动的 ProHand Gen 2 灵巧手…

#### 8. [TorchTLX](https://pytorch.org/blog/torchtlx)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-01 16:45 UTC
- **概述**：TorchTLX 将特定于架构的 TLX 内核和更丰富的融合功能引入 NVIDIA (Hopper/Blackwell) 和 AMD (Instinct MI300X/MI350X/MI450X) GPU 上的 TorchInductor。
- **核心与特点**：
  - 集成：TorchTLX 扩展了 TorchInductor 的内核选择和融合功能，提供…
  - 充分利用现代 GPU 越来越需要特定于架构的执行策略。
  - TLX 让我们能够快速公开新的硬件功能并优化专用内核，但将这些优化合并到 PT2 中需要…

#### 9. [I didn&#x27;t know what a &quot;git forge&quot; was until last month](https://dev.to/jess/i-didnt-know-what-a-git-forge-was-until-last-month-2g0k)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 40 reactions · 发布 12-01 16:31 UTC
- **概述**：我们最近宣布与 Git forge Entire 建立合作伙伴关系，以实现代理与人类的协作。
- **核心与特点**：
  - 标记为 ai、git。
  - Community relief over learning basic terms
  - Do you know what a Git forge is?

#### 10. [AWS Bets Formal Logic Can Keep AI Agents in Line](https://spectrum.ieee.org/aws-greenlight-formal-logic-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · 频道匹配 45 · 发布 12-01 16:30 UTC
- **概述**：公司正在竞相在从客户服务到软件工程的各个领域部署AI Agent，但没有可靠的方法来阻止它们的不当行为。
- **核心与特点**：
  - 亚马逊网络服务 (AWS) 现在推出了一种工具，可以将开发人员的简单英语规则转化为可数学验证的策略，以代理……
  - Unlike traditional software whose behavior is determined by hand-written, deterministic code, agents are powered by large language models…
  - 它们的输出可能因运行而异，因此很难保证它们的行为可预测。

#### 11. [TLX.ops: Bridging Kernel Research and Real-World Performance](https://pytorch.org/blog/tlx-ops-bridging-kernel-research-and-real-world-performance)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · 频道匹配 60 · 发布 12-01 13:45 UTC
- **概述**：高性能 GPU 内核很少是放之四海而皆准的。
- **核心与特点**：
  - 他们的优化策略受到 GPU 架构、张量形状和不断变化的现实工作负载需求的影响。
  - 即使是针对特定情况优化的 SOTA 内核也可以…
  - TLX.ops 通过将 SOTA、特定于架构的 TLX 内核转变为可重用的实现来弥补这一差距。

#### 12. [Presentation: AI First, Quality Always: Agentic SDLC Adoption Case Study](https://infoq.com/presentations/red-hat-agentic-ai-sdlc)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-01 11:00 UTC
- **概述**：Catherine Weeks 讨论了红帽在 SDLC 中扩展代理 AI 的框架。
- **核心与特点**：
  - 她分享了工程团队如何在组织、团队和个人层面平衡副驾驶和自主人工智能工厂——自动化……

#### 13. [Hugging Face Introduces Harness Adapters to Specialize Open Models for Agent Runtimes](https://infoq.com/news/2026/12/huggingface-harness-adapters)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `watch` · 频道匹配 45 · 发布 12-01 10:08 UTC
- **概述**：Hugging Face 发布了可复制的配方和开放式 LoRA 适配器，可在实际运行的编程 Agent内部通过强化学习来训练冻结的基础模型。
- **核心与特点**：
  - InfoQ Homepage News Hugging Face Introduces Harness Adapters to Specialize Open Models for Agent Runtimes
  - The release includes adapters for Qwen3.8-27B under Pi, OpenCode, and Hermes Agent, plus a merged super-adapter, GGUF builds, training tasks…
  - According to Hugging Face, general-purpose models leave accuracy and tokens on the table once they run inside a particular coding agent.

#### 14. [Building secure AI agent infrastructure with OpenShell](https://cncf.io/blog/2026/12/01/building-secure-ai-agent-infrastructure-with-openshell)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-01 10:00 UTC
- **概述**：丰富的人工智能生态系统需要的不仅仅是强大的模型与 Agent。
- **核心与特点**：
  - It needs a shared foundation where developers can build the security, infrastructure…
  - 发布者：Alex Sandu，NVIDIA，发布于 2026 年 12 月 1 日
  - 本文重点介绍的 CNCF 项目

#### 15. [OpenCV 5.1 ONNX Support: What the 85.83% Test Score Means](https://opencv.org/opencv-5-1-onnx-support)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 机器学习与科学智能` · `watch` · 频道匹配 53 · 发布 12-01 07:27 UTC · 🏭 制造 `30`
- **概述**：在 11 月 30 日的记分牌快照中，OpenCV 5.1 通过了 2,033 个 ONNX 后端测试中的 1,745 个。
- **核心与特点**：
  - 我们解释了哪些改进、分数衡量的内容以及图像解码如何转移到模型中。
  - Abhishek Gola, Ayush Kumar, Varun Jaiswal, Savya Sharma, Sanjay Koranga, Om Rope and Satya Mallick November 30, 2026 Deep Learning OpenCV Tags…
  - 考虑 OpenCV 应用程序中的照片分类器。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 22,691 · +794.9/天 (实测46h)
- **概述**：Qt \`6.6+\` 不再支持没有 \`AVX\` 指令集的 CPU。
- **核心与特点**：
  - 下载器的集大成者
  - 当 60% 的桌面文本被翻译后，一种新的语言将进入应用程序。未翻译的文本以英文显示。
  - 始终轻松掌控。用于第三方工具的“aria2”兼容 RPC API。下载过程中更改 URL、标头或代理。

#### 2. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 214,509 · +784.1/天 (实测46h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 3. [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `track` · ★ 20,179 · +776.3/天 (实测46h)
- **概述**：一个链接，一键出片：开源 AI 视频剪辑桌面工具。
- **核心与特点**：
  - 将播客、访谈、课程等长视频自动剪成短视频
  - 生成字幕、封面和发布文案
  - 适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。

#### 4. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 78,919 · +730.1/天 (实测46h)
- **概述**：AI Agent技能可研究 Reddit、X、YouTube、HN、Polymarket 和网络上的任何主题。
- **核心与特点**：
  - 然后综合一个有依据的总结
  - 一个AI Agent主导的搜索引擎，通过点赞、点赞和真钱来评分，而不是编辑。
  - macOS Apple Silicon：“last30days-pp-mcp-darwin-arm64.mcpb”

#### 5. [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 77,149 · +686.9/天 (实测92h)
- **概述**：Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 和 Pi 的出版级图表设计。
- **核心与特点**：
  - 一种Agent 技能，可在您的品牌中将图表绘制为一个独立的 HTML + SVG 文件。
  - 默认情况下，PNG 通过 Playwright 以 2 倍栅格化图表。 One-time setup:.

#### 6. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ★ 74,275 · +656.9/天 (实测46h)
- **概述**：注：本项目基于 Apache 2.0 协议开源，完全免费。
- **核心与特点**：
  - 在 2 小时内从零开始训练您自己的 64M LLM。
  - CPU：英特尔(R)酷睿(TM) i9-10980XE CPU @ 3.00GHz
  - 当然，这个项目还是希望保留原生 PyTorch 的普适性，所以这里做的是现实的折中，在当前实现下，\`4 experts / top-1\` 这个甜点配置大约只比 dense 模型慢 \`50%\` 左右。

#### 7. [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 69,413 · +624.8/天 (实测46h)
- **概述**：CLI-Anything：使所有软件 Agent 原生化。
- **核心与特点**：
  - 测试覆盖率 - 更多 E2E 场景、边缘情况、工作流程测试
  - 依赖于可用的源代码 - 7 阶段管道从源代码进行分析和生成。
  - CLI-Hub 还获得了 PyPI 自动发布工作流程和包刷新管道。

#### 8. [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 10,184 · +572.9/天 (实测92h)
- **概述**：避免常见的 App Store 和 Google Play 拒绝。
- **核心与特点**：
  - 打开剧本和预提交保护，其中包含 128 个记录的拒绝模式和修复、隐私清单和数据安全检查、117 个跟踪…
  - 谷歌在 2025 年因违反政策而屏蔽了超过 175 万个 Play 提交内容，并阻止了超过 255,000 个应用程序获得过多的…
  - 自 2025 年底以来，在没有指定提供商的同意模式的情况下将个人数据发送到外部人工智能的应用程序将被拒绝。

#### 9. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 330,560 · +561.4/天 (实测92h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 10. [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 15,267 · +489.8/天 (实测46h)
- **概述**：旨在与 Stitch MCP 服务器配合使用的Agent 技能库。
- **核心与特点**：
  - 每个技能都遵循 Agent Skills 开放标准，以便与 Antigravity、Gemini CLI、Claude Code、Cursor 等编程 Agent兼容。
  - Google Stitch 的Agent 技能和插件的集合，遵循Agent 技能开放标准。
  - 验证：将 Stitch HTML 转换为其他 UI 框架并验证语法的技能。

#### 11. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `track` · ★ 81,291 · +473.8/天 (实测46h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 12. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 203,250 · +437.5/天 (实测92h)
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

#### 13. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 7156 likes · +175.3/天 (实测92h)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 14. [p-e-w/heretic](https://github.com/p-e-w/heretic)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 44,715 · +403.7/天 (实测46h)
- **概述**：免训练语言模型修改。
- **核心与特点**：
  - 取消审查制度、抑制不当行为、减少阿谀奉承等等
  - 任意等级消融 (ARA)\[^4\]：这是默认修饰符，并且是
  - 定向消融又名“消融”\[^5\]：经典的拒绝方法

#### 15. [n8n-io/nod](https://github.com/n8n-io/nod)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 5,986 · +374.6/天 (实测46h)
- **概述**：拥有自己的计算机的开源个人 Agent。
- **核心与特点**：
  - 它会追踪发票、准备您的电话并取消真实网站上的试用，并在采取行动之前进行询问。
  - 在您选择的型号的机器上运行。
  - 在 Node.js 24、Fastify、React、带有 pg-boss 的 PostgreSQL、Pi 代理运行时、代理浏览器、Composio、MCP 和 Electron 上使用 TypeScript 构建。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 1892 likes · 热度 75.5
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 2. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 330,560 · 热度 74.9
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 3. [Advent of Code 2026](https://lobste.rs/s/ckfcg1)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 107 pts · 热度 74.2
- **概述**：o-OO\\IIIIII/__\\IIIIIIIIIIIIIIIIIIIIIIIIIIIIII。
- **核心与特点**：特点：标签 event, programming。

#### 4. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 230,481 · 热度 72.8
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 5. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 214,509 · 热度 72.3
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 6. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 203,250 · 热度 72.0
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

#### 7. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 199,318 · 热度 71.9
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。

#### 8. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 1246 likes · 热度 71.3 · 🏭 制造 `30`
- **概述**：预合并的 GGUF 变体和单独的 LoRA 适配器，用于兼容 Inkling 2 Mini 配重。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 大多数平均值可能来自原始拒绝的无害提示（其中 1-6％）和适配器答案，其中第一个标记…
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。

#### 9. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1139 likes · 热度 70.4 · 🏭 制造 `30`
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 10. [github/spec-kit](https://github.com/github/spec-kit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 153,339 · 热度 70.3
- **概述**：帮助您开始使用 SDD 或任何其他流程的工具包！
- **核心与特点**：
  - 与您的编程 Agent一起构建规范、修复错误或评估想法。
  - “指定预设搜索”、“指定工作流程搜索”和“指定捆绑搜索”。
  - 在工作流程中自动执行命令和检查。

#### 11. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ★ 136,944 · 热度 69.7
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 12. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 132,524 · 热度 69.5
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 13. [earendil-works/pi](https://github.com/earendil-works/pi)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 125,097 · 热度 69.2
- **概述**：AI Agent 工具包：统一LLM API、代理循环、TUI、编程 AgentCLI。
- **核心与特点**：
  - Pi 是一个最小的、可扩展的Agent 工具，您可以自己制作。
  - Gondolin 扩展：将“pi”和提供者身份验证保留在主机上，同时将内置工具和“!”命令路由到本地 Linux 微虚拟机。
  - 普通 Docker：在本地容器中运行整个“pi”进程以进行简单隔离。

#### 14. [Lazy Senior Dev Mode Made My App Smaller. Was It Better?](https://dev.to/necoz/lazy-senior-dev-mode-made-my-app-smaller-was-it-better-90i)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 90 reactions · 热度 67.7
- **概述**：如果您对马尾辫感到好奇，请举手。
- **核心与特点**：
  - 相同的规格，相同的型号，相同的提示。
  - 标记为 ai、webdev、claude、necoz。
  - 人工智能构建引发个性与尺寸之争

#### 15. [When Does Temporal Grounding Help Video Reasoning?](https://arxiv.org/abs/2611.37452)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `track` · ▲ 69 upvotes · 热度 67.3
- **概述**：新的基准和指标表明，时间扎根推理模型经常未充分利用其预测的证据跨度，但通过必要的证据注释和扎根强化学习进行训练……。
- **核心与特点**：特点：标签 Temporally Grounded Reasoning, TGR models, grounding reliance, needle-in-a-haystack benchmark，关联代码仓 shuyansy/tgr-reliance。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 3,092 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [Vision in the Era of Agents: Toward Recursive Self-Improvement](https://arxiv.org/abs/2611.41879)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `track` · ▲ 25 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：一项调查根据经验驱动的变化深度（任务内适应、自我进化和递归自我改进）对视觉代理进行分类，并审查了跨视觉代理的方法、基准和评估协议……。
- **核心与特点**：特点：标签 large language model (LLM) agents, visual agents, agent harness, within-task adaptation，关联代码仓 heshuting555/awesome-visual-agent。

#### 3. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `track` · ★ 582 · E2_early_breakout
- **概述**：大语言模型(LLM)能否通过编辑权重来调试机器人？
- **核心与特点**：
  - 代码、65 行编辑、16 条实验日志和证据。
  - V2 和真实机器人实验正在进行中。
  - GPT-6 Astra 读取预训练的机器人策略的权重，并通过编辑 65 个Token 嵌入行来修复一类指令故障。

#### 4. [gogoymh/auto-ontology-mcp](https://github.com/gogoymh/auto-ontology-mcp)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ★ 571 · E2_early_breakout
- **概述**：NVIDIA Auto Ontology 的语义层和个人知识库作为 Claude、ChatGPT 和其他 MCP 客户端的 MCP 服务器。
- **核心与特点**：
  - Auto Ontology MCP (\`auto-ontology-mcp\`) 将 NVIDIA Auto Ontology 的语义层带到任何 MCP 客户端，以实现两项工作
  - 它根据 Apache License 2.0 “按原样”提供，不提供任何形式的保证。使用它的风险由您自行承担。

#### 5. [Harness^2: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation](https://arxiv.org/abs/2611.41846)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `track` · ▲ 13 upvotes · E1_research_paper
- **概述**：Harness² 使用编程 Agent来训练视觉语言模型机器人代理的特定任务视觉运动技能和视觉定位器，从而改进模拟中和真实双臂机器人上的细粒度操作，而无需…。
- **核心与特点**：特点：标签 vision-language models (VLMs), vision-language-action models (VLAs), fine-grained manipulation, visuomotor skills。

#### 6. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 527 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 7. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 516 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 8. [jackulau/coding.sh](https://github.com/jackulau/coding.sh)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 316 · E2_early_breakout
- **概述**：AI Agent 的开源、本地优先可观察性和评估。
- **核心与特点**：
  - 看看 Claude Code、Codex、Cursor 和其他人做了什么以及花费了多少。
  - coding.sh 记录您的 AI Agent所做的事情：每次提示、模型调用、工具调用、文件更改及其成本。
  - \`coding.sh init --proxy\` 通过记录每个的本地 API 代理路由 Claude Code 和 Codex

#### 9. [maomada/KubeAtlas](https://github.com/maomada/KubeAtlas)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `horizon` · ★ 293 · E2_early_breakout
- **概述**：自托管 Kubernetes 操作控制台，具有Hub/Agent 控制面、多集群可见性、Helm 和范围内的 MCP 访问。
- **核心与特点**：
  - 使用范围为选定集群和您的权限的凭证通过 MCP 连接 AI 客户端。
  - 调查工作负载运行状况、日志、事件和资源更改时间表的问题。 Cluster checks · Upgrade impact checks
  - 通过调度请求、节点容量和成本分配来审查容量和成本。

#### 10. [yanstd888/9routerx](https://github.com/yanstd888/9routerx)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 291 · E2_early_breakout
- **概述**：9RouterX (9R Next Go Generation)。
- **核心与特点**：
  - 单二进制 Go AI 路由器、LLM 网关和 20-40% 的令牌节省器。
  - 跨 394 个提供商、28 个 OAuth 和 248 个免费模型（24 个无密钥）路由 Claude Code、Cursor 和 Codex — OpenAI、Claude、Gemini、DeepSeek、Groq、Ollama…
  - 原子自我更新：更新交换单个二进制文件（“9routerx update”或容器映像拉取），而无需重建本地包树。

#### 11. [Long-horizon Compositional Manipulation via Meta-Network Dynamic Adaptation](https://arxiv.org/abs/2611.37211)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ▲ 6 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：视觉-语言-动作（VLA）策略极大地扩展了从大规模模仿数据中学习的机器人操纵行为的范围。
- **核心与特点**：
  - However, adapting them to new long-horizon tasks remains challenging, as a single policy must identify, sequence, and execute multiple skills…
  - We introduce SPELL, a Skill-level Parameter Encoding framework for Long-horizon Learning that addresses this problem by composing task-specific…
  - During execution, SPELL dynamically activates the appropriate skill adapter as the task progresses, enabling adaptation to unseen compositions…

#### 12. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 157 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - Playwright MCP 服务器，用于浏览器自动化，具有 11 个工具（2,440 个模式令牌，或 1,731 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 13. [gmpetrov/agent-screenplay](https://github.com/gmpetrov/agent-screenplay)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 140 · E2_early_breakout
- **概述**：精美的屏幕录制，由您最喜欢的AI Agent制作。
- **核心与特点**：
  - 只需一提示即可创建精美的屏幕录制内容。
  - 输出：默认1920×1080，30 fps；任何尺寸，最高 4K，24 至 60 fps，可选 GIF。
  - 没有屏幕的客服人员可以通过以下步骤登录：\`{ &quot;type&quot;: &quot;${EMAIL}&quot;, &quot;into&quot;: &quot;label=Email&quot; }\`, \`{ &quot;type&quot;: &quot;${PASSWORD}&quot;, &quot;into&quot;…

#### 14. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 123 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 15. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1139 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 128 条 · 精选 Top 5）

#### 1. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · +175.3/天 (实测92h)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 2. [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- **信号指标**：热度 `76.0` · 分级 `track` · +75.9/天 (实测92h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 视觉语言理解：对图像和视频理解的本机支持，从 STEM 图表和文档到小时级视频。
  - Qwen3.8-27B具有以下增强功能

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · +60.3/天 (实测92h)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……

#### 4. [DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF](https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +46.2/天 (实测92h)
- **概述**：重要提示：这是第一个超过 730“arc-c”（“735”：比 Qwen 3.8 27B 高 144 分）和 880 ARC-E（OpenAI、Claude 和 Gemini“智力区域”）的微调。
- **核心与特点**：
  - 在 Q4_K_S（4 位）量化上，常规 GGUF 约为 75 t/s，而 MTP GGUF（接受率为 60%，2 Token）可以超过 90 T/S。
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 事实上，当模型处于思维模式时，大多数情况下都会超过 INSTRUCT 基准分数。

#### 5. [huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +46.2/天 (实测92h)
- **概述**：这是使用删节创建的 Qwen/Qwen3.8-27B 的未经审查版本（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 前 15 层被保留而没有烧蚀。
  - 这是一个粗略的概念验证实现，可以在不使用 TransformerLens 的情况下消除 LLM 模型中的拒绝。

#### 🤖 AI Agent 与 AI 编程工程（匹配 136 条 · 精选 Top 5）

#### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `74.9` · 分级 `track` · +561.4/天 (实测92h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 2. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `track` · +236.6/天 (实测46h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 3. [anthropics/skills](https://github.com/anthropics/skills)
- **信号指标**：热度 `72.0` · 分级 `track` · +437.5/天 (实测92h)
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

#### 4. [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap)
- **信号指标**：热度 `70.8` · 分级 `track` · +13.8/天 (实测92h)
- **概述**：BFS \`bfs_head_v1_qwen_2.1\` 的头/脸交换演示。
- **核心与特点**：
  - LoRA on Qwen-Image-2.1, with an optional
  - Qwen-Image-2.1 和 Viggle Turbo LoRA 均获得 Qwen 研究许可（非商业）。
  - Viggle turbo 6-step mode.

#### 5. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `70.4` · 分级 `track` · +129.1/天 (实测92h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 👁️ 工业视觉、多模态与语音（匹配 64 条 · 精选 Top 5）

#### 1. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · +175.3/天 (实测92h)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 2. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +139.6/天 (实测92h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 3. [facebook/sam3](https://huggingface.co/facebook/sam3)
- **信号指标**：热度 `76.0` · 分级 `track` · +84.0/天 (实测92h)
- **概述**：Trending Hugging Face open-weight AI model for mask generation.
- **核心与特点**：
  - 核心任务：mask generation
  - 运行栈 / 框架：transformers
  - 关键能力标签：transformers, sam3_video, feature extraction, sam3

#### 4. [facebook/sam-3d-body-dinov3](https://huggingface.co/facebook/sam-3d-body-dinov3)
- **信号指标**：热度 `76.0` · 分级 `track` · +82.7/天 (实测92h)
- **概述**：Trending Hugging Face open-weight AI model.
- **核心与特点**：
  - 运行栈 / 框架：sam-3d-body
  - 关键能力标签：sam 3d body, sam 3d, 3d human mesh recovery, human pose estimation

#### 5. [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- **信号指标**：热度 `76.0` · 分级 `track` · +75.9/天 (实测92h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 视觉语言理解：对图像和视频理解的本机支持，从 STEM 图表和文档到小时级视频。
  - Qwen3.8-27B具有以下增强功能

#### 📊 机器学习与科学智能（匹配 40 条 · 精选 Top 5）

#### 1. [When Does Temporal Grounding Help Video Reasoning?](https://arxiv.org/abs/2611.37452)
- **信号指标**：热度 `67.3` · 分级 `track` · 增速待积累 (unknown)
- **概述**：新的基准和指标表明，时间扎根推理模型经常未充分利用其预测的证据跨度，但通过必要的证据注释和扎根强化学习进行训练……。
- **核心与特点**：特点：标签 Temporally Grounded Reasoning, TGR models, grounding reliance, needle-in-a-haystack benchmark，关联代码仓 shuyansy/tgr-reliance。

#### 2. [ggml-org/ggml](https://github.com/ggml-org/ggml)
- **信号指标**：热度 `57.1` · 分级 `track` · +11.7/天 (实测92h)
- **概述**：用于机器学习的张量库。
- **核心与特点**：
  - 跨平台 - x86、ARM、RISC-V、LoongArch、PowerPC、s390x 和 WebAssembly
  - 没有任何依赖的纯 C/C++ 实现
  - 广泛的后端支持 - CPU、GPU、NPU 和浏览器

#### 3. [pytorch/torchtitan](https://github.com/pytorch/torchtitan)
- **信号指标**：热度 `51.3` · 分级 `track` · +11.9/天 (实测46h)
- **概述**：用于训练生成式 AI 模型的 PyTorch 原生平台。
- **核心与特点**：
  - 管道并行：1F1B、Interleaved 1F1B、GPipe 和其他“torch.distributed.pipelined”计划
  - 具有打包、混合和可检查点状态的谷物数据管道
  - 指标：TensorBoard 或 W&amp;B 中的损耗、内存、吞吐量、TFLOP 和 MFU

#### 4. [Harness^2: Building Robotic Harnesses with a VLM Harness for Fine-Grained Manipulation](https://arxiv.org/abs/2611.41846)
- **信号指标**：热度 `41.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Harness² 使用编程 Agent来训练视觉语言模型机器人代理的特定任务视觉运动技能和视觉定位器，从而改进模拟中和真实双臂机器人上的细粒度操作，而无需…。
- **核心与特点**：特点：标签 vision-language models (VLMs), vision-language-action models (VLAs), fine-grained manipulation, visuomotor skills。

#### 5. [Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2611.41862)
- **信号指标**：热度 `40.6` · 分级 `track` · 增速待积累 (unknown)
- **概述**：训练推理不匹配是一个众所周知的问题，它会降低可验证奖励强化学习 (RLVR) 的性能。
- **核心与特点**：
  - 这个问题目前被定义为使用来自自身不完美版本的样本来训练训练器：经过优化的采样器可以满足……
  - 因此，当前的 RLVR 算法旨在解决由于采样器的离策略而导致的训练器梯度差异……
  - 因此，我们仅将训练器视为获得采样器真实梯度近似值的机制。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 63 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · +60.3/天 (实测92h)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……

#### 2. [DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF](https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +46.2/天 (实测92h)
- **概述**：重要提示：这是第一个超过 730“arc-c”（“735”：比 Qwen 3.8 27B 高 144 分）和 880 ARC-E（OpenAI、Claude 和 Gemini“智力区域”）的微调。
- **核心与特点**：
  - 在 Q4_K_S（4 位）量化上，常规 GGUF 约为 75 t/s，而 MTP GGUF（接受率为 60%，2 Token）可以超过 90 T/S。
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 事实上，当模型处于思维模式时，大多数情况下都会超过 INSTRUCT 基准分数。

#### 3. [huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +46.2/天 (实测92h)
- **概述**：这是使用删节创建的 Qwen/Qwen3.8-27B 的未经审查版本（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 前 15 层被保留而没有烧蚀。
  - 这是一个粗略的概念验证实现，可以在不使用 TransformerLens 的情况下消除 LLM 模型中的拒绝。

#### 4. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `75.5` · 分级 `track` · +71.7/天 (实测92h)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 5. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **信号指标**：热度 `71.3` · 分级 `track` · +52.4/天 (实测92h)
- **概述**：预合并的 GGUF 变体和单独的 LoRA 适配器，用于兼容 Inkling 2 Mini 配重。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 大多数平均值可能来自原始拒绝的无害提示（其中 1-6％）和适配器答案，其中第一个标记…
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。

#### 🗄️ 数据工程、数据库与知识检索（匹配 36 条 · 精选 Top 5）

#### 1. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.3` · 分级 `track` · +784.1/天 (实测46h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 2. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **信号指标**：热度 `71.9` · 分级 `track` · +161.4/天 (实测46h)
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。

#### 3. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.6` · 分级 `track` · +473.8/天 (实测46h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 4. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.5` · 分级 `track` · +96.5/天 (实测46h)
- **概述**：预索引代码知识图，代码更改自动同步，适用于 Claude Code、Codex、Gemini、Cursor、OpenCode、AntiGravity、Kiro、CoPilot 和 Hermes Agent。
- **核心与特点**：
  - 更少的令牌、更少的工具调用、100% 本地化
  - 运行“代码图升级”
  - 存储 — 所有内容都通过 FTS5 全文搜索存储到本地 SQLite 数据库 (\`.codegraph/codegraph.db\`) 中。

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +20.9/天 (实测92h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 119 条 · 精选 Top 5）

#### 1. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `track` · +236.6/天 (实测46h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 2. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.5` · 分级 `track` · +224.7/天 (实测46h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 3. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.2` · 分级 `track` · +195.1/天 (实测46h)
- **概述**：AI Agent 工具包：统一LLM API、代理循环、TUI、编程 AgentCLI。
- **核心与特点**：
  - Pi 是一个最小的、可扩展的Agent 工具，您可以自己制作。
  - Gondolin 扩展：将“pi”和提供者身份验证保留在主机上，同时将内置工具和“!”命令路由到本地 Linux 微虚拟机。
  - 普通 Docker：在本地容器中运行整个“pi”进程以进行简单隔离。

#### 4. [rtk-ai/rtk](https://github.com/rtk-ai/rtk)
- **信号指标**：热度 `67.1` · 分级 `track` · +114.7/天 (实测46h)
- **概述**：CLI 代理可将常见开发命令的 LLM 令牌消耗减少 60-90%。
- **核心与特点**：
  - 单个 Rust 二进制文件，零依赖
  - AI 编程 Agent 的成本降低引擎。
  - 将大文件读取交给您选择的更便宜的型号。该文件永远不会进入您的 Agent上下文（Claude Code，以及您的 API 密钥）。

#### 5. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.6` · 分级 `track` · +473.8/天 (实测46h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 44 条 · 精选 Top 5）

#### 1. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `71.3` · 分级 `track` · +52.4/天 (实测92h)
- **概述**：预合并的 GGUF 变体和单独的 LoRA 适配器，用于兼容 Inkling 2 Mini 配重。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 大多数平均值可能来自原始拒绝的无害提示（其中 1-6％）和适配器答案，其中第一个标记…
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。

#### 2. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：制造相关 `30` · 热度 `70.4` · 分级 `track` · +129.1/天 (实测92h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 3. [llamaindex/OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1)
- **信号指标**：制造相关 `30` · 热度 `63.1` · 分级 `track` · +49.0/天 (实测92h)
- **概述**：OCRia-nano-1 是一个 810 万参数的模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 准确度：ParseBench-2 上为 59.2，领先于 CPU 解析器 Indra (55.1) 和
  - 速度：16 个 vCPU 上每秒 27.8 页，一个内核上每页 426 毫秒，是 LiteParse 与 Tesseract 的两倍。
  - 默认情况下，OCR 页面以 250 DPI 渲染（“--dpi”会更改它）。

#### 4. [ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `63.0` · 分级 `track` · +66.3/天 (实测92h)
- **概述**：This repository provides GGUF quantizations of Inkling-2-Mini at four sizes: IQ2_S (2.75 bits per weight), Q2_K_XL (3.00), IQ3_XXS (3.25) and IQ3_S (3.50).
- **核心与特点**：
  - 因此，量化嵌入将使下载量减少约 0.7 GB，并且不释放 VRAM。
  - \`token_embd.weight\`（201,024 x 2304 权重，0.93 GB）在每个构建中存储在 BF16 中，即它在已发布检查点中的精度。
  - 原因是 llama.cpp 保存它的地方

#### 5. [orcarouter/Inkling-2-Mini-abliterated-GGUF](https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `62.3` · 分级 `track` · +43.0/天 (实测92h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, inkling

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `error` | 0 | 13535 | cs.CV: HTTP 403; cs.CL: HTTP 403; cs.AI: HTTP 403 |
| `devto` | `devto` | `ok` | 35 | 8952 | 35 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 55 | 10668 | 55 rising repos |
| `github_trending` | `github` | `ok` | 130 | 20175 | 130 repos across 10 pages |
| `hackernews` | `hackernews` | `error` | 0 | 25620 | front_page: ReadTimeout: The read operation timed out; recent: deadline exceeded |
| `huggingface_models` | `huggingface` | `ok` | 40 | 981 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1336 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 960 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 19 | 1057 | 19 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 29900 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
