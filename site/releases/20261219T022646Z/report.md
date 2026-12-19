# TechPulse Radar 技术情报日报 (2026-12-19)

- **Run ID**: `20261219T022646Z`
- **基准时间 (UTC)**: `2026-12-19T02:26:46.341043+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 1002 条
- **有效公开信号**: 965 条（制造/物理AI ≥30 分: 21 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 420 条 · LLM增强 0 条 · 中文翻译 142 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-19 · 共收录 965 条技术动态（跨源讨论 19 条）**

- 全网热议：qwen4（跨 4 平台共 16 条） — 代表：ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- 增长领跑：walidboulanouar/freefall（+4410.4/天 (实测20h)） — The #1 open-source alternative to OpenAI…
- 全网焦点：The irony behind Anna&#x27;s Archive shutdown（跨 2 平台共振 · 热度 100.0） — The same &quot;crime&quot;, two very different sent…
- 前沿突破：ActAlign: Action-Aware Representation Alignment for Generalizable Vision-Language-Action Models — ActAlign learns action-aware representation…
- 最新动态：Muse Video 2（发布 12-19 01:23 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 21 项，重点关注：How TARSBOT Is Moving Embodied…、zengxiong111/Foundation_of_Embo…、Build Your Next AI Project Usin…。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [Muse Video 2](https://news.ycombinator.com/item?id=50960160)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 35 pts · 发布 12-19 01:23 UTC
- **概述**：Muse Video 2。
- **核心与特点**：「Muse Video 2」高关注技术动态。

#### 2. [sgl-project/sglang 发布 v1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `watch` · 频道匹配 45 · 发布 12-19 00:26 UTC
- **概述**：Bump to v1.0.1。
- **核心与特点**：特点：关联代码仓 sgl-project/sglang。
- **工程评估**：附带开源代码仓。

#### 3. [Three bugs in Anthropic&#x27;s verified Rattle parser](https://news.ycombinator.com/item?id=50958822)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 267 pts · Lobsters +18 pts · 共振×2 · 发布 12-18 23:17 UTC
- **概述**：Rattle&#x27;s parser is formally verified against its grammar.
- **核心与特点**：
  - That grammar rejects three kinds of programs it was probably meant to accept.
  - Anthropic released it yesterday as a research preview, together with AnTT, the proof assistant its contracts and proofs are written in.
  - Here is one of the bugs.
- **工程评估**：跨 2 个平台讨论。

#### 4. [LePallas: Lean-Assisted Formal Verification of TPU Pallas Kernels](https://news.ycombinator.com/item?id=50958793)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `watch` · HN 17 pts · 发布 12-18 23:14 UTC
- **概述**：While custom TPU Pallas kernels are widely deployed to drive the performance of large-scale machine learning workloads, they are vulnerable to subtle defects in block tiling, output-block revisits, asynchronous Direct...
- **核心与特点**：
  - For the execution safety workflow, across 202 open source TPU Pallas kernels supported, the framework certifies the reliability of 138 kernel...
  - Among the 64 kernels without LePallas&#x27;s certification, 26 are confirmed to have violations.

#### 5. [Why Europe’s search data sharing mandate puts users’ privacy at risk](https://research.google/blog/why-europes-search-data-sharing-mandate-puts-users-privacy-at-risk)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · 官方前沿发布 · 发布 12-18 22:05 UTC
- **概述**：Our evaluation of the European Commission’s search data sharing mandate shows that it exposes millions of users in Europe to severe privacy risks, particularly given the abilities of modern AI tools.
- **核心与特点**：
  - People use Search for some of their most personal questions—about medical symptoms, financial worries, or things they wouldn&#x27;t ask out loud.
  - At Google, we have decades of experience safely handling these queries.
  - In Europe, the Digital Markets Act (DMA) requires Google to share Europeans’ search data—including their query text, ranked results, clicks, and...

#### 6. [Capturing a Diffusion Trajectory in a CUDA Graph Inside a Running Speech Service](https://pytorch.org/blog/capturing-a-diffusion-trajectory-in-a-cuda-graph-inside-a-running-speech-service)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 视觉、多模态与语音` · `track` · 官方前沿发布 · 发布 12-18 21:55 UTC
- **概述**：torch.cuda.graph is simple to use in an isolated benchmark.
- **核心与特点**：
  - Our harder lesson came when we moved a captured graph into a service where other work runs on other threads.
  - Using PyTorch 2.9 and NVIDIA CUDA 12.8 on one NVIDIA RTX PRO 6000 Blackwell GPU, a captured diffusion trajectory cut our median request time for...
  - This post covers what broke, what we changed and how we checked the result.

#### 7. [GTA VI Now Playable at 30 FPS on Linux](https://news.ycombinator.com/item?id=50957790)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 245 pts · 发布 12-18 21:47 UTC
- **概述**：Live tracker of every community effort to recompile, emulate or port the leaked Xbox Series build of GTA VI to PC, scored from groundwork to a game you can play to the end.
- **核心与特点**：
  - Overall progress \| community-tested in PortWatch Lab
  - Launchers, menus, multiplayer and fixes for the PC builds, nominated and tried by Lab testers.
  - The moves that matter around the leak: takedowns, confirmed leaks, legal news and scams.

#### 8. [Muse Glimmer 1.5](https://news.ycombinator.com/item?id=50957517)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 322 pts · 发布 12-18 21:24 UTC
- **概述**：Muse Glimmer 1.5。
- **核心与特点**：「Muse Glimmer 1.5」高关注技术动态。

#### 9. [It took me 13 years to build a successor to Excel VBA](https://lobste.rs/s/dwawx9)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · Lobsters 6 pts · 发布 12-18 21:14 UTC
- **概述**：What three architectures and thirteen years of building Python tools for Excel taught me about VBA.
- **核心与特点**：
  - However, combining VBA and MATLAB was hard, and deploying the MATLAB code to other users was a nightmare: everyone needed the bulky MATLAB...
  - This made me look for an open-source language that could do both parts: Excel automation and scientific computing.
  - I picked Python, as it had pywin32 for Excel automation, NumPy for numerical computing, and a young library called pandas for data analysis.

#### 10. [Redis confirms GitHub breach: Hijacked accounts hit signing key](https://news.ycombinator.com/item?id=50957204)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 185 pts · 发布 12-18 20:56 UTC
- **概述**：Redis confirmed hijacked GitHub accounts pushed secret-dumping workflows that reached its Linux APT signing key.
- **核心与特点**：
  - Full timeline, exposure, and fixes.
  - Redis confirmed on December 16, 2026 that stolen GitHub credentials, not a leaked API key in a repo, let an attacker push secret-dumping CI...
  - Two Redis engineers&#x27; GitHub accounts were used to plant the workflows, and one compromised build environment held the private key that signs the...

#### 11. [I resigned from Google today. I ran the AI interpretability team for 3 years](https://news.ycombinator.com/item?id=50956920)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 134 pts · 发布 12-18 20:30 UTC
- **概述**：I resigned from Google today. I ran the AI interpretability team for 3 years。
- **核心与特点**：「I resigned from Google today. I ran the AI interpretability team for 3 years」高关注技术动态。

