# TechPulse Radar 技术情报日报 (2026-12-04)

- **Run ID**: `20261204T000003Z`
- **基准时间 (UTC)**: `2026-12-04T00:00:03.086424+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 643 条
- **有效公开信号**: 643 条（制造/物理AI ≥30 分: 32 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 53 条 · LLM增强 0 条 · 中文翻译 130 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-04 技术情报雷达：覆盖 643 条公开技术信号**

- 增长最快 Top1：firecrawl/firecrawl（+847.0/天 (实测24h)）
- 高关注 Top1：Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding（热度 76.9）
- 最新发布 Top1：U.S. Air Force to test Agility’s Digit humanoid in aircraft inspections（发布 12-03 22:58 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 32 项，重点关注：opensetlabs/openset-llm、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [U.S. Air Force to test Agility’s Digit humanoid in aircraft inspections](https://therobotreport.com/u-s-air-force-to-test-agilitys-digit-humanoid-in-aircraft-inspections)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-03 22:58 UTC
- **概述**：Agility 的数字人形机器人将处理详细的实践工作，以补充 Asylon Robotics 的现有平台。
- **核心与特点**：
  - Agility 表示，其 Digit 5 类人机器人最多可举起 50 磅的物体。 \|资料来源：敏捷机器人公司
  - Agility Robotics 今天宣布了自上市以来的首次新测试部署。
  - Asylon Robotics 将把 Agility 的 Digit 人形机器人带入支持飞机检查的新国防应用中。

#### 2. [Redmond WA Police secretly implemented AI mass surveillance](https://news.ycombinator.com/item?id=50752383)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 205 pts · 发布 12-03 20:58 UTC
- **概述**：秘密实施AXON FUSUS 实时监控中心。
- **核心与特点**：
  - 雷德蒙德华盛顿警方在没有适当通知公众的情况下秘密实施了人工智能（AI）大规模监视……
  - 雷德蒙德警方目前拥有超过 115 个摄像头连接到 AXON FUSUS 24/7 AI 监控平台。
  - 它使用来自升级后的交通摄像机的实时高分辨率视频源。

#### 3. [Unmodified 748B DeepSeek-v4.1-Flash on one RTX 4090](https://news.ycombinator.com/item?id=50751970)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 131 pts · 发布 12-03 20:30 UTC
- **概述**：完整的 7480 亿参数模型以其发布精度，由 Axel 引擎在一台具有单个 24 GB RTX 4090 和一个 CPU 插槽的机器上提供服务。
- **核心与特点**：
  - 我们拍摄了跑步过程并公布了收据。
  - 官方发布的内存为 510.3 GB，因此主机内存是此结果的重要组成部分。
  - Axel 引擎使用 468.1 GiB 驻留主机 RAM，同时以其释放精度提供原始 FP8 + MXFP4 权重。

#### 4. [e-con Systems launches the Darsi Ultra edge AI compute platform](https://therobotreport.com/e-con-systems-launches-the-darsi-ultra-edge-ai-compute-platform)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 61 · 发布 12-03 20:12 UTC · 🏭 制造 `54`
- **概述**：Darsi Ultra 满足实时 AI 视觉应用更高的 AI 计算和多摄像头处理要求。
- **核心与特点**：
  - e-con Systems Darsi Ultra 计算平台。 \|资料来源：e-con 系统
  - “Darsi Ultra 是我们迄今为止最雄心勃勃的 Darsi 平台，专为满足现实世界中高端物理人工智能的需求而构建。
  - 机器人必须通过组合多个摄像头数据和其他传感器数据来感知世界，并决定如何实时行动。

#### 5. [Critical 21-year-old Linux flaw lets hackers bypass firewall rules](https://news.ycombinator.com/item?id=50751730)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 77 pts · 发布 12-03 20:12 UTC
- **概述**：一个可追溯到近 21 年前的关键 Linux 内核漏洞可能会让远程攻击者使用特制的 IPv6 数据包绕过防火墙规则。
- **核心与特点**：
  - 该漏洞的编号为 CVE-2026-139281，CVSS 严重性评分为 9.1，影响 Linux 内核的 Netfilter 连接跟踪…
  - Netfilter 在 Linux 中提供数据包过滤和连接跟踪功能，防火墙使用这些功能来控制网络流量。
  - 远程攻击者可以通过发送特制的带有长扩展标头的 IPv6 数据包片段来利用此漏洞，从而导致…

#### 6. [NixOS 26.11](https://news.ycombinator.com/item?id=50751083)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · HN 316 pts · 发布 12-03 19:24 UTC
- **概述**：Nix 是一种采用独特方法进行包管理和系统配置的工具。
- **核心与特点**：
  - 了解如何创建可复制、声明性且可靠的系统。
  - 大家好，我们是 Scrumplex 和 yayayayaka，NixOS 最新版本的发布经理。
  - 我们非常自豪地宣布 NixOS 26.11“Zokor”公开可用。

#### 7. [From Models to Moments: What Developers Built During ExecuTorch Hackathon](https://pytorch.org/blog/from-models-to-moments-what-developers-built-during-executorch-hackathon)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · 频道匹配 45 · 发布 12-03 19:00 UTC
- **概述**：当你将开源人工智能、强大的边缘硬件和一屋子积极主动的开发人员放在一起 48 小时时，会发生什么？
- **核心与特点**：
  - 在创始人的 ExecuTorch 黑客马拉松上…
  - 在旧金山，答案包括人工智能诈骗法官、临床移动测量工具、离线智能家居控制器以及……
  - 这一次，挑战扩展到计算、移动和 XR 以及物联网，将相同的设备上 AI 故事融入到更多的外形尺寸和日常生活中……

#### 8. [Flux 3.1 Image](https://news.ycombinator.com/item?id=50750293)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `track` · HN 91 pts · 发布 12-03 18:30 UTC
- **概述**：Flux 3.1 Image。
- **核心与特点**：「Flux 3.1 Image」高关注技术动态。

#### 9. [Combine Tile Code and SIMT Library Calls in One Kernel with NVIDIA CUDA Tile](https://developer.nvidia.com/blog/combine-tile-code-and-simt-library-calls-in-one-kernel-with-nvidia-cuda-tile)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-03 18:00 UTC
- **概述**：NVIDIA CUDA Tile 使您能够以图块而不是线程的形式编写 GPU 内核。
- **核心与特点**：
  - 您加载一块数据，将其作为一个整体进行操作，然后存储结果。
  - 编译器将这些操作映射到线程并管理共享内存和张量核心。
  - 在 CUDA 13.5 之前，tile 内核无法直接调用 SIMT（单指令、多线程）库设备函数。

#### 10. [How to Validate an AI Factory Software Stack Ahead of Hardware Delivery](https://developer.nvidia.com/blog/how-to-validate-an-ai-factory-software-stack-ahead-of-hardware-delivery)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 38 · 发布 12-03 17:56 UTC
- **概述**：使用 NVIDIA Mokka 在没有 GPU 硬件的情况下测试 GPU 堆栈，然后在 NVIDIA DSX Air 模拟平台上运行它。
- **核心与特点**：
  - 人工智能工厂汇集了一些最……
  - 在集群投入运行之前，平台团队需要验证 GPU 不仅已启动，而且已准备好运行…
  - 此过程涉及回答以下问题：

#### 11. [Show HN: ArkType 3.0 – Set-theoretic precompiled TS validator](https://news.ycombinator.com/item?id=50749041)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · HN 33 pts · 发布 12-03 17:15 UTC
- **概述**：TypeScript 最小、最快的验证器。
- **核心与特点**：
  - 即日起，ArkType 3.0正式上线
  - 快速、小型、快速启动：验证器总是让你选择 2 个。
  - 问问周围的人，你会听到 ArkType 代表速度，Valibot 代表尺寸，Typia 代表你可以接受构建步骤。

#### 12. [PyTorch Foundation Projects Featured in the Cloud Native AI Stack at KubeCon + CloudNativeCon North America 2026](https://pytorch.org/blog/pytorch-foundation-projects-featured-in-the-cloud-native-ai-stack-at-kubecon-cloudnativecon-north-america-2026)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-03 17:00 UTC
- **概述**：在盐湖城举行的 KubeCon + CloudNativeCon North America 2026 上，PyTorch 基金会项目一次又一次出现在主题演讲舞台上：PyTorch 和 DeepSpeed 在 Kubeflow 的毕业典礼上…。
- **核心与特点**：
  - 开源人工智能现在运行在开放的云原生基础设施上，两个社区正在共同构建它。
  - 今年的 KubeCon 以惊人的数字拉开帷幕：整个行业的推理流量在过去八个月中增长了 4 倍，而代理现在……
  - 正如 CNCF 执行董事 Jonathan Bryce 所说，“推理不仅仅只是云原生的机会，它现在确实是云原生的……

#### 13. [Laravel for COBOL](https://news.ycombinator.com/item?id=50748433)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 354 pts · 发布 12-03 16:37 UTC
- **概述**：软件开发正在发生变化。
- **核心与特点**：
  - 通过将 Laravel 富有表现力的开发理念与 COBOL 的企业级架构相结合，我们为现代开发人员带来了…
  - Eloquent ORM — 与本机 IBM DB2 集成
  - 我们相信，软件开发的未来需要一种经过验证的语言。

#### 14. [AI Safety Has a Lot to Learn From Aviation](https://spectrum.ieee.org/ai-safety-aviation-lessons)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 90 · 发布 12-03 16:00 UTC
- **概述**：10 月 1 日，人工智能先驱 Andrej Karpathy 在 X（以前的 Twitter）上发帖，列出了“尝试理解语言模型的输出”的“想法、提示和技巧”。其中…。
- **核心与特点**：
  - ASD-STE100 是简化技术英语的一个版本，这是一种并非起源于人工智能实验室的专用语言：它的创建是为了保持空气……
  - 它是在 20 世纪 80 年代开发的，用于飞机维护和修理手册，以防止潜在的致命误解。
  - Karpathy 是 OpenAI 的联合创始人，目前在 Anthropic 从事大语言模型(LLM)培训工作，他认为，因为简化技术英语只有 900 个单词……

#### 15. [Molmo 3: Bringing 3D understanding and grounding to an open vision-language model](https://huggingface.co/blog/allenai/molmo3)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `watch` · 频道匹配 38 · 发布 12-03 15:55 UTC
- **概述**：我们正在推出 Molmo 3，这是一个视觉语言模型系列，具有开放权重、数据和代码，将场景几何理解、3D 基础以及空间和具体推理结合在一起……。
- **核心与特点**：
  - Molmo 3 是我们超越模型包的四个版本中的最后一个，这是为期一周的开放研究版本，旨在提高透明度……
  - 视觉语言模型可以准确地描述图像，但仍然难以理解其 3D 几何形状——物体距离多远，例如……
  - 这些限制可能会影响机器人、增强现实和 3D 重建等应用的性能，而这些应用取决于对…

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 216,234 · +847.0/天 (实测24h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 2. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 332,246 · +830.0/天 (实测24h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 3. [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 24,248 · +747.0/天 (实测24h)
- **概述**：Qt \`6.6+\` 不再支持没有 \`AVX\` 指令集的 CPU。
- **核心与特点**：
  - 下载器的集大成者
  - 当 60% 的桌面文本被翻译后，一种新的语言将进入应用程序。未翻译的文本以英文显示。
  - 始终轻松掌控。用于第三方工具的“aria2”兼容 RPC API。下载过程中更改 URL、标头或代理。

#### 4. [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 78,558 · +683.0/天 (实测24h)
- **概述**：Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 和 Pi 的出版级图表设计。
- **核心与特点**：
  - 一种Agent 技能，可在您的品牌中将图表绘制为一个独立的 HTML + SVG 文件。
  - 默认情况下，PNG 通过 Playwright 以 2 倍栅格化图表。 One-time setup:.

#### 5. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 80,210 · +648.0/天 (实测24h)
- **概述**：AI Agent技能可研究 Reddit、X、YouTube、HN、Polymarket 和网络上的任何主题。
- **核心与特点**：
  - 然后综合一个有依据的总结
  - 一个AI Agent主导的搜索引擎，通过点赞、点赞和真钱来评分，而不是编辑。
  - macOS Apple Silicon：“last30days-pp-mcp-darwin-arm64.mcpb”

#### 6. [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `track` · ★ 21,557 · +597.0/天 (实测24h)
- **概述**：一个链接，一键出片：开源 AI 视频剪辑桌面工具。
- **核心与特点**：
  - 将播客、访谈、课程等长视频自动剪成短视频
  - 生成字幕、封面和发布文案
  - 适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。

#### 7. [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 70,527 · +576.0/天 (实测24h)
- **概述**：CLI-Anything：使所有软件 Agent 原生化。
- **核心与特点**：
  - 测试覆盖率 - 更多 E2E 场景、边缘情况、工作流程测试
  - 依赖于可用的源代码 - 7 阶段管道从源代码进行分析和生成。
  - CLI-Hub 还获得了 PyPI 自动发布工作流程和包刷新管道。

#### 8. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 2018 likes · +425.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 9. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1584 likes · +257.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 10. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ★ 75,272 · +480.0/天 (实测24h)
- **概述**：注：本项目基于 Apache 2.0 协议开源，完全免费。
- **核心与特点**：
  - 在 2 小时内从零开始训练您自己的 64M LLM。
  - CPU：英特尔(R)酷睿(TM) i9-10980XE CPU @ 3.00GHz
  - 当然，这个项目还是希望保留原生 PyTorch 的普适性，所以这里做的是现实的折中，在当前实现下，\`4 experts / top-1\` 这个甜点配置大约只比 dense 模型慢 \`50%\` 左右。

#### 11. [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 18,016 · +427.0/天 (实测24h)
- **概述**：CI/CD 可靠性的开源代理。
- **核心与特点**：
  - 保持语义测试目录命名，以便 e2e 与单元以及本地与云边界保持明显（tests/README.md）
  - Git 开源仓库（建议用于完整工作流程演示）
  - 与本地代码任务相比，管道故障速度更慢、噪音更大且更难以重现，因此我们通过以下方式使 OpenSRE 保持相同的标准：

#### 12. [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 16,109 · +419.0/天 (实测24h)
- **概述**：旨在与 Stitch MCP 服务器配合使用的Agent 技能库。
- **核心与特点**：
  - 每个技能都遵循 Agent Skills 开放标准，以便与 Antigravity、Gemini CLI、Claude Code、Cursor 等编程 Agent兼容。
  - Google Stitch 的Agent 技能和插件的集合，遵循Agent 技能开放标准。
  - 验证：将 Stitch HTML 转换为其他 UI 框架并验证语法的技能。

#### 13. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `track` · ★ 82,135 · +395.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 14. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 204,033 · +389.0/天 (实测24h)
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

#### 15. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 3,678 · +384.0/天 (实测24h)
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding](https://arxiv.org/abs/2612.04349)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `deep_eval` · ▲ 59 upvotes · 共振×2 · 热度 76.9
- **概述**：对于多模态大语言模型 (MLLM) 来说，理解 3D 中的运动和不断变化的空间关系仍然具有挑战性。
- **核心与特点**：
  - 3D 轨迹为这种 4D 理解提供了明确的运动证据，但 MLLM 应该从谁的运动以及哪个角度看待？
  - 我们的对照研究表明，提供世界坐标轨迹在 4D 问答 (QA) 方面只能带来有限的收益。
  - 这一发现激发了 Quartet4D，这是一个构建并学习使用与问题对齐的相对轨迹进行 4D QA 的框架。

#### 2. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 2018 likes · 热度 76.0
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 3. [Cloudflare will be fully post-quantum in 2027](https://news.ycombinator.com/item?id=50744609)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 727 pts · 热度 76.0
- **概述**：Cloudflare 花了近十年的时间帮助推动行业走向后量子密码学。
- **核心与特点**：
  - 现在，人工智能加速的研究使迈向后量子变得更加紧迫，我们已将最后期限从 2029 年推迟到完全后量子……
  - 十年前，也就是在通过推出 Universal SSL 显着提高互联网安全性两年后，Cloudflare 决定…
  - 我们的第一篇关于后量子加密的博客文章宣布开源后量子代码，日期为 2017 年。

#### 4. [EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments](https://arxiv.org/abs/2612.04362)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `track` · ▲ 180 upvotes · 热度 76.0 · 🏭 制造 `30`
- **概述**：物理人工智能的现有基准仍然集中在狭窄的机器人平台和活动范围内，限制了它们在意外条件下评估不熟悉的实体使用的能力。
- **核心与特点**：
  - 我们推出了 EmbodiVerse，这是第一个专注于开放世界实施例和任务场景的大规模基准测试。
  - 它包含涵盖 143 个实施例的 1,000 个任务，这些任务源自真实场景，并通过全面的真实到模拟构建…
  - 然而，将这种理解转化为可靠、安全的行动对于精确的接触控制和连续动态仍然具有挑战性……

#### 5. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 332,246 · 热度 74.9
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 6. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 1760 likes · 热度 74.7
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 7. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1584 likes · 热度 73.7
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 8. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 230,880 · 热度 72.8
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 9. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 216,234 · 热度 72.4
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 10. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 204,033 · 热度 72.0
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

#### 11. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 199,674 · 热度 71.9
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。

#### 12. [WAMderer: Spatially Grounded World-Action Model for Coherent Traversals](https://arxiv.org/abs/2612.04359)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `deep_eval` · ▲ 40 upvotes · 共振×2 · 热度 70.8
- **概述**：想象从稀疏的自我中心观察和目标图像中进行的遍历需要预测要移动到哪里以及看到什么。
- **核心与特点**：
  - 然而，联合生成可能会产生与视频中视点变化不一致的摄像机轨迹。
  - 为了捕捉 3D 场景结构，我们进一步引入了一个辅助深度分支，根据共享特征预测深度。
  - 我们构建了一个具有对齐 RGB、深度和相机姿势的 CARLA 遍历数据集，并通过比较预测来评估视频动作的一致性……

#### 13. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1169 likes · 热度 70.6 · 🏭 制造 `30`
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 14. [MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts model](https://news.ycombinator.com/item?id=50747624)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 380 pts · 热度 70.6
- **概述**：我们很快就会释放权重。
- **核心与特点**：
  - 我们提出 MiniMax-M4，一种开放权重、本机多模态专家混合 (MoE) 模型
  - 比在 GB300 上运行的许多较小的开放权重模型具有更高的吞吐量和更低的延迟。
  - 直接卸载到 SSD，而不会影响延迟。

#### 15. [github/spec-kit](https://github.com/github/spec-kit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 153,685 · 热度 70.4
- **概述**：帮助您开始使用 SDD 或任何其他流程的工具包！
- **核心与特点**：
  - 与您的编程 Agent一起构建规范、修复错误或评估想法。
  - “指定预设搜索”、“指定工作流程搜索”和“指定捆绑搜索”。
  - 在工作流程中自动执行命令和检查。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 3,678 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments](https://arxiv.org/abs/2612.04362)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `track` · ▲ 180 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：物理人工智能的现有基准仍然集中在狭窄的机器人平台和活动范围内，限制了它们在意外条件下评估不熟悉的实体使用的能力。
- **核心与特点**：
  - 我们推出了 EmbodiVerse，这是第一个专注于开放世界实施例和任务场景的大规模基准测试。
  - 它包含涵盖 143 个实施例的 1,000 个任务，这些任务源自真实场景，并通过全面的真实到模拟构建…
  - 然而，将这种理解转化为可靠、安全的行动对于精确的接触控制和连续动态仍然具有挑战性……

#### 3. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `track` · ★ 626 · E2_early_breakout
- **概述**：大语言模型(LLM)能否通过编辑权重来调试机器人？
- **核心与特点**：
  - 代码、65 行编辑、16 条实验日志和证据。
  - V2 和真实机器人实验正在进行中。
  - GPT-6 Astra 读取预训练的机器人策略的权重，并通过编辑 65 个Token 嵌入行来修复一类指令故障。

#### 4. [gogoymh/auto-ontology-mcp](https://github.com/gogoymh/auto-ontology-mcp)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ★ 579 · E2_early_breakout
- **概述**：NVIDIA Auto Ontology 的语义层和个人知识库作为 Claude、ChatGPT 和其他 MCP 客户端的 MCP 服务器。
- **核心与特点**：
  - Auto Ontology MCP (\`auto-ontology-mcp\`) 将 NVIDIA Auto Ontology 的语义层带到任何 MCP 客户端，以实现两项工作
  - 它根据 Apache License 2.0 “按原样”提供，不提供任何形式的保证。使用它的风险由您自行承担。

#### 5. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 528 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 6. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 525 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 7. [jackulau/coding.sh](https://github.com/jackulau/coding.sh)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 422 · E2_early_breakout
- **概述**：AI Agent 的开源、本地优先可观察性和评估。
- **核心与特点**：
  - 看看 Claude Code、Codex、Cursor 和其他人做了什么以及花费了多少。
  - coding.sh 记录您的 AI Agent所做的事情：每次提示、模型调用、工具调用、文件更改及其成本。
  - \`coding.sh init --proxy\` 通过记录每个的本地 API 代理路由 Claude Code 和 Codex

#### 8. [FutureMLS-Lab/FlashStates](https://github.com/FutureMLS-Lab/FlashStates)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `track` · ★ 397 · E2_early_breakout
- **概述**：为代理 LLM 推理解锁灵活的混合状态管理。
- **核心与特点**：
  - FlashStates 的 vLLM（FutureMLS-Lab/vllm、vLLM v0.33.0）和
  - 官方上的 GLM-5.3-Flash NVFP4、Qwen3.8-Flash-Next FP8 和 Nemotron 3 Super FP8 的 B200 镜像
  - 官方“vllm/vllm-openai:kimi-k31-cu134”映像上的 Kimi-K3.1-Pro 的 GB300 映像，带有 FlashStates 的 vLLM

#### 9. [yanstd888/9routerx](https://github.com/yanstd888/9routerx)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 298 · E2_early_breakout
- **概述**：9RouterX (9R Next Go Generation)。
- **核心与特点**：
  - 单二进制 Go AI 路由器、LLM 网关和 20-40% 的令牌节省器。
  - 跨 394 个提供商、28 个 OAuth 和 248 个免费模型（24 个无密钥）路由 Claude Code、Cursor 和 Codex — OpenAI、Claude、Gemini、DeepSeek、Groq、Ollama…
  - 原子自我更新：更新交换单个二进制文件（“9routerx update”或容器映像拉取），而无需重建本地包树。

#### 10. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 149 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 11. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 158 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - Playwright MCP 服务器，用于浏览器自动化，具有 11 个工具（2,440 个模式令牌，或 1,731 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 12. [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 149 · E2_early_breakout
- **概述**：AWS 上用于汽车索赔裁决的全栈多 Agent AI。
- **核心与特点**：
  - Bedrock、Strands 代理、QLoRA、RAG、MCP、AgentCore 内存、护栏、人类循环。
  - 当汽车损坏时，保险公司的索赔理算员（检查索赔的人）决定支付什么。

#### 13. [nhrbuilds/flashbrowse](https://github.com/nhrbuilds/flashbrowse)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 119 · E2_early_breakout
- **概述**：用于 AI Agent 的令牌压缩、AXTree 原生无头浏览器控制器和 MCP 服务器。
- **核心与特点**：
  - 纯 Rust 中的低于 100 毫秒的 CDP 自动化。
  - 用于 LLM 代理的单二进制浏览器控制器和令牌压缩引擎，

#### 14. [hugging-apps/inkling-2-mini-3d-coder](https://huggingface.co/spaces/hugging-apps/inkling-2-mini-3d-coder)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ♥ 35 likes · E2_early_breakout
- **概述**：描述 3D 场景和 ccore/Inkling-2-Mini-3D-Coder — LoRA。
- **核心与特点**：
  - Thinkingmachines/Inkling-2-Mini 的微调 — 写了一个
  - 在 llama.cpp 上运行 Q8_0 GGUF（为 Blackwell ZeroGPU 切片构建的 llama-cpp-python 0.3.38 CUDA 轮，来自
  - ehzawad/Inkling-2-Mini-GGUF-Chat)，带有模型卡

#### 15. [AI-Hypercomputer/tpu-codesign](https://github.com/AI-Hypercomputer/tpu-codesign)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 基础大模型与推理 / 端侧大模型与本地推理` · `horizon` · ★ 106 · E2_early_breakout
- **概述**：基于硬件的模型架构设计原则、MoE 协同设计模式、低精度数值以及用于在 Google Cloud TPU 上进行训练和服务的并行性指南。
- **核心与特点**：
  - Google 从头开始设计 TPU，以提高机器学习效率和总体拥有成本 (TCO) 的性能、交易……
  - 单页指南：\`docs/guide.md\`
  - 这本生活指南提供了实用的、基于硬件的架构设计原则、专家混合 (MoE) 协同设计模式……

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 139 条 · 精选 Top 5）

#### 1. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +425.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 2. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · +136.0/天 (实测24h)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 3. [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- **信号指标**：热度 `76.0` · 分级 `track` · +94.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 视觉语言理解：对图像和视频理解的本机支持，从 STEM 图表和文档到小时级视频。
  - Qwen3.8-27B具有以下增强功能

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · +61.0/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……

#### 5. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `74.7` · 分级 `track` · +56.0/天 (实测24h)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 🤖 AI Agent 与 AI 编程工程（匹配 137 条 · 精选 Top 5）

#### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `74.9` · 分级 `track` · +830.0/天 (实测24h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 2. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `track` · +195.0/天 (实测24h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 3. [anthropics/skills](https://github.com/anthropics/skills)
- **信号指标**：热度 `72.0` · 分级 `track` · +389.0/天 (实测24h)
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - 为现实世界的代理配备Agent 技能
  - ./skills：创意与设计、开发与技术、企业与沟通以及文档技能的技能示例
  - 选择“文档技能”或“示例技能”

#### 4. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `70.6` · 分级 `track` · +96.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 5. [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap)
- **信号指标**：热度 `69.7` · 分级 `track` · +18.0/天 (实测24h)
- **概述**：BFS \`bfs_head_v1_qwen_2.1\` 的头/脸交换演示。
- **核心与特点**：
  - LoRA on Qwen-Image-2.1, with an optional
  - Qwen-Image-2.1 和 Viggle Turbo LoRA 均获得 Qwen 研究许可（非商业）。
  - Viggle turbo 6-step mode.

#### 👁️ 工业视觉、多模态与语音（匹配 80 条 · 精选 Top 5）

#### 1. [Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding](https://arxiv.org/abs/2612.04349)
- **信号指标**：热度 `76.9` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：对于多模态大语言模型 (MLLM) 来说，理解 3D 中的运动和不断变化的空间关系仍然具有挑战性。
- **核心与特点**：
  - 3D 轨迹为这种 4D 理解提供了明确的运动证据，但 MLLM 应该从谁的运动以及哪个角度看待？
  - 我们的对照研究表明，提供世界坐标轨迹在 4D 问答 (QA) 方面只能带来有限的收益。
  - 这一发现激发了 Quartet4D，这是一个构建并学习使用与问题对齐的相对轨迹进行 4D QA 的框架。

#### 2. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +155.0/天 (实测24h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 3. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · +136.0/天 (实测24h)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 4. [facebook/sam3](https://huggingface.co/facebook/sam3)
- **信号指标**：热度 `76.0` · 分级 `track` · +107.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for mask generation.
- **核心与特点**：
  - 核心任务：mask generation
  - 运行栈 / 框架：transformers
  - 关键能力标签：transformers, sam3_video, feature extraction, sam3

#### 5. [pyannote/speaker-diarization-community-1](https://huggingface.co/pyannote/speaker-diarization-community-1)
- **信号指标**：热度 `76.0` · 分级 `track` · +94.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for automatic speech recognition.
- **核心与特点**：
  - 核心任务：automatic speech recognition
  - 运行栈 / 框架：pyannote-audio
  - 关键能力标签：pyannote audio, pyannote, pyannote audio pipeline, audio

#### 📊 机器学习与科学智能（匹配 56 条 · 精选 Top 5）

#### 1. [ggml-org/ggml](https://github.com/ggml-org/ggml)
- **信号指标**：热度 `57.1` · 分级 `track` · +15.0/天 (实测24h)
- **概述**：用于机器学习的张量库。
- **核心与特点**：
  - 跨平台 - x86、ARM、RISC-V、LoongArch、PowerPC、s390x 和 WebAssembly
  - 没有任何依赖的纯 C/C++ 实现
  - 广泛的后端支持 - CPU、GPU、NPU 和浏览器

#### 2. [PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization](https://arxiv.org/abs/2612.02018)
- **信号指标**：热度 `56.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：具有三个代理级别的基准评估代码代理和全参考视频模型如何在代理 3D 预可视化中交互以实现可控视频生成。
- **核心与特点**：特点：标签 agentic 3D previsualization, code agents, omni-reference video models, agentic video pipelines，关联代码仓 previsworld/previsworld。

