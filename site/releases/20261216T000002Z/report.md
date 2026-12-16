# TechPulse Radar 技术情报日报 (2026-12-16)

- **Run ID**: `20261216T000002Z`
- **基准时间 (UTC)**: `2026-12-16T00:00:02.202316+00:00`
- **发布状态**: `ok` — 核心源可用 6/7，公开实体 652 条
- **有效公开信号**: 652 条（制造/物理AI ≥30 分: 6 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 312 条 · LLM增强 0 条 · 中文翻译 498 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-16 技术情报雷达：覆盖 652 条公开技术信号**

- 增长最快 Top1：stablyai/orca（+3097.0/天 (实测24h)）
- 高关注 Top1：Qwen/Qwen4-35B-A3B（热度 76.0）
- 最新发布 Top1：ggml-org/llama.cpp 发布 b13358（发布 12-15 23:24 UTC）
- 未来前沿 Top1：SteelmanLabs/Dexter-1-0.8B（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 6 项，重点关注：Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment、How TARSBOT Is Moving Embodied AI From Demonstrations to Factory Floors、Release Anomalib Library v2.9.0。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [ggml-org/llama.cpp 发布 b13358](https://github.com/ggml-org/llama.cpp/releases/tag/b13358)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `watch` · 频道匹配 100 · 发布 12-15 23:24 UTC
- **概述**：mtmd：在注意排列之前将 F32 K/V 转换为 F16 (#34737) mtmd：在注意排列之前将 F32 K/V 转换为 F16 辅助者：Codex mtmd：始终在排列之前转换…。
- **核心与特点**：特点：关联代码仓 ggml-org/llama.cpp。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

#### 2. [pydantic/pydantic-ai 发布 CLAI2 bleeding](https://github.com/pydantic/pydantic-ai/releases/tag/clai2-bleeding)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 75 · 发布 12-15 23:23 UTC
- **概述**：Sdists 在 CLAI 前沿尝鲜(bleeding)发布通道上从 main for /update 重建。
- **核心与特点**：
  - 不是发布。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 3. [ggml-org/llama.cpp 发布 b13357](https://github.com/ggml-org/llama.cpp/releases/tag/b13357)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `watch` · 频道匹配 100 · 发布 12-15 23:06 UTC
- **概述**：cuda：保持每个专家的 MUL_MAT_ID 磁贴连续 (#34805) 签署人：ynankani ynankani@nvidia.com 网站：证明：macOS/iOS：macOS Apple Silicon (arm64) macOS Apple…。
- **核心与特点**：特点：关联代码仓 ggml-org/llama.cpp。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

#### 4. [How Churchill Downs prepared Paddock PRO for Derby scale on Amazon Bedrock](https://aws.amazon.com/blogs/machine-learning/how-churchill-downs-prepared-paddock-pro-for-derby-scale-on-amazon-bedrock)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 38 · 发布 12-15 20:43 UTC
- **概述**：本文由来自 AWS 的 Ryan Kiel 和来自 Churchill Downs 公司 TwinSpires 的 Harold Reed 共同撰写。
- **核心与特点**：
  - Churchill Downs 为 Derby 规模准备了 Paddock PRO，这是其基于 Amazon Bedrock 构建的代理 AI 助手。
  - 肯塔基德比赛日是该公司在线投注网站 TwinSpires 一年中最繁忙的下午。
  - 在 TwinSpires.com 上，Paddock PRO 回答有关马匹、骑师和赛道条件的问题。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [Introducing support for new effects with Amazon Bedrock Guardrails in Amazon Bedrock AgentCore Policy authoring](https://aws.amazon.com/blogs/machine-learning/introducing-support-for-new-effects-with-amazon-bedrock-guardrails-in-amazon-bedrock-agentcore-policy-authoring)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 90 · 发布 12-15 19:38 UTC
- **概述**：AI Agent 在完成任务时与工具、其他模型和用户交换信息。
- **核心与特点**：
  - 但是，工具响应和模型生成的回复可能包含与设计者指定的策略相悖的内容…
  - 我们扩展了 Amazon Bedrock AgentCore 中的策略创作，以帮助团队以自然语言表达这些控件并将其翻译为…
  - 策略创作已经支持工具输入限制、时间约束和语义内容检查。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 6. [Monitor, compare, and improve models with generative AI online model monitoring in SageMaker AI optimizer](https://aws.amazon.com/blogs/machine-learning/monitor-compare-and-improve-models-with-generative-ai-online-model-monitoring-in-sagemaker-ai-optimizer)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 98 · 发布 12-15 19:22 UTC
- **概述**：生成式人工智能助手在投入生产的那天就可能会开始给出更糟糕的答案，而你的操作仪表板可能不会显示出来。
- **核心与特点**：
  - 由于检索步骤丢失了部分上下文，因此发明了重新进货费用或停止回答运输问题的支持助理……
  - 您需要回答的问题是：每个答案都足够好吗？
  - Amazon SageMaker AI 中的生成式 AI 在线模型监控回答了有关实时流量的问题。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 7. [Beyond TOPS: What Actually Runs on an NPU? – OpenCV Live! 236](https://opencv.org/beyond-tops-what-actually-runs-on-an-npu-opencv-live-236)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 83 · 发布 12-15 18:15 UTC
- **概述**：在 Patreon 上观看 在 YouTube 上观看 在 Apple 播客上观看 在 LinkedIn 上观看 在 Zoom 上观看 在 Twitch 上观看 NPU 上实际运行的是什么？
- **核心与特点**：
  - 我们的嘉宾 Anton Maltsev 通过计算机视觉和机器人技术的实践测试展示了芯片架构、编译器支持和 CPU 如何…
  - 以及现代人工智能如何塑造它以及我们下一步的发展方向。
  - 加入我们的直播并留下来，我们将向一位幸运观众赠送免费的 OpenCV 大学课程。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 8. [NVIDIA Kumo-Labs Tabular Language Prediction Model Brings Tabular In-Context Learning to LLMs](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-15 18:00 UTC
- **概述**：NVIDIA 关于 Hugging Face 的博客文章。
- **核心与特点**：
  - NVIDIA Kumo-Labs 表格语言预测 (TLP) 是一种多模态大型语言模型，它使用 NVIDIA Kumo Tabular（表格基础）…
  - 它接受一个表格以及描述其列、内容和预测任务的文本。
  - 它将这些描述与 LLM 预训练期间学到的知识相结合，以指导预测。
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 9. [What’s New for Game Developers: DirectX Shader Model 6.10 and RTX Mega Geometry](https://developer.nvidia.com/blog/whats-new-for-game-developers-directx-shader-model-6-10-and-rtx-mega-geometry)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · 频道匹配 38 · 发布 12-15 18:00 UTC
- **概述**：本综述涵盖了针对神经渲染和详细环境的游戏开发人员的三项更新。
- **核心与特点**：
  - Microsoft 的 DirectX Agility SDK 1.621 使…
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 10. [Dynamic Weird Machine Programming](https://openai.com/index/dynamic-weird-machine-programming)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-15 18:00 UTC
- **概述**：OpenAI 使用 GPT-6 Cyber 和动态怪异机器编程来评估 NGINX HTTP/2 漏洞。
- **核心与特点**：
  - 有些缺陷可能比以前想象的更容易被利用。
  - 使用推理模型驱动实时堆损坏漏洞利用。
  - 作者：Dave Aitel，OpenAI 技术人员
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 11. [When answering isn’t enough: Moving from Q&amp;A to chat agents in AWS Quick](https://aws.amazon.com/blogs/machine-learning/when-answering-isnt-enough-moving-from-qa-to-chat-agents-in-aws-quick)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程` · `watch` · 频道匹配 38 · 发布 12-15 16:39 UTC
- **概述**：大多数将人工智能添加到产品中的团队都是从同一个地方开始的：连接到知识库的问答框。
- **核心与特点**：
  - 它回答：“我们的退款政策是什么？”从一组文档中，有一段时间感觉就像魔术一样。
  - 然后问题就变得更难了。 “好的，那就处理我的退款吧。” “其实，已经发货了吗？”而盒子只是不断地引用政策。
  - 回答问题和实际采取行动之间的差距是 AWS Quick 聊天代理存在的全部原因。
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 12. [Harness engineering in practice: moving Deep Insight from development to production](https://aws.amazon.com/blogs/machine-learning/harness-engineering-in-practice-moving-deep-insight-from-development-to-production)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 100 · 发布 12-15 16:34 UTC
- **概述**：生产AI Agent需要一个执行环境来管理资源、保留状态并限制对数据和工具的访问。
- **核心与特点**：
  - 设计该环境是线束工程的一部分。
  - 这个由三部分组成的系列使用 Deep Insight（一种多 Agent系统，可将上传的 CSV 数据和分析问题转换为 DOCX 报告）来探索…
  - 第 2 部分介绍了在长时间会话中工作的代理的上下文工程。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 13. [Build human-in-the-loop multi-agent workflows with Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/build-human-in-the-loop-multi-agent-workflows-with-amazon-bedrock-agentcore)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 60 · 发布 12-15 16:32 UTC
- **概述**：亚马逊在全球数百家法人实体的数百家银行管理着数千个银行账户。
- **核心与特点**：
  - 过去，开设银行账户需要花费数周时间，其中大部分时间都花在了 Amazon Bedrock AgentCore 上的代理现在承担的手动工作上。
  - 每个帐户都会经历开设、修改、签名变更、定期了解您的客户 (KYC) 刷新和关闭。
  - 银行和监管机构不断改变其表格、文件和合规规则，因此每个要求因银行和国家/地区而异。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 14. [What’s on the agenda in Barcelona? The KubeCon + CloudNativeCon Europe 2027 schedule is live](https://cncf.io/blog/2026/12/15/whats-on-the-agenda-in-barcelona-the-kubecon-cloudnativecon-europe-2027-schedule-is-live)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `watch` · 频道匹配 53 · 发布 12-15 16:27 UTC
- **概述**：当AI Agent成为平台团队需要管理的另一个工作负载时会发生什么？
- **核心与特点**：
  - 我们如何平衡不断增长的计算需求与基础设施成本的现实？
  - 随着我们的系统变得越来越自主，我们如何保持信任和控制？
  - 当我们迈入 2027 年时，这些是影响云原生社区对话的一些问题。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 15. [NVIDIA Nemotron 3.5 Decision Brings Fast, Accurate Decisions to AI Agents](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 机器学习与科学智能` · `watch` · 频道匹配 100 · 发布 12-15 16:00 UTC
- **概述**：AI Agent采取的每一步都会伴随着小的判断。
- **核心与特点**：
  - 这一步应该使用哪个工具？
  - 这个动作运行安全吗？
  - 这段检索到的内容实际上是……
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 185,964 · +3097.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 106,675 · +2575.0/天 (实测24h)
- **概述**：开源AI视频编辑器。
- **核心与特点**：
  - 编辑您自己的素材，或者使用 Claude Code、Codex 或免费的 Studio 应用程序创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 3. [rokartur/rscode](https://github.com/rokartur/rscode)
- **标签 / 分级 / 依据**：`全网趋势` · `horizon` · ★ 10,811 · +2411.0/天 (实测24h)
- **概述**：Visual Studio Code，用 Rust 重建。
- **核心与特点**：
  - 扩展 API：扩展程序对编辑器进行的调用 · 57 个已验证，2 个有空白，31 个遗漏
  - \`workbench/contrib/webview\` · 7 个间隙 · #595、#444、#414、#402、#366、#14
  - \`编辑器/浏览器\` · 5 个间隙 · #526, #477, #455, #421, #420
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；Apache-2.0 协议友好。

#### 4. [twobirdsfly/Hentai-Park](https://github.com/twobirdsfly/Hentai-Park)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 17,270 · +2372.0/天 (实测24h)
- **概述**：跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源。
- **核心与特点**：
  - 支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 \| Cross-platform adult content client for images
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 5. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 28,291 · +2160.0/天 (实测24h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 可选的无头服务器（\`sculta-server\`）：单独的选择加入 HTTP/1.1 工作箱（，紧凑的静态二进制文件，\`
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；GPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 6. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 21,350 · +1569.0/天 (实测24h)
- **概述**：现代 Windows 任务管理器 · A modern task manager for Windows, built with Rust and GPUI Kit.
- **核心与特点**：
  - 快速、现代、信息丰富的 Windows 任务管理器
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭（ 使用说明 ）
  - 交给 AI 客户端：单击交给 AI 配置卡片中的复制指令，发送给可执行命令或编辑文件的 AI 客户端（例如编程助手），由其写入自身的 MCP 配置。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 7. [horizon-rust/horizon](https://github.com/horizon-rust/horizon)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 13,952 · +1091.0/天 (实测24h)
- **概述**：Minecraft 26.3，用 Rust 从头开始重写。
- **核心与特点**：
  - 超越普通：地形可达 1,024 个区块、HDR、控制器支持、图形预设和动态灯光。
  - 专用服务器：高性能、低内存占用和近乎即时启动的服务器软件。请参阅服务器基准测试。
  - Windows、macOS 或 Linux：x64 或 ARM64 上的 Windows、macOS 12 或更高版本、x86-64 上的 Linux。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 8. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 213,916 · +1001.5/天 (实测48h)
- **概述**：让你的AI Agent像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - 马尾辫5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 9. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理 / 端侧大模型与本地推理` · `track` · ♥ 2828 likes · 聚合衍生×3 · +892.0/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。_
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；已聚合 3 个量化衍生变体，优先验证主干权重即可。

#### 10. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 20,510 · +872.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开源权重模型
  - 免费、私有、开源：无 Token 成本，没有任何东西离开您的机器，Apache 2.0
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

#### 11. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 数据工程、数据库与知识检索` · `track` · ★ 41,156 · +858.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 12. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 64,230 · +735.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 13. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 273,003 · +723.0/天 (实测24h)
- **概述**：爱马仕代理\|爱马仕桌面。
- **核心与特点**：
  - 300 多个模型 — 使用 \`/model\` 选择其中任何一个
  - API 密钥 — 列入白名单的机密（Telegram、OpenRouter、OpenAI、Anthropic、ElevenLabs），仅适用于 \`--migrate-secrets\`
  - 但如果您不想为模型、网络搜索、图像生成、TTS 和云浏览器收集五个单独的 API 密钥，Nous Portal…
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 14. [cursor/plugins](https://github.com/cursor/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 25,299 · +651.0/天 (实测48h)
- **概述**：光标插件规范和官方插件。
- **核心与特点**：
  - 它不会编辑或删除任何内容，也不会触及任何其他插件、工作流程或文件。
  - 新文件夹仅包含“.cursor-plugin/plugin.json”、“mcp.json”、“README.md”、“CHANGELOG.md”、“LICENSE”和“assets/”中的图像。
  - 该插件没有技能、规则、钩子、命令或代理，每个 MCP 服务器都是一个固定的 URL，而不是本地命令。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 15. [tt-a1i/archify](https://github.com/tt-a1i/archify)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 110,946 · +618.0/天 (实测24h)
- **概述**：将任何想法、计划或代码库转化为交互式图表或一页答案。
- **核心与特点**：
  - 10 种图表类型、架构诊断、故事视频和 PR 演练。
  - Claude代码、法典、光标等的特工技能。
  - 将您想要理解、计划或分享的任何内容转变为交互式视觉效果。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 9922 likes · 聚合衍生×16 · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理 / 端侧大模型与本地推理` · `track` · ♥ 2828 likes · 聚合衍生×3 · 热度 76.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。_
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；已聚合 3 个量化衍生变体，优先验证主干权重即可。

#### 3. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 396,257 · 热度 75.9
- **概述**：真正做事的人工智能。
- **核心与特点**：
  - 任何平台·龙虾之路
  - OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack…
  - 网关是会话、工具、事件和通道连接的本地控制平面。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 4. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 348,252 · 热度 75.2
- **概述**：真正工程师的技能。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 软件工程基础知识比以往任何时候都更加重要。
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 338,497 · 热度 75.0
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地结帐安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 6. [Go Contributions in the LLM Era](https://lobste.rs/s/3dxee8)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · Lobsters 110 pts · 热度 74.6
- **概述**：LLM 对 Go 做出贡献的期望和政策。
- **核心与特点**：
  - 2026 年初的某个时候，公开的生成式人工智能系统生成工作代码的能力变得更加强大。
  - 今年以来，这些系统不断得到显着改进。
  - 如今，具有推理功能和复杂Agent 工具的大型语言模型 (LLM) 可以在…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 7. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 273,003 · 热度 73.8
- **概述**：爱马仕代理\|爱马仕桌面。
- **核心与特点**：
  - 300 多个模型 — 使用 \`/model\` 选择其中任何一个
  - API 密钥 — 列入白名单的机密（Telegram、OpenRouter、OpenAI、Anthropic、ElevenLabs），仅适用于 \`--migrate-secrets\`
  - 但如果您不想为模型、网络搜索、图像生成、TTS 和云浏览器收集五个单独的 API 密钥，Nous Portal…
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 8. [Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 1581 likes · 聚合衍生×1 · 热度 73.7
- **概述**：Nanbeige4.3-3B是一个基于Nanbeige4.2-3B构建的紧凑代理模型，具有仅具有3B非嵌入参数的Looped Transformer架构。
- **核心与特点**：
  - 快速、强大的非思考模式：禁用思考（\`enable_thinking=False\`）以实现低延迟交互，仍然优于……
  - 强大的跨评测框架(Harness)泛化能力：在所有评估的评测基准框架(Harness)组合中排名第一（涵盖 CodeBuddy Code、DeepSeek…
  - 3B 跨规模性能：在所有 41 个基准测试中，性能优于每个 ≤4B 基准，涵盖编码、工具使用、专业办公室工作……
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 1 个量化衍生变体，优先验证主干权重即可。

#### 9. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 213,916 · 热度 72.3
- **概述**：让你的AI Agent像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - 马尾辫5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 10. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 202,122 · 热度 72.0
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 11. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 185,964 · 热度 71.5
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 12. [MNT Research: AI Policy](https://lobste.rs/s/jtfdpl)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 90 pts · 热度 71.5
- **概述**：MNT计算机是由人类为人类制造的，体现了一种DIY精神。
- **核心与特点**：
  - MNT 改革最初被认为是榨取主义大型科技公司压制个人计算自由的一个出口……
  - 我们看到同样的模式在当前的 GenAI 浪潮中重复出现。
  - 我们不会屈服于对自己的恐惧
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 13. [Let&#x27;s Code Like It&#x27;s 1995](https://lobste.rs/s/emrmni)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 90 pts · 热度 71.5
- **概述**：HTML 中不良做法的集合，复制自真实网站。
- **核心与特点**：
  - 作者：凯特·博林 发表于 2026 年 12 月 11 日
  - 今天是 1995 年 11 月 24 日，星期五。
  - 你 18 岁了，你正在上大学，你期待着今晚的《X 档案》，并且你已经放弃尝试谈论你的新大学的大部分内容……
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 14. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `track` · ★ 148,189 · 热度 70.2
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent创业投资分析
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 15. [garrytan/gstack](https://github.com/garrytan/gstack)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 144,208 · 热度 70.0
- **概述**：您可以信赖的船舶代理编写的代码。
- **核心与特点**：
  - 审查、QA、破坏性命令警卫和带有自己证据的 PR，用于 Claude Code 和其他编程 Agent。
  - \`/gstack-ship\` 审查小组发现了 78.9% 的植入错误，而在 Claude Opus 5.5（2026 年 11 月 23 日）上简单阅读时发现了 42.2%。
  - 守卫捕获了 98.1% 的破坏性命令（2026 年 11 月 21 日）。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `horizon` · ♥ 487 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 16,921 · E2_early_breakout
- **概述**：用 Rust 一点一点重写你的应用程序，每一步都与原始版本进行检查。
- **核心与特点**：
  - 适用于 TypeScript、JavaScript、Python、Go、Ruby、Java、C、PHP、C#、Kotlin、PowerShell 和 Swift。
  - 根据它所替换的程序检查 Rust 端口。
  - CPU 和中值响应时间是 Ruby 的一半，服务器响应时间中值下降了 48%；
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

#### 3. [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 7,634 · E2_early_breakout
- **概述**：给 Fast Anything 感觉慢的命令。
- **核心与特点**：
  - CLI、MCP 服务器和编程 Agent插件。
  - 代理指南涵盖了 15 个 MCP 工具和四项技能。
  - 使用“Set”替换重复搜索将数字枚举工作负载的运行时间减少了 41.4%。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 4. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 28,291 · E2_early_breakout
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 可选的无头服务器（\`sculta-server\`）：单独的选择加入 HTTP/1.1 工作箱（，紧凑的静态二进制文件，\`
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；GPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 5. [google/anneal](https://github.com/google/anneal)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `horizon` · ★ 4,640 · E2_early_breakout
- **概述**：Lean 4 中 Rust 程序的形式化验证。
- **核心与特点**：
  - Anneal 是 Rust 的形式验证者。
  - 现有语义权威中的基础语义：而不是判断
  - 程序类型检查，则内存安全。\[^1\] 不安全则不然
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护；Apache-2.0 协议友好。

#### 6. [clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,966 · E2_early_breakout
- **概述**：开源、人工智能原生屏幕录像机。
- **核心与特点**：
  - 录制您的屏幕并讲话； Claude Code、Codex 和 Cursor 等AI Agent 可以获取文字记录、关键时刻和屏幕截图。
  - 当您停止时 · 观众无需帐户即可观看
  - 随处记录。 macOS、Windows、Linux（X11 上的桌面应用程序、
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 7. [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,475 · E2_early_breakout
- **概述**：基于 vLLM 构建的性能设计生产 LLM 推理引擎和适用于 AWS Trainium 的 NKI 内核堆栈。
- **核心与特点**：
  - 基准套件和标准 — 可重复的 1 小时 AgentX \`C1–C32\` P90 方法和历史运行。
  - Trainium 设置指南 — AWS Neuron SDK 先决条件、DLAMI 环境和实例配置。
  - Amazon Ergo 服务指南 — 分词器设置、权重分片缓存、并行性标志和准确性结果。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；Apache-2.0 协议友好。

#### 8. [qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `horizon` · ★ 3,423 · E2_early_breakout
- **概述**：KuroCat — 免费开源 3D/2D 桌面打字猫宠物和 AI 伴侣（Bongo Cat 替代品、Rust/Tauri、Win/Mac/Linux/Android）。
- **核心与特点**：
  - 首发两大官方技能： 猫猫咖啡厅（\`KCS-CAT-CAFE\`）（3D 透明吧台挂机手冲、5 款交互手画拉花、3 杯现点现喝）与 今日打字战绩（\`KCS-DAILY-STATS\`）（24h 效率曲线、下班打卡提醒与 1080×1440 专属猫咪战绩图）。
  - 100% 开源 · 纯本地零外网沙箱：全部技能源码公开、安装强制 SHA-256 校验、运行期锁定 \`connect-src &#x27;none&#x27;\` 零网络请求； 输密码自动暂停计数，绝不记录或上传任何按键内容。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效；MIT 协议友好。

#### 9. [sol1560/Captae](https://github.com/sol1560/Captae)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `horizon` · ★ 2,468 · E2_early_breakout
- **概述**：适用于 macOS、Windows 和 Linux 的本地媒体下载器和库，带有浏览器扩展和用于 AI 助手的 MCP 服务器。
- **核心与特点**：
  - Claude Code：在终端里运行页面上那一行，形如 \`claude mcp add captae -- /Applications/Captae.app/Contents/MacOS/captae mcp --stdio\`。
  - 其他支持 MCP 的 AI 助手：MCP 命令是 \` /Contents/MacOS/captae mcp --stdio\`（Windows 是安装目录里的 \`captae.exe\`，Linux 是 \`/usr/lib/Captae/captae\`；
  - 数据在 \`~/.local/share/captae\`，下载默认存到「视频 › Captae」（XDG 的视频目录）。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效；AGPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 10. [QwinkleTee/fastsh](https://github.com/QwinkleTee/fastsh)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ★ 2,345 · E2_early_breakout
- **概述**：独立 Rust.exe 中的快速本机 Windows 10/11 命令运行程序、智能 Web 蒸馏器和 MCP 服务器。
- **核心与特点**：
  - 在 Windows 上以 Linux 速度运行 AI 编程 Agent — 在一个独立的“.exe”中。
  - 无管道的 \`fastsh run &quot;fetch &quot;\` 返回与 MCP \`run\` 相同的紧凑结构图（传递 \`--max-chars 0\` 以获得完整的降价，或者…
  - \`docs/AGENT_SETUP.md\` — 手动 MCP 配置、插入规则、\`--root\` 栅栏以及所有环境变量
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

#### 11. [EL4CTEO/rust-blender-mcp](https://github.com/EL4CTEO/rust-blender-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ★ 1,516 · E2_early_breakout
- **概述**：工具调用速度提高 30 倍。
- **核心与特点**：
  - 默认安全：Python 在受保护的策略下运行，或者使用“--exec off”根本不运行。
  - 21 种类型化工具，用于建模、材质、UV、烘焙、动画、渲染和导出，因此模型很少需要编写 Python。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 12. [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ★ 1,184 · E2_early_breakout
- **概述**：在别人之前找到漏洞。
- **核心与特点**：
  - 您的代码和 AI Agent 的安全审查者：110 条规则 · 9 种语言 · 15 种锁定文件格式 · MCP 服务器、Claude Code 插件和 GitHub…
  - OWASP：前 10 名、LLM 申请前 10 名、MASVS 以及
  - gitleaks (MIT) 用于展示提供商代币的形成方式。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

#### 13. [Zyphra/ZAYA1.5-8B-Diffusion](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `horizon` · ♥ 234 likes · E2_early_breakout
- **概述**：ZAYA1.5-8B-Diffusion 是一种自推测扩散语言模型，总参数为 8.8B，活动参数为 1.3B。
- **核心与特点**：
  - 接受过代理工作培训 · SWE-bench 上 61.1% 已验证
  - 在 16 个编码中，代理和推理评估的平均率为 49.5%，与 Nemotron 3.5 Lightning 持平，大小不到三分之一。
  - vLLM 从第 0 天开始在 NVIDIA Blackwell、H200 和 DGX Spark 以及 AMD Instinct MI355X 上支持它。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 14. [IonAlfaro/loors](https://github.com/IonAlfaro/loors)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 238 · E2_early_breakout
- **概述**：适用于AI Agent 和可重复工作流程的本地优先平台。
- **核心与特点**：
  - 桌面工作室、CLI 和自托管 Web 面板 (Tauri + Rust + llama.cpp)。
  - 开始工作。打开代理模式 (\`Ctrl+1\`) 以处理项目，或打开 Workflow Studio (\`Ctrl+2\`) 并按 + 创建工作流。
  - API：打开“设置”→“提供商”，选择一个提供商，粘贴您的密钥或服务器 URL，然后加载其模型。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 15. [pingolito8/wan2-2-fp8da-aoti-preview-2c-finishingdoggystyle](https://huggingface.co/spaces/pingolito8/wan2-2-fp8da-aoti-preview-2c-finishingdoggystyle)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ♥ 55 likes · E2_early_breakout
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行框架 / SDK：gradio
  - 关键能力标签：gradio, mcp server
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 174 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +216.0/天 (实测24h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `track` · +892.0/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。_
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；已聚合 3 个量化衍生变体，优先验证主干权重即可。

#### 3. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +328.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 4. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +142.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 5. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +96.0/天 (实测24h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 🤖 AI Agent 与 AI 编程工程（匹配 161 条 · 精选 Top 5）

#### 1. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · +10.0/天 (实测24h)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行框架 / SDK：gradio
  - 关键能力标签：gradio, mcp server
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **信号指标**：热度 `75.9` · 分级 `track` · +68.0/天 (实测48h)
- **概述**：真正做事的人工智能。
- **核心与特点**：
  - 任何平台·龙虾之路
  - OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack…
  - 网关是会话、工具、事件和通道连接的本地控制平面。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 3. [mattpocock/skills](https://github.com/mattpocock/skills)
- **信号指标**：热度 `75.2` · 分级 `track` · +953 stars/24h (GH Trending)
- **概述**：真正工程师的技能。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 软件工程基础知识比以往任何时候都更加重要。
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 4. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `75.0` · 分级 `track` · +588 stars/24h (GH Trending)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地结帐安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `74.6` · 分级 `track` · +95.0/天 (实测24h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化/边缘部署衍生模型，适配本地与端侧低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 👁️ 工业视觉、多模态与语音（匹配 100 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +216.0/天 (实测24h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `track` · +892.0/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。_
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；已聚合 3 个量化衍生变体，优先验证主干权重即可。

#### 3. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +328.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 4. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +190.0/天 (实测24h)
- **概述**：Hugging Face 热门开源权重模型，主打图生视频生成能力。
- **核心与特点**：
  - 运行框架 / SDK：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 5. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +142.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 📊 机器学习与科学智能（匹配 62 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `track` · +73.0/天 (实测24h)
- **概述**：Hugging Face 热门开源权重模型，主打文本生成与指令推理能力。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 2. [Track Action Model: Repurposing a 3D Point Tracker as a Generalizable Manipulation Policy](https://arxiv.org/abs/2612.22942)
- **信号指标**：热度 `65.4` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：我们提出了跟踪动作模型 (TAM)，它将预先训练的视频扩散 3D 点跟踪器重新调整为操纵策略。
- **核心与特点**：
  - 根据单个 RGB-D 观察和指令，TAM 预测锚定到初始场景的密集 3D 场景运动，其动作头读取…
  - TAM 仅接受合成数据训练，可将零样本转移到具有遮挡、干扰物和倾倒的现实世界任务中，表现优于……
  - 通过十次演示，它可以学习新任务并适应所有基线都失败的布局。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；获 2 个独立平台共振背书。

#### 3. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `62.5` · 分级 `track` · +55.0/天 (实测24h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数 Transformer，它在 50,000 个开放权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 4. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `61.9` · 分级 `track` · +73.0/天 (实测24h)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 5. [Thanks for Failing: Better Test-Time Search from Wrong Attempts](https://arxiv.org/abs/2612.21487)
- **信号指标**：热度 `60.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：测试时间缩放（TTS）方法是大语言模型(LLM)评估和培训后流程的核心。
- **核心与特点**：
  - 它们不仅提高了推理时间的准确性，而且还支持拒绝采样和搜索或验证者引导的轨迹生成……
  - 最近的工作发现，独立采样通常优于顺序采样，但我们观察到这两个基元具有竞争性……
  - 在六个数学、编码和指令跟踪基准测试以及从 4B 到 235B 参数的八个模型中，FLEx 改进了solve@8…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 93 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +216.0/天 (实测24h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `track` · +892.0/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。_
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；已聚合 3 个量化衍生变体，优先验证主干权重即可。

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +142.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 4. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +96.0/天 (实测24h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 5. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +86.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 🗄️ 数据工程、数据库与知识检索（匹配 32 条 · 精选 Top 5）

#### 1. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **信号指标**：热度 `72.0` · 分级 `track` · +251.2/天 (实测144h)
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 2. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `66.6` · 分级 `track` · +43.0/天 (实测24h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 的页面渲染来查找表格，
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 3. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +27.0/天 (实测24h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 4. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.6` · 分级 `track` · +858.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **信号指标**：热度 `59.6` · 分级 `track` · -9.3/天 (净下降)
- **概述**：每秒解析 GB 字节的 JSON。
- **核心与特点**：
  - 由 Facebook/Meta Velox、Node.js 运行时、ClickHouse、WatermelonDB、Apache Doris、Milvus、StarRocks 使用
  - 快速：比常用的生产级 JSON 解析器快 4 倍以上。
  - API包含自动生成的API文档。
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 120 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.5` · 分级 `track` · +3097.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **信号指标**：热度 `70.2` · 分级 `track` · +93.0/天 (实测24h)
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent创业投资分析
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 3. [openai/codex](https://github.com/openai/codex)
- **信号指标**：热度 `69.8` · 分级 `track` · +176.0/天 (实测24h)
- **概述**：在您的终端中运行的轻量级编程 Agent。
- **核心与特点**：
  - 如果您希望在代码编辑器（VS Code、Cursor、Windsurf）中使用 Codex，请在 IDE 中安装。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 4. [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio)
- **信号指标**：热度 `69.3` · 分级 `track` · +826 stars/24h (GH Trending)
- **概述**：VoiceStudio 是开源、完全本地化的 ElevenLabs 替代品。
- **核心与特点**：
  - 646 种语言的语音克隆、语音设计、视频配音、听写、转录和有声读物创作。
  - 听写和转录 - 浮动听写小部件和本地转录
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 5. [paperclipai/paperclip](https://github.com/paperclipai/paperclip)
- **信号指标**：热度 `69.0` · 分级 `track` · +258.0/天 (实测24h)
- **概述**：每个人都用它来管理工作中的AI Agent 的开源应用程序。
- **核心与特点**：
  - 注册回形针云候补名单 →
  - 连接 GitHub、Notion 和 Railway 等服务或您自己的 MCP 服务器。
  - 按计划运行重复性工作或通过 API 或 Webhook 触发它。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 18 条 · 精选 Top 5）

#### 1. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **信号指标**：制造相关 `8` · 热度 `61.9` · 分级 `horizon` · +145.0/天 (实测24h)
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [How TARSBOT Is Moving Embodied AI From Demonstrations to Factory Floors](https://spectrum.ieee.org/tarsbot-embodied-ai-factory-robots)
- **信号指标**：制造相关 `68` · 热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：在过去的几年里，具身人工智能经常通过引人注目的演示来讨论：人形机器人在舞台上表演，灵巧的手操纵物体，或者……。
- **核心与特点**：
  - 然而，更重要的转变正在其他地方进行：在真实的生产线上。
  - TARSBOT 认为，仅仅通过将大型语言模型 (LLM) 附加到机器人上，实体智能不会成熟。
  - 工业部署需要一种不同类型的基础模型——一种针对物理世界而不仅仅是信息世界进行训练的模型。
- **工程评估**：建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证。

#### 3. [From Models to Moments: What Developers Built During ExecuTorch Hackathon](https://pytorch.org/blog/from-models-to-moments-what-developers-built-during-executorch-hackathon)
- **信号指标**：制造相关 `16` · 热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：当你将开源人工智能、强大的边缘硬件和一屋子积极主动的开发人员放在一起 48 小时时，会发生什么？
- **核心与特点**：
  - 在 Founder’s Inc. 举办的 ExecuTorch 黑客马拉松上
  - 在旧金山，答案包括人工智能诈骗法官、临床移动测量工具、离线智能家居控制器以及……
  - ExecuTorch 黑客马拉松于 10 月 17 日至 18 日举行，围绕一个共同目标：帮助开发人员构建高效运行的 AI 体验……
- **工程评估**：建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证。

#### 4. [Release Anomalib Library v2.9.0](https://github.com/open-edge-platform/anomalib/releases/tag/lib%2Fv2.9.0)
- **信号指标**：制造相关 `60` · 热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：删除了 deps：删除 Python 3.10 支持；现在支持的最低 Python 版本是 3.11，由 @ivanzati 在 #3943 更改版本：将 v2.9.0 功能分支提升到主分支…。
- **核心与特点**：
  - 如果您之前将回调作为第一个位置参数传递，则显式传递callbacks=。
  - deps：通过 @oep-renovate\[bot\] 在 #3982 中刷新锁定的 Pillow 依赖项以确保安全 deps：通过 @oep-renovate\[bot\] 在…中刷新库锁定文件
- **工程评估**：建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证。

#### 5. [Ash drives a real robot arm from an 8 GB Jetson, with skills learned in simulation](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm)
- **信号指标**：制造相关 `15` · 热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：多元宇宙计算关于Hugging Face部的博客文章。
- **核心与特点**：
  - 在我们的第一篇文章中，我们说过 Ash 是为边缘而设计的。
  - 它正在驱动 Jetson Orin Nano Super (8 GB) 上的真实手臂，执行它在模拟中学到的任务。
  - 我们针对 SO-101（一款低成本开源机器人手臂）对 Ash-Droid 进行了微调。
- **工程评估**：建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 56 | 12794 | 56 papers (5 cats) |
| `devto` | `devto` | `partial` | 34 | 3188 | python: HTTP 429 |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 50 | 9909 | 50 rising repos |
| `github_trending` | `github` | `ok` | 114 | 10971 | 114 repos across 10 pages |
| `hackernews` | `hackernews` | `error` | 0 | 35918 | front_page: ReadTimeout: The read operation timed out; recent: FetchTimeoutError: Source deadline exceeded for https://hn.algolia.com/api/v1/search_by_date |
| `huggingface_models` | `huggingface` | `ok` | 80 | 911 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1291 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 870 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 23 | 927 | 23 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `partial` | 227 | 9463 | The Robot Report: HTTP 403 |
| `v2ex_hot` | `v2ex` | `ok` | 1 | 819 | 1 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