#### 12. [v8.4.248 - Ultralytics 8.4.248 Read text faster from images and dense PDFs with YOLO-OCR (#27840)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.248)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 端侧大模型与本地推理` · `watch` · 频道匹配 91 · 发布 12-18 20:10 UTC
- **概述**：YOLO-OCR is faster and easier to use for images and dense documents, with new recognition runtime options and better support for per-image settings.
- **核心与特点**：
  - Key Changes Simpler inputs: Reuse one OCR instance to read image paths, PIL images, or NumPy arrays.
  - Turn off box drawing when you only need extracted text.
  - More control per image: Override detector settings such as image size and detection limit without reloading the models.
- **工程评估**：附带开源代码仓。

#### 13. [Show HN: 107.9 tok/s on one RTX 3090 with Mistral 5 Nano (95B)](https://news.ycombinator.com/item?id=50956530)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 214 pts · 发布 12-18 19:57 UTC
- **概述**：Mistral 5 Nano (95B) on one RTX 3090.
- **核心与特点**：
  - The 32K draft head dropped acceptance from 69.48% to 58.55%. MXFP4 reuse cost 1.5 warm tok/s.
  - The fastest decode setup read 4,096 input tokens at 576 tok/s. A separate run without drafts reached 1,618 tok/s with -ub 8192.
  - CPU sharing at 0.15 and 0.25 cost 8.7 and 9.2 warm tok/s against 0.00 without drafting.

#### 14. [Mathematical proof discovery with Gemini](https://research.google/blog/mathematical-proof-discovery-with-gemini)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · 官方前沿发布 · 发布 12-18 19:40 UTC
- **概述**：Aranyak Mehta for the Cogentic Team, Google Research。
- **核心与特点**：
  - As AI plays a growing role in mathematical research—increasingly contributing to open problems across the field—we share several recent...
  - In this blog post, we share several recent research milestones from our team and internal and external domain experts using Gemini models...
  - We invite the research community to explore our ongoing catalog of results on our website.

#### 15. [Nocera: BlueZ news 2026](https://lwn.net/Articles/1115151)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-18 19:36 UTC
- **概述**：Bastien Nocera has written a blog post about some of the things he&#x27;s been working on for the BlueZ Linux Bluetooth stack, as well as what&#x27;s next.
- **核心与特点**：
  - He notes the trouble the project has had with the old.org domain for the BlueZ project, working to move to the Meson build system, documentation...
  - He also hopes to expand the &quot; inner maintainer circle &quot; of the project: If your company is a member of the Bluetooth SIG and you have a vested...
  - We&#x27;re also looking to start a separate meeting and discussion channel on that same Slack space for core contributors from the community...

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 30,850 · +4410.4/天 (实测20h)
- **概述**：The #1 open-source alternative to OpenAI Skydive.
- **核心与特点**：
  - Voice + screen agent for macOS that works with any model.
  - On one screenshot, five typed judgments took 736 ms on the OpenAI Decisions API versus 2,619 ms to first text on the Responses API (single run...

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 194,601 · +2236.4/天 (实测20h)
- **概述**：Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex).
- **核心与特点**：
  - Available on desktop, mobile and remote runtime.
  - Bots inside your agent IDE.
  - Usage &amp; Accounts: see how much of your agent limits you&#x27;ve used and when they reset, and switch accounts without logging out.

#### 3. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `deep_eval` · ★ 26,217 · +1590.7/天 (实测20h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 14 种界面语言

#### 4. [PopostAI/popost](https://github.com/PopostAI/popost)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `track` · ★ 4,856 · +1211.0/天 (实测20h)
- **概述**：Remake viral videos and image posts with AI agents.
- **核心与特点**：
  - Turn links from 10+ platforms, including TikTok, Instagram, and YouTube, into editable projects.
  - 200+ templates and support for 20+ agents including Codex and Claude Code.
  - Remake any viral social video or image post

#### 5. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 4,110 · +1197.8/天 (实测20h)
- **概述**：Cinematic launch films and motion design from code, directed by your coding agent.
- **核心与特点**：
  - Watch with sound · 60 seconds · 1080p60
  - Cinetic v3 is a motion design skill for coding agents.
  - Give your agent a brief for a launch, a feature demo, a product update or an explainer.

#### 6. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 352,100 · +1134.3/天 (实测20h)
- **概述**：Software engineering fundamentals matter more than ever.
- **核心与特点**：
  - Straight from my.agents directory
  - Ask you which issue tracker you want to use (GitHub, GitLab, local files, or anything else you describe)
  - The reusable interview primitive behind grill-me, grill-with-docs, triage, wayfinder and improve-codebase-architecture.

#### 7. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,365 · +1084.0/天 (实测20h)
- **概述**：Open-source ~17 MB Rust alternative to OpenAI Skydive for Linux, Windows &amp; macOS. &lt;6 ms capture, DeepSeek / Gemini Live / Ollama / any model + stdio MCP.
- **核心与特点**：
  - See docs/architecture.md and the v0.4.0 architecture note.
  - Local Confirm gate: Risky actions pause until you click Confirm on the local desktop overlay.
  - MCP callers and synthetic events cannot approve it.

#### 8. [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 73,637 · +1011.0/天 (实测20h)
- **概述**：from vibe coding to agentic engineering。
- **核心与特点**：
  - practice makes claude perfect
  - Andrej Karpathy (Founding Member, OpenAI) Workflow
  - Peter Steinberger (Creator of OpenClaw) Workflow

#### 9. [morluto/rea](https://github.com/morluto/rea)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 504,026 · +994.2/天 (实测20h)
- **概述**：Reverse engineer anything, Reimagine everything.
- **核心与特点**：
  - RE anything from app behavior down to native binaries.
  - See a feature you like.
  - Practice environments for agents. Build a local copy of a recorded web

#### 10. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 32,358 · +940.3/天 (实测20h)
- **概述**：A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender。
- **核心与特点**：
  - B-rep modeling, CLI, and MCP server
  - Export an assembly: Keep two named parts in one GLB with the CLI or MCP.
  - Declare your model unit with units(&quot;mm&quot;) (or sculta eval --unit mm; default metres) and .3mf/.step carry it, .glb is scaled to metres.
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 11. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 104,967 · +912.7/天 (实测20h)
- **概述**：The best way to control Claude Code, Codex and more from any computer or phone。
- **核心与特点**：
  - The open-source control plane for coding agents.
  - Remote ready. Run agents on any machine. Connect over your local network, Tailscale, or T3 Connect.
  - Your subscriptions. T3 Code does not resell tokens. It drives the agents you are already signed in to.

#### 12. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 5,717 · +794.2/天 (实测20h)
- **概述**：The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux.
- **核心与特点**：
  - Control your desktop by voice or text with ChatGPT or Gemini Live, or run offline with Ollama and Whisper.
  - Opensky is a free AI desktop agent for macOS, Windows and Linux.
  - A failed request never switches you to API billing.

