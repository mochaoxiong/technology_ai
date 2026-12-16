# TechPulse Radar 技术情报日报 (2026-12-12)

- **Run ID**: `20261212T000003Z`
- **基准时间 (UTC)**: `2026-12-12T00:00:03.424204+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 609 条
- **有效公开信号**: 609 条（制造/物理AI ≥30 分: 34 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 59 条 · LLM增强 0 条 · 中文翻译 127 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-12 技术情报雷达：覆盖 609 条公开技术信号**

- 增长最快 Top1：stablyai/orca（+3098.0/天 (实测24h)）
- 高关注 Top1：Qwen/Qwen4-35B-A3B（热度 76.0）
- 最新发布 Top1：The hidden data problem holding back physical AI（发布 12-11 22:37 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 34 项，重点关注：opensetlabs/openset-llm、From Pixels to Physical AI: Building the Visual Cortex for Intelligent Robots – OpenCV Live! 232、MANMAY01-bug/local-llm-chat-ui。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [The hidden data problem holding back physical AI](https://therobotreport.com/the-hidden-data-problem-holding-back-physical-ai)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 75 · 发布 12-11 22:37 UTC · 🏭 制造 `53`
- **概述**：机器人技术正被数据淹没。
- **核心与特点**：
  - 现在，为物理人工智能提供支持的基础设施必须不断发展，行业才能实现规模化。
  - 在机器人报告播客的第 274 集中，我们采访了 LatentWorlds AI 联合创始人兼首席技术官亚历杭德罗·丹尼尔·诺埃尔 (Alejandro Daniel Noel)。
  - LatentWorlds 正在构建物理 AI 的部署后端。

#### 2. [Serve More Shoppers at Once: Scale Your Retail AI Assistant with NVIDIA Nemotron](https://developer.nvidia.com/blog/serve-more-shoppers-at-once-scale-your-retail-ai-assistant-with-nvidia-nemotron)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 83 · 发布 12-11 22:35 UTC
- **概述**：第三方AI Agent商为零售商接触购物者开辟了新渠道。
- **核心与特点**：
  - 但因为这些代理商位于零售商和购物者之间……
  - 它保留第一方数据和客户关系，并在零售商自己的目录、程序和品牌声音上运行。
  - 它还可以深化个性化，通过交叉销售和追加销售零售商自己的产品组合来提升购物篮尺寸，并保护零售媒体……

#### 3. [GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task](https://news.ycombinator.com/item?id=50859326)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 152 pts · 发布 12-11 21:12 UTC
- **概述**：OpenAI 的 GPT-6.3 Astra 是人工智能分析指数排名第二的模型。
- **核心与特点**：
  - 输入 Token数量低于 272K 时，GPT-6.3 Astra 的定价为 8 美元/40 美元，与 GPT-6.2 Astra 相同。
  - 智力指数第二：在最大努力下，GPT-6.3 Astra 比 GPT-6.2 Astra 提高 2 分，达到 64，仅落后于 Claude Fable 5.2 (65)…
  - 成本和代币高效：其四个工作水平位于每任务成本帕累托前沿。

#### 4. [Save the Dates for PyTorch Conferences in 2027](https://pytorch.org/blog/save-the-dates-for-pytorch-conferences-in-2027)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · 频道匹配 45 · 发布 12-11 19:27 UTC
- **概述**：PyTorch 会议扩大了我们的足迹，将于 2027 年将欧洲、中国、印度和北美的全球开源 AI 社区聚集在一起，以加速开放智能并探索……。
- **核心与特点**：
  - 在 2027 年举行的四次 PyTorch 会议上，开发人员、研究人员和社区成员将有机会分享专业知识、建立人际网络……
  - 2027 年 4 月 8 日至 9 日 \|荷兰阿姆斯特丹

#### 5. [MANMAY01-bug/local-llm-chat-ui](https://github.com/MANMAY01-bug/local-llm-chat-ui)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 223 · 发布 12-11 19:20 UTC · 🏭 制造 `61`
- **概述**：用于与本地 GGUF 模型聊天的便携式 Windows exe。
- **核心与特点**：
  - 只需运行它，选择一个 .gguf 文件，通过本地主机获取浏览器聊天 UI。
  - 无需安装、无需云、无需 API 密钥
  - HTTP 服务器绑定到“127.0.0.1”——没有任何内容暴露给您的本地网络。

#### 6. [Introducing GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN +974 pts · 共振×2 · 发布 12-11 19:00 UTC
- **概述**：我们推出 GPT‑6.3 Astra，这是我们的新旗舰型号，可满足您最艰苦的工作。
- **核心与特点**：特点：标签 Product，HN 社区 974 赞 / 551 评，多源共振（hackernews/rss）。

#### 7. [GPT-6.3 Astra](https://news.ycombinator.com/item?id=50857431)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 974 pts · 发布 12-11 18:57 UTC
- **概述**：GPT-6.3 Astra。
- **核心与特点**：特点：关联代码仓 article:url:c530ccf1893932c2。

#### 8. [Why cataract surgery is an eye-opening challenge for robots](https://therobotreport.com/why-cataract-surgery-is-an-eye-opening-challenge-for-robots)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `watch` · 频道匹配 45 · 发布 12-11 18:52 UTC
- **概述**：眼睛手术比其他手术需要更高的精度，这使其成为技术引进的困难领域。
- **核心与特点**：
  - Horizon Surgical Systems 设计的 Polaris 将机器人仪器控制与人工智能辅助成像相结合，用于白内障手术。
  - 据估计，美国外科医生每年实施 380 万例白内障手术。
  - 全球超过 2000 万。

#### 9. [Crush v1.0](https://news.ycombinator.com/item?id=50856699)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 161 pts · 发布 12-11 18:05 UTC
- **概述**：您的新编码好友现在可以在您最喜欢的终端中使用。
- **核心与特点**：
  - 通道就绪：MCP 服务器可以通过以下方式将实时事件推送到您的会话中：
  - 失败、网络钩子等等，无需您输入任何内容即可对它们进行操作
  - 无处不在：在 macOS、Linux 上的每个终端上提供一流的支持

#### 10. [Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning](https://news.ycombinator.com/item?id=50855968)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `track` · HN 167 pts · 发布 12-11 17:12 UTC
- **概述**：arXiv 论文 2509.24372 的摘要页面：大规模进化策略：大语言模型(LLM)微调超越强化学习。
- **核心与特点**：
  - arXivLabs 是一个框架，允许合作者直接在我们的网站上开发和共享新的 arXiv 功能。
  - 与 arXivLabs 合作的个人和组织都拥护并接受了我们开放、社区、卓越和用户的价值观……
  - arXiv 致力于这些价值观，并且只与遵守这些价值观的合作伙伴合作。

#### 11. [Claude suspected I was removing DRM from Kindle books I own and shut itself down](https://news.ycombinator.com/item?id=50855390)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 297 pts · 发布 12-11 16:36 UTC
- **概述**：Claude怀疑我正在从我拥有的 Kindle 图书中删除 DRM，然后自行关闭。
- **核心与特点**：「Claude suspected I was removing DRM from Kindle books I own and shut itself down」高关注技术动态。

#### 12. [Gemma 4 E2B on an Intel Iris Xe Laptop at Every Power Profile](https://dev.to/gde/gemma-4-e2b-on-an-intel-iris-xe-laptop-at-every-power-profile-1lo2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `watch` · ♥ 9 reactions · 发布 12-11 16:32 UTC
- **概述**：Gemma 4 E2B 在 Iris Xe GPU 和 Core i7-1360P 笔记本电脑的 CPU 上，通过 llama.cpp，在低功耗、平衡和性能平台配置文件下，各通过三遍。
- **核心与特点**：
  - GPU 读取 64 个或更多令牌的提示的速度比 CPU 快 1.81 倍至 4.01 倍；两者产生平衡和性能水平；在低功率…

#### 13. [The Research Colony: Pheromones, Genomes, and Negative Memory](https://pkazantsev.com/writing/ai-research-engine-architecture)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ♥ 22 reactions · 发布 12-11 16:20 UTC
- **概述**：受蚁群启发的研究调度程序，独立的进化代理循环，以及信息素优先级和实际继承之间的边界。
- **核心与特点**：
  - 大语言模型(LLM)提出实验的速度比研究人员检查实验的速度还要快。
  - 瓶颈变成了出处：下一次运行是否知道其前一个在评估之前建立、反驳或失败的内容？
  - HFM 需要一个包含预算、外部存储器和每个决定的收据的研究过程。

#### 14. [Introducing Claude Managed Agents for Amazon Bedrock (preview)](https://aws.amazon.com/blogs/machine-learning/introducing-claude-managed-agents-for-amazon-bedrock-preview)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · 频道匹配 30 · 发布 12-11 16:12 UTC
- **概述**：Amazon Bedrock 的 Claude Managed Agents 现已推出预览版。
- **核心与特点**：
  - Anthropic 的托管代理循环作为 AWS 服务运行：模型调用在您账户中的 IAM 角色下运行，工具在您的环境中运行…
  - 我们解释它是如何工作的并逐步构建您的第一个代理。

#### 15. [Ask HN: Technical books for learning AI?](https://news.ycombinator.com/item?id=50854831)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 90 pts · 发布 12-11 15:57 UTC
- **概述**：基本上就是标题。
- **核心与特点**：
  - 我只是很好奇，想看看是否有人有任何关于学习人工智能的书籍推荐。
  - 一本深入研究数学细节的书（或论文）将是完美的！

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 175,742 · +3098.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 端侧大模型与本地推理` · `track` · ★ 23,017 · +1297.0/天 (实测24h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、知识库编排、插件系统 / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ / Matrix e.g.
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 3. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 97,048 · +1195.0/天 (实测24h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行代理。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 如果没有明确表明您的项目是…，请勿在您自己的项目中使用 T3 代码名称、文字标记、徽标或品牌。

#### 4. [hindsightai/hindsight](https://github.com/hindsightai/hindsight)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 70,794 · +1155.0/天 (实测24h)
- **概述**：Hindsight™ 是一种代理记忆系统，旨在创建能够随着时间的推移进行学习的智能代理。
- **核心与特点**：
  - 每个银行的选择加入策略，根据 45 种模式扫描每个保留的机密和 PII，然后编辑匹配…
  - 为您的 Agent添加事后诸葛亮 — LLM Wrapper · 集成 · 编程 Agent · MCP
  - 支持代理反思客户有当前产品文档无法解答的问题的机会。

#### 5. [XiaomingX/ai-money-maker-handbook](https://github.com/XiaomingX/ai-money-maker-handbook)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 12,100 · +1151.0/天 (实测24h)
- **概述**：ai副业赚钱大集合，教你如何利用ai做一些副业项目，赚取更多额外收益。
- **核心与特点**：
  - 第446章：利用 Agent 接入海外广告 API 赚取高额佣金
  - SaaS 化工具：针对特定开发痛点（如代码审查、API 模拟）的 AI 生产力工具。
  - 第444章：代客安装 OpenClaw 与 Claude Code 赚取服务费

#### 6. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 17,559 · +1131.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开放模型
  - 免费、私有、开源：无代币成本，没有任何东西离开您的机器，Apache 2.0

#### 7. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 数据工程、数据库与知识检索` · `track` · ★ 36,772 · +929.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 8. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 60,673 · +897.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 9. [zed-industries/gpui](https://github.com/zed-industries/gpui)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 5,387 · +879.0/天 (实测24h)
- **概述**：一个 GPU 加速的 Rust 开源 UI 框架，结合了立即模式和保留模式。
- **核心与特点**：
  - GPUI 是一个 GPU 加速的 Rust UI 框架，由 Zed 和 Delta 的创建者开发。
  - 快速：以 120fps 直接在每个平台的图形 API（“Metal”、“DirectX 11”、“wgpu”、WebAssembly）上绘制。
  - GPUI Rust API 文档 (\`docs.rs\`)：每个 GPUI 类型、特征和样式方法的可搜索参考。

#### 10. [koala73/worldmonitor](https://github.com/koala73/worldmonitor)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `track` · ★ 92,915 · +652.0/天 (实测24h)
- **概述**：开源实时全球情报仪表板、REST API 和 MCP 服务器。
- **核心与特点**：
  - 实时地缘政治、冲突、航运瓶颈、市场和国家风险。
  - 实时全球情报仪表板 - 统一的人工智能驱动的新闻聚合、地缘政治监控和基础设施跟踪…
  - 本地 AI — 使用 Ollama 运行所有内容，无需 API 密钥

#### 11. [PurpleDoubleD/locally-uncensored](https://github.com/PurpleDoubleD/locally-uncensored)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / 工业视觉、多模态与语音 / AI Agent 与 AI 编程工程` · `track` · ★ 7,981 · +623.0/天 (实测24h)
- **概述**：适用于桌面的一体化本地 AI 工作室。
- **核心与特点**：
  - 聊天、图像和视频生成以及编程 Agent 在一个免费的开源应用程序中。
  - 无需 Docker、无需终端、无需云。
  - 本地视频长达 15 秒，保持其颜色，并在渲染时进行预览

#### 12. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 8537 likes · +562.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 13. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 3007 likes · +522.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 14. [Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 998 likes · +372.0/天 (实测24h)
- **概述**：Nanbeige4.3-3B是一个基于Nanbeige4.2-3B构建的紧凑代理模型，具有仅具有3B非嵌入参数的Looped Transformer架构。
- **核心与特点**：
  - 快速、强大的非思考模式：禁用思考（\`enable_thinking=False\`）以实现低延迟交互，仍然优于……
  - 强大的跨线束泛化能力：在所有评估的基准线束组合中排名第一（涵盖 CodeBuddy Code、DeepSeek…
  - 3B 跨规模性能：在所有 41 个基准测试中，性能优于每个 ≤4B 基准，涵盖编码、工具使用、专业办公室工作……

#### 15. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1744 likes · +320.0/天 (实测24h) · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 8537 likes · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ♥ 3438 likes · 热度 76.0
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 3007 likes · 热度 76.0 · 🏭 制造 `30`
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 4. [Dario Amodei wants to destroy open LLMs through the TRACE Act?](https://news.ycombinator.com/item?id=50852005)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 1757 pts · 热度 76.0
- **概述**：调查 Anthropic 与 TRACE 法案发起者的财务和政治关系，以及他们提出的限制对中国开放模式及其衍生品意味着什么。
- **核心与特点**：
  - 12 月 9 日，新泽西州民主党众议员 Josh Gottheimer 和密歇根州共和党众议员 John Moolenaar 宣布了 TRACE 法案。
  - 他们的新闻稿将其描述为对使用人工智能的中国黑客的回应，并将 Hugging Face 和 GitHub 称为必须……
  - 免费订阅以接收新帖子并支持我的工作。

#### 5. [GPT-6.3 Astra](https://news.ycombinator.com/item?id=50857431)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 974 pts · 热度 76.0
- **概述**：GPT-6.3 Astra。
- **核心与特点**：特点：关联代码仓 article:url:c530ccf1893932c2。

#### 6. [OpenFace – A permanent archive for open-source AI models](https://news.ycombinator.com/item?id=50850418)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 846 pts · 热度 76.0
- **概述**：开源人工智能模型和数据集的永久、抗审查存档和分发。
- **核心与特点**：
  - 确定性 BitTorrent v2 群、HTTP WebSeeds 和嵌入式 HF_ENDPOINT 兼容性。
  - MIT 开源协议的、非商业的、零中央存储——任何人都可以镜像它。
  - 经过验证的开放权重和数据集在网络上活跃分布。

#### 7. [3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications](https://arxiv.org/abs/2612.17181)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ▲ 116 upvotes · 热度 75.5
- **概述**：3D 编码统一了空间和动态内容的程序化表示、调查生成和评估方法，并概述了可编辑、可模拟和可制造 3D 的应用和开放挑战…。
- **核心与特点**：特点：标签 3D generative models, meshes, radiance fields, Gaussian splats，关联代码仓 halley-lab/awesome-3d-coding。

#### 8. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 1744 likes · 热度 74.6 · 🏭 制造 `30`
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 9. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `deep_eval` · ▲ 49 upvotes · 共振×2 · 热度 74.0 · 🏭 制造 `31`
- **概述**：机器人使用代理必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，令牌消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……

#### 10. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / AI Agent 与 AI 编程工程` · `track` · ♥ 1490 likes · 热度 73.1 · 🏭 制造 `30`
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 11. [DeepSeek weighs $250B IPO, filing by February](https://news.ycombinator.com/item?id=50836838)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 457 pts · 热度 72.8
- **概述**：DeepSeek 考虑 250B 美元 IPO，将于 2 月份提交申请。
- **核心与特点**：「DeepSeek weighs $250B IPO, filing by February」高关注技术动态。

#### 12. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 209,376 · 热度 72.2
- **概述**：让你的AI Agent像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - 马尾辫5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

#### 13. [I Wanted to Build Something Using AI... So I Made a Ninja Game That Learns From You](https://dev.to/necoz/i-wanted-to-build-something-using-ai-so-i-made-a-ninja-game-that-learns-from-you-2dpn)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 145 reactions · 热度 72.0
- **概述**：哟开发者！！
- **核心与特点**：
  - 所以，几天前，我正在考虑使用人工智能来构建一些东西。

#### 14. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 175,742 · 热度 71.2
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 15. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 159,010 · 热度 70.6
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行“claude”。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `track` · ★ 5,440 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件

#### 2. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `track` · ♥ 177 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 3. [MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos](https://arxiv.org/abs/2612.16918)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理 / 基础大模型与推理` · `track` · ▲ 35 upvotes · E1_research_paper
- **概述**：一个框架通过多尺度解耦动力学建模从未标记的互联网视频中学习潜在动作，将它们用作伪标签来预训练视觉语言动作模型，并适应有限的机器人数据……。
- **核心与特点**：特点：标签 vision-language-action models, VLA models, latent actions, multi-scale decoupled dynamics modeling，关联代码仓 weiyu0726/midivla。

#### 4. [Real-Time VLAs with World Model Foresight](https://arxiv.org/abs/2612.17132)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 机器学习与科学智能` · `deep_eval` · ▲ 19 upvotes · 共振×2 · E1_research_paper · 🏭 制造 `31`
- **概述**：视觉-语言-动作（VLA）策略的高推理延迟仍然是实时机器人控制的主要障碍。
- **核心与特点**：
  - 我们提出了 WM4VLA，这是一种实时 VLA 推理框架，可以通过预测执行时观察来减轻这种不一致。
  - WM4VLA 遵循与执行一致的计划，该计划通过顺序世界模型预测和 VLA 推理来协调正在进行的机器人执行。
  - 因为预测先于 VLA 推理，所以世界模型延迟的每一毫秒都扩展了所需的预测范围，紧密耦合……

#### 5. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `deep_eval` · ▲ 49 upvotes · 共振×2 · E1_research_paper · 🏭 制造 `31`
- **概述**：机器人使用代理必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，令牌消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……

#### 6. [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 3,372 · E2_early_breakout
- **概述**：基于 vLLM 构建的性能设计生产 LLM 推理引擎和适用于 AWS Trainium 的 NKI 内核堆栈。
- **核心与特点**：
  - 基准套件和标准 — 可重复的 1 小时 AgentX \`C1–C32\` P90 方法和历史运行。
  - Trainium 设置指南 — AWS Neuron SDK 先决条件、DLAMI 环境和实例配置。
  - Amazon Ergo 服务指南 — 分词器设置、权重分片缓存、并行性标志和准确性结果。

#### 7. [rdata92/qwen-image-21-uncensored](https://huggingface.co/spaces/rdata92/qwen-image-21-uncensored)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ♥ 550 likes · E2_early_breakout
- **概述**：abenzerps/Qwen-Image-2.1-Uncensored-GGUF 在拥抱面部空间上的演示。
- **核心与特点**：
  - 加载官方扩散器权重“Qwen/Qwen-Image-2.1”
  - 应用同一开源仓库中的“qwen-image-2.1-uncensored-lora.safetensors”
  - 许可证：Qwen Research

#### 8. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 基础大模型与推理` · `horizon` · ★ 550 · E2_early_breakout
- **概述**：美股AI交易 Agent，新闻回测看不到未来：公开的LLM交易 Agent排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 9. [ysunyang4/Nexus](https://github.com/ysunyang4/Nexus)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 546 · E2_early_breakout
- **概述**：AI Agent 的本地运行时。
- **核心与特点**：
  - 任务、内存和检查点都存储在您自己的机器上。
  - 执行智能 — 通过上下文高效的 3 元工具架构发现、组合和执行工具。

#### 10. [JoyAI-Retail-VL: E-Commerce Native Multimodal Foundation Models](https://arxiv.org/abs/2612.16321)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `track` · ▲ 31 upvotes · E1_research_paper
- **概述**：JoyAI-Retail-VL 是一系列专注于零售的多模态语言模型，具有 27B 密集、35B-A3B 专家混合和 4B 密集大小，结合了电子商务领域数据、渐进式训练和高效…。
- **核心与特点**：特点：标签 multimodal large language models, mixture-of-experts, dense models, domain-adaptive mid-training。

#### 11. [Code as Pixels: Language Model Programs for Better Image Diffusion](https://arxiv.org/abs/2612.17346)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理 / AI Agent 与 AI 编程工程` · `deep_eval` · ▲ 30 upvotes · 共振×2 · E1_research_paper
- **概述**：传统的计算机图形学将构建场景的布局和几何形状与将其渲染为像素分开。
- **核心与特点**：
  - 相比之下，扩散和流匹配模型主导图像生成和编辑，但在文本、布局和结构方面却遇到了困难。
  - 自然语言提示无法指定精确的字形、计数或空间坐标。
  - 在单轮文本到图像生成中，Code as Pixels 在七个基准中的六个上设置了开源技术水平，超越了 Qwen-Image…

#### 12. [Aryan95614/anvil-rt](https://github.com/Aryan95614/anvil-rt)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `horizon` · ★ 161 · E2_early_breakout · 🏭 制造 `61`
- **概述**：Anvil-1：在 8GB Jetson Orin Nano、GeForce RTX 或 Mac 上，&lt;4.8GB 的物理智能 3.3B Pi0.5 VLA 策略的 Rust + CUDA / cuda-oxy 运行时间为 323.4ms。
- **核心与特点**：
  - LIBERO（普通）：\`96.0%\` vs \`97.5%\` Dev · \`95.5%\` vs \`95.5%\` 密封（\`191/200\` 平局，\`p = 1.000\`）
  - LIBERO-Plus（视觉/姿势/语言转变）：\`88.0%\` vs \`86.9%\` Dev · \`83.5%\` vs \`86.5%\` 密封

#### 13. [Can Coding Agents Build Search Engines?](https://arxiv.org/abs/2612.16984)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 基础大模型与推理` · `track` · ▲ 29 upvotes · E1_research_paper
- **概述**：47 个实际任务的基准评估了编程 Agent 在构建和优化搜索引擎方面的表现，揭示了任务适应、质量延迟权衡、验证反馈使用和泛化方面的局限性……。
- **核心与特点**：特点：标签 coding agents, LLMs, open-weight LLMs, coding-agent harnesses，关联代码仓 vectorspacelab/search-engine-bench。

#### 14. [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ♥ 861 likes · E2_early_breakout
- **概述**：Cohere Transcribe 2 是一种适用于 14 种语言的开放权重 2B 参数语音识别 (ASR) 模型，是“cohere-transcribe-03-2026”的后续版本。
- **核心与特点**：
  - Cohere API 的文档，其中模型为“transcribe-2.0”和“transcribe-2.0-nano”。
  - \`CrispASR\` — GGUF 为本地 CPU 和 GPU（2B，Nano）构建。
  - 小批量延迟较低（对于 2B 模型，在带有“fast-gpu-asr”的一台 B200 上，60 秒的音频为 0.14 秒），并且 vLLM 支持 VAD 分段…

#### 15. [ideogram-ai/Ideogram-4.6-dev](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音` · `track` · ♥ 823 likes · E2_early_breakout
- **概述**：用于图像到图像的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to image
  - 运行栈 / 框架：diffusers
  - 关键能力标签：diffusers, image to image, image editing, text to image

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 144 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +522.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +562.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +226.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +85.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。

#### 5. [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG)
- **信号指标**：热度 `76.0` · 分级 `track` · +81.0/天 (实测24h)
- **概述**：无限 SVG 作品：Trace On — 将视觉世界投影到 SVG-Anything。
- **核心与特点**：
  - \[2026/12/01\] 感谢ModelScope社区的支持。我们的模型现已在 ModelScope 上提供。
  - 自然场景和照片：将温度（例如“0.5–0.8”）提高到
  - \[2026/12/01\] 我们推出了 Unlimited-SVG，这是一种多模态模型，只需 0.5B 激活即可将任何图像重新绘制为结构化、可编辑的 SVG…

#### 🤖 AI Agent 与 AI 编程工程（匹配 124 条 · 精选 Top 5）

#### 1. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · +18.0/天 (实测24h)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行栈 / 框架：gradio
  - 关键能力标签：gradio, mcp server

#### 2. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **信号指标**：热度 `74.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：机器人使用代理必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，令牌消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……

#### 3. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `73.1` · 分级 `track` · +142.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 4. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **信号指标**：热度 `72.2` · 分级 `track` · +643 stars/24h (GH Trending)
- **概述**：让你的AI Agent像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - 马尾辫5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

#### 5. [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap)
- **信号指标**：热度 `71.5` · 分级 `track` · +26.0/天 (实测24h)
- **概述**：BFS \`bfs_head_v1_qwen_2.1\` 的头/脸交换演示。
- **核心与特点**：
  - LoRA on Qwen-Image-2.1, with an optional
  - Qwen-Image-2.1 和 Viggle Turbo LoRA 均获得 Qwen 研究许可（非商业）。
  - Viggle turbo 6-step mode.

#### 👁️ 工业视觉、多模态与语音（匹配 75 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +522.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +562.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +226.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 4. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +118.0/天 (实测24h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 5. [facebook/sam3](https://huggingface.co/facebook/sam3)
- **信号指标**：热度 `76.0` · 分级 `track` · +91.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for mask generation.
- **核心与特点**：
  - 核心任务：mask generation
  - 运行栈 / 框架：transformers
  - 关键能力标签：transformers, sam3_video, feature extraction, sam3

#### 📊 机器学习与科学智能（匹配 51 条 · 精选 Top 5）

#### 1. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **信号指标**：热度 `74.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：机器人使用代理必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，令牌消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……

#### 2. [Evolution strategies at scale: LLM fine-tuning beyond reinforcement learning](https://news.ycombinator.com/item?id=50855968)
- **信号指标**：热度 `60.9` · 分级 `track` · 增速待积累 (unknown)
- **概述**：arXiv 论文 2509.24372 的摘要页面：大规模进化策略：大语言模型(LLM)微调超越强化学习。
- **核心与特点**：
  - arXivLabs 是一个框架，允许合作者直接在我们的网站上开发和共享新的 arXiv 功能。
  - 与 arXivLabs 合作的个人和组织都拥护并接受了我们开放、社区、卓越和用户的价值观……
  - arXiv 致力于这些价值观，并且只与遵守这些价值观的合作伙伴合作。

#### 3. [Real-Time VLAs with World Model Foresight](https://arxiv.org/abs/2612.17132)
- **信号指标**：热度 `59.5` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：视觉-语言-动作（VLA）策略的高推理延迟仍然是实时机器人控制的主要障碍。
- **核心与特点**：
  - 我们提出了 WM4VLA，这是一种实时 VLA 推理框架，可以通过预测执行时观察来减轻这种不一致。
  - WM4VLA 遵循与执行一致的计划，该计划通过顺序世界模型预测和 VLA 推理来协调正在进行的机器人执行。
  - 因为预测先于 VLA 推理，所以世界模型延迟的每一毫秒都扩展了所需的预测范围，紧密耦合……

#### 4. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `58.7` · 分级 `track` · +45.0/天 (实测24h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数 Transformer，它在 50,000 个开放权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。

#### 5. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `56.9` · 分级 `track` · +62.0/天 (实测24h)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 63 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +522.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +226.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的局部推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的单独令牌限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `74.6` · 分级 `track` · +320.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 4. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `73.1` · 分级 `track` · +142.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 5. [openbmb/MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
- **信号指标**：热度 `71.4` · 分级 `track` · +42.0/天 (实测24h)
- **概述**：MiniCPM5-15B-A2.5B 是一种稀疏专家混合 (MoE) 模型，专为本机设备上代理而设计。
- **核心与特点**：
  - 在AA-Index基准测试中，其得分为11，在20B以下机型中排名第一。
  - 架构：\`MiniCPM5MoEForCausalLM\`
  - Codex CLI / Desktop（OpenAI Responses 协议，具有“命名空间”多Agent 工具直通）

#### 🗄️ 数据工程、数据库与知识检索（匹配 24 条 · 精选 Top 5）

#### 1. [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **信号指标**：热度 `63.0` · 分级 `track` · -41.0/天 (净下降)
- **概述**：DuckDB是一个高性能分析数据库系统。
- **核心与特点**：
  - DuckDB 直接从本地磁盘或远程读取和写入各种文件格式，包括 CSV、Parquet、JSON 和 Excel…
  - 要测试性能，您可以运行“BUILD_BENCHMARK=1 BUILD_TPCH=1 make”，然后通过…从根目录执行多个标准基准测试。
  - 基准测试的详细信息请参阅我们的基准测试指南。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `61.9` · 分级 `track` · +929.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **信号指标**：热度 `59.6` · 分级 `track` · +32.0/天 (实测96h)
- **概述**：每秒解析 GB 字节的 JSON。
- **核心与特点**：
  - used by Facebook/Meta Velox, the Node.js runtime, ClickHouse, WatermelonDB, Apache Doris, Milvus, StarRocks
  - 快速：比常用的生产级 JSON 解析器快 4 倍以上。
  - API contains the automatically generated API documentation.

#### 4. [Can Coding Agents Build Search Engines?](https://arxiv.org/abs/2612.16984)
- **信号指标**：热度 `53.9` · 分级 `track` · 增速待积累 (unknown)
- **概述**：47 个实际任务的基准评估了编程 Agent 在构建和优化搜索引擎方面的表现，揭示了任务适应、质量延迟权衡、验证反馈使用和泛化方面的局限性……。
- **核心与特点**：特点：标签 coding agents, LLMs, open-weight LLMs, coding-agent harnesses，关联代码仓 vectorspacelab/search-engine-bench。

#### 5. [My Multi-Tenant Vector Search Was Correct but Broken: Debugging HNSW Filtering in pgvector](https://dev.to/sneha_kumari/my-multi-tenant-vector-search-was-correct-but-broken-debugging-hnsw-filtering-in-pgvector-1hjm)
- **信号指标**：热度 `34.6` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：SQL 查询可以在逻辑上正确、强制租户隔离、运行无错误并且仍然返回…。
- **核心与特点**：
  - 标记为 postgres、rag、安全、python。
  - 我在构建 MedMatch 时发现了这一点，这是一个多租户临床试验匹配平台，医院可以在该平台上上传试验并将患者与……
  - 每家医院只能看到自己的试验，因此租户隔离从第一次提交就进入了检索层。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 96 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.2` · 分级 `track` · +3098.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。

#### 2. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `70.6` · 分级 `track` · +148.0/天 (实测24h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行“claude”。

#### 3. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.6` · 分级 `track` · +194.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境

#### 4. [koala73/worldmonitor](https://github.com/koala73/worldmonitor)
- **信号指标**：热度 `67.4` · 分级 `track` · +652.0/天 (实测24h)
- **概述**：开源实时全球情报仪表板、REST API 和 MCP 服务器。
- **核心与特点**：
  - 实时地缘政治、冲突、航运瓶颈、市场和国家风险。
  - 实时全球情报仪表板 - 统一的人工智能驱动的新闻聚合、地缘政治监控和基础设施跟踪…
  - 本地 AI — 使用 Ollama 运行所有内容，无需 API 密钥

#### 5. [Servo 0.9.0 (or November in Servo)](https://lobste.rs/s/9jz5ix)
- **信号指标**：热度 `65.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：加上 CSS 对齐内容和文本下划线偏移属性、随机函数和性能改进。
- **核心与特点**：
  - Servo 0.9.0 已发布，自 0.8.0 以来已有 585 次提交！
  - 这次我们在这篇博文中尝试一些不同的东西，而不是详细介绍每一个变化，我们将介绍……
  - 感谢所有促成此版本发布的 67 位贡献者。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 58 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：制造相关 `30` · 热度 `76.0` · 分级 `track` · +522.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。

#### 2. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：制造相关 `30` · 热度 `74.6` · 分级 `track` · +320.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。

#### 3. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **信号指标**：制造相关 `31` · 热度 `74.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：机器人使用代理必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，令牌消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……

#### 4. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：制造相关 `30` · 热度 `73.1` · 分级 `track` · +142.0/天 (实测24h)
- **概述**：Trending Hugging Face open-weight AI model for text generation.
- **核心与特点**：
  - 核心任务：text generation
  - 运行栈 / 框架：gguf
  - 关键能力标签：gguf, llama.cpp, local, qwen

#### 5. [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- **信号指标**：制造相关 `30` · 热度 `68.1` · 分级 `track` · +73.0/天 (实测24h)
- **概述**：Qwen4-35B-A3B 适用于分层。
- **核心与特点**：
  - 一个确定的词是指原始词的概率为 90% 或以上的词。
  - 36 个提示中最难的提示，Ultra 得分为 91.87%，Balanced 得分为 90.62%，Compact 得分为 75.62%。
  - 超级和平衡非常接近。当原文确定下一个单词时，Ultra 在 0.04% 的情况下会更改它，而 Balanced 在 0.13% 的情况下会更改它。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 59 | 13469 | 59 papers (5 cats) |
| `devto` | `devto` | `ok` | 29 | 7722 | 29 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `partial` | 36 | 8794 | desktop_systems_devtools: HTTP 403 (rate limited) |
| `github_trending` | `github` | `ok` | 111 | 18333 | 111 repos across 10 pages |
| `hackernews` | `hackernews` | `partial` | 30 | 20942 | recent: FetchTimeoutError: Source deadline exceeded for https://hn.algolia.com/api/v1/search_by_date |
| `huggingface_models` | `huggingface` | `ok` | 40 | 1043 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1465 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 1037 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 22 | 1084 | 22 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 24554 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
