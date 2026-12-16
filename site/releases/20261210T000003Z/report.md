# TechPulse Radar 技术情报日报 (2026-12-10)

- **Run ID**: `20261210T000003Z`
- **基准时间 (UTC)**: `2026-12-10T00:00:03.580006+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 626 条
- **有效公开信号**: 626 条（制造/物理AI ≥30 分: 40 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 110 条 · LLM增强 0 条 · 中文翻译 129 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-10 技术情报雷达：覆盖 626 条公开技术信号**

- 增长最快 Top1：stablyai/orca（+2936.0/天 (实测24h)）
- 高关注 Top1：Qwen/Qwen4-35B-A3B（热度 76.0）
- 最新发布 Top1：ARLOG turns AutoStore ports into 24/7 automated picking stations（发布 12-09 23:29 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 40 项，重点关注：VLA-HIL: Hardware-Aware Closed-Loop Evaluation of VLA Policies on Embedded Platforms、opensetlabs/openset-llm、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [ARLOG turns AutoStore ports into 24/7 automated picking stations](https://therobotreport.com/arlog-turns-autostore-ports-into-24-7-automated-picking-stations)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 30 · 发布 12-09 23:29 UTC
- **概述**：ARLOG 推出了人工智能视觉机器人分拣系统，可将 AutoStore 端口变成各种仓库货物的连续自动化站。
- **核心与特点**：
  - ARLOG 在 AutoStore 端口中安装协作机器人手臂，从库存中挑选客户订单的商品。 \|图片来源：ARLOG
  - 总部位于丹麦欧登塞的仓库自动化提供商 ARLOG 推出了一款机器人拣选平台，可将 AutoStore 端口转换为…
  - ARLOG 结合了人工智能视觉、自动工具更换和用于零件分离的机械臂，设计了超越手动站的系统……

#### 2. [CNCF Announces KubeCon + CloudNativeCon Europe 2027 Schedule](https://cncf.io/announcements/2026/12/09/cncf-announces-kubecon-cloudnativecon-europe-2027-schedule)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-09 23:16 UTC
- **概述**：旗舰活动将于 3 月 15 日至 18 日在巴塞罗那回归，包括十多个主题，涉及自主 Agent运营、人工智能推理经济学、主权云基础设施……。
- **核心与特点**：
  - 西班牙巴塞罗那，2026 年 12 月 9 日 – 云原生计算基金会® (CNCF®)，为云原生构建可持续的生态系统……
  - 该会议汇集了社区维护者、开发人员和企业架构师，以应对扩展的运营挑战……
  - “代理正在快速行动，CNCF 社区正在帮助团队适应，同时又不失去对真正重要的事情的关注：资源限制……

#### 3. [fiendpelicanmarch/OllamaDesktop](https://github.com/fiendpelicanmarch/OllamaDesktop)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 592 · 发布 12-09 23:12 UTC
- **概述**：Ollama 的 Windows 桌面界面，具有本地 LLM 聊天、模型管理、对话历史记录和便携式模式。
- **核心与特点**：
  - OllamaDesktop 是一个本机 Windows 应用程序，为 Ollama 提供了现代化的图形界面。
  - 支持多个独立聊天
  - 模型推理完全通过 Ollama 在本地机器上进行。

#### 4. [Google AI Ultra plan in eligible coding agents](https://news.ycombinator.com/item?id=50830140)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · HN 23 pts · 发布 12-09 22:38 UTC
- **概述**：使用您的 Google AI Ultra 计划在 OpenCode 和 Amp 等编程 Agent中运行 Gemini 4 模型，无需 API 密钥。
- **核心与特点**：
  - 从今天开始，在新的试点中，Google AI Ultra 订阅者将获得单独的每月津贴，可以直接在 Amp、fx 内尝试 Gemini 4 模型…
  - 谷歌 DeepMind 技术人员成员
  - 您的浏览器不支持音频元素。

#### 5. [Olo – A whole desktop for Linux, in the spirit of BeOS](https://news.ycombinator.com/item?id=50829167)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 134 pts · 发布 12-09 21:29 UTC
- **概述**：Olo 是一个完整的 Linux 桌面，从 Wayland 窗口服务器到两打应用程序，在一个共享套件上用 Rust 编写。
- **核心与特点**：
  - 快速、轻便、经过测量，专为人类及其AI Agent而设计。
  - Olo 保留了 BeOS 的正确之处，并添加了 2026 年工作所需的内容：用于编程 Agent及其运行的机器的地方、七种平铺布局……
  - 整个桌面，只有一半大小。

#### 6. [How much water and electricity does AI use?](https://news.ycombinator.com/item?id=50828791)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 120 pts · 发布 12-09 21:02 UTC
- **概述**：新研究估计了用于回答 ChatGPT 和 Codex 查询的能源、水和排放量。
- **核心与特点**：
  - 探索研究结果、方法和局限性。
  - 自从我们四年前推出 ChatGPT 以来，人们一直想知道人工智能需要多少水和电力才能回答问题。
  - 早期，一些估计表明生成一封 100 字的电子邮件相当于一瓶水 ⁠（在新窗口中打开）…

#### 7. [Open-sourcing the new security-audit skill: Built from the bugs we found and the ones we missed](https://blog.cloudflare.com/new-security-audit-skill)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-09 20:27 UTC
- **概述**：我们的开源安全审计技能有了新版本。
- **核心与特点**：
  - 它可以发现其他开源工具遗漏的错误，可以在任何现代前沿模型上运行，并且是根据我们在查找错误中学到的一切构建的……
  - 每个安全团队都在竞相抢在人工智能辅助攻击者之前发现并修复漏洞。
  - 此后，它已成为 GitHub 上星级最高的安全技能，拥有超过 80,000 颗星，因此我们认为是时候回报大家的厚爱并分享…

#### 8. [Inside Neuralink’s brain-controlled robot arm](https://therobotreport.com/inside-neuralinks-brain-controlled-robot-arm)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-09 19:41 UTC
- **概述**：感恩节期间，Neuralink 用户能够使用该公司的技术独立控制机械臂。
- **核心与特点**：
  - Neuralink 本周宣布，其脑机接口 (BCI) N1 植入物的用户可以独立控制机器人手臂。
  - Neuralink 的 BCI 是一种植入运动皮层的植入物，运动皮层是控制运动的大脑区域。
  - 当有人想要触及或抓住某物时，N1 植入物会记录信号，然后将它们实时转换为移动命令……

#### 9. [OpenCV 5.1: GPU inference on the new DNN engine, NumPy-style broadcasting and a 3D toolkit](https://opencv.org/opencv-5-1-gpu-inference-on-the-new-dnn-engine-numpy-style-broadcasting-and-a-3d-toolkit)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `watch` · 频道匹配 45 · 发布 12-09 18:44 UTC
- **概述**：OpenCV 5.1.0于2026年11月6日发布，是5.x系列的第一个功能更新。
- **核心与特点**：
  - 它完成了5.0开始的DNN引擎过渡，将广播和N维数组操作带到核心模块，并添加了一组新的…
  - 更改来自主开源仓库的 174 名贡献者和 15 名贡献者

#### 10. [Rewriting The Vision Stack – OpenCV Live! 235](https://opencv.org/rewriting-the-vision-stack-opencv-live-235)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / AI Agent 与 AI 编程工程` · `watch` · 频道匹配 83 · 发布 12-09 18:32 UTC
- **概述**：每个计算机视觉应用程序都构建在三层之上：模型、应用程序逻辑和底层基础设施。
- **核心与特点**：
  - 每一层都需要时间，并且大部分工作都会针对每个新用例进行重建。
  - 在这个 60 分钟的 OpenCV 课程中，Viso 团队着眼于

