# TechPulse Radar 技术情报日报 (2026-12-06)

- **Run ID**: `20261206T000003Z`
- **基准时间 (UTC)**: `2026-12-06T00:00:03.072638+00:00`
- **发布状态**: `ok` — 核心源可用 6/7，公开实体 590 条
- **有效公开信号**: 590 条（制造/物理AI ≥30 分: 37 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 120 条 · LLM增强 0 条 · 中文翻译 129 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-06 技术情报雷达：覆盖 590 条公开技术信号**

- 增长最快 Top1：obra/superpowers（+535.5/天 (实测48h)）
- 高关注 Top1：Qwen/Qwen4-35B-A3B（热度 76.0）
- 最新发布 Top1：Quoting Joint statement from OpenAI and Anthropic（发布 12-05 18:13 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 37 项，重点关注：opensetlabs/openset-llm、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [Quoting Joint statement from OpenAI and Anthropic](https://simonwillison.net/2026/Dec/5/joint-statement-from-openai-and-anthropic)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-05 18:13 UTC
- **概述**：近几个月来，在测试未发布的模型时，OpenAI 和 Anthropic 的研究人员分别发现了一些保护互联网的密码学的弱点。
- **核心与特点**：
  - 弱点在于基础数学并且一直存在。
  - 这些发现不会影响 NIST 的后量子标准，也不会对公众构成直接威胁。
  - \[…\]我们强烈支持政府加快向后量子密码学迈进的呼吁——新标准依赖于不同的数学……

#### 2. [How to choose the right perception for mobile robots](https://therobotreport.com/how-to-choose-the-right-perception-for-mobile-robots)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-05 16:01 UTC
- **概述**：Orbbec 的工程副总裁分享了 3D 激光雷达、深度摄像头或组合可以为移动机器人提供最大实用价值的地方。
- **核心与特点**：
  - 3D激光雷达可以为大型仓库提供更大的范围。 \|资料来源：奥比克
  - 移动机器人感知是一个系统设计决策。
  - 穿过开放通道的仓库车辆需要与接近充电座或定位夹具的机器人不同的信息。

#### 3. [Day 100: An Alarm With No Subscriber and App Gateway Built in Seconds](https://dev.to/ndcodes/day-100-an-alarm-with-no-subscriber-and-app-gateway-built-in-seconds-4g6i)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ♥ 31 reactions · 发布 12-05 10:00 UTC
- **概述**：DevOps 第 100 天，Azure 第 50 天。
- **核心与特点**：
  - 最后的，以及两半，说的是相反的事情……
  - 标记为 devops、terraform、azure、aws。
  - 读者争论测试差距与通过检查

#### 4. [Fantastic ML Discoveries and Where to Find Them](https://bair.berkeley.edu/blog/2026/12/05/fantasticml)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · 频道匹配 45 · 发布 12-05 09:00 UTC
- **概述**：大型语言模型现在在可以可靠验证进展的领域取得了超人的进步，解决了数学和理论计算机科学中的开放问题。
- **核心与特点**：
  - 在实证机器学习方面，他们没有取得类似的突破。
  - 这种差距并不是因为缺乏兴趣，因为前沿实验室正在追踪他们的模型是否可以自动化人工智能研究。
  - 这也不是主要来自能力的缺乏。

#### 5. [Joint statement from OpenAI and Anthropic on recent advances in cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-05 09:00 UTC
- **概述**：OpenAI 和 Anthropic 报告了一些在线使用的密码学的弱点，并支持更快地采用 NIST 的后量子标准，这些标准不受影响。
- **核心与特点**：
  - 近几个月来，在测试未发布的模型时，OpenAI 和 Anthropic 的研究人员分别发现了一些密码学的弱点……
  - 弱点在于基础数学并且一直存在。
  - 这些发现不会影响 NIST 的后量子标准，也不会对公众构成直接威胁。

#### 6. [sliderforthewin/Looped-Qwen4-35B-A3B](https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 150 likes · 发布 12-05 00:03 UTC
- **概述**：\`LiveCodeBench v6\` 上的 \`+18.33 pp\` (\`48.33%\` \\rightarrow \`66.67%\`)、33 个问题 \`LCB Hard\` 切片上的 \`+12.12 pp\` (\`18.18%\` \\rightarrow \`30.30%\`)、\`AIME 2024\` 上的 \`+6.67 pp\`…。
- **核心与特点**：
  - 所有手臂在“Qwen/Qwen4-35B-A3B-FP8”上进行了相同的评估（编码/数学上的“max_tokens = 28,672”，agentic/tool/HumanEval 套件上的“0%”上限）
  - “Looped T=3”（“81.08%”宏、“585/681”）和“T=3 + LoopCD”（“ω=0.15”、“80.88%”宏、“584/681”）均在“7”获胜、“1”精确平局和“0”…
  - Sushi (\`qwen4_moe\`) 集成和 \`v4\` \`delta_rms_match\` 规范：\`docs/SUSHI_QWEN4_35B.md\`

#### 7. [I Built a 3D Sandbox Survival Game That Runs in Your Browser (RealCraft)](https://dev.to/realdashiii/i-built-a-3d-sandbox-survival-game-that-runs-in-your-browser-realcraft-1al9)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · ♥ 10 reactions · 发布 12-04 23:54 UTC
- **概述**：大家好，我想分享一个我一直在做的项目，叫做 RealCraft。
- **核心与特点**：
  - 它是一款轻量级…
  - 标记为 webdev、gamedev、javascript、rust。
  - RealCraft 可让您直接从浏览器选项卡跳入程序化 3D 块世界。

#### 8. [Datasette in WebAssembly using Datasette Lite (Datasette Advent Day 4)](https://simonwillison.net/2026/Dec/4/datasette-lite)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 53 · 发布 12-04 23:34 UTC
- **概述**：使用 Datasette Lite 的 WebAssembly 中的 Datasette（Datasette Advent Day 4） lite.datasette.io 的 Datasette Lite 完全在…中运行服务器端 Datasette Python Web 应用程序。
- **核心与特点**：
  - 以下视频介绍了它的用途以及它的用处。
  - 还包含 2019 年松鼠人口普查的数据！
  - 以下是 Datasette Lite 地图上的松鼠。

#### 9. [Put the right intelligence in the right place](https://therobotreport.com/put-the-right-intelligence-in-the-right-place)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 75 · 发布 12-04 23:33 UTC · 🏭 制造 `53`
- **概述**：本周的嘉宾 Nagesh Puppala 是英特尔公司物理人工智能和机器人部门的总经理，负责战略和执行。
- **核心与特点**：
  - 在《机器人报告》播客的第 273 集中，我们采访了英特尔公司物理人工智能与机器人总经理 Nagesh Puppala。
  - Nagesh Puppala 在英特尔客户端计算小组工作，负责领导战略和执行工作，以加速增长、加强行业……
  - 他拥有超过 25 年的领导经验，在识别市场拐点、制定战略…

#### 10. [Package Conflict Management and Build System Documentation](https://lobste.rs/s/m0ralg)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 26 pts · 发布 12-04 21:50 UTC
- **概述**：此页面包含主分支 Zig 的最新更改的精选列表。
- **核心与特点**：
  - 此页面包含 2026 年的条目。
  - 其他年份可在开发日志存档页面中找到。
  - 将代码组织成包的目的是为了分配劳动力。

#### 11. [Inbolt 3D vision runs on Universal Robots’ Gen 7 controller](https://therobotreport.com/inbolt-3d-vision-runs-on-universal-robots-gen-7-controller)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 30 · 发布 12-04 19:25 UTC
- **概述**：UR 客户可以使用 Inbolt 的技术来完成从螺丝拧紧和机器维护到机架装载和卸垛等任务。
- **核心与特点**：
  - Inbolt 在 UR 协作机器人手臂上提供 3D 视觉引导，帮助拧紧螺栓。 \|资料来源：优傲机器人
  - Inbolt 的 3D 视觉软件现在直接在优傲机器人 (UR) Gen 7 控制器上运行，消除了系统中单独的工业 PC…
  - 这使得 Inbolt 成为首批在 CB7 Core 控制器上运行 AI 应用程序的 UR+ 合作伙伴之一。

#### 12. [November sponsors-only newsletter](https://simonwillison.net/2026/Dec/4/november)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `watch` · 频道匹配 75 · 发布 12-04 18:48 UTC
- **概述**：我刚刚发送了 11 月版的仅限赞助商的每月通讯。
- **核心与特点**：
  - 本月：AIE 代码峰会上的大语言模型(LLM)拐点 大语言模型(LLM)对莱尼播客的工程影响 我的Claude寓言 5.2 外部月…
  - 每月支付 10 美元即可提前一个月获得免费副本！

#### 13. [Day 99: One Link Short and a Header I Did Not Send](https://dev.to/ndcodes/day-99-one-link-short-and-a-header-i-did-not-send-3m4k)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ♥ 23 reactions · 发布 12-04 18:00 UTC
- **概述**：DevOps 的第 99 天，Azure 的第 49 天。
- **核心与特点**：
  - 这两项任务都给了我正确的读数，并且意味着小于……
  - 标记为 devops、terraform、azure、aws。
  - 躲避正确但毫无意义的技术读数

#### 14. [Long Contexts on Constrained Deployments: Gemma 4 E2B on a 4 GB GTX 1650 Ti](https://dev.to/gde/long-contexts-on-constrained-deployments-gemma-4-e2b-on-a-4-gb-gtx-1650-ti-34mj)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 19 reactions · 发布 12-04 17:57 UTC
- **概述**：4 GB GTX 1650 Ti 运行 Gemma 4 E2B 的准确度与 8 GB RTX 3050 的准确度相同，并且在这两张卡上，E2B 在 127k 令牌文档中发现大约八分之一的隐藏代码。
- **核心与特点**：
  - 4GB卡读取需要27分钟。
  - 标记为 gemma、llm、基准、ai。
  - 4 GB 笔记本电脑 GPU 运行 Gemma 4 E2B（Google 最小的 Gemma 4 型号），其精确度与 8 GB 卡一样，而且这两种卡都无法读取长…

#### 15. [How NVIDIA NIM Tuning Delivers 2x Throughput for Open Models](https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-04 17:49 UTC
- **概述**：当新的开放模型发布时，推理团队需要快速有效地将其投入生产。
- **核心与特点**：
  - 这意味着选择一个兼容的检查点……
  - 调整每个模型可能需要数周时间，并且框架升级可能需要团队重复性能验证。
  - 自动调整仅限于运行时优化，同时保留模型权重、检查点、精度、GPU 类型和计数以及上下文……

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 333,317 · +535.5/天 (实测48h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 2. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 217,237 · +501.5/天 (实测48h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 3. [openbmb/MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 734 likes · +223.5/天 (实测48h)
- **概述**：MiniCPM5-15B-A2.5B 是一种稀疏专家混合 (MoE) 模型，专为本机设备上代理而设计。
- **核心与特点**：
  - 在AA-Index基准测试中，其得分为11，在20B以下机型中排名第一。
  - 架构：\`MiniCPM5MoEForCausalLM\`
  - Codex CLI / Desktop（OpenAI Responses 协议，具有“命名空间”多Agent 工具直通）

#### 4. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `track` · ♥ 14336 likes · +202.0/天 (实测48h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 158,234 · +1858 stars/24h (GH Trending)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 6. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 134,768 · +1600 stars/24h (GH Trending)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 7. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 340,460 · +1125 stars/24h (GH Trending)
- **概述**：真正工程师的技能。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 软件工程基础知识比以往任何时候都更加重要。
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）

#### 8. [thesysdev/openui](https://github.com/thesysdev/openui)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 18,193 · +964 stars/24h (GH Trending)
- **概述**：OpenUI 是一个全栈、与框架无关的生成式 UI 框架，围绕紧凑的流优先语言构建。
- **核心与特点**：
  - 令牌效率 - 与同等 JSON 相比，令牌数量最多减少 67%（请参阅基准）。
  - OpenUI Lang - 一种用于生成结构化 UI 的紧凑语言，专为流输出而设计。
  - 内置组件库 - 图表、表单、表格、布局等，可供使用或扩展。

#### 9. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 51,972 · +804 stars/24h (GH Trending)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 10. [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 123,519 · +756 stars/24h (GH Trending)
- **概述**：VoiceStudio 是开源、完全本地化的 ElevenLabs 替代品。
- **核心与特点**：
  - 646 种语言的语音克隆、语音设计、视频配音、听写、转录和有声读物创作。
  - 听写和转录 - 浮动听写小部件和本地转录

#### 11. [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 125,456 · +641 stars/24h (GH Trending)
- **概述**：TradingAgents：迈向代理金融研究。
- **核心与特点**：
  - 安装：安装程序、npm、发布文件和更新。
  - 用法：终端、一次性问题、会话、代理和技能、来源、同步和限制。
  - 模型：提供者、密钥、推理和 OpenAI 兼容服务器。

#### 12. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 159,417 · +558 stars/24h (GH Trending)
- **概述**：一种人工智能技能，为跨多个平台构建专业的 UI/UX 提供设计智能。
- **核心与特点**：
  - 跨平台支持：支持 22 个主要框架（React、Vue、Tailwind、iOS、Android 等）的特定于堆栈的指南。
  - 基本文本必须重排，不得在窄宽度、浏览器缩放、文本处进行剪裁
  - 快速交互可能会取消动画，但最终的语义状态、焦点和

#### 13. [dmtrKovalenko/fframes](https://github.com/dmtrKovalenko/fframes)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 5,733 · +512 stars/24h (GH Trending)
- **概述**：实际上速度很快的程序化视频渲染框架。
- **核心与特点**：
  - 在“ffmpeg-sys-fframes”中构建失败：缺少上面列表中的系统库（“nasm”、“pkg-config”、编解码器包）。
  - Skia 绑定中的构建失败，并出现 bindgen 或 libclang 错误（仅当 Skia 从源代码编译时，例如使用
  - 文本以错误的字体呈现：“inspect”报告“不匹配… font-family”；将字体文件放入

#### 14. [Infisical/infisical](https://github.com/Infisical/infisical)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 31,957 · +499 stars/24h (GH Trending)
- **概述**：Infisical 是用于保护秘密、证书、访问和 AI Agent 的开源平台。
- **核心与特点**：
  - Infisical Agent：将秘密注入应用程序，无需修改任何代码逻辑。
  - 将加密密钥保存在 Infisical 中并通过 API 使用它们，这样您的应用程序就永远不会持有密钥。
  - 网关：从 Infisical 安全地访问专用网络资源，而无需打开到您环境的入站连接。

#### 15. [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 79,546 · +494.0/天 (实测48h)
- **概述**：Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 和 Pi 的出版级图表设计。
- **核心与特点**：
  - 一种Agent 技能，可在您的品牌中将图表绘制为一个独立的 HTML + SVG 文件。
  - 默认情况下，PNG 通过 Playwright 以 2 倍栅格化图表。 One-time setup:.

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 5182 likes · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 2362 likes · 热度 76.0
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 3. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1934 likes · 热度 75.7
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 4. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 340,460 · 热度 75.0
- **概述**：真正工程师的技能。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 软件工程基础知识比以往任何时候都更加重要。
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）

#### 5. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 1812 likes · 热度 75.0
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 6. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 333,317 · 热度 74.9
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 7. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 217,237 · 热度 72.4
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 8. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1294 likes · 热度 71.7 · 🏭 制造 `30`
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 9. [What to do when users create multiple accounts to abuse your AI](https://azelianouski.dev/post/users-multiple-accounts-ai)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 110 reactions · 热度 70.7
- **概述**：有人创建了六个 Google 帐户来继续免费玩我的人工智能游戏。
- **核心与特点**：
  - 抓住它们让我深入了解浏览器在不询问的情况下告诉任何网站关于你的信息。
  - 10 月底，有人创建了 6 个 Google 帐户：reqaccv1、reqaccv2、一直到 reqaccv6。
  - 当第一个达到我 5 美元的每日限额时，他们打开了一个私人窗口并登录了下一个。

#### 10. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 159,417 · 热度 70.6
- **概述**：一种人工智能技能，为跨多个平台构建专业的 UI/UX 提供设计智能。
- **核心与特点**：
  - 跨平台支持：支持 22 个主要框架（React、Vue、Tailwind、iOS、Android 等）的特定于堆栈的指南。
  - 基本文本必须重排，不得在窄宽度、浏览器缩放、文本处进行剪裁
  - 快速交互可能会取消动画，但最终的语义状态、焦点和

#### 11. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 158,234 · 热度 70.5
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 12. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 105 reactions · 热度 70.0
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 13. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ★ 137,625 · 热度 69.7
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 14. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 134,768 · 热度 69.6
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 15. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 133,390 · 热度 69.5
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 4,183 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `track` · ★ 668 · E2_early_breakout
- **概述**：大语言模型(LLM)能否通过编辑权重来调试机器人？
- **核心与特点**：
  - 代码、65 行编辑、16 条实验日志和证据。
  - V2 和真实机器人实验正在进行中。
  - GPT-6 Astra 读取预训练的机器人策略的权重，并通过编辑 65 个Token 嵌入行来修复一类指令故障。

#### 3. [gogoymh/auto-ontology-mcp](https://github.com/gogoymh/auto-ontology-mcp)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ★ 580 · E2_early_breakout
- **概述**：NVIDIA Auto Ontology 的语义层和个人知识库作为 Claude、ChatGPT 和其他 MCP 客户端的 MCP 服务器。
- **核心与特点**：
  - Auto Ontology MCP (\`auto-ontology-mcp\`) 将 NVIDIA Auto Ontology 的语义层带到任何 MCP 客户端，以实现两项工作
  - 它根据 Apache License 2.0 “按原样”提供，不提供任何形式的保证。使用它的风险由您自行承担。

#### 4. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 534 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 5. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 534 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 6. [jackulau/coding.sh](https://github.com/jackulau/coding.sh)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 423 · E2_early_breakout
- **概述**：AI Agent 的开源、本地优先可观察性和评估。
- **核心与特点**：
  - 看看 Claude Code、Codex、Cursor 和其他人做了什么以及花费了多少。
  - coding.sh 记录您的 AI Agent所做的事情：每次提示、模型调用、工具调用、文件更改及其成本。
  - \`coding.sh init --proxy\` 通过记录每个的本地 API 代理路由 Claude Code 和 Codex

#### 7. [FutureMLS-Lab/FlashStates](https://github.com/FutureMLS-Lab/FlashStates)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 415 · E2_early_breakout
- **概述**：为代理 LLM 推理解锁灵活的混合状态管理。
- **核心与特点**：
  - FlashStates 的 vLLM（FutureMLS-Lab/vllm、vLLM v0.33.0）和
  - 官方上的 GLM-5.3-Flash NVFP4、Qwen3.8-Flash-Next FP8 和 Nemotron 3 Super FP8 的 B200 镜像
  - 官方“vllm/vllm-openai:kimi-k31-cu134”映像上的 Kimi-K3.1-Pro 的 GB300 映像，带有 FlashStates 的 vLLM

#### 8. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 191 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 9. [hugging-apps/inkling-2-mini-3d-coder](https://huggingface.co/spaces/hugging-apps/inkling-2-mini-3d-coder)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 46 likes · E2_early_breakout
- **概述**：描述 3D 场景和 ccore/Inkling-2-Mini-3D-Coder — LoRA。
- **核心与特点**：
  - Thinkingmachines/Inkling-2-Mini 的微调 — 写了一个
  - 在 llama.cpp 上运行 Q8_0 GGUF（为 Blackwell ZeroGPU 切片构建的 llama-cpp-python 0.3.38 CUDA 轮，来自
  - ehzawad/Inkling-2-Mini-GGUF-Chat)，带有模型卡

#### 10. [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 160 · E2_early_breakout
- **概述**：AWS 上用于汽车索赔裁决的全栈多 Agent AI。
- **核心与特点**：
  - Bedrock、Strands 代理、QLoRA、RAG、MCP、AgentCore 内存、护栏、人类循环。
  - 当汽车损坏时，保险公司的索赔理算员（检查索赔的人）决定支付什么。

#### 11. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 159 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - 用于浏览器自动化的 Playwright MCP 服务器，具有 11 个工具（2,443 个模式令牌，或 1,714 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 12. [Aryan95614/anvil-rt](https://github.com/Aryan95614/anvil-rt)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `horizon` · ★ 154 · E2_early_breakout · 🏭 制造 `61`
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
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 基础大模型与推理 / 端侧大模型与本地推理` · `horizon` · ★ 112 · E2_early_breakout
- **概述**：基于硬件的模型架构设计原则、MoE 协同设计模式、低精度数值以及用于在 Google Cloud TPU 上进行训练和服务的并行性指南。
- **核心与特点**：
  - Google 从头开始设计 TPU，以提高机器学习效率和总体拥有成本 (TCO) 的性能、交易……
  - 单页指南：\`docs/guide.md\`
  - 这本生活指南提供了实用的、基于硬件的架构设计原则、专家混合 (MoE) 协同设计模式……

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 143 条 · 精选 Top 5）

#### 1. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +172.0/天 (实测48h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 2. [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- **信号指标**：热度 `76.0` · 分级 `track` · +65.0/天 (实测48h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 视觉语言理解：对图像和视频理解的本机支持，从 STEM 图表和文档到小时级视频。
  - Qwen3.8-27B具有以下增强功能

#### 3. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 4. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **信号指标**：热度 `76.0` · 分级 `track` · -11.5/天 (净下降)
- **概述**：Inkling 2 Mini 是一种通用多模态模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 5. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `75.8` · 分级 `track` · +104.0/天 (实测48h)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 🤖 AI Agent 与 AI 编程工程（匹配 130 条 · 精选 Top 5）

#### 1. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行栈 / 框架：gradio
  - 关键能力标签：gradio, mcp server

#### 2. [mattpocock/skills](https://github.com/mattpocock/skills)
- **信号指标**：热度 `75.0` · 分级 `track` · +1125 stars/24h (GH Trending)
- **概述**：真正工程师的技能。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 软件工程基础知识比以往任何时候都更加重要。
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）

#### 3. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `74.9` · 分级 `track` · +535.5/天 (实测48h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - Install from a local checkout
  - 将工作分解为小任务（每个任务 2-5 分钟）。

#### 4. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `71.7` · 分级 `track` · +62.5/天 (实测48h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.5` · 分级 `track` · +1858 stars/24h (GH Trending)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 👁️ 工业视觉、多模态与语音（匹配 81 条 · 精选 Top 5）

#### 1. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +202.0/天 (实测48h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 2. [facebook/sam-3d-body-dinov3](https://huggingface.co/facebook/sam-3d-body-dinov3)
- **信号指标**：热度 `76.0` · 分级 `track` · +90.0/天 (实测48h)
- **概述**：Trending Hugging Face open-weight AI model.
- **核心与特点**：
  - 运行栈 / 框架：sam-3d-body
  - 关键能力标签：sam 3d body, sam 3d, 3d human mesh recovery, human pose estimation

#### 3. [facebook/sam3](https://huggingface.co/facebook/sam3)
- **信号指标**：热度 `76.0` · 分级 `track` · +74.5/天 (实测48h)
- **概述**：Trending Hugging Face open-weight AI model for mask generation.
- **核心与特点**：
  - 核心任务：mask generation
  - 运行栈 / 框架：transformers
  - 关键能力标签：transformers, sam3_video, feature extraction, sam3

#### 4. [black-forest-labs/flux-3-image-klein-comfy](https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy)
- **信号指标**：热度 `76.0` · 分级 `track` · +69.5/天 (实测48h)
- **概述**：用于图像到图像的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to image
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单文件、comfyui、图像生成、图像编辑

#### 5. [Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- **信号指标**：热度 `76.0` · 分级 `track` · +65.0/天 (实测48h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 视觉语言理解：对图像和视频理解的本机支持，从 STEM 图表和文档到小时级视频。
  - Qwen3.8-27B具有以下增强功能

#### 📊 机器学习与科学智能（匹配 51 条 · 精选 Top 5）

#### 1. [LiteCa: Memory-Efficient Feature Caching for Diffusion Acceleration](https://arxiv.org/abs/2612.06318)
- **信号指标**：热度 `52.6` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：特征缓存通过跨时间步重用中间特征来加速扩散变压器（DiT）。
- **核心与特点**：
  - 然而，存储模块级功能及其历史状态会带来大量的高速缓存内存开销。
  - 为了解决这个问题，我们提出了LiteCa，一种免训练、即插即用、内存高效的特征缓存框架。
  - 我们进一步引入测试时校正来提高发电质量，而不改变原来的预测方法。

#### 2. [CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning](https://arxiv.org/abs/2611.40817)
- **信号指标**：热度 `49.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：前沿大语言模型(LLM)越来越多地通过编写和执行代码来解决复杂的任务，这就提出了如何在同一介质中表示视觉输入的问题。
- **核心与特点**：
  - 受 DINO 的启发，我们的方法使用观察到渲染的一致性作为 2D 和 3D 图像和视频的一般学习原则。
  - 统一的工具执行和渲染 SVG、HTML、Three.js、Blender 和动画程序，在执行的同时返回视觉渲染…
  - 在 6 个图像到代码和视频到代码基准测试中，CodingDINO 可以与 Opus 5.5 和 GPT-6 Astra 等前沿大语言模型(LLM)相媲美，在 10 个基准测试中排名第一。

#### 3. [The TorchTPU Book: A Free Guide to PyTorch on Cloud TPU, With Numbers You Can Check](https://dev.to/gde/the-torchtpu-book-a-free-guide-to-pytorch-on-cloud-tpu-with-numbers-you-can-check-28cj)
- **信号指标**：热度 `47.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：TorchTPU 书籍是一本免费的在线书籍，供 PyTorch 工程师将真实模型从 CUDA 迁移到云端…。
- **核心与特点**：
  - 标记为 pytorch、tpu、机器学习、googlecloud。
  - TorchTPU 是 Google Cloud TPU 的开源原生 PyTorch 后端，由 Google 与 Meta 的 PyTorch 团队共同构建。
  - 您将 torch.device(&quot;cuda&quot;) 更改为 torch.device(&quot;tpu&quot;) 并将 backend=&quot;nccl&quot; 更改为 backend=&quot;tpu_dist&quot;。

#### 4. [TorchTPU Performance: Execution Modes, XProf and Pallas Kernels](https://dev.to/gde/torchtpu-performance-execution-modes-xprof-and-pallas-kernels-5995)
- **信号指标**：热度 `43.4` · 分级 `track` · 增速待积累 (unknown)
- **概述**：首先构建 TPU 心理模型（图块、功能图、延迟管道、缓存层、MXU…。
- **核心与特点**：
  - 标记为 pytorch、tpu、机器学习、性能。
  - 系列：由五部分组成的实践系列，供 PyTorch 工程师使用 TorchTPU 将实际工作负载转移到 Cloud TPU v6e (Trillium) 和 v7x (Ironwood) 上。
  - 第 1 部分构建心理模型（执行模式、内存、分析、内核）。

#### 5. [NetHack+: A Configurable Environment for Long-Horizon Agent Research](https://arxiv.org/abs/2612.06161)
- **信号指标**：热度 `42.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：NetHack remains a challenging benchmark for long-horizon decision-making despite extensive research employing reinforcement learning, imitation learning, and language-model agents.
- **核心与特点**：特点：标签 cs.CL, reinforcement learning, imitation learning, language-model agents，多源共振（arxiv/huggingface）。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 59 条 · 精选 Top 5）

#### 1. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `75.8` · 分级 `track` · +104.0/天 (实测48h)
- **概述**：Read our How to Run Inkling-2-Mini Guide。
- **核心与特点**：
  - 避免在没有额外微调的情况下在医疗、法律或安全关键决策等领域部署 Inkling 2 Mini…
  - 注意力是局部层和全局层的混合体。
  - 本地表演。对本地运行时中的循环模型的支持是新的，并且速度因运行时和硬件而异。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `75.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `71.7` · 分级 `track` · +62.5/天 (实测48h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 4. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `69.7` · 分级 `track` · +230.0/天 (实测48h)
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 5. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `66.6` · 分级 `track` · +181 stars/24h (GH Trending)
- **概述**：用于运行和训练大语言模型(LLM)和扩散模型的本地 UI。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、MiniMax-H3、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 🗄️ 数据工程、数据库与知识检索（匹配 30 条 · 精选 Top 5）

#### 1. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.4` · 分级 `track` · +501.5/天 (实测48h)
- **概述**：Firecrawl 是让您的AI Agent变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。 One binary on your own machine. Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud adds search and Alexandria.

#### 2. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.7` · 分级 `track` · +171.0/天 (实测48h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时完成

#### 3. [prisma/orm](https://github.com/prisma/orm)
- **信号指标**：热度 `63.5` · 分级 `track` · +103 stars/7d (14.7/天)
- **概述**：Prisma ORM：使用人类可读的查询而不是 SQL 来使用 TypeScript 编写应用程序。
- **核心与特点**：
  - 在 Prisma Postgres 上托管您的数据库，在 Prisma Compute 上托管您的应用程序。
  - 8.0版本发布后维护十八个月；支持的版本说明了其涵盖的内容。
  - “prisma-8”技能的反馈流程会起草结构化的 GitHub 问题或为您提供用于实时问答的 Prisma Discord 链接。

#### 4. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：热度 `63.2` · 分级 `track` · +72.5/天 (实测48h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 5. [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **信号指标**：热度 `63.0` · 分级 `track` · +354 stars/7d (50.6/天)
- **概述**：DuckDB是一个高性能分析数据库系统。
- **核心与特点**：
  - DuckDB 直接从本地磁盘或远程读取和写入各种文件格式，包括 CSV、Parquet、JSON 和 Excel…
  - 要测试性能，您可以运行“BUILD_BENCHMARK=1 BUILD_TPCH=1 make”，然后通过…从根目录执行多个标准基准测试。
  - 基准测试的详细信息请参阅我们的基准测试指南。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 109 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.5` · 分级 `track` · +1858 stars/24h (GH Trending)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.5` · 分级 `track` · +175.5/天 (实测48h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 3. [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio)
- **信号指标**：热度 `69.1` · 分级 `track` · +756 stars/24h (GH Trending)
- **概述**：VoiceStudio 是开源、完全本地化的 ElevenLabs 替代品。
- **核心与特点**：
  - 646 种语言的语音克隆、语音设计、视频配音、听写、转录和有声读物创作。
  - 听写和转录 - 浮动听写小部件和本地转录

#### 4. [Wax: A User-Friendly Syntax for WebAssembly](https://lobste.rs/s/qdmolf)
- **信号指标**：热度 `67.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Wax 是一种类似于 Rust 的 WebAssembly 语法，具有 OCaml 工具链，可以在 Wax、WAT 和二进制 Wasm 之间进行各个方向的转换。
- **核心与特点**：
  - wasm_of_ocaml（与 js_of_ocaml 一起开发的 OCaml 到 WebAssembly 编译器）的运行时由近 27,000 行 WebAssembly 编写…
  - 它是编译 OCaml 代码调用的原语库，用于字符串、多态比较、散列、编组和效果…
  - 我们在 2025 年使 wasm_of_ocaml 更快的工作已在之前的文章中描述。

#### 5. [1.1.1.1 is a palindrome](https://lobste.rs/s/fyhs2z)
- **信号指标**：热度 `67.1` · 分级 `track` · +15.0/天 (实测48h)
- **概述**：关于字节顺序、糟糕的测试装置和我发送到 pop!_os 的错误。
- **核心与特点**：
  - 我非常幸运能够维护 nmrs，一个用于通过 d-bus 与网络管理器通信的 Rust 库。
  - 今年 7 月，它成为 pop!_os 上宇宙设置的网络后端。
  - 合并后没多久，就有人开了这个issue

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 57 条 · 精选 Top 5）

#### 1. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：制造相关 `30` · 热度 `71.7` · 分级 `track` · +62.5/天 (实测48h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `65.5` · 分级 `track` · 增速待积累 (unknown)
- **概述**：2026 年 12 月 5 日更新。
- **核心与特点**：
  - 我们在 20 个英文有害提示和 20 个安全 XSTest 提示上测试了每个版本。
  - 所有 40 个响应均已到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 3. [ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `64.0` · 分级 `track` · +49.5/天 (实测48h)
- **概述**：This repository provides GGUF quantizations of Inkling-2-Mini at four sizes: IQ2_S (2.75 bits per weight), Q2_K_XL (3.00), IQ3_XXS (3.25) and IQ3_S (3.50).
- **核心与特点**：
  - 因此，量化嵌入将使下载量减少约 0.7 GB，并且不释放 VRAM。
  - \`token_embd.weight\`（201,024 x 2304 权重，0.93 GB）在每个构建中存储在 BF16 中，即它在已发布检查点中的精度。
  - 原因是 llama.cpp 保存它的地方

#### 4. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：制造相关 `30` · 热度 `63.2` · 分级 `track` · +72.5/天 (实测48h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 5. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `59.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 54 | 13534 | 54 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 7557 | 35 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 56 | 9531 | 56 rising repos |
| `github_trending` | `github` | `ok` | 100 | 21225 | 100 repos across 10 pages |
| `hackernews` | `hackernews` | `error` | 0 | 25657 | front_page: ReadTimeout: The read operation timed out; recent: deadline exceeded |
| `huggingface_models` | `huggingface` | `ok` | 40 | 1011 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1418 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 990 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 21 | 1034 | 21 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 24421 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
