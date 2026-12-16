# TechPulse Radar 技术情报日报 (2026-12-03)

- **Run ID**: `20261203T000002Z`
- **基准时间 (UTC)**: `2026-12-03T00:00:02.329931+00:00`
- **发布状态**: `ok` — 核心源可用 6/7，公开实体 621 条
- **有效公开信号**: 621 条（制造/物理AI ≥30 分: 33 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 41 条 · LLM增强 0 条 · 中文翻译 131 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-03 技术情报雷达：覆盖 621 条公开技术信号**

- 增长最快 Top1：Amazon-FMR/Ergo（+980.0/天 (实测24h)）
- 高关注 Top1：Freehand: The Bitter Lesson Comes to Agent Harnesses（热度 88.0）
- 最新发布 Top1：SafeWorld collaborates with NVIDIA to further safety testing for robotics（发布 12-02 22:37 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 33 项，重点关注：opensetlabs/openset-llm、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [SafeWorld collaborates with NVIDIA to further safety testing for robotics](https://therobotreport.com/safeworld-collaborates-with-nvidia-to-further-safety-testing-for-robotics)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-02 22:37 UTC
- **概述**：SafeWorld 希望通过其安全测试工作流程和基准为新一波代理机器人制定更好的安全策略。
- **核心与特点**：
  - SafeWorld 提供自动化的生成 3D 模拟工具，使硬件制造商和部署者能够验证人工智能驱动的机器。
  - SafeWorld 昨天宣布正在深化与 NVIDIA 的集成，以提高机器人安全性。
  - 该公司推出了基于 NVIDIA Isaac Sim 的安全测试工作流程，以及基于 NVIDIA Isaac 的公共物理 AI 安全基准……

#### 2. [The demand for frontier intelligence](https://openai.com/index/the-demand-for-frontier-intelligence)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-02 20:00 UTC
- **概述**：OpenAI 经济研究研究了前沿推理模型的商业使用如何增长以及不同角色和能力的使用情况如何变化。
- **核心与特点**：
  - 商业用户现在向大型推理模型发送的请求数量是七个月前的三倍。
  - 作者：Elliott Mokski 和 Suproteem Sarkar
  - 推理模型通常用于在较长时间范围内解决更困难的问题，一直是人工智能功能的核心……

#### 3. [TorchCodec 1.0: The Media Layer of PyTorch](https://pytorch.org/blog/torchcodec-1-0-the-media-layer-of-pytorch)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · 频道匹配 45 · 发布 12-02 19:17 UTC
- **概述**：TorchCodec 1.0 来了！
- **核心与特点**：
  - TorchCodec 最初是一个视频解码库，目标很简单：有效地将编码视频转换为 RGB 视频帧张量。
  - 从那时起，它就成长了……

#### 4. [AWS Context Goes Generally Available With Free Shared Graphs for Business Agents](https://infoq.com/news/2026/12/aws-context-ga)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-02 18:14 UTC
- **概述**：AWS 已普遍推出 AWS Context，该服务可构建一个共享上下文图，展示组织的数据、术语和规则如何关联，以便代理可以查询该图……。
- **核心与特点**：
  - 根据 AWS 的说法，为符合条件的第一方数据库和分析服务创建和存储这些图表不需要额外费用。
  - 作者：罗伯特·克扎钦斯基

#### 5. [Boost Protein Expression and Predict Variant Effects with CodonFM 5B](https://developer.nvidia.com/blog/boost-protein-expression-and-predict-variant-effects-with-codonfm-5b)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-02 18:00 UTC
- **概述**：不同的 RNA 序列可以编码相同的蛋白质，但产生的量不同，这使得序列选择成为治疗性 RNA 设计的主要挑战。
- **核心与特点**：
  - CodonFM 开放 RNA 基础模型系列正在扩展，推出两个新的 50 亿参数模型，以帮助研究人员应对这一挑战……
  - CodonFM 学习蛋白质编码序列中上下文相关的密码子使用模式。
  - 通过标记单个密码子而不是氨基酸，它保留了基于氨基酸的蛋白质模型无法做到的同义序列变异……

#### 6. [Enchanted Tools enters liquidation, seeks buyer](https://therobotreport.com/enchanted-tools-enters-liquidation-seeks-buyer)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 30 · 发布 12-02 17:34 UTC
- **概述**：Enchanted Tools 表示，在未能完成一轮融资后，该公司将在 12 月中旬继续运营。
- **核心与特点**：
  - Mirokaï 服务机器人背后的法国初创公司 Enchanted Tools 今天表示，在未能获得…
  - 该公司表示，运营将持续到 12 月中旬，同时寻找买家。
  - Enchanted Tools 表示，几位战略投资者对这轮融资表现出了坚定的承诺，但该公司未能完成融资。

#### 7. [Post-Training NVIDIA Nemotron to Increase Accuracy in Your Scientific Domain](https://developer.nvidia.com/blog/post-training-nvidia-nemotron-to-increase-accuracy-in-your-scientific-domain)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · 频道匹配 75 · 发布 12-02 17:00 UTC
- **概述**：代理人工智能正在重塑科学研究和创新。
- **核心与特点**：
  - 研究人员用自然语言传达复杂的科学假设，并让自主 Agent……
  - 科学代理正在承担更长、更复杂且日益可视化的工作流程。
  - 准确性和推理效率在每一步都很重要。

#### 8. [The Proof That Shook Mathematics](https://spectrum.ieee.org/riemann-ai-proof)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 45 · 发布 12-02 16:00 UTC
- **概述**：11 月 20 日，人择数学家 Levent Alpöge 宣布他和人择人工智能 Claude 证明了黎曼猜想：这是数学领域最重要的开放问题之一……。
- **核心与特点**：
  - 接下来是疯狂地急于发布完全由人类编写的竞争证明，以及社区的咖啡和计算推动的努力……
  - 卡内基梅隆大学的杰里米·阿维加德 (Jeremy Avigad) 表示，这 48 小时将被视为“数学史上最戏剧性的事件之一”。
  - 黎曼猜想是克莱数学研究所在本世纪初提出的七个价值 100 万美元的千年奖问题之一。

#### 9. [Introducing MolmoWeb 2: Advancing open visual web agents with reinforcement learning](https://huggingface.co/blog/allenai/molmoweb2)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · 频道匹配 30 · 发布 12-02 15:59 UTC
- **概述**：今天，我们将介绍 MolmoWeb 2，这是一系列可视化 Web 代理，可以开箱即用地处理长期浏览任务，并为开发人员构建自己的代理提供了一个起点。
- **核心与特点**：
  - 我们将发布三种尺寸的模型权重和训练数据，从紧凑的 4B 模型到我们最强大的 27B 模型。
  - 开发人员可以从已发布的代理开始，并使它们适应他们关心的网站或工作流程。
  - MolmoWeb 2 使用与人们相同的页面和控件。

#### 10. [Gemma 4 as an Agent on an 8 GB GPU: E2B, E4B or 12B?](https://dev.to/gde/gemma-4-as-an-agent-on-an-8-gb-gpu-e2b-e4b-or-12b-4l8)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 12 reactions · 发布 12-02 15:36 UTC
- **概述**：Gemma 4 12B 在 8 GB RTX 3050 上运行，响应了 500 个工具调用任务中的 485 个。
- **核心与特点**：
  - E4B 需要考虑以 2.19 倍的时间达到 435； E2B 错过了其中的大部分。
  - 对于此卡上的代理人，将 12B 与其起草人一起送达。

#### 11. [Implementing 128-bit atomics in Cranelift](https://lobste.rs/s/51e1sh)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 26 pts · 发布 12-02 15:30 UTC
- **概述**：基于 Cranelift 的 rustc 代码生成后端 rustc_codegen_cranelift 可以很好地构建大多数 Rust 项目，但由于当前的限制（例如不完整的支持），有一些例外……。
- **核心与特点**：
  - 但目前它无法编译的最突出的项目也许是 Rust 标准库。
  - 目前，使用 Cranelift 编译标准库需要两个补丁（1、2）。
  - 这是因为 Cranelift 尚不支持所有目标上的 128 位原子。

#### 12. [Run Low-Latency Quantum Workloads on NVIDIA Groq 3 LPX](https://developer.nvidia.com/blog/run-low-latency-quantum-workloads-on-nvidia-groq-3-lpx)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `watch` · 频道匹配 38 · 发布 12-02 15:10 UTC
- **概述**：NVIDIA Groq 3 LPX 中的语言处理单元 (LPU) 专为低延迟 AI 推理而设计，提供了一种新的量子纠错解码方法。
- **核心与特点**：
  - 快速解码对于量子计算机运行时纠正错误至关重要，这使其成为容错量子计算的关键挑战。
  - 容错量子计算机依靠量子纠错（QEC）和量子处理单元（QPU）校准来管理错误。
  - QEC 的核心是实时解码，这是一项需要高吞吐量和大约 10 微秒响应时间的推理任务。

#### 13. [RealSense left one big company. Why is it joining another?](https://therobotreport.com/realsense-left-one-big-company-why-is-it-joining-another)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 30 · 发布 12-02 13:00 UTC
- **概述**：康耐视 5 亿美元的收购结束了 RealSense 不到 17 个月的独立时间，该公司最近从英特尔剥离出来。
- **核心与特点**：
  - 当 RealSense 于 2025 年 7 月从英特尔剥离出来时，好处之一就是可以自己做出决定。
  - 深度摄像头团队在一家芯片制造商内部工作了数年，该制造商最大的赌注都在其他地方。
  - 作为一家独立公司，RealSense 可以设定自己的优先事项，并按照机器人客户的步伐行动。

#### 14. [Lessons from production: Scaling OpenTelemetry and measuring eBPF overhead](https://cncf.io/blog/2026/12/02/lessons-from-production-scaling-opentelemetry-and-measuring-ebpf-overhead)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 90 · 发布 12-02 12:00 UTC
- **概述**：为什么数据必须变得更好2025 年 12 月，我们分享了如何使用 OpenTelemetry (OTel) 和中央 LGTM 后端 (Loki…。
- **核心与特点**：
  - 发布于 2026 年 12 月 2 日，作者：STCLab SRE 团队 DevOps 工程师 Grace Park、Ihyeok Song 和 Eunseo Park
  - 本文重点介绍的 CNCF 项目
  - 在第二篇文章中，我们介绍了 HolmesGPT，这是一种AI Agent，可以使用相同的指标、日志和跟踪来调查警报。

#### 15. [Presentation: Refreshing Stale Code Intelligence](https://infoq.com/presentations/ai-coding-agents-repo-rules)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-02 11:00 UTC
- **概述**：Jeff Smith 讨论了代理代码生成中的“情报差距”，解释了为什么 RAG 无法检索未记录的部落知识。
- **核心与特点**：
  - 他分享了有关 PR 审查疲劳、回购指纹识别和实际工作流程的具体数据，供工程领导者提取架构……

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 1593 likes · +980.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 2. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 215,387 · +878.0/天 (实测24h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 3. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 331,416 · +856.0/天 (实测24h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 4. [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 23,501 · +810.0/天 (实测24h)
- **概述**：Qt \`6.6+\` 不再支持没有 \`AVX\` 指令集的 CPU。
- **核心与特点**：
  - 下载器的集大成者
  - 当 60% 的桌面文本被翻译后，一种新的语言将进入应用程序。未翻译的文本以英文显示。
  - 始终轻松掌控。用于第三方工具的“aria2”兼容 RPC API。下载过程中更改 URL、标头或代理。

#### 5. [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `track` · ★ 20,960 · +781.0/天 (实测24h)
- **概述**：一个链接，一键出片：开源 AI 视频剪辑桌面工具。
- **核心与特点**：
  - 将播客、访谈、课程等长视频自动剪成短视频
  - 生成字幕、封面和发布文案
  - 适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。

#### 6. [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 77,875 · +726.0/天 (实测24h)
- **概述**：Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 和 Pi 的出版级图表设计。
- **核心与特点**：
  - 一种Agent 技能，可在您的品牌中将图表绘制为一个独立的 HTML + SVG 文件。
  - 默认情况下，PNG 通过 Playwright 以 2 倍栅格化图表。 One-time setup:.

#### 7. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 79,562 · +643.0/天 (实测24h)
- **概述**：AI Agent技能可研究 Reddit、X、YouTube、HN、Polymarket 和网络上的任何主题。
- **核心与特点**：
  - 然后综合一个有依据的总结
  - 一个AI Agent主导的搜索引擎，通过点赞、点赞和真钱来评分，而不是编辑。
  - macOS Apple Silicon：“last30days-pp-mcp-darwin-arm64.mcpb”

#### 8. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1327 likes · +557.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 9. [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 69,951 · +538.0/天 (实测24h)
- **概述**：CLI-Anything：使所有软件 Agent 原生化。
- **核心与特点**：
  - 测试覆盖率 - 更多 E2E 场景、边缘情况、工作流程测试
  - 依赖于可用的源代码 - 7 阶段管道从源代码进行分析和生成。
  - CLI-Hub 还获得了 PyPI 自动发布工作流程和包刷新管道。

#### 10. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ★ 74,792 · +517.0/天 (实测24h)
- **概述**：注：本项目基于 Apache 2.0 协议开源，完全免费。
- **核心与特点**：
  - 在 2 小时内从零开始训练您自己的 64M LLM。
  - CPU：英特尔(R)酷睿(TM) i9-10980XE CPU @ 3.00GHz
  - 当然，这个项目还是希望保留原生 PyTorch 的普适性，所以这里做的是现实的折中，在当前实现下，\`4 experts / top-1\` 这个甜点配置大约只比 dense 模型慢 \`50%\` 左右。

#### 11. [google/cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 314 likes · +190.0/天 (实测24h)
- **概述**：许可证：Apache 2.0 \|作者：谷歌 DeepMind。
- **核心与特点**：
  - Tahoe-100M：高通量组合条形码单细胞化学筛选分析暴露于……的多种人类癌细胞系
  - 第 2 阶段（“ExpressionDecoder”）：映射第 1 阶段排名的基因输出和基线的轻量级数据集特定 MLP 解码器（“解码器/ /”）…
  - LINCS L1000：高通量批量化学筛选，可对广泛的人类癌细胞系中的数千种小分子进行分析。

#### 12. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `track` · ★ 81,740 · +449.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 13. [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 15,690 · +423.0/天 (实测24h)
- **概述**：旨在与 Stitch MCP 服务器配合使用的Agent 技能库。
- **核心与特点**：
  - 每个技能都遵循 Agent Skills 开放标准，以便与 Antigravity、Gemini CLI、Claude Code、Cursor 等编程 Agent兼容。
  - Google Stitch 的Agent 技能和插件的集合，遵循Agent 技能开放标准。
  - 验证：将 Stitch HTML 转换为其他 UI 框架并验证语法的技能。

#### 14. [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 10,587 · +403.0/天 (实测24h)
- **概述**：避免常见的 App Store 和 Google Play 拒绝。
- **核心与特点**：
  - 打开剧本和预提交保护，其中包含 128 个记录的拒绝模式和修复、隐私清单和数据安全检查、117 个跟踪…
  - 谷歌在 2025 年因违反政策而屏蔽了超过 175 万个 Play 提交内容，并阻止了超过 255,000 个应用程序获得过多的…
  - 自 2025 年底以来，在没有指定提供商的同意模式的情况下将个人数据发送到外部人工智能的应用程序将被拒绝。

#### 15. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 203,644 · +394.0/天 (实测24h)
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ▲ 140 upvotes · 共振×2 · 热度 88.0
- **概述**：惨痛的教训认为，我们在人工智能系统中构建的知识最初会有所帮助，但最终会被通用方法所超越。
- **核心与特点**：
  - 我们表明，这一教训现在已经涉及到代理安全带。
  - 对于较弱的模型，这些预设是一个拐杖；对于前沿模型来说，它们变成了一个笼子。
  - 它在所有 11 种设置中比每个模型（Codex、Claude Code 和 Gemini CLI）的第一方工具的得分平均高出 5.1 分，达到 49%…

#### 2. [EvalOpt: Evolving Evaluators for Open-Ended Tasks with Human Feedback](https://arxiv.org/abs/2612.02431)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · ▲ 63 upvotes · 共振×2 · 热度 77.9
- **概述**：评估开放式产出需要对质量的多个方面进行依赖于任务的判断，这些判断必须在上下文中进行平衡。
- **核心与特点**：
  - 现有的代理指标和基于模型的评估器并不始终符合人类的偏好。
  - 它在各个修订中保持有希望的改进方向，直到诊断支持继续前进或达到拒绝或资源限制……
  - 在 19 个领域中，EvalOpt 实现了 69.6% 的保留决定对准确率，优于最初的种子评估器和最强的 GEPA…

#### 3. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 331,416 · 热度 74.9
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 4. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 1704 likes · 热度 74.4
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 5. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 1593 likes · 热度 73.7
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 6. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 230,685 · 热度 72.8
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 7. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 215,387 · 热度 72.3
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 8. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 203,644 · 热度 72.0
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

#### 9. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 199,508 · 热度 71.9
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。

#### 10. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1327 likes · 热度 71.9
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 11. [github/spec-kit](https://github.com/github/spec-kit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 153,506 · 热度 70.4
- **概述**：帮助您开始使用 SDD 或任何其他流程的工具包！
- **核心与特点**：
  - 与您的编程 Agent一起构建规范、修复错误或评估想法。
  - “指定预设搜索”、“指定工作流程搜索”和“指定捆绑搜索”。
  - 在工作流程中自动执行命令和检查。

#### 12. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1073 likes · 热度 69.8 · 🏭 制造 `30`
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 13. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ★ 137,053 · 热度 69.7
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 14. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 1063 likes · 热度 69.7 · 🏭 制造 `30`
- **概述**：预合并的 GGUF 变体和单独的 LoRA 适配器，用于兼容 Inkling 2 Mini 配重。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 大多数平均值可能来自原始拒绝的无害提示（其中 1-6％）和适配器答案，其中第一个标记…
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。

#### 15. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 132,798 · 热度 69.5
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 3,294 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `track` · ★ 602 · E2_early_breakout
- **概述**：大语言模型(LLM)能否通过编辑权重来调试机器人？
- **核心与特点**：
  - 代码、65 行编辑、16 条实验日志和证据。
  - V2 和真实机器人实验正在进行中。
  - GPT-6 Astra 读取预训练的机器人策略的权重，并通过编辑 65 个Token 嵌入行来修复一类指令故障。

#### 3. [gogoymh/auto-ontology-mcp](https://github.com/gogoymh/auto-ontology-mcp)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ★ 576 · E2_early_breakout
- **概述**：NVIDIA Auto Ontology 的语义层和个人知识库作为 Claude、ChatGPT 和其他 MCP 客户端的 MCP 服务器。
- **核心与特点**：
  - Auto Ontology MCP (\`auto-ontology-mcp\`) 将 NVIDIA Auto Ontology 的语义层带到任何 MCP 客户端，以实现两项工作
  - 它根据 Apache License 2.0 “按原样”提供，不提供任何形式的保证。使用它的风险由您自行承担。

#### 4. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 528 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 5. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 522 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 6. [jackulau/coding.sh](https://github.com/jackulau/coding.sh)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 395 · E2_early_breakout
- **概述**：AI Agent 的开源、本地优先可观察性和评估。
- **核心与特点**：
  - 看看 Claude Code、Codex、Cursor 和其他人做了什么以及花费了多少。
  - coding.sh 记录您的 AI Agent所做的事情：每次提示、模型调用、工具调用、文件更改及其成本。
  - \`coding.sh init --proxy\` 通过记录每个的本地 API 代理路由 Claude Code 和 Codex

#### 7. [FutureMLS-Lab/FlashStates](https://github.com/FutureMLS-Lab/FlashStates)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 383 · E2_early_breakout
- **概述**：为代理 LLM 推理解锁灵活的混合状态管理。
- **核心与特点**：
  - FlashStates 的 vLLM（FutureMLS-Lab/vllm、vLLM v0.33.0）和
  - 官方上的 GLM-5.3-Flash NVFP4、Qwen3.8-Flash-Next FP8 和 Nemotron 3 Super FP8 的 B200 镜像
  - 官方“vllm/vllm-openai:kimi-k31-cu134”映像上的 Kimi-K3.1-Pro 的 GB300 映像，带有 FlashStates 的 vLLM

#### 8. [EZCAM: Data, Benchmark, and Policy for Embodied Photography](https://arxiv.org/abs/2611.40699)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `horizon` · ▲ 8 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：摄影代表了全球最大的消费市场之一。
- **核心与特点**：
  - 然而，捕捉引人注目的照片长期以来一直依赖于人类判断来主动调整 3D 视点和取景，从而产生……
  - (2) 基准测试：49 场景 3DGS 交互式基准测试可在连续路径 3D 碰撞检查和统一步骤下实现自由 6-DoF 捕获…
  - (3) 策略和见解：我们训练 EZCAM-Policy，这是一种具有美学预训练编码器和分数的流匹配扩散变压器。

#### 9. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 128 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 10. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 158 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - Playwright MCP 服务器，用于浏览器自动化，具有 11 个工具（2,440 个模式令牌，或 1,731 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 11. [nhrbuilds/flashbrowse](https://github.com/nhrbuilds/flashbrowse)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 119 · E2_early_breakout
- **概述**：用于 AI Agent 的令牌压缩、AXTree 原生无头浏览器控制器和 MCP 服务器。
- **核心与特点**：
  - 纯 Rust 中的低于 100 毫秒的 CDP 自动化。
  - 用于 LLM 代理的单二进制浏览器控制器和令牌压缩引擎，

#### 12. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1073 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 13. [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ▲ 140 upvotes · 共振×2 · E1_research_paper
- **概述**：惨痛的教训认为，我们在人工智能系统中构建的知识最初会有所帮助，但最终会被通用方法所超越。
- **核心与特点**：
  - 我们表明，这一教训现在已经涉及到代理安全带。
  - 对于较弱的模型，这些预设是一个拐杖；对于前沿模型来说，它们变成了一个笼子。
  - 它在所有 11 种设置中比每个模型（Codex、Claude Code 和 Gemini CLI）的第一方工具的得分平均高出 5.1 分，达到 49%…

#### 14. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 3890 likes · E2_early_breakout
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 15. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1327 likes · E2_early_breakout
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 141 条 · 精选 Top 5）

#### 1. [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442)
- **信号指标**：热度 `88.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：惨痛的教训认为，我们在人工智能系统中构建的知识最初会有所帮助，但最终会被通用方法所超越。
- **核心与特点**：
  - 我们表明，这一教训现在已经涉及到代理安全带。
  - 对于较弱的模型，这些预设是一个拐杖；对于前沿模型来说，它们变成了一个笼子。
  - 它在所有 11 种设置中比每个模型（Codex、Claude Code 和 Gemini CLI）的第一方工具的得分平均高出 5.1 分，达到 49%…

#### 2. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · -3266.0/天 (净下降)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · -1830.0/天 (净下降)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……

#### 4. [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- **信号指标**：热度 `76.0` · 分级 `track` · -1424.0/天 (净下降)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 视觉语言理解：对图像和视频理解的本机支持，从 STEM 图表和文档到小时级视频。
  - Qwen3.8-27B具有以下增强功能

#### 5. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `74.4` · 分级 `track` · -188.0/天 (净下降)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 🤖 AI Agent 与 AI 编程工程（匹配 147 条 · 精选 Top 5）

#### 1. [Freehand: The Bitter Lesson Comes to Agent Harnesses](https://arxiv.org/abs/2612.02442)
- **信号指标**：热度 `88.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：惨痛的教训认为，我们在人工智能系统中构建的知识最初会有所帮助，但最终会被通用方法所超越。
- **核心与特点**：
  - 我们表明，这一教训现在已经涉及到代理安全带。
  - 对于较弱的模型，这些预设是一个拐杖；对于前沿模型来说，它们变成了一个笼子。
  - 它在所有 11 种设置中比每个模型（Codex、Claude Code 和 Gemini CLI）的第一方工具的得分平均高出 5.1 分，达到 49%…

#### 2. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `74.9` · 分级 `track` · +856.0/天 (实测24h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 3. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `track` · +204.0/天 (实测24h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 4. [anthropics/skills](https://github.com/anthropics/skills)
- **信号指标**：热度 `72.0` · 分级 `track` · +394.0/天 (实测24h)
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

#### 5. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `69.8` · 分级 `track` · -66.0/天 (净下降)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 👁️ 工业视觉、多模态与语音（匹配 82 条 · 精选 Top 5）

#### 1. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · -3266.0/天 (净下降)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 2. [black-forest-labs/flux-3-image-klein-comfy](https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy)
- **信号指标**：热度 `76.0` · 分级 `track` · -1121.0/天 (净下降)
- **概述**：用于图像到图像的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to image
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单文件、comfyui、图像生成、图像编辑

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · -1830.0/天 (净下降)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……

#### 4. [facebook/sam-3d-body-dinov3](https://huggingface.co/facebook/sam-3d-body-dinov3)
- **信号指标**：热度 `76.0` · 分级 `track` · -290.0/天 (净下降)
- **概述**：Trending Hugging Face open-weight AI model.
- **核心与特点**：
  - 运行栈 / 框架：sam-3d-body
  - 关键能力标签：sam 3d body, sam 3d, 3d human mesh recovery, human pose estimation

#### 5. [facebook/sam3](https://huggingface.co/facebook/sam3)
- **信号指标**：热度 `76.0` · 分级 `track` · -1100.0/天 (净下降)
- **概述**：Trending Hugging Face open-weight AI model for mask generation.
- **核心与特点**：
  - 核心任务：mask generation
  - 运行栈 / 框架：transformers
  - 关键能力标签：transformers, sam3_video, feature extraction, sam3

#### 📊 机器学习与科学智能（匹配 51 条 · 精选 Top 5）

#### 1. [ggml-org/ggml](https://github.com/ggml-org/ggml)
- **信号指标**：热度 `57.1` · 分级 `track` · +20.0/天 (实测24h)
- **概述**：用于机器学习的张量库。
- **核心与特点**：
  - 跨平台 - x86、ARM、RISC-V、LoongArch、PowerPC、s390x 和 WebAssembly
  - 没有任何依赖的纯 C/C++ 实现
  - 广泛的后端支持 - CPU、GPU、NPU 和浏览器

#### 2. [pytorch/torchtitan](https://github.com/pytorch/torchtitan)
- **信号指标**：热度 `51.3` · 分级 `track` · +13.0/天 (实测24h)
- **概述**：用于训练生成式 AI 模型的 PyTorch 原生平台。
- **核心与特点**：
  - 管道并行：1F1B、Interleaved 1F1B、GPipe 和其他“torch.distributed.pipelined”计划
  - 具有打包、混合和可检查点状态的谷物数据管道
  - 指标：TensorBoard 或 W&amp;B 中的损耗、内存、吞吐量、TFLOP 和 MFU

#### 3. [The TorchTPU Book: A Free Guide to PyTorch on Cloud TPU, With Numbers You Can Check](https://dev.to/gde/the-torchtpu-book-a-free-guide-to-pytorch-on-cloud-tpu-with-numbers-you-can-check-28cj)
- **信号指标**：热度 `44.2` · 分级 `track` · 增速待积累 (unknown)
- **概述**：TorchTPU 书籍是一本免费的在线书籍，供 PyTorch 工程师将真实模型从 CUDA 迁移到云端…。
- **核心与特点**：
  - 标记为 pytorch、tpu、机器学习、googlecloud。
  - TorchTPU 是 Google Cloud TPU 的开源原生 PyTorch 后端，由 Google 与 Meta 的 PyTorch 团队共同构建。
  - 您将 torch.device(&quot;cuda&quot;) 更改为 torch.device(&quot;tpu&quot;) 并将 backend=&quot;nccl&quot; 更改为 backend=&quot;tpu_dist&quot;。

#### 4. [Visual In-Context Reinforcement Learning with General-Purpose Pretrained Regressors](https://arxiv.org/abs/2612.01153)
- **信号指标**：热度 `43.9` · 分级 `track` · 增速待积累 (unknown)
- **概述**：一个简单的上下文强化学习基线用蒙特卡罗返回标记完成的情节，并在其上设置预训练的回归器，而优先上下文管理变体保留了多样性……。
- **核心与特点**：特点：标签 in-context reinforcement learning, Visual In-context Monte Carlo (VIMC) reinforcement learning, Monte Carlo returns, first-in first-out (FIFO) buffer，关联代码仓 fir-lat/vimc。

#### 5. [TorchTPU Performance: Execution Modes, XProf and Pallas Kernels](https://dev.to/gde/torchtpu-performance-execution-modes-xprof-and-pallas-kernels-5995)
- **信号指标**：热度 `42.5` · 分级 `track` · 增速待积累 (unknown)
- **概述**：首先构建 TPU 心理模型（图块、功能图、延迟管道、缓存层、MXU…。
- **核心与特点**：
  - 标记为 pytorch、tpu、机器学习、性能。
  - 系列：由五部分组成的实践系列，供 PyTorch 工程师使用 TorchTPU 将实际工作负载转移到 Cloud TPU v6e (Trillium) 和 v7x (Ironwood) 上。
  - 第 1 部分构建心理模型（执行模式、内存、分析、内核）。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 62 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · -1830.0/天 (净下降)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……

#### 2. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `74.4` · 分级 `track` · -188.0/天 (净下降)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 3. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `69.8` · 分级 `track` · -66.0/天 (净下降)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 4. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `69.7` · 分级 `track` · +109.0/天 (实测24h)
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 5. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **信号指标**：热度 `69.7` · 分级 `track` · -183.0/天 (净下降)
- **概述**：预合并的 GGUF 变体和单独的 LoRA 适配器，用于兼容 Inkling 2 Mini 配重。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 大多数平均值可能来自原始拒绝的无害提示（其中 1-6％）和适配器答案，其中第一个标记…
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。

#### 🗄️ 数据工程、数据库与知识检索（匹配 38 条 · 精选 Top 5）

#### 1. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.3` · 分级 `track` · +878.0/天 (实测24h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 2. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **信号指标**：热度 `71.9` · 分级 `track` · +190.0/天 (实测24h)
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。

#### 3. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.6` · 分级 `track` · +449.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 4. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.5` · 分级 `track` · +75.0/天 (实测24h)
- **概述**：预索引代码知识图，代码更改自动同步，适用于 Claude Code、Codex、Gemini、Cursor、OpenCode、AntiGravity、Kiro、CoPilot 和 Hermes Agent。
- **核心与特点**：
  - 更少的令牌、更少的工具调用、100% 本地化
  - 运行“代码图升级”
  - 存储 — 所有内容都通过 FTS5 全文搜索存储到本地 SQLite 数据库 (\`.codegraph/codegraph.db\`) 中。

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +31.0/天 (实测24h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 114 条 · 精选 Top 5）

#### 1. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `track` · +204.0/天 (实测24h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 2. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.5` · 分级 `track` · +274.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 3. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.2` · 分级 `track` · +200.0/天 (实测24h)
- **概述**：AI Agent 工具包：统一LLM API、代理循环、TUI、编程 AgentCLI。
- **核心与特点**：
  - Pi 是一个最小的、可扩展的Agent 工具，您可以自己制作。
  - Gondolin 扩展：将“pi”和提供者身份验证保留在主机上，同时将内置工具和“!”命令路由到本地 Linux 微虚拟机。
  - 普通 Docker：在本地容器中运行整个“pi”进程以进行简单隔离。

#### 4. [rtk-ai/rtk](https://github.com/rtk-ai/rtk)
- **信号指标**：热度 `67.1` · 分级 `track` · +146.0/天 (实测24h)
- **概述**：CLI 代理可将常见开发命令的 LLM 令牌消耗减少 60-90%。
- **核心与特点**：
  - 单个 Rust 二进制文件，零依赖
  - AI 编程 Agent 的成本降低引擎。
  - 将大文件读取交给您选择的更便宜的型号。该文件永远不会进入您的 Agent上下文（Claude Code，以及您的 API 密钥）。

#### 5. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.6` · 分级 `track` · +449.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 57 条 · 精选 Top 5）

#### 1. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：制造相关 `30` · 热度 `69.8` · 分级 `track` · -66.0/天 (净下降)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 2. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `69.7` · 分级 `track` · -183.0/天 (净下降)
- **概述**：预合并的 GGUF 变体和单独的 LoRA 适配器，用于兼容 Inkling 2 Mini 配重。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 大多数平均值可能来自原始拒绝的无害提示（其中 1-6％）和适配器答案，其中第一个标记…
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。

#### 3. [ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `61.3` · 分级 `track` · -84.0/天 (净下降)
- **概述**：This repository provides GGUF quantizations of Inkling-2-Mini at four sizes: IQ2_S (2.75 bits per weight), Q2_K_XL (3.00), IQ3_XXS (3.25) and IQ3_S (3.50).
- **核心与特点**：
  - 因此，量化嵌入将使下载量减少约 0.7 GB，并且不释放 VRAM。
  - \`token_embd.weight\`（201,024 x 2304 权重，0.93 GB）在每个构建中存储在 BF16 中，即它在已发布检查点中的精度。
  - 原因是 llama.cpp 保存它的地方

#### 4. [llamaindex/OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1)
- **信号指标**：制造相关 `30` · 热度 `60.7` · 分级 `track` · -116.0/天 (净下降)
- **概述**：OCRia-nano-1 是一个 810 万参数的模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 准确度：ParseBench-2 上为 59.2，领先于 CPU 解析器 Indra (55.1) 和
  - 速度：16 个 vCPU 上每秒 27.8 页，一个内核上每页 426 毫秒，是 LiteParse 与 Tesseract 的两倍。
  - 默认情况下，OCR 页面以 250 DPI 渲染（“--dpi”会更改它）。

#### 5. [orcarouter/Inkling-2-Mini-abliterated-GGUF](https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `60.1` · 分级 `track` · -103.0/天 (净下降)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, inkling

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 54 | 13443 | 54 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 9379 | 35 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 55 | 15250 | 55 rising repos |
| `github_trending` | `github` | `ok` | 130 | 27914 | 130 repos across 10 pages |
| `hackernews` | `hackernews` | `error` | 0 | 25618 | front_page: ReadTimeout: The read operation timed out; recent: deadline exceeded |
| `huggingface_models` | `huggingface` | `ok` | 40 | 994 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1327 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 967 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 21 | 1092 | 21 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 25026 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
