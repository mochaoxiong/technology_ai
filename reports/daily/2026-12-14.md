# TechPulse Radar 技术情报日报 (2026-12-14)

- **Run ID**: `20261214T000003Z`
- **基准时间 (UTC)**: `2026-12-14T00:00:03.005453+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 708 条
- **有效公开信号**: 708 条（制造/物理AI ≥30 分: 14 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 73 条 · LLM增强 0 条 · 中文翻译 501 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-14 技术情报雷达：覆盖 708 条公开技术信号**

- 增长最快 Top1：wrong-nebula/sculta（+3869.0/天 (实测24h)）
- 高关注 Top1：Rust Needs to Decentralize（热度 86.2）
- 最新发布 Top1：GPT-6.3 Astra is a beast at video creation and 3D modeling（发布 12-13 22:16 UTC）
- 未来前沿 Top1：SteelmanLabs/Dexter-1-0.8B（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 14 项，重点关注：Enable Reasoning-Based Robotic Navigation with NVIDIA Alpamayo、The hidden data problem holding back physical AI、Release Anomalib Library v2.9.0。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [GPT-6.3 Astra is a beast at video creation and 3D modeling](https://simonwillison.net/2026/Dec/13/astra-is-a-beast)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `watch` · 频道匹配 91 · 发布 12-13 22:16 UTC
- **概述**：它只普遍可用了大约 48 小时，但很快人们就发现 OpenAI 的新 GPT-6.3 Astra 最令人印象深刻的功能之一就是它的天赋……。
- **核心与特点**：
  - 我将分享我自己的一些实验，并深入探讨它是如何实现这些结果的。
  - 2D 动画 AI mega-slop Matthew Berman 分享了他针对“尽可能制作最 AI-slop 视频”这一提示的结果。
  - 我忍不住亲自尝试一下这个提示。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 2. [ggml-org/llama.cpp 发布 b13253](https://github.com/ggml-org/llama.cpp/releases/tag/b13253)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `watch` · 频道匹配 75 · 发布 12-13 21:48 UTC
- **概述**：opencl：为 Q4_0、Q4_K、Q5_K、Q6_K 和 Q8_0 添加 A7 DP4A GEMM (#32510)。
- **核心与特点**：特点：关联代码仓 ggml-org/llama.cpp。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

#### 3. [ggml-org/llama.cpp 发布 b13252: opencl: check weight widths in fused norm and rms_norm (#34535)](https://github.com/ggml-org/llama.cpp/releases/tag/b13252)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `watch` · 频道匹配 75 · 发布 12-13 21:47 UTC
- **概述**：融合内核假定全角 w 和 b（rms_norm 只能通过整个 float4 重复 w），因此较窄的内核会被错误读取或超出范围。
- **核心与特点**：
  - 不要熔断它们。
  - 也拒绝非 F32 规范而不是断言。
  - 这修复了 Talkie 和 Muse Spark 的错误结果，可以使用 test-llama-archs 重现。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

#### 4. [Native macOS on OnePlus Pad 2 Pro](https://news.ycombinator.com/item?id=50881180)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 76 pts · 发布 12-13 21:00 UTC
- **概述**：一加平板 2 Pro 直接运行 macOS，支持触控、压感手写笔和磁吸键盘，骁龙 8 至尊版的 CPU 性能介于 Apple M2 与 M3 之间。
- **核心与特点**：
  - Apple 账户（免费账户即可），用于从 Apple 开发者网站下载 Xcode SDK 与内核调试套件（KDK），存放位置见构建
  - 旗舰性能：骁龙 8 至尊版，CPU 性能介于 Apple M2 与 M3 之间； Adreno 830 GPU 提供硬件图形加速。
  - 触控 macOS：13.2 英寸 3.4K 触控屏，120 Hz 刷新率。 触控 Mac 目前仅见于 Apple 的高端 MacBook Pro。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 5. [Linux for M4 Macs with Vulkan 1.4; M5 Launch Imminent; Gravity Linux Release](https://news.ycombinator.com/item?id=50880229)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 285 pts · 发布 12-13 19:39 UTC
- **概述**：Gravity Linux 是 Fedora 的重新组合，为 Apple Silicon Mac 带来了快速、现代的 Linux 桌面。
- **核心与特点**：
  - 自上次 Gravity Linux 进度更新以来，我们取得了可笑的进展
  - 我们很自豪地宣布适用于所有 M4 Class Mac 和 MacBook Neo 的 Gravity Linux Alpha 版本。
  - 有一些限制（如下所列）。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 6. [AI is writing the equivalent of the public internet every 15 days](https://news.ycombinator.com/item?id=50879862)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 299 pts · 发布 12-13 19:06 UTC
- **概述**：SID Research 估计，到 2026 年，大语言模型(LLM)每 15 天就会编写一个索引公共网络的输出 Token，是人类编写的所有数字文本的 1.7 倍。
- **核心与特点**：
  - 我们提供的证据表明，截至 2026 年 12 月，LLM 生成的输出 Token数量可能是人类编写的 1.7 倍……
  - 本文解释了我们的方法并简要讨论了潜在的影响。
  - 论文 SID 研究 2026 年 11 月 14 日
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 7. [AI Hulud: A Live Malicious Campaign Targeting AI Agents Is Spreading](https://news.ycombinator.com/item?id=50879674)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · HN 89 pts · 发布 12-13 18:47 UTC
- **概述**：AI Hulud 是 Shai-Hulud 蠕虫病毒的新变种，它的目标是 AI Agent而不是开发人员。
- **核心与特点**：
  - 该蠕虫将文件植入 Claude、Gemini 和 Cursor 在打开文件夹时读取的开源仓库中：一个会话启动挂钩、一个始终在线的…
  - 它们都触发相同的加载程序，该加载程序执行恶意软件。
  - 到目前为止，大约 50 个被劫持帐户的 385 个开源仓库受到影响，并且该蠕虫仍在传播。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 8. [DuckLabs Extends DuckDB Across Many Nodes with DuckDB Scales](https://infoq.com/news/2026/12/ducklabs-db-scales)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `watch` · 频道匹配 45 · 发布 12-13 15:59 UTC
- **概述**：DuckLabs 推出了 DuckDB Scales，该扩展允许 DuckDB 在多个节点上运行单个分析查询，同时保留 DuckDB 的 SQL 方言。
- **核心与特点**：
  - 它可在 Amazon Athena 中预览，计划于 2027 年上半年发布开源版本。
  - 作者：罗伯特·克扎钦斯基
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 9. [Rust Needs to Decentralize](https://news.ycombinator.com/item?id=50877748)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 152 pts · Lobsters +17 pts · 共振×2 · 发布 12-13 15:46 UTC
- **概述**：我们无法阻止世界改变，但我们可以影响它如何改变。
- **核心与特点**：
  - 这篇文章是 Rust 应该对 AI 重新实现做什么？ 的第 4/4 部分。
  - 他始终抵制诱惑，选择一条清晰、安全的路线，并警告“这条路永远会陷入停滞。”
  - 分叉软件越容易，分叉社区就越困难。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；获 2 个独立平台共振背书。

#### 10. [Deterministic BitTorrent Infohashes for Open-Weight Models](https://news.ycombinator.com/item?id=50876782)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 234 pts · 发布 12-13 14:26 UTC
- **概述**：通过 BitTorrent 从 Pirate Face 播种机下载 HF 模型。
- **核心与特点**：
  - \`pf work\` 将排队的模型从 Hugging Face 流式传输到内存中并构建其种子，而不将模型字节保存到磁盘。
  - 如果没有本机哈希器，它会在文件边界保存进度。
  - 设置“PF_NO_STAR_HINT=1”或“PF_QUIET=1”来抑制它。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 11. [Our Product Hunt Demo Took Blender, Claude, Four Laptops and a Farm of Strangers](https://dev.to/lovestaco/our-product-hunt-demo-took-blender-claude-four-laptops-and-a-farm-of-strangers-2j30)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ♥ 37 reactions · 发布 12-13 14:02 UTC
- **概述**：大家好，我是 Maneshwar，我正在构建 LiveReview — 一个爆炸半径感知 AI 代码审查，专为……。
- **核心与特点**：
  - 标记为搅拌机、人工智能、devops、showdev。
  - 这是我们在 Product Hunt 上推出 LiveReview 的视频。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 12. [Keeping health check noise out of a Caddy access log](https://dev.to/alexgeorgiev17/keeping-health-check-noise-out-of-a-caddy-access-log-3hp0)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · ♥ 9 reactions · 发布 12-13 11:00 UTC
- **概述**：Caddy 2.11.8 添加了 log_level 指令。
- **核心与特点**：
  - 我针对 2.11.7 对其进行了测试，在 30 个并发请求下运行（零不匹配），并检查它是否确实隐藏了任何内容。
  - 标记为球童、devops、网络、docker。
  - 上周我写了一篇关于在一个小项目中将 nginx 替换为 Caddy 的文章，并在没有注意到的情况下丢失了我的访问日志，因为 Caddy 只记录您的内容…
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 13. [And now we are Rust](https://lobste.rs/s/fo3c2p)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 57 pts · 发布 12-13 08:37 UTC
- **概述**：现在我们是 Rust。
- **核心与特点**：
  - 涉及方向：release, rust
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 14. [年初我还在嘲笑用 ai 剪辑视频的人](https://v2ex.com/t/1264289)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · V2EX 39 回复 · 发布 12-13 07:40 UTC
- **概述**：但是认为用 ai 剪辑视频太浪费 token 了，得不偿失 但是现在用 6.3Astra 剪辑视频真的太流畅了，效果又好，甚至不需要剪辑软件直接就完成了 AI 发展实在太快了。
- **核心与特点**：
  - 涉及方向：openai
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 15. [为什么全是讨论 gpt 没有 Claude](https://v2ex.com/t/1264283)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · V2EX 24 回复 · 发布 12-13 06:44 UTC
- **概述**：很多其实是可以稳定用 Claude 的啊，有些环境做好都运行漫长时间了。
- **核心与特点**：
  - 涉及方向：programmer
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 23,422 · +3869.0/天 (实测24h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 可选的无头服务器（\`sculta-server\`）：单独的选择加入 HTTP/1.1 工作箱（，紧凑的静态二进制文件，\`
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；GPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 2. [rokartur/rscode](https://github.com/rokartur/rscode)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · ★ 4,685 · HN +172 pts · 共振×2 · +2817.0/天 (实测24h)
- **概述**：Visual Studio Code，用 Rust 重建。
- **核心与特点**：
  - 相同的外观、键盘、鼠标、设置和扩展 API，根据上游源代码逐部分检查。
  - 工作台、编辑器和服务都是 Rust；扩展在 VS Code 自己的扩展主机（Bun 上）中运行不变。
  - 专为 macOS 和 Linux 构建； Windows 正在进行中。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；Apache-2.0 协议友好；获 2 个独立平台共振背书。

#### 3. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · ★ 17,997 · +2035.0/天 (实测24h)
- **概述**：现代 Windows 任务管理器 · A modern task manager for Windows, built with Rust and GPUI Kit.
- **核心与特点**：
  - 快速、现代、信息丰富的 Windows 任务管理器
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭（ 使用说明 ）
  - 交给 AI 客户端：单击交给 AI 配置卡片中的复制指令，发送给可执行命令或编辑文件的 AI 客户端（例如编程助手），由其写入自身的 MCP 配置。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 4. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 179,618 · +1901.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [twobirdsfly/Hentai-Park](https://github.com/twobirdsfly/Hentai-Park)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 11,584 · +1793.0/天 (实测24h)
- **概述**：跨平台成人内容聚合客户端：图集、视频、音声、小说与游戏资源。
- **核心与特点**：
  - 支持聚合搜索、排行榜、阅读播放、订阅追更、离线下载与隐私保护 \| Cross-platform adult content client for images
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 6. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 211,913 · +1327.0/天 (实测24h)
- **概述**：让你的AI Agent像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - 马尾辫5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 7. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 数据工程、数据库与知识检索` · `track` · ★ 39,029 · +1139.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 8. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 62,537 · +980.0/天 (实测24h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 9. [tt-a1i/archify](https://github.com/tt-a1i/archify)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 109,638 · +730.0/天 (实测72h)
- **概述**：将任何想法、计划或代码库转化为交互式图表或一页答案。
- **核心与特点**：
  - 10 种图表类型、架构诊断、故事视频和 PR 演练。
  - Claude代码、法典、光标等的特工技能。
  - 将您想要理解、计划或分享的任何内容转变为交互式视觉效果。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 10. [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 87,013 · +724.0/天 (实测24h)
- **概述**：用于多阶段安全审计的编程 Agent技能，具有独立验证、机器可读的结果。
- **核心与特点**：
  - 一种编程 Agent技能，可将您的 Agent变成安全审核员。
  - 代理从请求中选择模式（“SKILL.md”、“选择工作流程”）。
  - 如果没有这些控制，工作流会将引导保持为“needs_validation”，而不是执行目标代码。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 11. [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 机器学习与科学智能` · `track` · ★ 1,970 · +723.0/天 (实测24h)
- **概述**：ACE Music V1 Flash：在您自己的计算机上将整首歌曲文本化，传输速度比播放速度快。
- **核心与特点**：
  - 循环 2B 语言模型、DiT 和用于 MLX、PyTorch/vLLM 和 C++ 的音频解码器。
  - Loop 是您生成 SOTA 音乐所需的一切
  - 在 WildSongBench 上，Flash 拥有所有开放权重模型中最快的第一音频和最高的总体指数：83.28，平均质量…
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；Apache-2.0 协议友好。

#### 12. [koala73/worldmonitor](https://github.com/koala73/worldmonitor)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `track` · ★ 94,138 · +624.0/天 (实测24h)
- **概述**：开源实时全球情报仪表板、REST API 和 MCP 服务器。
- **核心与特点**：
  - 实时地缘政治、冲突、航运瓶颈、市场和国家风险。
  - 实时全球情报仪表板 - 统一的人工智能驱动的新闻聚合、地缘政治监控和基础设施跟踪…
  - 本地 AI — 使用 Ollama 运行所有内容，无需 API 密钥
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 13. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `track` · ★ 19,003 · +610.0/天 (实测24h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开源权重模型
  - 免费、私有、开源：无 Token 成本，没有任何东西离开您的机器，Apache 2.0
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟。

#### 14. [hindsightai/hindsight](https://github.com/hindsightai/hindsight)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 72,557 · +557.0/天 (实测24h)
- **概述**：Hindsight™ 是一种Agent 记忆系统，旨在创建能够随着时间的推移进行学习的智能代理。
- **核心与特点**：
  - 每个记忆库(Per-Bank)的选择加入策略，根据 45 种模式扫描每个保留的机密和 PII，然后编辑匹配…
  - 为您的 Agent添加事后诸葛亮 — LLM Wrapper · 集成 · 编程 Agent · MCP
  - 支持代理反思客户有当前产品文档无法解答的问题的机会。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 15. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 271,650 · +528.0/天 (实测24h)
- **概述**：爱马仕代理\|爱马仕桌面。
- **核心与特点**：
  - 300 多个模型 — 使用 \`/model\` 选择其中任何一个
  - API 密钥 — 列入白名单的机密（Telegram、OpenRouter、OpenAI、Anthropic、ElevenLabs），仅适用于 \`--migrate-secrets\`
  - 但如果您不想为模型、网络搜索、图像生成、TTS 和云浏览器收集五个单独的 API 密钥，Nous Portal…
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Rust Needs to Decentralize](https://news.ycombinator.com/item?id=50877748)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 152 pts · Lobsters +17 pts · 共振×2 · 热度 86.2
- **概述**：我们无法阻止世界改变，但我们可以影响它如何改变。
- **核心与特点**：
  - 这篇文章是 Rust 应该对 AI 重新实现做什么？ 的第 4/4 部分。
  - 他始终抵制诱惑，选择一条清晰、安全的路线，并警告“这条路永远会陷入停滞。”
  - 分叉软件越容易，分叉社区就越困难。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；获 2 个独立平台共振背书。

#### 2. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `deep_eval` · ▲ 97 upvotes · 共振×2 · 热度 84.7 · 🏭 制造 `31`
- **概述**：机器人交互智能体(Agent)必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，Token 消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 3. [rokartur/rscode](https://github.com/rokartur/rscode)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · ★ 4,685 · HN +172 pts · 共振×2 · 热度 81.1
- **概述**：Visual Studio Code，用 Rust 重建。
- **核心与特点**：
  - 相同的外观、键盘、鼠标、设置和扩展 API，根据上游源代码逐部分检查。
  - 工作台、编辑器和服务都是 Rust；扩展在 VS Code 自己的扩展主机（Bun 上）中运行不变。
  - 专为 macOS 和 Linux 构建； Windows 正在进行中。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪；Apache-2.0 协议友好；获 2 个独立平台共振背书。

#### 4. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业视觉、多模态与语音` · `track` · ♥ 9271 likes · 聚合衍生×16 · 热度 76.0
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 5. [3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications](https://arxiv.org/abs/2612.17181)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理` · `track` · ▲ 135 upvotes · 热度 76.0
- **概述**：3D 编码统一了空间和动态内容的程序化表示、调查生成和评估方法，并概述了可编辑、可模拟和可制造 3D 的应用和开放挑战…。
- **核心与特点**：特点：标签 3D generative models, meshes, radiance fields, Gaussian splats，关联代码仓 halley-lab/awesome-3d-coding。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 6. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 396,121 · 热度 75.9
- **概述**：真正做事的人工智能。
- **核心与特点**：
  - 任何平台·龙虾之路
  - OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack…
  - 网关是会话、工具、事件和通道连接的本地控制平面。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 7. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 271,650 · 热度 73.7
- **概述**：爱马仕代理\|爱马仕桌面。
- **核心与特点**：
  - 300 多个模型 — 使用 \`/model\` 选择其中任何一个
  - API 密钥 — 列入白名单的机密（Telegram、OpenRouter、OpenAI、Anthropic、ElevenLabs），仅适用于 \`--migrate-secrets\`
  - 但如果您不想为模型、网络搜索、图像生成、TTS 和云浏览器收集五个单独的 API 密钥，Nous Portal…
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 8. [OpenAI claims a proof of Schanuel&#x27;s conjecture \[pdf\]](https://news.ycombinator.com/item?id=50869920)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 121 pts · HN +67 pts · 热度 72.9
- **概述**：该开源仓库包含由未命名的内部 OpenAI 模型生成的数学手稿和支持证明工件。
- **核心与特点**：
  - 该开源仓库已正式化约 42% 的顶线结果。
  - 从家庭描述的概述开始。
  - 使用手稿图查找单篇论文及其支持材料。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 9. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 211,913 · 热度 72.3
- **概述**：让你的AI Agent像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - 马尾辫5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 10. [Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 1354 likes · 聚合衍生×1 · 热度 72.1
- **概述**：Nanbeige4.3-3B是一个基于Nanbeige4.2-3B构建的紧凑代理模型，具有仅具有3B非嵌入参数的Looped Transformer架构。
- **核心与特点**：
  - 快速、强大的非思考模式：禁用思考（\`enable_thinking=False\`）以实现低延迟交互，仍然优于……
  - 强大的跨评测框架(Harness)泛化能力：在所有评估的评测基准框架(Harness)组合中排名第一（涵盖 CodeBuddy Code、DeepSeek…
  - 3B 跨规模性能：在所有 41 个基准测试中，性能优于每个 ≤4B 基准，涵盖编码、工具使用、专业办公室工作……
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 1 个量化衍生变体，优先验证主干权重即可。

#### 11. [Understanding and Harnessing Latent Knowledge in Large Foundation Models](https://arxiv.org/abs/2612.17246)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 90 upvotes · 热度 71.5
- **概述**：通过行为比较、探测、干预和重用测试来定义和检查大型基础模型中的潜在知识，以确定模型何时访问、使用或获取信息。
- **核心与特点**：特点：标签 large foundation models, latent knowledge, parametric knowledge, implicit knowledge，关联代码仓 muzishen/awesome-latent-knowledge。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

#### 12. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 179,618 · 热度 71.3
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 13. [Code as Pixels: Language Model Programs for Better Image Diffusion](https://arxiv.org/abs/2612.17346)
- **标签 / 分级 / 依据**：`工业视觉、多模态与语音 / 基础大模型与推理 / AI Agent 与 AI 编程工程` · `deep_eval` · ▲ 40 upvotes · 共振×2 · 热度 70.8
- **概述**：传统的计算机图形学将构建场景的布局和几何形状与将其渲染为像素分开。
- **核心与特点**：
  - 相比之下，扩散和流匹配模型主导图像生成和编辑，但在文本、布局和结构方面却遇到了困难。
  - 自然语言提示无法指定精确的字形、计数或空间坐标。
  - 在单轮文本到图像生成中，Code as Pixels 在七个基准中的六个上设置了开源技术水平，超越了 Qwen-Image…
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移；获 2 个独立平台共振背书。

#### 14. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `track` · ★ 147,990 · 热度 70.1
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent创业投资分析
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 15. [iptv-org/iptv](https://github.com/iptv-org/iptv)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 146,700 · 热度 70.1
- **概述**：来自世界各地的公开 IPTV 频道集合。
- **核心与特点**：
  - API 文档可以在 iptv-org/api 开源仓库中找到。
  - 只需将播放列表之一的链接粘贴到任何支持直播的视频播放器中，然后按_打开_。
  - 可以在 PLAYLISTS.md 文件中找到其他播放列表的链接。
- **工程评估**：属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `horizon` · ♥ 258 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos](https://arxiv.org/abs/2612.16918)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理 / 基础大模型与推理` · `horizon` · ▲ 38 upvotes · E1_research_paper
- **概述**：一个框架通过多尺度解耦动力学建模从未标记的互联网视频中学习潜在动作，将它们用作伪标签来预训练视觉语言动作模型，并适应有限的机器人数据……。
- **核心与特点**：特点：标签 vision-language-action models, VLA models, latent actions, multi-scale decoupled dynamics modeling，关联代码仓 weiyu0726/midivla。
- **工程评估**：建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证。

#### 3. [Real-Time VLAs with World Model Foresight](https://arxiv.org/abs/2612.17132)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 机器学习与科学智能` · `deep_eval` · ▲ 23 upvotes · 共振×2 · E1_research_paper · 🏭 制造 `31`
- **概述**：视觉-语言-动作（VLA）策略的高推理延迟仍然是实时机器人控制的主要障碍。
- **核心与特点**：
  - 我们提出了 WM4VLA，这是一种实时 VLA 推理框架，可以通过预测执行时观察来减轻这种不一致。
  - WM4VLA 遵循与执行一致的计划，该计划通过顺序世界模型预测和 VLA 推理来协调正在进行的机器人执行。
  - 因为预测先于 VLA 推理，所以世界模型延迟的每一毫秒都扩展了所需的预测范围，紧密耦合……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 4. [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 16,543 · E2_early_breakout
- **概述**：用 Rust 一点一点重写你的应用程序，每一步都与原始版本进行检查。
- **核心与特点**：
  - 适用于 TypeScript、JavaScript、Python、Go、Ruby、Java、C、PHP、C#、Kotlin、PowerShell 和 Swift。
  - 使用编程 Agent将您的应用程序移植到 Rust，并证明该端口的行为仍然相同。
  - CPU 和中值响应时间是 Ruby 的一半，服务器响应时间中值下降了 48%；
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

#### 5. [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 7,476 · E2_early_breakout
- **概述**：不要用 Rust 重写它。
- **核心与特点**：
  - 重写缓慢的 5%：分析您的应用程序，使用编程 Agent移植热门功能，证明它们的行为相同。
  - MCP 服务器（任何客户端）：\`claude mcp add fast-anything -- fast-anything mcp\`
  - 每 5 个呼叫都会从代理中保留下来，因此端口无法对所显示的内容进行特殊处理。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 6. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 23,422 · E2_early_breakout
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 可选的无头服务器（\`sculta-server\`）：单独的选择加入 HTTP/1.1 工作箱（，紧凑的静态二进制文件，\`
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；GPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 7. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `deep_eval` · ▲ 97 upvotes · 共振×2 · E1_research_paper · 🏭 制造 `31`
- **概述**：机器人交互智能体(Agent)必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，Token 消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 8. [google/anneal](https://github.com/google/anneal)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `horizon` · ★ 4,549 · E2_early_breakout
- **概述**：Lean 4 中 Rust 程序的形式化验证。
- **核心与特点**：
  - Anneal 是 Rust 的形式验证者。
  - 现有语义权威中的基础语义：而不是判断
  - 程序类型检查，则内存安全。\[^1\] 不安全则不然
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护；Apache-2.0 协议友好。

#### 9. [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,471 · E2_early_breakout
- **概述**：基于 vLLM 构建的性能设计生产 LLM 推理引擎和适用于 AWS Trainium 的 NKI 内核堆栈。
- **核心与特点**：
  - 基准套件和标准 — 可重复的 1 小时 AgentX \`C1–C32\` P90 方法和历史运行。
  - Trainium 设置指南 — AWS Neuron SDK 先决条件、DLAMI 环境和实例配置。
  - Amazon Ergo 服务指南 — 分词器设置、权重分片缓存、并行性标志和准确性结果。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；Apache-2.0 协议友好。

#### 10. [qianyiai/KuroCat](https://github.com/qianyiai/KuroCat)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `horizon` · ★ 3,343 · E2_early_breakout
- **概述**：KuroCat — 免费开源 3D/2D 桌面打字猫宠物和 AI 伴侣（Bongo Cat 替代品、Rust/Tauri、Win/Mac/Linux/Android）。
- **核心与特点**：
  - 首发两大官方技能： 猫猫咖啡厅（\`KCS-CAT-CAFE\`）（3D 透明吧台挂机手冲、5 款交互手画拉花、3 杯现点现喝）与 今日打字战绩（\`KCS-DAILY-STATS\`）（24h 效率曲线、下班打卡提醒与 1080×1440 专属猫咪战绩图）。
  - 100% 开源 · 纯本地零外网沙箱：全部技能源码公开、安装强制 SHA-256 校验、运行期锁定 \`connect-src &#x27;none&#x27;\` 零网络请求； 输密码自动暂停计数，绝不记录或上传任何按键内容。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效；MIT 协议友好。

#### 11. [clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 2,681 · E2_early_breakout
- **概述**：开源、人工智能原生屏幕录像机。
- **核心与特点**：
  - 录制您的屏幕并讲话； Claude Code、Codex 和 Cursor 等AI Agent 可以获取文字记录、关键时刻和屏幕截图。
  - 当您停止时 · 观众无需帐户即可观看
  - 随处记录。 macOS、Windows、Linux（X11 上的桌面应用程序、
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 12. [sol1560/Captae](https://github.com/sol1560/Captae)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `horizon` · ★ 2,429 · E2_early_breakout
- **概述**：适用于 macOS、Windows 和 Linux 的本地媒体下载器和库，带有浏览器扩展和用于 AI 助手的 MCP 服务器。
- **核心与特点**：
  - Claude Code：在终端里运行页面上那一行，形如 \`claude mcp add captae -- /Applications/Captae.app/Contents/MacOS/captae mcp --stdio\`。
  - 其他支持 MCP 的 AI 助手：MCP 命令是 \` /Contents/MacOS/captae mcp --stdio\`（Windows 是安装目录里的 \`captae.exe\`，Linux 是 \`/usr/lib/Captae/captae\`；
  - 数据在 \`~/.local/share/captae\`，下载默认存到「视频 › Captae」（XDG 的视频目录）。
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效；AGPL-3.0 传染性协议，商业集成需做好进程隔离。

#### 13. [QwinkleTee/fastsh](https://github.com/QwinkleTee/fastsh)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ★ 2,126 · E2_early_breakout
- **概述**：独立 Rust.exe 中的快速本机 Windows 10/11 命令运行程序、智能 Web 蒸馏器和 MCP 服务器。
- **核心与特点**：
  - 在 Windows 上以 Linux 速度运行 AI 编程 Agent — 在一个独立的“.exe”中。
  - 无管道的 \`fastsh run &quot;fetch &quot;\` 返回与 MCP \`run\` 相同的紧凑结构图（传递 \`--max-chars 0\` 以获得完整的降价，或者…
  - \`docs/AGENT_SETUP.md\` — 手动 MCP 配置、插入规则、\`--root\` 栅栏以及所有环境变量
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

#### 14. [EL4CTEO/rust-blender-mcp](https://github.com/EL4CTEO/rust-blender-mcp)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ★ 1,415 · E2_early_breakout
- **概述**：工具调用速度提高 30 倍。
- **核心与特点**：
  - 默认安全：Python 在受保护的策略下运行，或者使用“--exec off”根本不运行。
  - 21 种类型化工具，用于建模、材质、UV、烘焙、动画、渲染和导出，因此模型很少需要编写 Python。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；Apache-2.0 协议友好。

#### 15. [erkamyaman/safe-anything](https://github.com/erkamyaman/safe-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ★ 1,161 · E2_early_breakout
- **概述**：在别人之前找到漏洞。
- **核心与特点**：
  - 您的代码和 AI Agent 的安全审查者：110 条规则 · 9 种语言 · 15 种锁定文件格式 · MCP 服务器、Claude Code 插件和 GitHub…
  - OWASP：前 10 名、LLM 申请前 10 名、MASVS 以及
  - gitleaks (MIT) 用于展示提供商代币的形成方式。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化；MIT 协议友好。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 169 条 · 精选 Top 5）

#### 1. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **信号指标**：热度 `84.7` · 分级 `deep_eval` · +45.0/天 (实测24h)
- **概述**：机器人交互智能体(Agent)必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，Token 消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +212.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 3. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +386.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 4. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +169.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 5. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +143.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 🤖 AI Agent 与 AI 编程工程（匹配 149 条 · 精选 Top 5）

#### 1. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **信号指标**：热度 `84.7` · 分级 `deep_eval` · +45.0/天 (实测24h)
- **概述**：机器人交互智能体(Agent)必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，Token 消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 2. [zerogpu-aoti/wan2-2-fp8da-aoti-faster](https://huggingface.co/spaces/zerogpu-aoti/wan2-2-fp8da-aoti-faster)
- **信号指标**：热度 `76.0` · 分级 `track` · +6.0/天 (实测24h)
- **概述**：查看配置参考。
- **核心与特点**：
  - 运行框架 / SDK：gradio
  - 关键能力标签：gradio, mcp server
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 3. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **信号指标**：热度 `75.9` · 分级 `track` · +47.0/天 (实测24h)
- **概述**：真正做事的人工智能。
- **核心与特点**：
  - 任何平台·龙虾之路
  - OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack…
  - 网关是会话、工具、事件和通道连接的本地控制平面。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 4. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `74.0` · 分级 `track` · +70.0/天 (实测24h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化/边缘部署衍生模型，适配本地与端侧低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 5. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **信号指标**：热度 `72.3` · 分级 `track` · +1327.0/天 (实测24h)
- **概述**：让你的AI Agent像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - 马尾辫5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 👁️ 工业视觉、多模态与语音（匹配 108 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +212.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `track` · +386.0/天 (实测24h)
- **概述**：该开源仓库包含 Hugging Face Transformers 格式的训练后模型的模型权重和配置文件。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +169.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 4. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +143.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 5. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +130.0/天 (实测24h)
- **概述**：Hugging Face 热门开源权重模型，主打图生视频生成能力。
- **核心与特点**：
  - 运行框架 / SDK：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 📊 机器学习与科学智能（匹配 53 条 · 精选 Top 5）

#### 1. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **信号指标**：热度 `84.7` · 分级 `deep_eval` · +45.0/天 (实测24h)
- **概述**：机器人交互智能体(Agent)必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，Token 消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 2. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `track` · +67.0/天 (实测24h)
- **概述**：Hugging Face 热门开源权重模型，主打文本生成与指令推理能力。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 3. [Real-Time VLAs with World Model Foresight](https://arxiv.org/abs/2612.17132)
- **信号指标**：热度 `62.4` · 分级 `deep_eval` · +3.0/天 (实测24h)
- **概述**：视觉-语言-动作（VLA）策略的高推理延迟仍然是实时机器人控制的主要障碍。
- **核心与特点**：
  - 我们提出了 WM4VLA，这是一种实时 VLA 推理框架，可以通过预测执行时观察来减轻这种不一致。
  - WM4VLA 遵循与执行一致的计划，该计划通过顺序世界模型预测和 VLA 推理来协调正在进行的机器人执行。
  - 因为预测先于 VLA 推理，所以世界模型延迟的每一毫秒都扩展了所需的预测范围，紧密耦合……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 4. [google-research/timesfm](https://github.com/google-research/timesfm)
- **信号指标**：热度 `61.9` · 分级 `track` · +69 stars/24h (GH Trending)
- **概述**：TimesFM（时间序列基础模型）是 Google Research 开发的用于时间序列预测的预训练时间序列基础模型。
- **核心与特点**：
  - TIME 基准：在 50 个领域数据集中总体排名第一
  - 系列，原生支持仅过去和过去与未来的动态
  - 2.5：\`src/timesfm\`下的相关代码。
- **工程评估**：适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护。

#### 5. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `60.7` · 分级 `track` · +48.0/天 (实测24h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数 Transformer，它在 50,000 个开放权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 99 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +212.0/天 (实测24h)
- **概述**：Qwen 4 35B 的原子动态 GGUF（排除拒绝后）从 23 GB 到 60 GB。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 16 个量化衍生变体，优先验证主干权重即可。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +169.0/天 (实测24h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +143.0/天 (实测24h)
- **概述**：该开源仓库提供了 Qwen4-35B-A3B 四种大小的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - 第二层的 n-gram 嵌入（160,003,584 x 128 权重，20.5B 参数）存储在 BF16 中…
  - \`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf\` 在 Q8_0 (21.76 GB) 保存相同的表。
  - \`token_embd.weight\`（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
- **工程评估**：适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟；属第三方社区量化版本，落地前建议核验权重校验和与安全性；已聚合 15 个量化衍生变体，优先验证主干权重即可。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · +60.0/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*
  - † 表示 HLE 的纯文本子集。
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 5. [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo)
- **信号指标**：热度 `76.0` · 分级 `track` · +52.0/天 (实测24h)
- **概述**：Amazon Ergo 是用于软件工程与 Agent 工作流程的前沿开放权重模型。
- **核心与特点**：
  - 软件工程：DeepSWE 上占 74.2%，FrontierSWE v2 上占 31.5%，Terminal-Bench 4.0 上占 46.2%，FMR-Bench AI SWE 上占 65.4%，我们的内部…
  - 速度：Amazon Bedrock 上每秒输出超过 400 Token。 Turbo 模式达到 2,200 并提供有限预览，定价为…
  - 仅文本：Amazon Ergo 无法读取此版本中的图像、屏幕截图或图表。
- **工程评估**：可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考。

#### 🗄️ 数据工程、数据库与知识检索（匹配 28 条 · 精选 Top 5）

#### 1. [ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- **信号指标**：热度 `70.6` · 分级 `track` · +34.0/天 (实测24h)
- **概述**：依靠计算，结构丰富：任何页面都变成 DocLang，包含文本、表格、公式、布局和所描述的每张图片。
- **核心与特点**：
  - 最高准确度：95.8% 内容 1 – NED 从 10 个基准中汇总了超过 20,502 页，领先于所有基准
  - 快速、轻便：在一台 H100 上，使用 vLLM 和 MTP 推测解码时大约每秒 10 页，不使用 vLLM 和 MTP 推测解码时大约每秒 7 页。
  - 手写：阅读手写笔记和表格的效果比 Granite-Docling 258M 好得多，但印刷文本仍然更准确。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 2. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `65.5` · 分级 `track` · +46.0/天 (实测24h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 的页面渲染来查找表格，
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

#### 3. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +31.0/天 (实测24h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日
- **工程评估**：适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索。

#### 4. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.3` · 分级 `track` · +1139.0/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [Can Coding Agents Build Search Engines?](https://arxiv.org/abs/2612.16984)
- **信号指标**：热度 `55.9` · 分级 `horizon` · +2.0/天 (实测24h)
- **概述**：47 个实际任务的基准评估了编程 Agent 在构建和优化搜索引擎方面的表现，揭示了任务适应、质量延迟权衡、验证反馈使用和泛化方面的局限性……。
- **核心与特点**：特点：标签 coding agents, LLMs, open-weight LLMs, coding-agent harnesses，关联代码仓 vectorspacelab/search-engine-bench。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 118 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.3` · 分级 `track` · +1901.0/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅运行一组机器人（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 您的 Agent IDE 内的机器人。
  - 使用情况和帐户：查看您已使用的代理限制数量以及重置时间，并无需注销即可切换帐户。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 2. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **信号指标**：热度 `70.1` · 分级 `track` · +141.7/天 (实测72h)
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent创业投资分析
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 3. [openai/codex](https://github.com/openai/codex)
- **信号指标**：热度 `69.7` · 分级 `track` · +155 stars/24h (GH Trending)
- **概述**：在您的终端中运行的轻量级编程 Agent。
- **核心与特点**：
  - 如果您希望在代码编辑器（VS Code、Cursor、Windsurf）中使用 Codex，请在 IDE 中安装。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 4. [rustdesk/rustdesk](https://github.com/rustdesk/rustdesk)
- **信号指标**：热度 `69.6` · 分级 `track` · +226.0/天 (实测24h)
- **概述**：一款专为自托管而设计的开源远程桌面应用程序，作为 TeamViewer 的替代品。
- **核心与特点**：
  - 我们需要您的帮助将此README、RustDesk UI 和 RustDesk 文档翻译成您的母语
  - Windows：vcpkg 安装 libvpx:x64-windows-static libyuv:x64-windows-static opus:x64-windows-static aom:x64-windows-static
  - 准备您的 Rust 开发环境和 C++ 构建环境
- **工程评估**：聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效。

#### 5. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `68.0` · 分级 `track` · +2731 stars/24h (GH Trending)
- **概述**：开源AI视频编辑器。
- **核心与特点**：
  - 编辑您自己的素材，或者使用 Claude Code、Codex 或免费的 Studio 应用程序创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 36 条 · 精选 Top 5）

#### 1. [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172)
- **信号指标**：制造相关 `31` · 热度 `84.7` · 分级 `deep_eval` · +45.0/天 (实测24h)
- **概述**：机器人交互智能体(Agent)必须协调两个看似相互竞争的目标：实时执行和开放世界泛化。
- **核心与特点**：
  - 在五个模拟基准测试中，PyRUA-Coder 的性能优于同等大小的推理代理，Token 消耗降低了 18-45 倍，并实现了…
  - 在两个未见的基准测试中，RCR 比仅代码生成进一步提高了零样本任务成功率 6.6 和 12.1 个百分点。
  - 在 RoboTwin 2.0 上，涉及一个看不见的机器人和物理引擎，PyRUA-Coder 取得了 57.1% 的成功率，是最强评估者的 3.8 倍……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 2. [Real-Time VLAs with World Model Foresight](https://arxiv.org/abs/2612.17132)
- **信号指标**：制造相关 `31` · 热度 `62.4` · 分级 `deep_eval` · +3.0/天 (实测24h)
- **概述**：视觉-语言-动作（VLA）策略的高推理延迟仍然是实时机器人控制的主要障碍。
- **核心与特点**：
  - 我们提出了 WM4VLA，这是一种实时 VLA 推理框架，可以通过预测执行时观察来减轻这种不一致。
  - WM4VLA 遵循与执行一致的计划，该计划通过顺序世界模型预测和 VLA 推理来协调正在进行的机器人执行。
  - 因为预测先于 VLA 推理，所以世界模型延迟的每一毫秒都扩展了所需的预测范围，紧密耦合……
- **工程评估**：具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估；获 2 个独立平台共振背书。

#### 3. [MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos](https://arxiv.org/abs/2612.16918)
- **信号指标**：制造相关 `15` · 热度 `58.1` · 分级 `horizon` · +2.0/天 (实测24h)
- **概述**：一个框架通过多尺度解耦动力学建模从未标记的互联网视频中学习潜在动作，将它们用作伪标签来预训练视觉语言动作模型，并适应有限的机器人数据……。
- **核心与特点**：特点：标签 vision-language-action models, VLA models, latent actions, multi-scale decoupled dynamics modeling，关联代码仓 weiyu0726/midivla。
- **工程评估**：建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证。

#### 4. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **信号指标**：制造相关 `8` · 热度 `55.6` · 分级 `horizon` · +53.0/天 (实测24h)
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧
- **工程评估**：可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化。

#### 5. [Steer-S1: Scaling World-Action Models via Steerability Pretraining](https://arxiv.org/abs/2612.15277)
- **信号指标**：热度 `33.0` · 分级 `horizon` · +2.0/天 (实测24h)
- **概述**：机器人操作既需要任务级推理，又需要精确、高效的动作执行。
- **核心与特点**：
  - Steer-S1 将这种指导转化为精确的行动，同时保留学习行动先验的效率。
  - 随着预训练数据规模的扩大，我们的方法的下游成功率提高了 55 个百分点，而标准 WAM 预训练的成功率提高了 11 个百分点。
  - 在模拟中，Steer-S1 在 RoboTwin 2.0 上取得了 80.1% 的总体成功率（通过 VLM 指导在随机场景中+13.8 分），并领先于…
- **工程评估**：聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 59 | 12991 | 59 papers (5 cats) |
| `devto` | `devto` | `ok` | 32 | 3521 | 32 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 50 | 9864 | 50 rising repos |
| `github_trending` | `github` | `ok` | 117 | 13930 | 117 repos across 10 pages |
| `hackernews` | `hackernews` | `ok` | 49 | 22740 | 49 HN stories |
| `huggingface_models` | `huggingface` | `ok` | 80 | 953 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1276 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 875 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 21 | 968 | 21 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 235 | 9159 | 235 items across 26 feeds |
| `v2ex_hot` | `v2ex` | `ok` | 3 | 829 | 3 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
