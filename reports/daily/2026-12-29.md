# TechPulse Radar 技术情报日报 (2026-12-29)

- **Run ID**: `20261229T044744Z`
- **基准时间 (UTC)**: `2026-12-29T04:47:44.527223+00:00`
- **发布状态**: `正常` — 核心源可用 7/7，公开实体 1067 条
- **有效公开信号**: 1067 条（制造/物理AI ≥30 分: 29 条）
- **内容与中文增强**: 状态 `未启用` · 深度正文提取 302 条 · LLM增强 0 条 · 中文翻译 983 条（零费用直译模式）

## 高管总览 (Executive Brief)

**2026-12-29 · 共收录 1067 条技术动态（跨源讨论 10 条）**

- 全网热议：Claude Code（跨 4 平台共 26 条） — 代表：ccch1mneyyy/dsh-Go
- 增长领跑：人类工程师确认在 Claude Desktop 中放置了木马（+2731.2/天 (实测26h)） — 人类工程师确认在 Claude Desktop 中放置了木马
- 全网焦点：告诉HN：圣诞快乐（热度 100.0） — 虚拟 UM66T -- 旋律 ROM 转储（重建） 资料来源：Ken Shirri…
- 前沿突破：说话、计划、切换：针对不断变化的用户意图采取行动的基准和交互式代理运行框架 — Talk2Switch 和 SHINE 让机器人在不重置环境的情况下响应口头任务修订，…
- 最新动态：DeepSeek 研究员刘胜与：明年 AI 将强到无法想象，而我不会“大睡”（发布 12-29 03:49 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 29 项，重点关注：opensetlabs/openset-llm、TARSBOT 如何将具身智能从演示转移到工厂车间、CRANE：使用 VLM 代理、一台腕式摄像头和每个对象一次演…。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [DeepSeek 研究员刘胜与：明年 AI 将强到无法想象，而我不会“大睡”](https://oschina.net/news/504607)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `早期观察` · 频道匹配 30 · 发布 12-29 03:49 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 2. [DevForge 0.2.0 正式发布：12 种语言、插件市场、Jupyter 与远程开发全面升级](https://oschina.net/news/504604)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 45 · 发布 12-29 02:41 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 3. [AI 时代工程质量问题？](https://v2ex.com/t/1268364)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · V2EX 35 回复 · 发布 12-29 01:30 UTC
- **概述**：今年春节后基本完全使用 AI 之后，基本没有手写过代码，但是会对工程质量有疑问。
- **核心与特点**：
  - 我是春节换了份工作，前司有个实习生搞了产品（**AI 做，他手改**)，demo 跑通，但测试环境上都没办法良好的运行，然后他就立马请假跑路，最后是我来填坑，last day 还在给他改这个东西。
  - 现司又是啥**2 小时出 demo**，老板更是天天技术无用论。

#### 4. [1000 亿了，不知不觉就到了](https://v2ex.com/t/1268358)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · V2EX 22 回复 · 发布 12-29 01:25 UTC
- **概述**：codex 的 200 美元的用户，以前真的是用不完，现在呢，要节省一些才行了。
- **核心与特点**：
  - 不知道你们什么用量，我这个算重度使用吗？

#### 5. [删除 Claude 的欺诈预防测试](https://news.ycombinator.com/item?id=51097445)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 162 pts · 发布 12-29 01:18 UTC
- **概述**：我们更新了 Claude Desktop，删除了最近对不到 10% 的 Free、Pro、Max 和 Ultra 账户进行的欺诈预防测试。
- **核心与特点**：
  - 我们没有对团队或企业账户运行此测试。
  - 热评：因此，他们不一定会告诉我们他们收集的全部内容。他们告诉我们一些它“包含”的事情。是全部吗？谁知道？
  - 热评：没有道歉。不承认有不当行为。这次删除之所以采取行动，只是因为它们被发现了（请参阅原始推文的其他讨论……

#### 6. [由于缺乏资金，Linux 手册页不再维护](https://lobste.rs/s/my0gqz)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · Lobsters 33 pts · 发布 12-29 01:08 UTC
- **概述**：来自：Alejandro Colomar 至：linux-man-AT-vger.kernel.org、shadow-AT-lists.linux.dev 主题：Linux 手册页项目维护 日期：2026 年 12 月 25 日星期五 01:08:42 +0100 消息 ID：抄送…。
- **核心与特点**：
  - 然而，它不仅没有增加，而且一直保持不变，通货膨胀当然也没有完全保持在正常水平。

#### 7. [我承认我没敢赌，又重置了](https://v2ex.com/t/1268339)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · V2EX 28 回复 · 发布 12-29 00:13 UTC
- **概述**：留了 50%，怕这周后续没得用，刷了一天 Tibo 的 X，然后今天早上又重置了。
- **核心与特点**：
  - 涉及方向：openai

#### 8. [一觉醒来 Gemini 又重置了，大家还蹬得动吗？](https://v2ex.com/t/1268338)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · V2EX 26 回复 · 发布 12-28 23:14 UTC
- **概述**：Gemini Ultra 昨晚还剩 30%，今早 29 日 7:12 AM 发现重置了，而且只是重置周用量不重置刷新时间，G/ 是大善人！
- **核心与特点**：
  - **兄弟们站起来蹬

#### 9. [38 年后恢复莫里斯蠕虫原始源代码](https://news.ycombinator.com/item?id=51095312)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 157 pts · 发布 12-28 22:13 UTC
- **概述**：我们网络安全历史上最重要的时刻之一是 1988 年莫里斯蠕虫病毒的处决。
- **核心与特点**：
  - 但所有报告都是不完整或错误的，因为迄今为止，还没有研究人员见过其原始源代码。
  - 直到现在，已经38年过去了。
  - 两年多前，我再次开始阅读有关 1988 年摧毁互联网的蠕虫病毒的报道。