#### 11. [Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges](https://news.ycombinator.com/item?id=50826435)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 271 pts · 发布 12-09 18:24 UTC
- **概述**：Kimi K3.1 Pro 在我们新的赛博靶场上的性能与 Claude Mythos 5 的性能相匹配，这是第一个达到此能力水平的开放重量模型。
- **核心与特点**：
  - AISI 跟踪最有能力的开放权重模型（发布权重的模型，以便任何人都可以下载、运行和修改它们）的跟踪…
  - 7 月份，我们估计这一差距为 4-7 个月，低于 2025 年大部分时间的 6-10 个月。
  - 开放权重模型带来了真正的好处，包括私有托管、针对特定任务的定制、开放协作和各种人工智能……

#### 12. [Solve NCCL Communication Issues Faster with Runtime Diagnostics](https://developer.nvidia.com/blog/solve-nccl-communication-issues-faster-with-runtime-diagnostics)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 38 · 发布 12-09 18:09 UTC
- **概述**：NVIDIA 集体通信库 (NCCL) 实现了针对 NVIDIA GPU 和网络进行优化的多 GPU 和多节点通信原语。
- **核心与特点**：
  - 当应用程序在通信期间失败时，产生的错误通常会显示为 NCCL 错误。
  - NCCL 是通信堆栈的高层：它连接每个 NVIDIA GPU 并强调整个计算结构。
  - 堆栈中 NCCL 以下的错误示例可能包括 NVLink 已关闭的 GPU、网络通信问题或缺失…

