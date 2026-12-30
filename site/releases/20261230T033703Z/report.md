# TechPulse Radar 技术情报日报 (2026-12-30)

- **Run ID**: `20261230T033703Z`
- **基准时间 (UTC)**: `2026-12-30T03:37:03.586550+00:00`
- **发布状态**: `正常` — 核心源可用 7/7，公开实体 1045 条
- **有效公开信号**: 1045 条（制造/物理AI ≥30 分: 32 条）
- **内容与中文增强**: 状态 `未启用` · 深度正文提取 203 条 · LLM增强 0 条 · 中文翻译 959 条（零费用直译模式）

## 高管总览 (Executive Brief)

**2026-12-30 · 共收录 1045 条技术动态（跨源讨论 14 条）**

- 全网热议：Qwen4（跨 3 平台共 9 条） — 代表：unslothai/unsloth
- 增长领跑：stablyai/orca（+2952.9/天 (实测23h)） — Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude C…
- 全网焦点：告诉HN：圣诞快乐（热度 98.0） — 虚拟 UM66T -- 旋律 ROM 转储（重建） 资料来源：Ken Shirri…
- 前沿突破：LLaDA3.0-Live：实时全双工听、说和委派 — 我们推出 LLaDA3.0-Live，这是一个开源全双工语音到语音模型，集成了流式音频…
- 最新动态：GFlow v1.6.0 发布：Go 生态、轻量级、极易扩展、国产数据库开箱即用的中国式审批工作流平台（发布 12-30 02:40 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 32 项，重点关注：opensetlabs/openset-llm、TARSBOT 如何将具身智能从演示转移到工厂车间、kofij91/unity-industrial-collec…。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [GFlow v1.6.0 发布：Go 生态、轻量级、极易扩展、国产数据库开箱即用的中国式审批工作流平台](https://oschina.net/news/504643)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 30 · 发布 12-30 02:40 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 2. [v8.4.266 - Ultralytics 8.4.266：使用 ReID 进行跟踪，无需第二个模型 (#28007)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.266)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `早期观察` · 频道匹配 60 · 发布 12-30 02:03 UTC
- **概述**：Ultralytics 8.4.266 通过删除单独的 ReID 模型来简化跟踪，同时在整个包中添加对多流跟踪和可靠性的改进。
- **核心与特点**：
  - 无需第二个 ReID 模型即可进行跟踪：BoT-SORT、Deep OC-SORT 和 TrackTrack 现在使用兼容的…
  - 单独模型：删除设置和自动 ReID 模型下载；旧的配置仍然加载，但它们的 model: 值被忽略。
  - 使用导出的模型或 nms=False，这些跟踪器会退回到仅运动跟踪并记录警告。
- **工程评估**：附带开源代码仓。

#### 3. [Jarvis](https://simonwillison.net/2026/Dec/30/jarvis)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 53 · 发布 12-30 01:28 UTC
- **概述**：在我的 Mac 上使用 OpenAI 的 Skydive 语音控制 Bambu Studio，大声描述一个简单的 3D 对象，然后对其进行建模并发送到打印机，这是最托尼·斯塔克·贾维斯 (Tony Stark Jarvis) 的风格……。
- **核心与特点**：
  - 标签：生成式人工智能、openai、3D 打印、人工智能、LLMS。

#### 4. [引用阿莫斯·温格的话](https://simonwillison.net/2026/Dec/30/amos-wenger)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `早期观察` · 频道匹配 38 · 发布 12-30 01:19 UTC
- **概述**：我确实喜欢手工编写代码，就像我二十多岁时喜欢争论从零开始的索引相对于从一开始的索引的优点一样。
- **核心与特点**：
  - 您的里程可能会有所不同：无论您年龄多大，您都有权拥有自己根深蒂固的信念。
  - 对我来说，感觉就像我已经升级到了一个新的代理水平。
  - 我从来不想成为一名软件工程师或手工编码员。

#### 5. [ChatGPT 不是你的朋友](https://news.ycombinator.com/item?id=51112813)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 103 pts · 发布 12-30 01:09 UTC
- **概述**：ChatGPT 不是你的朋友。
- **核心与特点**：
  - 热评：“不要将计算机拟人化。他们不喜欢它。” （抱歉。）更严重的是，与机器（不仅是计算机）的情感联系是一个众所周知的现象，请参阅……
  - 热评：我们的孩子 12 岁，非常社交焦虑。他们从未真正使用过人工智能，但最近想用它来获得一些灵感，了解如何……
  - 热评：虽然我当然同意大语言模型(LLM)不是人类，但我不确定其他人是否也同意这一点。狗不是人，但人与人之间的关系却可以非常亲密，甚至到了……

#### 6. [请教一下大家，使用 AI 开发时，是怎么使用会话的，每个新功能一个新会话，还是一个会话用到底](https://v2ex.com/t/1268645)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · V2EX 30 回复 · 发布 12-30 01:05 UTC
- **概述**：我使用反重力开发，习惯一个新功能开一个新会话，但是每开一个新会话都会重新读取当前项目的架构，现在的做法是有联系的功能还是在老会话中继续，几乎不怎么开新会话了。
- **核心与特点**：
  - 涉及方向：programmer

#### 7. [人工智能加快了晶圆厂调查速度，但工程师仍在确定根本原因](https://spectrum.ieee.org/spotlight-ai-semiconductor-fab-investigations)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `持续跟踪` · 官方前沿发布 · 发布 12-29 23:09 UTC · 🏭 制造 `38`
- **概述**：This article is brought to you by Spotfire.
- **核心与特点**：
  - 调查进行的时间越长，良品率偏差的根本原因分析 (RCA) 成本就越高。
  - 晶圆厂通常会快速检测到异常并控制可疑批次或工具，但控制并不是诊断。
  - 虽然原因尚未得到证实，但遏制范围依然广泛，更多晶圆面临风险，可疑设备处于闲置状态，恢复也被推迟。

#### 8. [FogTsuchikage/Lossless-Scaling-Desktop](https://github.com/FogTsuchikage/Lossless-Scaling-Desktop)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 1,108 · 发布 12-29 21:05 UTC
- **概述**：无损缩放是一款多功能应用程序，可在不损失质量的情况下调整图像和视频的大小，支持多种格式和算法，同时确保任何情况下的清晰度…。
- **核心与特点**：
  - 不需要录音。
  - 新下载的文件可能会再次触发 Windows 中的未签名文件警告。
  - 在您提取存档并运行安装程序后，它仍然会启动。

#### 9. [对Claude的信任正在削弱](https://news.ycombinator.com/item?id=51109718)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 90 pts · 发布 12-29 20:46 UTC
- **概述**：副驾驶金钱：你的金钱终于有了副驾驶。
- **核心与特点**：
  - 制定 2027 年计划。
  - 我打算把我的实验室搬离Claude。
  - 人类从像我们这样的实验室生产的公开共享的生物数据和工具中受益，同时越来越多地限制我们的研究和……

#### 10. [Opus 5.6 拒绝写 Umber Finch](https://news.ycombinator.com/item?id=51109563)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 84 pts · 发布 12-29 20:34 UTC
- **概述**：Opus 5.6 拒绝写 Umber Finch。
- **核心与特点**：
  - 热评：无论如何，最新的 DeepSeek (V4.1-Flash-1214) 在给出书面提示时也会拒绝。
  - 热评：尽管我现在很喜欢在人择上扣篮，但我认为这不会给谈话带来任何新内容。
  - 热评：如果你把它改写为一个无辜的功能，Opus 完全可以接受这个功能。省略“混淆”、“隐蔽”等词语，它们暗示着恶意。

#### 11. [ConfusedTCP：默认配置下的 Linux 远程内核内存损坏](https://news.ycombinator.com/item?id=51109304)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · HN 172 pts · Lobsters +13 pts · 共振×2 · 发布 12-29 20:17 UTC
- **概述**：我写这封信是为了通知您有关 CVE-2026-157840“ConfusedTCP”的信息，这是 Linux IP/TCP 堆栈中的一个缺陷，允许未经身份验证的远程攻击者触发对某个值的越界读取，该值是…。
- **核心与特点**：
  - 同时支持 IPv4 和 IPv6 的服务器容易受到攻击。
  - 该缺陷可以通过三种不同的方式远程访问，一种在任何配置上，一种在默认配置上，另一种在特殊配置上。
  - 它们都不需要竞争条件，但前两个需要攻击者猜测一个值，他们可以远程完成此操作。
- **工程评估**：跨 2 个平台讨论。

#### 12. [一个 26 年的 glibc bug 让你无需密码即可获得 root 权限](https://news.ycombinator.com/item?id=51109070)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN 826 pts · Lobsters +19 pts · 共振×2 · 发布 12-29 20:01 UTC
- **概述**：大多数 Linux 系统上的任何用户都可以选择 su 用于错误的字符集。
- **核心与特点**：
  - 它导致 root (CVE-2026-136270)。
  - 热评：我每次都会这么说：字符串操作是邪恶的\[1\]。这里有很多不必要的字符串操作：1.
  - 热评：我已经使用 Linux 和开源数十年了，甚至很难理解我们面临着多大的变化。
- **工程评估**：跨 2 个平台讨论。

#### 13. [Claude删除了该作品。 Anthropic 申请了专利。你拿着袋子](https://news.ycombinator.com/item?id=51108219)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 85 pts · 发布 12-29 19:02 UTC
- **概述**：Claude删除了该作品。 Anthropic 申请了专利。你拿着袋子。
- **核心与特点**：
  - 热评：此时，错误删除列表让我觉得这是用户错误。 LLM 代理删除或覆盖他们不应该删除或覆盖的文件不仅仅是Claude的问题……
  - 热评：“当一家真正的超级人工智能公司可以自己做所有事情时，为什么要把它的使用权出售给任何人呢？”好吧，有数万亿美元的估值需要保护，我们……
  - 热评：我认为任何有理智的人都不会向人工智能发送秘密内容。尽管如果你在计算机上运行人工智能，你相信它不会读取你的所有…

#### 14. [Ask HN：人工智能的最终游戏是什么？](https://news.ycombinator.com/item?id=51108165)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 61 pts · 发布 12-29 18:59 UTC
- **概述**：似乎随着人工智能模型变得越来越好，它们可以在不需要人工干预的情况下完成越来越多的工作。
- **核心与特点**：
  - 热评：人工智能很有可能是普通技术：也就是说，人工智能实际上很可能会像蒸汽机、互联网或其他……
  - 热评：当前轨迹下最糟糕的结局是一场 WALL-E 式的噩梦，其中模型在几乎任何思维任务上都比任何人类都要好，而人类……
  - 热评：人工智能只是人类进化的一个自然点。到 2028 年 12 月，我们将达到奇点，基本上所有工作都将能够实现自动化……

#### 15. [发现系外行星 β Pictoris b 的极光射电发射](https://news.ycombinator.com/item?id=51108037)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 66 pts · 发布 12-29 18:48 UTC
- **概述**：行星磁场塑造大气逃逸，调节与恒星风的相互作用，并编码有关行星内部的信息，但尚未对太阳系以外的行星进行直接测量。
- **核心与特点**：
  - 直接可观察到的特征是由电子回旋加速器脉塞不稳定性产生的极光无线电发射，其最高发射频率是…
  - 在这里，我们报告了首次使用 MeerKAT 直接探测到来自系外行星（巨行星 β Pictoris b）的极光无线电发射……
  - 我们检测频率为 0.85 至 3.5 GHz 的快速、重复和高度圆极化的突发以及持续发射。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 223,539 · +2952.9/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

#### 2. [cursor/plugins](https://github.com/cursor/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 30,761 · +2388.2/天 (实测23h)
- **概述**：Cursor 插件规范和官方插件。
- **核心与特点**：
  - 它不会编辑或删除任何内容，也不会触及任何其他插件、工作流程或文件。
  - 该插件没有技能、规则、钩子、命令或代理，每个 MCP 服务器都是固定的 https:// URL 而不是本地命令。
  - 新文件夹仅包含 .cursor-plugin/plugin.json、mcp.json、README.md、CHANGELOG.md、LICENSE 和 asset/ 中的图像。

#### 3. [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音` · `重点评估` · ♥ 2052 likes · +909.7/天 (实测23h)
- **概述**：tinyasr 是一个轻量级语音识别库和量化 INT4 模型（带有相应的 float32 检查点）的集合，带来有竞争力的多语言 ASR…。
- **核心与特点**：
  - 快速设备端推理：Samsung Galaxy Z Fold7 上约为 39× 实时，Apple Silicon（M5 Pro，4 线程）上约为 120× 实时…
  - GitHub 开源仓库（Rust / C API / WebAssembly）
  - 完整基准

#### 4. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 13,383 · +2230.5/天 (实测23h)
- **概述**：将请求转化为 2D 游戏艺术的 Agent 技能。
- **核心与特点**：
  - 角色、动作、地图，现在您可以在浏览器中玩整个游戏。
  - 您可以获得适用于您的引擎的文件：带有计时的 PNG 帧和表格、Aseprite、Godot 4、WebM 和 MP4（适用于网络）、Tiled 和 LDtk（适用于地图）、一…
  - 你说你想要什么。特工询问缺少的东西并计划尺寸、视图和动作。

#### 5. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 43,933 · +1819.3/天 (实测23h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 可多选批量结束或调整优先级与 CPU 核心，支持进程检查（句柄、模块、线程），并在名称旁标出 32 位、未签名、未响应与疑似资源泄漏的程序。
  - 外观与语言 Mica 材质跟随系统强调色与深浅主题 · 内置 15 种界面语言，支持从文件加载 语言插件

#### 6. [zhinea/tinydroid](https://github.com/zhinea/tinydroid)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 2,502 · +1744.6/天 (实测23h)
- **概述**：50 MB RAM 中的完整 Android 模拟器。
- **核心与特点**：
  - 在 Windows、Linux 和浏览器中在一个进程中运行 Android 11 应用程序，无需虚拟机。
  - Tinydroid 不隶属于任何代币、硬币或加密社区。
  - 一个过程。 AOSP 11 的框架在自己的虚拟机上运行，用于带有 JIT 的 DEX 代码，位于应用程序旁边。

#### 7. [删除 Claude 的欺诈预防测试](https://news.ycombinator.com/item?id=51097445)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 1089 pts · +974.9/天 (实测23h)
- **概述**：我们更新了 Claude Desktop，删除了最近对不到 10% 的 Free、Pro、Max 和 Ultra 账户进行的欺诈预防测试。
- **核心与特点**：
  - 我们没有对团队或企业账户运行此测试。
  - 热评：因此，他们不一定会告诉我们他们收集的全部内容。他们告诉我们一些它“包含”的事情。是全部吗？谁知道？
  - 热评：没有道歉。不承认有不当行为。这次删除之所以采取行动，只是因为它们被发现了（请参阅原始推文的其他讨论……

#### 8. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 130,481 · +1594.3/天 (实测23h)
- **概述**：让您的 AI Agent 有一双能够看到整个互联网的眼睛。
- **核心与特点**：
  - 阅读和搜索 Twitter、Reddit、YouTube、GitHub、Bilibili、小红书 — 一个 CLI，零 API 费用。
  - 让你的 AI 读懂小红书、B站、YouTube、Reddit —— 不只是搜个标题
  - 本机 / 开源个人 Agent 与编程 Agent（开源版和云端版都支持）：Claude Code、Codex、Cursor、OpenClaw、WorkBuddy，以及任何支持 MCP 或执行本地命令的 Agent。

#### 9. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 361,051 · +1492.2/天 (实测23h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 10. [HeyPuter/everything](https://github.com/HeyPuter/everything)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 17,770 · +1477.0/天 (实测49h)
- **概述**：我们正在从头开始重建和开源世界软件。
- **核心与特点**：
  - 重建并开源。
  - 从 Office 到 Slack，从 Photoshop 到 AutoCAD，我们正在重新创建所有专有软件的免费开源替代品。
  - 这是一个单一开源仓库，包含该项目下开发的所有应用程序和工具。

#### 11. [fursonek/smooth](https://github.com/fursonek/smooth)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 12,208 · +1362.9/天 (实测23h)
- **概述**：用于 Windows 11 的栏、主面板、开始和窗口切换器，用 Rust 编写。
- **核心与特点**：
  - Windows 11 的外壳：一个由玻璃岛组成的浮动条，以及一颗可以长成您需要的任何东西的药丸。
  - 有一种平静的风格，没有反弹
  - 待办事项列表、通知、日历。 “明天下午 3 点看牙医”足以添加一个事件。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 12. [thisnick/agent-wechat](https://github.com/thisnick/agent-wechat)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `持续跟踪` · ★ 5,315 · +1344.0/天 (实测23h)
- **概述**：用于桌面、CLI、API 和 AI Agent 的开源微信客户端替代方案 (OpenClaw) · 开源微信客户端。
- **核心与特点**：
  - 直接在 Node.js/WebAssembly 或您自己的本机应用程序中使用纯 Rust、兼容 wasm32 的微信协议箱，无需运行守护进程。
  - 对您的微信账户的完整 API 和 CLI 访问。
  - 选择将此设备用作本地集线器，或连接到另一个集线器。

#### 13. [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ★ 84,917 · +1295.6/天 (实测23h)
- **概述**：dsh-go — DeepSeek Harness Claude Code Codex Antigravity等 Agent 装进口袋：手机本机运行。
- **核心与特点**：
  - 也能遥控你的电脑。

#### 14. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 117,313 · +1285.2/天 (实测73h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售Token。它会驱动您已登录的代理。

#### 15. [NarYuki/Droidmony](https://github.com/NarYuki/Droidmony)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 1,699 · +1230.4/天 (实测23h)
- **概述**：HarmonyOS作为arm64 Android手机上的普通应用程序：无需VM，无需root。
- **核心与特点**：
  - GPU 图形。界面、玻璃效果和 WebGL 也是由手机的 GPU 在 120 Hz 屏幕上绘制。
  - 其他型号。仅尝试了Pura 70 Pro+和MateBook Pro的固件。
  - Adreno 和 Mali 以外的 GPU。配备 Xclipse 或 PowerVR 的手机尚无法运行 HarmonyOS，G57、G68、G77 等较旧的 Mali GPU 也无法运行。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [告诉HN：圣诞快乐](https://news.ycombinator.com/item?id=51039205)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 1648 pts · 热度 98.0
- **概述**：虚拟 UM66T -- 旋律 ROM 转储（重建） 资料来源：Ken Shirriff，“对播放圣诞曲调的 1980 年代微型芯片进行逆向工程” 字 = 6 位：4 位音高代码 + 2 位…。
- **核心与特点**：
  - 热评：我没想到我的旋律芯片会成为 HN 上的一个整体。不管怎样，大家圣诞快乐，节日快乐！
  - 热评：*, _/^_ * /.-.\\ * * /&amp;\\ *,@.*;@, /_o.I %_\\ * * (&#x27;--:o(_@; /;--.,__ &#x27;) *;@o % O,*&#x27;&amp;\\ * (&#x27;--)_@;o %&#x27;\\ * /;--._&#x27;&#x27;--._O&#x27;@; /&amp;*,~o;-.,_ &quot;&quot;) *…
  - 热评：* / \\ /o.o\\ /_x_x_\\ /o..o..o\\ /_x_x_x_x_\\ /o..o..o..o.\\ /_____________\\ \| \| \|_\|圣诞快乐黑客新闻 while(alive) { be_kind;保持黑客攻击； }

#### 2. [Tell HN：OpenAI 也在削弱他们的模型，即使有了 Daybreak](https://news.ycombinator.com/item?id=51027707)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 578 pts · 热度 97.6
- **概述**：今天我一直在做一个有趣的、以圣诞节为主题的迷你CTF：另外，我有Daybreak Blue的访问权限，我想我应该测试一下人择化的enshittification是否具有传染性。
- **核心与特点**：
  - 热评：你好！我在 OpenAI 从事网络安全工作，我们最近对保障措施进行了一些更改，特别是在密码学方面，其中一些保障措施仍然适用……
  - 热评：我在使用 6.3-Astra 时遇到了强烈拒绝，并出现以下提示：客户报告间歇性崩溃（可能需要几个小时才能重现）在此…
  - 热评：记得 SETI@home、Folding@home 等。是时候带上 AI@home 并训练一个 mofo 模型供大家使用。

#### 3. [ConfusedTCP：默认配置下的 Linux 远程内核内存损坏](https://news.ycombinator.com/item?id=51109304)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · HN 172 pts · Lobsters +13 pts · 共振×2 · 热度 92.4
- **概述**：我写这封信是为了通知您有关 CVE-2026-157840“ConfusedTCP”的信息，这是 Linux IP/TCP 堆栈中的一个缺陷，允许未经身份验证的远程攻击者触发对某个值的越界读取，该值是…。
- **核心与特点**：
  - 同时支持 IPv4 和 IPv6 的服务器容易受到攻击。
  - 该缺陷可以通过三种不同的方式远程访问，一种在任何配置上，一种在默认配置上，另一种在特殊配置上。
  - 它们都不需要竞争条件，但前两个需要攻击者猜测一个值，他们可以远程完成此操作。
- **工程评估**：跨 2 个平台讨论。

#### 4. [一个 26 年的 glibc bug 让你无需密码即可获得 root 权限](https://news.ycombinator.com/item?id=51109070)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN 826 pts · Lobsters +19 pts · 共振×2 · 热度 87.0
- **概述**：大多数 Linux 系统上的任何用户都可以选择 su 用于错误的字符集。
- **核心与特点**：
  - 它导致 root (CVE-2026-136270)。
  - 热评：我每次都会这么说：字符串操作是邪恶的\[1\]。这里有很多不必要的字符串操作：1.
  - 热评：我已经使用 Linux 和开源数十年了，甚至很难理解我们面临着多大的变化。
- **工程评估**：跨 2 个平台讨论。

#### 5. [constantterm/gln](https://github.com/constantterm/gln)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 1,567 · HN +302 pts · 共振×2 · 热度 86.8
- **概述**：数域上 \\mathrm{GL}_n 的朗兰兹互易、Ramanujan、Selberg 等、$\\lambda = 1/4$ Maass 形式的代数、大黎曼、黎曼和自同构…。
- **核心与特点**：
  - 也有不拘一格的乐趣：尖头形成盖子，并发挥阿贝尔互惠的作用。
- **工程评估**：跨 2 个平台讨论。

#### 6. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `重点评估` · ★ 85,774 · 热度 86.4
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 7. [sand-ai/MAGI-2](https://huggingface.co/sand-ai/MAGI-2)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理` · `重点评估` · ♥ 526 likes · 聚合衍生×1 · 热度 84.7
- **概述**：MAGI-2 是一个音视频生成模型，具有 482B 个参数，其中每个 Token约有 27B 个活跃参数。
- **核心与特点**：
  - 一次传递视频及其声音：来自文本提示 (T2V)、来自提示加第一帧图像 (I2V)，或
  - 根据提示加上参考图像、视频和音频 (R2V)。
  - 变压器;推理代码位于 SandAI-org/MAGI-2。
- **工程评估**：已聚合 1 个同源量化变体。

#### 8. [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音` · `重点评估` · ♥ 2052 likes · 热度 84.0
- **概述**：tinyasr 是一个轻量级语音识别库和量化 INT4 模型（带有相应的 float32 检查点）的集合，带来有竞争力的多语言 ASR…。
- **核心与特点**：
  - 快速设备端推理：Samsung Galaxy Z Fold7 上约为 39× 实时，Apple Silicon（M5 Pro，4 线程）上约为 120× 实时…
  - GitHub 开源仓库（Rust / C API / WebAssembly）
  - 完整基准

#### 9. [inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 342 likes · 热度 83.9
- **概述**：推进高效代理智能的能力-安全前沿。
- **核心与特点**：
  - 温度=1.0，top_p=0.95，top_k=20
  - 技术报告（PDF）
  - 在 VisBrowse 上，这两个模型提高了 5.4 和 8.3 个百分点，同时生成的代币分别减少了 61.7% 和 81.4%。

#### 10. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 41,979 · community +10 pts · 共振×2 · 热度 83.7
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 在使用 12 个 AI 模型对早期版本进行的测试中，Sculta 脚本在 3 次尝试内通过了 95.5% 的任务，而 Blender 的 Python 则为 79.1%……
  - 连接 AI Agent，包括无需访问互联网的沙箱
- **工程评估**：跨 2 个平台讨论。

#### 11. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 2422 likes · 聚合衍生×7 · 热度 83.4
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 7 个同源量化变体。

#### 12. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 12325 likes · 聚合衍生×3 · 热度 83.3
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 3 个同源量化变体。

#### 13. [LoyalAI/Loyal-Puli-1.5-30B](https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 230 likes · 热度 83.3
- **概述**：by Loyal AI · 模型概述。
- **核心与特点**：
  - 接近工具使用的完整模型：在我们的两个工具调用测试中，它保持了 99% 和 95% 的分数，在
  - max-tokens 限制回复。如果没有它，回复可以使用 131,072 Token上下文的其余部分。
  - τ²-bench v0.2.0：278 个航空公司、零售和电信任务，每个任务进行一次分级尝试。 Puli 1.5解决了229个，完整

#### 14. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 3182 likes · 聚合衍生×2 · 热度 83.2
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 2 个同源量化变体。

#### 15. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 5571 likes · 聚合衍生×4 · 热度 83.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [LLaDA3.0-Live：实时全双工听、说和委派](https://arxiv.org/abs/2612.44721)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · ▲ 66 upvotes · E1_research_paper
- **概述**：我们推出 LLaDA3.0-Live，这是一个开源全双工语音到语音模型，集成了流式音频编码器、7.9B 专家混合语言骨干 Thinker（1.3B 活动）和富有表现力的流式音频…。
- **核心与特点**：
  - 它专为实时交互而设计，沿着统一的因果时间线调整感知、生成和委托，以处理暂停……
  - 对于搜索和计算机使用代理等高级委托，它将对话与后台执行和信息集成分离。
  - 为了减少延迟，Thinker 在共享主干网络中联合优化自回归和块扩散目标，以进行自推测解码……
- **工程评估**：附带开源代码仓。

#### 2. [KrisWuli006/k-graph-saas](https://github.com/KrisWuli006/k-graph-saas)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `远期风向` · ★ 1,943 · E2_early_breakout
- **概述**：GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系。
- **核心与特点**：
  - 支持 RAG 问答、知识图谱可视化、跨文档溯源和 Docker 私有化部署。
  - 图谱深度洞察与双层检索（/api/graph/insights、/api/graph/dual-retrieve、/api/knowledge/research/{kb_id}/evolution）：确定性标签传播社区划分、PageRank 枢纽与跨社区桥梁实体、0–100…
  - DeepSeek Harness 原生融合插件（packages/dsh-plugin）：提供 @k-graph-saas/dsh-plugin（13 个 Host 工具 + /api/kgraph BFF 代理 + Web/Desktop 左侧主面板与右侧会话停靠面板），支持直接将…

#### 3. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 47,125 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 4. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 视觉、多模态与语音` · `远期风向` · ★ 7,117 · E2_early_breakout
- **概述**：适用于 Linux、macOS 和 Windows 的 OpenAI Skydive (&lt;= 25 MiB) 的本机 Rust 替代品。 &lt;6 ms 捕获、编码剂 MCP、即时接管、任意模型。
- **核心与特点**：
  - 通过 MCP 为您的编程 Agent 提供桌面工具：deskdive connect claude-code（还有 codex、opencode、cursor、antigravity、github-copilot；6…
  - 原生 Rust 速度，零电子膨胀。一个小于 25 MiB 的剥离二进制文件可直接与 Linux、macOS 和 Windows API 对话
  - Windows：发布版本通过 GitHub Actions 发布，同时生产签名完成设置；根据 SHA256SUMS 验证校验和

#### 5. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 2,078 · E2_early_breakout
- **概述**：用于 AI Agent 的开源内存和上下文系统：文件输入，上下文输出。
- **核心与特点**：
  - 版本化文件、可搜索知识和长期记忆，被编译成每个任务一个引用的、标记预算的上下文包。
  - One Space 由 Claude Code、Codex、Cursor 和任何 MCP 客户端共享。
  - 一次调用会返回一项任务在其令牌预算内所需的引用段落和记忆：在 1,540 个 LoCoMo 问题上，输入 Token比…少 82%

#### 6. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ★ 1,971 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 7. [GWM-Elysium-v1：面向实时全流交互的代理驱动世界模型](https://arxiv.org/abs/2612.45408)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `远期风向` · ▲ 8 upvotes · E1_research_paper · 🏭 制造 `38`
- **概述**：实时交互式世界建模需要推理世界如何演变，并用丰富的视听细节呈现这些变化，同时保持交互之间的一致性。
- **核心与特点**：
  - 为了应对这一挑战，我们推出了 GWM-Elysium-v1，这是一种代理驱动的实时全流式交互世界模型，它统一了基于代理的…
  - 为了使这种功能适用于实时交互，我们将双向基本模型转换为几步、可控因果模型……
  - 此外，为了确保连贯且响应迅速的交互，我们引入了带有预切换帧上下文的分段对齐评分，从而减少了…
- **工程评估**：附带开源代码仓。

#### 8. [MassLab-SII/WorldAAKit](https://github.com/MassLab-SII/WorldAAKit)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · ★ 989 · E2_early_breakout · 🏭 制造 `38`
- **概述**：WorldAA 针对世界模型的统一评估工具包，涵盖视觉理解、视频生成、交互式世界响应和机器人控制。
- **核心与特点**：
  - WorldAAKit 是实现 WorldAA（世界人工分析）的开源评估工具包 - 一个表征世界的统一框架…
  - 闭环评估通过基准测试的推出来驱动模拟器。
  - 如果模型实现了至少一个被基准测试接受的协议，则可以评估该组合。

#### 9. [PodeRUA：指向和编码将小型 VLM 转变为机器人交互智能体(Agent)](https://arxiv.org/abs/2612.45377)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音 / 工业制造、产线互联与物理 AI` · `远期风向` · ▲ 1 upvotes · E1_research_paper · 🏭 制造 `61`
- **概述**：要使机器人能够执行长程(Long-Horizon)操作，需要将高级视觉语言推理与低级控制相结合。
- **核心与特点**：
  - 其 2B VLM（PodeRUA-2B）无需外部探测器或前沿模型即可运行。
  - 代码进一步加速推理：更小的词汇量、8 位量化和基于代码模板的推测解码减少了每回合……
  - 在双手 RoboDojo 上，它达到 30.1%，领先于 π_{0.5} (6.9%)。
- **工程评估**：制造 / 物理 AI 相关（61 分）。

#### 10. [视觉上相似，实质上不同：机器人材料辨别和操纵的数据集](https://arxiv.org/abs/2612.45925)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `远期风向` · 频道匹配 100 · E1_research_paper · 🏭 制造 `75`
- **概述**：当物体具有相似的形状和颜色时，机器人通常需要区分材料。
- **核心与特点**：
  - 我们提出了一个模拟 RGB 操作数据集，该数据集匹配对象形状和颜色，同时独立地改变所需的材料…
  - 比较每个组的选择可以评估策略在交换位置后是否能够一致地区分目标材料。
  - 该数据集涵盖 37 个任务集合和 7,400 个演示条目，包括共享训练视图。
- **工程评估**：制造 / 物理 AI 相关（75 分）。

#### 11. [何时何地引导：视觉-语言-行动政策的免培训双空间指导](https://arxiv.org/abs/2612.45862)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 视觉、多模态与语音` · `远期风向` · 频道匹配 100 · E1_research_paper · 🏭 制造 `75`
- **概述**：即使被指示操纵不同的物体，视觉-语言-动作（VLA）策略也可能会错误地触及熟悉的物体。
- **核心与特点**：
  - 我们提出了一种无需训练的路由器，可以根据有或没有指令的初始去噪速度来估计语言敏感性。
  - 然后本机策略恢复控制。
  - 在 LIBERO-CF 上，我们将忠实成功率分别比全视野动作和速度空间 CAG 提高了 11.6 个百分点和 10.0 个百分点……
- **工程评估**：制造 / 物理 AI 相关（75 分）。

#### 12. [Deixis：通过两点遵循反事实机器人指令](https://arxiv.org/abs/2612.46275)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 视觉、多模态与语音 / 基础大模型与推理` · `远期风向` · 频道匹配 90 · E1_research_paper · 🏭 制造 `60`
- **概述**：在机器人演示中微调的视觉-语言-动作模型通常会忽略指令。
- **核心与特点**：
  - Deixis 以“this”等通过指向来指代的单词命名，仅将指令作为两个点传递给策略。
  - 在固定提示下，该策略会看到图像以这些点为中心或围绕这些点被遮蔽。
  - 在仅更改指令的 LIBERO-CF Spatial 上，X-VLA 的成功率从 7% 上升到 53%，$π_{0.5}$ 的成功率从 20% 上升到 61%…
- **工程评估**：制造 / 物理 AI 相关（60 分）。

#### 13. [future-agi/omega](https://github.com/future-agi/omega)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 7,789 · E2_early_breakout
- **概述**：用于长期运行、自我改进的自主 AI Agent 与 Agent 团队的下一代开源框架 (Apache-2.0)。
- **核心与特点**：
  - 许多 Agent 框架都是围绕单个请求和响应构建的：您提示，代理回答，然后流程结束。
  - 替身模型无需网络调用即可应答；在您的 Agent 中使用真实模型，例如 openai:gpt-6.3-astra。
  - LoCoMo10（1,986 个 Q，类别 1-5）：98.64% J1 / 96.17% J2（类别 5 弃权率 94.62%；内部评估，未经独立验证）。

#### 14. [Bndrwe/bob](https://github.com/Bndrwe/bob)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `远期风向` · ★ 4,999 · E2_early_breakout
- **概述**：适用于 AI Agent 的 3D 建模、照明和渲染引擎。
- **核心与特点**：
  - 一个小文件，无依赖
  - 快速：在 Bob 的 31 部分基准测试集上，比 Blender 快 654 倍（平均 249 倍）
  - 映射。 --尺寸 1920x1080 或渲染(尺寸=(3840,2160))

#### 15. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 41,979 · community +10 pts · 共振×2 · E2_early_breakout
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 在使用 12 个 AI 模型对早期版本进行的测试中，Sculta 脚本在 3 次尝试内通过了 95.5% 的任务，而 Blender 的 Python 则为 79.1%……
  - 连接 AI Agent，包括无需访问互联网的沙箱
- **工程评估**：跨 2 个平台讨论。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 279 条 · 精选 Top 5）

#### 1. [Tell HN：OpenAI 也在削弱他们的模型，即使有了 Daybreak](https://news.ycombinator.com/item?id=51027707)
- **信号指标**：热度 `97.6` · 分级 `持续跟踪` · +1.1/天 (实测23h)
- **概述**：今天我一直在做一个有趣的、以圣诞节为主题的迷你CTF：另外，我有Daybreak Blue的访问权限，我想我应该测试一下人择化的enshittification是否具有传染性。
- **核心与特点**：
  - 热评：你好！我在 OpenAI 从事网络安全工作，我们最近对保障措施进行了一些更改，特别是在密码学方面，其中一些保障措施仍然适用……
  - 热评：我在使用 6.3-Astra 时遇到了强烈拒绝，并出现以下提示：客户报告间歇性崩溃（可能需要几个小时才能重现）在此…
  - 热评：记得 SETI@home、Folding@home 等。是时候带上 AI@home 并训练一个 mofo 模型供大家使用。

#### 2. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `91.9` · 分级 `重点评估` · +68.4/天 (实测23h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 3. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +139.9/天 (实测23h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 4. [sand-ai/MAGI-2](https://huggingface.co/sand-ai/MAGI-2)
- **信号指标**：热度 `84.7` · 分级 `重点评估` · +236.6/天 (实测23h)
- **概述**：MAGI-2 是一个音视频生成模型，具有 482B 个参数，其中每个 Token约有 27B 个活跃参数。
- **核心与特点**：
  - 一次传递视频及其声音：来自文本提示 (T2V)、来自提示加第一帧图像 (I2V)，或
  - 根据提示加上参考图像、视频和音频 (R2V)。
  - 变压器;推理代码位于 SandAI-org/MAGI-2。
- **工程评估**：已聚合 1 个同源量化变体。

#### 5. [inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **信号指标**：热度 `83.9` · 分级 `重点评估` · +79.9/天 (实测23h)
- **概述**：推进高效代理智能的能力-安全前沿。
- **核心与特点**：
  - 温度=1.0，top_p=0.95，top_k=20
  - 技术报告（PDF）
  - 在 VisBrowse 上，这两个模型提高了 5.4 和 8.3 个百分点，同时生成的代币分别减少了 61.7% 和 81.4%。

#### 🤖 AI Agent 与 AI 编程工程（匹配 252 条 · 精选 Top 5）

#### 1. [inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **信号指标**：热度 `83.9` · 分级 `重点评估` · +79.9/天 (实测23h)
- **概述**：推进高效代理智能的能力-安全前沿。
- **核心与特点**：
  - 温度=1.0，top_p=0.95，top_k=20
  - 技术报告（PDF）
  - 在 VisBrowse 上，这两个模型提高了 5.4 和 8.3 个百分点，同时生成的代币分别减少了 61.7% 和 81.4%。

#### 2. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **信号指标**：热度 `83.7` · 分级 `重点评估` · +669.9/天 (实测23h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 在使用 12 个 AI 模型对早期版本进行的测试中，Sculta 脚本在 3 次尝试内通过了 95.5% 的任务，而 Blender 的 Python 则为 79.1%……
  - 连接 AI Agent，包括无需访问互联网的沙箱
- **工程评估**：跨 2 个平台讨论。

#### 3. [LoyalAI/Loyal-Puli-1.5-30B](https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B)
- **信号指标**：热度 `83.3` · 分级 `重点评估` · +49.4/天 (实测23h)
- **概述**：by Loyal AI · 模型概述。
- **核心与特点**：
  - 接近工具使用的完整模型：在我们的两个工具调用测试中，它保持了 99% 和 95% 的分数，在
  - max-tokens 限制回复。如果没有它，回复可以使用 131,072 Token上下文的其余部分。
  - τ²-bench v0.2.0：278 个航空公司、零售和电信任务，每个任务进行一次分级尝试。 Puli 1.5解决了229个，完整

#### 4. [LoyalAI/Loyal-Puli-30B](https://huggingface.co/LoyalAI/Loyal-Puli-30B)
- **信号指标**：热度 `82.5` · 分级 `重点评估` · +52.6/天 (实测23h)
- **概述**：### 新的Loyal Puli：Loyal Puli 1.5 已推出。
- **核心与特点**：
  - max-tokens 限制回复。如果没有它，回复可以使用 131,072 Token上下文的其余部分。
  - 我们的工具调用测试比完整模型更好：Underdog Bench 上的结果为 78.3 对 67.5，64.0 对 43.0
  - 长背景：它保留了 Muse Glimmer 30B 的 131K 窗口。

#### 5. [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents)
- **信号指标**：热度 `82.0` · 分级 `重点评估` · +272.4/天 (实测23h)
- **概述**：触手可及的完整人工智能机构。
- **核心与特点**：
  - 从前端奇才到 Reddit 社区忍者，从奇思妙想的注入者到现实检查者。
  - 每个代理都是一位具有个性、流程和经过验证的可交付成果的专业专家。
  - “让我添加一个庆祝动画，可以将任务完成焦虑减少 40%”
- **工程评估**：跨 2 个平台讨论。

#### 👁️ 视觉、多模态与语音（匹配 127 条 · 精选 Top 5）

#### 1. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `91.9` · 分级 `重点评估` · +68.4/天 (实测23h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 2. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +139.9/天 (实测23h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 3. [sand-ai/MAGI-2](https://huggingface.co/sand-ai/MAGI-2)
- **信号指标**：热度 `84.7` · 分级 `重点评估` · +236.6/天 (实测23h)
- **概述**：MAGI-2 是一个音视频生成模型，具有 482B 个参数，其中每个 Token约有 27B 个活跃参数。
- **核心与特点**：
  - 一次传递视频及其声音：来自文本提示 (T2V)、来自提示加第一帧图像 (I2V)，或
  - 根据提示加上参考图像、视频和音频 (R2V)。
  - 变压器;推理代码位于 SandAI-org/MAGI-2。
- **工程评估**：已聚合 1 个同源量化变体。

#### 4. [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- **信号指标**：热度 `84.0` · 分级 `重点评估` · +909.7/天 (实测23h)
- **概述**：tinyasr 是一个轻量级语音识别库和量化 INT4 模型（带有相应的 float32 检查点）的集合，带来有竞争力的多语言 ASR…。
- **核心与特点**：
  - 快速设备端推理：Samsung Galaxy Z Fold7 上约为 39× 实时，Apple Silicon（M5 Pro，4 线程）上约为 120× 实时…
  - GitHub 开源仓库（Rust / C API / WebAssembly）
  - 完整基准

#### 5. [inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **信号指标**：热度 `83.9` · 分级 `重点评估` · +79.9/天 (实测23h)
- **概述**：推进高效代理智能的能力-安全前沿。
- **核心与特点**：
  - 温度=1.0，top_p=0.95，top_k=20
  - 技术报告（PDF）
  - 在 VisBrowse 上，这两个模型提高了 5.4 和 8.3 个百分点，同时生成的代币分别减少了 61.7% 和 81.4%。

#### 📊 机器学习与科学智能（匹配 78 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `81.9` · 分级 `重点评估` · +103.1/天 (实测23h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 2. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `重点评估` · +33.7/天 (实测23h)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 3. [baidu-baige/LoongSage：轻量易用的大模型强化学习框架](https://hellogithub.com/repository/79535c08dcab4a818765f2ddfe133e6f)
- **信号指标**：热度 `76.0` · 分级 `持续跟踪` · +2.0/天 (实测23h)
- **概述**：面向前沿大语言模型(LLM)的生产级、高效 Agentic RL 框架，具有经过验证的配方。
- **核心与特点**：
  - 这有效地消除了减慢全局训练速度的长尾请求，在我们的实验中将吞吐量提高了 39%。
  - \[2026年12月\]增加了对Qwen4-35B-A3B的支持；请参阅conf/qwen4_35b_a3b/中的 DAPO 和 SWE 食谱！
  - \[2026-10\] 添加了对 DeepSeek-V4.1-Flash 的 QAT 支持和新的 RLCD2 配方！

#### 4. [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)
- **信号指标**：热度 `73.7` · 分级 `持续跟踪` · +71.5/天 (实测23h)
- **概述**：采用纯 x86-64 NASM 和手工组装的 NVIDIA Ampere SASS 编写的自我进化的 Ring-0 AI 操作系统和 GPU 推理引擎。
- **核心与特点**：
  - 裸机 UEFI Ring-0 自进化 AI 操作系统，在纯 x86-64 NASM 和 SM86 SASS 中的单个 RTX 3090 上运行 Qwen4-35B-A3B（150 tok/s，22 中 64K ctx）
  - 内置 Tiny C 编译器和 RAM-FS：编译标准 C 子集（canvas API）
  - 交互式操作系统控件、斜杠命令和模型工具（在 00-engine/baremetal/os/ 中验证）

#### 5. [Sauers/daughter-eim1](https://huggingface.co/Sauers/daughter-eim1)
- **信号指标**：热度 `69.3` · 分级 `重点评估` · +65.2/天 (实测23h)
- **概述**：OpenAI 的报告《EIM1 中的令人惊讶的代理行为》中描述的小型中文诗歌模型。
- **核心与特点**：
  - 在 1,800 个位置上，包括比上下文长的文本，其对数概率与原始代码最多相差 6e-7。
  - 端口和这张卡都是6。
  - 权重从 OpenAI 公共诗歌采样器的 HTML 中原封不动地解压出来

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 112 条 · 精选 Top 5）

#### 1. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `91.9` · 分级 `重点评估` · +68.4/天 (实测23h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 2. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +139.9/天 (实测23h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 3. [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- **信号指标**：热度 `84.0` · 分级 `重点评估` · +909.7/天 (实测23h)
- **概述**：tinyasr 是一个轻量级语音识别库和量化 INT4 模型（带有相应的 float32 检查点）的集合，带来有竞争力的多语言 ASR…。
- **核心与特点**：
  - 快速设备端推理：Samsung Galaxy Z Fold7 上约为 39× 实时，Apple Silicon（M5 Pro，4 线程）上约为 120× 实时…
  - GitHub 开源仓库（Rust / C API / WebAssembly）
  - 完整基准

#### 4. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `83.2` · 分级 `重点评估` · +103.1/天 (实测23h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 2 个同源量化变体。

#### 5. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `83.0` · 分级 `重点评估` · +123.0/天 (实测23h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 🗄️ 数据工程、数据库与知识检索（匹配 66 条 · 精选 Top 5）

#### 1. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.6` · 分级 `重点评估` · +491.1/天 (实测23h)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 2. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `70.8` · 分级 `重点评估` · +532.1/天 (实测23h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 3. [infiniflow/ragflow](https://github.com/infiniflow/ragflow)
- **信号指标**：热度 `61.6` · 分级 `重点评估` · +280 stars/24h (GH Trending)
- **概述**：RAGFlow 是一款领先的开源检索增强生成 (RAG) 引擎，它将尖端的 RAG 与代理功能相融合，为大语言模型(LLM)创建卓越的上下文层。
- **核心与特点**：
  - 将文档和数据集级别的内容编译为结构化知识工件。
  - 快速查看关键参考文献和可追溯的引文，以支持有根据的答案。

#### 4. [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **信号指标**：热度 `59.6` · 分级 `持续跟踪` · +8 stars/24h (GH Trending)
- **概述**：simdjson：每秒解析 GB 字节的 JSON。
- **核心与特点**：
  - 由 Facebook/Meta Velox、Node.js 运行时、ClickHouse、WatermelonDB、Apache Doris、Milvus、StarRocks 使用
  - 快速：比常用的生产级 JSON 解析器快 4 倍以上。
  - API包含自动生成的API文档。

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `58.0` · 分级 `持续跟踪` · +7.4/天 (实测23h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - AI 构建者之夜 – 2026 年 11 月 9 日
  - ClickHouse ClubHouse - 亚特兰大 – 2026 年 11 月 10 日
  - AprèsKube SLC：键盘和按键 – 2026 年 11 月 11 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 202 条 · 精选 Top 5）

#### 1. [ConfusedTCP：默认配置下的 Linux 远程内核内存损坏](https://news.ycombinator.com/item?id=51109304)
- **信号指标**：热度 `92.4` · 分级 `重点评估` · 增速待积累 (unknown)
- **概述**：我写这封信是为了通知您有关 CVE-2026-157840“ConfusedTCP”的信息，这是 Linux IP/TCP 堆栈中的一个缺陷，允许未经身份验证的远程攻击者触发对某个值的越界读取，该值是…。
- **核心与特点**：
  - 同时支持 IPv4 和 IPv6 的服务器容易受到攻击。
  - 该缺陷可以通过三种不同的方式远程访问，一种在任何配置上，一种在默认配置上，另一种在特殊配置上。
  - 它们都不需要竞争条件，但前两个需要攻击者猜测一个值，他们可以远程完成此操作。
- **工程评估**：跨 2 个平台讨论。

#### 2. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **信号指标**：热度 `83.7` · 分级 `重点评估` · +669.9/天 (实测23h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 在使用 12 个 AI 模型对早期版本进行的测试中，Sculta 脚本在 3 次尝试内通过了 95.5% 的任务，而 Blender 的 Python 则为 79.1%……
  - 连接 AI Agent，包括无需访问互联网的沙箱
- **工程评估**：跨 2 个平台讨论。

#### 3. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `74.9` · 分级 `重点评估` · +657.3/天 (实测23h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 4. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.9` · 分级 `重点评估` · +387.0/天 (实测23h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `72.6` · 分级 `重点评估` · +2952.9/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 74 条 · 精选 Top 5）

#### 1. [FermionResearch/Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)
- **信号指标**：制造相关 `23` · 热度 `73.3` · 分级 `重点评估` · +311.3/天 (实测23h)
- **概述**：Neutrino-2 是一个具有 264 亿参数的循环架构推理模型，由 Fermion Research 压缩 10.87 倍至 4.80 GB。
- **核心与特点**：
  - 大小：4.80 GB，比 52.14 GB 16 位权重小 10.87 倍，比官方 19.53 GB 版本小 4.07 倍。
  - 在同一台笔记本电脑上，速度比 Bonsai 2.5 27B 快 6 倍以上。
  - 无风扇 16 GB MacBook Air (M5)：超过 100 tok/s。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 1 个同源量化变体。

#### 2. [共同展望未来，本地行动：学习用于多机器人操作的共享预测大脑](https://arxiv.org/abs/2612.45387)
- **信号指标**：热度 `61.9` · 分级 `远期风向` · 增速待积累 (unknown)
- **概述**：多机器人操纵框架使用共享的预测大脑将协调与控制分开，该大脑与未来的多视图 3D 功能相一致，并指导独立适应的单机器人动作专家……。
- **核心与特点**：特点：标签 multi-robot manipulation, decentralized policies, centralized policies, joint action generation，关联代码仓 y-y-sheng/look-ahead-together-act-locally。
- **工程评估**：附带开源代码仓。

#### 3. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **信号指标**：热度 `60.3` · 分级 `重点评估` · +203.0/天 (实测23h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 4. [NVIDIA/warp](https://github.com/NVIDIA/warp)
- **信号指标**：制造相关 `8` · 热度 `53.6` · 分级 `持续跟踪` · +175.6/天 (实测23h)
- **概述**：用于 GPU 加速模拟、机器人和机器学习的 Python 框架。
- **核心与特点**：
  - 周期性盒子中的二维不可压缩湍流
  - 3-D FDTD Luneburg 透镜 单 GPU · 多 GPU
  - 如何使用 NVIDIA Warp 构建 GPU 加速的计算物理模拟（GTC 2026 教程）

#### 5. [人工智能加快了晶圆厂调查速度，但工程师仍在确定根本原因](https://spectrum.ieee.org/spotlight-ai-semiconductor-fab-investigations)
- **信号指标**：制造相关 `38` · 热度 `48.0` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：This article is brought to you by Spotfire.
- **核心与特点**：
  - 调查进行的时间越长，良品率偏差的根本原因分析 (RCA) 成本就越高。
  - 晶圆厂通常会快速检测到异常并控制可疑批次或工具，但控制并不是诊断。
  - 虽然原因尚未得到证实，但遏制范围依然广泛，更多晶圆面临风险，可疑设备处于闲置状态，恢复也被推迟。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `正常` | 64 | 12494 | 64 papers (5 cats) |
| `devto` | `devto` | `部分成功` | 13 | 1080 | python: HTTP 429; devops: HTTP 429; rust: HTTP 429 |
| `discourse_forums` | `community` | `正常` | 30 | 295 | 30 topics across 4 tech forums |
| `external_hotlist` | `community` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `github_rising` | `github` | `正常` | 201 | 7647 | 201 rising repos |
| `github_trending` | `github` | `正常` | 177 | 14716 | 177 repos across 13 pages |
| `hackernews` | `hackernews` | `正常` | 100 | 3087 | 100 HN stories |
| `hellogithub` | `community` | `正常` | 20 | 1278 | 20 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `正常` | 80 | 198 | 80 models |
| `huggingface_papers` | `huggingface` | `正常` | 40 | 218 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `正常` | 30 | 182 | 30 spaces |
| `lobsters` | `lobsters` | `正常` | 18 | 520 | 18 Lobsters stories |
| `reddit` | `reddit` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `rss_feeds` | `rss` | `正常` | 288 | 7441 | 288 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `正常` | 20 | 374 | 20 V2EX tech topics |
| `x` | `x` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