#### 13. [51bodila/101-percent-of-astra-6.3](https://github.com/51bodila/101-percent-of-astra-6.3)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ★ 1,021 · +771.4/天 (实测20h)
- **概述**：unlock 101% of GPT-6.3 Astra, set up the way OpenAI&#x27;s engineers recommend.
- **核心与特点**：
  - full AGENTS.md, one install
  - config/astra.config.toml: a Codex profile with gpt-6.3-astra at medium effort, plus one optional line, off by default, for API-key users.
  - The system card says that &quot;when permission was required, GPT-6.3 Astra was also more likely to proceed without asking.&quot; The AGENTS.md rules...

#### 14. [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 机器学习与科学智能` · `track` · ★ 4,736 · +657.6/天 (实测20h)
- **概述**：ACE Music V1 Flash: text to whole songs on your own computer, streamed faster than they play.
- **核心与特点**：
  - A looped 2B language model, a DiT and an audio decoder for MLX, PyTorch/vLLM and C++.
  - Loop Is All You Need for SOTA Music Generation
  - On WildSongBench, Flash has the fastest first audio and the highest overall index of any open-weight model: 83.28, averaging the quality and...

#### 15. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 340,478 · +631.3/天 (实测20h)
- **概述**：An agentic skills framework &amp; software development methodology that works.
- **核心与特点**：
  - finishing-a-development-branch - Merge/PR decision workflow
  - Install from a local checkout
  - systematic-debugging - 4-phase root cause process (includes root-cause-tracing, defense-in-depth, condition-based-waiting techniques)

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [The irony behind Anna&#x27;s Archive shutdown](https://news.ycombinator.com/item?id=50950493)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 290 pts · Lobsters +137 pts · 共振×2 · 热度 100.0
- **概述**：The same &quot;crime&quot;, two very different sentences.
- **核心与特点**：
  - Updated: Included TIME reference for Dario Amodei.
  - Anna’s Archive shut down a few days ago.
  - Locked out of its servers by what looks like an enforcement action, with nobody claiming responsibility.
- **工程评估**：跨 2 个平台讨论。

#### 2. [Long Live Anna&#x27;s Archive](https://news.ycombinator.com/item?id=50951237)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 1157 pts · 热度 100.0
- **概述**：One of the greatest treasures of the internet, gone but not forgotten.
- **核心与特点**：
  - It&#x27;s been a while since I wrote something here, but this recent development warrants a break from my break.
  - I am fuming with anger, and I know I am not alone.
  - Anna&#x27;s Archive, the biggest public library in recorded human history gets taken down indefinitely.

#### 3. [Anna&#x27;s Archive Torrent Swarm Triage](https://news.ycombinator.com/item?id=50955002)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 903 pts · 热度 100.0
- **概述**：Want to refresh the data?
- **核心与特点**：
  - Clone the repo, run python3 scrape_swarm.py, and submit a PR with the updated JSON.
  - How much space can you give?
  - We&#x27;ll pick the most critical torrents that fit.

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 3839 likes · 聚合衍生×4 · 热度 99.5
- **概述**：DeepSeek-V4.1-Flash-1214 is an upgraded release building on DeepSeek-V4.1-Flash and DeepSeek-V4.1-Flash-1017, systematically addressing key limitations from earlier versions.
- **核心与特点**：
  - THU-ResearchMath is a private benchmark from Tsinghua University comprising 65 research-level mathematics problems._
  - Across our benchmarks, DeepSeek-V4.1-Flash-1214 achieves overall performance on par with open-source models several times its size, though it...
  - On OSWorld V2.1, scores marked with * are evaluated on the official offline subset (82 tasks without internet access) to prevent models from...
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [anthropics/rattle](https://github.com/anthropics/rattle)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · ★ 9,633 · HN +584 pts · 共振×2 · 热度 98.0
- **概述**：Rattle functions are annotated with requires and ensures contracts, which are expressed in AnTT.
- **核心与特点**：
  - Fast compilation: Rattle aims for 10x faster debug builds than Rust and fast incremental builds, with less than 100ms from an edit to a binary...
  - A verified zlib that decompresses whole files about 1.5x as fast as libdeflate, the fastest unverified library in our preliminary benchmark.
  - More targets: How should library crates be proven across multiple target architectures and operating systems?
- **工程评估**：跨 2 个平台讨论。

#### 6. [Gemini Helium](https://news.ycombinator.com/item?id=50953587)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 624 pts · 热度 97.0
- **概述**：Google introduces Gemini Helium to power high-volume workflows and coding tasks with lower latency and costs.
- **核心与特点**：
  - Bringing best-in-class intelligence with speed and efficiency for high volume workflows
  - SVP, Google DeepMind and Chief AI Architect, Google
  - We&#x27;re introducing Gemini Helium, our newest model built for speed, efficiency, and high-volume tasks.

#### 7. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 2487 likes · 聚合衍生×10 · 热度 96.0
- **概述**：This repository provides GGUF quantizations of Qwen4-35B-A3B in eight builds of two families.
- **核心与特点**：
  - token_embd.weight (248,320 x 2048 weights, 1.02 GB) is stored at BF16 in every build, the precision it has in the released checkpoint.
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf holds the same table at Q8_0 (21.76 GB).
  - A quantized embedding would make the download about 0.7 GB smaller and free no VRAM, so we keep it exact, and the first layer receives the...
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 8. [Muse Glimmer 1.5](https://news.ycombinator.com/item?id=50957517)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 322 pts · 热度 94.6
- **概述**：Muse Glimmer 1.5。
- **核心与特点**：「Muse Glimmer 1.5」高关注技术动态。

#### 9. [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · ★ 2,589 · HN +667 pts · 共振×2 · 热度 92.3
- **概述**：LTE on a $5 ESP32-S3: no modem chip, no SIM card.
- **核心与特点**：
  - The Wi-Fi radio becomes a software-defined LTE phone with a SoftSIM, real IP, UDP and TCP sockets.
  - Includes a receive-only cell scanner.
  - A real mobile network and real data.
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离 · 跨 2 个平台讨论。

#### 10. [Swarmholler: Search Anna&#x27;s Archive and other book and paper catalogs offline](https://news.ycombinator.com/item?id=50954980)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · HN 210 pts · 热度 87.6
- **概述**：Swarmholler is a local search engine for books and papers.
- **核心与特点**：
  - The SciMag index maps its DOI to record 44,768,452 and an MD5.
  - It lives in libgen.scimag44768000-44768999.zip, a 639,239,745-byte ZIP inside a torrent covering 100,000 paper IDs.
  - The two LibGen fiction collections share 945 torrent filenames.

#### 11. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `deep_eval` · ★ 84,631 · 热度 86.8
- **概述**：Run and train LLMs and diffusion models locally.
- **核心与特点**：
  - Supports GGUF, MLX, Qwen4, DeepSeek-V4.1, Gemma 4, FLUX and more.
  - Complete support: Supports reinforcement learning, LoRA, QLoRA, full fine tuning, pretraining, RL, GRPO, DPO, and FP8.
  - We support Multi GPU setups, NVIDIA, AMD, Intel GPUs, CPUs and the Vulkan backend.

#### 12. [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / AI Agent 与 AI 编程工程` · `deep_eval` · ♥ 721 likes · 聚合衍生×3 · 热度 85.8
- **概述**：Swift Qwen4-35B-A3B is UkisAI&#x27;s reasoning-efficient derivative of Qwen4-35B-A3B,。
- **核心与特点**：
  - We consider that unrealistic for local use, so we ran both models at token budgets most people can actually run: 200,000 tokens for...
  - Note: Qwen benchmarked Qwen4-35B-A3B on agent tasks with its full 1M-token context window.
  - GSQ-RCO GGUF (llama.cpp): ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- **工程评估**：已聚合 3 个同源量化变体。

#### 13. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 533 likes · 热度 82.8
- **概述**：Clef-2 is a multimodal decision model.
- **核心与特点**：
  - Backbone: Qwen/Qwen4-35B-A3B in BF16, including its vision encoder.
  - Joint schema head: a transformer head that reads the backbone&#x27;s final hidden states and scores the options for all questions jointly.
  - Output: one logit per allowed option. Apply a softmax per question for probabilities.

#### 14. [Introducing GPT-Live-1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · HN +405 pts · 共振×2 · 热度 82.5
- **概述**：GPT-Live-1.2 brings full-duplex video to ChatGPT and the OpenAI API.
- **核心与特点**：
  - It can see what you share while listening and responding to you in real time.
  - A new voice model that can listen, speak, and see—all at the same time
  - We’re introducing GPT‑Live‑1.2, our smartest and most natural-sounding voice model yet, with native support for full-duplex video.
- **工程评估**：跨 2 个平台讨论。

#### 15. [nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · ♥ 421 likes · 聚合衍生×1 · 热度 80.4
- **概述**：Qwen4-35B-A3B, uncensored, with the stock model&#x27;s rough edges fixed.
- **核心与特点**：
  - Tool-Eval-Bench rose from 87.0% to 91.7%, and 1.4 beat 1.3 on all three runs.
  - At high effort it used 13% fewer tokens at similar accuracy, so answers arrive sooner.
  - Knowledge. MMLU rose from 77.7% to 81.3%. Refusals stayed at 0.2%, and unboundBench cutoffs halved, from 32 to 16 out of 1,200.
- **工程评估**：已聚合 1 个同源量化变体。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [ActAlign: Action-Aware Representation Alignment for Generalizable Vision-Language-Action Models](https://arxiv.org/abs/2612.21677)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理 / 工业制造、产线互联与物理 AI` · `horizon` · ▲ 17 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：ActAlign learns action-aware representations by aligning vision-language model representations with action embeddings and sharing an action decoder with a diffusion action head, improving vision-language-action model...
- **核心与特点**：特点：标签 vision-language models (VLMs), vision-language-action models (VLAs), pretrained VLMs, embodied decision-making，关联代码仓 lydia-yang/actalign。
- **工程评估**：附带开源代码仓。

#### 2. [DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising](https://arxiv.org/abs/2612.29037)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `horizon` · ▲ 17 upvotes · E1_research_paper
- **概述**：Flow-matching action experts in world action models (WAMs) and vision-language-action models (VLAs) typically generate action chunks through iterative denoising.
- **核心与特点**：
  - We introduce DirectAct, a deterministic approach that preserves the architecture of both the conditioning backbone and the action expert.
  - We compare action generation methods in two Mixture-of-Transformers (MoT) models, Fast-WAM and a π-style VLA based on π_{0.5}.
  - Relative to ten-step flow matching, DirectAct speeds up the action expert by 7.74 to 9.47times and the full policy by 1.19 to 1.98times at a...
- **工程评估**：附带开源代码仓。

#### 3. [AutoCV-Bench: Can Frontier Models Autonomously Solve Computer Vision Problems?](https://arxiv.org/abs/2612.29408)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ▲ 39 upvotes · 共振×2 · E1_research_paper
- **概述**：Frontier models show strong semantic understanding, yet direct visual inference remains unreliable on precision-demanding tasks and costly at scale.
- **核心与特点**：
  - Instead of using them as predictors, we study autonomous computer vision engineering, where frontier models build deployable vision systems.
  - We introduce AutoCV-Bench , 46 application-level computer vision problems across six domains, diverse visual inputs, and practical challenges...
  - Across the benchmark, frontier models surpass the coding-agent baseline and reach human references on average, yet rankings depend on the...
- **工程评估**：跨 2 个平台讨论。

#### 4. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 30,850 · E2_early_breakout
- **概述**：The #1 open-source alternative to OpenAI Skydive.
- **核心与特点**：
  - Voice + screen agent for macOS that works with any model.
  - On one screenshot, five typed judgments took 736 ms on the OpenAI Decisions API versus 2,619 ms to first text on the Responses API (single run...

#### 5. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 5,956 · E2_early_breakout
- **概述**：Non-invasive MCP accelerator plugin for Google Antigravity (CLI/Desktop/IDE)。
- **核心与特点**：
  - cuts LLM turns (-34%), token quota (-31%), and upload traffic (-40%) without affecting native UI or diffs.
  - Latency, Token-Quota &amp; Tool-Call Accelerator Plugin for Google Antigravity
  - It combines batched local MCP tools with Antigravity&#x27;s locally allowlisted read_file (~7 ms, 46 KB/call inline, zero remote check)

#### 6. [Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction](https://arxiv.org/abs/2612.28983)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ▲ 13 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：Pelican-Sim 2.0 is a unified world model simulator that predicts visual outcomes of actions or instructions across navigation, driving, manipulation, and mobile manipulation using composable action videos, a...
- **核心与特点**：特点：标签 embodied intelligence, generative world models, composable control, heterogeneous supervision，关联代码仓 open-x-humanoid/pelican-sim2.0。
- **工程评估**：附带开源代码仓。

#### 7. [EgoCraft: A Recipe for Turning Human Experience into Robot Skills](https://arxiv.org/abs/2612.29351)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `horizon` · 频道匹配 100 · E1_research_paper · 🏭 制造 `45`
- **概述**：Egocentric human videos capture everyday manipulation at scale, providing diverse interactions and environmental contexts for robot policy learning.
- **核心与特点**：
  - However, unlike robot teleoperation data, they lack reliable action labels and differ in visual perspective and end-effector kinematics.
  - To begin with, we devise an automated data processing pipeline, which transforms raw recordings into a comprehensive training corpus spanning...
  - Building on this pipeline, we introduce EgoCraft, a vision-language-action (VLA) model pre-trained on over 100,000 hours of egocentric human...

#### 8. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,365 · E2_early_breakout
- **概述**：Open-source ~17 MB Rust alternative to OpenAI Skydive for Linux, Windows &amp; macOS. &lt;6 ms capture, DeepSeek / Gemini Live / Ollama / any model + stdio MCP.
- **核心与特点**：
  - See docs/architecture.md and the v0.4.0 architecture note.
  - Local Confirm gate: Risky actions pause until you click Confirm on the local desktop overlay.
  - MCP callers and synthetic events cannot approve it.

#### 9. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `track` · ♥ 640 likes · E2_early_breakout
- **概述**：Dexter-1 is built to be a manipulator for an LLM planner, but can be used on its own.
- **核心与特点**：
  - Code: Steelman-Labs/dexter holds the server, the client and the MCP.
  - Base model: Hcompany/Holo-3.1-0.8B, which is built on Qwen 3.5 0.8B.
  - the newest screen frame and a frame from 200 ms earlier

#### 10. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `horizon` · ★ 1,257 · E2_early_breakout
- **概述**：Turn any data (text, PDF, Office, HWP, images, audio, video) into a verified, schema-grounded ontology with provenance。
- **核心与特点**：
  - stateless Rust CLI, HTTP &amp; gRPC engine.
  - Text, documents, images, audio, and video become schema-grounded entities and relations,
  - A schema exported from auto-ontology-mcp or Meta Ontology Lean

#### 11. [web-casa/divemakeup](https://github.com/web-casa/divemakeup)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `deep_eval` · ★ 774 · HN +274 pts · 共振×2 · E2_early_breakout
- **概述**：Open-source ~30 MB Go alternative to OpenAI Skydive for macOS 14+, Windows &amp; Linux。
- **核心与特点**：
  - real-time voice, click-through screen annotation, read-only by default, BYOK (Qwen, Gemini Live, OpenAI, Ollama) &amp; MCP.
  - 4-Tier Model Studio &amp; Profiles: 4 one-click profiles (Offline Practice, Local Private, Balanced Hybrid, Flagship Cloud), L0/L1/L2/L3...
  - Whiteboard DSL v2 &amp; $0 GuideMode: 60fps progressive vector ink strokes, bbox feedback + incremental erase(ids), $0 local GuideMode &amp;...
- **工程评估**：跨 2 个平台讨论。

#### 12. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `horizon` · ★ 755 · E2_early_breakout
- **概述**：An open-source context system for AI agents and teams.
- **核心与特点**：
  - Agentic Dropbox with memory and more: people and agents share versioned files and knowledge, and each agent gets cited context for its task.
  - One call returns the cited passages and memories a task needs within its token budget: on 1,540 LoCoMo questions, 82% fewer input tokens than...
  - Load fewer tools: /mcp?toolsets=core,memory loads the core and memory toolsets and cuts the tool definitions an agent loads per connection by...

#### 13. [ARC-AGI-3D: Benchmarking Task Execution from Abstract Goals in Simulated 3D Environments](https://arxiv.org/abs/2612.28817)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ▲ 69 upvotes · E1_research_paper
- **概述**：How well can agents execute tasks from abstract goals through visual interaction in 3D environments?
- **核心与特点**：
  - We introduce ARC-AGI-3D, a physics-based benchmark spanning 12 scenes, five domains, and 48 tasks (L1-L4) along two complementary axes: two...
  - Each task pairs a standard and an abstract prompt under matched starts and predicates (96 variants), probing rule discovery, planning, memory...
  - In High-Level evaluations across ten configurations and 20 humans, the top agent solves 45.8% of independent variants (44/96) versus 88.1% for...
- **工程评估**：附带开源代码仓。

#### 14. [AASIST4: A Large-Scale Study of Speech Deepfake Detection across Foundation Models, Data and Benchmarks](https://arxiv.org/abs/2612.23279)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `deep_eval` · ▲ 338 upvotes · E1_research_paper
- **概述**：Speech deepfake detectors that look solved on their own benchmark break down on audio from new generators, languages and channels, which is exactly where they are needed.
- **核心与特点**：
  - We evaluate it on 15 public test benchmarks, plus five new Arabic, Russian and dysarthric ones.
  - On the 15, AASIST4 reaches a pooled EER of 4.05%, four times lower than the best released detector scored on all of them (16.3%), and it is the...
  - It stays below 1% EER on ten benchmarks, and even under strong noise and time stretching it is more accurate than any released system on clean...
- **工程评估**：附带开源代码仓。

#### 15. [Recurva: Explicit Recursive Self-Improvement via Nested Loops](https://arxiv.org/abs/2612.29132)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `track` · ▲ 47 upvotes · E1_research_paper
- **概述**：Recursive self-improvement (RSI) promises AI systems that strengthen not only their task performance, but also the mechanism that produces subsequent improvements.
- **核心与特点**：
  - We introduce Recurva, an infrastructure for designing, executing, debugging, and auditing RSI algorithms.
  - As a case study, we instantiate Harness^2, a two-layer harness-improvement algorithm, on Recurva: it raises the reproduction rate on CyberGym...
  - A/B testing a held-out retention rule reveals that the filtering threshold falls within measurement noise and inner-loop updates overfit visible...
- **工程评估**：附带开源代码仓。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 282 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `99.5` · 分级 `deep_eval` · +207.2/天 (实测20h)
- **概述**：DeepSeek-V4.1-Flash-1214 is an upgraded release building on DeepSeek-V4.1-Flash and DeepSeek-V4.1-Flash-1017, systematically addressing key limitations from earlier versions.
- **核心与特点**：
  - THU-ResearchMath is a private benchmark from Tsinghua University comprising 65 research-level mathematics problems._
  - Across our benchmarks, DeepSeek-V4.1-Flash-1214 achieves overall performance on par with open-source models several times its size, though it...
  - On OSWorld V2.1, scores marked with * are evaluated on the official offline subset (82 tasks without internet access) to prevent models from...
- **工程评估**：已聚合 4 个同源量化变体。

#### 2. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `96.0` · 分级 `deep_eval` · +15.6/天 (实测20h)
- **概述**：This repository provides GGUF quantizations of Qwen4-35B-A3B in eight builds of two families.
- **核心与特点**：
  - token_embd.weight (248,320 x 2048 weights, 1.02 GB) is stored at BF16 in every build, the precision it has in the released checkpoint.
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf holds the same table at Q8_0 (21.76 GB).
  - A quantized embedding would make the download about 0.7 GB smaller and free no VRAM, so we keep it exact, and the first layer receives the...
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 3. [OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored](https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored)
- **信号指标**：热度 `87.7` · 分级 `deep_eval` · +45.5/天 (实测20h)
- **概述**：Live now on OpenUncensored API at 250+ tps and the cheapest price。
- **核心与特点**：
  - You can use it via the OpenUncensored API.
  - KL(stock \|\| this model) on 64 held-out harmless prompts, teacher-forced on
  - For scale, the first column is stock measured against itself in a second pass: batched FP8
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 3 个同源量化变体。

#### 4. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.8` · 分级 `deep_eval` · +125.8/天 (实测20h)
- **概述**：Run and train LLMs and diffusion models locally.
- **核心与特点**：
  - Supports GGUF, MLX, Qwen4, DeepSeek-V4.1, Gemma 4, FLUX and more.
  - Complete support: Supports reinforcement learning, LoRA, QLoRA, full fine tuning, pretraining, RL, GRPO, DPO, and FP8.
  - We support Multi GPU setups, NVIDIA, AMD, Intel GPUs, CPUs and the Vulkan backend.

#### 5. [AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF)
- **信号指标**：热度 `86.5` · 分级 `deep_eval` · +52.7/天 (实测20h)
- **概述**：Run DeepSeek V4.1 Flash 1214 locally with text and images.
- **核心与特点**：
  - Or try DeepSeek V4.1 Flash 1214 Uncensored via API .
  - For the previous version, see Flash 1017 Uncensored .
  - The Q2_K-Fast/ folder mirrors the seven Q2_K-Fast files at the repository root.
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 4 个同源量化变体。

#### 🤖 AI Agent 与 AI 编程工程（匹配 263 条 · 精选 Top 5）

#### 1. [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- **信号指标**：热度 `85.8` · 分级 `deep_eval` · +26.4/天 (实测20h)
- **概述**：Swift Qwen4-35B-A3B is UkisAI&#x27;s reasoning-efficient derivative of Qwen4-35B-A3B,。
- **核心与特点**：
  - We consider that unrealistic for local use, so we ran both models at token budgets most people can actually run: 200,000 tokens for...
  - Note: Qwen benchmarked Qwen4-35B-A3B on agent tasks with its full 1M-token context window.
  - GSQ-RCO GGUF (llama.cpp): ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- **工程评估**：已聚合 3 个同源量化变体。

#### 2. [banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF)
- **信号指标**：热度 `81.7` · 分级 `deep_eval` · +37.1/天 (实测20h)
- **概述**：Fable 5&#x27;s coding &amp; debugging workflow distilled into a local 35B-A3B MoE — only 3B active parameters per token.
- **核心与特点**：
  - Raw BF16 LoRA included. adapter_bf16.safetensors lets you merge this distill into your own Qwen4-35B-A3B build.
  - 35B total, 3B active. Mixture-of-experts architecture — keep the experts in system RAM (--n-cpu-moe) and run it even on an 8 GB laptop GPU.
  - Fable 5 coding style, locally. Distilled on Fable 5&#x27;s coding and debugging trajectories: read the problem, reason, fix, explain.
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 3. [ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `79.7` · 分级 `deep_eval` · +41.9/天 (实测20h)
- **概述**：Compact, mixed-precision GGUF quantizations of Swift Qwen4-35B-A3B, built on the per-tensor allocations and the unchanged GSQ-RCO tensors of ISTA-DASLab&#x27;s GSQ-RCO release.
- **核心与特点**：
  - We consider that unrealistic for local use, so we ran both models at token budgets most people can actually run: 200,000 tokens for...
  - Note: Qwen benchmarked Qwen4-35B-A3B on agent tasks with its full 1M-token context window.
  - Shard 1 (-00001-of-00002.gguf) — mixed-precision GSQ-RCO model weights (13.39–16.61 GB).
- **工程评估**：已聚合 2 个同源量化变体。

#### 4. [web-casa/divemakeup](https://github.com/web-casa/divemakeup)
- **信号指标**：热度 `78.3` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：Open-source ~30 MB Go alternative to OpenAI Skydive for macOS 14+, Windows &amp; Linux。
- **核心与特点**：
  - real-time voice, click-through screen annotation, read-only by default, BYOK (Qwen, Gemini Live, OpenAI, Ollama) &amp; MCP.
  - 4-Tier Model Studio &amp; Profiles: 4 one-click profiles (Offline Practice, Local Private, Balanced Hybrid, Flagship Cloud), L0/L1/L2/L3...
  - Whiteboard DSL v2 &amp; $0 GuideMode: 60fps progressive vector ink strokes, bbox feedback + incremental erase(ids), $0 local GuideMode &amp;...
- **工程评估**：跨 2 个平台讨论。

#### 5. [ukisai/Swift-Qwen4-35B-A3B-GGUF](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `78.1` · 分级 `deep_eval` · +24.0/天 (实测20h)
- **概述**：Swift Qwen4-35B-A3B is UkisAI&#x27;s reasoning-efficient derivative of Qwen4-35B-A3B,。
- **核心与特点**：
  - We consider that unrealistic for local use, so we ran both models at token budgets most people can actually run: 200,000 tokens for...
  - Note: Qwen benchmarked Qwen4-35B-A3B on agent tasks with its full 1M-token context window.
  - Latest Qwen4 MTP drafter weights (1207 checkpoint) preserved in the BF16 parent
- **工程评估**：已聚合 2 个同源量化变体。

#### 👁️ 视觉、多模态与语音（匹配 143 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `99.5` · 分级 `deep_eval` · +207.2/天 (实测20h)
- **概述**：DeepSeek-V4.1-Flash-1214 is an upgraded release building on DeepSeek-V4.1-Flash and DeepSeek-V4.1-Flash-1017, systematically addressing key limitations from earlier versions.
- **核心与特点**：
  - THU-ResearchMath is a private benchmark from Tsinghua University comprising 65 research-level mathematics problems._
  - Across our benchmarks, DeepSeek-V4.1-Flash-1214 achieves overall performance on par with open-source models several times its size, though it...
  - On OSWorld V2.1, scores marked with * are evaluated on the official offline subset (82 tasks without internet access) to prevent models from...
- **工程评估**：已聚合 4 个同源量化变体。

#### 2. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `96.0` · 分级 `deep_eval` · +15.6/天 (实测20h)
- **概述**：This repository provides GGUF quantizations of Qwen4-35B-A3B in eight builds of two families.
- **核心与特点**：
  - token_embd.weight (248,320 x 2048 weights, 1.02 GB) is stored at BF16 in every build, the precision it has in the released checkpoint.
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf holds the same table at Q8_0 (21.76 GB).
  - A quantized embedding would make the download about 0.7 GB smaller and free no VRAM, so we keep it exact, and the first layer receives the...
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 3. [OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored](https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored)
- **信号指标**：热度 `87.7` · 分级 `deep_eval` · +45.5/天 (实测20h)
- **概述**：Live now on OpenUncensored API at 250+ tps and the cheapest price。
- **核心与特点**：
  - You can use it via the OpenUncensored API.
  - KL(stock \|\| this model) on 64 held-out harmless prompts, teacher-forced on
  - For scale, the first column is stock measured against itself in a second pass: batched FP8
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 3 个同源量化变体。

#### 4. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.8` · 分级 `deep_eval` · +125.8/天 (实测20h)
- **概述**：Run and train LLMs and diffusion models locally.
- **核心与特点**：
  - Supports GGUF, MLX, Qwen4, DeepSeek-V4.1, Gemma 4, FLUX and more.
  - Complete support: Supports reinforcement learning, LoRA, QLoRA, full fine tuning, pretraining, RL, GRPO, DPO, and FP8.
  - We support Multi GPU setups, NVIDIA, AMD, Intel GPUs, CPUs and the Vulkan backend.

#### 5. [nokeepai/Qwen4-35B-A3B-Unbound-GGUF](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF)
- **信号指标**：热度 `86.0` · 分级 `deep_eval` · +27.6/天 (实测20h)
- **概述**：Start with Q4_K_M for llama.cpp.
- **核心与特点**：
  - Vision — Download either BF16 or Q8_0 and add --mmproj followed by its local path. Both projectors match 1.3.
  - Start here — Q4_K_M totals 37.31 GB, with a 23.23 GB main file.
  - Smaller downloads — IQ4_XS is 32.23 GB. The smallest pair is IQ2_M at 25.52 GB.

#### 📊 机器学习与科学智能（匹配 85 条 · 精选 Top 5）

#### 1. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `deep_eval` · -9.6/天 (净下降)
- **概述**：Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, audio, and multimodal models, for both inference and training.
- **核心与特点**：
  - Pipeline: Preprocess the input, run the model, and postprocess the output for a task with one class.
  - Chat with models: Start a chat in your terminal with transformers chat, or pass a chat history to a pipeline.
  - Serve CLI: Start a local server compatible with the OpenAI SDK with transformers serve.
- **工程评估**：跨 2 个平台讨论。

#### 2. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +53.9/天 (实测20h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 核心任务：文本生成与指令推理

#### 3. [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)
- **信号指标**：热度 `73.1` · 分级 `track` · +61.1/天 (实测20h)
- **概述**：A self-evolving Ring-0 AI operating system and GPU inference engine written in pure x86-64 NASM and hand-assembled NVIDIA Ampere SASS.
- **核心与特点**：
  - bare-metal UEFI Ring-0 self-evolving AI OS running Qwen4-35B-A3B on a single RTX 3090 in pure x86-64 NASM &amp; SM86 SASS (150 tok/s, 64K ctx in 22...
  - Built-In Tiny C Compiler &amp; RAM-FS: Compiles a Standard-C subset ( canvas API) in
  - Interactive OS Controls, Slash Commands &amp; Model Tools (Verified in 00-engine/baremetal/os/ )

#### 4. [Recurva: Explicit Recursive Self-Improvement via Nested Loops](https://arxiv.org/abs/2612.29132)
- **信号指标**：热度 `67.3` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Recursive self-improvement (RSI) promises AI systems that strengthen not only their task performance, but also the mechanism that produces subsequent improvements.
- **核心与特点**：
  - We introduce Recurva, an infrastructure for designing, executing, debugging, and auditing RSI algorithms.
  - As a case study, we instantiate Harness^2, a two-layer harness-improvement algorithm, on Recurva: it raises the reproduction rate on CyberGym...
  - A/B testing a held-out retention rule reveals that the filtering threshold falls within measurement noise and inner-loop updates overfit visible...
- **工程评估**：附带开源代码仓。

#### 5. [f/prompts.chat](https://github.com/f/prompts.chat)
- **信号指标**：热度 `65.3` · 分级 `track` · +101.8/天 (实测20h)
- **概述**：The world&#x27;s largest open-source prompt library for AI。
- **核心与特点**：
  - Share, discover, and collect prompts from the community.
  - Free and open source — self-host for your organization with complete privacy.
  - Prompt content and data (prompts.csv, PROMPTS.md, user-submitted prompts) is dedicated to the public domain under CC0 1.0 Universal.

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 129 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `99.5` · 分级 `deep_eval` · +207.2/天 (实测20h)
- **概述**：DeepSeek-V4.1-Flash-1214 is an upgraded release building on DeepSeek-V4.1-Flash and DeepSeek-V4.1-Flash-1017, systematically addressing key limitations from earlier versions.
- **核心与特点**：
  - THU-ResearchMath is a private benchmark from Tsinghua University comprising 65 research-level mathematics problems._
  - Across our benchmarks, DeepSeek-V4.1-Flash-1214 achieves overall performance on par with open-source models several times its size, though it...
  - On OSWorld V2.1, scores marked with * are evaluated on the official offline subset (82 tasks without internet access) to prevent models from...
- **工程评估**：已聚合 4 个同源量化变体。

#### 2. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `96.0` · 分级 `deep_eval` · +15.6/天 (实测20h)
- **概述**：This repository provides GGUF quantizations of Qwen4-35B-A3B in eight builds of two families.
- **核心与特点**：
  - token_embd.weight (248,320 x 2048 weights, 1.02 GB) is stored at BF16 in every build, the precision it has in the released checkpoint.
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf holds the same table at Q8_0 (21.76 GB).
  - A quantized embedding would make the download about 0.7 GB smaller and free no VRAM, so we keep it exact, and the first layer receives the...
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 3. [OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored](https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored)
- **信号指标**：热度 `87.7` · 分级 `deep_eval` · +45.5/天 (实测20h)
- **概述**：Live now on OpenUncensored API at 250+ tps and the cheapest price。
- **核心与特点**：
  - You can use it via the OpenUncensored API.
  - KL(stock \|\| this model) on 64 held-out harmless prompts, teacher-forced on
  - For scale, the first column is stock measured against itself in a second pass: batched FP8
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 3 个同源量化变体。

#### 4. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.8` · 分级 `deep_eval` · +125.8/天 (实测20h)
- **概述**：Run and train LLMs and diffusion models locally.
- **核心与特点**：
  - Supports GGUF, MLX, Qwen4, DeepSeek-V4.1, Gemma 4, FLUX and more.
  - Complete support: Supports reinforcement learning, LoRA, QLoRA, full fine tuning, pretraining, RL, GRPO, DPO, and FP8.
  - We support Multi GPU setups, NVIDIA, AMD, Intel GPUs, CPUs and the Vulkan backend.

#### 5. [AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF)
- **信号指标**：热度 `86.5` · 分级 `deep_eval` · +52.7/天 (实测20h)
- **概述**：Run DeepSeek V4.1 Flash 1214 locally with text and images.
- **核心与特点**：
  - Or try DeepSeek V4.1 Flash 1214 Uncensored via API .
  - For the previous version, see Flash 1017 Uncensored .
  - The Q2_K-Fast/ folder mirrors the seven Q2_K-Fast files at the repository root.
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 4 个同源量化变体。

#### 🗄️ 数据工程、数据库与知识检索（匹配 54 条 · 精选 Top 5）

#### 1. [Swarmholler: Search Anna&#x27;s Archive and other book and paper catalogs offline](https://news.ycombinator.com/item?id=50954980)
- **信号指标**：热度 `87.6` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Swarmholler is a local search engine for books and papers.
- **核心与特点**：
  - The SciMag index maps its DOI to record 44,768,452 and an MD5.
  - It lives in libgen.scimag44768000-44768999.zip, a 639,239,745-byte ZIP inside a torrent covering 100,000 paper IDs.
  - The two LibGen fiction collections share 945 torrent filenames.

#### 2. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `70.7` · 分级 `deep_eval` · +310.2/天 (实测20h)
- **概述**：Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph.
- **核心与特点**：
  - A /graphify skill for Claude Code, Cursor, Codex, and Gemini CLI: local deterministic AST parsing, every edge explained, no vector store.
  - Website: graphify.com · Docs: docs.graphify.com
  - Set GRAPHIFY_QUERY_LOG_DISABLE=1 to opt out, or GRAPHIFY_QUERY_LOG=/dev/null to silence without disabling the code path.

#### 3. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `66.5` · 分级 `deep_eval` · +295.9/天 (实测20h)
- **概述**：Firecrawl is the knowledge infrastructure to make your agents smarter.
- **核心与特点**：
  - It connects your agents to the web, and to Alexandria, our library of everything else.
  - Firecrawl Local. One binary on your own machine. Clean Markdown, an MCP server for your agent, and the Firecrawl API on localhost.
  - Firecrawl Cloud. Everything Local does, at scale, with nothing to run. Cloud adds search and Alexandria.
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 4. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.8` · 分级 `deep_eval` · +372.5/天 (实测20h)
- **概述**：Free, local plugin that keeps tool output out of your coding agent&#x27;s context window.
- **核心与特点**：
  - Sandbox and SQLite FTS5 search, 99% fewer bytes in context.
  - Works with Claude Code, Codex, Pi, OMP, OpenCode, Gemini CLI, Copilot CLI and 4 more agents.
  - Small replies. On the 36 bench rows with 10 KB or more of raw output, the plugin&#x27;s median reply is 99.4% smaller than the raw output.

#### 5. [infiniflow/ragflow](https://github.com/infiniflow/ragflow)
- **信号指标**：热度 `61.6` · 分级 `track` · +35 stars/24h (GH Trending)
- **概述**：RAGFlow is a leading open-source Retrieval-Augmented Generation (RAG) engine that fuses cutting-edge RAG with Agent capabilities to create a superior context layer for LLMs.
- **核心与特点**：
  - Compile content at the document and dataset levels into structured knowledge artifacts.
  - Quick view of the key references and traceable citations to support grounded answers.

#### 🖥️ 软件工程、桌面端与基础设施（匹配 183 条 · 精选 Top 5）

#### 1. [web-casa/divemakeup](https://github.com/web-casa/divemakeup)
- **信号指标**：热度 `78.3` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：Open-source ~30 MB Go alternative to OpenAI Skydive for macOS 14+, Windows &amp; Linux。
- **核心与特点**：
  - real-time voice, click-through screen annotation, read-only by default, BYOK (Qwen, Gemini Live, OpenAI, Ollama) &amp; MCP.
  - 4-Tier Model Studio &amp; Profiles: 4 one-click profiles (Offline Practice, Local Private, Balanced Hybrid, Flagship Cloud), L0/L1/L2/L3...
  - Whiteboard DSL v2 &amp; $0 GuideMode: 60fps progressive vector ink strokes, bbox feedback + incremental erase(ids), $0 local GuideMode &amp;...
- **工程评估**：跨 2 个平台讨论。

#### 2. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `74.8` · 分级 `deep_eval` · +345.0/天 (实测20h)
- **概述**：The agent harness performance optimization system.
- **核心与特点**：
  - Skills, instincts, memory, security, and research-first development for Claude Code, Codex, Opencode, Cursor and beyond.
  - Official sources only.
  - ECC 2.0 reference architecture

#### 3. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `deep_eval` · +319.8/天 (实测20h)
- **概述**：The open source AI coding agent.
- **核心与特点**：
  - build - Default, full-access agent for development work
  - plan - Read-only agent for analysis and code exploration
  - Asks permission before running bash commands

#### 4. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **信号指标**：热度 `72.4` · 分级 `deep_eval` · +586.9/天 (实测20h)
- **概述**：Makes your AI agent think like the laziest senior dev in the room.
- **核心与特点**：
  - The best code is the code you never wrote.
  - Ponytail 5: rebuilt from the ground up.
  - And yet: 98% of risky logic ships with a test.

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.8` · 分级 `deep_eval` · +2236.4/天 (实测20h)
- **概述**：Orca lets you run a fleet of bots with your own subscription (e.g. Claude Code, Grok, Agy, Codex).
- **核心与特点**：
  - Available on desktop, mobile and remote runtime.
  - Bots inside your agent IDE.
  - Usage &amp; Accounts: see how much of your agent limits you&#x27;ve used and when they reset, and switch accounts without logging out.

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 41 条 · 精选 Top 5）

#### 1. [Controlling and Tracing Durable Simulation Agents with OpenShell and NVIDIA NeMo Relay](https://developer.nvidia.com/blog/controlling-and-tracing-durable-simulation-agents-with-nvidia-openshell-and-nvidia-nemo-relay)
- **信号指标**：制造相关 `60` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：Physical AI and simulation agents can run for hours or days.
- **核心与特点**：
  - Consider an agent building a simulated warehouse packing cell.
  - It writes code to arrange equipment,...
- **工程评估**：制造 / 物理 AI 相关（60 分）。

#### 2. [Ping-Pong Robot Is a Breakthrough for Humanoids](https://spectrum.ieee.org/ping-pong-humanoid-robot)
- **信号指标**：制造相关 `53` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：The first humanoid robot that plays table tennis relying solely on onboard cameras in a breakthrough demonstration that could pave the way for massive cost reductions in humanoid...
- **核心与特点**：
  - The new capability could also vastly expand the range of environments and the scope of tasks humanoids could perform, enabling deployments in...
  - Developed by a team of researchers from the University of Hong Kong and the Chinese embodied AI company Kinetix, the SMASH humanoid system is...
  - But while the earlier robotic ping-pong champions required complex and expensive external motion capture systems to track the ping-pong ball...
- **工程评估**：制造 / 物理 AI 相关（53 分）。

#### 3. [Build Your Next AI Project Using Open Models on NVIDIA Jetson](https://developer.nvidia.com/blog/build-your-next-ai-project-using-open-models-on-nvidia-jetson)
- **信号指标**：制造相关 `61` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：Turn a camera into an assistant that understands your workspace, give a robot a conversational interface, or build a video monitor that detects events and...
- **核心与特点**：
  - Open models provide the perception, reasoning, and action capabilities behind these applications.
  - And NVIDIA Jetson brings together accelerated computing, AI software, and interfaces for cameras and robots to help you… Source
- **工程评估**：制造 / 物理 AI 相关（61 分）。

#### 4. [Could Hardwired Hardware Pause Frontier AI Development?](https://spectrum.ieee.org/hardwired-pause-ai-frontier-models)
- **信号指标**：制造相关 `23` · 热度 `48.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：In 2023, an open letter calling for a six-month halt to training the most powerful AI models was published.
- **核心与特点**：
  - It was signed by thousands of people, including Turing Award winner Yoshua Bengio and Apple co-founder Steve Wozniak.
  - Nothing came of it.
  - Since then, prominent AI researchers and industry leaders have continued to warn that the technology is advancing too quickly.

#### 5. [How TARSBOT Is Moving Embodied AI From Demonstrations to Factory Floors](https://spectrum.ieee.org/tarsbot-embodied-ai-factory-robots)
- **信号指标**：制造相关 `83` · 热度 `46.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：For the past few years, embodied AI has often been discussed through high-profile demonstrations: humanoid robots performing on the stage, dexterous hands manipulating objects, or...
- **核心与特点**：
  - However, a more consequential transition is now underway elsewhere: on real production lines.
  - TARSBOT contends that embodied intelligence will not mature merely by attaching a large language model (LLM) to a robot.
  - Industrial deployment requires a different kind of foundation model — one trained for the physical world, not only for the information world.
- **工程评估**：制造 / 物理 AI 相关（83 分）。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 53 | 12492 | 53 papers (5 cats) |
| `devto` | `devto` | `partial` | 24 | 1263 | devops: HTTP 429; rust: HTTP 429 |
| `discourse_forums` | `community` | `ok` | 41 | 269 | 41 topics across 4 tech forums |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 200 | 6951 | 200 rising repos |
| `github_trending` | `github` | `ok` | 168 | 14110 | 168 repos across 13 pages |
| `hackernews` | `hackernews` | `ok` | 51 | 1368 | 51 HN stories |
| `hellogithub` | `community` | `ok` | 14 | 1222 | 14 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `ok` | 80 | 155 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 198 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 164 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 19 | 435 | 19 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 286 | 6516 | 286 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `ok` | 16 | 235 | 16 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