#### 13. [OpenAI and Moonshot partner to introduce earlier interventions to help prevent violence-related harm](https://openai.com/index/violence-interventions-in-chatgpt)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-09 18:00 UTC
- **概述**：了解 OpenAI 和 Moonshot 如何通过聊天内警告和临时帐户暂停来加强 ChatGPT 保障措施，以帮助防止与暴力相关的伤害。
- **核心与特点**：
  - 人们使用 ChatGPT 来查找信息、思考问题并完成工作。
  - 我们正在继续建立保障措施，以更好地考虑这些广泛对话的背景，并帮助我们做出更多回应……
  - 今天，我们将分享有关 ChatGPT 中新干预措施的详细信息，这些干预措施有助于尽早中断潜在有害的互动，包括聊天中的互动……

#### 14. [Enable safe agentic payments through your agent with AgentCore payments](https://aws.amazon.com/blogs/machine-learning/enable-safe-agentic-payments-through-your-agent-with-agentcore-payments)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-09 17:59 UTC
- **概述**：Amazon Bedrock AgentCore 付款为您的购物代理提供代理结帐。
- **核心与特点**：
  - 通过一个 API 在 Stripe、PayPal 和 Amazon Pay 上添加付款，并具有托管买家批准、签署的授权和内置的可观察性，因此…

#### 15. [AgentCore payments now supports agentic commerce, with Stripe, PayPal and Amazon Pay](https://aws.amazon.com/blogs/machine-learning/agentcore-payments-now-supports-agentic-commerce-with-stripe-paypal-and-amazon-pay)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-09 17:59 UTC
- **概述**：AgentCore 支付是 Amazon Bedrock AgentCore 的一项功能，现在支持代理商务。
- **核心与特点**：
  - 商家可以建立购物代理，在聊天窗口内完成销售，在推出时可以使用 Stripe、PayPal 和 Amazon Pay，而买家…

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 169,329 · +2936.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 14,762 · +1737.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开放模型
  - 免费、私有、开源：无代币成本，没有任何东西离开您的机器，Apache 2.0

#### 3. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 58,810 · +1070.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 4. [tt-a1i/archify](https://github.com/tt-a1i/archify)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 106,882 · +741.5/天 (实测48h)
- **概述**：将任何想法、计划或代码库转化为交互式图表或一页答案。
- **核心与特点**：
  - 10 种图表类型、架构诊断、故事视频和 PR 演练。
  - Claude代码、法典、光标等的特工技能。
  - 将您想要理解、计划或分享的任何内容转变为交互式视觉效果。

#### 5. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 138,132 · +623.0/天 (实测24h)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开放式大语言模型(LLM)实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 6. [RinDig/icm-architect](https://github.com/RinDig/icm-architect)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 10,576 · +567.0/天 (实测24h)
- **概述**：Agent 技能：将任何流程、想法或问题设计到 ICM 工作区（文件夹结构作为代理架构），或将现有文件夹重组为一个。
- **核心与特点**：
  - 论文：可解释的上下文方法：文件夹结构作为代理架构（Van Clief &amp; McDermott）
  - 没有 shell 的代理可以跳过它们。
  - 这些表格是它们的配方：管道、记录库、知识包（包括根据成绩单和研究构建的一个，每一个……

#### 7. [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / 工业视觉、多模态与语音 / AI Agent 与 AI 编程工程` · `track` · ★ 6,300 · +553.5/天 (实测48h)
- **概述**：适用于桌面的一体化本地 AI 工作室。
- **核心与特点**：
  - 聊天、图像和视频生成以及编程 Agent 在一个免费的开源应用程序中。
  - 无需 Docker、无需终端、无需云。
  - 本地视频长达 15 秒，保持其颜色，并在渲染时进行预览

