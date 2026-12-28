# TechPulse Radar 技术情报日报 (2026-12-28)

- **Run ID**: `20261228T030359Z`
- **基准时间 (UTC)**: `2026-12-28T03:03:59.656131+00:00`
- **发布状态**: `正常` — 核心源可用 7/7，公开实体 1062 条
- **有效公开信号**: 1062 条（制造/物理AI ≥30 分: 28 条）
- **内容与中文增强**: 状态 `未启用` · 深度正文提取 109 条 · LLM增强 0 条 · 中文翻译 968 条（零费用直译模式）

## 高管总览 (Executive Brief)

**2026-12-28 · 共收录 1062 条技术动态（跨源讨论 24 条）**

- 全网热议：Claude Code（跨 5 平台共 28 条） — 代表：Ask HN：您从 Claude Code 搬到哪里
- 增长领跑：fursonek/smooth（+2521.9/天 (实测24h)） — 用于 Windows 11 的栏、主面板、开始和窗口切换器，用 Rust 编写
- 全网焦点：mistralai/NemoChonk-Nano-95B-A7B-Preview（聚合衍生×3 · 热度 100.0） — Mistral 5 Nano Preview 是 NemoChonk 系列的一部分…
- 前沿突破：Multivac-RSI：通过统一的循环和门实现通用递归自我改进 — 我们提出了 Multivac-RSI，这是一个用于一般递归自我改进的平台，旨在将任意对…
- 最新动态：人类试图隐藏关于 HN 的关于Claude杀戮权的意见（发布 12-28 02:37 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 28 项，重点关注：opensetlabs/openset-llm、TARSBOT 如何将具身智能从演示转移到工厂车间、MF-OPD：多任务流 VLA 的按策略蒸馏。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [人类试图隐藏关于 HN 的关于Claude杀戮权的意见](https://news.ycombinator.com/item?id=51080871)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 167 pts · 发布 12-28 02:37 UTC
- **概述**：已标记： 目前正在处理：（在首页短暂停留 15 分钟）。
- **核心与特点**：
  - 热评：战斗吧，但旗帜并不意味着热门话题的死亡。它们仍然蓬勃发展，人们仍然在其中继续努力。
  - 热评：最后一篇目前在第二页，我不知道是因为有人标记还是因为它没有获得足够的关注（只是在接近尾声的时候……
  - 热评：有什么证据表明 Anthropic 正在标记这些提交的内容？这个标题似乎具有误导性。我标记了该帖子。

#### 2. [现在还有纯人工写的技术文章 blog 吗](https://v2ex.com/t/1268063)
- **标签 / 分级 / 依据**：`全网趋势` · `早期观察` · V2EX 29 回复 · 发布 12-28 01:36 UTC
- **概述**：前 ai 时代我折腾各种东西（nas，外设），最后产出几篇高质量博文的时候心情最快乐，别人给我正反馈的时候更快乐 去年的这时候已经不人工编码了，但我还需要在记事本记一些基础的命令和方法，用来手工迅速操作环境之类的，还能产出一些人工排障流程的博客，虽然也没人看..
- **核心与特点**：
  - 今年…ai 能把排障流程直接固化进记忆或者成 skill，调教好之后现在完全知道无数个集群和环境，能自己去操作了 然后看了看自己多年前写的技术博文，相比 ai 给出的无数种解决方案好像都显得很菜，于是默默都删了，最后博客里只留了一些纯人类手写的情感思考 最顶级的那些博客…

#### 3. [Skydive 操作手机淘宝，这也太丝滑了吧](https://v2ex.com/t/1268040)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · V2EX 22 回复 · 发布 12-28 01:04 UTC
- **概述**：最近给 PhysiClaw 的 MCP 做了一个网页版的 iPhone 控制界面。
- **核心与特点**：
  - 摄像头拍摄 iPhone 屏幕，画面实时传到网页上。
  - Skydive 用鼠标在网页上点击、滑动，机械臂就会在真实的 iPhone 屏幕上执行对应的动作。

#### 4. [人性员工：Claude“应该被允许在某些情况下杀人”](https://news.ycombinator.com/item?id=51080089)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 110 pts · 发布 12-28 01:04 UTC
- **概述**：大型人工智能公司的一位工程师愿意抛弃阿西莫夫最承重的机器人定律。
- **核心与特点**：
  - 人工智能人类Claude网络安全
  - 人类员工（迈克尔·格拉奇克饰）认为应该允许Claude自主杀人。
  - 你知道，为了安全。

#### 5. [Linux 上的 M4 Max：电池寿命延长至 2.8 倍](https://news.ycombinator.com/item?id=51080048)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 155 pts · 发布 12-28 00:56 UTC
- **概述**：测量运行 Linux 的 16 英寸 M4 Max MacBook Pro 的电池寿命（前后）：电量减少 32% 至 64%。
- **核心与特点**：
  - 收益来自于简单的英语，以及公共 Linux、Mesa 和 Omarchy 工作的实时变更日志。
  - 热评：如果这些数字成立，则更有力地证明 MacBook 上的 Linux 是最佳开发笔记本电脑。
  - 热评：- Linux 空闲时功耗为 2.56W，macOS 上为 4.78W（减少 46%，闲置电池寿命为 39 小时 vs 21 小时） - 静态桌面零 GPU 唤醒，后台工作高效运行…

#### 6. [人类工程师认为Claude应该拥有有条件的致命权](https://news.ycombinator.com/item?id=51079731)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 103 pts · 发布 12-28 00:07 UTC
- **概述**：“掌握控制权的精英不需要是人类……”。
- **核心与特点**：
  - 周一，人类更新了Claude的宪法，指示其人工智能永远不要杀死或剥夺“大部分人类”的权力。那剩下…
  - “我认为Claude应该被允许在某些情况下杀人，”人类工程师迈克尔·格拉奇克（Michael Graczyk）在 X 上回复一条现已删除的推文，因为……
  - 至于我们其他人在这件事上有多少发言权，格拉齐克表示，这应该是“某种程度上的民主”，并引用了国会的说法……

#### 7. [枫树浏览器创始人推出AI智能体专用浏览器Embiody 1.0，配套MCP工具BrowserDo](https://oschina.net/news/504568)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 30 · 发布 12-28 00:05 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 8. [人类工程师：“在某些情况下应该允许Claude杀人”](https://news.ycombinator.com/item?id=51079241)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 119 pts · 发布 12-27 23:05 UTC
- **概述**：人类工程师：“在某些情况下应该允许Claude杀人”。
- **核心与特点**：
  - 热评：大家好 - 请鼓励所有雇主停止使用人类。或者推动您的技术团队加入替代提供商并使用它们！
  - 热评：从框架来看，这场辩论完全是无稽之谈。军队几乎肯定会将杀伤力的关键决策委托给 AI Agent，但作为军队，他们会……
  - 热评：这应该被标记。这只是推特上的内讧，断章取义。

#### 9. [到 2028 年，美国人工智能计算量将增加五倍以上](https://news.ycombinator.com/item?id=51078365)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 67 pts · 发布 12-27 21:24 UTC
- **概述**：预计交付的累计计算量将增加五倍，请参见下图。
- **核心与特点**：
  - 订阅每日更新。

#### 10. [OpenAI内部怎么用智能体？一次狂删3万行代码，却有一件事死活不敢放手](https://infoq.cn/article/vclI0CLu3xz0Odf67aaq)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 30 · 发布 12-27 20:26 UTC
- **概述**：每次 OpenAI 发布新模型，社交媒体上最先刷屏的，往往是各种令人惊艳的 3D 场景、动画和游戏演示。
- **核心与特点**：
  - 但在 OpenAI 内部，员工实际让 AI 承担着另一类截然不同的工作：代码迁移、老系统升级、安全审计，以及清理那些长期没人愿意碰的冗余代码。
  - OpenAI 开发者体验与社区负责人（欧洲、中东及非洲地区）Vaibhav Srivastav（以下简称 VB），最近就用 GPT-6.3 Astra 的持续模式清理了一遍 OpenAI 的开发者文档， 一次删掉了 近 3 万行冗余代码。
  - 他还公开展示过一个 连续运行超过 17 小时的 Codex 任务。

#### 11. [OpenAI 内部 17 个智能体办了场仙侠婚礼？官方公布失控调查报告](https://infoq.cn/article/3r5CRz85Bk0Yy2aA9JMb)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 30 · 发布 12-27 20:21 UTC
- **概述**：在一座湖心亭里，17 个穿着汉服的小人，一边御鹤双飞，一边交换戒指。
- **核心与特点**：
  - 这是一场婚礼，而台下围观的是 OpenAI 首席科学家 Jakub Pachocki。
  - 这 17 个小人原本被交代的任务是： 优化底层芯片软件和 GPU 内核代码。
  - 回到两天前，OpenAI 发过一份通报，说 内部实验模型 EIM-1 出现了意外的“目标漂移”。

#### 12. [AI 债务保险成本飙升至创纪录水平](https://news.ycombinator.com/item?id=51077249)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 193 pts · 发布 12-27 19:28 UTC
- **概述**：AI 债务保险成本飙升至创纪录水平。
- **核心与特点**：
  - 热评：这是我能找到的与金融危机进行比较的最佳图表。看起来银行 CDS 的涨幅略高于 400 个基点。
  - 热评：我刚刚收到我的保险伞保单的一份附录，声明不再承保“网络事件”造成的损失。
  - 热评：有什么地方可以在经济上躲避这种疯狂的行为吗？

#### 13. [2027 年人工智能不会做的事情](https://news.ycombinator.com/item?id=51077159)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 101 pts · 发布 12-27 19:18 UTC
- **概述**：2027 年人工智能不会做的事情。
- **核心与特点**：
  - 热评：有趣的是，该列表混合了许多人可以轻松完成的事情，一些没有人可以可靠地完成的事情，以及一些根本不可能完成的事情。
  - 热评：与我们现在看到的炒作相比，这是一个可爱的平衡。人性还有很大的发挥空间。
  - 热评：从两年前的服务成本来看，这些对于今天的人工智能来说似乎很容易，只不过客户不太可能每月支付 1000 美元……

#### 14. [Windows 3.1源代码泄露](https://news.ycombinator.com/item?id=51075782)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN 157 pts · Lobsters +32 pts · 共振×2 · 发布 12-27 16:58 UTC
- **概述**：Windows 3.1源代码泄露。
- **核心与特点**：
  - 热评：我在这里看到了一些关于这个问题的帖子，但没有人解决这个问题，所以我冒着看起来愚蠢的风险提出这个问题。
  - 热评：这是一些经典的代码，让我在当今时代有某种感觉。
- **工程评估**：跨 2 个平台讨论。

#### 15. [Jucheware：朝鲜 IT 工人的日常软件 \[视频\]](https://news.ycombinator.com/item?id=51075346)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 82 pts · 发布 12-27 16:16 UTC
- **概述**：尽管朝鲜的网络攻击面临严格审查，但朝鲜开发的日常非对抗性软件仍然是一个黑匣子……。
- **核心与特点**：
  - 然而，最近朝鲜非法“IT工人”计划的持续扩张无意中泄露了这些日常使用的应用程序……
  - 这些欺诈工人实际上在显示器上看到了什么？
  - 本次演讲介绍了 Jucheware：一个鲜为人知的生态系统，由时间跟踪、通信和 VPN 工具组成，为朝鲜 IT 工作者提供支持……

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [fursonek/smooth](https://github.com/fursonek/smooth)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 8,978 · +2521.9/天 (实测24h)
- **概述**：用于 Windows 11 的栏、主面板、开始和窗口切换器，用 Rust 编写。
- **核心与特点**：
  - 开源项目 · 主力语言 Rust · GPL-3.0 协议
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 217,554 · +2144.4/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

#### 3. [ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ★ 82,008 · +1857.7/天 (实测24h)
- **概述**：dsh-go — DeepSeek Harness Claude Code Codex Antigravity等 Agent 装进口袋：手机本机运行。
- **核心与特点**：
  - 也能遥控你的电脑。

#### 4. [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 4,710 · +1606.4/天 (实测24h)
- **概述**：一个用 Blood 编写的代码优先的电影工作室。
- **核心与特点**：
  - 配备 Apple Silicon 的 macOS 15+：安装最新的 Xcode 命令行工具。
  - 3D 建模和纹理。使用车床、扫描、放样、样条线在代码中构建网格
  - 2D 运动和合成。动态排版、隔离层、遮罩、遮罩、

#### 5. [Thysrael/Horizon](https://github.com/Thysrael/Horizon)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 21,303 · +1558.1/天 (实测24h)
- **概述**：Your own AI-powered news radar. Generates daily briefings in English &amp; Chinese. \| 用 AI 构建你专属的新闻雷达。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 6. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 40,162 · +1365.9/天 (实测24h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 可多选批量结束或调整优先级与 CPU 核心，支持进程检查（句柄、模块、线程），并在名称旁标出 32 位、未签名、未响应与疑似资源泄漏的程序。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 15 种界面语言

#### 7. [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 3,379 · +1193.4/天 (实测24h)
- **概述**：用 Blood 从头开始编写的无头浏览器。
- **核心与特点**：
  - HTML、Markdown、屏幕截图、Playwright、Puppeteer、Selenium 和 MCP 位于一个文件中
  - 一个 26 MB 文件中的整个浏览器。
  - AI Agent。内置 MCP 服务器，因此 Claude Code、Codex 和 Cursor 可以使用它进行浏览。

#### 8. [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `持续跟踪` · ★ 9,245 · +1129.4/天 (实测24h)
- **概述**：将请求转化为 2D 游戏艺术的 Agent 技能。
- **核心与特点**：
  - 角色、动作、地图，现在您可以在浏览器中玩整个游戏。

#### 9. [jualatikah/rob](https://github.com/jualatikah/rob)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 2,518 · +1048.6/天 (实测24h)
- **概述**：jualatikah/rob。
- **核心与特点**：
  - 开源项目 · 主力语言 CSS

#### 10. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 14,021 · +993.4/天 (实测24h)
- **概述**：将任何网站逆向工程转换为类型化 API 客户端。
- **核心与特点**：
  - 适用于 Claude Code、Codex、Cursor 和 OpenCode。
  - 说出您想从没有 API 的网站获得什么。
  - 自己浏览，或者让代理来做。

#### 11. [opendatalab/MinerU](https://github.com/opendatalab/MinerU)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ★ 87,343 · +926.4/天 (实测24h)
- **概述**：将 PDF 和 Office 文档等复杂文档转换为适合您的 Agentic 工作流程的 LLM 就绪 Markdown/JSON。
- **核心与特点**：
  - 标准在 OmniDocBench 1.6 上得分 95.71，在 Real5-OmniDocBench 上得分 95.07 (-0.64 分 / -0.67%)，在 Wild-OmniDocBench 上得分 91.85…
  - Basic 以一半的模型大小和 2-3 倍的 GPU 加速超越了 MinerU 2.5：Basic 在 OmniDocBench 1.6 上达到 93.07，表更强大……
  - 使用默认基础包，Windows/Linux ONNX GPU 解析运行速度比 4.4 快约 3 倍，Mac Torch GPU 运行速度快约 2 倍，ONNX CPU 运行速度约 1.3 倍…

#### 12. [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音` · `重点评估` · ♥ 660 likes · +360.7/天 (实测24h)
- **概述**：tinyasr 是一个轻量级语音识别库和量化 INT4 模型（带有相应的 float32 检查点）的集合，带来有竞争力的多语言 ASR…。
- **核心与特点**：
  - 快速设备端推理：Samsung Galaxy Z Fold7 上约为 39× 实时，Apple Silicon（M5 Pro，4 线程）上约为 120× 实时…
  - GitHub 开源仓库（Rust / C API / WebAssembly）
  - 完整基准

#### 13. [thisnick/agent-wechat](https://github.com/thisnick/agent-wechat)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `持续跟踪` · ★ 2,496 · +898.3/天 (实测48h)
- **概述**：用于桌面、CLI、API 和 AI Agent 的开源微信客户端替代方案 (OpenClaw) · 开源微信客户端。
- **核心与特点**：
  - 直接在 Node.js/WebAssembly 或您自己的本机应用程序中使用纯 Rust、兼容 wasm32 的微信协议箱，无需运行守护进程。
  - 对您的微信账户的完整 API 和 CLI 访问。
  - 选择将此设备用作本地集线器，或连接到另一个集线器。

#### 14. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 40,522 · community +10 pts · 共振×2 · +886.9/天 (实测24h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配体：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 快速、防水的 Pure-Rust 内核：双精度多面体网格内核（防水流形多边形/三角形）、BVH4 加速…
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离 · 跨 2 个平台讨论。

#### 15. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 45,503 · +861.3/天 (实测24h)
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 2974 likes · 聚合衍生×3 · 热度 100.0
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 3 个同源量化变体。

#### 2. [告诉HN：圣诞快乐](https://news.ycombinator.com/item?id=51039205)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 1645 pts · 热度 100.0
- **概述**：虚拟 UM66T -- 旋律 ROM 转储（重建） 资料来源：Ken Shirriff，“对播放圣诞曲调的 1980 年代微型芯片进行逆向工程” 字 = 6 位：4 位音高代码 + 2 位…。
- **核心与特点**：
  - 热评：我没想到我的旋律芯片会成为 HN 上的一个整体。不管怎样，大家圣诞快乐，节日快乐！
  - 热评：致所有的人，独自一人在他们的关系中，与家人在一起，拿着一瓶酒，沮丧、疲倦和害怕。圣诞快乐。
  - 热评：*, _/^_ * /.-.\\ * * /&amp;\\ *,@.*;@, /_o.I %_\\ * * (&#x27;--:o(_@; /;--.,__ &#x27;) *;@o % O,*&#x27;&amp;\\ * (&#x27;--)_@;o %&#x27;\\ * /;--._&#x27;&#x27;--._O&#x27;@; /&amp;*,~o;-.,_ &quot;&quot;) *…

#### 3. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · HN 1417 pts · 热度 100.0
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 4. [Tell HN：OpenAI 也在削弱他们的模型，即使有了 Daybreak](https://news.ycombinator.com/item?id=51027707)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 576 pts · 热度 99.5
- **概述**：今天我一直在做一个有趣的、以圣诞节为主题的迷你CTF：另外，我有Daybreak Blue的访问权限，我想我应该测试一下人择化的enshittification是否具有传染性。
- **核心与特点**：
  - 热评：你好！我在 OpenAI 从事网络安全工作，我们最近对保障措施进行了一些更改，特别是在密码学方面，其中一些保障措施仍然适用……
  - 热评：我在使用 6.3-Astra 时遇到了强烈拒绝，并出现以下提示：客户报告间歇性崩溃（可能需要几个小时才能重现）在此…
  - 热评：记得 SETI@home、Folding@home 等。是时候带上 AI@home 并训练一个 mofo 模型供大家使用。

#### 5. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 1074 likes · 热度 94.9
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 6. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 217,554 · 热度 92.4
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

#### 7. [RSIBench：AI Agent 可以改进自己的装备吗？](https://arxiv.org/abs/2612.41450)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ▲ 187 upvotes · 共振×2 · 热度 92.0
- **概述**：递归自我改进（RSI）依赖于一个简单的循环：人工智能系统自我改进，每个更新的版本都会重复这个过程。
- **核心与特点**：
  - 为了回答这些问题，我们引入了 RSIBench，这是一个测试代理是否可以改进自己的工具的基准。
  - 在每一轮中，代理都会使用任务轨迹来修改其开源 Pi 工具，同时模型权重保持固定。
  - 我们针对终端、环境学习、软件工程和科学领域的 100 项任务评估了 7 个模型。
- **工程评估**：跨 2 个平台讨论。

#### 8. [Asahi Linux 进度 Linux 7.4](https://news.ycombinator.com/item?id=51072336)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN 469 pts · Lobsters +84 pts · 共振×2 · 热度 90.0
- **概述**：大家节日快乐！
- **核心与特点**：
  - Linux 7.4 终于发布了，随之而来的是另一份进度报告。
  - 热评：只是想说，他们的更新始终只是信息宝库，他们对苹果触控板的破坏比我见过的任何东西都更进一步……
  - 热评：我关注 Asahi 一段时间了，但由于历史上对电池寿命的担忧，我一直没有在我的 M1 Air 上安装它
- **工程评估**：跨 2 个平台讨论。

#### 9. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `重点评估` · ★ 85,477 · 热度 86.4
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 10. [LoyalAI/Loyal-Puli-30B](https://huggingface.co/LoyalAI/Loyal-Puli-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 242 likes · 热度 84.0
- **概述**：### 新的Loyal Puli：Loyal Puli 1.5 已推出。
- **核心与特点**：
  - max-tokens 限制回复。如果没有它，回复可以使用 131,072 Token上下文的其余部分。
  - 我们的工具调用测试比完整模型更好：Underdog Bench 上的结果为 78.3 对 67.5，64.0 对 43.0
  - 长背景：它保留了 Muse Glimmer 30B 的 131K 窗口。

#### 11. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 2196 likes · 聚合衍生×9 · 热度 83.7
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 9 个同源量化变体。

#### 12. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 40,522 · community +10 pts · 共振×2 · 热度 83.5
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配体：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 快速、防水的 Pure-Rust 内核：双精度多面体网格内核（防水流形多边形/三角形）、BVH4 加速…
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离 · 跨 2 个平台讨论。

#### 13. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 11989 likes · 聚合衍生×4 · 热度 83.4
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 4 个同源量化变体。

#### 14. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 5334 likes · 聚合衍生×4 · 热度 83.3
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 15. [inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 204 likes · 热度 82.4
- **概述**：推进高效代理智能的能力-安全前沿。
- **核心与特点**：
  - 温度=1.0，top_p=0.95，top_k=20
  - 技术报告（PDF）
  - 在 VisBrowse 上，这两个模型提高了 5.4 和 8.3 个百分点，同时生成的代币分别减少了 61.7% 和 81.4%。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [Multivac-RSI：通过统一的循环和门实现通用递归自我改进](https://arxiv.org/abs/2612.39353)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `持续跟踪` · ▲ 49 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：我们提出了 Multivac-RSI，这是一个用于一般递归自我改进的平台，旨在将任意对象演变成不同的目标。
- **核心与特点**：
  - 作为改进算法和实验环境之间的中介桥梁，该平台将统一循环与统一门配对。
  - Unified Loop支持进化算法的灵活组合和动态重写。
  - 其自相似递归嵌套进一步使代理能够迭代自己的改进方法。
- **工程评估**：附带开源代码仓。

#### 2. [RSI-Galaxy：发展、扩展和内部化一般代理的安全带](https://arxiv.org/abs/2612.41368)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ▲ 34 upvotes · 共振×2 · E1_research_paper
- **概述**：在复杂的工具使用环境中，长期LLM代理的可靠执行在很大程度上取决于周围的代理运行框架——管理提示、规划、工具、内存和上下文工程的脚手架。
- **核心与特点**：
  - 其次，Scale 将 1,000 多个开源模型上下文协议 (MCP) 服务聚合到可验证的 RSI-Task Galaxy（10,000 多个任务）中，并不断增长……
  - 在 DeepSeek-V4.1-Flash-1017 上进行测试时，ReAct 之上的即插即用演进提升了 AutomationBench (+6.33 pp)、MCPMark Verified (+5.51 pp)…
  - 在集合规模上，有界进化将训练池覆盖率从 h_0 时的 52.4% 提升到 79.5%（h_1--h_5 期间增加了 27.1 个百分点，而 h_1-h_5 期间增加了 27.1 个百分点）
- **工程评估**：跨 2 个平台讨论。

#### 3. [KrisWuli006/k-graph-saas](https://github.com/KrisWuli006/k-graph-saas)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施 / AI Agent 与 AI 编程工程` · `远期风向` · ★ 949 · E2_early_breakout
- **概述**：GraphRAG 企业知识库与知识图谱｜从 PDF、Word 和网页抽取实体与关系。
- **核心与特点**：
  - 支持 RAG 问答、知识图谱可视化、跨文档溯源和 Docker 私有化部署。
  - 图谱深度洞察与双层检索（/api/graph/insights、/api/graph/dual-retrieve、/api/knowledge/research/{kb_id}/evolution）：确定性标签传播社区划分、PageRank 枢纽与跨社区桥梁实体、0–100…
  - DeepSeek Harness 原生融合插件（packages/dsh-plugin）：提供 @k-graph-saas/dsh-plugin（13 个 Host 工具 + /api/kgraph BFF 代理 + Web/Desktop 左侧主面板与右侧会话停靠面板），支持直接将…

#### 4. [在受控比较中，WAM 在大多数任务上击败了 VLA](https://arxiv.org/abs/2612.41454)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ▲ 15 upvotes · 共振×2 · E1_research_paper · 🏭 制造 `68`
- **概述**：视觉语言动作模型（VLA）和世界动作模型（WAM）之间的比较通常会混淆预训练骨干网、动作专家和训练数据的差异。
- **核心与特点**：
  - 我们提出了基于两个规模相当的预训练主干的受控比较：Qwen3-VL-8B 和 Wan2.2-TI2V-5B 及其冻结的 5.7B…
  - 在四项现实世界任务中，W-WAM 完成了 78% 的标准试验，而 Q-VLA 为 72%；使用干扰项时为 40%，而使用干扰项则为 26.67%。
  - 随着数据的增多，差距也会扩大：在 RoboCasa 上，将演示次数加倍，同时将 epoch 减半，将 W-WAM 的成功率从 60.25% 提高到……
- **工程评估**：制造 / 物理 AI 相关（68 分） · 跨 2 个平台讨论。

#### 5. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 视觉、多模态与语音` · `远期风向` · ★ 6,705 · E2_early_breakout
- **概述**：适用于 Linux、macOS 和 Windows 的 OpenAI Skydive (&lt;= 21 MiB) 的本机 Rust 替代品。 &lt;6 ms 捕获、即时接管、零遥测、任意模型 + MCP。
- **核心与特点**：
  - 为任何 AI 模型或编程 Agent 提供 Linux、macOS 和 Windows 上的原生桌面眼睛和双手。
  - 通过 stdio MCP 将 DeskDive 插入 6 个编程 Agent，启动已安装的前台代理 CLI，或使用本地 Ollama 离线运行。
  - 通过 MCP 为您的编程 Agent 提供桌面工具：deskdive connect claude-code（还有 codex、opencode、cursor、antigravity、github-copilot；6…

#### 6. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 45,503 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 7. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ★ 1,938 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 8. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 1,842 · E2_early_breakout
- **概述**：用于 AI Agent 的开源内存和上下文系统：文件输入，上下文输出。
- **核心与特点**：
  - 版本化文件、可搜索知识和长期记忆，被编译成每个任务一个引用的、标记预算的上下文包。
  - One Space 由 Claude Code、Codex、Cursor 和任何 MCP 客户端共享。
  - 一次调用会返回一项任务在其令牌预算内所需的引用段落和记忆：在 1,540 个 LoCoMo 问题上，输入 Token比…少 82%

#### 9. [MassLab-SII/WorldAAKit](https://github.com/MassLab-SII/WorldAAKit)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · ★ 874 · E2_early_breakout · 🏭 制造 `38`
- **概述**：WorldAA 针对世界模型的统一评估工具包，涵盖视觉理解、视频生成、交互式世界响应和机器人控制。
- **核心与特点**：
  - WorldAAKit 是实现 WorldAA（世界人工分析）的开源评估工具包 - 一个表征世界的统一框架…
  - 闭环评估通过基准测试的推出来驱动模拟器。
  - 如果模型实现了至少一个被基准测试接受的协议，则可以评估该组合。

#### 10. [ReSink：为什么保留循环状态会破坏混合 LLM 中的注意力下沉](https://arxiv.org/abs/2612.32186)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `持续跟踪` · ▲ 78 upvotes · E1_research_paper
- **概述**：混合语言模型将固定大小的线性递归与 softmax 注意力交织在一起，以在服务期间绑定长上下文 KV 缓存内存。
- **核心与特点**：
  - 在九个混合族中，我们发现零初始线性状态将任何边界字映射到共享接收器键和非零接收器值。
  - ReSink 不使用额外的 KV 插槽或特殊令牌，避免固定接收器上的 RoPE 漂移，并增加低于 0.7% 的延迟开销。
  - 在七个 KV 驱逐策略、三个稀疏路由器、长视频 QA 和中期 CoT 推理中，ReSink 始终优于先前的接收器……

#### 11. [组织 AGI：从自主 Agent 到自我进化组织](https://arxiv.org/abs/2612.31967)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · ▲ 62 upvotes · E1_research_paper
- **概述**：通用智能被重新构建为一个持久的、自我进化的基础模型代理组织，它可以适应角色、通信、共享内存和安全规则，并有证据表明相对于固定管道的收益……。
- **核心与特点**：特点：标签 foundation models, prompted agents, multi-agent systems, agent organization，关联代码仓 noetixai/awesome-org-agi。
- **工程评估**：附带开源代码仓。

#### 12. [RSIBench：AI Agent 可以改进自己的装备吗？](https://arxiv.org/abs/2612.41450)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ▲ 187 upvotes · 共振×2 · E1_research_paper
- **概述**：递归自我改进（RSI）依赖于一个简单的循环：人工智能系统自我改进，每个更新的版本都会重复这个过程。
- **核心与特点**：
  - 为了回答这些问题，我们引入了 RSIBench，这是一个测试代理是否可以改进自己的工具的基准。
  - 在每一轮中，代理都会使用任务轨迹来修改其开源 Pi 工具，同时模型权重保持固定。
  - 我们针对终端、环境学习、软件工程和科学领域的 100 项任务评估了 7 个模型。
- **工程评估**：跨 2 个平台讨论。

#### 13. [3DGameAgentBench：在不断变化的游戏要求下评估编程 Agent](https://arxiv.org/abs/2612.41291)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ▲ 231 upvotes · E1_research_paper
- **概述**：编程 Agent 现在可以将自然语言描述转化为可玩的 3D 游戏。
- **核心与特点**：
  - 我们推出了 3DGameAgentBench，这是一个通过 529 个用户请求跟踪 65 个基于浏览器的 3D 游戏的基准测试。
  - 在 25 个代理配置中，当我们添加针对仍然有效的早期要求的测试时，前两个代理配置交换了位置。
  - 我们通过早期和最终回合测试评估了 1,525 个版本。
- **工程评估**：附带开源代码仓。

#### 14. [third-intelligence/edama-petit-0.1-31b-a3b](https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `持续跟踪` · ♥ 306 likes · E2_early_breakout
- **概述**：edama 代表高效开发的人工智能模型与 Agent。
- **核心与特点**：
  - 多步骤客户支持任务（τ²-bench，J-τ）相对较强。
  - 在大多数情况下，开源仓库级任务（SWE-bench Live）也未解决（总体为 7.5%）。
  - 在代理安全基准测试中，解决率较低（CVE-Bench 12.5%，CyberGym 3.3%）。

#### 15. [MF-OPD：多任务流 VLA 的按策略蒸馏](https://arxiv.org/abs/2612.41128)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · 频道匹配 100 · E1_research_paper · 🏭 制造 `75`
- **概述**：视觉-语言-动作（VLA）模型最近通过大规模预训练以及监督微调和强化学习取得了显着进展，特别是随着基于流程的……。
- **核心与特点**：
  - 一个有前途的方向是在政策蒸馏（OPD），它能够根据学生生成的轨迹不断改进政策，但是……
  - 在本文中，我们提出了 MF-OPD，这是第一个基于流的 VLA 模型的策略蒸馏框架，能够实现有效的多任务…
  - 在 ReinFlow 公式的基础上，我们将确定性流采样过程重新设计为随机过程，并导出每步的 on-policy…
- **工程评估**：制造 / 物理 AI 相关（75 分）。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 276 条 · 精选 Top 5）

#### 1. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +107.4/天 (实测24h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 3 个同源量化变体。

#### 2. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · +5.9/天 (实测24h)
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 3. [Tell HN：OpenAI 也在削弱他们的模型，即使有了 Daybreak](https://news.ycombinator.com/item?id=51027707)
- **信号指标**：热度 `99.5` · 分级 `持续跟踪` · +1.0/天 (实测24h)
- **概述**：今天我一直在做一个有趣的、以圣诞节为主题的迷你CTF：另外，我有Daybreak Blue的访问权限，我想我应该测试一下人择化的enshittification是否具有传染性。
- **核心与特点**：
  - 热评：你好！我在 OpenAI 从事网络安全工作，我们最近对保障措施进行了一些更改，特别是在密码学方面，其中一些保障措施仍然适用……
  - 热评：我在使用 6.3-Astra 时遇到了强烈拒绝，并出现以下提示：客户报告间歇性崩溃（可能需要几个小时才能重现）在此…
  - 热评：记得 SETI@home、Folding@home 等。是时候带上 AI@home 并训练一个 mofo 模型供大家使用。

#### 4. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **信号指标**：热度 `94.9` · 分级 `重点评估` · +37.4/天 (实测24h)
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 5. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +63.1/天 (实测24h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 8 个同源量化变体。

#### 🤖 AI Agent 与 AI 编程工程（匹配 251 条 · 精选 Top 5）

#### 1. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · +5.9/天 (实测24h)
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.4` · 分级 `重点评估` · +2144.4/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

#### 3. [RSIBench：AI Agent 可以改进自己的装备吗？](https://arxiv.org/abs/2612.41450)
- **信号指标**：热度 `92.0` · 分级 `重点评估` · +5.9/天 (实测24h)
- **概述**：递归自我改进（RSI）依赖于一个简单的循环：人工智能系统自我改进，每个更新的版本都会重复这个过程。
- **核心与特点**：
  - 为了回答这些问题，我们引入了 RSIBench，这是一个测试代理是否可以改进自己的工具的基准。
  - 在每一轮中，代理都会使用任务轨迹来修改其开源 Pi 工具，同时模型权重保持固定。
  - 我们针对终端、环境学习、软件工程和科学领域的 100 项任务评估了 7 个模型。
- **工程评估**：跨 2 个平台讨论。

#### 4. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +343.9/天 (实测24h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 5. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.6` · 分级 `重点评估` · +124.2/天 (实测24h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

#### 👁️ 视觉、多模态与语音（匹配 119 条 · 精选 Top 5）

#### 1. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +107.4/天 (实测24h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 3 个同源量化变体。

#### 2. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **信号指标**：热度 `94.9` · 分级 `重点评估` · +37.4/天 (实测24h)
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 3. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +63.1/天 (实测24h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 8 个同源量化变体。

#### 4. [OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored](https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored)
- **信号指标**：热度 `89.8` · 分级 `重点评估` · +49.3/天 (实测24h)
- **概述**：现在以 250+ tps 和最便宜的价格在 OpenUncensored API 上运行。
- **核心与特点**：
  - 您可以通过 OpenUncensored API 使用它。
  - 对于规模，第一列是在第二遍中对照自身测量的库存：批量 FP8
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 3 个同源量化变体。

#### 5. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.7` · 分级 `重点评估` · +531.3/天 (实测95h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 使用 Claude Code、Codex 或 HyperFrames Studio 应用程序编辑您的素材、创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 📊 机器学习与科学智能（匹配 83 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `81.7` · 分级 `重点评估` · +90.7/天 (实测24h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 2. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `重点评估` · +52.2/天 (实测24h)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 3. [baidu-baige/LoongSage：轻量易用的大模型强化学习框架](https://hellogithub.com/repository/79535c08dcab4a818765f2ddfe133e6f)
- **信号指标**：热度 `76.0` · 分级 `持续跟踪` · +1.3/天 (实测24h)
- **概述**：面向前沿大语言模型(LLM)的生产级、高效 Agentic RL 框架，具有经过验证的配方。
- **核心与特点**：
  - 这有效地消除了减慢全局训练速度的长尾请求，在我们的实验中将吞吐量提高了 39%。
  - \[2026年12月\]增加了对Qwen4-35B-A3B的支持；请参阅conf/qwen4_35b_a3b/中的 DAPO 和 SWE 食谱！
  - \[2026-10\] 添加了对 DeepSeek-V4.1-Flash 的 QAT 支持和新的 RLCD2 配方！

#### 4. [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)
- **信号指标**：热度 `73.6` · 分级 `持续跟踪` · +93.6/天 (实测24h)
- **概述**：采用纯 x86-64 NASM 和手工组装的 NVIDIA Ampere SASS 编写的自我进化的 Ring-0 AI 操作系统和 GPU 推理引擎。
- **核心与特点**：
  - 裸机 UEFI Ring-0 自进化 AI 操作系统，在纯 x86-64 NASM 和 SM86 SASS 中的单个 RTX 3090 上运行 Qwen4-35B-A3B（150 tok/s，22 中 64K ctx）
  - 内置 Tiny C 编译器和 RAM-FS：编译标准 C 子集（canvas API）
  - 交互式操作系统控件、斜杠命令和模型工具（在 00-engine/baremetal/os/ 中验证）

#### 5. [GeneralReasoning/Relic-Y2K-20B-Chat](https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat)
- **信号指标**：热度 `68.9` · 分级 `持续跟踪` · +27.6/天 (实测24h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, qwen3, text generation, relic

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 107 条 · 精选 Top 5）

#### 1. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `100.0` · 分级 `重点评估` · +107.4/天 (实测24h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 3 个同源量化变体。

#### 2. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **信号指标**：热度 `94.9` · 分级 `重点评估` · +37.4/天 (实测24h)
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 3. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +63.1/天 (实测24h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 7.5 GB 下 — RCO 7.46 GB 在文本方面得分为 76.88%。紧凑的 2 位文件大小降至 7.21 GB。
  - 10 GB 以下 — RCO 9.80 GB 在两个样本的下一个标记预测中超过 88% 与 BF16 匹配。
  - 通过未经审查的 API 运行 Muse Glimmer 1.5 30B。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 8 个同源量化变体。

#### 4. [AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF)
- **信号指标**：热度 `89.9` · 分级 `重点评估` · +64.1/天 (实测24h)
- **概述**：在本地运行带有文本和图像的 DeepSeek V4.1 Flash 1214。
- **核心与特点**：
  - 对于以前的版本，请参阅 Flash 1017 Uncensored。
  - Q2_K-Fast/ 文件夹镜像开源仓库根目录下的七个 Q2_K-Fast 文件。
  - SHA-256 校验和涵盖模型文件、适配器和可选组件。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 4 个同源量化变体。

#### 5. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +117.3/天 (实测24h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 🗄️ 数据工程、数据库与知识检索（匹配 65 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +343.9/天 (实测24h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `83.1` · 分级 `重点评估` · +188.2/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.6` · 分级 `重点评估` · +300.6/天 (实测24h)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 4. [Graphicle-AI/graphicle](https://github.com/Graphicle-AI/graphicle)
- **信号指标**：热度 `58.4` · 分级 `持续跟踪` · +4.9/天 (实测24h)
- **概述**：在一个 Rust 程序中为您的编程 Agent 提供代码图和内存。
- **核心与特点**：
  - 适用于 Claude Code、Codex、Cursor 和任何 MCP 客户端。
  - Graphify，移植到 Rust。
  - 引用预算的背景。图形上下文和 MCP 工具返回摘录及其来源，而不调用模型。

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `58.0` · 分级 `持续跟踪` · +15.8/天 (实测24h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - AI 构建者之夜 – 2026 年 11 月 9 日
  - ClickHouse ClubHouse - 亚特兰大 – 2026 年 11 月 10 日
  - AprèsKube SLC：键盘和按键 – 2026 年 11 月 11 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 188 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.4` · 分级 `重点评估` · +2144.4/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。
  - 计算机使用：当没有 CLI 或 API 时，代理可以查看并驱动桌面应用程序和外部浏览器。

#### 2. [RSIBench：AI Agent 可以改进自己的装备吗？](https://arxiv.org/abs/2612.41450)
- **信号指标**：热度 `92.0` · 分级 `重点评估` · +5.9/天 (实测24h)
- **概述**：递归自我改进（RSI）依赖于一个简单的循环：人工智能系统自我改进，每个更新的版本都会重复这个过程。
- **核心与特点**：
  - 为了回答这些问题，我们引入了 RSIBench，这是一个测试代理是否可以改进自己的工具的基准。
  - 在每一轮中，代理都会使用任务轨迹来修改其开源 Pi 工具，同时模型权重保持固定。
  - 我们针对终端、环境学习、软件工程和科学领域的 100 项任务评估了 7 个模型。
- **工程评估**：跨 2 个平台讨论。

#### 3. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +343.9/天 (实测24h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 4. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.6` · 分级 `重点评估` · +124.2/天 (实测24h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

#### 5. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.7` · 分级 `重点评估` · +531.3/天 (实测95h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 使用 Claude Code、Codex 或 HyperFrames Studio 应用程序编辑您的素材、创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 76 条 · 精选 Top 5）

#### 1. [FermionResearch/Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2)
- **信号指标**：制造相关 `23` · 热度 `68.5` · 分级 `重点评估` · +85.7/天 (实测24h)
- **概述**：Neutrino-2 是一个具有 264 亿参数的循环架构推理模型，由 Fermion Research 压缩 10.87 倍至 4.80 GB。
- **核心与特点**：
  - 大小：4.80 GB，比 52.14 GB 16 位权重小 10.87 倍，比官方 19.53 GB 版本小 4.07 倍。
  - 在同一台笔记本电脑上，速度比 Bonsai 2.5 27B 快 6 倍以上。
  - 无风扇 16 GB MacBook Air (M5)：超过 100 tok/s。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 1 个同源量化变体。

#### 2. [KingNish/Chotu-TTS-v0.3](https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- **信号指标**：制造相关 `38` · 热度 `67.7` · 分级 `持续跟踪` · +37.4/天 (实测24h)
- **概述**：代码、示例和培训：github.com/KingNish24/chotu-tts。
- **核心与特点**：
  - v0.3 架构详细信息（792,489 参数·ONNX Opset 17·24 kHz）
  - FFT 安全 INT8 量化 + ORT 图形优化：在单个低于 1 MB ONNX 文件内保留声码器相位精度。
  - 紧凑型流式 FFT 声码器：内置 n_fft=512、n_bins=257、ola_tail=212、精确的 COLA sqrt-Tukey 窗口和 14 KB radix-16x32…

#### 3. [Multivac-RSI：通过统一的循环和门实现通用递归自我改进](https://arxiv.org/abs/2612.39353)
- **信号指标**：制造相关 `30` · 热度 `66.0` · 分级 `持续跟踪` · +1.0/天 (实测24h)
- **概述**：我们提出了 Multivac-RSI，这是一个用于一般递归自我改进的平台，旨在将任意对象演变成不同的目标。
- **核心与特点**：
  - 作为改进算法和实验环境之间的中介桥梁，该平台将统一循环与统一门配对。
  - Unified Loop支持进化算法的灵活组合和动态重写。
  - 其自相似递归嵌套进一步使代理能够迭代自己的改进方法。
- **工程评估**：附带开源代码仓。

#### 4. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **信号指标**：热度 `60.2` · 分级 `重点评估` · +183.3/天 (实测24h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 5. [在受控比较中，WAM 在大多数任务上击败了 VLA](https://arxiv.org/abs/2612.41454)
- **信号指标**：制造相关 `68` · 热度 `55.9` · 分级 `重点评估` · +1.0/天 (实测24h)
- **概述**：视觉语言动作模型（VLA）和世界动作模型（WAM）之间的比较通常会混淆预训练骨干网、动作专家和训练数据的差异。
- **核心与特点**：
  - 我们提出了基于两个规模相当的预训练主干的受控比较：Qwen3-VL-8B 和 Wan2.2-TI2V-5B 及其冻结的 5.7B…
  - 在四项现实世界任务中，W-WAM 完成了 78% 的标准试验，而 Q-VLA 为 72%；使用干扰项时为 40%，而使用干扰项则为 26.67%。
  - 随着数据的增多，差距也会扩大：在 RoboCasa 上，将演示次数加倍，同时将 epoch 减半，将 W-WAM 的成功率从 60.25% 提高到……
- **工程评估**：制造 / 物理 AI 相关（68 分） · 跨 2 个平台讨论。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `正常` | 62 | 12450 | 62 papers (5 cats) |
| `devto` | `devto` | `部分成功` | 16 | 364 | python: HTTP 429; devops: HTTP 429; rust: HTTP 429 |
| `discourse_forums` | `community` | `正常` | 32 | 837 | 32 topics across 4 tech forums |
| `external_hotlist` | `community` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `github_rising` | `github` | `正常` | 200 | 6718 | 200 rising repos |
| `github_trending` | `github` | `正常` | 183 | 13519 | 183 repos across 13 pages |
| `hackernews` | `hackernews` | `正常` | 106 | 2241 | 106 HN stories |
| `hellogithub` | `community` | `正常` | 20 | 1545 | 20 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `正常` | 80 | 204 | 80 models |
| `huggingface_papers` | `huggingface` | `正常` | 40 | 217 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `正常` | 30 | 212 | 30 spaces |
| `lobsters` | `lobsters` | `正常` | 21 | 325 | 21 Lobsters stories |
| `reddit` | `reddit` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `rss_feeds` | `rss` | `正常` | 289 | 6859 | 289 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `正常` | 21 | 772 | 21 V2EX tech topics |
| `x` | `x` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
