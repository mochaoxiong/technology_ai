# TechPulse Radar 技术情报日报 (2026-12-07)

- **Run ID**: `20261207T000002Z`
- **基准时间 (UTC)**: `2026-12-07T00:00:02.760831+00:00`
- **发布状态**: `ok` — 核心源可用 6/7，公开实体 584 条
- **有效公开信号**: 584 条（制造/物理AI ≥30 分: 38 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 30 条 · LLM增强 0 条 · 中文翻译 128 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-07 技术情报雷达：覆盖 584 条公开技术信号**

- 增长最快 Top1：stablyai/orca（+1905.0/天 (实测24h)）
- 高关注 Top1：Qwen/Qwen4-35B-A3B（热度 76.0）
- 最新发布 Top1：The Last Human Release of SQLite（发布 12-06 21:35 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 38 项，重点关注：opensetlabs/openset-llm、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [The Last Human Release of SQLite](https://lobste.rs/s/cljmxt)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · Lobsters 47 pts · 发布 12-06 21:35 UTC
- **概述**：SQLite 在数十亿台设备上运行，其创建者 Richard Hipp 承诺将支持它到 2050 年。
- **核心与特点**：
  - 然后，人工智能生成的错误报告开始涌入。
  - 现在全天都会收到错误报告。
  - 他说，这些书不断地出现，而且当一个六十多岁的男人坐在北卡罗来纳州夏洛特市一一阅读它们时，它们就不断地出现。

#### 2. [AWS re:Invent 2026: AI Agents, Infrastructure and Databases Among the Highlights](https://infoq.com/news/2026/12/aws-reinvent-2026-highlights)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `watch` · 频道匹配 53 · 发布 12-06 20:07 UTC
- **概述**：2026 年版 AWS re:Invent 于 11 月 30 日至 12 月 4 日在拉斯维加斯举行。
- **核心与特点**：
  - 人工智能在公告中占据显着位置，AWS 推出了新的基础模型，预览了构建和……的服务。
  - 雷纳托·洛西奥

#### 3. [Datadog Open-Sources PG Proxy to Unify PostgreSQL Pooling and Routing](https://infoq.com/news/2026/12/datadog-pg-proxy)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / 数据工程、数据库与知识检索` · `watch` · 频道匹配 45 · 发布 12-06 18:10 UTC
- **概述**：Datadog 有开源的 PG Proxy、PostgreSQL 代理和 Go 中的事务级连接池。
- **核心与特点**：
  - 该工具使平台团队能够在一个统一的解决方案中管理连接池、路由和目标，而不是依赖……
  - PG Proxy 在数千台 PostgreSQL 主机和数百个逻辑集群前面运行。
  - 作者：罗伯特·克扎钦斯基

#### 4. [Turning BIRD configuration language into NixOS modules through lexer and parser specifications](https://lobste.rs/s/qlrrtq)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · Lobsters 5 pts · 发布 12-06 14:27 UTC
- **概述**：早在 2025 年，我就使用 NixOS 机器作为边界路由器进行了一次演讲（使用 NixOS:: NixCon 2025:: pretalx 进行互联网规模路由），并且在 NixCon 26 上，还有一些其他使用 NixOS 的尝试……。
- **核心与特点**：
  - 由于我非常频繁地使用 BIRD，但是手动输入我需要的选项非常麻烦（在使用 Nix 作为模板引擎的意义上）。
  - 我曾经这样做过，文件太大了，我什至不想看它
  - 周末我在想，因为 BIRD（可能是其他路由守护进程、Web 服务器等）使用解析器/词法分析器 gen 以编程方式……

#### 5. [Embedded Rust from Scratch](https://lobste.rs/s/m5f4ly)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 36 pts · 发布 12-06 06:52 UTC
- **概述**：我最近得到了一个小型微控制器，我认为这将是一个很好的机会，可以更深入地学习基于 ARM 的微控制器的基础知识，以及如何为它们编写 Rust 代码。
- **核心与特点**：
  - 在这篇文章中，我将介绍如何在不依赖任何第三方解决方案的情况下为微控制器创建 Rust 应用程序。
  - 我会尽量不假设读者有任何微控制器或 Rust 的先验知识，所以我希望您能够继续阅读，即使您是……
  - 这篇文章中的所有代码都可以在此开源仓库中找到，并且许多代码块包含指向特定版本的直接链接…

#### 6. [Datasette Agent - an AI assistant for analyzing data in SQLite (Datasette Advent Day 5)](https://simonwillison.net/2026/Dec/5/datasette-agent)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / 基础大模型与推理` · `watch` · 频道匹配 45 · 发布 12-05 23:57 UTC
- **概述**：Datasette Agent - 用于在 SQLite 中分析数据的 AI 助手（Datasette Advent Day 5）Datasette Agent 的视频介绍，Datasette 的 AI 助手可以帮助…。
- **核心与特点**：
  - 该演示还展示了 Datasette Agent 与 Datasette Charts 的集成，包括要求代理向图表添加注释以解释…
  - 我使用 agent.datasette.io 预览实例录制了视频，您可以使用 GitHub 登录该实例（身份验证纯粹是为了…
  - 我还更新了 datasette.io 主页以显示降临日历：标签：sqlite、youtube、ai、datasette、generative-ai、llms…

#### 7. [datasette-llm 0.2a0](https://simonwillison.net/2026/Dec/5/datasette-llm)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 83 · 发布 12-05 23:12 UTC
- **概述**：版本：datasette-llm 0.2a0 安装 Datasette Agent 始终会引入 datasette-llm 依赖项，该依赖项本身也会引入 LLM。
- **核心与特点**：
  - datasette-llm 现在向 Datasette 添加了一个 datasette llm 子命令，这使得所有标准 LLM 命令都可用。
  - 这意味着您可以像这样配置 API 密钥： datasette llm keys set openai # Paste key here 以前您需要使用 LLM…
  - 标签： llm、数据集、生成人工智能、数据集代理、人工智能、llms

#### 8. [NixOS deployment tool Colmena 0.6.0 released](https://lobste.rs/s/z7o2fl)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · Lobsters 19 pts · 发布 12-05 21:54 UTC
- **概述**：您最好的 NixOS 部署工具已更新！
- **核心与特点**：
  - 此版本主要包含错误修复并删除旧代码路径。
  - 我们计划在 0.6.x 上停留一段时间，并且我们预计所有即将发生的变化都将完全落后于……
  - 在接下来的几个月中，我们计划审核所有未解决的问题和 PR。

#### 9. [2026-12-06: Are you caching things nobody will read?](https://dev.to/susheem-k/2026-12-06-are-you-caching-things-nobody-will-read-3f46)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · ♥ 11 reactions · 发布 12-05 19:58 UTC
- **概述**：我的笔记来自“不要破坏缓存：对长期代理任务的即时缓存的评估”。
- **核心与特点**：
  - 标记为人工智能、代理、机器学习、大语言模型(LLM)。
  - 本文首先观察到代理在不断增长的上下文中进行许多 API 调用，并且提供程序的价值提示……
  - 它比较了 OpenAI、Anthropic 和 Google 在网络研究代理上决定缓存内容的方法。

#### 10. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 517 likes · 发布 12-05 18:27 UTC · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 11. [Quoting Joint statement from OpenAI and Anthropic](https://simonwillison.net/2026/Dec/5/joint-statement-from-openai-and-anthropic)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-05 18:13 UTC
- **概述**：近几个月来，在测试未发布的模型时，OpenAI 和 Anthropic 的研究人员分别发现了一些保护互联网的密码学的弱点。
- **核心与特点**：
  - 弱点在于基础数学并且一直存在。
  - 这些发现不会影响 NIST 的后量子标准，也不会对公众构成直接威胁。
  - \[…\]我们强烈支持政府加快向后量子密码学迈进的呼吁——新标准依赖于不同的数学……

#### 12. [How to choose the right perception for mobile robots](https://therobotreport.com/how-to-choose-the-right-perception-for-mobile-robots)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-05 16:01 UTC
- **概述**：Orbbec 的工程副总裁分享了 3D 激光雷达、深度摄像头或组合可以为移动机器人提供最大实用价值的地方。
- **核心与特点**：
  - 3D激光雷达可以为大型仓库提供更大的范围。 \|资料来源：奥比克
  - 移动机器人感知是一个系统设计决策。
  - 穿过开放通道的仓库车辆需要与接近充电座或定位夹具的机器人不同的信息。

#### 13. [I Wanted to Build Something Using AI... So I Made a Ninja Game That Learns From You](https://dev.to/necoz/i-wanted-to-build-something-using-ai-so-i-made-a-ninja-game-that-learns-from-you-2dpn)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 77 reactions · 发布 12-05 12:22 UTC
- **概述**：哟开发者！！
- **核心与特点**：
  - 所以，几天前，我正在考虑使用人工智能来构建一些东西。

#### 14. [What happens to MongoDB writes when the primary dies](https://dev.to/alexgeorgiev17/what-happens-to-mongodb-writes-when-the-primary-dies-4c9g)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · ♥ 10 reactions · 发布 12-05 11:00 UTC
- **概述**：我使用 SIGKILL 在写入过程中终止了 MongoDB 主节点，并在三个试验中测量到大约 10.4 秒的写入中断，同时要求同一个主节点优雅地退出，没有产生任何失败的结果…。
- **核心与特点**：
  - 标记为 mongodb、数据库、devops、性能。
  - 优雅的下坡战胜了严重的碰撞
  - 我预计杀死 MongoDB 主节点会导致写入中出现短暂间隙，而副本集会自行整理。

#### 15. [Day 100: An Alarm With No Subscriber and App Gateway Built in Seconds](https://dev.to/ndcodes/day-100-an-alarm-with-no-subscriber-and-app-gateway-built-in-seconds-4g6i)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ♥ 33 reactions · 发布 12-05 10:00 UTC
- **概述**：DevOps 第 100 天，Azure 第 50 天。
- **核心与特点**：
  - 最后的，以及两半，说的是相反的事情……
  - 标记为 devops、terraform、azure、aws。
  - 读者争论测试差距与通过检查

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 160,139 · +1905.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 53,773 · +1801.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 3. [thesysdev/openui](https://github.com/thesysdev/openui)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 19,258 · +1065.0/天 (实测24h)
- **概述**：OpenUI 是一个全栈、与框架无关的生成式 UI 框架，围绕紧凑的流优先语言构建。
- **核心与特点**：
  - 令牌效率 - 与同等 JSON 相比，令牌数量最多减少 67%（请参阅基准）。
  - OpenUI Lang - 一种用于生成结构化 UI 的紧凑语言，专为流输出而设计。
  - 内置组件库 - 图表、表单、表格、布局等，可供使用或扩展。

#### 4. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 135,764 · +996.0/天 (实测24h)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 5. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 10,594 · +778.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开放模型
  - 免费、私有、开源：无代币成本，没有任何东西离开您的机器，Apache 2.0

#### 6. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 5826 likes · +644.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 7. [Infisical/infisical](https://github.com/Infisical/infisical)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 32,568 · +611.0/天 (实测24h)
- **概述**：Infisical 是用于保护秘密、证书、访问和 AI Agent 的开源平台。
- **核心与特点**：
  - Infisical Agent：将秘密注入应用程序，无需修改任何代码逻辑。
  - 将加密密钥保存在 Infisical 中并通过 API 使用它们，这样您的应用程序就永远不会持有密钥。
  - 网关：从 Infisical 安全地访问专用网络资源，而无需打开到您环境的入站连接。

#### 8. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 333,893 · +576.0/天 (实测24h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 9. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2488 likes · +554.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 10. [Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 77,794 · +545.0/天 (实测24h)
- **概述**：从您的终端、应用程序、IDE 或手机，现在从浏览器免费使用 Claude Code、Codex、Antigravity、VSCode、Pi 和 OpenCode（以及其他 6 个工具）（1.3B+ 免费代币）…。
- **核心与特点**：
  - 独立的开源项目。
  - 61 个受支持的提供商，包括免费、付费、订阅和本地提供商。
  - 使用 RTK 和 Headroom 可将令牌使用率降低高达 90%。

#### 11. [andrewyng/openworker](https://github.com/andrewyng/openworker)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 21,343 · +543.0/天 (实测24h)
- **概述**：适用于日常工作的桌面应用程序。
- **核心与特点**：
  - 选择型号。打开设置 → 模型和密钥并连接提供商或本地模型。
  - 在 Mac 上，通过 macOS 内置的沙箱，无需安装任何内容即可获得相同的保护；在 Windows 上，通过隐藏的本地…
  - 选择您的工作文件夹。授予会话访问包含一些文本或 Markdown 注释的文件夹的权限。

#### 12. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 159,921 · +504.0/天 (实测24h)
- **概述**：一种人工智能技能，为跨多个平台构建专业的 UI/UX 提供设计智能。
- **核心与特点**：
  - 跨平台支持：支持 22 个主要框架（React、Vue、Tailwind、iOS、Android 等）的特定于堆栈的指南。
  - 基本文本必须重排，不得在窄宽度、浏览器缩放、文本处进行剪裁
  - 快速交互可能会取消动画，但最终的语义状态、焦点和

#### 13. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1068 likes · +369.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 14. [kandinskylab/Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 1141 likes · +357.0/天 (实测24h)
- **概述**：用于原始分辨率增强 (×1) 和 ×2/×4 的漫射器捆绑包。
- **核心与特点**：
  - 25% 重叠，每次调用一个图块。
  - ComfyUI 设置指南中的示例工作流程。
  - BF16 变压器包括预先计算的零文本调节

#### 15. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 709 likes · +315.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 5826 likes · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 2489 likes · 热度 76.0
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 3. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2488 likes · 热度 76.0
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 4. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 2109 likes · 热度 76.0
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 5. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 395,743 · 热度 75.9
- **概述**：真正做事的人工智能。
- **核心与特点**：
  - 任何平台·龙虾之路
  - OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack…
  - 网关是会话、工具、事件和通道连接的本地控制平面。

#### 6. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 333,893 · 热度 74.9
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 7. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 217,586 · 热度 72.4
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 8. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1325 likes · 热度 71.9 · 🏭 制造 `30`
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 9. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 118 reactions · 热度 71.8
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 10. [What to do when users create multiple accounts to abuse your AI](https://azelianouski.dev/post/users-multiple-accounts-ai)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 111 reactions · 热度 70.8
- **概述**：有人创建了六个 Google 帐户来继续免费玩我的人工智能游戏。
- **核心与特点**：
  - 抓住它们让我深入了解浏览器在不询问的情况下告诉任何网站关于你的信息。
  - 10 月底，有人创建了 6 个 Google 帐户：reqaccv1、reqaccv2、一直到 reqaccv6。
  - 当第一个达到我 5 美元的每日限额时，他们打开了一个私人窗口并登录了下一个。

#### 11. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 160,139 · 热度 70.6
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 12. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 159,921 · 热度 70.6
- **概述**：一种人工智能技能，为跨多个平台构建专业的 UI/UX 提供设计智能。
- **核心与特点**：
  - 跨平台支持：支持 22 个主要框架（React、Vue、Tailwind、iOS、Android 等）的特定于堆栈的指南。
  - 基本文本必须重排，不得在窄宽度、浏览器缩放、文本处进行剪裁
  - 快速交互可能会取消动画，但最终的语义状态、焦点和

#### 13. [kandinskylab/Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 1141 likes · 热度 70.4
- **概述**：用于原始分辨率增强 (×1) 和 ×2/×4 的漫射器捆绑包。
- **核心与特点**：
  - 25% 重叠，每次调用一个图块。
  - ComfyUI 设置指南中的示例工作流程。
  - BF16 变压器包括预先计算的零文本调节

#### 14. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ★ 137,938 · 热度 69.7
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 15. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1068 likes · 热度 69.7 · 🏭 制造 `30`
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 4,357 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `track` · ★ 694 · E2_early_breakout
- **概述**：大语言模型(LLM)能否通过编辑权重来调试机器人？
- **核心与特点**：
  - 代码、65 行编辑、16 条实验日志和证据。
  - V2 和真实机器人实验正在进行中。
  - GPT-6 Astra 读取预训练的机器人策略的权重，并通过编辑 65 个Token 嵌入行来修复一类指令故障。

#### 3. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 540 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 4. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 537 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 5. [jackulau/coding.sh](https://github.com/jackulau/coding.sh)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 423 · E2_early_breakout
- **概述**：AI Agent 的开源、本地优先可观察性和评估。
- **核心与特点**：
  - 看看 Claude Code、Codex、Cursor 和其他人做了什么以及花费了多少。
  - coding.sh 记录您的 AI Agent所做的事情：每次提示、模型调用、工具调用、文件更改及其成本。
  - \`coding.sh init --proxy\` 通过记录每个的本地 API 代理路由 Claude Code 和 Codex

#### 6. [FutureMLS-Lab/FlashStates](https://github.com/FutureMLS-Lab/FlashStates)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 422 · E2_early_breakout
- **概述**：为代理 LLM 推理解锁灵活的混合状态管理。
- **核心与特点**：
  - FlashStates 的 vLLM（FutureMLS-Lab/vllm、vLLM v0.33.0）和
  - 官方上的 GLM-5.3-Flash NVFP4、Qwen3.8-Flash-Next FP8 和 Nemotron 3 Super FP8 的 B200 镜像
  - 官方“vllm/vllm-openai:kimi-k31-cu134”映像上的 Kimi-K3.1-Pro 的 GB300 映像，带有 FlashStates 的 vLLM

#### 7. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 226 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 8. [yanstd888/9routerx](https://github.com/yanstd888/9routerx)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 309 · E2_early_breakout
- **概述**：9RouterX (9R Next Go Generation)。
- **核心与特点**：
  - 单二进制 Go AI 路由器、LLM 网关和 20-40% 的令牌节省器。
  - 跨 394 个提供商、28 个 OAuth 和 248 个免费模型（24 个无密钥）路由 Claude Code、Cursor 和 Codex — OpenAI、Claude、Gemini、DeepSeek、Groq、Ollama…
  - 原子自我更新：更新交换单个二进制文件（“9routerx update”或容器映像拉取），而无需重建本地包树。

#### 9. [hugging-apps/inkling-2-mini-3d-coder](https://huggingface.co/spaces/hugging-apps/inkling-2-mini-3d-coder)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 51 likes · E2_early_breakout
- **概述**：描述 3D 场景和 ccore/Inkling-2-Mini-3D-Coder — LoRA。
- **核心与特点**：
  - Thinkingmachines/Inkling-2-Mini 的微调 — 写了一个
  - 在 llama.cpp 上运行 Q8_0 GGUF（为 Blackwell ZeroGPU 切片构建的 llama-cpp-python 0.3.38 CUDA 轮，来自
  - ehzawad/Inkling-2-Mini-GGUF-Chat)，带有模型卡

#### 10. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 159 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - 用于浏览器自动化的 Playwright MCP 服务器，具有 11 个工具（2,443 个模式令牌，或 1,714 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 11. [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 159 · E2_early_breakout
- **概述**：AWS 上用于汽车索赔裁决的全栈多 Agent AI。
- **核心与特点**：
  - Bedrock、Strands 代理、QLoRA、RAG、MCP、AgentCore 内存、护栏、人类循环。
  - 当汽车损坏时，保险公司的索赔理算员（检查索赔的人）决定支付什么。

#### 12. [Aryan95614/anvil-rt](https://github.com/Aryan95614/anvil-rt)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `horizon` · ★ 156 · E2_early_breakout · 🏭 制造 `61`
- **概述**：Anvil-1：在 8GB Jetson Orin Nano、GeForce RTX 或 Mac 上，&lt;4.8GB 的物理智能 3.3B Pi0.5 VLA 策略的 Rust + CUDA / cuda-oxy 运行时间为 323.4ms。
- **核心与特点**：
  - LIBERO（普通）：\`96.0%\` vs \`97.5%\` Dev · \`95.5%\` vs \`95.5%\` 密封（\`191/200\` 平局，\`p = 1.000\`）
  - LIBERO-Plus（视觉/姿势/语言转变）：\`88.0%\` vs \`86.9%\` Dev · \`83.5%\` vs \`86.5%\` 密封

#### 13. [nhrbuilds/flashbrowse](https://github.com/nhrbuilds/flashbrowse)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 121 · E2_early_breakout
- **概述**：用于 AI Agent 的令牌压缩、AXTree 原生无头浏览器控制器和 MCP 服务器。
- **核心与特点**：
  - 纯 Rust 中的低于 100 毫秒的 CDP 自动化。
  - 用于 LLM 代理的单二进制浏览器控制器和令牌压缩引擎，

#### 14. [Lost on Campus: Evaluating Embodied Spatial Reasoning of Vision-Language Models in the Wild](https://arxiv.org/abs/2611.33145)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 机器学习与科学智能` · `horizon` · ▲ 4 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：一项新的基准评估了使用 3D 高斯泼溅重建的现实户外 3D 环境中的体现空间推理，揭示了当前的视觉语言模型难以处理细粒度的空间……。
- **核心与特点**：特点：标签 Vision-Language Models (VLMs), Embodied Spatial Reasoning (ESR), 3D Gaussian Splatting, reasoning-action evaluation framework，关联代码仓 dyfcalid/lost-on-campus。

#### 15. [AI-Hypercomputer/tpu-codesign](https://github.com/AI-Hypercomputer/tpu-codesign)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 基础大模型与推理 / 端侧大模型与本地推理` · `horizon` · ★ 115 · E2_early_breakout
- **概述**：基于硬件的模型架构设计原则、MoE 协同设计模式、低精度数值以及用于在 Google Cloud TPU 上进行训练和服务的并行性指南。
- **核心与特点**：
  - Google 从头开始设计 TPU，以提高机器学习效率和总体拥有成本 (TCO) 的性能、交易……
  - 单页指南：\`docs/guide.md\`
  - 这本生活指南提供了实用的、基于硬件的架构设计原则、专家混合 (MoE) 协同设计模式……

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 143 条 · 精选 Top 5）

#### 1. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +554.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +644.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +297.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +127.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 5. [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- **信号指标**：热度 `76.0` · 分级 `track` · +46.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 视觉语言理解：对图像和视频理解的本机支持，从 STEM 图表和文档到小时级视频。
  - Qwen3.8-27B具有以下增强功能

#### 🤖 AI Agent 与 AI 编程工程（匹配 125 条 · 精选 Top 5）

#### 1. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · +7.0/天 (实测24h)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行栈 / 框架：gradio
  - 关键能力标签：gradio, mcp server

#### 2. [r3gm/wan2-2-fp8da-aoti-preview](https://huggingface.co/spaces/r3gm/wan2-2-fp8da-aoti-preview)
- **信号指标**：热度 `76.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：流行的拥抱面部互动 AI Space 应用程序。
- **核心与特点**：
  - 运行栈 / 框架：gradio
  - 关键能力标签：gradio, mcp server

#### 3. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **信号指标**：热度 `75.9` · 分级 `track` · +103 stars/24h (GH Trending)
- **概述**：真正做事的人工智能。
- **核心与特点**：
  - 任何平台·龙虾之路
  - OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack…
  - 网关是会话、工具、事件和通道连接的本地控制平面。

#### 4. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `74.9` · 分级 `track` · +576.0/天 (实测24h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 5. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `71.9` · 分级 `track` · +31.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 👁️ 工业视觉、多模态与语音（匹配 79 条 · 精选 Top 5）

#### 1. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +554.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +644.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +297.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +131.0/天 (实测24h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 5. [black-forest-labs/flux-3-image-klein-comfy](https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy)
- **信号指标**：热度 `76.0` · 分级 `track` · +57.0/天 (实测24h)
- **概述**：用于图像到图像的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to image
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单文件、comfyui、图像生成、图像编辑

#### 📊 机器学习与科学智能（匹配 55 条 · 精选 Top 5）

#### 1. [PramaLLC/BEN3](https://huggingface.co/PramaLLC/BEN3)
- **信号指标**：热度 `56.9` · 分级 `track` · +32.0/天 (实测72h)
- **概述**：BEN3（背景擦除网络）是我们的下一代图像和视频背景去除模型，由BackgroundErase / Prama LLC开发。
- **核心与特点**：
  - API：将完整的 BEN3 模型集成到您的应用程序和生产工作流程中。请参阅 API 文档。
  - 完整的 BEN3 管道引入了第二阶段融合网络，该网络联合处理输入图像和多个分割假设以…
  - 默认推理尺寸：1024×1024

#### 2. [LiteCa: Memory-Efficient Feature Caching for Diffusion Acceleration](https://arxiv.org/abs/2612.06318)
- **信号指标**：热度 `52.6` · 分级 `deep_eval` · 零净增长 (实测24h)
- **概述**：特征缓存通过跨时间步重用中间特征来加速扩散变压器（DiT）。
- **核心与特点**：
  - 然而，存储模块级功能及其历史状态会带来大量的高速缓存内存开销。
  - 为了解决这个问题，我们提出了LiteCa，一种免训练、即插即用、内存高效的特征缓存框架。
  - 我们进一步引入测试时校正来提高发电质量，而不改变原来的预测方法。

#### 3. [CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning](https://arxiv.org/abs/2611.40817)
- **信号指标**：热度 `50.4` · 分级 `track` · +2.0/天 (实测24h)
- **概述**：前沿大语言模型(LLM)越来越多地通过编写和执行代码来解决复杂的任务，这就提出了如何在同一介质中表示视觉输入的问题。
- **核心与特点**：
  - 受 DINO 的启发，我们的方法使用观察到渲染的一致性作为 2D 和 3D 图像和视频的一般学习原则。
  - 统一的工具执行和渲染 SVG、HTML、Three.js、Blender 和动画程序，在执行的同时返回视觉渲染…
  - 在 6 个图像到代码和视频到代码基准测试中，CodingDINO 可以与 Opus 5.5 和 GPT-6 Astra 等前沿大语言模型(LLM)相媲美，在 10 个基准测试中排名第一。

#### 4. [DamRsn/NeuralNote](https://github.com/DamRsn/NeuralNote)
- **信号指标**：热度 `48.3` · 分级 `track` · +26 stars/24h (GH Trending)
- **概述**：使用深度学习将音频转录为 MIDI 的音频插件。
- **核心与特点**：
  - 开源项目 · 主力语言 C++

#### 5. [The TorchTPU Book: A Free Guide to PyTorch on Cloud TPU, With Numbers You Can Check](https://dev.to/gde/the-torchtpu-book-a-free-guide-to-pytorch-on-cloud-tpu-with-numbers-you-can-check-28cj)
- **信号指标**：热度 `47.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：The TorchTPU Book is a free online book for PyTorch engineers who move real models from CUDA to Cloud...
- **核心与特点**：特点：标签 pytorch, tpu, machinelearning, googlecloud。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 64 条 · 精选 Top 5）

#### 1. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +297.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 2. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +24.0/天 (实测24h)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 3. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `71.9` · 分级 `track` · +31.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 4. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `69.7` · 分级 `track` · +369.0/天 (实测24h)
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 5. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `69.7` · 分级 `track` · +313.0/天 (实测24h)
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 🗄️ 数据工程、数据库与知识检索（匹配 29 条 · 精选 Top 5）

#### 1. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.4` · 分级 `track` · +349.0/天 (实测24h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 2. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.7` · 分级 `track` · +45.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 3. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：热度 `65.2` · 分级 `track` · +121.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 4. [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **信号指标**：热度 `63.0` · 分级 `track` · +31.0/天 (实测24h)
- **概述**：DuckDB是一个高性能分析数据库系统。
- **核心与特点**：
  - DuckDB 直接从本地磁盘或远程读取和写入各种文件格式，包括 CSV、Parquet、JSON 和 Excel…
  - 要测试性能，您可以运行“BUILD_BENCHMARK=1 BUILD_TPCH=1 make”，然后通过…从根目录执行多个标准基准测试。
  - 基准测试的详细信息请参阅我们的基准测试指南。

#### 5. [The Last Human Release of SQLite](https://lobste.rs/s/cljmxt)
- **信号指标**：热度 `61.4` · 分级 `track` · 增速待积累 (unknown)
- **概述**：SQLite 在数十亿台设备上运行，其创建者 Richard Hipp 承诺将支持它到 2050 年。
- **核心与特点**：
  - 然后，人工智能生成的错误报告开始涌入。
  - 现在全天都会收到错误报告。
  - 他说，这些书不断地出现，而且当一个六十多岁的男人坐在北卡罗来纳州夏洛特市一一阅读它们时，它们就不断地出现。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 113 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.6` · 分级 `track` · +1905.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.5` · 分级 `track` · +195.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 3. [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute)
- **信号指标**：热度 `67.4` · 分级 `track` · +221 stars/24h (GH Trending)
- **概述**：每月约 11.7B 个免费代币。
- **核心与特点**：
  - 412 个提供商，其中 59 个可免费访问。
  - 278 个免费模型 · 一个兼容 OpenAI 的端点
  - 智能路由、配额感知回退、缓存、令牌压缩、加密密钥。

#### 4. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.7` · 分级 `track` · +45.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 5. [Alishahryar1/free-claude-code](https://github.com/Alishahryar1/free-claude-code)
- **信号指标**：热度 `66.3` · 分级 `track` · +545.0/天 (实测24h)
- **概述**：从您的终端、应用程序、IDE 或手机，现在从浏览器免费使用 Claude Code、Codex、Antigravity、VSCode、Pi 和 OpenCode（以及其他 6 个工具）（1.3B+ 免费代币）…。
- **核心与特点**：
  - 独立的开源项目。
  - 61 个受支持的提供商，包括免费、付费、订阅和本地提供商。
  - 使用 RTK 和 Headroom 可将令牌使用率降低高达 90%。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 58 条 · 精选 Top 5）

#### 1. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：制造相关 `30` · 热度 `71.9` · 分级 `track` · +31.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `69.7` · 分级 `track` · +369.0/天 (实测24h)
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 3. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `65.6` · 分级 `track` · +315.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 4. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：制造相关 `30` · 热度 `65.2` · 分级 `track` · +121.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 5. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `62.5` · 分级 `track` · 增速待积累 (unknown)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 54 | 13486 | 54 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 7326 | 35 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 56 | 9522 | 56 rising repos |
| `github_trending` | `github` | `ok` | 93 | 20929 | 93 repos across 10 pages |
| `hackernews` | `hackernews` | `error` | 0 | 25649 | front_page: ReadTimeout: The read operation timed out; recent: deadline exceeded |
| `huggingface_models` | `huggingface` | `ok` | 40 | 948 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1370 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 924 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 22 | 985 | 22 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 24600 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
