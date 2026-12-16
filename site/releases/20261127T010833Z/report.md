# TechPulse Radar 技术情报日报 (2026-11-27)

- **Run ID**: `20261127T010833Z`
- **基准时间 (UTC)**: `2026-11-27T01:08:33.142489+00:00`
- **发布状态**: `ok` — 核心源可用 4/7，公开实体 214 条
- **有效公开信号**: 214 条（制造/物理AI ≥30 分: 7 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 77 条 · LLM增强 0 条 · 中文翻译 77 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-11-27 技术情报雷达：覆盖 214 条公开技术信号**

- 增长最快 Top1：elementalsouls/Claude-BugHunter（+1625.5/天 (实测17h)）
- 高关注 Top1：1Password Security Incident（热度 76.0）
- 最新发布 Top1：AI made self-hosting fun again（发布 11-26 21:47 UTC）
- 未来前沿 Top1：ShutongLiang/Neural-State-OS（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 7 项，重点关注：huawei-csl/MACaQ、opensetlabs/openset-llm、ShutongLiang/Neural-State-OS。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [AI made self-hosting fun again](https://news.ycombinator.com/item?id=50660180)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 262 pts · 发布 11-26 21:47 UTC
- **概述**：I’ve been self-hosting things for many years.
- **核心与特点**：
  - There were times when I was quite enthusiastic about it, constantly trying out new software and tinkering with my infrastructure.
  - But at some point, that enthusiasm faded a bit.
  - I never really stopped self-hosting, but I became less inclined to experiment with new things.

#### 2. [Rvoip: VoIP stack in Rust](https://news.ycombinator.com/item?id=50658632)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 80 pts · 发布 11-26 19:18 UTC
- **概述**：Open-source Rust SIP/VoIP stack: SIP, WebRTC, SRTP and AI voice agents behind one API.
- **核心与特点**：
  - RFC 7502-benchmarked. - eisenzopf/rvoip
  - A Rust library for building communications applications.
  - SIP, RTP, WebRTC, QUIC/WebTransport/WebSocket conversations, Media over QUIC, and voice-AI agents share one call model, and the whole stack is…

#### 3. [Tracking Diseases Cured by AI](https://news.ycombinator.com/item?id=50657307)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 299 pts · 发布 11-26 17:16 UTC
- **概述**：Tracking Diseases Cured by AI。
- **核心与特点**：「Tracking Diseases Cured by AI」高关注技术动态。

#### 4. [AMD-specific fork of llama.cpp](https://news.ycombinator.com/item?id=50657265)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `track` · HN 276 pts · 发布 11-26 17:11 UTC
- **概述**：Miscellaneous bits and bobs from the tech world。
- **核心与特点**：
  - I recommend using llama-cpp-rdna-boosts if you have an AMD graphics card.
  - It’s lean, and increased my token generation from 35 to 55 tokens/second, and my prefill from 700 to 1300 tokens per second.
  - As of November 2026, an explosion in the number of bespoke inference engines has taken place.

#### 5. [Show HN: Three Linux VMs in a browser tab, each running a different browser](https://news.ycombinator.com/item?id=50656036)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 112 pts · 发布 11-26 15:00 UTC
- **概述**：Show HN: Three Linux VMs in a browser tab, each running a different browser。
- **核心与特点**：「Show HN: Three Linux VMs in a browser tab, each running a different browser」高关注技术动态。

#### 6. [Ansible Fails waiting for privilege escalation on Ubuntu 26](https://lobste.rs/s/3lkriu)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · Lobsters 12 pts · 发布 11-26 09:45 UTC
- **概述**：Tags: devops, linux。
- **核心与特点**：特点：标签 devops, linux。

#### 7. [Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can&#x27;t Send Email](https://news.ycombinator.com/item?id=50653477)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · HN 227 pts · 发布 11-26 09:44 UTC
- **概述**：Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can&#x27;t Send Email。
- **核心与特点**：「Google Will Make AI Agents Use Its MCP Servers. The Gmail One Can&#x27;t Send Email」高关注技术动态。

#### 8. [OpenAI may be in cost control mode](https://news.ycombinator.com/item?id=50652527)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 263 pts · 发布 11-26 07:33 UTC
- **概述**：OpenAI may be in cost control mode。
- **核心与特点**：「OpenAI may be in cost control mode」高关注技术动态。

#### 9. [An algebraic quantization of gravity from the null cone](https://news.ycombinator.com/item?id=50651863)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `track` · HN 206 pts · 发布 11-26 05:37 UTC
- **概述**：An algebraic quantization of gravity from the null cone。
- **核心与特点**：「An algebraic quantization of gravity from the null cone」高关注技术动态。

#### 10. [Browser tabs as a container runtime](https://lobste.rs/s/hge0sd)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · Lobsters 23 pts · 发布 11-26 04:57 UTC
- **概述**：Tags: browsers。
- **核心与特点**：
  - 涉及方向：browsers

#### 11. [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://news.ycombinator.com/item?id=50651117)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 463 pts · 发布 11-26 03:36 UTC
- **概述**：OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster。
- **核心与特点**：「OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster」高关注技术动态。

#### 12. [Minipg: PostgreSQL as a Single Executable](https://news.ycombinator.com/item?id=50650892)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · HN 288 pts · 发布 11-26 03:00 UTC
- **概述**：Minipg: PostgreSQL as a Single Executable。
- **核心与特点**：「Minipg: PostgreSQL as a Single Executable」高关注技术动态。

#### 13. [Typed indexes in Zig](https://lobste.rs/s/l6g7j1)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 31 pts · 发布 11-25 22:48 UTC
- **概述**：Tags: programming, zig。
- **核心与特点**：特点：标签 programming, zig。

#### 14. [Generalized Riemann Hypothesis proof in Lean 4, in 76k lines (down from 17M)](https://lobste.rs/s/tlwot6)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 51 pts · 发布 11-25 22:26 UTC
- **概述**：This is a shortened version of Alpöge&#x27;s Lean proof of RH and GRH for Dirichlet L-functions ( which was about 17 million lines.
- **核心与特点**：
  - There are two editions proving the same five theorems: a readable one at about 300,000 lines (start at grh/GUIDE.md) and a compact one at about…
  - Github repo

#### 15. [Bare Metal Qwen](https://news.ycombinator.com/item?id=50648365)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 228 pts · 发布 11-25 22:15 UTC
- **概述**：Bare Metal Qwen。
- **核心与特点**：「Bare Metal Qwen」高关注技术动态。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程` · `track` · ★ 24,612 · +1625.5/天 (实测17h)
- **概述**：A Claude Code skill bundle for bug hunting and external red-team work。
- **核心与特点**：
  - 85 skills, 16 slash commands, 681 disclosed-report patterns curated across 24 core vulnerability classes, plus enterprise identity +…

#### 2. [boykopovar/AnyPS5](https://github.com/boykopovar/AnyPS5)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 62,261 · +966.4/天 (实测17h)
- **概述**：Tool for automatic PS5 executables porting to Linux and Windows。
- **核心与特点**：特点：主力语言 C++。

#### 3. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 327,496 · +853.3/天 (实测17h)
- **概述**：An agentic skills framework &amp; software development methodology that works.
- **核心与特点**：特点：主力语言 Shell。

#### 4. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 210,952 · +829.5/天 (实测17h)
- **概述**：Knowledge infrastructure to make your agents smarter.
- **核心与特点**：
  - Search, scrape and access 550+ data providers through one API.

#### 5. [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 基础大模型` · `track` · ★ 1,734 · +789.0/天 (实测17h) · 🏭 制造 `39`
- **概述**：Fast local LLM inference on plain CPUs.
- **核心与特点**：
  - No GPU, 8 GB of RAM · OpenAI-compatible server

#### 6. [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 19,127 · +770.9/天 (实测17h)
- **概述**：The only downloader you need. 下载器的集大成者。
- **核心与特点**：特点：主力语言 Python。

#### 7. [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 73,854 · +712.2/天 (实测17h)
- **概述**：Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi.
- **核心与特点**：
  - 52 diagram types · Self-contained HTML + SVG · No shadows · No Mermaid slop

#### 8. [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 66,374 · +638.2/天 (实测17h)
- **概述**：CLI-Anything: Making ALL Software Agent-Native&quot; -- CLI-Hub。
- **核心与特点**：特点：主力语言 Python。

#### 9. [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 16,938 · +618.7/天 (实测17h)
- **概述**：一个链接，一键出片：开源 AI 视频剪辑桌面工具。
- **核心与特点**：
  - 将播客、访谈、课程等长视频自动剪成短视频
  - 生成字幕、封面和发布文案
  - 适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。

#### 10. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 75,765 · +600.5/天 (实测17h)
- **概述**：AI agent skill that researches any topic across Reddit, X, YouTube, HN, Polymarket, and the web。
- **核心与特点**：
  - then synthesizes a grounded summary

#### 11. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **标签 / 分级 / 依据**：`基础大模型` · `track` · ★ 71,649 · +536.3/天 (实测17h)
- **概述**：两小时从 0 训出你的 64M 大模型。Train your own 64M LLM from scratch in 2 hours.
- **核心与特点**：特点：主力语言 Python。

#### 12. [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 7,039 · +534.9/天 (实测17h)
- **概述**：Avoid common App Store and Google Play rejections.
- **核心与特点**：
  - Open playbook and pre-submission guard with 125 documented rejection patterns and fixes, privacy manifest and Data safety checks, 117 tracked…

#### 13. [superdesigndev/treg](https://github.com/superdesigndev/treg)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 9,577 · +511.1/天 (实测17h)
- **概述**：OpenRouter for agent tools.
- **核心与特点**：
  - Join community here

#### 14. [The New York Times warns photographers not to update Photoshop over AI features](https://news.ycombinator.com/item?id=50647673)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 650 pts · +441.3/天 (实测17h)
- **概述**：The New York Times warns photographers not to update Photoshop over AI features。
- **核心与特点**：「The New York Times warns photographers not to update Photoshop over AI features」高关注技术动态。

#### 15. [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://news.ycombinator.com/item?id=50651117)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 463 pts · +392.4/天 (实测17h)
- **概述**：OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster。
- **核心与特点**：「OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster」高关注技术动态。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [1Password Security Incident](https://news.ycombinator.com/item?id=50644817)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 1631 pts · 热度 76.0
- **概述**：1Password identified a security incident involving some of our backend systems.
- **核心与特点**：
  - Customer vaults were not accessed and remain secure.
  - Update: We will be providing a Root Cause Analysis (RCA) with details in the coming weeks once our full investigation is complete.
  - On November 19, 2026, 1Password began investigating indications that an attacker gained access to an employee’s corporate GitHub account.

#### 2. [The New York Times warns photographers not to update Photoshop over AI features](https://news.ycombinator.com/item?id=50647673)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 650 pts · 热度 76.0
- **概述**：The New York Times warns photographers not to update Photoshop over AI features。
- **核心与特点**：「The New York Times warns photographers not to update Photoshop over AI features」高关注技术动态。

#### 3. [Marginalia Search, Money, C++, Rust, AI, stuff](https://lobste.rs/s/srb0dp)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 114 pts · 热度 75.2
- **概述**：Title possibly signs checks the article doesn’t have backing for.
- **核心与特点**：
  - This is just a brief pro forma project update.
  - Not much new functionality or anything to announce, last few months have mostly been bug fixes and technical debt cleanup.
  - Most big parts of the search engine are in place, and while there are many things that could be better, we’re less likely to straight up see…

#### 4. [Much shorter version of GRH Lean verification from Anthropic](https://news.ycombinator.com/item?id=50648050)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 546 pts · 热度 74.9
- **概述**：A short Lean 4 proof of the Generalized Riemann Hypothesis - lsernau/grh-lean。
- **核心与特点**：
  - The proof is based on Levent Alpöge&#x27;s, with Claude ( ).
  - This repository is a shorter version, produced in collaboration with my colleagues at Anthropic, and Claude.
  - Each folder is its own Lake project with its own README.

#### 5. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 327,496 · 热度 74.8
- **概述**：An agentic skills framework &amp; software development methodology that works.
- **核心与特点**：特点：主力语言 Shell。

#### 6. [Slow Ubuntu security response times](https://lobste.rs/s/wzlzlh)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · Lobsters 104 pts · 热度 73.8
- **概述**：Lately, I&#x27;m observing that Ubuntu&#x27;s response to severe security flaws On November 16th, details about a remote memory corruption called NoisyTCP (CVE-2026-99288) in the Linux kernel&#x27;s TCP stack were…。
- **核心与特点**：
  - See also: Recent news indicates that this is might be exploited in the wild: I think everyone understands that these times aren&#x27;t easy for…
  - Nevertheless, remote corruption vulnerabilities in the Linux kernel are the kind of thing where I expect updates to be available within hours,…
  - On a recent Ubuntu LTS system, the kernel version is 7.0.0-44.

#### 7. [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://news.ycombinator.com/item?id=50651117)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 463 pts · 热度 72.9
- **概述**：OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster。
- **核心与特点**：「OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster」高关注技术动态。

#### 8. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 229,414 · 热度 72.7
- **概述**：The open source coding agent.
- **核心与特点**：特点：主力语言 TypeScript。

#### 9. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 210,952 · 热度 72.2
- **概述**：Knowledge infrastructure to make your agents smarter.
- **核心与特点**：
  - Search, scrape and access 550+ data providers through one API.

#### 10. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 198,618 · 热度 71.9
- **概述**：Python tool for converting files and office documents to Markdown.
- **核心与特点**：特点：主力语言 Python。

#### 11. [github/spec-kit](https://github.com/github/spec-kit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 151,657 · 热度 70.3
- **概述**：Toolkit to help you get started with SDD or any other process!
- **核心与特点**：特点：主力语言 Python。

#### 12. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 131,668 · 热度 69.5
- **概述**：An open-source remote desktop application designed for self-hosting, as an alternative to TeamViewer.
- **核心与特点**：特点：主力语言 Rust。

#### 13. [earendil-works/pi](https://github.com/earendil-works/pi)
- **标签 / 分级 / 依据**：`AI Agent / 基础大模型` · `track` · ★ 124,077 · 热度 69.1
- **概述**：AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI。
- **核心与特点**：特点：主力语言 TypeScript。

#### 14. [Tracking Diseases Cured by AI](https://news.ycombinator.com/item?id=50657307)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 299 pts · 热度 67.8
- **概述**：Tracking Diseases Cured by AI。
- **核心与特点**：「Tracking Diseases Cured by AI」高关注技术动态。

#### 15. [Minipg: PostgreSQL as a Single Executable](https://news.ycombinator.com/item?id=50650892)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · HN 288 pts · 热度 67.3
- **概述**：Minipg: PostgreSQL as a Single Executable。
- **核心与特点**：「Minipg: PostgreSQL as a Single Executable」高关注技术动态。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [ShutongLiang/Neural-State-OS](https://github.com/ShutongLiang/Neural-State-OS)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 机器学习与深度学习` · `track` · ★ 430 · E2_early_breakout · 🏭 制造 `30`
- **概述**：Calibrated internal-state modulation, readout, and neural observability for local dense language models.
- **核心与特点**：特点：主力语言 Python，协议 Apache-2.0，标签 activation-steering, affective-computing, embodied-ai, gemma。

#### 2. [maomada/KubeAtlas](https://github.com/maomada/KubeAtlas)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程` · `track` · ★ 251 · E2_early_breakout
- **概述**：Self-hosted Kubernetes operations console with Hub/Agent, multi-cluster visibility, Helm and scoped MCP access.
- **核心与特点**：特点：主力语言 Go，协议 Apache-2.0，标签 gitops, helm, kubernetes, kubernetes-dashboard。

#### 3. [jackulau/coding.sh](https://github.com/jackulau/coding.sh)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程 / 基础大模型` · `track` · ★ 191 · E2_early_breakout
- **概述**：Open-source, local-first observability and evals for AI agents: see what Claude Code, Codex, Cursor and others did and what it cost.
- **核心与特点**：特点：主力语言 TypeScript，协议 MIT，标签 agent-evals, agent-observability, ai-agents, claude-code。

#### 4. [db-branch/db-branch](https://github.com/db-branch/db-branch)
- **标签 / 分级 / 依据**：`IT架构与系统工程 / AI Agent` · `horizon` · ★ 117 · E2_early_breakout
- **概述**：Instant MySQL database branches on ZFS clones, clustered across VMs with ProxySQL routing。
- **核心与特点**：特点：主力语言 Go，协议 Apache-2.0，标签 ai-agents, continuous-integration, copy-on-write, database。

#### 5. [Build Training-Ready Physical AI Datasets with Two Prompts in NVIDIA Cosmos](https://developer.nvidia.com/blog/build-training-ready-physical-ai-datasets-with-two-prompts-in-nvidia-cosmos)
- **标签 / 分级 / 依据**：`AI Agent / 计算机视觉与多模态 / 制造业与工业物理AI` · `horizon` · 频道匹配 75 · E3_lab_frontier · 🏭 制造 `30`
- **概述**：World model accuracy starts with high-quality, diverse training datasets.
- **核心与特点**：
  - Yet capturing rare defects, nighttime incidents, and other challenging scenarios is…
  - Curate, augment, generate, and label physical AI data, orchestrated by your coding agent.
  - Turning raw data into training-ready datasets adds complexity, particularly when using disconnected tools and manual processes for curation,…

#### 6. [sybil-solutions/inference-optimisation-skill](https://github.com/sybil-solutions/inference-optimisation-skill)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 基础大模型 / AI Agent` · `track` · ★ 2,821 · E2_early_breakout
- **概述**：Agent skill for hill-climbing local LLM serving speed (decode, speculative decoding, prefill, KV, startup, TTFT) on any hardware and quantization。
- **核心与特点**：特点：主力语言 Python，协议 MIT，标签 agent-skill, benchmarking, claude-code, inference。

#### 7. [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 基础大模型` · `track` · ★ 1,734 · E2_early_breakout · 🏭 制造 `39`
- **概述**：Fast local LLM inference on plain CPUs.
- **核心与特点**：
  - No GPU, 8 GB of RAM · OpenAI-compatible server

#### 8. [synchopate/llama-modchip](https://github.com/synchopate/llama-modchip)
- **标签 / 分级 / 依据**：`基础大模型 / 端侧大模型与算力加速` · `track` · ★ 1,419 · E2_early_breakout
- **概述**：Zero-GPU CPU inference for 30B-284B MoE models (Qwen3.8 176.5B cold-cache certified in 28.26/48.35 GiB Cgroup v2, DeepSeek-V4 284B, Nemotron-30B) + RouteCrack 2.0.
- **核心与特点**：特点：主力语言 Python，协议 Apache-2.0，标签 ai-agents, apple-silicon, avx512, claude-code。

#### 9. [serveroshq/panel](https://github.com/serveroshq/panel)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · ★ 1,234 · E2_early_breakout
- **概述**：The open source ServerOS panel: one place to run the Linux servers you already own.
- **核心与特点**：特点：主力语言 PHP，协议 AGPL-3.0，标签 agpl, control-panel, devops, laravel。

#### 10. [hyperionaidev/smolmaxxing](https://github.com/hyperionaidev/smolmaxxing)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 基础大模型` · `track` · ★ 1,144 · E2_early_breakout
- **概述**：maxxing the ability to run different LLMs on the smallest devices possible。
- **核心与特点**：特点：主力语言 C，协议 MIT，标签 edge-ai, llama-cpp, llama-cpp-alternative, llm。

#### 11. [ShinMegamiBoson/lookatmyquant](https://github.com/ShinMegamiBoson/lookatmyquant)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `track` · ★ 743 · E2_early_breakout
- **概述**：A quantization compiler that delivers 12× lower KL than Q4_K_M at the same file size。
- **核心与特点**：特点：主力语言 Python，协议 MIT。

#### 12. [replit/datacat](https://github.com/replit/datacat)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `horizon` · ★ 614 · E2_early_breakout
- **概述**：Self-hosted observability: metrics, logs, traces, dashboards and alerts.
- **核心与特点**：
  - Stores data in PostgreSQL or ClickHouse.
  - Accepts OpenTelemetry data

#### 13. [adventists-ai/sophon-realtime](https://github.com/adventists-ai/sophon-realtime)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `horizon` · ★ 550 · E2_early_breakout
- **概述**：Open full-duplex voice models that hear your tone and speak with one.
- **核心与特点**：
  - One GPU with vLLM-Omni, or fully offline on a Mac with MLX.
  - Zero-shot voice cloning, OpenAI Realtime / GPT-Live compatible, free hosted API trial.

#### 14. [huawei-csl/MACaQ](https://github.com/huawei-csl/MACaQ)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 基础大模型 / 机器学习与深度学习` · `horizon` · ★ 399 · E2_early_breakout · 🏭 制造 `53`
- **概述**：SOTA model-agnostic quantization for GGUF, local inference and beyond.
- **核心与特点**：
  - Quantize and run text, image, video and audio models with llama.cpp, vLLM, Diffusers and PyTorch.

#### 15. [morozovgirish/k9s](https://github.com/morozovgirish/k9s)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · ★ 260 · E2_early_breakout
- **概述**：K9S for Windows 10/11. Runs and manages Kubernetes clusters from a terminal-style interface, letting you browse pods, stream logs and edit resources without switching between…。
- **核心与特点**：特点：标签 desktop-app, install-k9s, productivity, software。

## 第二部分：自选关注频道速递（允许跨界重叠）

### 🤖 AI Agent（匹配 42 条 · 精选 Top 5）

#### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `74.8` · 分级 `track` · +853.3/天 (实测17h)
- **概述**：An agentic skills framework &amp; software development methodology that works.
- **核心与特点**：特点：主力语言 Shell。

#### 2. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.7` · 分级 `track` · +192.7/天 (实测17h)
- **概述**：The open source coding agent.
- **核心与特点**：特点：主力语言 TypeScript。

#### 3. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.1` · 分级 `track` · +174.6/天 (实测17h)
- **概述**：AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI。
- **核心与特点**：特点：主力语言 TypeScript。

#### 4. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.4` · 分级 `track` · +81.0/天 (实测17h)
- **概述**：Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, CoPilot, and Hermes Agent。
- **核心与特点**：
  - fewer tokens, fewer tool calls, 100% local

#### 5. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **信号指标**：热度 `66.2` · 分级 `track` · +600.5/天 (实测17h)
- **概述**：AI agent skill that researches any topic across Reddit, X, YouTube, HN, Polymarket, and the web。
- **核心与特点**：
  - then synthesizes a grounded summary

### 🧠 基础大模型（匹配 25 条 · 精选 Top 5）

#### 1. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.1` · 分级 `track` · +174.6/天 (实测17h)
- **概述**：AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI。
- **核心与特点**：特点：主力语言 TypeScript。

#### 2. [rtk-ai/rtk](https://github.com/rtk-ai/rtk)
- **信号指标**：热度 `67.1` · 分级 `track` · +117.3/天 (实测17h)
- **概述**：CLI proxy that reduces LLM token consumption by 60-90% on common dev commands.
- **核心与特点**：
  - Single Rust binary, zero dependencies

#### 3. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.4` · 分级 `track` · +81.0/天 (实测17h)
- **概述**：Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, CoPilot, and Hermes Agent。
- **核心与特点**：
  - fewer tokens, fewer tool calls, 100% local

#### 4. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **信号指标**：热度 `65.9` · 分级 `track` · +536.3/天 (实测17h)
- **概述**：两小时从 0 训出你的 64M 大模型。Train your own 64M LLM from scratch in 2 hours.
- **核心与特点**：特点：主力语言 Python。

#### 5. [alibaba/open-code-review](https://github.com/alibaba/open-code-review)
- **信号指标**：热度 `64.5` · 分级 `track` · +286.3/天 (实测17h)
- **概述**：Secure, fast, efficient, battle-tested at Alibaba&#x27;s scale.
- **核心与特点**：
  - Hybrid architecture code review tool: deterministic pipelines + LLM Agent, precise line-level comments, built-in multi-language ruleset (NPE,…

### 📱 端侧大模型与算力加速（匹配 27 条 · 精选 Top 5）

#### 1. [AMD-specific fork of llama.cpp](https://news.ycombinator.com/item?id=50657265)
- **信号指标**：热度 `66.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Miscellaneous bits and bobs from the tech world。
- **核心与特点**：
  - I recommend using llama-cpp-rdna-boosts if you have an AMD graphics card.
  - It’s lean, and increased my token generation from 35 to 55 tokens/second, and my prefill from 700 to 1300 tokens per second.
  - As of November 2026, an explosion in the number of bespoke inference engines has taken place.

#### 2. [An algebraic quantization of gravity from the null cone](https://news.ycombinator.com/item?id=50651863)
- **信号指标**：热度 `63.3` · 分级 `track` · 增速待积累 (unknown)
- **概述**：An algebraic quantization of gravity from the null cone。
- **核心与特点**：「An algebraic quantization of gravity from the null cone」高关注技术动态。

#### 3. [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)
- **信号指标**：热度 `57.1` · 分级 `track` · +23.7/天 (实测17h)
- **概述**：Speech-to-text, text-to-speech, speaker diarization, speech enhancement, source separation, and VAD using next-gen Kaldi with onnxruntime without Internet connection.
- **核心与特点**：
  - Support embedded systems, Android, iOS, HarmonyOS, Raspberry Pi, RISC-V, RK NPU, Axera NPU, Ascend NPU, x86_64 servers, websocket server/client,…

#### 4. [openvinotoolkit/openvino](https://github.com/openvinotoolkit/openvino)
- **信号指标**：热度 `55.7` · 分级 `track` · +159.2/天 (实测17h)
- **概述**：OpenVINO™ is an open source toolkit for optimizing and deploying AI inference。
- **核心与特点**：特点：主力语言 C++。

#### 5. [vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend)
- **信号指标**：热度 `47.5` · 分级 `track` · +2.8/天 (实测17h)
- **概述**：Community maintained hardware plugin for vLLM on Huawei Ascend。
- **核心与特点**：特点：主力语言 Python。

### 👁️ 计算机视觉与多模态（匹配 3 条 · 精选 Top 3）

#### 1. [Build Training-Ready Physical AI Datasets with Two Prompts in NVIDIA Cosmos](https://developer.nvidia.com/blog/build-training-ready-physical-ai-datasets-with-two-prompts-in-nvidia-cosmos)
- **信号指标**：热度 `30.0` · 分级 `horizon` · 增速待积累 (unknown)
- **概述**：World model accuracy starts with high-quality, diverse training datasets.
- **核心与特点**：
  - Yet capturing rare defects, nighttime incidents, and other challenging scenarios is…
  - Curate, augment, generate, and label physical AI data, orchestrated by your coding agent.
  - Turning raw data into training-ready datasets adds complexity, particularly when using disconnected tools and manual processes for curation,…

#### 2. [How to Run NVIDIA Cosmos 3 on Local AI Devices Using Hugging Face Diffusers](https://developer.nvidia.com/blog/how-to-run-nvidia-cosmos-3-on-local-ai-devices-using-hugging-face-diffusers)
- **信号指标**：热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：Running video generation models locally can be challenging when model weights and intermediate data exceed available GPU memory.
- **核心与特点**：
  - NVIDIA Cosmos 3 Nano is a world…

#### 3. [Anionex/h3-image-mlx](https://github.com/Anionex/h3-image-mlx)
- **信号指标**：热度 `26.9` · 分级 `watch` · 零净增长 (实测17h)
- **概述**：Faster local MiniMax H3 Image generation and editing on Apple Silicon with MLX, with ultra-low ram。
- **核心与特点**：特点：主力语言 Python，协议 Apache-2.0，标签 apple-silicon, diffusion-transformer, image-editing, local-inference。

### 📊 机器学习与深度学习（匹配 8 条 · 精选 Top 5）

#### 1. [pytorch/torchtitan](https://github.com/pytorch/torchtitan)
- **信号指标**：热度 `51.2` · 分级 `track` · +7.0/天 (实测17h)
- **概述**：A PyTorch native platform for training generative AI models。
- **核心与特点**：特点：主力语言 Python。

#### 2. [ShutongLiang/Neural-State-OS](https://github.com/ShutongLiang/Neural-State-OS)
- **信号指标**：热度 `35.7` · 分级 `track` · +32.1/天 (实测17h)
- **概述**：Calibrated internal-state modulation, readout, and neural observability for local dense language models.
- **核心与特点**：特点：主力语言 Python，协议 Apache-2.0，标签 activation-steering, affective-computing, embodied-ai, gemma。

#### 3. [huawei-csl/MACaQ](https://github.com/huawei-csl/MACaQ)
- **信号指标**：热度 `35.3` · 分级 `horizon` · +2.8/天 (实测17h)
- **概述**：SOTA model-agnostic quantization for GGUF, local inference and beyond.
- **核心与特点**：
  - Quantize and run text, image, video and audio models with llama.cpp, vLLM, Diffusers and PyTorch.

#### 4. [nbald/volta-forever](https://github.com/nbald/volta-forever)
- **信号指标**：热度 `31.0` · 分级 `track` · +11.2/天 (实测17h)
- **概述**：Your Tesla V100 is not dead: run unmodified CUDA 13 programs (PyTorch, vLLM, SGLang, llama.cpp) on Volta (sm_70).
- **核心与特点**：
  - A compatibility layer in front of NVIDIA&#x27;s driver library.

#### 5. [Tackling GPU Bottlenecks in Plane-Wave DFT with K-Point Batching and Mixed Precision](https://developer.nvidia.com/blog/tackling-gpu-bottlenecks-in-plane-wave-dft-with-k-point-batching-and-mixed-precision)
- **信号指标**：热度 `30.0` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：Training a next-generation machine learning interatomic potential (MLIP) requires ground truth: tens to hundreds of millions of density functional theory (DFT)…。
- **核心与特点**：特点：标签 Developer Tools &amp; Techniques, Edge Computing, Simulation / Modeling / Design, Cloud Services。

### 🕸️ 知识图谱与RAG（匹配 2 条 · 精选 Top 2）

#### 1. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.4` · 分级 `track` · +451.1/天 (实测17h)
- **概述**：There can be more than Notion and Miro.
- **核心与特点**：
  - AFFiNE(pronounced \[ə‘fain\]) is a next-gen knowledge base that brings planning, sorting and creating all together.
  - Privacy first, open-source, customizable and ready to use.

#### 2. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.4` · 分级 `track` · +81.0/天 (实测17h)
- **概述**：Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, CoPilot, and Hermes Agent。
- **核心与特点**：
  - fewer tokens, fewer tool calls, 100% local

### 🏭 制造业与工业物理AI（匹配 8 条 · 精选 Top 5）

#### 1. [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)
- **信号指标**：制造相关 `39` · 热度 `44.0` · 分级 `track` · +789.0/天 (实测17h)
- **概述**：Fast local LLM inference on plain CPUs.
- **核心与特点**：
  - No GPU, 8 GB of RAM · OpenAI-compatible server

#### 2. [intrinsic-ai/intrinsic-core](https://github.com/intrinsic-ai/intrinsic-core)
- **信号指标**：制造相关 `16` · 热度 `39.4` · 分级 `track` · +8.4/天 (实测17h)
- **概述**：Intrinsic Core™ provides an open, local runtime, SDK, and hardware agnostic, real-time control framework for industrial robotics.
- **核心与特点**：特点：主力语言 C++。

#### 3. [ShutongLiang/Neural-State-OS](https://github.com/ShutongLiang/Neural-State-OS)
- **信号指标**：制造相关 `30` · 热度 `35.7` · 分级 `track` · +32.1/天 (实测17h)
- **概述**：Calibrated internal-state modulation, readout, and neural observability for local dense language models.
- **核心与特点**：特点：主力语言 Python，协议 Apache-2.0，标签 activation-steering, affective-computing, embodied-ai, gemma。

#### 4. [huawei-csl/MACaQ](https://github.com/huawei-csl/MACaQ)
- **信号指标**：制造相关 `53` · 热度 `35.3` · 分级 `horizon` · +2.8/天 (实测17h)
- **概述**：SOTA model-agnostic quantization for GGUF, local inference and beyond.
- **核心与特点**：
  - Quantize and run text, image, video and audio models with llama.cpp, vLLM, Diffusers and PyTorch.

#### 5. [nbald/volta-forever](https://github.com/nbald/volta-forever)
- **信号指标**：制造相关 `30` · 热度 `31.0` · 分级 `track` · +11.2/天 (实测17h)
- **概述**：Your Tesla V100 is not dead: run unmodified CUDA 13 programs (PyTorch, vLLM, SGLang, llama.cpp) on Volta (sm_70).
- **核心与特点**：
  - A compatibility layer in front of NVIDIA&#x27;s driver library.

### 🖥️ IT架构与系统工程（匹配 30 条 · 精选 Top 5）

#### 1. [Slow Ubuntu security response times](https://lobste.rs/s/wzlzlh)
- **信号指标**：热度 `73.8` · 分级 `track` · +60.1/天 (实测17h)
- **概述**：Lately, I&#x27;m observing that Ubuntu&#x27;s response to severe security flaws On November 16th, details about a remote memory corruption called NoisyTCP (CVE-2026-99288) in the Linux kernel&#x27;s TCP stack were…。
- **核心与特点**：
  - See also: Recent news indicates that this is might be exploited in the wild: I think everyone understands that these times aren&#x27;t easy for…
  - Nevertheless, remote corruption vulnerabilities in the Linux kernel are the kind of thing where I expect updates to be available within hours,…
  - On a recent Ubuntu LTS system, the kernel version is 7.0.0-44.

#### 2. [Minipg: PostgreSQL as a Single Executable](https://news.ycombinator.com/item?id=50650892)
- **信号指标**：热度 `67.3` · 分级 `track` · +275.1/天 (实测17h)
- **概述**：Minipg: PostgreSQL as a Single Executable。
- **核心与特点**：「Minipg: PostgreSQL as a Single Executable」高关注技术动态。

#### 3. [juspay/hyperswitch](https://github.com/juspay/hyperswitch)
- **信号指标**：热度 `63.2` · 分级 `track` · +11.2/天 (实测17h)
- **概述**：Open source, composable payments platform \| PCI compliant \| SaaS and Self-host options \| Enables connectivity to multiple payment, payout, fraud, vault and tokenization providers…。
- **核心与特点**：特点：主力语言 Rust。

#### 4. [t8y2/dbx](https://github.com/t8y2/dbx)
- **信号指标**：热度 `61.0` · 分级 `track` · +83.8/天 (实测17h)
- **概述**：25 MB lightweight cross-platform database client for 100+ databases, including MySQL, PostgreSQL, SQLite, Redis, MongoDB, DuckDB, SQL Server, and Dameng.
- **核心与特点**：
  - Built-in AI, MCP Server, CLI, desktop and Docker. \| 轻量级跨平台数据库管理工具，支持 MySQL、PostgreSQL、SQLite、Redis、MongoDB、达梦等 100+…
  - 主力开发语言 Rust

#### 5. [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter)
- **信号指标**：热度 `59.6` · 分级 `track` · +1625.5/天 (实测17h)
- **概述**：A Claude Code skill bundle for bug hunting and external red-team work。
- **核心与特点**：
  - 85 skills, 16 slash commands, 681 disclosed-report patterns curated across 24 core vulnerability classes, plus enterprise identity +…

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `error` | 0 | 48749 | cs.CV: ConnectTimeout: timed out; cs.CL: ConnectTimeout: timed out; deadline reached |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `partial` | 39 | 40990 | llm_foundation: ReadTimeout: The read operation timed out |
| `github_trending` | `github` | `partial` | 84 | 48470 | FetchTimeoutError: Source deadline exceeded for https://github.com/trending/python; deadline reached |
| `hackernews` | `hackernews` | `ok` | 53 | 2868 | 53 HN stories |
| `huggingface_models` | `huggingface` | `error` | 0 | 24425 | ConnectTimeout: timed out |
| `huggingface_papers` | `huggingface` | `error` | 0 | 24428 | ConnectTimeout: timed out |
| `huggingface_spaces` | `huggingface` | `error` | 0 | 24426 | ConnectTimeout: timed out |
| `lobsters` | `lobsters` | `ok` | 23 | 6780 | 23 Lobsters stories |
| `rss_feeds` | `rss` | `partial` | 15 | 65480 | OpenCV Blog: ConnectTimeout: timed out; The Robot Report: ConnectTimeout: timed out; IEEE Spectrum AI: FetchTimeoutError: Source deadline exceeded for https://spectrum.ieee.org/feeds/topic/artificial-intelligence.rss; deadline reached |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