#### 8. [thesysdev/openui](https://github.com/thesysdev/openui)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 22,063 · +544.0/天 (实测24h)
- **概述**：OpenUI 是一个全栈、与框架无关的生成式 UI 框架，围绕紧凑的流优先语言构建。
- **核心与特点**：
  - 令牌效率 - 与同等 JSON 相比，令牌数量最多减少 67%（请参阅基准）。
  - OpenUI Lang - 一种用于生成结构化 UI 的紧凑语言，专为流输出而设计。
  - 内置组件库 - 图表、表单、表格、布局等，可供使用或扩展。

#### 9. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 7513 likes · +534.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 10. [jesdga95/basalt](https://github.com/jesdga95/basalt)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `track` · ★ 5,105 · +523.0/天 (实测24h)
- **概述**：针对 NVIDIA Blackwell 优化的本地推理引擎。
- **核心与特点**：
  - 具有 AVX2 的 Linux x86-64，或具有 NVIDIA Blackwell GPU（计算能力 12.0）的 Windows 10 1903+ x64（平台）。
  - 或者 RTX Spark 笔记本电脑：Arm 上的 Windows，带有 N1X 的集成 Blackwell GPU (12.1)，从源代码 (Arm64) 构建。
  - CMake 3.24+ 和 Ninja、GCC 13+ (Linux)、Python 3.12+，以及足够的系统 RAM 供不适合 VRAM 的专家使用。

