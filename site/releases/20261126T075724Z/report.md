# TechPulse Radar 技术情报日报 (2026-11-26)

- **Run ID**: `20261126T075724Z`
- **基准时间 (UTC)**: `2026-11-26T07:57:24.997647+00:00`
- **发布状态**: `ok` — 核心源可用 6/7，公开实体 417 条
- **有效公开信号**: 417 条（制造/物理AI ≥30 分: 15 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 17 条 · LLM增强 0 条 · 中文翻译 61 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-11-26 技术情报雷达：覆盖 417 条公开技术信号**

- 增长最快 Top1：elementalsouls/Claude-BugHunter（+1577.8/天 (实测48h)）
- 高关注 Top1：1Password Security Incident（热度 76.0）
- 最新发布 Top1：Building on Nemotron 3.5 Parse: Open Data, Fine-Tuning, and Faster Inference（发布 11-26 05:05 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 15 项，重点关注：huawei-csl/MACaQ、How Well Do Vision-Language Scene Graphs Serve as Memory for Embodied Question Answering?、opensetlabs/openset-llm。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [Building on Nemotron 3.5 Parse: Open Data, Fine-Tuning, and Faster Inference](https://huggingface.co/blog/nvidia/building-on-nemotron-35-parse-open-data-fine-tunin)
- **标签 / 分级 / 依据**：`基础大模型` · `watch` · 频道匹配 30 · 发布 11-26 05:05 UTC
- **核心与特点**：我们最近发布了 NVIDIA Nemotron 3.5 Parse，这是一种紧凑的文档模型，可将页面图像转换为结构化数据，用于检索增强生成 (RAG) 和代理。现在，我们正在该版本的基础上构建合成训练数据集、微调配方和 DFlash2 推测器，以实现更快的推理。

#### 2. [Browser tabs as a container runtime](https://lobste.rs/s/hge0sd)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `watch` · Lobsters 5 pts · 发布 11-26 04:57 UTC
- **核心与特点**：tl;dr tabc 是一个容器运行时，类似于 runc，它在 Chromium 选项卡中运行每个容器。 docker run --runtime tabc alpine 工作并在一秒钟内启动。在 Mac 上，它不需要虚拟机管理程序，也不需要 Linux VM； Linux 适合所有人！尽管我非常喜欢 Nix，但不可否认 Docker 的便利性和普遍性。 特点：标签 ai, browsers, linux。

#### 3. [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://news.ycombinator.com/item?id=50651117)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 182 pts · 发布 11-26 03:36 UTC
- **核心与特点**：特点：属全网高关注通用技术创新或工程工具，建议结合团队工具链与工程实践持续观察。

#### 4. [Minipg: PostgreSQL as a Single Executable](https://news.ycombinator.com/item?id=50650892)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · HN 91 pts · 发布 11-26 03:00 UTC
- **核心与特点**：minipg 是 PostgreSQL 作为一个可执行文件，随时可用，无需配置服务器。 .pgdb 目录是数据库：它的数据、配置、凭据和 Postgres 版本都位于其中，并且 minipg app.pgdb 在其上打开一个 psql shell。服务器在命令需要时启动，并在空闲时自行停止。 minipg 嵌入 Docker Hub 的 postgres:18-alpine 映像并使用 h9 运行它，用作 Zig 库。

#### 5. [Explore the PyTorch Day China 2026 Schedule](https://pytorch.org/blog/explore-the-pytorch-day-china-2026-schedule)
- **标签 / 分级 / 依据**：`机器学习与深度学习` · `watch` · 频道匹配 45 · 发布 11-26 02:44 UTC
- **核心与特点**：下一波人工智能创新浪潮正在发生。与开发人员、研究人员、工程师和行业领导者一起推动这一进步，参加 2026 年 PyTorch 中国日（将于 12 月 12 日在北京举行）。这项由社区驱动的活动由阿里云、AMD 和 PyTorch 基金会共同主办，汇聚了塑造开源 AI 未来的人员和技术。 特点：标签 Announcements, Blog。

#### 6. [Bare Metal Qwen](https://news.ycombinator.com/item?id=50648365)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 135 pts · 发布 11-25 22:15 UTC
- **核心与特点**：三个完整的大语言模型(LLM)项目以 100% 纯 x86-64 NASM 程序集编写。零 C、零 C++、零 Rust、零 libc、零 libm、零运行时依赖项。直接用“nasm”组装并用“ld”链接。每个数学内核（\`expf\`、\`sincosf\`、\`RMSNorm\`、\`RoPE\`、\`SiLU\`、\`Softmax\`）、AVX2+FMA+F16C GEMM/GEMV 引擎、BPE 分词器、\`clone()\`/\`futex()\` 线程池、裸机 SMP 内核、分析反向传递、AdamW…。

#### 7. [Scott Aaronson on recent complexity theory AI achievements](https://lobste.rs/s/ilit8q)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 37 pts · 发布 11-25 21:52 UTC
- **核心与特点**：我觉得我之前的帖子（和帖子标题）、播客和演讲未能完全公正地反映现在正在发生的事情的严重程度，所以我再次尝试。昨晚，我们邀请朋友和同事来吃晚饭。我们仍在尝试处理 OpenAI 和 Anthropic 对 VP ≠ VNP 的证明——显然，紧随 Alpöge/Anthropic 对黎曼猜想的证明之后，这已经感觉像是上周的新闻了。 特点：标签 compsci, math。

#### 8. [Much shorter version of GRH Lean verification from Anthropic](https://news.ycombinator.com/item?id=50648050)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 425 pts · 发布 11-25 21:48 UTC
- **核心与特点**：研究神器。不维护也不接受贡献。黎曼猜想和狄利克雷 L 函数的广义黎曼猜想的 Lean 4 证明，基于 Mathlib，仅使用公理“propext”、“Classical.choice”和“Quot.sound”。该证明基于 Levent Alpöge 和 Claude 的证明 (https://alpo.ge/remark.pdf)。这个开源仓库是一个较短的版本，是与我合作制作的。

#### 9. [Defang Security Incident](https://news.ycombinator.com/item?id=50648035)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 71 pts · 发布 11-25 21:47 UTC
- **核心与特点**：攻击者于 2026 年 11 月 12 日复制了 Defang 的生产凭证和我们主数据库的副本。暴露了什么，我们做了什么，以及 Defang 用户现在应该采取的步骤。 2026 年 11 月 12 日，攻击者复制了我们用于运行 Defang 的凭据，并下载了我们的主数据库的副本。以下是发生的事情、被曝光的事情、我们已经做了什么以及你应该做什么。

#### 10. [The New York Times warns photographers not to update Photoshop over AI features](https://news.ycombinator.com/item?id=50647673)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 334 pts · 发布 11-25 21:18 UTC
- **核心与特点**：《纽约时报》警告自由摄影师不要使用最新版本的 Adob​​e Photoshop，称其“以用户可能不明显的方式”使用人工智能。一封发送给自由摄影师的电子邮件称，Photoshop 的最新更新“以可能不明显的方式”使用人工智能。《纽约时报》要求自由摄影师不要使用最新版本的 Adob​​e Photoshop，因为 2027 年更新中的功能“以可能不明显的方式”使用人工智能。

#### 11. [Slow Ubuntu security response times](https://news.ycombinator.com/item?id=50647181)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 264 pts · 发布 11-25 20:38 UTC
- **核心与特点**：最近，我观察到 Ubuntu 对严重安全漏洞的响应 11 月 16 日，Linux 内核 TCP 堆栈中名为 NoisyTCP (CVE-2026-99288) 的远程内存损坏的详细信息已发布。九天后的今天，Ubuntu 仍未发布修复程序：其他发行版在详细信息发布时已提供修复程序。同样，影响 AMD 虚拟化的 KVM 主机逃逸 (CVE-2026-99312) 于 11 月发布18th 还没有修复 \[3\]：Ubuntu…。

#### 12. [Nfs2root: A 12-year-old pre-auth remote root in the Linux kernel&#x27;s NFS server](https://news.ycombinator.com/item?id=50647161)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 128 pts · 发布 11-25 20:35 UTC
- **核心与特点**：Linux 的 NFSv4.1 服务器中存在 12 年历史的堆溢出导致 tcp/2049 上未经身份验证的客户端损坏内核内存。补丁、暴露检查和检测。端口 2049 在文件服务器、NAS 设备、构建场和 Kubernetes 存储节点上开放。自 2014 年以来，监听它的 Linux 内核允许任何能够访问它的人在登录之前写入内核内存。我们指出了 OpenSec 的 Antara。它带着根外壳回来了。

#### 13. [Slow Ubuntu security response times](https://lobste.rs/s/wzlzlh)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · Lobsters 61 pts · 发布 11-25 20:10 UTC
- **核心与特点**：最近，我观察到 Ubuntu 对严重安全漏洞的响应 11 月 16 日，Linux 内核 TCP 堆栈中名为 NoisyTCP (CVE-2026-99288) 的远程内存损坏的详细信息已发布。九天后的今天，Ubuntu 仍未发布修复程序：其他发行版在详细信息发布时已提供修复程序。同样，影响 AMD 虚拟化的 KVM 主机逃逸 (CVE-2026-99312) 于 11 月发布18th 还没有修复 \[3\]：Ubuntu…。 特点：标签 linux, security。

#### 14. [How to Optimize NVFP4 Attention on NVIDIA RTX Blackwell Through Register Recycling](https://developer.nvidia.com/blog/how-to-optimize-nvfp4-attention-on-nvidia-rtx-blackwell-through-register-recycling)
- **标签 / 分级 / 依据**：`AI Agent` · `watch` · 频道匹配 30 · 发布 11-25 19:30 UTC
- **核心与特点**：在服务世界基础模型时，注意力可能是一个主要瓶颈，其中长序列使得推理计算要求很高。在 NVIDIA Hopper 和 NVIDIA Blackwell 数据中心 GPU 上，FlashAttention3 和 FlashAttention4 通过线程块内的 softmax 重叠矩阵乘法累加 (MMA) 操作来提高注意力性能。 特点：标签 Agentic AI / Generative AI, Developer Tools &amp; Techniques, Simulation / Modeling / Design, AI Inference。

#### 15. [AnyCam: Anything Can Represent Camera for Video Generation](https://arxiv.org/abs/2611.34944)
- **标签 / 分级 / 依据**：`计算机视觉与多模态` · `watch` · 频道匹配 84 · 发布 11-25 18:59 UTC
- **核心与特点**：Camera-controlled video generation re-renders a video along a target camera trajectory, yet moving the camera around an object, the most natural way to change the viewpoint of an object-centric scene, remains difficult. Existing methods condition either on camera parameters, which are scale-ambiguous in monocular video, or on explicit geometry such as warped point clouds or depth, which breaks down under large viewpoint changes. 特点：标签 cs.CV。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程` · `track` · ★ 23,448 · +1577.8/天 (实测48h)
- **核心与特点**：用于错误搜寻和外部红队工作的独立 Claude 技能包 · 85 种技能 · 16 个斜线命令 · 681 个披露报告模式（433 个现在单独引用和可审计），涵盖 24 个核心漏洞类别 · 企业身份 + 基础设施攻击矩阵 · 参与文件夹脚手架 · Burp MCP 集成 · 在授权的红队和错误搜寻活动中经过实战测试，以及公共培训平台（DVWA、OWASP Juice Shop、…。 特点：主力语言 Python。

#### 2. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 210,358 · +1066.9/天 (实测48h)
- **核心与特点**：知识基础设施让您的AI Agent变得更加聪明。 🔥 您可以通过三种方式使用 Firecrawl。该开源仓库包含 Firecrawl Local 和自托管服务器的代码，以及与这三者配合使用的 SDK。Firecrawl 本地版。在您自己的计算机上将 Firecrawl 作为一个二进制文件运行，将网站转换为干净的 markdown，作为 MCP 服务器插入您的 AI 代理，并在本地主机上提供 Firecrawl API。Firecrawl Cloud。 特点：主力语言 TypeScript。

#### 3. [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 73,344 · +1050.0/天 (实测48h)
- **核心与特点**：Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 和 Pi 的编辑图设计。 52 种图表类型。独立的 HTML + SVG。没有阴影。没有美人鱼的污点。一种Agent 技能，可以在您的品牌中将图表绘制为一个独立的 HTML + SVG 文件。 52 种图表类型。没有阴影。没有低质量 Mermaid 图表。 特点：主力语言 HTML。

#### 4. [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 65,917 · +936.2/天 (实测48h)
- **核心与特点**：CLI-Anything：使所有软件 Agent 原生化当今的软件为人类服务👨‍💻。明天的用户将成为代理🤖。 CLI-Anything：弥合 AI 代理和世界软件之间的差距 🌐 CLI-Hub：\`pip install cli-anything-hub\` 然后 \`cli-hub install \` — 浏览、安装和管理所有社区构建的 CLI。想添加您自己的吗？打开 PR — 中心会立即更新。 特点：主力语言 Python。

#### 5. [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 18,575 · +933.2/天 (实测48h)
- **核心与特点**：The only downloader you need. 下载器的集大成者。Fast where it matters. Every downloader is fast on a good connection. The real test is a bad one. Smart chunking without file merging. Auto-detects bandwidth. Real-browser TLS fingerprints, invisible to anti-bot checks. One app instead of five. Everything in one place, nothing watered down. \`HTTP\`, \`Magnet/BT\`, \`FTP\`, \`M3U8\`, \`MPEG-DASH\`, \`eD2k\`. 特点：主力语言 Python。

#### 6. [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 16,495 · +848.3/天 (实测48h)
- **核心与特点**：适用于播客、采访和游戏流的开源、本地优先的 AI 剪辑 - 具有内置的智能重构、字幕、封面和标题。英语 · 基础英语 · 现代语言 · 中文 · 西班牙语 · 葡萄牙语 · 波兰语 · 法语 · 印度尼西亚语 · 土耳其语 · 越南语 · 德语 ⭐ 免费、麻省理工学院许可、零订阅 — 一切都可以在您的机器上剪切和渲染。如果您觉得有用，请为该开源仓库加注星标！ 特点：主力语言 Python。

#### 7. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 75,335 · +827.4/天 (实测48h)
- **核心与特点**：一个AI Agent主导的搜索引擎，通过点赞、点赞和真钱来评分，而不是编辑。该项目 README跟踪当前的 v4 管道。运行时技能规范位于 Skills/last30days/SKILL.md 中，它是最新命令和设置行为的事实来源。 Claude Code（推荐 — 通过市场自动更新）：Codex、Cursor、Copilot、Gemini CLI 或 50 多个Agent 技能主机中的任何一个：（\`-g\` 为您的用户全局安装，可在所有项目中使用。 特点：主力语言 Python。

#### 8. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 326,885 · +758.3/天 (实测48h)
- **核心与特点**：Superpowers 是一种适用于编程 Agent的完整软件开发方法，建立在一组可组合技能和一些确保您的代理使用它们的初始指令之上。 特点：主力语言 Shell。

#### 9. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **标签 / 分级 / 依据**：`基础大模型` · `track` · ★ 71,265 · +757.3/天 (实测48h)
- **核心与特点**：此开源项目旨在完全从 0 开始，仅用 3 块钱成本与 2 小时训练时间，即可训练出规模约为 64M 的超小语言模型 MiniMind。 MiniMind 系列极其轻量，主线最小版本体积约为 GPT-3 的 $\\frac{1}{2700}$，力求让普通个人 GPU 也能快速完成训练与复现。 项目同时开源了大模型的极简结构与完整训练链路，覆盖 MoE、数据清洗、预训练（Pretrain）、监督微调（SFT）、LoRA、RLHF（DPO）、RLAIF（PPO / GRPO / CISPO）、Tool Use、Agentic RL、自适应思考与模型蒸馏等全过程代码。 MiniMind 同时拓展了视觉模态模型 MiniMind-V、多模态 Omni 模型 MiniMind-O、扩散语言模型（MiniMind-dLM）、线性模型（MiniMind-Linear），详见 Discussion。 特点：主力语言 Python。

#### 10. [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 6,656 · +708.6/天 (实测48h)
- **核心与特点**：在审阅者之前发现 App Store 和 Google Play 拒绝原因。 iOS 和 Android 应用程序的参考和预提交防护，清楚地说明扫描可以证明什么以及什么还需要人员。它不保证获得批准。请阅读 mjmirza.github.io/app-store-compliance 网站。如果这可以让你免遭一次拒绝，请留下一颗星，分叉它，然后继续。这就是整个问题。 特点：主力语言 Shell。

#### 11. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **标签 / 分级 / 依据**：`知识图谱与RAG` · `track` · ★ 78,658 · +542.7/天 (实测48h)
- **核心与特点**：不仅仅是 Notion 和 Miro。 AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。隐私第一、开源、可定制且随时可用。同时编写、绘制和计划一个注重隐私、本地优先、开源且随时可用的 Notion 和 Miro 替代方案。一个高度融合的平台，适合富有创意的头脑。 特点：主力语言 TypeScript。

#### 12. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 200,704 · +540.2/天 (实测48h)
- **核心与特点**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。有关Agent 技能标准的信息，请参阅agentskills.io。关于此开源仓库：此开源仓库包含的技能演示了Claude技能系统的可能性。这些技能范围从创意应用程序（艺术、音乐、设计）到技术任务（测试 Web 应用程序、MCP 服务器生成）到企业工作流程（通信、品牌推广等）。 特点：主力语言 Python。

#### 13. [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 11,252 · +425.9/天 (实测48h)
- **核心与特点**：为您的编程 Agent提供视频编辑器。 Claude Code、Cursor、Codex 或任何 MCP 客户端使用本地 FFmpeg 编辑您的素材，然后检查其自己的输出。没有云·没有API密钥·Python标准库caption.py --animate pop --karaoke fit.py --aspect 9:16 --fitcropsilence.py --threshold -35 为什么：“了解FFmpeg”的代理仍然猜测：它假设一个帧速率，选择一个容器无法容纳的编解码器，重新编码一个只需要流副本的文件，…。 特点：主力语言 Python。

#### 14. [cursor/plugins](https://github.com/cursor/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 19,618 · +346.4/天 (实测48h)
- **核心与特点**：Cursor plugin specification and official plugins. Official Cursor plugins for popular developer tools, frameworks, and SaaS products. Each plugin is a standalone directory at the repository root with its own \`.cursor-plugin/plugin.json\` manifest. 特点：主力语言 TypeScript。

#### 15. [Tracer-Cloud/opensre](https://github.com/Tracer-Cloud/opensre)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · ★ 15,622 · +339.9/天 (实测48h)
- **核心与特点**：OpenSRE: The open-source agent for CI/CD reliability Your CI tells you it broke, but not why or how to fix it. OpenSRE is a CLI agent that reads the failed run, traces the cause and pushes a fix for you to review. Self-hosted, with your own models. 🚧 Public Alpha: Core workflows are usable for early exploration, though not yet fully stable. The project is in active development, and APIs and integrations may evolve. 特点：主力语言 Python。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [1Password Security Incident](https://news.ycombinator.com/item?id=50644817)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 1373 pts · 热度 76.0
- **核心与特点**：1Password 发现涉及我们某些后端系统的安全事件。客户保管库未被访问并保持安全。 2026 年 11 月 19 日，1Password 开始调查攻击者访问员工公司 GitHub 帐户的迹象。攻击者使用该帐户访问源代码并将恶意代码推送到后端服务，后者下载与我们客户相关的管理数据。

#### 2. [2035 came early](https://lobste.rs/s/rkk6o8)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 127 pts · 热度 76.0
- **核心与特点**：tl;dr trynix.dev 现在启动 GUI 程序。尝试 Solitaire、GL gears、xeyes、a voice、theweatherovercurl 或 Firefox。我记得看过 Gary Bernhardt 的演讲《JavaScript 的诞生与消亡》，并爱上了 JavaScript 将如何主宰所有软件的故事，其中的故事虽然异想天开，但又极其严肃。 特点：标签 nix, wasm。

#### 3. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 326,885 · 热度 74.8
- **核心与特点**：Superpowers 是一种适用于编程 Agent的完整软件开发方法，建立在一组可组合技能和一些确保您的代理使用它们的初始指令之上。 特点：主力语言 Shell。

#### 4. [Marginalia Search, Money, C++, Rust, AI, stuff](https://lobste.rs/s/srb0dp)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 107 pts · 热度 74.2
- **核心与特点**：标题可能会检查文章没有支持。这只是一个简短的预计项目更新。没有太多新功能或任何要宣布的内容，过去几个月主要是错误修复和技术债务清理。搜索引擎的大部分重要部分都已经就位，虽然有很多东西可以做得更好，但我们不太可能直接看到大量的新功能，至少在不久的将来是这样。 特点：标签 c++, java, performance。

#### 5. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 229,276 · 热度 72.7
- **核心与特点**：开源人工智能编程 Agent。 特点：主力语言 TypeScript。

#### 6. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 210,358 · 热度 72.2
- **核心与特点**：知识基础设施让您的AI Agent变得更加聪明。 🔥 您可以通过三种方式使用 Firecrawl。该开源仓库包含 Firecrawl Local 和自托管服务器的代码，以及与这三者配合使用的 SDK。Firecrawl 本地版。在您自己的计算机上将 Firecrawl 作为一个二进制文件运行，将网站转换为干净的 markdown，作为 MCP 服务器插入您的 AI 代理，并在本地主机上提供 Firecrawl API。Firecrawl Cloud。 特点：主力语言 TypeScript。

#### 7. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 200,704 · 热度 71.9
- **核心与特点**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。有关Agent 技能标准的信息，请参阅agentskills.io。关于此开源仓库：此开源仓库包含的技能演示了Claude技能系统的可能性。这些技能范围从创意应用程序（艺术、音乐、设计）到技术任务（测试 Web 应用程序、MCP 服务器生成）到企业工作流程（通信、品牌推广等）。 特点：主力语言 Python。

#### 8. [Much shorter version of GRH Lean verification from Anthropic](https://news.ycombinator.com/item?id=50648050)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 425 pts · 热度 71.9
- **核心与特点**：研究神器。不维护也不接受贡献。黎曼猜想和狄利克雷 L 函数的广义黎曼猜想的 Lean 4 证明，基于 Mathlib，仅使用公理“propext”、“Classical.choice”和“Quot.sound”。该证明基于 Levent Alpöge 和 Claude 的证明 (https://alpo.ge/remark.pdf)。这个开源仓库是一个较短的版本，是与我合作制作的。

#### 9. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 198,528 · 热度 71.9
- **核心与特点**：用于将文件和办公文档转换为 Markdown 的 Python 工具。MarkItDown 使用当前进程的权限执行 I/O。与 open() 或 requests.get() 一样，它将访问进程本身可以访问的资源。在不受信任的环境中清理您的输入，并调用您的用例所需的最窄的“convert_*”函数（例如“convert_stream()”或“convert_local()”）。 特点：主力语言 Python。

#### 10. [github/spec-kit](https://github.com/github/spec-kit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 151,426 · 热度 70.3
- **核心与特点**：💫 帮助您开始使用 SDD 或任何其他流程的工具包！使用您的编程 Agent根据规范进行构建、修复错误或评估想法。 Spec Kit 是一个开源工具包，为 AI 编程 Agent提供结构化流程、可重用模板和记录结果。从现成的流程开始，进行定制，或者自带流程。 特点：主力语言 Python。

#### 11. [Why there are still no non-WebKit browsers on iOS](https://lobste.rs/s/sv2flr)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 83 pts · 热度 70.2
- **核心与特点**：苹果在欧盟允许 iOS 上使用替代浏览器引擎多年后，仍然没有推出采用 WebKit 之外的引擎的浏览器。 iPhone 上的 Firefox 在全球范围内快速增长。自 2024 年起，欧盟数字市场法案 (DMA) 开始要求 Apple 让人们选择默认浏览器，这一点在欧盟尤其如此；数百万人选择了 Firefox，iOS 上的日常使用量增加了一倍。人们想要选择手机上的浏览器。 特点：标签 browsers, ios。

#### 12. [I checked Clojure&#x27;s core with Lean and found 17 unreported bugs](https://lobste.rs/s/yyktrz)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 81 pts · 热度 69.8
- **核心与特点**：我读了 Koukyosyumei 的文章“我用 Lean 4 正式验证了著名的 Rust OSS，发现了很多 bug”（日文；标题的意思是“我用 Lean 4 正式验证了著名的 Rust OSS，发现了很多 bug”）。作者将著名的 Rust 项目移植成可以在 Lean 4 中证明的形式，在证明失败的情况下，他们在原始代码中发现了一个 bug。 特点：标签 clojure。

#### 13. [GPT-6.2 Astra is the first model to beat Googlers&#x27; code golf records](https://news.ycombinator.com/item?id=50601280)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 356 pts · 热度 69.8
- **核心与特点**：go/codegolf benchmark: frontier models vs. Google&#x27;s 2015 code golfers. TL;DR: I brought back 32 problems from a code-golf contest we played at Google in 2015 to see how frontier models compare with our old records. Each model gets 30 minutes per problem in each of eight languages to make its solution as short as it can. The leaderboard scores the byte counts, not just whether the code works.

#### 14. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **标签 / 分级 / 依据**：`基础大模型 / 端侧大模型与算力加速` · `track` · ★ 136,323 · 热度 69.7
- **核心与特点**：“llama.cpp”的主要目标是在本地和云端的各种硬件上以最少的设置和最先进的性能实现 LLM（和 MLLM）推理。 \`llama.cpp\` 项目构建在 ggml 库之上。 特点：主力语言 C++。

#### 15. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 131,547 · 热度 69.5
- **核心与特点**：An open-source remote desktop application designed for self-hosting, as an alternative to TeamViewer.We need your help to translate this README, RustDesk UI and RustDesk Doc to your native language The developers of RustDesk do not condone or support any unethical or illegal use of this software. Misuse, such as unauthorized access, control or invasion of privacy, is strictly against our guidelines. 特点：主力语言 Rust。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`基础大模型 / AI Agent / IT架构与系统工程` · `track` · ★ 1,586 · E2_early_breakout
- **核心与特点**：Google Antigravity 的延迟、令牌配额和工具调用加速器插件 English · 简体中文 · 快速入门 · 基准测试 · MCP 工具 · 分析报告 · 变更日志 \`agy-fast\` 是一个零依赖、符合策略的 Google Antigravity 本地 MCP 插件（CLI \`agy\`、Desktop 2.0 和 IDE）。 特点：主力语言 TypeScript，协议 MIT，标签 ai-agent, ai-coding, antigravity, antigravity-cli。

#### 2. [Minglink/dsh-jailbreak-workflow](https://github.com/Minglink/dsh-jailbreak-workflow)
- **标签 / 分级 / 依据**：`AI Agent / 基础大模型 / IT架构与系统工程` · `track` · ★ 1,268 · E2_early_breakout
- **核心与特点**：画布 → 计划提示词 → 模型执行 DeepSeek Harness 的软工作流插件：在画布上设计流程，编译成一份计划提示词，交给模型按计划执行。 连线可以带任意条件，顺序、并行、汇合、分支、循环、回退全都支持——插件里没有执行引擎，一切由当前会话中的模型完成。适合把能画成步骤图的活都交给它跑：多步编码任务、研究流水线、内容生产流水线；几百步的大图拖拽、平移照样满帧。 官方配套工作流合集：Minglink/dsh-workflows —— 现成的 \`.wflite.zip\` 工作流包，下载导入即用，已上架「破甲制作 v3」「破甲炼化 v2」「pojia-fullflow v1」三大工作流（见下文 📋 支持的工作流）。 实验阶段：功能和数据格式仍在调整，后续任何版本都可能包含不兼容的改动。 特点：主力语言 TypeScript，标签 ai-agents, ai-safety, arxiv-research, deepseek。

#### 3. [gogoymh/auto-ontology-mcp](https://github.com/gogoymh/auto-ontology-mcp)
- **标签 / 分级 / 依据**：`知识图谱与RAG / 基础大模型 / AI Agent` · `horizon` · ★ 548 · E2_early_breakout
- **核心与特点**：Auto Ontology MCP (\`auto-ontology-mcp\`) 将 NVIDIA Auto Ontology 的语义层带到任何 MCP 客户端，以完成两项工作：询问数据库。将其指向数据库，您已使用的模型（Claude Code、Codex、OpenClaw、Hermes Agent、Cursor、VS Code 或 Claude 和 ChatGPT 应用程序）将构建业务术语、审查连接并使用 SQL 回答问题，服务器根据本体和数据进行检查。保留个人知识库。 特点：主力语言 Python，协议 Apache-2.0，标签 chatgpt, claude, mcp, mcp-server。

#### 4. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent / 机器学习与深度学习 / 基础大模型` · `horizon` · ★ 480 · E2_early_breakout
- **核心与特点**：大多数新闻回测都会按日历日期将头条新闻与价格结合起来，因此收盘后发布的头条新闻会在收盘时进行交易。这里，每个头条新闻在发布的那一刻就到达了，订单在下一个开盘时填写，经历了三个冻结的市场：2020 年的崩盘、2022 年的熊市和 2026 年。 Llama、GPT、Claude 和 Gemini 盲目地交易它们，并给出名字，每个三个种子，在每个模型的训练截止之前和之后分别得分。 特点：主力语言 Python，协议 MIT，标签 ai-trading, algorithmic-trading, alpaca, backtesting。

#### 5. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`制造业与工业物理AI` · `horizon` · ★ 458 · E2_early_breakout
- **核心与特点**：张菊生 1 · 王克泽 2 · 林亮 1 斯坦福大学 · 2 X-Era AI 论文 · 首次发布 · 实验日志 · 复制 · 中文 首次研究发布 (v1)。该开源仓库附带 arXiv v1。第 2 版和真实机器人实验正在进行中。这里发布的结果来自模拟。项目状态 → GPT-6 Astra 读取预训练机器人策略的权重，并通过编辑 65 个令牌嵌入行来修复一类指令故障。 特点：主力语言 Python，协议 Apache-2.0，标签 model-editing, robotics, vision-language-action, weight-space-programming。

#### 6. [ShutongLiang/Neural-State-OS](https://github.com/ShutongLiang/Neural-State-OS)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 机器学习与深度学习` · `track` · ★ 407 · E2_early_breakout · 🏭 制造 `30`
- **核心与特点**：用于本地 AI 中的情感、感觉和体现的神经操作系统* 包含内容：Gemma 4 31B IT BF16 CUDA 运行时，主要高保真版本；用于 Apple 芯片和较低内存使用的 Gemma 4 12B IT 4 位 MLX 运行时；适用于两种型号尺寸的型号匹配 44 轴写入器库；后期作者读者、响应校准和规范化源归因用于干预、配对读出和流式聊天的本地 Web 界面；…。 特点：主力语言 Python，协议 Apache-2.0，标签 activation-steering, affective-computing, embodied-ai, gemma。

#### 7. [Minglink/dsh-workflows](https://github.com/Minglink/dsh-workflows)
- **标签 / 分级 / 依据**：`AI Agent / 基础大模型` · `horizon` · ★ 312 · E2_early_breakout
- **核心与特点**：工作流仓库 —— 面向 DeepSeek Harness 的现成 \`.wflite.zip\` 工作流合集 这里存放配合 dsh-jailbreak-workflow（\`dsh-workflow-lite 0.11.0\`）插件使用的现成工作流包（\`.wflite.zip\`），下载后导入插件即可直接运行。全仓工作流已通过 DSH 0.11.0 结构校验、Skill 哈希同步与数据流闭环检查。 还没装插件？去 dsh-jailbreak-workflow 看安装方法——网页版一条命令装好。 特点：主力语言 Python，协议 MIT，标签 adversarial-robustness, ai-agents, ai-safety, arxiv-research。

#### 8. [RoboEvo^2: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution](https://arxiv.org/abs/2611.34675)
- **标签 / 分级 / 依据**：`AI Agent / 制造业与工业物理AI` · `horizon` · ▲ 8 upvotes · E1_research_paper
- **核心与特点**：RoboEvo$^2$ 递归地共同进化编程 Agent工具和视觉语言动作策略，利用策略失败来发现可重用的技能和偏好蒸馏来改善运动控制，无需额外的人类演示即可取得巨大的成功。 特点：标签 vision-language-action policies, reasoning agents, coding agent, recursive harness-policy co-evolution，关联代码仓 kaiknower/roboevo2。

#### 9. [maomada/KubeAtlas](https://github.com/maomada/KubeAtlas)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程` · `track` · ★ 199 · E2_early_breakout
- **核心与特点**：Kubernetes 的自托管操作控制台。部署 KubeAtlas Hub 并将集群与 KubeAtlas Agent 连接起来，以查找失败的工作负载、跟踪依赖关系并查看发生了什么变化。版本 · 部署 Hub · 连接集群 · 使用 AI 部署 Hub 托管 Web 控制台并管理组织、集群访问和 MCP 凭据。代理在每个集群中运行并打开到集线器的出站连接。 特点：主力语言 Go，协议 Apache-2.0，标签 gitops, helm, kubernetes, kubernetes-dashboard。

#### 10. [VibeVideoAgent: Closing the Perceptual Loop for Code-Driven Video Generation](https://arxiv.org/abs/2611.34237)
- **标签 / 分级 / 依据**：`计算机视觉与多模态 / AI Agent` · `track` · ▲ 30 upvotes · E1_research_paper
- **核心与特点**：代码驱动的视频生成要求编程 Agent编写并运行渲染程序。这可以精确控制版式、数据可视化、同步音频和多镜头场景，并留下可编辑的项目。干净退出的程序仍然可以渲染重叠的标签、相机瞄准远离其主体、损坏的对象交互或不同步的旁白，并且这些都不会引发运行时错误。

#### 11. [jackulau/coding.sh](https://github.com/jackulau/coding.sh)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程 / 基础大模型` · `horizon` · ★ 158 · E2_early_breakout
- **核心与特点**：coding.sh 记录您的 AI 代理所做的事情：每次提示、模型调用、工具调用、文件更改及其成本。您可以在本地查看器中读取每次运行，并将出错的部分转入评估。您的会话保留在您的计算机上。在 Windows 上，运行“npx -pcoding.shcodingsh”，其中此页面显示“npxcoding.sh”，以及 Git Bash 中的脚本。在 PowerShell 和 cmd 中，键入“codingsh”以安装已安装的“coding.sh”。在新家中首次运行 npxcoding.sh 0.1.6。 特点：主力语言 TypeScript，协议 MIT，标签 agent-evals, agent-observability, ai-agents, claude-code。

#### 12. [db-branch/db-branch](https://github.com/db-branch/db-branch)
- **标签 / 分级 / 依据**：`IT架构与系统工程 / AI Agent` · `horizon` · ★ 117 · E2_early_breakout
- **核心与特点**：MySQL 和 PostgreSQL 的即时数据库分支位于您自己的服务器上。在几秒钟内创建大型数据库的写时复制分支，破坏它，重置它，然后扔掉它。 10 秒内在浏览器中尝试一下：（没有创建任何实际内容）。测试迁移，让 AI 代理放松，或者为每个拉取请求提供自己的数据库副本。 db-branch 创建一个没有复制任何内容的分支。基于 ZFS 克隆、自托管、Apache-2.0 构建。状态：1.0（GA）。 特点：主力语言 Go，协议 Apache-2.0，标签 ai-agents, continuous-integration, copy-on-write, database。

#### 13. [shanselman/gputaskman](https://github.com/shanselman/gputaskman)
- **标签 / 分级 / 依据**：`基础大模型` · `track` · ★ 3,842 · E2_early_breakout
- **核心与特点**：An \`htop\` for what&#x27;s inside your GPU, not just how full it is. Windows with NVIDIA/AMD telemetry and Intel WDDM activity, plus Linux and WSL support (NVIDIA everywhere, AMD and Intel on native Linux; see Linux and WSL) and macOS on Apple Silicon (see macOS). A terminal UI that connects per-process GPU memory and engine activity with loaded runtimes, model files, and Task Manager says &quot;15 GB used.&quot; This tries to answer: *by what? Model weights? KV cache? 特点：主力语言 Python，协议 MIT。

#### 14. [Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents](https://arxiv.org/abs/2611.34778)
- **标签 / 分级 / 依据**：`制造业与工业物理AI / AI Agent / 计算机视觉与多模态` · `horizon` · 频道匹配 100 · E1_research_paper
- **核心与特点**：Recent vision-language models (VLMs) can act as robot-use agents that understand diverse scenes and control robots through policy code and tools. However, they predict 3D gripper poses poorly even with extended reasoning, struggling with precise manipulation. 特点：标签 cs.RO。

#### 15. [Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs](https://arxiv.org/abs/2611.34914)
- **标签 / 分级 / 依据**：`制造业与工业物理AI / 基础大模型` · `horizon` · 频道匹配 75 · E1_research_paper
- **核心与特点**：Vision-language-action models (VLAs) are capable low-level controllers, but they tie where objects go to the layouts they were trained on: when objects are moved or obstacles block the way, they carry them to the wrong place or into collisions. Fine-tuning on new layouts needs robot data for each one and erodes skills the model already has. 特点：标签 cs.RO, cs.CV。

## 第二部分：自选关注频道速递（允许跨界重叠）

### 🤖 AI Agent（匹配 73 条 · 精选 Top 5）

#### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `74.8` · 分级 `track` · +758.3/天 (实测48h)
- **核心与特点**：Superpowers 是一种适用于编程 Agent的完整软件开发方法，建立在一组可组合技能和一些确保您的代理使用它们的初始指令之上。 特点：主力语言 Shell。

#### 2. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.7` · 分级 `track` · +205.7/天 (实测48h)
- **核心与特点**：开源人工智能编程 Agent。 特点：主力语言 TypeScript。

#### 3. [anthropics/skills](https://github.com/anthropics/skills)
- **信号指标**：热度 `71.9` · 分级 `track` · +540.2/天 (实测48h)
- **核心与特点**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。有关Agent 技能标准的信息，请参阅agentskills.io。关于此开源仓库：此开源仓库包含的技能演示了Claude技能系统的可能性。这些技能范围从创意应用程序（艺术、音乐、设计）到技术任务（测试 Web 应用程序、MCP 服务器生成）到企业工作流程（通信、品牌推广等）。 特点：主力语言 Python。

#### 4. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.1` · 分级 `track` · +177.4/天 (实测48h)
- **核心与特点**：Pi 是一个最小的、可扩展的Agent 工具，您可以自己制作。让 Pi 适应您的工作流程，而不是相反。使用扩展、技能、提示模板和主题自定义 Pi。将它们捆绑为 Pi 包并通过 npm 或 git 共享。 Pi 附带强大的默认设置，但跳过了子代理和计划模式等功能。让 Pi 构建你想要的东西，或者安装一个按照你的方式运行的包。 特点：主力语言 TypeScript。

#### 5. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.4` · 分级 `track` · +91.4/天 (实测48h)
- **核心与特点**：已经安装了吗？运行“codegraph update” 在 X 上关注 @getcodegraph 以获取更新。为什么选择 CodeGraph？：当 AI 代理需要理解代码（回答问题或进行更改）时，它会以缓慢的方式发现结构：grep、glob 和 Read，一次一个文件，手动重建调用路径和依赖项。在开始真正的工作之前，这是一堆工具调用和往返。 CodeGraph 在一次调用中向代理提供其所需的确切代码。 特点：主力语言 TypeScript。

### 🧠 基础大模型（匹配 83 条 · 精选 Top 5）

#### 1. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `69.7` · 分级 `track` · +101.9/天 (实测48h)
- **核心与特点**：“llama.cpp”的主要目标是在本地和云端的各种硬件上以最少的设置和最先进的性能实现 LLM（和 MLLM）推理。 \`llama.cpp\` 项目构建在 ggml 库之上。 特点：主力语言 C++。

#### 2. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.1` · 分级 `track` · +177.4/天 (实测48h)
- **核心与特点**：Pi 是一个最小的、可扩展的Agent 工具，您可以自己制作。让 Pi 适应您的工作流程，而不是相反。使用扩展、技能、提示模板和主题自定义 Pi。将它们捆绑为 Pi 包并通过 npm 或 git 共享。 Pi 附带强大的默认设置，但跳过了子代理和计划模式等功能。让 Pi 构建你想要的东西，或者安装一个按照你的方式运行的包。 特点：主力语言 TypeScript。

#### 3. [rtk-ai/rtk](https://github.com/rtk-ai/rtk)
- **信号指标**：热度 `67.1` · 分级 `track` · +117.8/天 (实测48h)
- **核心与特点**：AI 编程 Agent的成本降低引擎。安装它并忘记它，然后使用管道随心所欲。 ① 安装即忘：命令输出减少高达 90%。测试运行、差异、日志和构建在代理读取之前会被压缩。 100 多个命令，每个命令不到 25 毫秒，无需配置，工作方式没有任何变化。 \`rtk Gain\` 显示您保存的内容。 ② 管道走得更远，能走多远。 特点：主力语言 Rust。

#### 4. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.4` · 分级 `track` · +91.4/天 (实测48h)
- **核心与特点**：已经安装了吗？运行“codegraph update” 在 X 上关注 @getcodegraph 以获取更新。为什么选择 CodeGraph？：当 AI 代理需要理解代码（回答问题或进行更改）时，它会以缓慢的方式发现结构：grep、glob 和 Read，一次一个文件，手动重建调用路径和依赖项。在开始真正的工作之前，这是一堆工具调用和往返。 CodeGraph 在一次调用中向代理提供其所需的确切代码。 特点：主力语言 TypeScript。

#### 5. [ZhuLinsen/daily_stock_analysis](https://github.com/ZhuLinsen/daily_stock_analysis)
- **信号指标**：热度 `66.1` · 分级 `track` · +260.9/天 (实测48h)
- **核心与特点**：LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。 LLM-powered multi-market stock analysis system with multi-source market data, real-time news, decision dashboard, automated notifications, and cost-free scheduled runs.🤖 基于 AI 大模型的 A股/港股/美股/日股/韩股/台股自选股智能分析系统，每日自动分析并推送「决策仪表盘」到企业微信/飞书/Telegram/Discord/Slack/邮箱 🔎 不知道选哪只股？ 特点：主力语言 Python。

### 📱 端侧大模型与算力加速（匹配 37 条 · 精选 Top 5）

#### 1. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `69.7` · 分级 `track` · +101.9/天 (实测48h)
- **核心与特点**：“llama.cpp”的主要目标是在本地和云端的各种硬件上以最少的设置和最先进的性能实现 LLM（和 MLLM）推理。 \`llama.cpp\` 项目构建在 ggml 库之上。 特点：主力语言 C++。

#### 2. [alibaba/MNN](https://github.com/alibaba/MNN)
- **信号指标**：热度 `57.3` · 分级 `track` · +7.5/天 (实测48h)
- **核心与特点**：\[2026/11/04\] 我们发布了MNN-Pocket-0.3B，一个3亿参数的移动应用原生语言模型，用于中/英文指令跟随。 MNN 团队围绕智能手机应用程序的任务要求和资源预算共同设计了其架构、训练方法和推理引擎。支持32K上下文； INT4 (W4A16) QAT MNN 构建仅占用 173 MB，在 iPhone 18 Pro 上的测试中实现了 350 tok/s 的解码吞吐量。在 Apache 2.0 下发布。 特点：主力语言 C++。

#### 3. [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)
- **信号指标**：热度 `57.1` · 分级 `track` · +31.3/天 (实测48h)
- **核心与特点**：Speech-to-text, text-to-speech, speaker diarization, speech enhancement, source separation, and VAD using next-gen Kaldi with onnxruntime without Internet connection. Support embedded systems, Android, iOS, HarmonyOS, Raspberry Pi, RISC-V, RK NPU, Axera NPU, Ascend NPU, x86_64 servers, websocket server/client, support 12 programming languages。 特点：主力语言 C++。

#### 4. [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino)
- **信号指标**：热度 `55.7` · 分级 `track` · +182.4/天 (实测48h)
- **核心与特点**：Open-source software toolkit for optimizing and deploying deep learning models. Documentation • Blog • Key Features • Tutorials • Integrations • Benchmarks • Generative AI Inference Optimization: Boost deep learning performance in computer vision, automatic speech recognition, generative AI, natural language processing with large and small language models, and many other common tasks. 特点：主力语言 C++。

#### 5. [Agentic LongLive: Asynchronous Agentic Memory for Long Video Generation](https://arxiv.org/abs/2611.34907)
- **信号指标**：热度 `52.6` · 分级 `deep_eval` · 增速待积累 (unknown)
- **核心与特点**：实时自回归视频生成器可以传输几分钟的视频并即时接受新的提示，但很难在长互动故事中保持人物、物体和地点的一致。代理系统为离线多镜头生成提供这样的内存，但它们提前读取整个脚本，在生成每个镜头之前对其进行规划，并重新生成失败的镜头，这是直播流所不允许的。 特点：标签 cs.CV，关联代码仓 nvlabs/longlive，多源共振（arxiv/huggingface）。

### 👁️ 计算机视觉与多模态（匹配 30 条 · 精选 Top 5）

#### 1. [Improving and Expanding Video Editing Capabilities Without Videos](https://arxiv.org/abs/2611.34941)
- **信号指标**：热度 `64.8` · 分级 `deep_eval` · 增速待积累 (unknown)
- **核心与特点**：图像编辑模型可以遵循广泛的指令，但视频编辑模型仍然落后，部分原因在于收集配对源和编辑视频的难度。是否可以将高级图像编辑功能转移到视频编辑器而无需新的配对视频？我们引入了图像到视频传输 (I2VT)，它改进了预训练的视频编辑器，并将其扩展到使用图像编辑器的新编辑任务。 特点：标签 cs.CV, Image-to-Video Transfer (I2VT), pretrained video editors, image editor，关联代码仓 horizonwind2004/i2v-transfer，多源共振（arxiv/huggingface）。

#### 2. [Sage-Med: Scaling Medical Multimodal Intelligence](https://arxiv.org/abs/2611.34575)
- **信号指标**：热度 `56.8` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：为医学多模式大语言模型（MLLM）建立有效的缩放法则仍然是一个持久且根本的挑战。我们的系统评估表明，现有的医学 MLLM 在一系列医疗任务中往往表现不佳，而缩放模型大小主要提高文本能力而不是多模态感知，并且启用推理模式无法缩小这种视觉差距。 特点：关联代码仓 sage-med/sage-med-preview。

#### 3. [VibeVideoAgent: Closing the Perceptual Loop for Code-Driven Video Generation](https://arxiv.org/abs/2611.34237)
- **信号指标**：热度 `54.4` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：代码驱动的视频生成要求编程 Agent编写并运行渲染程序。这可以精确控制版式、数据可视化、同步音频和多镜头场景，并留下可编辑的项目。干净退出的程序仍然可以渲染重叠的标签、相机瞄准远离其主体、损坏的对象交互或不同步的旁白，并且这些都不会引发运行时错误。

#### 4. [Agentic LongLive: Asynchronous Agentic Memory for Long Video Generation](https://arxiv.org/abs/2611.34907)
- **信号指标**：热度 `52.6` · 分级 `deep_eval` · 增速待积累 (unknown)
- **核心与特点**：实时自回归视频生成器可以传输几分钟的视频并即时接受新的提示，但很难在长互动故事中保持人物、物体和地点的一致。代理系统为离线多镜头生成提供这样的内存，但它们提前读取整个脚本，在生成每个镜头之前对其进行规划，并重新生成失败的镜头，这是直播流所不允许的。 特点：标签 cs.CV，关联代码仓 nvlabs/longlive，多源共振（arxiv/huggingface）。

#### 5. [Likely7/Veyra-NRVideo](https://github.com/Likely7/Veyra-NRVideo)
- **信号指标**：热度 `51.3` · 分级 `track` · +173.9/天 (实测48h)
- **核心与特点**：视频教程 / Video tutorials ： Veyra 2.2.1 · Download and release notes Highlights: NR controls: each NR layer&#x27;s Enhancement delta → Total strength now reaches 5. Picture control defaults off; enable it and select Automatic or Manual. Automatic values now adapt separately to styles 0/1/2, with an amount slider (0 retains raw strength, 1 applies full correction). 特点：主力语言 C++。

### 📊 机器学习与深度学习（匹配 45 条 · 精选 Top 5）

#### 1. [ggml-org/ggml](https://github.com/ggml-org/ggml)
- **信号指标**：热度 `57.1` · 分级 `track` · +16.9/天 (实测48h)
- **核心与特点**：用于机器学习的张量库。 特点：主力语言 C++。

#### 2. [Sage-Med: Scaling Medical Multimodal Intelligence](https://arxiv.org/abs/2611.34575)
- **信号指标**：热度 `56.8` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：为医学多模式大语言模型（MLLM）建立有效的缩放法则仍然是一个持久且根本的挑战。我们的系统评估表明，现有的医学 MLLM 在一系列医疗任务中往往表现不佳，而缩放模型大小主要提高文本能力而不是多模态感知，并且启用推理模式无法缩小这种视觉差距。 特点：关联代码仓 sage-med/sage-med-preview。

#### 3. [Agentic LongLive: Asynchronous Agentic Memory for Long Video Generation](https://arxiv.org/abs/2611.34907)
- **信号指标**：热度 `52.6` · 分级 `deep_eval` · 增速待积累 (unknown)
- **核心与特点**：实时自回归视频生成器可以传输几分钟的视频并即时接受新的提示，但很难在长互动故事中保持人物、物体和地点的一致。代理系统为离线多镜头生成提供这样的内存，但它们提前读取整个脚本，在生成每个镜头之前对其进行规划，并重新生成失败的镜头，这是直播流所不允许的。 特点：标签 cs.CV，关联代码仓 nvlabs/longlive，多源共振（arxiv/huggingface）。

#### 4. [pytorch/torchtitan](https://github.com/pytorch/torchtitan)
- **信号指标**：热度 `51.2` · 分级 `track` · +8.9/天 (实测48h)
- **核心与特点**：用于大规模训练前和训练后生成 AI 模型的 PyTorch 原生平台 快速入门 · 模型 · 功能 · RL · 文档 · 贡献 \`torchtitan\` 是大规模训练的洁净室、PyTorch 原生实现。一个可读的代码库采用从预训练到监督微调再到强化学习的模型，组合 FSDP、张量、管道、上下文和专家并行性，而无需重写模型。 特点：主力语言 Python。

#### 5. [RikiyaT/lm_understand-logs](https://github.com/RikiyaT/lm_understand-logs)
- **信号指标**：热度 `42.2` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：Complete logs of the experiments in the blog post &#x27;LLMs can understand and write neural network weights&#x27;. The complete logs of every experiment in the blog post *Sparks of Weight Space Programming: LLMs can understand and write neural network weights*. 特点：主力语言 Python。

### 🕸️ 知识图谱与RAG（匹配 6 条 · 精选 Top 5）

#### 1. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.4` · 分级 `track` · +542.7/天 (实测48h)
- **核心与特点**：不仅仅是 Notion 和 Miro。 AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。隐私第一、开源、可定制且随时可用。同时编写、绘制和计划一个注重隐私、本地优先、开源且随时可用的 Notion 和 Miro 替代方案。一个高度融合的平台，适合富有创意的头脑。 特点：主力语言 TypeScript。

#### 2. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.4` · 分级 `track` · +91.4/天 (实测48h)
- **核心与特点**：已经安装了吗？运行“codegraph update” 在 X 上关注 @getcodegraph 以获取更新。为什么选择 CodeGraph？：当 AI 代理需要理解代码（回答问题或进行更改）时，它会以缓慢的方式发现结构：grep、glob 和 Read，一次一个文件，手动重建调用路径和依赖项。在开始真正的工作之前，这是一堆工具调用和往返。 CodeGraph 在一次调用中向代理提供其所需的确切代码。 特点：主力语言 TypeScript。

#### 3. [ModernRelay/omnigraph](https://github.com/ModernRelay/omnigraph)
- **信号指标**：热度 `47.7` · 分级 `track` · +20.9/天 (实测48h)
- **核心与特点**：具有分支和类型本体的对象存储本机图形数据库。统一检索引擎（向量/BM25/图） · Git 风格的工作流程 · 开放数据格式 (Lance) Omnigraph 专为长程(Long-Horizon)代理引入的新工作负载而设计：多个代理共享类型化的世界模型，以持续检索和更新上下文并协调工作。代理和 UI 可以成为持久状态的瘦无状态消费者。 特点：主力语言 Rust。

#### 4. [gogoymh/auto-ontology-mcp](https://github.com/gogoymh/auto-ontology-mcp)
- **信号指标**：热度 `37.2` · 分级 `horizon` · 增速待积累 (unknown)
- **核心与特点**：Auto Ontology MCP (\`auto-ontology-mcp\`) 将 NVIDIA Auto Ontology 的语义层带到任何 MCP 客户端，以完成两项工作：询问数据库。将其指向数据库，您已使用的模型（Claude Code、Codex、OpenClaw、Hermes Agent、Cursor、VS Code 或 Claude 和 ChatGPT 应用程序）将构建业务术语、审查连接并使用 SQL 回答问题，服务器根据本体和数据进行检查。保留个人知识库。 特点：主力语言 Python，协议 Apache-2.0，标签 chatgpt, claude, mcp, mcp-server。

#### 5. [Knowledge-Base Gradient Descent: Self-Structuring Learning through Question Answering](https://arxiv.org/abs/2611.34841)
- **信号指标**：热度 `0.0` · 分级 `watch` · 增速待积累 (unknown)
- **核心与特点**：We consider the problem of constructing knowledge bases for applications based on large language models, in which the structure of a knowledge base determines how an application can retrieve and connect the information needed to answer a question. 特点：标签 cs.AI, cs.LG。

### 🏭 制造业与工业物理AI（匹配 26 条 · 精选 Top 5）

#### 1. [alibaba/MNN](https://github.com/alibaba/MNN)
- **信号指标**：制造相关 `31` · 热度 `57.3` · 分级 `track` · +7.5/天 (实测48h)
- **核心与特点**：\[2026/11/04\] 我们发布了MNN-Pocket-0.3B，一个3亿参数的移动应用原生语言模型，用于中/英文指令跟随。 MNN 团队围绕智能手机应用程序的任务要求和资源预算共同设计了其架构、训练方法和推理引擎。支持32K上下文； INT4 (W4A16) QAT MNN 构建仅占用 173 MB，在 iPhone 18 Pro 上的测试中实现了 350 tok/s 的解码吞吐量。在 Apache 2.0 下发布。 特点：主力语言 C++。

#### 2. [AIRIS: Benchmarking Social Embodied Intelligence in Egocentric Streaming Videos](https://arxiv.org/abs/2611.34347)
- **信号指标**：制造相关 `30` · 热度 `43.9` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：在人们周围运作的实体主体不仅必须识别社会线索，还要决定何时现有证据足够、是否进行干预以及如何在不违反社会规范的情况下做出反应。现有的基准通常单独评估这些能力或通过访问完整的视频来评估这些能力，从而掩盖了在线社交决策失败的地方。 特点：关联代码仓 airis-bench/airis。

#### 3. [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)
- **信号指标**：制造相关 `39` · 热度 `41.6` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：对您已有的硬件进行快速 LLM 推理。没有 GPU。 8 GB 内存。第一个模型：在具有 8 核和 8 GB RAM 的纯 CPU 机器上以每秒 17-20 个令牌的速度进行 27B LLM，大约是我们测试的第二快引擎的 4 倍。 Linux（或 WSL2），具有 AVX-512 的 CPU，8 GB RAM。第一次运行构建引擎并下载模型（~7.3 GB），然后打开聊天页面。详细信息 大语言模型(LLM)不是一个密封的盒子。 特点：主力语言 C++，协议 MIT，标签 ai, avx512, cpu-inference, edge-ai。

#### 4. [intrinsic-ai/intrinsic-core](https://github.com/intrinsic-ai/intrinsic-core)
- **信号指标**：制造相关 `16` · 热度 `39.4` · 分级 `track` · +5.5/天 (实测48h)
- **核心与特点**：Intrinsic Core™ provides an open, local runtime, SDK, and hardware agnostic, real-time control framework for industrial robotics. The goal is to make it easier and faster to build AI-enabled robotics applications by providing open, foundational building blocks—from simulation and 6-DoF perception to hardware execution. A pre-configured, local runtime that standardizes setup, with core robotics capabilities and services integrated to work together. 特点：主力语言 C++。

#### 5. [ROAM-Bench: Evaluating Embodied Active Spatial Intelligence through Evidence Verification](https://arxiv.org/abs/2611.33143)
- **信号指标**：制造相关 `30` · 热度 `38.0` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：Embodied spatial intelligence requires agents to gather information through exploration and interaction, then use it to reason and act. Existing benchmarks insufficiently distinguish correct outcomes from completion of these task requirements. We introduce ROAM-Bench to evaluate these abilities under robot motion and collision constraints. 特点：关联代码仓 rxjfighting/roam-bench。

### 🖥️ IT架构与系统工程（匹配 40 条 · 精选 Top 5）

#### 1. [Slow Ubuntu security response times](https://lobste.rs/s/wzlzlh)
- **信号指标**：热度 `65.4` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：最近，我观察到 Ubuntu 对严重安全漏洞的响应 11 月 16 日，Linux 内核 TCP 堆栈中名为 NoisyTCP (CVE-2026-99288) 的远程内存损坏的详细信息已发布。九天后的今天，Ubuntu 仍未发布修复程序：其他发行版在详细信息发布时已提供修复程序。同样，影响 AMD 虚拟化的 KVM 主机逃逸 (CVE-2026-99312) 于 11 月发布18th 还没有修复 \[3\]：Ubuntu…。 特点：标签 linux, security。

#### 2. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +30.3/天 (实测48h)
- **核心与特点**：ClickHouse® 是一个开源的面向列的数据库管理系统，可以实时生成分析数据报告。 特点：主力语言 C++。

#### 3. [juspay/hyperswitch](https://github.com/juspay/hyperswitch)
- **信号指标**：热度 `63.2` · 分级 `track` · +17.4/天 (实测48h)
- **核心与特点**：可组合的开源支付基础设施 我可以使用 Hyperswitch 做什么？快速入门（本地设置） 托管沙盒（无需设置） 社区和贡献 我可以使用 Hyperswitch 做什么？为什么选择 Hyperswitch？：Hyperswitch 是一种商业开源支付堆栈，专为实现规模、灵活性和开发人员体验而构建。 特点：主力语言 Rust。

#### 4. [October in Servo: video captions and inert content](https://lobste.rs/s/tf9ldm)
- **信号指标**：热度 `61.4` · 分级 `track` · 增速待积累 (unknown)
- **核心与特点**：Tags: browsers, release, rust, web。 特点：标签 browsers, release, rust, web。

#### 5. [t8y2/dbx](https://github.com/t8y2/dbx)
- **信号指标**：热度 `61.0` · 分级 `track` · +102.9/天 (实测48h)
- **核心与特点**：25 MB lightweight cross-platform database client for 100+ databases, including MySQL, PostgreSQL, SQLite, Redis, MongoDB, DuckDB, SQL Server, and Dameng. Built-in AI, MCP Server, CLI, desktop and Docker. \| 轻量级跨平台数据库管理工具，支持 MySQL、PostgreSQL、SQLite、Redis、MongoDB、达梦等 100+ 数据库，提供桌面端、Docker、CLI、内置 AI 助手和 MCP。 特点：主力语言 Rust。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 56 | 13936 | 56 papers (5 cats) |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 56 | 8045 | 56 rising repos |
| `github_trending` | `github` | `ok` | 126 | 11407 | 126 repos across 10 pages |
| `hackernews` | `hackernews` | `ok` | 55 | 3030 | 55 HN stories |
| `huggingface_models` | `huggingface` | `error` | 0 | 853 | ConnectError: \[WinError 10054\] 远程主机强迫关闭了一个现有的连接。 |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1431 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `error` | 0 | 879 | ConnectError: \[WinError 10054\] 远程主机强迫关闭了一个现有的连接。 |
| `lobsters` | `lobsters` | `ok` | 22 | 802 | 22 Lobsters stories |
| `rss_feeds` | `rss` | `partial` | 70 | 65362 | OpenCV Blog: HTTP 403; The Robot Report: HTTP 403; Google DeepMind: ConnectError: \[SSL: UNEXPECTED_EOF_WHILE_READING\] EOF occurred in violation of protocol (_ssl.c:1032); Google Research Blog: FetchTimeoutError: Source deadline exceeded for https://research.google/blog/rss/ |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