#### 10. [Show HN：Stem Fission，一种新的音乐源分离模型](https://news.ycombinator.com/item?id=51094636)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 86 pts · 发布 12-28 21:28 UTC
- **概述**：Stem Fission是一种音乐源分离模型。
- **核心与特点**：
  - v1-Small 是我们用于设备上推理的较小模型，它的运行速度比大型模型快约 40 倍。
  - 当您需要快速结果或需要在消费类硬件上运行时，请使用 v1-Small。
  - 它需要一首歌曲并将其分成人声、贝斯、鼓和其他乐器。

#### 11. [欺诈——人为耻辱之墙](https://news.ycombinator.com/item?id=51093899)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 463 pts · 发布 12-28 20:39 UTC
- **概述**：欺诈——人类的耻辱之墙。
- **核心与特点**：
  - 主要来源和社区报告的双语公共证据档案。
  - 热评：受 Strunk &amp; White 的启发，任何使用模型构建 UI 的人都应该添加以下内容：“省略不必要的单词、状态、徽章、指示器和标签”。
  - 热评：我们可以为 openAI 和 Grok 等所有其他人工智能实验室也制作这堵耻辱板吗？我确信已经足够了。

#### 12. [检查 Claude Desktop 的隐藏设备检查是否在您的计算机上运行](https://news.ycombinator.com/item?id=51093851)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN 791 pts · V2EX +38 pts · 共振×2 · 发布 12-28 20:36 UTC
- **概述**：Claude Desktop 的隐藏设备检查是否在您的计算机上运行？
- **核心与特点**：
  - B1anYu 审核了应用程序的遥测并描述了所有三个本地记录。
  - 热评：这很可能是非法的，因为他们从未在隐私政策中提及这一点。
  - 热评：无意以任何方式捍卫这一点，但这与任何其他回拨遥测有何不同？
- **工程评估**：跨 2 个平台讨论。

#### 13. [超越 Git 瓶颈：在任何服务器上扩展 Git](https://news.ycombinator.com/item?id=51093845)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · HN 61 pts · 发布 12-28 20:36 UTC
- **概述**：SourceFS 使 Git 签出速度提高 26 倍，网络传输减少 99.9%，本地磁盘使用量减少 99.7%，从 120 GB 减少到 307 MB，所有这些都无需修改 Git 服务器或客户端。
- **核心与特点**：「Beyond the Git bottleneck: scaling Git on any server」高关注技术动态。

#### 14. [由于缺乏资金，Linux 手册页不再维护](https://news.ycombinator.com/item?id=51093501)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 695 pts · 发布 12-28 20:16 UTC
- **概述**：来自：Alejandro Colomar 至：linux-man-AT-vger.kernel.org、shadow-AT-lists.linux.dev 主题：Linux 手册页项目维护 日期：2026 年 12 月 25 日星期五 01:08:42 +0100 消息 ID：抄送…。
- **核心与特点**：
  - 热评：技术写作，特别是文档写作（或工程），是受人工智能打击最严重的一个角色。
  - 热评：Linux 手册页项目由 Michael Kerrisk 在 2004 年至 2021 年期间维护。几年前我有幸给他发送了一些 procfs 补丁。

