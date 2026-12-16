# TechPulse Radar 技术情报日报 (2026-12-15)

- **Run ID**: `20261215T000002Z`
- **基准时间 (UTC)**: `2026-12-15T00:00:02.322211+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 699 条
- **有效公开信号**: 699 条（制造/物理AI ≥30 分: 13 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 86 条 · LLM增强 0 条 · 中文翻译 462 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-15 技术情报雷达：覆盖 699 条公开技术信号**

- 增长最快 Top1：rokartur/rscode（+3715.0/天 (实测24h)）
- 高关注 Top1：No home（热度 88.0）
- 最新发布 Top1：ggml-org/llama.cpp 发布 b13298（发布 12-15 00:00 UTC）
- 未来前沿 Top1：SteelmanLabs/Dexter-1-0.8B（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 13 项，重点关注：New Palletizing/Depalletizing and Truck Unloading Systems、LiveSpace: Online Spatial Memory and Real-Time Reasoning for Streaming Spatial Intelligence、Enable Reasoning-Based Robotic Navigation with NVIDIA Alpamayo。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [ggml-org/llama.cpp 发布 b13298](https://github.com/ggml-org/llama.cpp/releases/tag/b13298)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `watch` · 频道匹配 100 · 发布 12-15 00:00 UTC
- **概述**：模型：qwen35/qwen35moe：将 inp_out_ids 作物移到最后一层中的 wo 之前（#34046）将最后一层的 ggml_get_rows(…, inp_out_ids) 作物推进到紧随…之后运行。
- **核心与特点**：
  - sigmoid、mul 和 wo 严格按行操作，不会混合位置或接触 KV 缓存，因此在数学上推进作物……
  - Qcur_full 和 attn_pregate 不被裁剪（需要所有位置的 K/V）。
  - 当 MTP 处于活动状态时，crop_before_nextn 为 false，因此这是一个无操作。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

#### 2. [pydantic/pydantic-ai 发布 CLAI2 bleeding](https://github.com/pydantic/pydantic-ai/releases/tag/clai2-bleeding)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 75 · 发布 12-14 23:59 UTC
- **概述**：Sdists 在 CLAI 前沿尝鲜(bleeding)发布通道上从 main for /update 重建。
- **核心与特点**：
  - 不是发布。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 3. [Quoting Sarah Drasner](https://simonwillison.net/2026/Dec/14/sarah-drasner)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-14 23:01 UTC
- **概述**：人工智能改变了一切：它吸收了大量工具链和 FFI/绑定摩擦，使团队远离 WASM，同时创造了对快速、便携的巨大新需求……。
- **核心与特点**：
  - \[…\] 您不再需要 Google 规模的平台团队来关心。
  - 如果您正在构建插件系统、边缘计算、多客户端共享逻辑或用于代理生成代码的沙箱，那么 WASM 的数学原理已经发生了变化。
  - 如果你几年前就注销了它，那么值得重新审视一下。 — Sarah Drasner，重新计算我们如何使用 WebAssembly 标签：沙箱、webAssembly
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 4. [What carries over from NGINX to Gateway API, and what comes next](https://cncf.io/blog/2026/12/14/what-carries-over-from-nginx-to-gateway-api-and-what-comes-next)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-14 21:54 UTC
- **概述**：对于许多 Kubernetes 团队来说，NGINX 多年来一直是前门。
- **核心与特点**：
  - 通常，它通过 Ingress 控制器到达那里。
  - 现在，Kubernetes 团队正在根据 CNCF 的建议探索从 Ingress API 过渡到 Gateway API，并且团队正在决定……
  - 在做出决定期间的一个常见问题是，当从基于 NGINX 的 Ingress 控制器迁移时，现有的 NGINX 知识还有多少仍然适用……
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 5. [Meet the robots helping FedEx deliver packages through the holidays](https://therobotreport.com/meet-the-robots-helping-fedex-deliver-packages-through-the-holidays)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 38 · 发布 12-14 21:06 UTC
- **概述**：除了联邦快递设施中的许多人类工人以及在这个假期期间运送包裹外，还有机器人使工作变得更加轻松。
- **核心与特点**：
  - 联邦快递正在使用人工智能驱动的机器人将包裹装卸到拖车上，甚至正在探索自动卡车运输技术，以更好地…
  - 这些机器人是联邦快递创建智能互联生态系统努力的一部分。
  - 没有任何一种技术比另一种技术更重要。
- **工程评估**：建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证。

#### 6. [MacBooks can feel what you type: read keystrokes from the built-in motion sensor](https://news.ycombinator.com/item?id=50896804)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 132 pts · 发布 12-14 20:43 UTC
- **概述**：您需要 Apple Silicon MacBook、Python 3.11+ 和 Xcode 命令行工具（\`xcode-select --install\`）。
- **核心与特点**：
  - 仅从传感器查找击键是有效的，但并不完美：在所有 12 个会话中，精确度为 75%，召回率为 76% (F1 0.76)。
  - 仅从传感器端到端，它就在相同的 42 行上读取了 39.1% 的字符（每次会话 31.8% 到 48.1%；13.5% 的单词）。
  - 在击键过程中，它确实发现，正确的键首先出现的概率为 58.0%（键盘计时相同的按键为 70.2%）：几毫秒…
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 7. [Technical Review at Oxide](https://news.ycombinator.com/item?id=50895419)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 113 pts · Lobsters +13 pts · 共振×2 · 发布 12-14 19:25 UTC
- **概述**：在 Oxide，我们希望走得更远——这意味着共同努力：通过一系列形式相互检查我们的想法，从最初阶段对想法的非正式审查，到……。
- **核心与特点**：
  - Oxide 的一个重要信念是我们的工件至关重要。
  - 免得这看起来是不言而喻的：在大语言模型(LLM)时代，谴责人工制品低于（或超出）人类审查已成为一种时尚。
  - 我们不相信这一点；我们相信代码很重要——原理图、布局、供应链、物流和……也很重要。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；获 2 个独立平台共振背书。

#### 8. [re:Invent 2026 recap: control AI costs and govern agent fleets with Amazon Bedrock, AgentCore and Strands](https://aws.amazon.com/blogs/machine-learning/reinvent-2026-recap-control-ai-costs-and-govern-agent-fleets-with-amazon-bedrock-agentcore-and-strands)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-14 18:44 UTC
- **概述**：在 re:Invent 2026 上，特工成为了讨论的中心。
- **核心与特点**：
  - AWS 首席执行官马特·加曼 (Matt Garman) 在主题演讲中将代理称为 AWS 的新超级用户。
  - 他花了很多时间研究阻碍他们通过试点阶段的因素：成本、信任和安全。
  - 这些挑战始于人工智能成本。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 9. [ggml-org/llama.cpp 发布 b13299: ggml-hrx : add elementwise ops, CONCAT and PAD (#34243)](https://github.com/ggml-org/llama.cpp/releases/tag/b13299)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `watch` · 频道匹配 75 · 发布 12-14 18:20 UTC
- **概述**：ggml-hrx：添加元素操作、CONCAT 和 PAD 将 F32 ADD、SUB、MUL、DIV、SCALE、UNARY、SWIGLU、CONCAT 和 PAD 内核添加到 HRX 后端，测试 PAD 性能形状…。
- **核心与特点**：
  - ggml-hrx：共享启动帮助程序并检查启动限制将 ggml_hrx_span、ggml_hrx_fits_i32 和 ggml_hrx_launch_strides 移至…
  - 将 x 工作组计数限制添加到架构表中，并将启动超过限制的平铺 CONCAT 报告为不受支持。
  - 合著者：Loveless gloveles@amd.com
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

#### 10. [No home](https://news.ycombinator.com/item?id=50894248)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 274 pts · Lobsters +82 pts · 共振×2 · 发布 12-14 18:15 UTC
- **概述**：电脑在这里供您使用。
- **核心与特点**：
  - 本周早些时候，我正在为客户的网站做一些设计工作。
  - 请注意，没有什么特别奇特的：我们已经完成了很多大型、庞大的探索工作，而且我在最新的……方面取得了良好的进展。
  - 至少进展不错，直到我的设计工作上出现了一个小窗口。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；获 2 个独立平台共振背书。

#### 11. [Is insurance the answer?](https://openai.com/index/is-insurance-the-answer)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-14 18:00 UTC
- **概述**：Dean Ball 探讨了保险公司如何利用独立评估来对研究实验室内前沿AI Agent失去控制的风险进行定价。
- **核心与特点**：
  - 作者注：这篇文章反映了作者自己的观点，并不一定代表 OpenAI 或其任何其他员工的观点。
  - 过去一年，随着前沿人工智能发展的风险不断上升，独立第三方技术评估的概念已经消失……
  - 但随着这一想法的日益突出，有关这一监管框架的未解答的问题也随之增加。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 12. [Meet Skydive](https://openai.com/index/meet-skydive)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN +918 pts · 共振×2 · 发布 12-14 18:00 UTC
- **概述**：Skydive 让 ChatGPT 实时查看和操作您的 Mac。
- **核心与特点**：
  - 向其提供打字或语音指令并在其工作时进行指导。
  - 以思考的速度使用你的电脑。
  - Skydive 是一个新的计算机界面，可将言语转化为行动。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；获 2 个独立平台共振背书。

#### 13. [Show HN: Grad – open-source post-training stack for developers](https://news.ycombinator.com/item?id=50893397)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 143 pts · 发布 12-14 17:25 UTC
- **概述**：将生产痕迹转化为能出色完成一项工作的小型模型。
- **核心与特点**：
  - GRPO：对同一问题生成多个答案，并强化得分高于小组平均水平的答案。
  - DAPO：针对具有混合结果的问题进行训练，并为有前途的稀有代币提供更多获得概率的空间。
  - GRPO 博士：防止长时间犯错，每个 Token都会受到较轻的惩罚。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 14. [AWS Open-Sources Tokenomics Framework to Control AI Agent Costs](https://infoq.com/news/2026/12/aws-tokenomics-agent)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 90 · 发布 12-14 17:20 UTC
- **概述**：AWS 开源了 Agent Tokenomics Framework，这是一个用于控制 Amazon Bedrock AgentCore 上多 Agent应用程序的令牌成本的参考实现。
- **核心与特点**：
  - InfoQ 主页新闻 AWS 开源代币经济学框架来控制 AI Agent成本
  - 该框架针对团队在试点阶段、循环、重复的工具调用以及跨会话不断增长的上下文复合成本后遇到的问题……
  - 该框架将应用程序平面与控制平面分开。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 15. [Gemini Agent](https://news.ycombinator.com/item?id=50893169)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 367 pts · 发布 12-14 17:12 UTC
- **概述**：来认识一下新的双子座特工：个性化、积极主动且强大。
- **核心与特点**：
  - 获取晨间简报、委派任务并轻松保持领先地位。
  - 现在在一场连续的谈话中。
  - 把事情讲清楚，展示你用相机或屏幕看到的东西，并在后台交接任务——然后在双子座完成任务时挂断电话……
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [rokartur/rscode](https://github.com/rokartur/rscode)
- **标签 / 分级 / 依据**：`全网趋势` · `horizon` · ★ 8,400 · +3715.0/天 (实测24h)
- **概述**：Visual Studio Code，用 Rust 重建。
- **核心与特点**：
  - 相同的外观、键盘、鼠标、设置和扩展 API，根据上游源代码逐部分检查。
  - 工作台、编辑器和服务都是 Rust；扩展在 VS Code 自己的扩展主机（Bun 上）中运行不变。
  - 专为 macOS 和 Linux 构建； Windows 正在进行中。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；Apache-2.0 协议友好。

#### 2. [twobirdsfly/Hentai-Park](https://github.com/twobirdsfly/Hentai-Park)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 14,898 · +3314.0/天 (实测24h)
- **概述**：跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源。
- **核心与特点**：
  - 支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 \| Cross-platform adult content client for images
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 3. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 182,867 · +3249.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 4. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 26,131 · +2709.0/天 (实测24h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 可选的无头服务器（\`sculta-server\`）：单独的选择加入 HTTP/1.1 工作箱（，紧凑的静态二进制文件，\`
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；GPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 5. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 104,100 · +2094.0/天 (实测24h)
- **概述**：开源AI视频编辑器。
- **核心与特点**：
  - 编辑您自己的素材，或者使用 Claude Code、Codex 或免费的 Studio 应用程序创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 6. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 19,781 · +1784.0/天 (实测24h)
- **概述**：现代 Windows 任务管理器 · A modern task manager for Windows, built with Rust and GPUI Kit.
- **核心与特点**：
  - 快速、现代、信息丰富的 Windows 任务管理器
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭（ 使用说明 ）
  - 交给 AI 客户端：单击交给 AI 配置卡片中的复制指令，发送给可执行命令或编辑文件的 AI 客户端（例如编程助手），由其写入自身的 MCP 配置。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 7. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 数据工程、数据库与知识检索` · `track` · ★ 40,298 · +1269.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 8. [clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,818 · +1137.0/天 (实测24h)
- **概述**：开源、人工智能原生屏幕录像机。
- **核心与特点**：
  - 录制您的屏幕并讲话； Claude Code、Codex 和 Cursor 等AI Agent 可以获取文字记录、关键时刻和屏幕截图。
  - 当您停止时 · 观众无需帐户即可观看
  - 随处记录。 macOS、Windows、Linux（X11 上的桌面应用程序、
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 9. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 63,495 · +958.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 10. [abhinavxd/libredesk](https://github.com/abhinavxd/libredesk)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 4,945 · +771.0/天 (实测24h)
- **概述**：单个二进制文件中的开源、自托管客户支持台。
- **核心与特点**：
  - Intercom、Zendesk、Chatwoot 的轻量级替代品。
  - 实时聊天：向您的网站添加实时聊天小部件。
  - WhatsApp：通过 Meta Cloud API 连接号码。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 11. [hindsightai/hindsight](https://github.com/hindsightai/hindsight)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 73,254 · +697.0/天 (实测24h)
- **概述**：Hindsight™ 是一种Agent 记忆系统，旨在创建能够随着时间的推移进行学习的智能代理。
- **核心与特点**：
  - 每个记忆库(Per-Bank)的选择加入策略，根据 45 种模式扫描每个保留的机密和 PII，然后编辑匹配…
  - 为您的 Agent添加事后诸葛亮 — LLM Wrapper · 集成 · 编程 Agent · MCP
  - 支持代理反思客户有当前产品文档无法解答的问题的机会。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 12. [tt-a1i/archify](https://github.com/tt-a1i/archify)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 110,328 · +690.0/天 (实测24h)
- **概述**：将任何想法、计划或代码库转化为交互式图表或一页答案。
- **核心与特点**：
  - 10 种图表类型、架构诊断、故事视频和 PR 演练。
  - Claude代码、法典、光标等的特工技能。
  - 将您想要理解、计划或分享的任何内容转变为交互式视觉效果。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 13. [horizon-rust/horizon](https://github.com/horizon-rust/horizon)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 12,861 · +671.0/天 (实测24h)
- **概述**：Minecraft 26.3，用 Rust 从头开始重写。
- **核心与特点**：
  - 超越普通：地形可达 1,024 个区块、HDR、控制器支持、图形预设和动态灯光。
  - 专用服务器：高性能、低内存占用和近乎即时启动的服务器软件。请参阅服务器基准测试。
  - Windows、macOS 或 Linux：x64 或 ARM64 上的 Windows、macOS 12 或更高版本、x86-64 上的 Linux。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 14. [KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 54,049 · +667.0/天 (实测24h)
- **概述**：Shannon 是一位针对 Web 应用程序和 API 的 AI 渗透测试人员。
- **核心与特点**：
  - 它会分析您的源代码，识别攻击向量，并执行真正的漏洞利用，以在漏洞到达生产环境之前证明它们。
  - Git 工作树、运行限制和 OpenAI 网络访问检查：直接扫描工作树、调整慢速模型端点的扫描并捕获丢失的…
  - 完整运行可能需要大约 1 到 1.5 小时，并且可能会产生 LLM API 成本，具体取决于模型定价和应用程序复杂性。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 15. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 19,638 · +635.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开源权重模型
  - 免费、私有、开源：无 Token 成本，没有任何东西离开您的机器，Apache 2.0
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [No home](https://news.ycombinator.com/item?id=50894248)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 274 pts · Lobsters +82 pts · 共振×2 · 热度 88.0
- **概述**：电脑在这里供您使用。
- **核心与特点**：
  - 本周早些时候，我正在为客户的网站做一些设计工作。
  - 请注意，没有什么特别奇特的：我们已经完成了很多大型、庞大的探索工作，而且我在最新的……方面取得了良好的进展。
  - 至少进展不错，直到我的设计工作上出现了一个小窗口。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；获 2 个独立平台共振背书。

#### 2. [Technical Review at Oxide](https://news.ycombinator.com/item?id=50895419)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 113 pts · Lobsters +13 pts · 共振×2 · 热度 81.5
- **概述**：在 Oxide，我们希望走得更远——这意味着共同努力：通过一系列形式相互检查我们的想法，从最初阶段对想法的非正式审查，到……。
- **核心与特点**：
  - Oxide 的一个重要信念是我们的工件至关重要。
  - 免得这看起来是不言而喻的：在大语言模型(LLM)时代，谴责人工制品低于（或超出）人类审查已成为一种时尚。
  - 我们不相信这一点；我们相信代码很重要——原理图、布局、供应链、物流和……也很重要。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；获 2 个独立平台共振背书。

#### 3. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 9594 likes · 聚合衍生×15 · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 4. [DeepSeek-v4.1-Flash-1214](https://news.ycombinator.com/item?id=50889013)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 1804 pts · 热度 76.0
- **概述**：DeepSeek V4.1 Flash 通过英伟达 GPU 和昇腾 950DT 联合训练，现已迭代至最新版本 DeepSeek-V4.1-Flash-1214，官方网页端、APP 与 API 模型已同步变更为新模型。
- **核心与特点**：
  - API 调用方式与价格保持不变，仍使用 deepseek-flash 即可访问最新模型。
  - 相比 DeepSeek-V4.1-Flash-1017，新模型在各基准测试中取得了显著提升：
  - 说明：v4.1-flash-1214 的 coding agent 分数通过 Claude Code 框架测试得到；
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 5. [LingSante-3.1-flash: Pushing the Frontier of Medical Intelligence](https://arxiv.org/abs/2612.16318)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `track` · ▲ 127 upvotes · 热度 76.0
- **概述**：我们推出LingSante-3.1-flash，一个开放权重专家混合模型，总参数为560B，每个 Token激活参数为25B，旨在加强医学推理和专业判断，同时……。
- **核心与特点**：
  - 为了支持这种设置，我们使用多阶段管道，逐步从知识获取转向临床决策执行：(1)…
  - 因此，LingSante-3.1-flash 学习基于证据的判断和依赖于状态的行动，而不是孤立的能力。
  - 然后，我们使用多教师策略蒸馏 (MOPD) 将专业强化学习的功能集成到单个模型中……
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 6. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理 / 端侧大模型与本地推理` · `track` · ♥ 1936 likes · 聚合衍生×1 · 热度 75.7
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。_
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；已聚合 1 个量化衍生变体，优先验证主干权重即可。

#### 7. [HashiCorp HCP Terraform is still down after the weekend](https://news.ycombinator.com/item?id=50889233)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · HN 525 pts · 热度 74.4
- **概述**：HashiCorp HCP Terraform 周末后仍处于关闭状态。
- **核心与特点**：「HashiCorp HCP Terraform is still down after the weekend」高关注技术动态。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 8. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 272,280 · 热度 73.7
- **概述**：爱马仕代理\|爱马仕桌面。
- **核心与特点**：
  - 300 多个模型 — 使用 \`/model\` 选择其中任何一个
  - API 密钥 — 列入白名单的机密（Telegram、OpenRouter、OpenAI、Anthropic、ElevenLabs），仅适用于 \`--migrate-secrets\`
  - 但如果您不想为模型、网络搜索、图像生成、TTS 和云浏览器收集五个单独的 API 密钥，Nous Portal…
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 9. [Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 1505 likes · 聚合衍生×1 · 热度 73.2
- **概述**：Nanbeige4.3-3B是一个基于Nanbeige4.2-3B构建的紧凑代理模型，具有仅具有3B非嵌入参数的Looped Transformer架构。
- **核心与特点**：
  - 快速、强大的非思考模式：禁用思考（\`enable_thinking=False\`）以实现低延迟交互，仍然优于……
  - 强大的跨评测框架(Harness)泛化能力：在所有评估的评测基准框架(Harness)组合中排名第一（涵盖 CodeBuddy Code、DeepSeek…
  - 3B 跨规模性能：在所有 41 个基准测试中，性能优于每个 ≤4B 基准，涵盖编码、工具使用、专业办公室工作……
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 1 个量化衍生变体，优先验证主干权重即可。

#### 10. [Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log](https://news.ycombinator.com/item?id=50888073)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 472 pts · 热度 73.2
- **概述**：Antigravity CLI 可以直接从您的终端了解您的代码库、在您的许可下进行编辑并执行命令。
- **核心与特点**：
  - 本地：自动打开您的默认浏览器。
  - 隐私政策：policies.google.com/privacy
  - 会话导出：将终端会话导出到 Antigravity 2.0 GUI 以继续工作。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 11. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 182,867 · 热度 71.4
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 12. [Genymobile/scrcpy](https://github.com/Genymobile/scrcpy)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 157,773 · 热度 70.5
- **概述**：此 GitHub 开源仓库是唯一官方的。
- **核心与特点**：
  - 音频转发（Android 11+）
  - 相机镜像（Android 12+）
  - 性能：30~120fps，取决于设备
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 13. [Gemini Agent](https://news.ycombinator.com/item?id=50893169)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 367 pts · 热度 70.2
- **概述**：来认识一下新的双子座特工：个性化、积极主动且强大。
- **核心与特点**：
  - 获取晨间简报、委派任务并轻松保持领先地位。
  - 现在在一场连续的谈话中。
  - 把事情讲清楚，展示你用相机或屏幕看到的东西，并在后台交接任务——然后在双子座完成任务时挂断电话……
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 14. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `track` · ★ 148,096 · 热度 70.2
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent创业投资分析
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 15. [ideogram-ai/Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `track` · ♥ 1101 likes · 聚合衍生×1 · 热度 70.0
- **概述**：Hugging Face 热门开源权重模型，主打图像编辑与重绘能力。
- **核心与特点**：
  - 运行框架 / SDK：diffusers
  - 关键能力标签：diffusers, image to image, image editing, text to image
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；已聚合 1 个量化衍生变体，优先验证主干权重即可。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `horizon` · ♥ 342 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 16,762 · E2_early_breakout
- **概述**：用 Rust 一点一点重写你的应用程序，每一步都与原始版本进行检查。
- **核心与特点**：
  - 适用于 TypeScript、JavaScript、Python、Go、Ruby、Java、C、PHP、C#、Kotlin、PowerShell 和 Swift。
  - 使用编程 Agent将您的应用程序移植到 Rust，并证明该端口的行为仍然相同。
  - CPU 和中值响应时间是 Ruby 的一半，服务器响应时间中值下降了 48%；
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

#### 3. [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 7,579 · E2_early_breakout
- **概述**：不要用 Rust 重写它。
- **核心与特点**：
  - 重写缓慢的 5%：分析您的应用程序，使用编程 Agent移植热门功能，证明它们的行为相同。
  - MCP 服务器（任何客户端）：\`claude mcp add fast-anything -- fast-anything mcp\`
  - 每 5 个呼叫都会从代理中保留下来，因此端口无法对所显示的内容进行特殊处理。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 4. [LingSante-3.1-flash: Pushing the Frontier of Medical Intelligence](https://arxiv.org/abs/2612.16318)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `track` · ▲ 127 upvotes · E1_research_paper
- **概述**：我们推出LingSante-3.1-flash，一个开放权重专家混合模型，总参数为560B，每个 Token激活参数为25B，旨在加强医学推理和专业判断，同时……。
- **核心与特点**：
  - 为了支持这种设置，我们使用多阶段管道，逐步从知识获取转向临床决策执行：(1)…
  - 因此，LingSante-3.1-flash 学习基于证据的判断和依赖于状态的行动，而不是孤立的能力。
  - 然后，我们使用多教师策略蒸馏 (MOPD) 将专业强化学习的功能集成到单个模型中……
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 5. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 26,131 · E2_early_breakout
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 可选的无头服务器（\`sculta-server\`）：单独的选择加入 HTTP/1.1 工作箱（，紧凑的静态二进制文件，\`
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；GPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 6. [From My Robot to Yours: Turning Local Experience into Transferable Robot Skills](https://arxiv.org/abs/2612.17072)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `track` · ▲ 65 upvotes · E1_research_paper
- **概述**：机器人开发人员在实施和调试任务时积累了宝贵的经验。
- **核心与特点**：
  - 相反，我们研究编程 Agent是否可以将这种经验提炼为明确的任务技能，而另一个代理可以适应……
  - 我们在八个仿真平台和两个真实机器人实施例上的模拟到模拟、模拟到真实和真实到真实的传输方面评估了 OpenSauce。
  - 相对于从头开始开发，技能可将适应时间减少 33.5-46.5%，将代币使用减少 29.8-47.7%，并将平均测试成功率提高……
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 7. [google/anneal](https://github.com/google/anneal)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `horizon` · ★ 4,609 · E2_early_breakout
- **概述**：Lean 4 中 Rust 程序的形式化验证。
- **核心与特点**：
  - Anneal 是 Rust 的形式验证者。
  - 现有语义权威中的基础语义：而不是判断
  - 程序类型检查，则内存安全。\[^1\] 不安全则不然
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护；Apache-2.0 协议友好。

#### 8. [clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,818 · E2_early_breakout
- **概述**：开源、人工智能原生屏幕录像机。
- **核心与特点**：
  - 录制您的屏幕并讲话； Claude Code、Codex 和 Cursor 等AI Agent 可以获取文字记录、关键时刻和屏幕截图。
  - 当您停止时 · 观众无需帐户即可观看
  - 随处记录。 macOS、Windows、Linux（X11 上的桌面应用程序、
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 9. [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,467 · E2_early_breakout
- **概述**：基于 vLLM 构建的性能设计生产 LLM 推理引擎和适用于 AWS Trainium 的 NKI 内核堆栈。
- **核心与特点**：
  - 基准套件和标准 — 可重复的 1 小时 AgentX \`C1–C32\` P90 方法和历史运行。
  - Trainium 设置指南 — AWS Neuron SDK 先决条件、DLAMI 环境和实例配置。
  - Amazon Ergo 服务指南 — 分词器设置、权重分片缓存、并行性标志和准确性结果。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；Apache-2.0 协议友好。

#### 10. [qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `horizon` · ★ 3,379 · E2_early_breakout
- **概述**：KuroCat — 免费开源 3D/2D 桌面打字猫宠物和 AI 伴侣（Bongo Cat 替代品、Rust/Tauri、Win/Mac/Linux/Android）。
- **核心与特点**：
  - 首发两大官方技能： 猫猫咖啡厅（\`KCS-CAT-CAFE\`）（3D 透明吧台挂机手冲、5 款交互手画拉花、3 杯现点现喝）与 今日打字战绩（\`KCS-DAILY-STATS\`）（24h 效率曲线、下班打卡提醒与 1080×1440 专属猫咪战绩图）。
  - 100% 开源 · 纯本地零外网沙箱：全部技能源码公开、安装强制 SHA-256 校验、运行期锁定 \`connect-src &#x27;none&#x27;\` 零网络请求； 输密码自动暂停计数，绝不记录或上传任何按键内容。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效；MIT 协议友好。

#### 11. [sol1560/Captae](https://github.com/sol1560/Captae)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `horizon` · ★ 2,450 · E2_early_breakout
- **概述**：适用于 macOS、Windows 和 Linux 的本地媒体下载器和库，带有浏览器扩展和用于 AI 助手的 MCP 服务器。
- **核心与特点**：
  - Claude Code：在终端里运行页面上那一行，形如 \`claude mcp add captae -- /Applications/Captae.app/Contents/MacOS/captae mcp --stdio\`。
  - 其他支持 MCP 的 AI 助手：MCP 命令是 \` /Contents/MacOS/captae mcp --stdio\`（Windows 是安装目录里的 \`captae.exe\`，Linux 是 \`/usr/lib/Captae/captae\`；
  - 数据在 \`~/.local/share/captae\`，下载默认存到「视频 › Captae」（XDG 的视频目录）。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效；AGPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 12. [QwinkleTee/fastsh](https://github.com/QwinkleTee/fastsh)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ★ 2,195 · E2_early_breakout
- **概述**：独立 Rust.exe 中的快速本机 Windows 10/11 命令运行程序、智能 Web 蒸馏器和 MCP 服务器。
- **核心与特点**：
  - 在 Windows 上以 Linux 速度运行 AI 编程 Agent — 在一个独立的“.exe”中。
  - 无管道的 \`fastsh run &quot;fetch &quot;\` 返回与 MCP \`run\` 相同的紧凑结构图（传递 \`--max-chars 0\` 以获得完整的降价，或者…
  - \`docs/AGENT_SETUP.md\` — 手动 MCP 配置、插入规则、\`--root\` 栅栏以及所有环境变量
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

#### 13. [EL4CTEO/rust-blender-mcp](https://github.com/EL4CTEO/rust-blender-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ★ 1,482 · E2_early_breakout
- **概述**：工具调用速度提高 30 倍。
- **核心与特点**：
  - 默认安全：Python 在受保护的策略下运行，或者使用“--exec off”根本不运行。
  - 21 种类型化工具，用于建模、材质、UV、烘焙、动画、渲染和导出，因此模型很少需要编写 Python。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 14. [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ★ 1,174 · E2_early_breakout
- **概述**：在别人之前找到漏洞。
- **核心与特点**：
  - 您的代码和 AI Agent 的安全审查者：110 条规则 · 9 种语言 · 15 种锁定文件格式 · MCP 服务器、Claude Code 插件和 GitHub…
  - OWASP：前 10 名、LLM 申请前 10 名、MASVS 以及
  - gitleaks (MIT) 用于展示提供商代币的形成方式。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

#### 15. [Zyphra/ZAYA1.5-8B-Diffusion](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `horizon` · ♥ 197 likes · E2_early_breakout
- **概述**：ZAYA1.5-8B-Diffusion 是一种自推测扩散语言模型，总参数为 8.8B，活动参数为 1.3B。
- **核心与特点**：
  - 接受过代理工作培训 · SWE-bench 上 61.1% 已验证
  - 在 16 个编码中，代理和推理评估的平均率为 49.5%，与 Nemotron 3.5 Lightning 持平，大小不到三分之一。
  - vLLM 从第 0 天开始在 NVIDIA Blackwell、H200 和 DGX Spark 以及 AMD Instinct MI355X 上支持它。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 164 条 · 精选 Top 5）

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +323.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +162.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +119.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 14 个量化衍生变体，优先验证主干权重即可。

#### 4. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +95.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 14 个量化衍生变体，优先验证主干权重即可。

#### 5. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `track` · +73.0/天 (实测24h)
- **概述**：Hugging Face 热门开源权重模型，主打文本生成与指令推理能力。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 🤖 AI Agent 与 AI 编程工程（匹配 155 条 · 精选 Top 5）

#### 1. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · +3.0/天 (实测24h)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行框架 / SDK：gradio
  - 关键能力标签：gradio, mcp server
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [LingSante-3.1-flash: Pushing the Frontier of Medical Intelligence](https://arxiv.org/abs/2612.16318)
- **信号指标**：热度 `76.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：我们推出LingSante-3.1-flash，一个开放权重专家混合模型，总参数为560B，每个 Token激活参数为25B，旨在加强医学推理和专业判断，同时……。
- **核心与特点**：
  - 为了支持这种设置，我们使用多阶段管道，逐步从知识获取转向临床决策执行：(1)…
  - 因此，LingSante-3.1-flash 学习基于证据的判断和依赖于状态的行动，而不是孤立的能力。
  - 然后，我们使用多教师策略蒸馏 (MOPD) 将专业强化学习的功能集成到单个模型中……
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 3. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `74.1` · 分级 `track` · +19.0/天 (实测24h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化/边缘部署衍生模型，适配本地与端侧低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 14 个量化衍生变体，优先验证主干权重即可。

#### 4. [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap)
- **信号指标**：热度 `72.0` · 分级 `track` · +10.0/天 (实测24h)
- **概述**：BFS \`bfs_head_v1_qwen_2.1\` 的头/脸交换演示。
- **核心与特点**：
  - Qwen-Image-2.1 上的 LoRA，带有可选
  - Qwen-Image-2.1 和 Viggle Turbo LoRA 均获得 Qwen 研究许可（非商业）。
  - Viggle Turbo 6 步模式。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.4` · 分级 `track` · +3249.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 👁️ 工业视觉、多模态与语音（匹配 106 条 · 精选 Top 5）

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +323.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +162.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 3. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +135.0/天 (实测24h)
- **概述**：Hugging Face 热门开源权重模型，主打图生视频生成能力。
- **核心与特点**：
  - 运行框架 / SDK：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 4. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +119.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 14 个量化衍生变体，优先验证主干权重即可。

#### 5. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +95.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 14 个量化衍生变体，优先验证主干权重即可。

#### 📊 机器学习与科学智能（匹配 57 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `track` · +73.0/天 (实测24h)
- **概述**：Hugging Face 热门开源权重模型，主打文本生成与指令推理能力。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 2. [LingSante-3.1-flash: Pushing the Frontier of Medical Intelligence](https://arxiv.org/abs/2612.16318)
- **信号指标**：热度 `76.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：我们推出LingSante-3.1-flash，一个开放权重专家混合模型，总参数为560B，每个 Token激活参数为25B，旨在加强医学推理和专业判断，同时……。
- **核心与特点**：
  - 为了支持这种设置，我们使用多阶段管道，逐步从知识获取转向临床决策执行：(1)…
  - 因此，LingSante-3.1-flash 学习基于证据的判断和依赖于状态的行动，而不是孤立的能力。
  - 然后，我们使用多教师策略蒸馏 (MOPD) 将专业强化学习的功能集成到单个模型中……
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 3. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `61.4` · 分级 `track` · +34.0/天 (实测24h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数 Transformer，它在 50,000 个开放权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 4. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `60.2` · 分级 `track` · +46.0/天 (实测24h)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 5. [Qwen-Image-2.1: A General, Fast, and Strong Open Image Generation Foundation Model](https://arxiv.org/abs/2612.18943)
- **信号指标**：热度 `57.8` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：现有的开放图像生成模型在文本渲染、肖像和美学等特定垂直领域表现出色。
- **核心与特点**：
  - 这使得开源社区需要一个通用、快速且强大的基础模型。
  - 为了支持一般图像生成，我们使用潜在对齐的 RGB 和 RGBA VAE，允许在 RGB 潜在空间中训练的模型采用 RGBA…
  - 对于具有八个相同分辨率参考图像的 1024x1024 生成，这会比全注意力基线产生 6.70 倍的端到端加速。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；获 2 个独立平台共振背书。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 95 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +162.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +119.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 14 个量化衍生变体，优先验证主干权重即可。

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +95.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 14 个量化衍生变体，优先验证主干权重即可。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · +46.0/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 5. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +26.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 🗄️ 数据工程、数据库与知识检索（匹配 25 条 · 精选 Top 5）

#### 1. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：热度 `70.8` · 分级 `track` · +32.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 2. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `66.1` · 分级 `track` · +43.0/天 (实测24h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 的页面渲染来查找表格，
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 3. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · -45.0/天 (净下降)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 4. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.5` · 分级 `track` · +1269.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [The knowledge layer for enterprise AI: Domain Ontology](https://neo4j.com/blog/developer/the-knowledge-layer-for-enterprise-ai-domain-ontology)
- **信号指标**：热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：该系列是 Jesús Barrasa 知识层宣言的实用构建伴侣。
- **核心与特点**：
  - 本章建立在前一章第 2 章：流程的基础上。
  - 在企业规模上构建这个？
  - Neo4j Context Engine 是用于为企业构建知识层的 Neo4j 新产品。
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 127 条 · 精选 Top 5）

#### 1. [HashiCorp HCP Terraform is still down after the weekend](https://news.ycombinator.com/item?id=50889233)
- **信号指标**：热度 `74.4` · 分级 `track` · 增速待积累 (unknown)
- **概述**：HashiCorp HCP Terraform 周末后仍处于关闭状态。
- **核心与特点**：「HashiCorp HCP Terraform is still down after the weekend」高关注技术动态。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.4` · 分级 `track` · +3249.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 3. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **信号指标**：热度 `70.2` · 分级 `track` · +106.0/天 (实测24h)
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent创业投资分析
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 4. [openai/codex](https://github.com/openai/codex)
- **信号指标**：热度 `69.8` · 分级 `track` · +223.0/天 (实测24h)
- **概述**：在您的终端中运行的轻量级编程 Agent。
- **核心与特点**：
  - 如果您希望在代码编辑器（VS Code、Cursor、Windsurf）中使用 Codex，请在 IDE 中安装。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.6` · 分级 `track` · +241.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 38 条 · 精选 Top 5）

#### 1. [From My Robot to Yours: Turning Local Experience into Transferable Robot Skills](https://arxiv.org/abs/2612.17072)
- **信号指标**：热度 `66.4` · 分级 `track` · 增速待积累 (unknown)
- **概述**：机器人开发人员在实施和调试任务时积累了宝贵的经验。
- **核心与特点**：
  - 相反，我们研究编程 Agent是否可以将这种经验提炼为明确的任务技能，而另一个代理可以适应……
  - 我们在八个仿真平台和两个真实机器人实施例上的模拟到模拟、模拟到真实和真实到真实的传输方面评估了 OpenSauce。
  - 相对于从头开始开发，技能可将适应时间减少 33.5-46.5%，将代币使用减少 29.8-47.7%，并将平均测试成功率提高……
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces](https://arxiv.org/abs/2612.18627)
- **信号指标**：制造相关 `16` · 热度 `62.6` · 分级 `track` · 增速待积累 (unknown)
- **概述**：基于大型专有视觉语言模型 (VLM) 构建的机器人交互智能体(Agent) (RUA) 超越了专业的视觉运动策略，但由于远程 API、冗长的思维链(CoT)，对于实时控制来说仍然太慢……。
- **核心与特点**：
  - 在这个机制中，操作简化为由语义空间基础、3D 相对运动和闭环控制的核心原语……
  - 在这些发现的指导下，我们引入了 Lento 1.0，这是一种通过纯模拟闭环在具体 Min ARI 上基于 Qwen3.8-27B 构建的开放重量 RUA…
  - Lento 将所有三种功能内化，无需通过紧凑的结构化输入和输出显式 CoT。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 3. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **信号指标**：制造相关 `8` · 热度 `58.4` · 分级 `horizon` · +84.0/天 (实测24h)
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 4. [Burro’s mobile robots finding new fields of work](https://therobotreport.com/burro-mobile-robots-finding-new-fields-of-work)
- **信号指标**：制造相关 `53` · 热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：Burro Grande 44 移动机器人在农场里拉着一辆装载木材的拖车。 \|图片来源：Burro Burro 计划于 2027 年进入欧洲，扩大其模拟能力，并发展其经销商……。
- **核心与特点**：
  - Capri Ventures 共同领投此轮融资，Catalyst Investors 参与。 “我们真的不再是一家农业科技机器人公司，”首席执行官查理……
  - 在过去的六年里，它已经建立了一支由 800 多台机器人组成的车队，部署在葡萄园、果园、苗圃和浆果采摘……
  - 安德森从皮克斯的《瓦力》和《星球大战》的《R2-D2》中汲取灵感，设计了一款手机
- **工程评估**：建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证。

#### 5. [Ash: a leading Physical AI model built for the edge](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model)
- **信号指标**：制造相关 `38` · 热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：多元宇宙计算关于Hugging Face部的博客文章。
- **核心与特点**：
  - 虽然机器人的低级控制在船上运行，但驱动它们的人工智能模型通常不能。
  - 视觉-语言-动作模型（VLA）目前是此类任务的标准，实际上是机器人的“大脑”。
  - 所有这些都在已经足够繁忙的板上争夺计算和内存，运行控制器的堆栈（运动、感知、能量……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 63 | 12773 | 63 papers (5 cats) |
| `devto` | `devto` | `partial` | 35 | 3231 | rag: HTTP 429 |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 50 | 9868 | 50 rising repos |
| `github_trending` | `github` | `ok` | 114 | 11166 | 114 repos across 10 pages |
| `hackernews` | `hackernews` | `partial` | 30 | 37053 | recent: ReadTimeout: The read operation timed out |
| `huggingface_models` | `huggingface` | `ok` | 80 | 967 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1328 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 910 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 23 | 994 | 23 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 237 | 9626 | 237 items across 26 feeds |
| `v2ex_hot` | `v2ex` | `ok` | 1 | 848 | 1 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