#### 3. [PramaLLC/BEN3](https://huggingface.co/PramaLLC/BEN3)
- **信号指标**：热度 `53.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：BEN3（背景擦除网络）是我们的下一代图像和视频背景去除模型，由BackgroundErase / Prama LLC开发。
- **核心与特点**：
  - API：将完整的 BEN3 模型集成到您的应用程序和生产工作流程中。请参阅 API 文档。
  - 完整的 BEN3 管道引入了第二阶段融合网络，该网络联合处理输入图像和多个分割假设以…
  - 默认推理尺寸：1024×1024

#### 4. [Rover: Interaction-Preserving Video Reshooting](https://arxiv.org/abs/2612.04354)
- **信号指标**：热度 `51.4` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：将视频重新拍摄从一般场景扩展到对象交互需要保留跨视点的接触、运动和对象状态。
- **核心与特点**：
  - 我们的方法通过 ObjAlive（13.5K 个过滤视频的集合）从预训练的视频生成器中提取交互和动态先验……
  - 盲态四向人类评估对 Rover 有利，它在人类物体的交互保真度投票中获得了 71.6% 和 63.6% 的投票……
  - 在比较的方法中，Rover 还在两个领域中实现了最佳源输出一致性（MEt3R）以及最佳手势一致性……

#### 5. [pytorch/torchtitan](https://github.com/pytorch/torchtitan)
- **信号指标**：热度 `51.3` · 分级 `track` · +8.0/天 (实测24h)
- **概述**：A PyTorch native platform for training generative AI models。
- **核心与特点**：特点：主力语言 Python。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 58 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · +61.0/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……

#### 2. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `74.7` · 分级 `track` · +56.0/天 (实测24h)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 3. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `70.6` · 分级 `track` · +96.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 4. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **信号指标**：热度 `70.1` · 分级 `track` · +49.0/天 (实测24h)
- **概述**：预合并的 GGUF 变体和单独的 LoRA 适配器，用于兼容 Inkling 2 Mini 配重。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 大多数平均值可能来自原始拒绝的无害提示（其中 1-6％）和适配器答案，其中第一个标记…
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。

#### 5. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `69.7` · 分级 `track` · +112.0/天 (实测24h)
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 🗄️ 数据工程、数据库与知识检索（匹配 36 条 · 精选 Top 5）

#### 1. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.4` · 分级 `track` · +847.0/天 (实测24h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 2. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **信号指标**：热度 `71.9` · 分级 `track` · +166.0/天 (实测24h)
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。

#### 3. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.7` · 分级 `track` · +395.0/天 (实测24h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 4. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.5` · 分级 `track` · +66.0/天 (实测24h)
- **概述**：预索引代码知识图，代码更改自动同步，适用于 Claude Code、Codex、Gemini、Cursor、OpenCode、AntiGravity、Kiro、CoPilot 和 Hermes Agent。
- **核心与特点**：
  - 更少的令牌、更少的工具调用、100% 本地化
  - 运行“代码图升级”
  - 存储 — 所有内容都通过 FTS5 全文搜索存储到本地 SQLite 数据库 (\`.codegraph/codegraph.db\`) 中。

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +21.0/天 (实测24h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 125 条 · 精选 Top 5）

#### 1. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `track` · +195.0/天 (实测24h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 2. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.5` · 分级 `track` · +241.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 3. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.2` · 分级 `track` · +178.0/天 (实测24h)
- **概述**：AI Agent 工具包：统一LLM API、代理循环、TUI、编程 AgentCLI。
- **核心与特点**：
  - Pi 是一个最小的、可扩展的Agent 工具，您可以自己制作。
  - Gondolin 扩展：将“pi”和提供者身份验证保留在主机上，同时将内置工具和“!”命令路由到本地 Linux 微虚拟机。
  - 普通 Docker：在本地容器中运行整个“pi”进程以进行简单隔离。

#### 4. [NixOS 26.11](https://news.ycombinator.com/item?id=50751083)
- **信号指标**：热度 `68.4` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Nix 是一种采用独特方法进行包管理和系统配置的工具。
- **核心与特点**：
  - 了解如何创建可复制、声明性且可靠的系统。
  - 大家好，我们是 Scrumplex 和 yayayayaka，NixOS 最新版本的发布经理。
  - 我们非常自豪地宣布 NixOS 26.11“Zokor”公开可用。

#### 5. [NixOS 26.11 released](https://lobste.rs/s/pqbxd3)
- **信号指标**：热度 `67.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Nix 是一种采用独特方法进行包管理和系统配置的工具。
- **核心与特点**：
  - 了解如何创建可复制、声明性且可靠的系统。
  - 大家好，我们是 Scrumplex 和 yayayayaka，NixOS 最新版本的发布经理。
  - 我们非常自豪地宣布 NixOS 26.11“Zokor”公开可用。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 49 条 · 精选 Top 5）

#### 1. [EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments](https://arxiv.org/abs/2612.04362)
- **信号指标**：制造相关 `30` · 热度 `76.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：物理人工智能的现有基准仍然集中在狭窄的机器人平台和活动范围内，限制了它们在意外条件下评估不熟悉的实体使用的能力。
- **核心与特点**：
  - 我们推出了 EmbodiVerse，这是第一个专注于开放世界实施例和任务场景的大规模基准测试。
  - 它包含涵盖 143 个实施例的 1,000 个任务，这些任务源自真实场景，并通过全面的真实到模拟构建…
  - 然而，将这种理解转化为可靠、安全的行动对于精确的接触控制和连续动态仍然具有挑战性……

#### 2. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：制造相关 `30` · 热度 `70.6` · 分级 `track` · +96.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 3. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `70.1` · 分级 `track` · +49.0/天 (实测24h)
- **概述**：预合并的 GGUF 变体和单独的 LoRA 适配器，用于兼容 Inkling 2 Mini 配重。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 大多数平均值可能来自原始拒绝的无害提示（其中 1-6％）和适配器答案，其中第一个标记…
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。

#### 4. [ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `62.2` · 分级 `track` · +46.0/天 (实测24h)
- **概述**：This repository provides GGUF quantizations of Inkling-2-Mini at four sizes: IQ2_S (2.75 bits per weight), Q2_K_XL (3.00), IQ3_XXS (3.25) and IQ3_S (3.50).
- **核心与特点**：
  - 因此，量化嵌入将使下载量减少约 0.7 GB，并且不释放 VRAM。
  - \`token_embd.weight\`（201,024 x 2304 权重，0.93 GB）在每个构建中存储在 BF16 中，即它在已发布检查点中的精度。
  - 原因是 llama.cpp 保存它的地方

#### 5. [llamaindex/OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1)
- **信号指标**：制造相关 `30` · 热度 `61.6` · 分级 `track` · +42.0/天 (实测24h)
- **概述**：OCRia-nano-1 是一个 810 万参数的模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 准确度：ParseBench-2 上为 59.2，领先于 CPU 解析器 Indra (55.1) 和
  - 速度：16 个 vCPU 上每秒 27.8 页，一个内核上每页 426 毫秒，是 LiteParse 与 Tesseract 的两倍。
  - 默认情况下，OCR 页面以 250 DPI 渲染（“--dpi”会更改它）。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `partial` | 44 | 13486 | cs.RO: HTTP 429 |
| `devto` | `devto` | `ok` | 35 | 7471 | 35 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 55 | 20362 | 55 rising repos |
| `github_trending` | `github` | `ok` | 131 | 33657 | 131 repos across 10 pages |
| `hackernews` | `hackernews` | `partial` | 30 | 24883 | recent: deadline exceeded |
| `huggingface_models` | `huggingface` | `ok` | 40 | 988 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1331 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 967 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 22 | 1008 | 22 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 24596 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