#### 11. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 端侧大模型与本地推理` · `track` · ★ 20,593 · +507.0/天 (实测24h)
- **概述**：Production-grade platform for building agentic IM bots - 生产级多平台智能机器人开发平台/ Agent、知识库编排、插件系统 / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 12. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2064 likes · +394.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 13. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 3015 likes · +318.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 14. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1290 likes · +248.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 15. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `track` · ♥ 14978 likes · +225.0/天 (实测24h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 7513 likes · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 3015 likes · 热度 76.0
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2064 likes · 热度 76.0 · 🏭 制造 `30`
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 4. [Anneal – Formal verification for Rust programs in Lean 4](https://news.ycombinator.com/item?id=50818064)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `track` · HN 741 pts · 热度 76.0
- **概述**：Anneal 是 Rust 的形式验证者。
- **核心与特点**：
  - 现有语义权威中的基础语义：而不是判断
  - 程序类型检查，则内存安全。\[^1\] 不安全则不然
  - \[^1\]：排除确实存在的编译器和平台错误。

#### 5. [Theta – A foundation model trained on neural network weights directly](https://news.ycombinator.com/item?id=50823377)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 基础大模型与推理` · `track` · HN 460 pts · 热度 72.8
- **概述**：Theta：神经网络的第一个基础模型，由 Weight Space Labs 开发。
- **核心与特点**：
  - 在所有 50,000 次训练中，94% 的情况下，Theta 潜在空间中模型的最近邻居来自同一域（文本、视觉、音频……）…
  - 将 ResNet-50 压缩 2 倍，对其进行解码、优化。
  - 仅 10 个潜在空间细化步骤后，67.4% 的 ImageNet top-1（原始 76.3%）

#### 6. [I Wanted to Build Something Using AI... So I Made a Ninja Game That Learns From You](https://dev.to/necoz/i-wanted-to-build-something-using-ai-so-i-made-a-ninja-game-that-learns-from-you-2dpn)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 139 reactions · 热度 72.0
- **概述**：哟开发者！！
- **核心与特点**：
  - 所以，几天前，我正在考虑使用人工智能来构建一些东西。

#### 7. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 136 reactions · 热度 72.0
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 8. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · ★ 200,615 · 热度 71.9
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。

#### 9. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1290 likes · 热度 71.6 · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 10. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 169,329 · 热度 70.9
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 11. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1183 likes · 热度 70.8 · 🏭 制造 `30`
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 12. [github/spec-kit](https://github.com/github/spec-kit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 154,819 · 热度 70.4
- **概述**：帮助您开始使用 SDD 或任何其他流程的工具包！
- **核心与特点**：
  - 与您的编程 Agent一起构建规范、修复错误或评估想法。
  - 从用户故事到 Pull 请求：利用 GitHub Copilot 进行工程管理（2026 年 11 月 30 日）— Dinesh Kumar 展示了 Spec Kit 工件如何…
  - “指定预设搜索”、“指定工作流程搜索”和“指定捆绑搜索”。

#### 13. [HashiCorp has identified unauthorized access to HCP Terraform](https://news.ycombinator.com/item?id=50825254)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · HN 367 pts · 热度 70.2
- **概述**：公告 ID：HCSEC-2026-64 发布日期：2026 年 12 月 7 日 更新日期：2026 年 12 月 9 日 2026 年 12 月 9 日（世界标准时间 16:13）HashiCorp 已发现 HCP Terraform 内存在未经授权的访问…。
- **核心与特点**：
  - 正在根据我们既定的事件响应流程进行调查，并已采取措施遏制该活动……
  - 自我管理和本地产品（包括 Vault、Terraform、Packer、Boundary、Consul 和 Nomad）不受未经授权的访问的影响…
  - 我们尚未发现任何对已发布的社区或企业产品版本造成损害的证据。

#### 14. [iptv-org/iptv](https://github.com/iptv-org/iptv)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 146,308 · 热度 70.1
- **概述**：来自世界各地的公开 IPTV 频道集合。
- **核心与特点**：
  - API 文档可以在 iptv-org/api 开源仓库中找到。
  - 只需将播放列表之一的链接粘贴到任何支持直播的视频播放器中，然后按_打开_。
  - 可以在 PLAYLISTS.md 文件中找到其他播放列表的链接。

#### 15. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `track` · ★ 138,427 · 热度 69.8
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 5,096 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [kairos-agi/Kairos3.2](https://huggingface.co/spaces/kairos-agi/Kairos3.2)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 工业视觉、多模态与语音` · `track` · ♥ 90 likes · E2_early_breakout · 🏭 制造 `38`
- **概述**：Kairos 3.2 的项目页面：可靠的具体代理的世界动作预训练的以可操纵性为中心的扩展。
- **核心与特点**：特点：标签 static, robotics, world-model, video-generation。

#### 3. [LiteVA: A Compact Task-Conditioned Vision-Action Policy for Real-Time Industrial Manipulation](https://arxiv.org/abs/2612.07734)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `track` · ▲ 28 upvotes · E1_research_paper · 🏭 制造 `31`
- **概述**：通用视觉-语言-动作 (VLA) 模型可扩展到数十亿个参数，以支持开放式语言基础和跨任务迁移。
- **核心与特点**：
  - We present LiteVA, a 9.54M-parameter task-conditioned vision-action policy that replaces free-form language with a canonical task ID and spends…
  - 在冷冻的 500 例 RoboTwin 2.0 套件上，LiteVA 的成功率达到 78.5%，比 SmolVLA 的 30.3% 高出 48.2 个百分点，参数减少了 47 倍。
  - 这一优势同样适用于物理工作单元：在四项现实世界的操作任务中，LiteVA 在 100 次试验中成功完成了 67 次，而在 100 次试验中，LiteVA 成功了 50 次。

#### 4. [HarnessTax: How Much Does the Harness Matter for Coding Agents?](https://arxiv.org/abs/2612.05657)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ▲ 65 upvotes · E1_research_paper
- **概述**：每个编程 Agent都在线束内运行一个模型，但我们对线束添加的内容及其哪些组件很重要缺乏原则性的理解。
- **核心与特点**：
  - 我们在四个基准上评估了三个生产工具（Claude Code、Codex、Pi）中的八个模型：SWE-bench Lite、Terminal-Bench 2.0 和 4.0…
  - 例如，在 Terminal-Bench 4.0 上使用 Claude Fable 5，Claude Code 的成本是 Pi 的 2.1 倍，并且在统计上没有可检测到的差距…
  - Pi 只有四种工具，在每个基准测试中都处于成本成功帕累托前沿。

#### 5. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 390 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 6. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 549 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 7. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 541 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 8. [anandapurva55/agentic-claims-adjudication-aws](https://github.com/anandapurva55/agentic-claims-adjudication-aws)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 283 · E2_early_breakout
- **概述**：AWS 上用于汽车索赔裁决的全栈多 Agent AI。
- **核心与特点**：
  - Bedrock、Strands 代理、QLoRA、RAG、MCP、AgentCore 内存、护栏、人类循环。
  - 当汽车损坏时，保险公司的索赔理算员（检查索赔的人）决定支付什么。

#### 9. [Tthanh2k6/turbo-browser-mcp](https://github.com/Tthanh2k6/turbo-browser-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 161 · E2_early_breakout
- **概述**：Playwright MCP 服务器旨在减少代理轮次和令牌。
- **核心与特点**：
  - 默认情况下，一键表单填写、增量快照、批处理步骤和提交防护
  - 用于浏览器自动化的 Playwright MCP 服务器，具有 11 个工具（2,443 个模式令牌，或 1,714 Token的 6 个核心工具）。
  - 到目前为止，代理基准测试对每个堆栈和任务进行了一次试验。 \`benchmarks/E2E_PLAN.md\`中的十试验协议尚未运行。

#### 10. [Aryan95614/anvil-rt](https://github.com/Aryan95614/anvil-rt)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `horizon` · ★ 161 · E2_early_breakout · 🏭 制造 `61`
- **概述**：Anvil-1：在 8GB Jetson Orin Nano、GeForce RTX 或 Mac 上，&lt;4.8GB 的物理智能 3.3B Pi0.5 VLA 策略的 Rust + CUDA / cuda-oxy 运行时间为 323.4ms。
- **核心与特点**：
  - LIBERO（普通）：\`96.0%\` vs \`97.5%\` Dev · \`95.5%\` vs \`95.5%\` 密封（\`191/200\` 平局，\`p = 1.000\`）
  - LIBERO-Plus（视觉/姿势/语言转变）：\`88.0%\` vs \`86.9%\` Dev · \`83.5%\` vs \`86.5%\` 密封

#### 11. [punit2911/Hirepanel](https://github.com/punit2911/Hirepanel)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 端侧大模型与本地推理` · `horizon` · ★ 118 · E2_early_breakout
- **概述**：多 Agent简历筛选器，其中每个分数都需要简历中经过验证的报价。
- **核心与特点**：
  - 在本地开源模型 (Ollama) 上运行。
  - 提示注入屏蔽、盲编辑、人工批准、n8n + Discord + 电子邮件自动化、MCP 服务器、FastAPI、Docker。
  - 屏幕恢复显示有证据支持的分数，阻止即时注入技巧，然后在 Discord 上提醒招聘人员，并仅在……之后才向候选人发送电子邮件。

#### 12. [hugging-apps/inkling-2-mini-3d-coder](https://huggingface.co/spaces/hugging-apps/inkling-2-mini-3d-coder)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 95 likes · E2_early_breakout
- **概述**：描述 3D 场景和 ccore/Inkling-2-Mini-3D-Coder — LoRA。
- **核心与特点**：
  - Thinkingmachines/Inkling-2-Mini 的微调 — 写了一个
  - 在 llama.cpp 上运行 Q8_0 GGUF（为 Blackwell ZeroGPU 切片构建的 llama-cpp-python 0.3.38 CUDA 轮，来自
  - ehzawad/Inkling-2-Mini-GGUF-Chat)，带有模型卡

#### 13. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1290 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 14. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 2064 likes · E2_early_breakout · 🏭 制造 `30`
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 15. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 7513 likes · E2_early_breakout
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 158 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +394.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +534.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +318.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +169.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 5. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +161.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 🤖 AI Agent 与 AI 编程工程（匹配 138 条 · 精选 Top 5）

#### 1. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · +47.0/天 (实测24h)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行栈 / 框架：gradio
  - 关键能力标签：gradio, mcp server

#### 2. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `73.5` · 分级 `track` · +127.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 3. [I built a VS Code extension to replace paid AI coding agents by exploiting free chatbots 😈](https://dev.to/necoz/i-built-a-vs-code-extension-to-replace-paid-ai-coding-agents-by-exploiting-free-chatbots-366d)
- **信号指标**：热度 `72.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：以下是AI Agent 工作时幕后发生的情况的简单介绍：您输入…。
- **核心与特点**：特点：标签 ai, opensource, productivity, agents。

#### 4. [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap)
- **信号指标**：热度 `71.0` · 分级 `track` · +51.0/天 (实测24h)
- **概述**：BFS \`bfs_head_v1_qwen_2.1\` 的头/脸交换演示。
- **核心与特点**：
  - LoRA on Qwen-Image-2.1, with an optional
  - Qwen-Image-2.1 和 Viggle Turbo LoRA 均获得 Qwen 研究许可（非商业）。
  - Viggle turbo 6-step mode.

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.9` · 分级 `track` · +2936.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 👁️ 工业视觉、多模态与语音（匹配 79 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +394.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +534.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +318.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +225.0/天 (实测24h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 5. [black-forest-labs/flux-3-image-klein-comfy](https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy)
- **信号指标**：热度 `76.0` · 分级 `track` · +173.0/天 (实测24h)
- **概述**：用于图像到图像的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to image
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单文件、comfyui、图像生成、图像编辑

#### 📊 机器学习与科学智能（匹配 54 条 · 精选 Top 5）

#### 1. [Anneal – Formal verification for Rust programs in Lean 4](https://news.ycombinator.com/item?id=50818064)
- **信号指标**：热度 `76.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Anneal 是 Rust 的形式验证者。
- **核心与特点**：
  - 现有语义权威中的基础语义：而不是判断
  - 程序类型检查，则内存安全。\[^1\] 不安全则不然
  - \[^1\]：排除确实存在的编译器和平台错误。

#### 2. [Theta – A foundation model trained on neural network weights directly](https://news.ycombinator.com/item?id=50823377)
- **信号指标**：热度 `72.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Theta：神经网络的第一个基础模型，由 Weight Space Labs 开发。
- **核心与特点**：
  - 在所有 50,000 次训练中，94% 的情况下，Theta 潜在空间中模型的最近邻居来自同一域（文本、视觉、音频……）…
  - 将 ResNet-50 压缩 2 倍，对其进行解码、优化。
  - 仅 10 个潜在空间细化步骤后，67.4% 的 ImageNet top-1（原始 76.3%）

#### 3. [WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On](https://arxiv.org/abs/2612.13700)
- **信号指标**：热度 `63.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：除了低延迟和高保真服装渲染之外，流式虚拟试穿框架还需要对用户服装交互进行建模（例如，打开夹克、提起引擎盖），以更好地反映人们如何试穿……。
- **核心与特点**：
  - 在这项工作中，我们展示了 WearAct，一个流式、高质量、交互式试穿框架。
  - 首先，我们开发了一个高效的管道，用于构建由源视频、服装图像和目标视频组成的训练三元组……
  - 我们还推出了 WearAct-Bench，这是一个衡量服装保真度、长期一致性和交互正确性的基准。

#### 4. [GensPI/Vidu-S3](https://huggingface.co/GensPI/Vidu-S3)
- **信号指标**：热度 `61.5` · 分级 `track` · +176.0/天 (实测24h)
- **概述**：在Studio中，S3-Director可以为Avatar提供驾驶语音和视频提示。
- **核心与特点**：
  - Vidu S3 offers two real-time video models.
  - 实时 1080p。两种型号都可以在多个消费级 GPU 上传输 1080p 视频。请参阅推理设置的技术报告。
  - Both also support offline inference.

#### 5. [OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents](https://arxiv.org/abs/2612.13675)
- **信号指标**：热度 `61.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：随着基于基础模型构建的代理承担复杂的交互任务，从有限数量的环境交互中获得更多的监督对于此类代理的强化学习（RL）变得非常重要。
- **核心与特点**：
  - 在每次策略更新迭代中，OSCP 重用当前策略收集的部署，从成功的策略中提取与任务相关的状态更改…
  - 共享策略模型学习通过与 RL 联合优化的自回归交叉熵损失来预测这些目标……
  - 借助 Qwen2.5-7B-Instruct，OSCP 在 ALFWorld 上的平均任务成功率达到 84.6%，在 WebShop 上达到 73.9%，比 GRPO 分别高出 9.5 和 5.8…

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 69 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +394.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +318.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：热度 `73.5` · 分级 `track` · +127.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 4. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `71.6` · 分级 `track` · +248.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 5. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `70.8` · 分级 `track` · +205.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 🗄️ 数据工程、数据库与知识检索（匹配 28 条 · 精选 Top 5）

#### 1. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **信号指标**：热度 `71.9` · 分级 `track` · +156.8/天 (实测144h)
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个“cu_endpoint”通过自动分析器路由处理文档、图像、音频和视频。

#### 2. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：热度 `69.4` · 分级 `track` · +191.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

#### 3. [volcengine/OpenViking](https://github.com/volcengine/OpenViking)
- **信号指标**：热度 `62.9` · 分级 `track` · +51 stars/24h (GH Trending)
- **概述**：AI Agent 的自我进化上下文数据库。
- **核心与特点**：
  - 统一代理记忆、知识 RAG 和技能。
  - OpenViking 通过了 600 个任务中的 475 个（79.2%），比 Hermes 的内置内存（394 个，65.7%）多了 81 个。
  - 将语义搜索范围限定为项目或内存子树，而不是扫描平面向量池。

#### 4. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `61.7` · 分级 `track` · +114 stars/24h (GH Trending)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 5. [replit/datacat](https://github.com/replit/datacat)
- **信号指标**：热度 `38.9` · 分级 `track` · +11.0/天 (实测24h)
- **概述**：自托管可观察性：指标、日志、分布式跟踪、仪表板、基础设施。
- **核心与特点**：
  - 将数据存储在 PostgreSQL 或 ClickHouse 中。
  - 接受 OpenTelemetry 数据
  - 组织、本地帐户、一次性邀请、API/应用程序密钥

#### 🖥️ 软件工程、桌面端与基础设施（匹配 126 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `70.9` · 分级 `track` · +2936.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [HashiCorp has identified unauthorized access to HCP Terraform](https://news.ycombinator.com/item?id=50825254)
- **信号指标**：热度 `70.2` · 分级 `track` · 增速待积累 (unknown)
- **概述**：公告 ID：HCSEC-2026-64 发布日期：2026 年 12 月 7 日 更新日期：2026 年 12 月 9 日 2026 年 12 月 9 日（世界标准时间 16:13）HashiCorp 已发现 HCP Terraform 内存在未经授权的访问…。
- **核心与特点**：
  - 正在根据我们既定的事件响应流程进行调查，并已采取措施遏制该活动……
  - 自我管理和本地产品（包括 Vault、Terraform、Packer、Boundary、Consul 和 Nomad）不受未经授权的访问的影响…
  - 我们尚未发现任何对已发布的社区或企业产品版本造成损害的证据。

#### 3. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.6` · 分级 `track` · +205.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 4. [Armil: Verifiable Recursive Self-Improvement of AI Infrastructure](https://arxiv.org/abs/2612.11567)
- **信号指标**：热度 `67.5` · 分级 `track` · 增速待积累 (unknown)
- **概述**：独立验证并自动促进语言模型对其自身执行堆栈的自我优化的系统可以防止无声的数字错误并安全地复合速度改进……。
- **核心与特点**：特点：标签 large language models, kernels, runtimes, self-hosted optimizer，关联代码仓 intosyn/aritheia。

#### 5. [koala73/worldmonitor](https://github.com/koala73/worldmonitor)
- **信号指标**：热度 `67.3` · 分级 `track` · +165.0/天 (实测24h)
- **概述**：开源实时全球情报仪表板、REST API 和 MCP 服务器。
- **核心与特点**：
  - 实时地缘政治、冲突、航运瓶颈、市场和国家风险。
  - 实时全球情报仪表板 - 统一的人工智能驱动的新闻聚合、地缘政治监控和基础设施跟踪…
  - 本地 AI — 使用 Ollama 运行所有内容，无需 API 密钥

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 59 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `76.0` · 分级 `track` · +394.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **信号指标**：制造相关 `30` · 热度 `73.5` · 分级 `track` · +127.0/天 (实测24h)
- **概述**：为代理构建的 27B 三元模型，适用于 llama.cpp（CUDA、Metal、CPU）。
- **核心与特点**：
  - Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
  - 多令牌预测 (MTP) 变体：MTP 变体包括草稿头，可将 NVIDIA GPU 上的解码速度提高 1.5–1.8 倍
  - 90% of FP16 on agentic coding, up from 63% for Bonsai 2: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to 27.0…

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `71.6` · 分级 `track` · +248.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 4. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `70.8` · 分级 `track` · +205.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 5. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：制造相关 `30` · 热度 `69.4` · 分级 `track` · +191.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 54 | 13419 | 54 papers (5 cats) |
| `devto` | `devto` | `ok` | 33 | 7707 | 33 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 56 | 10235 | 56 rising repos |
| `github_trending` | `github` | `ok` | 108 | 20652 | 108 repos across 10 pages |
| `hackernews` | `hackernews` | `partial` | 30 | 20948 | recent: FetchTimeoutError: Source deadline exceeded for https://hn.algolia.com/api/v1/search_by_date |
| `huggingface_models` | `huggingface` | `ok` | 40 | 1098 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1418 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 1032 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 19 | 1104 | 19 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 26254 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
