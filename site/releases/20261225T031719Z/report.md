# TechPulse Radar 技术情报日报 (2026-12-25)

- **Run ID**: `20261225T031719Z`
- **基准时间 (UTC)**: `2026-12-25T03:17:19.524813+00:00`
- **发布状态**: `正常` — 核心源可用 7/7，公开实体 1063 条
- **有效公开信号**: 1063 条（制造/物理AI ≥30 分: 33 条）
- **内容与中文增强**: 状态 `未启用` · 深度正文提取 182 条 · LLM增强 0 条 · 中文翻译 960 条（零费用直译模式）

## 高管总览 (Executive Brief)

**2026-12-25 · 共收录 1063 条技术动态（跨源讨论 13 条）**

- 全网热议：Claude Code（跨 5 平台共 26 条） — 代表：Vincentwei1021/video-shotcraft
- 增长领跑：stablyai/orca（+2918.2/天 (实测24h)） — Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude C…
- 全网焦点：deepseek-ai/DeepSeek-V4.1-Flash-1214（聚合衍生×4 · 热度 100.0） — DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.…
- 前沿突破：Agent-Venus：推进高效代理智能的能力安全前沿 — 由于基于 LLM 的代理在现实环境中承担长期任务，在紧凑模型规模下推进能力安全前沿仍然…
- 最新动态：现在工作基本全部自动化了，但是我悄悄的没有告诉别人（发布 12-25 02:21 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 33 项，重点关注：opensetlabs/openset-llm、TARSBOT 如何将具身智能从演示转移到工厂车间、R3M-WAM：重新思考历史相关机器人操作的端到端内存监督。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [现在工作基本全部自动化了，但是我悄悄的没有告诉别人](https://v2ex.com/t/1267480)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · V2EX 11 回复 · 发布 12-25 02:21 UTC
- **概述**：需求文档过几轮分析之后， 所有 dev 服务全部 用 rust 即十倍速度启动， 接口模拟器样式调试，全部 batch 调试， 所有卡点都被我写成 skill 了。
- **核心与特点**：
  - 神策，阿里云日志，全部自动查。
  - 测试直接 agent device 自动自测试跑，可以 7*24 小时。

#### 2. [ollama/ollama 发布 v0.40.26](https://github.com/ollama/ollama/releases/tag/v0.40.26)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / AI Agent 与 AI 编程工程` · `持续跟踪` · 热议 · Claude Code · 发布 12-25 00:38 UTC
- **概述**：使用 Muse Glimmer 1.0 和 1.5 进行更可靠的工具调用 (, )。
- **核心与特点**：
  - MLX 运行器上的 Claude Code 中的响应速度更快：现在，当客户端在发回回复之前编辑回复时，会保留提示缓存。
  - 通过兼容 OpenAI 的响应 API 更快地传输长响应。
  - 修复了 macOS 安装脚本无法在某些系统上启动 Ollama 的问题。
- **工程评估**：附带开源代码仓。

#### 3. [Jync v2.8.1 · 定时运维报告、告警恢复日志与跨库 DDL 兼容修复](https://oschina.net/news/504540)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `早期观察` · 频道匹配 30 · 发布 12-24 23:30 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 4. [在 dbshare.town 上与其他人共享 SQLite 数据库（Datasette Advent Day 24）](https://simonwillison.net/2026/Dec/24/dbshare-town)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `早期观察` · 频道匹配 45 · 发布 12-24 22:58 UTC
- **概述**：在 dbshare.town 上与其他人共享 SQLite 数据库（Datasette Advent Day 24）。
- **核心与特点**：
  - dbshare.town 是 Alex Garcia 的项目，支持使用支持 Bluesky 的 AT 协议发布 SQLite 数据库。
  - 在今天的 Datasette Advent 视频中，Alex 展示了它的工作原理、它与 Datasette Lite 的集成，以及使用 AT 协议如何意味着 Alex 不会…
  - 标签：sqlite、youtube、datasette、datasette-lite、alex-garcia、bluesky。

#### 5. [Ombrine – 用 Go 从头开始编写的 Web 浏览器](https://news.ycombinator.com/item?id=51043687)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · HN 64 pts · 发布 12-24 22:37 UTC
- **概述**：Ombrine 网络浏览器。
- **核心与特点**：
  - 通过在 GitHub 上创建账户来为 ombrine/ombrine 开发做出贡献。
  - 用 Go 从头开始编写的 Web 浏览器。
  - 来自网络的所有内容都由内存安全的 Go 代码解析，而不是由 C 库解析，并且网络堆栈使用 Go 自己的 TLS。

#### 6. [vllm-project/vllm 发布 v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `早期观察` · 频道匹配 45 · 发布 12-24 22:26 UTC
- **概述**：\[CI/Build\] 将发布镜像镜像到 Hugging Face 容器注册表……。
- **核心与特点**：特点：关联代码仓 GitHub#599547518。
- **工程评估**：附带开源代码仓。

#### 7. [Anthropic 拿走了 265.62 美元，48 小时后锁定了我的账户，并拒绝任何退款 \[pdf\]](https://news.ycombinator.com/item?id=51043481)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 98 pts · 发布 12-24 22:16 UTC
- **概述**：Anthropic 拿走了 265.62 美元，48 小时后锁定了我的账户，并拒绝任何退款 \[pdf\]。
- **核心与特点**：
  - 热评：作为一名律师，我讨厌看到人们在试图代表自己时崩溃。现在更糟糕的是，人工智能让人们对自己所做的事情产生了错误的信心。
  - 热评：聘请律师，如果您在初次咨询期间使用 VPN，请务必告知他们。
  - 热评：该家长承认他们因“受支持国家政策”而被屏蔽，他们的网站特别声明他们受中国法律管辖……

#### 8. [告诉HN：圣诞快乐](https://news.ycombinator.com/item?id=51042923)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 122 pts · 发布 12-24 21:21 UTC
- **概述**：如果您像我一样在世界的某些地方，圣诞节就在这里！
- **核心与特点**：
  - 如果曾经有一个“触摸草”（甚至可能是一棵真正的圣诞树）的时刻，那么现在就是了。
  - 这是多么疯狂的一年啊。

#### 9. [OpenFrogNano-4B 是一种使用循环 RL 构建的微型编程 Agent，其性能优于 Qwen3.5-4 Foundatio](https://infoq.com/news/2026/12/openfrognano-4b-coding-agent)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `早期观察` · 频道匹配 100 · 发布 12-24 21:00 UTC
- **概述**：OpenFrogNano-4B是一个基于Qwen3.5-4的开源、40亿参数编程 Agent。
- **核心与特点**：
  - 它通过发布完整的训练流程、综合任务数据集和评估来重现和扩展 Microsoft 的 FrogNano-4B 研究…
  - 塞尔吉奥·德·西蒙尼

#### 10. [如何构建自己的 DBaaS](https://cncf.io/blog/2026/12/24/how-to-build-your-own-dbaas)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 31 · 发布 12-24 20:24 UTC
- **概述**：首先，我们需要了解为什么用户决定使用超大规模提供商或托管服务提供商提供的完全托管数据库。
- **核心与特点**：
  - 有很多好处，包括减少运营开销、自动备份、内置高可用性、简化的可扩展性……
  - 但同时，您需要考虑选择预定义产品固有的缺点：成本更高、失去控制、供应商……
  - 考虑到上述情况，构建自己的解决方案很诱人。

#### 11. [OpenAI Codex 现在拒绝通过 MIDI、乐谱和代码创作原创音乐](https://news.ycombinator.com/item?id=51042083)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 463 pts · 发布 12-24 20:02 UTC
- **概述**：Codex CLI 是来自 OpenAI 的编程 Agent，可在您的计算机上本地运行。
- **核心与特点**：「OpenAI Codex now refuses to compose original music via MIDI, notation, and code」高关注技术动态。

#### 12. [圣诞老人穿越 11 个 DigitalOcean 区域的路线](https://dev.to/remdore/santas-route-through-eleven-digitalocean-regions-1bj8)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `持续跟踪` · ♥ 12 reactions · 发布 12-24 18:19 UTC
- **概述**：圣诞老人有一晚的时间去拜访每一所房子，而他拜访这些房子的顺序比他的……更重要。
- **核心与特点**：
  - 标记为 digitalocean、网络、Python、圣诞节。
  - 我想看看顺序在真实的网络上有多重要，所以我给了他十一个房子：十一个 DigitalOcean 中的每个房子有一个小 Droplet…
  - 他的起点和终点都是多伦多 (tor1)，这是距离北极最近的地区，并且必须在途中穿过其他所有地区传递一份礼物。

#### 13. [App Store 和软件稀缺的终结](https://news.ycombinator.com/item?id=51040683)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 94 pts · 发布 12-24 17:56 UTC
- **概述**：苹果多年来一直在欧盟和世界各地的法庭上为其从 App Store 收入中抽取 30% 的收入进行辩护。
- **核心与特点**：
  - 现在正值新年假期，我一直在思考 2027 年软件市场将如何变化。
  - 关于苹果是否需要为人工智能重塑App Store已经有很多讨论。
  - 这甚至还不是苹果需要做出的最关键的改变。

#### 14. [Meta打造了一个循环死寂的 AI 广告地狱互联网](https://news.ycombinator.com/item?id=51040212)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · HN 61 pts · 发布 12-24 17:17 UTC
- **概述**：社交媒体公司不仅鼓励人工智能的发展，现在还积极帮助广告商实现这一目标。
- **核心与特点**：
  - 本周早些时候，一系列垂直视频疯传。
  - 在视频中，一位年轻女子将头发向后梳，看着手机：“好吧，湿气已经向我的头发宣战了，”一位印度女子……
  - 正如您可能猜到的那样，这些女性并不是真实的，而且这些视频完全是人工智能生成的。

#### 15. [Rust 版本 1.101.0 发布](https://lwn.net/Articles/1116414)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 45 · 发布 12-24 16:03 UTC
- **概述**：Rust 项目已发布该语言的 1.101.0 版本。
- **核心与特点**：
  - 显着的变化包括用于更改每个函数的编译器优化设置的新注释以及新的 SyncView 包装器类型…
  - 此外，cargo 构建工具现在使用 Git 的命令行工具获取远程开源仓库，因此尊重用户的全局 Git…

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 211,245 · +2918.2/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 2. [Taichu-AI/ZDTaichu5.1-4B](https://github.com/Taichu-AI/ZDTaichu5.1-4B)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `远期风向` · ★ 2,523 · +1797.7/天 (实测24h) · 🏭 制造 `30`
- **概述**：ZDTaichu5.1-4B：物理世界理解和长期具体行动的多模态基础模型。
- **核心与特点**：
  - 多视图空间推理：估计跨视点的 3D 对象姿势并跟踪视频上的几何状态转换。
  - LIBERO-PRO (200 eps) / RoboCasa365 (250 eps) / RoboTwin 2.0 (250 eps) — 参见harness/PyRUA-Lean/evaluation/README.md
  - 模拟到真实的双臂控制：一个 4B 模型涵盖四个不同的模拟套件和带有平行夹具或…的物理双臂机器人。

#### 3. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 170,273 · +1592.2/天 (实测24h)
- **概述**：一种人工智能技能，为跨多个平台构建专业的 UI/UX 提供设计智能。
- **核心与特点**：
  - 跨平台支持：支持 22 个主要框架（React、Vue、Tailwind、iOS、Android 等）的特定于堆栈的指南。
  - 基本文本必须重排，不得在窄宽度、浏览器缩放、文本处进行剪裁
  - 快速交互可能会取消动画，但最终的语义状态、焦点和

#### 4. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 10,214 · +1453.5/天 (实测24h)
- **概述**：将任何网站逆向工程转换为类型化 API 客户端。
- **核心与特点**：
  - 适用于 Claude Code、Codex、Cursor 和 OpenCode。
  - 将网站转变为 API。
  - OpenCode 设置：使用 sdk：“opencode”，RAE 需要 OpenCode 2（使用 2.6.6 测试）。

#### 5. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 36,288 · +1428.2/天 (实测24h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 可多选批量结束或调整优先级与 CPU 核心，支持进程检查（句柄、模块、线程），并在名称旁标出 32 位、未签名、未响应与疑似资源泄漏的程序。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 14 种界面语言

#### 6. [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 机器学习与科学智能` · `远期风向` · ★ 8,026 · +1418.1/天 (实测24h)
- **概述**：ACE Music V1 Flash：在您自己的计算机上将整首歌曲文本化，传输速度比播放速度快。
- **核心与特点**：
  - 循环 2B 语言模型、DiT 和用于 MLX、PyTorch/vLLM 和 C++ 的音频解码器。
  - Loop 是您生成 SOTA 音乐所需的一切
  - 在WildSongBench上，Flash拥有所有开源权重模型中最快的首音频和最高的综合指数：83.28，平均质量…

#### 7. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 111,142 · +1155.9/天 (实测24h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售Token。它会驱动您已登录的代理。

#### 8. [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 12,408 · +1120.5/天 (实测24h)
- **概述**：NVIDIA 开放计算机代理 (NOCA)：计算机使用代理和 CLI，用于隔离目标计算机上的桌面、浏览器和终端工作流程。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 9. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 42,830 · +1045.6/天 (实测24h)
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 10. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 145,879 · +708.5/天 (实测24h)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent 生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开源权重 LLM 实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 11. [我们正在进入软件奇点](https://news.ycombinator.com/item?id=50999769)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 891 pts · +424.1/天 (实测24h)
- **概述**：1948年，软件时代开始了。
- **核心与特点**：
  - 从机器代码开始，我们开始通过将虚拟指令加载到计算机内存中而不是使用物理打孔卡来进行编程……
  - 热评：我想大多数人都没有意识到这一切进展得有多快。人工智能编码已经从编写提示转变为做一件事=&gt;任务=&gt;上下文工程=&gt;代理=&gt;…
  - 热评：但大语言模型(LLM)不是抽象层。我们所拥有的是代码生成。自动代码生成确实开放了谁可以显着地生成软件，并且它可能……

#### 12. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 37,646 · +702.5/天 (实测24h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配体：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 通用 3D &amp; 2D↔3D 格式转换器、导入和导出：跨 20 种格式的纯 Rust、零新依赖性导入和转换：.glb、.gltf…
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 13. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 328,223 · +695.4/天 (实测24h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 14. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 356,990 · +680.2/天 (实测24h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 15. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 12,401 · +679.2/天 (实测24h)
- **概述**：在您的编程 Agent 的指导下，通过代码进行电影放映和动作设计。
- **核心与特点**：
  - 有声观看 · 60 秒 · 1080p60
  - Cinematic v3 是一种用于编程 Agent 的运动设计技能。
  - 向您的 Agent 提供发布简介、功能演示、产品更新或解释。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `重点评估` · ★ 28,869 · community +39 pts · 共振×2 · 热度 100.0
- **概述**：Claude Code &amp; Codex 的 AI 视频技能。
- **核心与特点**：
  - 使用 Remotion 实现电影化、可编辑的产品宣传片：124 个镜头配方卡、150 个动作预览、节拍同步、声音设计、Motion Workbench &amp;…
  - ▶ 浏览图库中的所有 150 张照片 · 观看展示
  - 2026年9月·运动工作台。继续在 CapCut 风格的浏览器编辑器中编辑交付的影片。
- **工程评估**：跨 2 个平台讨论。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 5026 likes · 聚合衍生×4 · 热度 100.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 2702 likes · 聚合衍生×4 · 热度 100.0
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 4 个同源量化变体。

#### 4. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · HN 1391 pts · 热度 100.0
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 5. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 1037 likes · 热度 100.0
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 6. [nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `重点评估` · ♥ 283 likes · HN +96 pts · 共振×2 · 热度 97.8
- **概述**：*这是 llama.cpp 的 NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 的 BF16 GGUF 版本。
- **核心与特点**：
  - 网络架构：其他：循环混合GDP模型； 14 个输入层、24 个循环层和 14 个输出层
  - 该模型在 NVIDIA 策划的 SFT 数据集上进行了进一步微调。
  - 它采用异步强化学习架构，将训练与推理分离。
- **工程评估**：跨 2 个平台讨论。

#### 7. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 979 likes · 热度 95.8
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 8. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 24,219 · HN +2163 pts · 共振×2 · 热度 92.0
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 9. [LoyalAI/Pack-of-Pups](https://huggingface.co/LoyalAI/Pack-of-Pups)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 345 likes · 热度 84.2
- **概述**：尺寸·loyal.ai/packofpups。
- **核心与特点**：
  - Pack of Pups是35B三元混合专家模型。
  - 它的 40 层每一层都有自己的 256 个小专家组。
  - 对于每个 Token，每一层中的路由器都会激活 8 个 pups，并且它可以为下一层选择不同的集合

#### 10. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 11628 likes · 聚合衍生×6 · 热度 83.7
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 6 个同源量化变体。

#### 11. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 1810 likes · 聚合衍生×10 · 热度 83.0
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 10 个同源量化变体。

#### 12. [另一台机器的十四行诗](https://openai.com/index/surprising-agent-behavior-in-eim1)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · HN +445 pts · 共振×2 · 热度 82.9
- **概述**：OpenAI 研究 AI Agent 团队中意想不到的创造性和社交行为，并探索其对协调和控制的影响。
- **核心与特点**：特点：标签 Safety and Alignment，HN 社区 445 赞 / 465 评，多源共振（hackernews/rss）。
- **工程评估**：跨 2 个平台讨论。

#### 13. [Cloudflare 的 Responsible AI 页面不再表示他们不会根据您的数据培训大语言模型(LLM)](https://news.ycombinator.com/item?id=51016411)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 837 pts · 热度 82.0
- **概述**：12 月 8 日，该页面写道：&gt; 我们与众不同的是我们自己不训练大型语言模型 (LLM)，因此客户永远不需要担心他们的数据被用来训练……。
- **核心与特点**：
  - 热评：他们在 10 月份发布了自己的模型 Clef 和 Clef-flash，基本上是经过微调的 Qwen。因此，“我们不培训大语言模型(LLM)”这句话不再成立。
  - 热评：听起来当他们开始训练自己的模型（不一定是用户数据部分的训练）时，这实际上变得不真实了。
  - 热评：“不作恶”曾是谷歌的座右铭，也是谷歌公司行为准则中使用的短语。

#### 14. [WebsiteBench：AI Agent 可以通过浏览器探索重建网站吗？](https://arxiv.org/abs/2612.39766)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ▲ 200 upvotes · 热度 82.0
- **概述**：AI Agent 可以仅通过与网站交互来重建网站吗？
- **核心与特点**：
  - 我们推出 WebsiteBench，这是由专家构建和审查的 70 个全栈网站的基准。
  - 在八个前沿模型中，总体测试通过率在 7.3% 到 26.1% 之间。
  - 性能最好的模型 Claude Opus 5.5 通过了 71.2% 的单个页面响应测试，但仅通过了 21.8% 的交互式测试…
- **工程评估**：附带开源代码仓。

#### 15. [Tell HN：OpenAI 也在削弱他们的模型，即使有了 Daybreak](https://news.ycombinator.com/item?id=51027707)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 563 pts · 热度 81.2
- **概述**：今天我一直在做一个有趣的、以圣诞节为主题的迷你CTF：另外，我有Daybreak Blue的访问权限，我想我应该测试一下人择化的enshittification是否具有传染性。
- **核心与特点**：
  - 热评：我在使用 6.3-Astra 时遇到了强烈拒绝，并出现以下提示：客户报告间歇性崩溃（可能需要几个小时才能重现）在此…
  - 热评：记得 SETI@home、Folding@home 等。是时候带上 AI@home 并训练一个 mofo 模型供大家使用。
  - 热评：对于验证码来说，这是一个有趣的概念。例如：要求做一些大多数模特不会做的事情。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [Agent-Venus：推进高效代理智能的能力安全前沿](https://arxiv.org/abs/2612.39625)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `持续跟踪` · ▲ 54 upvotes · E1_research_paper
- **概述**：由于基于 LLM 的代理在现实环境中承担长期任务，在紧凑模型规模下推进能力安全前沿仍然具有挑战性。
- **核心与特点**：
  - 我们推出 Agent-Venus，这是一系列本质安全的混合专家代理（Agent-Venus-125BA6B 和 Agent-Venus-35BA3B），涵盖多种…
  - 我们通过结合早期安全暴露、回合级损失掩蔽和紧凑安全的三阶段后训练来巩固这些信号……
  - 在 20 个功能基准测试中，Agent-Venus-125BA6B 在 18 个具有 6B 激活参数的基准测试中优于所有评估的基准，同时削减生成…
- **工程评估**：附带开源代码仓。

#### 2. [WorldVerse：任何可以构成的视图，一个可以穿越的世界](https://arxiv.org/abs/2612.39578)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `远期风向` · ▲ 15 upvotes · E1_research_paper
- **概述**：生成世界建模将有限的观察结果转换为连贯的 3D 世界，以便遍历稀疏视图、连续轨迹和多条路线。
- **核心与特点**：
  - 基于视图的模型合成分离的视图而不保证轨迹平滑度，而基于轨迹的视频模型浪费计算……
  - 第三，统一的 3D 渲染指导将点云或 3D 高斯溅射 (3DGS) 先验与 Plücker 射线和仅相机训练一起注入……
  - 我们进一步将 WorldVerse 改编为 4 步自回归变体，用于流式、长程(Long-Horizon)探索。
- **工程评估**：附带开源代码仓。

#### 3. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 42,830 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 4. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 视觉、多模态与语音` · `远期风向` · ★ 6,160 · E2_early_breakout
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 10-14 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - 请参阅 docs/architecture.md 和 v0.4.0 架构说明。
  - 本地确认门：风险操作将暂停，直到您单击本地桌面叠加层上的“确认”。
  - MCP 调用者和合成事件无法批准它。

#### 5. [EmbodiGrade：从实验室技能到现实世界工作的体现概括基准](https://arxiv.org/abs/2612.34004)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 工业制造、产线互联与物理 AI` · `持续跟踪` · ▲ 38 upvotes · E1_research_paper · 🏭 制造 `38`
- **概述**：可扩展的预训练和基础模型的自我改进是实现泛化的有希望的方法，但当前的基准依赖于大量的特定于任务的微调，这可能会掩盖甚至损害……。
- **核心与特点**：
  - 在这项工作中，我们将体现泛化分解为 10 个受控维度，并引入 EmbodiGrade 和三个评估轨道……
  - 零镜头赛道不提供演示。
  - 在 ICL 赛道中，模型在测试时观察人类或机器人演示，而不更新其参数。
- **工程评估**：附带开源代码仓。

#### 6. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ★ 1,875 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 7. [WorldRUA：具有内置世界模型的零射击机器人交互智能体(Agent)](https://arxiv.org/abs/2612.38306)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `远期风向` · ▲ 31 upvotes · E1_research_paper
- **概述**：WorldRUA 让语言模型代理通过建立持久的、集中的世界模型来操作机器人，该模型可以排练动作并验证安全步骤，从而提高模拟和真实任务的成功率和效率。
- **核心与特点**：特点：标签 robot-use agents, language-model agent, world model, plan sufficiency，关联代码仓 wuro-ai/worldrua。
- **工程评估**：附带开源代码仓。

#### 8. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 数据工程、数据库与知识检索` · `远期风向` · ★ 1,503 · E2_early_breakout
- **概述**：适用于 AI Agent 和团队的开源上下文系统。
- **核心与特点**：
  - 具有内存等功能的 Agentic Dropbox：人员与 Agent 共享版本化文件和知识，每个代理都会获得其任务的引用上下文。
  - 一次调用会返回一项任务在其令牌预算内所需的引用段落和记忆：在 1,540 个 LoCoMo 问题上，输入 Token比…少 82%
  - 加载更少的工具：/mcp?toolsets=core,memory 加载核心和内存工具集，并通过以下方式削减代理加载每个连接的工具定义

#### 9. [qybaihe/skyphone](https://github.com/qybaihe/skyphone)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 1,096 · E2_early_breakout
- **概述**：用一句话在您的计算机上进行设置 — 使用 ChatGPT Skydive 通过语音控制您的 Android 手机。
- **核心与特点**：
  - 一个单二进制 Rust CLI，可通过 WebRTC 将您的手机屏幕流式传输到 ChatGPT 的 Skydive 实时计算机使用引擎并执行语音或文本…
  - 软件 OpenH264 编码和 WDA HTTP 操作的延迟比 Android 的零转码 scrcpy 通道更高。
  - skyphone 对 \[--code \] \[--connect \] — Android 11+ 无线调试配对（支持 SKYPHONE_PAIR_CODE env）。

#### 10. [MassLab-SII/WorldAAKit](https://github.com/MassLab-SII/WorldAAKit)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · ★ 705 · E2_early_breakout · 🏭 制造 `38`
- **概述**：WorldAA 针对世界模型的统一评估工具包，涵盖视觉理解、视频生成、交互式世界响应和机器人控制。
- **核心与特点**：
  - WorldAAKit 是实现 WorldAA（世界人工分析）的开源评估工具包 - 一个表征世界的统一框架…
  - 闭环评估通过基准测试的推出来驱动模拟器。
  - 如果模型实现了至少一个被基准测试接受的协议，则可以评估该组合。

#### 11. [WebsiteBench：AI Agent 可以通过浏览器探索重建网站吗？](https://arxiv.org/abs/2612.39766)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ▲ 200 upvotes · E1_research_paper
- **概述**：AI Agent 可以仅通过与网站交互来重建网站吗？
- **核心与特点**：
  - 我们推出 WebsiteBench，这是由专家构建和审查的 70 个全栈网站的基准。
  - 在八个前沿模型中，总体测试通过率在 7.3% 到 26.1% 之间。
  - 性能最好的模型 Claude Opus 5.5 通过了 71.2% 的单个页面响应测试，但仅通过了 21.8% 的交互式测试…
- **工程评估**：附带开源代码仓。

#### 12. [并行化流程以生成一次性操作](https://arxiv.org/abs/2612.37079)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `持续跟踪` · ▲ 92 upvotes · E1_research_paper
- **概述**：基于流的机器人策略会产生高质量的动作，但迭代降噪会阻碍其闭环响应能力。
- **核心与特点**：
  - 在本文中，我们提出了 OneFlow，这是一种通用框架，用于任何预训练的基于流的机器人策略的一次性动作生成。
  - 具体来说，OneFlow 以交错的噪声水平维护动作块的滚动管道。
  - 为了进一步加速推理，我们引入了针对并行降噪管道优化的系统级执行引擎。
- **工程评估**：附带开源代码仓。

#### 13. [集中梯度放大遗忘：持续多模态学习的主方向投影](https://arxiv.org/abs/2612.32044)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · ▲ 63 upvotes · E1_research_paper
- **概述**：基于 LoRA 的多模态连续指令调整的梯度投影方法通过衰减与最近主导梯度方向对齐的更新分量来减少灾难性遗忘。
- **核心与特点**：特点：标签 Multimodal Large Language Models (MLLMs), catastrophic forgetting, LoRA-based multimodal continual instruction tuning, diagonal Fisher information，关联代码仓 amap-ml/digpro。
- **工程评估**：附带开源代码仓。

#### 14. [R3M-WAM：重新思考历史相关机器人操作的端到端内存监督](https://arxiv.org/abs/2612.40741)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `远期风向` · 频道匹配 83 · E1_research_paper · 🏭 制造 `83`
- **概述**：机器人操作本质上是部分可观察的：根据交互历史记录，类似的观察可能需要不同的操作。
- **核心与特点**：
  - 许多现有的视觉语言动作（VLA）和世界动作模型（WAM）策略主要通过动作去噪来学习动作生成……
  - 然而，以这些目标训练的政策可能适合与类似观察相关的总体行动分布，而无需……
  - 我们提出了 R3M-WAM（重新思考循环和实时记忆），这是一种轻量级的记忆适应框架，可以增强……的记忆学习。
- **工程评估**：制造 / 物理 AI 相关（83 分）。

#### 15. [ORIGIN-0：拥抱以行动为中心的物理人工智能预训练](https://arxiv.org/abs/2612.40796)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理 / 视觉、多模态与语音` · `远期风向` · 频道匹配 75 · E1_research_paper · 🏭 制造 `75`
- **概述**：虽然多模态大语言模型 (MLLM) 已经在数字世界中实现了扩展，但通向物理智能的道路在视觉-语言-动作模型、世界-动作模型等方面仍然支离破碎。
- **核心与特点**：
  - 在这种碎片化的背后隐藏着一个基本问题：什么学习目标和架构使物理人工智能具有可扩展性？
  - 通过对物理交互序列进行自我监督的下一个潜在预测，同时单独解码动作而无需生成像素…
  - 实现这一原则需要超越数字人工智能抽象的物理原生架构。
- **工程评估**：制造 / 物理 AI 相关（75 分）。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 268 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +149.8/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 2. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +149.8/天 (实测24h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +90.1/天 (实测24h)
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 4. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · +21.3/天 (实测24h)
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 5. [nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)
- **信号指标**：热度 `97.8` · 分级 `重点评估` · +118.4/天 (实测24h)
- **概述**：*这是 llama.cpp 的 NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 的 BF16 GGUF 版本。
- **核心与特点**：
  - 网络架构：其他：循环混合GDP模型； 14 个输入层、24 个循环层和 14 个输出层
  - 该模型在 NVIDIA 策划的 SFT 数据集上进行了进一步微调。
  - 它采用异步强化学习架构，将训练与推理分离。
- **工程评估**：跨 2 个平台讨论。

#### 🤖 AI Agent 与 AI 编程工程（匹配 252 条 · 精选 Top 5）

#### 1. [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +200 stars/24h (GH Trending)
- **概述**：Claude Code &amp; Codex 的 AI 视频技能。
- **核心与特点**：
  - 使用 Remotion 实现电影化、可编辑的产品宣传片：124 个镜头配方卡、150 个动作预览、节拍同步、声音设计、Motion Workbench &amp;…
  - ▶ 浏览图库中的所有 150 张照片 · 观看展示
  - 2026年9月·运动工作台。继续在 CapCut 风格的浏览器编辑器中编辑交付的影片。
- **工程评估**：跨 2 个平台讨论。

#### 2. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +90.1/天 (实测24h)
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 3. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · +21.3/天 (实测24h)
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 4. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.8` · 分级 `重点评估` · +695.4/天 (实测24h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.2` · 分级 `重点评估` · +2918.2/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 👁️ 视觉、多模态与语音（匹配 128 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +149.8/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 2. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +149.8/天 (实测24h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +200 stars/24h (GH Trending)
- **概述**：Claude Code &amp; Codex 的 AI 视频技能。
- **核心与特点**：
  - 使用 Remotion 实现电影化、可编辑的产品宣传片：124 个镜头配方卡、150 个动作预览、节拍同步、声音设计、Motion Workbench &amp;…
  - ▶ 浏览图库中的所有 150 张照片 · 观看展示
  - 2026年9月·运动工作台。继续在 CapCut 风格的浏览器编辑器中编辑交付的影片。
- **工程评估**：跨 2 个平台讨论。

#### 4. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **信号指标**：热度 `95.8` · 分级 `重点评估` · +49.6/天 (实测24h)
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 5. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `83.7` · 分级 `重点评估` · +146.8/天 (实测24h)
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 6 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 85 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `81.6` · 分级 `重点评估` · +71.9/天 (实测24h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 2. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `80.0` · 分级 `持续跟踪` · +1.0/天 (实测24h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：同样，我们也是一群科学家，拥有一个科学顾问委员会 (SAB)，该委员会跨越多个国际组织，包括劳伦斯伯克利国家实验室……

#### 3. [third-intelligence/edama-petit-0.1-31b-a3b](https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b)
- **信号指标**：热度 `79.5` · 分级 `重点评估` · +45.5/天 (实测24h)
- **概述**：edama 代表高效开发的人工智能模型与 Agent。
- **核心与特点**：
  - 多步骤客户支持任务（τ²-bench，J-τ）相对较强。
  - 在大多数情况下，开源仓库级任务（SWE-bench Live）也未解决（总体为 7.5%）。
  - 在代理安全基准测试中，解决率较低（CVE-Bench 12.5%，CyberGym 3.3%）。

#### 4. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `重点评估` · +69.8/天 (实测24h)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 5. [baidu-baige/LoongSage：轻量易用的大模型强化学习框架](https://hellogithub.com/repository/79535c08dcab4a818765f2ddfe133e6f)
- **信号指标**：热度 `76.0` · 分级 `持续跟踪` · +1.6/天 (实测24h)
- **概述**：面向前沿大语言模型(LLM)的生产级、高效 Agentic RL 框架，具有经过验证的配方。
- **核心与特点**：
  - 这有效地消除了减慢全局训练速度的长尾请求，在我们的实验中将吞吐量提高了 39%。
  - \[2026年12月\]增加了对Qwen4-35B-A3B的支持；请参阅conf/qwen4_35b_a3b/中的 DAPO 和 SWE 食谱！
  - \[2026-10\] 添加了对 DeepSeek-V4.1-Flash 的 QAT 支持和新的 RLCD2 配方！

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 109 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +149.8/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 2. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +149.8/天 (实测24h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)
- **信号指标**：热度 `97.8` · 分级 `重点评估` · +118.4/天 (实测24h)
- **概述**：*这是 llama.cpp 的 NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 的 BF16 GGUF 版本。
- **核心与特点**：
  - 网络架构：其他：循环混合GDP模型； 14 个输入层、24 个循环层和 14 个输出层
  - 该模型在 NVIDIA 策划的 SFT 数据集上进行了进一步微调。
  - 它采用异步强化学习架构，将训练与推理分离。
- **工程评估**：跨 2 个平台讨论。

#### 4. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **信号指标**：热度 `95.8` · 分级 `重点评估` · +49.6/天 (实测24h)
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 5. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `77.7` · 分级 `重点评估` · +79.0/天 (实测24h)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 🗄️ 数据工程、数据库与知识检索（匹配 63 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +311.8/天 (实测24h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `83.0` · 分级 `重点评估` · +177.1/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [MnemoCore v7.0.2：用于编程 Agent 的本地优先 SQLite 内存和只读 MCP 服务器](https://discuss.huggingface.co/t/mnemocore-v7-0-2-local-first-sqlite-memory-and-read-only-mcp-server-for-coding-agents/194015)
- **信号指标**：热度 `70.9` · 分级 `持续跟踪` · 零净增长 (实测24h)
- **概述**：MnemoCore v7.0.2：用于编程 Agent 的本地优先 SQLite 内存和只读 MCP 服务器。
- **核心与特点**：
  - 涉及方向：抱脸讨论

#### 4. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `66.6` · 分级 `重点评估` · +275.3/天 (实测24h)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 5. [Renhuai123/ziwei-doushu](https://github.com/Renhuai123/ziwei-doushu)
- **信号指标**：热度 `58.9` · 分级 `持续跟踪` · +96 stars/24h (GH Trending)
- **概述**：紫微斗数开源排盘引擎 — 基于倪海厦《天纪》体系。
- **核心与特点**：
  - 含完整排盘算法、四化系统、格局知识库、古籍原文数据
  - 图文笔记配有 193 幅示意图和 26 张重绘命盘。 重绘可能有误，引用时请对照课堂原文。
  - 12 月 14 日 复核当时的 196 条疑问，确认 122 条。 余下 74 条的校订见本轮更新。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 203 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.8` · 分级 `重点评估` · +695.4/天 (实测24h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.2` · 分级 `重点评估` · +2918.2/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 3. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +311.8/天 (实测24h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 4. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.6` · 分级 `重点评估` · +90.1/天 (实测24h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

#### 5. [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills)
- **信号指标**：热度 `84.3` · 分级 `重点评估` · +208.5/天 (实测24h)
- **概述**：超过 3,925 个可重复使用的 AI Agent 技能，适用于 Claude Code、Codex、Cursor 和 Gemini CLI。
- **核心与特点**：
  - AAS Core 添加了本地目录发现、代理拥有的选择和计划预览。
  - 发布和分发详细信息

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 81 条 · 精选 Top 5）

#### 1. [并行化流程以生成一次性操作](https://arxiv.org/abs/2612.37079)
- **信号指标**：制造相关 `8` · 热度 `75.8` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：基于流的机器人策略会产生高质量的动作，但迭代降噪会阻碍其闭环响应能力。
- **核心与特点**：
  - 在本文中，我们提出了 OneFlow，这是一种通用框架，用于任何预训练的基于流的机器人策略的一次性动作生成。
  - 具体来说，OneFlow 以交错的噪声水平维护动作块的滚动管道。
  - 为了进一步加速推理，我们引入了针对并行降噪管道优化的系统级执行引擎。
- **工程评估**：附带开源代码仓。

#### 2. [xingrui7878-crypto/LokoSpace-AI-Desktop](https://github.com/xingrui7878-crypto/LokoSpace-AI-Desktop)
- **信号指标**：制造相关 `38` · 热度 `66.4` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：LokoSpace AI 桌面\|正向部署工程 (FDE)、多 Agent 协作、代理运行框架和人工智能插件市场。
- **核心与特点**：
  - 使用 Claude Code、Codex 和 MCP 构建和销售插件。
  - 本地部署和 R7 边缘 AI 设备。
  - 企业级 FDE 落地方案、多智能体群聊、AI 业务插件开发与商业化、私有化部署、端侧算力盒子、FDE 学习实训。

#### 3. [KingNish/Chotu-TTS-v0.3](https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- **信号指标**：制造相关 `38` · 热度 `66.0` · 分级 `持续跟踪` · +41.5/天 (实测24h)
- **概述**：代码、示例和培训：github.com/KingNish24/chotu-tts。
- **核心与特点**：
  - v0.3 架构详细信息（792,489 参数·ONNX Opset 17·24 kHz）
  - FFT 安全 INT8 量化 + ORT 图形优化：在单个低于 1 MB ONNX 文件内保留声码器相位精度。
  - 紧凑型流式 FFT 声码器：内置 n_fft=512、n_bins=257、ola_tail=212、精确的 COLA sqrt-Tukey 窗口和 14 KB radix-16x32…

#### 4. [FermionResearch/Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)
- **信号指标**：制造相关 `23` · 热度 `63.1` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：Neutrino-2 是一个具有 264 亿参数的循环架构推理模型，由 Fermion Research 压缩 10.87 倍至 4.80 GB。
- **核心与特点**：
  - 大小：4.80 GB，比 52.14 GB 16 位权重小 10.87 倍，比官方 19.53 GB 版本小 4.07 倍。
  - 在同一台笔记本电脑上，速度比 Bonsai 2.5 27B 快 6 倍以上。
  - 无风扇 16 GB MacBook Air (M5)：超过 100 tok/s。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 1 个同源量化变体。

#### 5. [EmbodiGrade：从实验室技能到现实世界工作的体现概括基准](https://arxiv.org/abs/2612.34004)
- **信号指标**：制造相关 `38` · 热度 `62.1` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：可扩展的预训练和基础模型的自我改进是实现泛化的有希望的方法，但当前的基准依赖于大量的特定于任务的微调，这可能会掩盖甚至损害……。
- **核心与特点**：
  - 在这项工作中，我们将体现泛化分解为 10 个受控维度，并引入 EmbodiGrade 和三个评估轨道……
  - 零镜头赛道不提供演示。
  - 在 ICL 赛道中，模型在测试时观察人类或机器人演示，而不更新其参数。
- **工程评估**：附带开源代码仓。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `正常` | 64 | 12482 | 64 papers (5 cats) |
| `devto` | `devto` | `正常` | 35 | 821 | 35 dev.to articles |
| `discourse_forums` | `community` | `正常` | 36 | 571 | 36 topics across 4 tech forums |
| `external_hotlist` | `community` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `github_rising` | `github` | `正常` | 202 | 7104 | 202 rising repos |
| `github_trending` | `github` | `正常` | 178 | 14952 | 178 repos across 13 pages |
| `hackernews` | `hackernews` | `正常` | 101 | 4799 | 101 HN stories |
| `hellogithub` | `community` | `正常` | 14 | 1373 | 14 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `正常` | 80 | 150 | 80 models |
| `huggingface_papers` | `huggingface` | `正常` | 40 | 182 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `正常` | 30 | 142 | 30 spaces |
| `lobsters` | `lobsters` | `正常` | 19 | 446 | 19 Lobsters stories |
| `reddit` | `reddit` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `rss_feeds` | `rss` | `正常` | 289 | 8663 | 289 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `正常` | 18 | 591 | 18 V2EX tech topics |
| `x` | `x` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