#### 15. [暂停维护手册页](https://lwn.net/Articles/1116771)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 30 · 发布 12-28 20:09 UTC
- **概述**：Linux 手册页（以及其他内容）的维护者 Alejandro Colomar 已经让大家知道，对这项工作的支持已经枯竭。
- **核心与特点**：
  - 抱歉，我无法再在经济上维持这项工作，并且将暂时且无限期地停止在两个 Linux 手册页上的工作……
  - 希望能够得到一些新的支持，并且这项重要的工作能够继续下去。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [人类工程师确认在 Claude Desktop 中放置了木马](https://news.ycombinator.com/item?id=51080837)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 2967 pts · +2731.2/天 (实测26h)
- **概述**：人类工程师确认在 Claude Desktop 中放置了木马。
- **核心与特点**：
  - 热评：对于那些没有上下文的人：他们提供了一个 255 KB 的加密二进制文件 (resources/umber-finch.bin)，其中包含密文且没有本地解密密钥。
  - 热评：这是我对人择的问题：如果你说服自己自己是“好人”，那么你所做的一切根据定义都是为了更大的利益，因此……
  - 热评：Claude Code 以及连接到第三方推理提供商的任何工具都是 RAT。

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 220,731 · +2963.5/天 (实测26h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

#### 3. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 42,203 · +1903.8/天 (实测26h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 可多选批量结束或调整优先级与 CPU 核心，支持进程检查（句柄、模块、线程），并在名称旁标出 32 位、未签名、未响应与疑似资源泄漏的程序。
  - 外观与语言 Mica 材质跟随系统强调色与深浅主题 · 内置 15 种界面语言，支持从文件加载 语言插件

#### 4. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `持续跟踪` · ★ 11,262 · +1881.4/天 (实测26h)
- **概述**：将请求转化为 2D 游戏艺术的 Agent 技能。
- **核心与特点**：
  - 角色、动作、地图，现在您可以在浏览器中玩整个游戏。
  - 您可以获得适用于您的引擎的文件：带有计时的 PNG 帧和表格、Aseprite、Godot 4、WebM 和 MP4（适用于网络）、Tiled 和 LDtk（适用于地图）、一…
  - 你说你想要什么。特工询问缺少的东西并计划尺寸、视图和动作。

#### 5. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 128,965 · +1824.5/天 (实测26h)
- **概述**：让您的 AI Agent 有一双能够看到整个互联网的眼睛。
- **核心与特点**：
  - 阅读和搜索 Twitter、Reddit、YouTube、GitHub、Bilibili、小红书 — 一个 CLI，零 API 费用。
  - 让你的 AI 读懂小红书、B站、YouTube、Reddit —— 不只是搜个标题
  - 本机 / 开源个人 Agent 与编程 Agent（开源版和云端版都支持）：Claude Code、Codex、Cursor、OpenClaw、WorkBuddy，以及任何支持 MCP 或执行本地命令的 Agent。

#### 6. [fursonek/smooth](https://github.com/fursonek/smooth)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 10,912 · +1804.0/天 (实测26h)
- **概述**：用于 Windows 11 的栏、主面板、开始和窗口切换器，用 Rust 编写。
- **核心与特点**：
  - Windows 11 的外壳：一个由玻璃岛组成的浮动条，以及一颗可以长成您需要的任何东西的药丸。
  - 有一种平静的风格，没有反弹
  - 待办事项列表、通知、日历。 “明天下午 3 点看牙医”足以添加一个事件。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 7. [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ★ 83,685 · community +10 pts · 共振×2 · +1564.3/天 (实测26h)
- **概述**：dsh-go — DeepSeek Harness Claude Code Codex Antigravity等 Agent 装进口袋：手机本机运行。
- **核心与特点**：
  - 也能遥控你的电脑。
- **工程评估**：跨 2 个平台讨论。

#### 8. [Thysrael/Horizon](https://github.com/Thysrael/Horizon)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 22,890 · +1480.3/天 (实测26h)
- **概述**：享受新闻本身。
- **核心与特点**：
  - Less noise, more signal. \| 用 AI 构建你专属的新闻雷达
  - v2.1.0：Bluesky、GitHub 趋势和 WeCom Delivery
  - 对于 Gemini，设置“provider”：“gemini”、“model”：“gemini-3.6-flash”和“api_key_env”：“GOOGLE_API_KEY”。

#### 9. [thisnick/agent-wechat](https://github.com/thisnick/agent-wechat)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `持续跟踪` · ★ 4,037 · +1437.4/天 (实测26h)
- **概述**：用于桌面、CLI、API 和 AI Agent 的开源微信客户端替代方案 (OpenClaw) · 开源微信客户端。
- **核心与特点**：
  - 直接在 Node.js/WebAssembly 或您自己的本机应用程序中使用纯 Rust、兼容 wasm32 的微信协议箱，无需运行守护进程。
  - 对您的微信账户的完整 API 和 CLI 访问。
  - 选择将此设备用作本地集线器，或连接到另一个集线器。

#### 10. [LiteLoaderCC/LiteloaderCC](https://github.com/LiteLoaderCC/LiteloaderCC)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ★ 2,616 · +1384.3/天 (实测26h)
- **概述**：轻量简洁的Claude Code桌面端插件框架，内置反检测插件。
- **核心与特点**：
  - 首选系统语言列表（d20，最多 4 个）
  - 打开面板。 登录页点「设置 LiteLoaderCC 插件」。 已经登录了，就在 Claude 设置里找「LiteLoaderCC」。

#### 11. [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 6,091 · +1288.2/天 (实测26h)
- **概述**：一个用 Blood 编写的代码优先的电影工作室。
- **核心与特点**：
  - 配备 Apple Silicon 的 macOS 15+：安装最新的 Xcode 命令行工具。
  - 3D 建模和纹理。使用车床、扫描、放样、样条线在代码中构建网格
  - 2D 运动和合成。动态排版、隔离层、遮罩、遮罩、

#### 12. [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音` · `重点评估` · ♥ 1187 likes · +491.6/天 (实测26h)
- **概述**：tinyasr 是一个轻量级语音识别库和量化 INT4 模型（带有相应的 float32 检查点）的集合，带来有竞争力的多语言 ASR…。
- **核心与特点**：
  - 快速设备端推理：Samsung Galaxy Z Fold7 上约为 39× 实时，Apple Silicon（M5 Pro，4 线程）上约为 120× 实时…
  - GitHub 开源仓库（Rust / C API / WebAssembly）
  - 完整基准

#### 13. [gary23w/f-ck_data_brokers](https://github.com/gary23w/f-ck_data_brokers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 14,081 · +1190.2/天 (实测26h)
- **概述**：f*ck_data_brokers.py 是一个免费的开源 Python 脚本，它代表您向数据代理发送选择退出和删除请求。
- **核心与特点**：
  - 选择退出您居住地的所有合格经纪商 · 按地点划分的覆盖范围 · 逐个经纪商来源
  - 将 FDB_SIMPLELOGIN_API_KEY 设置为您的 SimpleLogin API 密钥。让它远离命令参数和聊天。
  - 打开命令显示的本地表单页面。

#### 14. [opendatalab/MinerU](https://github.com/opendatalab/MinerU)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ★ 88,535 · +1111.9/天 (实测26h)
- **概述**：将 PDF 和 Office 文档等复杂文档转换为适合您的 Agentic 工作流程的 LLM 就绪 Markdown/JSON。
- **核心与特点**：
  - 标准在 OmniDocBench 1.6 上得分 95.71，在 Real5-OmniDocBench 上得分 95.07 (-0.64 分 / -0.67%)，在 Wild-OmniDocBench 上得分 91.85…
  - Basic 以一半的模型大小和 2-3 倍的 GPU 加速超越了 MinerU 2.5：Basic 在 OmniDocBench 1.6 上达到 93.07，表更强大……
  - 使用默认基础包，Windows/Linux ONNX GPU 解析运行速度比 4.4 快约 3 倍，Mac Torch GPU 运行速度快约 2 倍，ONNX CPU 运行速度约 1.3 倍…

#### 15. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 174,996 · +979.4/天 (实测26h)
- **概述**：一种人工智能技能，为跨多个平台构建专业的 UI/UX 提供设计智能。
- **核心与特点**：
  - 跨平台支持：支持 22 个主要框架（React、Vue、Tailwind、iOS、Android 等）的特定于堆栈的指南。
  - 基本文本必须重排，不得在窄宽度、浏览器缩放、文本处进行剪裁
  - 快速交互可能会取消动画，但最终的语义状态、焦点和

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ★ 83,685 · community +10 pts · 共振×2 · 热度 100.0
- **概述**：dsh-go — DeepSeek Harness Claude Code Codex Antigravity等 Agent 装进口袋：手机本机运行。
- **核心与特点**：
  - 也能遥控你的电脑。
- **工程评估**：跨 2 个平台讨论。

#### 2. [告诉HN：圣诞快乐](https://news.ycombinator.com/item?id=51039205)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 1647 pts · 热度 100.0
- **概述**：虚拟 UM66T -- 旋律 ROM 转储（重建） 资料来源：Ken Shirriff，“对播放圣诞曲调的 1980 年代微型芯片进行逆向工程” 字 = 6 位：4 位音高代码 + 2 位…。
- **核心与特点**：
  - 热评：我没想到我的旋律芯片会成为 HN 上的一个整体。不管怎样，大家圣诞快乐，节日快乐！
  - 热评：*, _/^_ * /.-.\\ * * /&amp;\\ *,@.*;@, /_o.I %_\\ * * (&#x27;--:o(_@; /;--.,__ &#x27;) *;@o % O,*&#x27;&amp;\\ * (&#x27;--)_@;o %&#x27;\\ * /;--._&#x27;&#x27;--._O&#x27;@; /&amp;*,~o;-.,_ &quot;&quot;) *…
  - 热评：* / \\ /o.o\\ /_x_x_\\ /o..o..o\\ /_x_x_x_x_\\ /o..o..o..o.\\ /_____________\\ \| \| \|_\|圣诞快乐黑客新闻 while(alive) { be_kind;保持黑客攻击； }

#### 3. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · HN 1417 pts · 热度 100.0
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 4. [Tell HN：OpenAI 也在削弱他们的模型，即使有了 Daybreak](https://news.ycombinator.com/item?id=51027707)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 577 pts · 热度 99.5
- **概述**：今天我一直在做一个有趣的、以圣诞节为主题的迷你CTF：另外，我有Daybreak Blue的访问权限，我想我应该测试一下人择化的enshittification是否具有传染性。
- **核心与特点**：
  - 热评：你好！我在 OpenAI 从事网络安全工作，我们最近对保障措施进行了一些更改，特别是在密码学方面，其中一些保障措施仍然适用……
  - 热评：我在使用 6.3-Astra 时遇到了强烈拒绝，并出现以下提示：客户报告间歇性崩溃（可能需要几个小时才能重现）在此…
  - 热评：记得 SETI@home、Folding@home 等。是时候带上 AI@home 并训练一个 mofo 模型供大家使用。

#### 5. [检查 Claude Desktop 的隐藏设备检查是否在您的计算机上运行](https://news.ycombinator.com/item?id=51093851)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN 791 pts · V2EX +38 pts · 共振×2 · 热度 90.0
- **概述**：Claude Desktop 的隐藏设备检查是否在您的计算机上运行？
- **核心与特点**：
  - B1anYu 审核了应用程序的遥测并描述了所有三个本地记录。
  - 热评：这很可能是非法的，因为他们从未在隐私政策中提及这一点。
  - 热评：无意以任何方式捍卫这一点，但这与任何其他回拨遥测有何不同？
- **工程评估**：跨 2 个平台讨论。

#### 6. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `重点评估` · ★ 85,641 · 热度 86.4
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 7. [inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 266 likes · 热度 85.2
- **概述**：推进高效代理智能的能力-安全前沿。
- **核心与特点**：
  - 温度=1.0，top_p=0.95，top_k=20
  - 技术报告（PDF）
  - 在 VisBrowse 上，这两个模型提高了 5.4 和 8.3 个百分点，同时生成的代币分别减少了 61.7% 和 81.4%。

#### 8. [LoyalAI/Loyal-Puli-30B](https://huggingface.co/LoyalAI/Loyal-Puli-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 266 likes · 热度 84.9
- **概述**：### 新的Loyal Puli：Loyal Puli 1.5 已推出。
- **核心与特点**：
  - max-tokens 限制回复。如果没有它，回复可以使用 131,072 Token上下文的其余部分。
  - 我们的工具调用测试比完整模型更好：Underdog Bench 上的结果为 78.3 对 67.5，64.0 对 43.0
  - 长背景：它保留了 Muse Glimmer 30B 的 131K 窗口。

#### 9. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 41,342 · community +10 pts · 共振×2 · 热度 83.6
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 在使用 12 个 AI 模型对早期版本进行的测试中，Sculta 脚本在 3 次尝试内通过了 95.5% 的任务，而 Blender 的 Python 则为 79.1%……
  - 连接 AI Agent，包括无需访问互联网的沙箱
- **工程评估**：跨 2 个平台讨论。

#### 10. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 2300 likes · 聚合衍生×7 · 热度 83.5
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 7 个同源量化变体。

#### 11. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 12171 likes · 聚合衍生×3 · 热度 83.4
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 3 个同源量化变体。

#### 12. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 3084 likes · 聚合衍生×2 · 热度 83.3
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 2 个同源量化变体。

#### 13. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 5454 likes · 聚合衍生×4 · 热度 83.1
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 14. [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 178,736 · community +10 pts · 共振×2 · 热度 82.0
- **概述**：触手可及的完整人工智能机构。
- **核心与特点**：
  - 从前端奇才到 Reddit 社区忍者，从奇思妙想的注入者到现实检查者。
  - 每个代理都是一位具有个性、流程和经过验证的可交付成果的专业专家。
  - “让我添加一个庆祝动画，可以将任务完成焦虑减少 40%”
- **工程评估**：跨 2 个平台讨论。

#### 15. [人类工程师确认在 Claude Desktop 中放置了木马](https://news.ycombinator.com/item?id=51080837)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 2967 pts · 热度 82.0
- **概述**：人类工程师确认在 Claude Desktop 中放置了木马。
- **核心与特点**：
  - 热评：对于那些没有上下文的人：他们提供了一个 255 KB 的加密二进制文件 (resources/umber-finch.bin)，其中包含密文且没有本地解密密钥。
  - 热评：这是我对人择的问题：如果你说服自己自己是“好人”，那么你所做的一切根据定义都是为了更大的利益，因此……
  - 热评：Claude Code 以及连接到第三方推理提供商的任何工具都是 RAT。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [说话、计划、切换：针对不断变化的用户意图采取行动的基准和交互式代理运行框架](https://arxiv.org/abs/2612.37610)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程` · `重点评估` · ▲ 30 upvotes · E1_research_paper · 🏭 制造 `60`
- **概述**：Talk2Switch 和 SHINE 让机器人在不重置环境的情况下响应口头任务修订，利用共享场景记忆和自我改进来提高指令和交互的成功率。
- **核心与特点**：特点：标签 vision-language-action (VLA), task-switching, audio-conditioned robotic systems, LIBERO-Goal-Switch。
- **工程评估**：制造 / 物理 AI 相关（60 分）。

#### 2. [KrisWuli006/k-graph-saas](https://github.com/KrisWuli006/k-graph-saas)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `远期风向` · ★ 1,931 · E2_early_breakout
- **概述**：GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系。
- **核心与特点**：
  - 支持 RAG 问答、知识图谱可视化、跨文档溯源和 Docker 私有化部署。
  - 图谱深度洞察与双层检索（/api/graph/insights、/api/graph/dual-retrieve、/api/knowledge/research/{kb_id}/evolution）：确定性标签传播社区划分、PageRank 枢纽与跨社区桥梁实体、0–100…
  - DeepSeek Harness 原生融合插件（packages/dsh-plugin）：提供 @k-graph-saas/dsh-plugin（13 个 Host 工具 + /api/kgraph BFF 代理 + Web/Desktop 左侧主面板与右侧会话停靠面板），支持直接将…

#### 3. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 46,413 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 4. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 视觉、多模态与语音` · `远期风向` · ★ 6,926 · E2_early_breakout
- **概述**：适用于 Linux、macOS 和 Windows 的 OpenAI Skydive (&lt;= 25 MiB) 的本机 Rust 替代品。 &lt;6 ms 捕获、编码剂 MCP、即时接管、任意模型。
- **核心与特点**：
  - 通过 MCP 为您的编程 Agent 提供桌面工具：deskdive connect claude-code（还有 codex、opencode、cursor、antigravity、github-copilot；6…
  - 原生 Rust 速度，零电子膨胀。一个小于 25 MiB 的剥离二进制文件可直接与 Linux、macOS 和 Windows API 对话
  - Windows：发布版本通过 GitHub Actions 发布，同时生产签名完成设置；根据 SHA256SUMS 验证校验和

#### 5. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 1,991 · E2_early_breakout
- **概述**：用于 AI Agent 的开源内存和上下文系统：文件输入，上下文输出。
- **核心与特点**：
  - 版本化文件、可搜索知识和长期记忆，被编译成每个任务一个引用的、标记预算的上下文包。
  - One Space 由 Claude Code、Codex、Cursor 和任何 MCP 客户端共享。
  - 一次调用会返回一项任务在其令牌预算内所需的引用段落和记忆：在 1,540 个 LoCoMo 问题上，输入 Token比…少 82%

#### 6. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ★ 1,957 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 7. [MassLab-SII/WorldAAKit](https://github.com/MassLab-SII/WorldAAKit)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · ★ 936 · E2_early_breakout · 🏭 制造 `38`
- **概述**：WorldAA 针对世界模型的统一评估工具包，涵盖视觉理解、视频生成、交互式世界响应和机器人控制。
- **核心与特点**：
  - WorldAAKit 是实现 WorldAA（世界人工分析）的开源评估工具包 - 一个表征世界的统一框架…
  - 闭环评估通过基准测试的推出来驱动模拟器。
  - 如果模型实现了至少一个被基准测试接受的协议，则可以评估该组合。

#### 8. [一种原生 MLLM 来统一流式空间推理和重构](https://arxiv.org/abs/2612.41456)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `持续跟踪` · ▲ 87 upvotes · E1_research_paper
- **概述**：Uspace 是一种原生多模态大语言模型，它通过从隐藏状态解码每帧深度和相机姿势，同时回答空间问题和…来统一流式空间推理和 3D 重建。
- **核心与特点**：特点：标签 multimodal large language models (MLLMs), 3D reconstruction, streaming spatial reasoning, prediction heads，关联代码仓 h-embodvis/uspace。
- **工程评估**：附带开源代码仓。

#### 9. [RSIBench：AI Agent 可以改进自己的装备吗？](https://arxiv.org/abs/2612.41450)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ▲ 193 upvotes · E1_research_paper
- **概述**：基准测试测试语言模型代理是否可以递归地修改自己的工具，以及这些改进是否可以推广到保留的任务，从而揭示模型依赖和不均匀的迁移。
- **核心与特点**：特点：标签 recursive self-improvement, agent harnesses, language models, model weights，关联代码仓 agentexams/rsibench。
- **工程评估**：附带开源代码仓。

#### 10. [角度调度 μ 介子：用显式调度代替隐式阶跃衰减](https://arxiv.org/abs/2612.34357)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ▲ 55 upvotes · E1_research_paper
- **概述**：角度调度 Muon 用显式角度步长计划取代了 Muon 的隐式步长衰减，该计划相对于当前权重规范缩放更新，以最小的代价改进语言建模和图像分类。
- **核心与特点**：特点：标签 Muon, orthogonalized momentum, matrix update, learning rate，关联代码仓 amap-ml/asm。
- **工程评估**：附带开源代码仓。

#### 11. [CRANE：使用 VLM 代理、一台腕式摄像头和每个对象一次演示的免培训机器人操作](https://arxiv.org/abs/2612.42946)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 视觉、多模态与语音 / AI Agent 与 AI 编程工程` · `远期风向` · 频道匹配 100 · E1_research_paper · 🏭 制造 `83`
- **概述**：视觉-语言-动作（VLA）模型可以通过文本提示执行许多操作任务，但它们需要大量的演示数据集并针对每个机器人和设置进行微调。
- **核心与特点**：
  - 当机器人、摄像机位置或场景发生变化时，它们通常会变得脆弱。
  - 该线束将联合级控制隐藏在一小组高级功能后面。
  - 由于没有针对特定场景学习任何内容，因此系统可以移动到新位置或转移到另一个机器人，而无需重新训练。
- **工程评估**：制造 / 物理 AI 相关（83 分）。

#### 12. [限制令牌分歧以解锁大型语言模型的稳定强化学习](https://arxiv.org/abs/2612.42394)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `远期风向` · 频道匹配 91 · E1_research_paper
- **概述**：与可验证奖励解耦的强化学习 (RLVR) 依赖于单独的推理和训练引擎，尽管共享相同的权重，但由于浮点……。
- **核心与特点**：
  - 由此产生的重要性抽样腐败会破坏政策梯度训练的稳定性，特别是对于专家混合（MoE）模型。
  - 我们首先检查 IcePop，这是一个 Token 级比率掩码，它消除了推理和训练概率之间的极端差异，并且……
  - 然后我们提出 KPop，它用对称二元 KL 散度准则代替固定比率窗口。

#### 13. [future-agi/omega](https://github.com/future-agi/omega)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 7,294 · E2_early_breakout
- **概述**：用于长期运行、自我改进的自主 AI Agent 与 Agent 团队的下一代开源框架 (Apache-2.0)。
- **核心与特点**：
  - 许多 Agent 框架都是围绕单个请求和响应构建的：您提示，代理回答，然后流程结束。
  - 替身模型无需网络调用即可应答；在您的 Agent 中使用真实模型，例如 openai:gpt-6.3-astra。
  - LoCoMo10（1,986 个 Q，类别 1-5）：98.64% J1 / 96.17% J2（类别 5 弃权率 94.62%；内部评估，未经独立验证）。

#### 14. [Skydive Duo：桥接，不要吞咽——用于无漂移多模态和全双工语音的可微潜在桥接](https://arxiv.org/abs/2612.27098)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `远期风向` · ▲ 14 upvotes · E1_research_paper
- **概述**：它决定了大型语言模型 (LLM) 如何感知、推理和作用于连续的感官流，而不牺牲训练后的智能。
- **核心与特点**：
  - 然而，流行的设计要么迫使大语言模型(LLM)通过会降低推理能力的强力对齐方式吞噬原始代币，要么链式冻结模型……
  - 观察到冻结的线性层反向传播精确的输入激活梯度，而并发的听和说共享一个……
  - 在冻结的 27B 和 313B 专家混合 (MoE) 主干中，它更新了不到 1% 的参数，文本路径漂移为零，实时速度提高了 4.30 倍…
- **工程评估**：附带开源代码仓。

#### 15. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 41,342 · community +10 pts · 共振×2 · E2_early_breakout
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 在使用 12 个 AI 模型对早期版本进行的测试中，Sculta 脚本在 3 次尝试内通过了 95.5% 的任务，而 Blender 的 Python 则为 79.1%……
  - 连接 AI Agent，包括无需访问互联网的沙箱
- **工程评估**：跨 2 个平台讨论。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 268 条 · 精选 Top 5）

#### 1. [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +1564.3/天 (实测26h)
- **概述**：dsh-go — DeepSeek Harness Claude Code Codex Antigravity等 Agent 装进口袋：手机本机运行。
- **核心与特点**：
  - 也能遥控你的电脑。
- **工程评估**：跨 2 个平台讨论。

#### 2. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · 零净增长 (实测26h)
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 3. [Tell HN：OpenAI 也在削弱他们的模型，即使有了 Daybreak](https://news.ycombinator.com/item?id=51027707)
- **信号指标**：热度 `99.5` · 分级 `持续跟踪` · +0.9/天 (实测26h)
- **概述**：今天我一直在做一个有趣的、以圣诞节为主题的迷你CTF：另外，我有Daybreak Blue的访问权限，我想我应该测试一下人择化的enshittification是否具有传染性。
- **核心与特点**：
  - 热评：你好！我在 OpenAI 从事网络安全工作，我们最近对保障措施进行了一些更改，特别是在密码学方面，其中一些保障措施仍然适用……
  - 热评：我在使用 6.3-Astra 时遇到了强烈拒绝，并出现以下提示：客户报告间歇性崩溃（可能需要几个小时才能重现）在此…
  - 热评：记得 SETI@home、Folding@home 等。是时候带上 AI@home 并训练一个 mofo 模型供大家使用。

#### 4. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.9` · 分级 `重点评估` · +643.6/天 (实测26h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 5. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `91.4` · 分级 `重点评估` · +68.1/天 (实测26h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 🤖 AI Agent 与 AI 编程工程（匹配 246 条 · 精选 Top 5）

#### 1. [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +1564.3/天 (实测26h)
- **概述**：dsh-go — DeepSeek Harness Claude Code Codex Antigravity等 Agent 装进口袋：手机本机运行。
- **核心与特点**：
  - 也能遥控你的电脑。
- **工程评估**：跨 2 个平台讨论。

#### 2. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · 零净增长 (实测26h)
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 3. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.9` · 分级 `重点评估` · +643.6/天 (实测26h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 4. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.5` · 分级 `重点评估` · +2963.5/天 (实测26h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

#### 5. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +403.9/天 (实测26h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 👁️ 视觉、多模态与语音（匹配 125 条 · 精选 Top 5）

#### 1. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `91.4` · 分级 `重点评估` · +68.1/天 (实测26h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 2. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.7` · 分级 `重点评估` · +662.3/天 (实测26h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 使用 Claude Code、Codex 或 HyperFrames Studio 应用程序编辑您的素材、创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 3. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +153.0/天 (实测26h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 4. [inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **信号指标**：热度 `85.2` · 分级 `重点评估` · +57.8/天 (实测26h)
- **概述**：推进高效代理智能的能力-安全前沿。
- **核心与特点**：
  - 温度=1.0，top_p=0.95，top_k=20
  - 技术报告（PDF）
  - 在 VisBrowse 上，这两个模型提高了 5.4 和 8.3 个百分点，同时生成的代币分别减少了 61.7% 和 81.4%。

#### 5. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `83.4` · 分级 `重点评估` · +169.8/天 (实测26h)
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 3 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 85 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `81.8` · 分级 `重点评估` · +83.0/天 (实测26h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 2. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `重点评估` · +49.4/天 (实测26h)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 3. [baidu-baige/LoongSage：轻量易用的大模型强化学习框架](https://hellogithub.com/repository/79535c08dcab4a818765f2ddfe133e6f)
- **信号指标**：热度 `76.0` · 分级 `持续跟踪` · +2.0/天 (实测26h)
- **概述**：面向前沿大语言模型(LLM)的生产级、高效 Agentic RL 框架，具有经过验证的配方。
- **核心与特点**：
  - 这有效地消除了减慢全局训练速度的长尾请求，在我们的实验中将吞吐量提高了 39%。
  - \[2026年12月\]增加了对Qwen4-35B-A3B的支持；请参阅conf/qwen4_35b_a3b/中的 DAPO 和 SWE 食谱！
  - \[2026-10\] 添加了对 DeepSeek-V4.1-Flash 的 QAT 支持和新的 RLCD2 配方！

#### 4. [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)
- **信号指标**：热度 `73.7` · 分级 `持续跟踪` · +75.6/天 (实测26h)
- **概述**：采用纯 x86-64 NASM 和手工组装的 NVIDIA Ampere SASS 编写的自我进化的 Ring-0 AI 操作系统和 GPU 推理引擎。
- **核心与特点**：
  - 裸机 UEFI Ring-0 自进化 AI 操作系统，在纯 x86-64 NASM 和 SM86 SASS 中的单个 RTX 3090 上运行 Qwen4-35B-A3B（150 tok/s，22 中 64K ctx）
  - 内置 Tiny C 编译器和 RAM-FS：编译标准 C 子集（canvas API）
  - 交互式操作系统控件、斜杠命令和模型工具（在 00-engine/baremetal/os/ 中验证）

#### 5. [Sauers/daughter-eim1](https://huggingface.co/Sauers/daughter-eim1)
- **信号指标**：热度 `67.4` · 分级 `持续跟踪` · +38.2/天 (实测26h)
- **概述**：OpenAI 的报告《EIM1 中的令人惊讶的代理行为》中描述的小型中文诗歌模型。
- **核心与特点**：
  - 在 1,800 个位置上，包括比上下文长的文本，其对数概率与原始代码最多相差 6e-7。
  - 端口和这张卡都是6。
  - 权重从 OpenAI 公共诗歌采样器的 HTML 中原封不动地解压出来

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 105 条 · 精选 Top 5）

#### 1. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `91.4` · 分级 `重点评估` · +68.1/天 (实测26h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 2. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +153.0/天 (实测26h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 3. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `83.3` · 分级 `重点评估` · +102.6/天 (实测26h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 2 个同源量化变体。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `83.1` · 分级 `重点评估` · +111.9/天 (实测26h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- **信号指标**：热度 `78.7` · 分级 `重点评估` · +491.6/天 (实测26h)
- **概述**：tinyasr 是一个轻量级语音识别库和量化 INT4 模型（带有相应的 float32 检查点）的集合，带来有竞争力的多语言 ASR…。
- **核心与特点**：
  - 快速设备端推理：Samsung Galaxy Z Fold7 上约为 39× 实时，Apple Silicon（M5 Pro，4 线程）上约为 120× 实时…
  - GitHub 开源仓库（Rust / C API / WebAssembly）
  - 完整基准

#### 🗄️ 数据工程、数据库与知识检索（匹配 62 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +403.9/天 (实测26h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `83.1` · 分级 `重点评估` · +163.2/天 (实测26h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.6` · 分级 `重点评估` · +430.0/天 (实测26h)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 4. [Graphicle-AI/graphicle](https://github.com/Graphicle-AI/graphicle)
- **信号指标**：热度 `58.4` · 分级 `持续跟踪` · +1.9/天 (实测26h)
- **概述**：Graphify，移植到 Rust。
- **核心与特点**：
  - 在一个 Rust 程序中为您的编程 Agent 提供代码图和内存。
  - 适用于 Claude Code、Codex、Cursor 和任何 MCP 客户端。
  - 引用预算的背景。图形上下文和 MCP 工具返回摘录及其来源，而不调用模型。

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `58.0` · 分级 `持续跟踪` · +15.9/天 (实测26h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - AI 构建者之夜 – 2026 年 11 月 9 日
  - ClickHouse ClubHouse - 亚特兰大 – 2026 年 11 月 10 日
  - AprèsKube SLC：键盘和按键 – 2026 年 11 月 11 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 211 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.9` · 分级 `重点评估` · +643.6/天 (实测26h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.5` · 分级 `重点评估` · +2963.5/天 (实测26h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

#### 3. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +403.9/天 (实测26h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 4. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.6` · 分级 `重点评估` · +118.5/天 (实测26h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

#### 5. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.7` · 分级 `重点评估` · +662.3/天 (实测26h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 使用 Claude Code、Codex 或 HyperFrames Studio 应用程序编辑您的素材、创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 71 条 · 精选 Top 5）

#### 1. [FermionResearch/Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)
- **信号指标**：制造相关 `23` · 热度 `69.9` · 分级 `重点评估` · +88.6/天 (实测26h)
- **概述**：Neutrino-2 是一个具有 264 亿参数的循环架构推理模型，由 Fermion Research 压缩 10.87 倍至 4.80 GB。
- **核心与特点**：
  - 大小：4.80 GB，比 52.14 GB 16 位权重小 10.87 倍，比官方 19.53 GB 版本小 4.07 倍。
  - 在同一台笔记本电脑上，速度比 Bonsai 2.5 27B 快 6 倍以上。
  - 无风扇 16 GB MacBook Air (M5)：超过 100 tok/s。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 1 个同源量化变体。

#### 2. [KingNish/Chotu-TTS-v0.3](https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- **信号指标**：制造相关 `38` · 热度 `68.1` · 分级 `持续跟踪` · +28.9/天 (实测26h)
- **概述**：代码、示例和培训：github.com/KingNish24/chotu-tts。
- **核心与特点**：
  - v0.3 架构详细信息（792,489 参数·ONNX Opset 17·24 kHz）
  - FFT 安全 INT8 量化 + ORT 图形优化：在单个低于 1 MB ONNX 文件内保留声码器相位精度。
  - 紧凑型流式 FFT 声码器：内置 n_fft=512、n_bins=257、ola_tail=212、精确的 COLA sqrt-Tukey 窗口和 14 KB radix-16x32…

#### 3. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **信号指标**：热度 `60.3` · 分级 `重点评估` · +236.9/天 (实测26h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 4. [说话、计划、切换：针对不断变化的用户意图采取行动的基准和交互式代理运行框架](https://arxiv.org/abs/2612.37610)
- **信号指标**：制造相关 `60` · 热度 `58.4` · 分级 `重点评估` · 增速待积累 (unknown)
- **概述**：Talk2Switch 和 SHINE 让机器人在不重置环境的情况下响应口头任务修订，利用共享场景记忆和自我改进来提高指令和交互的成功率。
- **核心与特点**：特点：标签 vision-language-action (VLA), task-switching, audio-conditioned robotic systems, LIBERO-Goal-Switch。
- **工程评估**：制造 / 物理 AI 相关（60 分）。

#### 5. [78/xiaozhi-esp32](https://github.com/78/xiaozhi-esp32)
- **信号指标**：制造相关 `8` · 热度 `55.7` · 分级 `持续跟踪` · +81.0/天 (实测50h)
- **概述**：小智AI·智能硬件实时语音多模态 AI 交互系统——开源ESP32实现及开放协议（同伴、AI 玩具、智能设备、MCP）\|…。
- **核心与特点**：
  - 开源项目 · 主力语言 C++

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `正常` | 71 | 12423 | 71 papers (5 cats) |
| `devto` | `devto` | `部分成功` | 29 | 1118 | rust: HTTP 429 |
| `discourse_forums` | `community` | `正常` | 32 | 309 | 32 topics across 4 tech forums |
| `external_hotlist` | `community` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `github_rising` | `github` | `正常` | 203 | 7617 | 203 rising repos |
| `github_trending` | `github` | `正常` | 173 | 9350 | 173 repos across 13 pages |
| `hackernews` | `hackernews` | `正常` | 96 | 1790 | 96 HN stories |
| `hellogithub` | `community` | `正常` | 20 | 2295 | 20 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `正常` | 80 | 255 | 80 models |
| `huggingface_papers` | `huggingface` | `正常` | 40 | 327 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `正常` | 30 | 254 | 30 spaces |
| `lobsters` | `lobsters` | `正常` | 20 | 510 | 20 Lobsters stories |
| `reddit` | `reddit` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `rss_feeds` | `rss` | `正常` | 288 | 7225 | 288 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `正常` | 18 | 218 | 18 V2EX tech topics |
| `x` | `x` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
