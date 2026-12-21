# TechPulse Radar 技术情报日报 (2026-12-21)

- **Run ID**: `20261221T022640Z`
- **基准时间 (UTC)**: `2026-12-21T02:26:40.354430+00:00`
- **发布状态**: `正常` — 核心源可用 7/7，公开实体 1030 条
- **有效公开信号**: 1030 条（制造/物理AI ≥30 分: 27 条）
- **内容与中文增强**: 状态 `未启用` · 深度正文提取 106 条 · LLM增强 0 条 · 中文翻译 961 条（零费用直译模式）

## 高管总览 (Executive Brief)

**2026-12-21 · 共收录 1030 条技术动态（跨源讨论 15 条）**

- 全网热议：Skydive（跨 4 平台共 7 条） — 代表：Skydive
- 增长领跑：the-shop/mitnc（+10952.9/天 (实测24h)） — MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- 全网焦点：anthropics/rattle（跨 3 平台共振 · 热度 100.0） — Rattle 函数用requires / ensures 契约进行注释，这些契约以…
- 前沿突破：AutoCV-Bench：前沿模型能否自主解决计算机视觉问题？ — 前沿模型表现出强大的语义理解能力，但直接视觉推理对于精度要求较高的任务仍然不可靠，而且…
- 最新动态：v 佬们觉得 SKydive 怎么样？感觉就是一个炫头。理由如下（发布 12-21 01:14 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 27 项，重点关注：opensetlabs/openset-llm、TARSBOT 如何将具身智能从演示转移到工厂车间、EventVLA：行动与世界相遇的地方。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [v 佬们觉得 SKydive 怎么样？感觉就是一个炫头。理由如下](https://v2ex.com/t/1266158)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · V2EX 27 回复 · 发布 12-21 01:14 UTC
- **概述**：plus 只有一个小时的体验时间每周。
- **核心与特点**：
  - 即使充了 pro 也只有 25 的体验时间每周。
  - 对于实际使用感觉没多大帮助。

#### 2. [Anthropic 的开发者强烈反对已正式打破 GitHub 记录](https://news.ycombinator.com/item?id=50983734)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 123 pts · 发布 12-21 00:50 UTC
- **概述**：Anthropic 的开发者强烈反对已正式打破 GitHub 记录。
- **核心与特点**：
  - 热评：对拉特的抱怨是什么？确认。我不太感兴趣的是如何在没有专家或……的任何意见的情况下发布此类工件。
  - 热评：我降级了我的 Claude 订阅，我将探索通过 Radius 提供服务的开源权重模型。
  - 热评：上一次公司风潮转变如此之快是什么时候？

#### 3. [再见，人类](https://news.ycombinator.com/item?id=50983207)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 72 pts · 发布 12-20 23:50 UTC
- **概述**：自 2024 年 3 月以来，我已经在 Claude 身上花费了 5,945.90 美元和数百个小时。
- **核心与特点**：
  - 今天，我将取消所有订阅、导出数据并删除该应用程序。
  - 恭喜你，人类——你刚刚让我恶心了。
  - 我为每个人工智能订阅支付尽可能高的费用，因为获得前沿情报比金钱更有价值。

#### 4. [Web 组件（Datasette Advent Day 20）](https://simonwillison.net/2026/Dec/20/datasette-lite-web-component)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 30 · 发布 12-20 22:50 UTC
- **概述**：Web 组件（Datasette Advent Day 20）。
- **核心与特点**：
  - Datasette Lite 使用 Pyodide 和 WebAssembly 在您的 Web 浏览器中完全运行 Datasette - 有关其工作原理的更多信息，请参阅之前的视频。
  - 直到最近，在您自己的站点上自托管 Datasette Lite 一直是一个无记录且复杂的过程。
  - 我刚刚发布了一个 datasette-lite npm 包，它将 Datasette Lite 变成一个可重用的 Web 组件 - 您可以使用 npm 安装或者…

#### 5. [7.4内核已经发布](https://lwn.net/Articles/1115143)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 30 · 发布 12-20 21:16 UTC
- **概述**：Linus 发布了 7.4 内核。
- **核心与特点**：
  - “好吧，最后一周是一个相当重要的重大发布”。
  - 这个版本在许多方面都打破了记录；它引入了来自近 3,500 个贡献者的近 24,000 个非合并变更集，其中超过 1,000 个…
  - 此版本中的重大更改包括：几个新的 close_range 选项、对 sched-ext 中的延迟抢占与 Agent 执行的支持…

#### 6. [v8.4.251 - Ultralytics 8.4.251 使用 LiteRT INT8 在 Snapdragon 和 MediaTek NPU 上运行所有七个 YOLO26 任务 (#27862)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.251)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音` · `早期观察` · 频道匹配 83 · 发布 12-20 20:57 UTC
- **概述**：YOLO 8.4.251 使静态 INT8 LiteRT 导出可在 Snapdragon 和 MediaTek NPU 上的所有七个 YOLO26 任务中实现，同时提高训练速度、导出和可靠性……。
- **核心与特点**：
  - 完整的移动 NPU 支持：YOLO26 检测、分割、语义分割、深度、分类、姿势和定向边界框模型…
  - 导出还支持 LiteRT GPU 和 XNNPACK CPU 后端。
  - 更可靠的 INT8 导出：导出更改解决了分类、深度和旋转框解码方面的 NPU 兼容性问题，并防止…
- **工程评估**：附带开源代码仓。

#### 7. [Iskierka – 用于生成合成数据的编程语言](https://news.ycombinator.com/item?id=50981562)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 58 pts · 发布 12-20 20:53 UTC
- **概述**：Iskierka 是一种用于语法定义的声明性编程语言。
- **核心与特点**：
  - YouTube 演示视频
  - 它自动支持 Win32 API 和 POSIX。
  - 最初，Iskierka 是由 WojFil Games 设计的，用于 Perun2 编程语言的代码生成。

#### 8. [我收到了每个人的双子座聊天标题的实时动态](https://news.ycombinator.com/item?id=50980867)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 504 pts · 发布 12-20 19:52 UTC
- **概述**：如果 Gemini 通过此源发送了您的聊天标题更新，它可能会显示在我的浏览器中。
- **核心与特点**：
  - 我不需要你的用户 ID、聊天链接，甚至不需要 Google 账户。
  - 热评：这最好由初级开发人员完成。我工作过的一家公司将儿童照片保存在不受保护的 S3 存储桶中。那从未投入生产。
  - 热评：我总是对所谓的高声誉公司的简单安全缺陷感到震惊。这到底是如何投入生产的？

#### 9. [ChipBeeRegister/Lossless-Scaling-2026](https://github.com/ChipBeeRegister/Lossless-Scaling-2026)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 2,864 · 发布 12-20 19:19 UTC
- **概述**：无损缩放是一款多功能应用程序，可在不损失质量的情况下调整图像和视频的大小，支持多种格式和算法，同时确保任何情况下的清晰度…。
- **核心与特点**：
  - 我可以为此发送代码补丁吗？
  - Windows 10 及以上版本的任何操作系统都足以运行此程序。
  - 安装文件不会留下单独的卸载程序条目

#### 10. [3FS：高性能分布式文件系统](https://news.ycombinator.com/item?id=50979897)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 257 pts · 发布 12-20 18:22 UTC
- **概述**：与 main 相比，这个 vnext 分支增加了纠删码（EC）支持和专用的 KVCache 客户端。
- **核心与特点**：
  - Rust 1.89+（构建镜像使用 Rust 1.100.1）
  - 热评：它是2年前出版的。请参阅前面的讨论：不确定为什么他们清除了提交历史记录。
  - 热评：真正的问题是这与理论总底层存储吞吐量相比有多快？仔细一看，颜值确实很低。

#### 11. [Copilot Fusion 优化代理编码任务的每一轮以降低成本](https://infoq.com/news/2026/12/copilot-fusion-orchestration)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 100 · 发布 12-20 18:00 UTC
- **概述**：Copilot Fusion 结合了多模型编排、基于回合的自适应推理工作、智能路由和提示缓存优化，以提供更高的编程 Agent…。
- **核心与特点**：
  - 塞尔吉奥·德·西蒙尼

#### 12. [请考虑将 Rattle 设为私有](https://news.ycombinator.com/item?id=50979555)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 78 pts · 发布 12-20 17:55 UTC
- **概述**：Rattle 函数用requires / ensures 契约进行注释，这些契约以 AnTT 表示。
- **核心与特点**：
  - 快速编译：Rattle 的目标是比 Rust 快 10 倍的调试构建和快速增量构建，从编辑到二进制文件的时间不到 100 毫秒…
  - 经过验证的 zlib，解压缩整个文件的速度大约是 libdeflate 的 1.5 倍，libdeflate 是我们初步基准测试中最快的未经验证的库。
  - 更多目标：如何在多个目标架构和操作系统上验证 Crate 包？

#### 13. [Luxir：带有分析引擎的开源、全文、矢量和分面搜索](https://news.ycombinator.com/item?id=50979538)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 116 pts · 发布 12-20 17:54 UTC
- **概述**：全谱搜索，速度最快。
- **核心与特点**：
  - Luxir 是一款开源搜索引擎，可在一个请求中提供全文、矢量和分面搜索以及分析，本机代码可从…获取更多信息
  - 从curl 和纯JSON 开始。
  - 来自 Apache Solr 的原作者 Yonik Seeley。

#### 14. [周日内核稳定，只需一处修复](https://lwn.net/Articles/1115194)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 30 · 发布 12-20 17:40 UTC
- **概述**：Greg Kroah-Hartman 宣布发布 6.18.70 稳定内核更新。
- **核心与特点**：
  - 此更新恢复了两个导致 ping 问题的提交。
  - 受影响的用户应升级。

#### 15. [在有人使用 ChatGPT 克隆他的游戏后，Rozz Games 退出了游戏行业](https://news.ycombinator.com/item?id=50979301)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 82 pts · 发布 12-20 17:35 UTC
- **概述**：在有人使用 ChatGPT 克隆他的游戏后，Rozz Games 退出了游戏行业。
- **核心与特点**：
  - 热评：人工智能模仿问题确实存在，但我认为这不是真正的问题。我没看过他的游戏，但我通过…提供的链接检查了山寨版。
  - 热评：我觉得我们无法解决这个新词的归属、版权和版税问题。
  - 热评：这是开发者正在谈论的游戏的 github 副本。比起这个，我当然宁愿花 10 美元买一个精美的版本。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 13,199 · HN +2084 pts · 共振×2 · +10952.9/天 (实测24h)
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 2. [anthropics/rattle](https://github.com/anthropics/rattle)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 26,070 · HN +810 pts · 共振×3 · +4771.4/天 (实测24h)
- **概述**：Rattle 函数用requires / ensures 契约进行注释，这些契约以 AnTT 表示。
- **核心与特点**：
  - 快速编译：Rattle 的目标是比 Rust 快 10 倍的调试构建和快速增量构建，从编辑到二进制文件的时间不到 100 毫秒…
  - 经过验证的 zlib，解压缩整个文件的速度大约是 libdeflate 的 1.5 倍，libdeflate 是我们初步基准测试中最快的未经验证的库。
  - 更多目标：如何在多个目标架构和操作系统上验证 Crate 包？
- **工程评估**：跨 3 个平台讨论。

#### 3. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 199,284 · +2434.5/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 4. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 36,338 · +2370.4/天 (实测24h)
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 5. [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 7,744 · +2125.9/天 (实测24h)
- **概述**：5 美元的 ESP32-S3 上的 LTE：没有调制解调器芯片，没有 SIM 卡。
- **核心与特点**：
  - Wi-Fi 无线电成为一款软件定义的 LTE 手机，具有 SoftSIM、真实 IP、UDP 和 TCP 套接字。
  - 包括一个仅接收细胞扫描仪。
  - 真实的移动网络和真实的数据。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 6. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 29,375 · +1642.7/天 (实测24h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 14 种界面语言

#### 7. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `持续跟踪` · ★ 7,047 · +1641.8/天 (实测24h)
- **概述**：在您的编程 Agent 的指导下，通过代码进行电影放映和动作设计。
- **核心与特点**：
  - 有声观看 · 60 秒 · 1080p60
  - Cinematic v3 是一种用于编程 Agent 的运动设计技能。
  - 向您的 Agent 提供发布简介、功能演示、产品更新或解释。

#### 8. [google/GNM](https://github.com/google/GNM)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 4,387 · +1363.7/天 (实测24h)
- **概述**：从 GNM Head 开始，参数化人体模型和感知堆栈的开放生态系统。
- **核心与特点**：
  - GNM：生成人体测量模型和生态系统
  - Linux：通常不需要什么特别的；系统LLVM
  - macOS：安装 Homebrew LLVM 并将 DRJIT_LIBLLVM_PATH 指向

#### 9. [azakhary/humanoit](https://github.com/azakhary/humanoit)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 5,489 · +1275.9/天 (实测24h)
- **概述**：开源 3D 角色编辑器，用于身体和面部雕塑、基于发丝的头发修饰、服装设计和动画。
- **核心与特点**：
  - 在浏览器中对 3D 角色进行造型、装扮和动画处理。
  - 使用 npm run test:public 在没有字符文件的情况下进行测试。使用本地包对全套套件运行 npm test。
  - 使用浏览器和 MCP 指南托管编辑器或连接助手。配套指南涵盖了本机工具和硬件支持。

#### 10. [sai2fast/zword](https://github.com/sai2fast/zword)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `持续跟踪` · ★ 4,573 · +1180.3/天 (实测24h)
- **概述**：为 AI Agent 构建的逆向工程引擎。
- **核心与特点**：
  - 在几秒钟内反编译整个二进制文件；每个答案都有原始字节支持。
  - 它的 goto 减少了 35%，未知值减少了 83%，并且没有 DAT_ 占位符名称。
  - 在未优化的代码上，Zword 得分为 58.8%，而 IDA Pro 为 49.1%，Ghidra 为 37.5%。

#### 11. [Bndrwe/bob](https://github.com/Bndrwe/bob)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ★ 2,422 · +1126.1/天 (实测24h)
- **概述**：AI Agent 的 3D 建模、照明和路径追踪。
- **核心与特点**：
  - 1 个 1.08 MB 文件，无依赖项
  - 快速：在 Bob 的 31 部分基准测试集上，比 Blender 快 407 倍（平均 192 倍）
  - 发布二进制文件在 CPU 上呈现。 1280x720 仍然需要几秒钟的时间

#### 12. [khanhduytran0/3uFPSync](https://github.com/khanhduytran0/3uFPSync)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 1,673 · +1124.1/天 (实测24h)
- **概述**：用于将 3uTools 的 FairPlay 凭证安装到设备的独立脚本，允许永久删除已除名的应用程序。
- **核心与特点**：
  - 目标：重用 3uTools 自己的设备注册/AirFair 同步服务以允许
  - byte\[4\] == 0xcd：成功，有效负载 = u32 rs_len + rs，u32 sig_len +
  - byte\[4\] == 0xcf：错误消息字符串（u32 len + chars）。

#### 13. [PopostAI/popost](https://github.com/PopostAI/popost)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `持续跟踪` · ★ 7,239 · +1066.9/天 (实测24h)
- **概述**：使用 AI Agent 重新制作病毒式视频和图片帖子。
- **核心与特点**：
  - 将来自 10 多个平台（包括 TikTok、Instagram 和 YouTube）的链接转换为可编辑的项目。
  - 200 多个模板并支持 20 多个代理，包括 Codex 和 Claude Code。
  - 重新制作任何病毒式传播的社交视频或图片帖子

#### 14. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 34,196 · +969.3/天 (实测24h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配体：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 使用units(&quot;mm&quot;)（或sculta eval --unit mm；默认米）声明您的模型单位，.3mf/.step 携带它，.glb 缩放为米。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 15. [p-e-w/heretic](https://github.com/p-e-w/heretic)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 48,910 · +917.0/天 (实测24h)
- **概述**：免训练语言模型修改。
- **核心与特点**：
  - 取消审查制度、抑制不当行为、减少阿谀奉承等等
  - 任意等级消融 (ARA)\[^4\]：这是默认修饰符，并且是
  - 定向消融又名“消融”\[^5\]：经典的拒绝方法

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [anthropics/rattle](https://github.com/anthropics/rattle)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 26,070 · HN +810 pts · 共振×3 · 热度 100.0
- **概述**：Rattle 函数用requires / ensures 契约进行注释，这些契约以 AnTT 表示。
- **核心与特点**：
  - 快速编译：Rattle 的目标是比 Rust 快 10 倍的调试构建和快速增量构建，从编辑到二进制文件的时间不到 100 毫秒…
  - 经过验证的 zlib，解压缩整个文件的速度大约是 libdeflate 的 1.5 倍，libdeflate 是我们初步基准测试中最快的未经验证的库。
  - 更多目标：如何在多个目标架构和操作系统上验证 Crate 包？
- **工程评估**：跨 3 个平台讨论。

#### 2. [DeepSeek-v4.1-Flash-1214](https://news.ycombinator.com/item?id=50889013)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 2372 pts · 热度 100.0
- **概述**：DeepSeek V4.1 Flash 通过英伟达 GPU 和昇腾 950DT 联合训练，现已迭代至最新版本 DeepSeek-V4.1-Flash-1214，官方网页端、APP 与 API 模型已同步变更为新模型。
- **核心与特点**：
  - API 调用方式与价格保持不变，仍使用 deepseek-flash 即可访问最新模型。
  - 热评：像 DeepSeek Flash 这样的有能力的Flash 轻量模型在基准测试中系统性地服务不足。
  - 热评：就像 PSA 一样，由于 Claude Code 基于断点的缓存与 Deepseek 的缓存不匹配，Claude Code 对于 Deepseek Flash 来说有点不划算。

#### 3. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 13,199 · HN +2084 pts · 共振×2 · 热度 98.0
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 4336 likes · 聚合衍生×5 · 热度 96.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 5 个同源量化变体。

#### 5. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `持续跟踪` · HN 1834 pts · 热度 95.5
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 6. [Anthropic 验证的 Rattle 解析器中的三个错误](https://lobste.rs/s/22yiyc)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · Lobsters 108 pts · 热度 93.3
- **概述**：Rattle 的解析器根据其语法进行了正式验证。
- **核心与特点**：
  - 该语法拒绝了它可能应该接受的三种程序。
  - Anthropic 昨天将其作为研究预览版与 AnTT 一起发布，AnTT 是编写其合约和证明的证明助手。
  - 这是错误之一。

#### 7. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 325,804 · 热度 88.3
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 8. [deepseek-ai/3FS](https://github.com/deepseek-ai/3FS)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 11,209 · HN +257 pts · 共振×2 · 热度 87.8
- **概述**：高性能分布式文件系统，旨在解决人工智能训练和推理工作负载的挑战。
- **核心与特点**：
  - 与 main 相比，这个 vnext 分支增加了纠删码（EC）支持和专用的 KVCache 客户端。
  - Rust 1.89+（构建镜像使用 Rust 1.100.1）
  - HF3FS_ENABLE_LTO=ON：为优化的 3FS 目标启用 IPO/ThinLTO，无需消毒剂（默认关闭）。
- **工程评估**：跨 2 个平台讨论。

#### 9. [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 813 likes · 聚合衍生×1 · 热度 86.5
- **概述**：Swift Qwen4-35B-A3B 是 UkisAI Qwen4-35B-A3B 的推理高效衍生品。
- **核心与特点**：
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - 注意：Qwen 使用完整的 1M 令牌上下文窗口在代理任务上对 Qwen4-35B-A3B 进行了基准测试。
- **工程评估**：已聚合 1 个同源量化变体。

#### 10. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 234,833 · 热度 86.4
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 11. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 36,338 · 热度 85.9
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 12. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 199,284 · 热度 85.4
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 13. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 613 likes · 热度 83.7
- **概述**：Clef-2 是一个多模态决策模型。
- **核心与特点**：
  - 骨干网：BF16 中的 Qwen/Qwen4-35B-A3B，包括其视觉编码器。
  - 联合模式头：一个变压器头，读取主干的最终隐藏状态并对所有问题的选项进行联合评分。
  - 输出：每个允许的选项一个 logit。对每个问题应用 softmax 来获取概率。

#### 14. [LEXUGE/robotic](https://github.com/LEXUGE/robotic)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 635 · HN +1406 pts · 共振×2 · 热度 80.0
- **概述**：阻止已知的人为源网络。
- **核心与特点**：
  - Hacker News 社区关注：1406 赞 / 604 条评论
- **工程评估**：跨 2 个平台讨论。

#### 15. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 2013 likes · 聚合衍生×2 · 热度 80.0
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 2 个同源量化变体。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [AutoCV-Bench：前沿模型能否自主解决计算机视觉问题？](https://arxiv.org/abs/2612.29408)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ▲ 48 upvotes · 共振×2 · E1_research_paper
- **概述**：前沿模型表现出强大的语义理解能力，但直接视觉推理对于精度要求较高的任务仍然不可靠，而且规模化成本高昂。
- **核心与特点**：
  - 我们不使用它们作为预测器，而是研究自主计算机视觉工程，其中前沿模型构建可部署的视觉系统。
  - 我们介绍 AutoCV-Bench、跨越 6 个领域的 46 个应用级计算机视觉问题、多样化的视觉输入和实际挑战……
  - 在基准测试中，前沿模型超越了编程 Agent 基线并达到了平均人类参考值，但排名取决于…
- **工程评估**：跨 2 个平台讨论。

#### 2. [DirectAct：动作专家无需去噪即可预测动作块](https://arxiv.org/abs/2612.29037)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `重点评估` · ▲ 20 upvotes · E1_research_paper · 🏭 制造 `68`
- **概述**：世界动作模型 (WAM) 和视觉语言动作模型 (VLA) 中的流程匹配动作专家通常通过迭代去噪生成动作块。
- **核心与特点**：
  - 我们引入了 DirectAct，这是一种确定性方法，可以保留调节骨干和动作专家的架构。
  - 我们比较了两种 Mixture-of-Transformers (MoT) 模型中的动作生成方法：Fast-WAM 和基于 π_{0.5} 的 π 型 VLA。
  - 相对于十步流匹配，DirectAct 将动作专家加速 7.74 至 9.47 倍，将全策略加速 1.19 至 1.98 倍…
- **工程评估**：制造 / 物理 AI 相关（68 分） · 附带开源代码仓。

#### 3. [ActAlign：可泛化视觉-语言-动作模型的动作感知表示对齐](https://arxiv.org/abs/2612.21677)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理 / 工业制造、产线互联与物理 AI` · `重点评估` · ▲ 19 upvotes · E1_research_paper · 🏭 制造 `60`
- **概述**：ActAlign 通过将视觉语言模型表示与动作嵌入对齐并与扩散动作头共享动作解码器来学习动作感知表示，从而改进视觉语言动作模型…。
- **核心与特点**：特点：标签 vision-language models (VLMs), vision-language-action models (VLAs), pretrained VLMs, embodied decision-making，关联代码仓 lydia-yang/actalign。
- **工程评估**：制造 / 物理 AI 相关（60 分） · 附带开源代码仓。

#### 4. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 36,338 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 5. [Pelican-Sim 2.0：用于开放世界实体交互的统一世界模型模拟器](https://arxiv.org/abs/2612.28983)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `远期风向` · ▲ 14 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：Pelican-Sim 2.0 是一个统一的世界模型模拟器，可使用可组合的动作视频…。
- **核心与特点**：特点：标签 embodied intelligence, generative world models, composable control, heterogeneous supervision，关联代码仓 open-x-humanoid/pelican-sim2.0。
- **工程评估**：附带开源代码仓。

#### 6. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 4,555 · E2_early_breakout
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - 请参阅 docs/architecture.md 和 v0.4.0 架构说明。
  - 本地确认门：风险操作将暂停，直到您单击本地桌面叠加层上的“确认”。
  - MCP 调用者和合成事件无法批准它。

#### 7. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · ♥ 708 likes · E2_early_breakout · 🏭 制造 `38`
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 8. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ★ 1,589 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 9. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 1,037 · E2_early_breakout
- **概述**：适用于 AI Agent 和团队的开源上下文系统。
- **核心与特点**：
  - 具有内存等功能的 Agentic Dropbox：人员与 Agent 共享版本化文件和知识，每个代理都会获得其任务的引用上下文。
  - 一次调用会返回一项任务在其令牌预算内所需的引用段落和记忆：在 1,540 个 LoCoMo 问题上，输入 Token比…少 82%
  - 加载更少的工具：/mcp?toolsets=core,memory 加载核心和内存工具集，并通过以下方式削减代理加载每个连接的工具定义

#### 10. [FEAL：代理实验室的第一次考试](https://arxiv.org/abs/2612.25628)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `持续跟踪` · ▲ 54 upvotes · E1_research_paper
- **概述**：AI Agent 正在通过帮助科学家产生假设、设计实验和解释数据来重塑科学发现。
- **核心与特点**：
  - 例如，细胞计数人员可能会从空白显微镜图像中报告零，而不检查染色是否有效。
  - 在所有 90 项实验中，50.1% 的分类模型故障涉及误读测量结果、将人工制品误认为信号或绘图……
  - 在对 14 个实验的 2,800 次运行进行的单独审核中，6.4% 的运行显示代理存在安全违规行为。

#### 11. [ARC-AGI-3D：模拟 3D 环境中抽象目标的任务执行基准测试](https://arxiv.org/abs/2612.28817)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `持续跟踪` · ▲ 89 upvotes · E1_research_paper
- **概述**：代理在 3D 环境中通过视觉交互执行抽象目标任务的能力如何？
- **核心与特点**：
  - 我们推出 ARC-AGI-3D，这是一个基于物理的基准测试，沿着两个互补轴跨越 12 个场景、5 个域和 48 个任务 (L1-L4)：两个…
  - 每个任务在匹配的开始和谓词（96 个变体）下配对一个标准和一个抽象提示，探索规则发现、规划、记忆……
  - 在针对 10 种配置和 20 个人的高级评估中，顶级智能体解决了 45.8% 的独立变体 (44/96)，而对于…
- **工程评估**：附带开源代码仓。

#### 12. [AASIST4：跨基础模型、数据和基准的语音深度伪造检测的大规模研究](https://arxiv.org/abs/2612.23279)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `持续跟踪` · ▲ 103 upvotes · E1_research_paper
- **概述**：看起来在自己的基准测试中已解决的语音深度伪造检测器会分解来自新生成器、语言和通道的音频，而这正是它们需要的地方。
- **核心与特点**：
  - 我们根据 15 个公共测试基准以及五个新的阿拉伯语、俄语和构音障碍基准对其进行评估。
  - 15 日，AASIST4 的汇总 EER 达到 4.05%，比所有测试中发布的最佳检测器得分 (16.3%) 低四倍，而且它是…
  - 它在 10 个基准测试中的 EER 保持在 1% 以下，即使在强噪声和时间拉伸的情况下，它也比任何已发布的清洁系统更准确……
- **工程评估**：附带开源代码仓。

#### 13. [Recurva：通过嵌套循环显式递归自我改进](https://arxiv.org/abs/2612.29132)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `持续跟踪` · ▲ 52 upvotes · E1_research_paper
- **概述**：递归自我改进（RSI）承诺人工智能系统不仅可以增强其任务表现，还可以增强产生后续改进的机制。
- **核心与特点**：
  - 我们介绍 Recurva，这是一种用于设计、执行、调试和审核 RSI 算法的基础设施。
  - 作为案例研究，我们在 Recurva 上实例化 Harness^2，一种两层线束改进算法：它提高了 CyberGym 上的再现率……
  - A/B 测试保留规则表明过滤阈值落在测量噪声范围内，并且内环更新过度拟合可见……
- **工程评估**：附带开源代码仓。

#### 14. [DexPrism：将演示期货解耦为灵巧 VLA 的潜在预期和流程校正](https://arxiv.org/abs/2612.29869)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 基础大模型与推理` · `远期风向` · 频道匹配 91 · E1_research_paper · 🏭 制造 `75`
- **概述**：灵巧的操作需要通过接触来协调手臂移动、手腕旋转和手指关节，其中轻微的预接触错误通常会导致抓握失误或失速。
- **核心与特点**：
  - 通过行为克隆训练的标准视觉-语言-动作（VLA）策略仅监督当前观察中的当前动作，从而…
  - 我们提出了 DexPrism，这是一个培训框架，它将演示未来解耦为两个互补的监督路径，通过共享…
  - 其次，多模态优先流动蒸馏评估相同的流动策略，无论是否记录了未来的视觉潜伏和物理……
- **工程评估**：制造 / 物理 AI 相关（75 分）。

#### 15. [EventVLA：行动与世界相遇的地方](https://arxiv.org/abs/2612.29910)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 视觉、多模态与语音` · `远期风向` · 频道匹配 75 · E1_research_paper · 🏭 制造 `83`
- **概述**：连续视觉-语言-动作（VLA）策略已将模仿学习扩展到大型操作数据集，但仅在短视距动作块上训练它们将大部分监督花费在重复的自由空间上……。
- **核心与特点**：
  - 在实践中，操作事件是围绕一系列离散空间交互来组织的：到达 3D 点并关闭或…
  - 我们引入了 EventVLA，它将这些夹具转换直接引入连续 VLA 训练中作为辅助空间目标。
  - 对于每个手臂，EventVLA 独立识别下一个演示的抓手事件并训练轻量级头部（528k 参数，0.023%…
- **工程评估**：制造 / 物理 AI 相关（83 分）。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 279 条 · 精选 Top 5）

#### 1. [DeepSeek-v4.1-Flash-1214](https://news.ycombinator.com/item?id=50889013)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · 零净增长 (实测24h)
- **概述**：DeepSeek V4.1 Flash 通过英伟达 GPU 和昇腾 950DT 联合训练，现已迭代至最新版本 DeepSeek-V4.1-Flash-1214，官方网页端、APP 与 API 模型已同步变更为新模型。
- **核心与特点**：
  - API 调用方式与价格保持不变，仍使用 deepseek-flash 即可访问最新模型。
  - 热评：像 DeepSeek Flash 这样的有能力的Flash 轻量模型在基准测试中系统性地服务不足。
  - 热评：就像 PSA 一样，由于 Claude Code 基于断点的缓存与 Deepseek 的缓存不匹配，Claude Code 对于 Deepseek Flash 来说有点不划算。

#### 2. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **信号指标**：热度 `98.0` · 分级 `重点评估` · +10952.9/天 (实测24h)
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `96.0` · 分级 `重点评估` · +244.5/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 5 个同源量化变体。

#### 4. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `95.5` · 分级 `持续跟踪` · +729.7/天 (实测24h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 5. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `88.3` · 分级 `重点评估` · +614.3/天 (实测24h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 🤖 AI Agent 与 AI 编程工程（匹配 265 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `88.3` · 分级 `重点评估` · +614.3/天 (实测24h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- **信号指标**：热度 `86.5` · 分级 `重点评估` · +45.4/天 (实测24h)
- **概述**：Swift Qwen4-35B-A3B 是 UkisAI Qwen4-35B-A3B 的推理高效衍生品。
- **核心与特点**：
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - 注意：Qwen 使用完整的 1M 令牌上下文窗口在代理任务上对 Qwen4-35B-A3B 进行了基准测试。
- **工程评估**：已聚合 1 个同源量化变体。

#### 3. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +275.1/天 (实测24h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 4. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **信号指标**：热度 `85.9` · 分级 `重点评估` · +2370.4/天 (实测24h)
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `85.4` · 分级 `重点评估` · +2434.5/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 👁️ 视觉、多模态与语音（匹配 133 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `96.0` · 分级 `重点评估` · +244.5/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 5 个同源量化变体。

#### 2. [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- **信号指标**：热度 `86.5` · 分级 `重点评估` · +45.4/天 (实测24h)
- **概述**：Swift Qwen4-35B-A3B 是 UkisAI Qwen4-35B-A3B 的推理高效衍生品。
- **核心与特点**：
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - 注意：Qwen 使用完整的 1M 令牌上下文窗口在代理任务上对 Qwen4-35B-A3B 进行了基准测试。
- **工程评估**：已聚合 1 个同源量化变体。

#### 3. [huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `85.3` · 分级 `重点评估` · +51.3/天 (实测24h)
- **概述**：这是 Qwen/Qwen4-35B-A3B 的未经审查版本，通过删节创建（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 这是一个粗略的概念验证实现，可以在不使用 TransformerLens 的情况下消除 LLM 模型中的拒绝。
  - 该补丁还支持ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF量化版本。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 9 个同源量化变体。

#### 4. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **信号指标**：热度 `83.7` · 分级 `重点评估` · +39.4/天 (实测24h)
- **概述**：Clef-2 是一个多模态决策模型。
- **核心与特点**：
  - 骨干网：BF16 中的 Qwen/Qwen4-35B-A3B，包括其视觉编码器。
  - 联合模式头：一个变压器头，读取主干的最终隐藏状态并对所有问题的选项进行联合评分。
  - 输出：每个允许的选项一个 logit。对每个问题应用 softmax 来获取概率。

#### 5. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `82.0` · 分级 `重点评估` · +468.4/天 (实测24h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 📊 机器学习与科学智能（匹配 85 条 · 精选 Top 5）

#### 1. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `95.5` · 分级 `持续跟踪` · +729.7/天 (实测24h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 2. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `重点评估` · +29.6/天 (实测24h)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 3. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `重点评估` · +58.2/天 (实测24h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 4. [baidu-baige/LoongSage：轻量易用的大模型强化学习框架](https://hellogithub.com/repository/79535c08dcab4a818765f2ddfe133e6f)
- **信号指标**：热度 `75.9` · 分级 `持续跟踪` · +4.0/天 (实测24h)
- **概述**：面向前沿大语言模型(LLM)的生产级、高效 Agentic RL 框架，具有经过验证的配方。
- **核心与特点**：
  - 这有效地消除了减慢全局训练速度的长尾请求，在我们的实验中将吞吐量提高了 39%。
  - \[2026年12月\]增加了对Qwen4-35B-A3B的支持；请参阅conf/qwen4_35b_a3b/中的 DAPO 和 SWE 食谱！
  - \[2026-10\] 添加了对 DeepSeek-V4.1-Flash 的 QAT 支持和新的 RLCD2 配方！

#### 5. [Recurva：通过嵌套循环显式递归自我改进](https://arxiv.org/abs/2612.29132)
- **信号指标**：热度 `66.9` · 分级 `持续跟踪` · +2.0/天 (实测24h)
- **概述**：递归自我改进（RSI）承诺人工智能系统不仅可以增强其任务表现，还可以增强产生后续改进的机制。
- **核心与特点**：
  - 我们介绍 Recurva，这是一种用于设计、执行、调试和审核 RSI 算法的基础设施。
  - 作为案例研究，我们在 Recurva 上实例化 Harness^2，一种两层线束改进算法：它提高了 CyberGym 上的再现率……
  - A/B 测试保留规则表明过滤阈值落在测量噪声范围内，并且内环更新过度拟合可见……
- **工程评估**：附带开源代码仓。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 107 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `96.0` · 分级 `重点评估` · +244.5/天 (实测24h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 5 个同源量化变体。

#### 2. [huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `85.3` · 分级 `重点评估` · +51.3/天 (实测24h)
- **概述**：这是 Qwen/Qwen4-35B-A3B 的未经审查版本，通过删节创建（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 这是一个粗略的概念验证实现，可以在不使用 TransformerLens 的情况下消除 LLM 模型中的拒绝。
  - 该补丁还支持ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF量化版本。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 9 个同源量化变体。

#### 3. [ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `80.9` · 分级 `重点评估` · +39.4/天 (实测24h)
- **概述**：Swift Qwen4-35B-A3B 的紧凑、混合精度 GGUF 量化，基于 ISTA-DASLab 的 GSQ-RCO 版本的每个张量分配和未更改的 GSQ-RCO 张量而构建。
- **核心与特点**：
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - 注意：Qwen 使用完整的 1M 令牌上下文窗口在代理任务上对 Qwen4-35B-A3B 进行了基准测试。
  - 分片 1 (-00001-of-00002.gguf) — 混合精度 GSQ-RCO 模型权重 (13.39–16.61 GB)。

#### 4. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `80.0` · 分级 `重点评估` · +232.7/天 (实测24h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 2 个同源量化变体。

#### 5. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `77.6` · 分级 `重点评估` · +102.5/天 (实测24h)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 🗄️ 数据工程、数据库与知识检索（匹配 58 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `84.2` · 分级 `重点评估` · +387.5/天 (实测24h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `76.4` · 分级 `重点评估` · +356.9/天 (实测24h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.5` · 分级 `重点评估` · +361.9/天 (实测24h)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 4. [MnemoCore v7.0.2：用于编程 Agent 的本地优先 SQLite 内存和只读 MCP 服务器](https://discuss.huggingface.co/t/mnemocore-v7-0-2-local-first-sqlite-memory-and-read-only-mcp-server-for-coding-agents/194015)
- **信号指标**：热度 `69.5` · 分级 `持续跟踪` · +27.6/天 (实测24h)
- **概述**：MnemoCore v7.0.2：用于编程 Agent 的本地优先 SQLite 内存和只读 MCP 服务器。
- **核心与特点**：
  - 涉及方向：抱脸讨论

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `57.9` · 分级 `持续跟踪` · +21.7/天 (实测24h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - AI 构建者之夜 – 2026 年 11 月 9 日
  - ClickHouse ClubHouse - 亚特兰大 – 2026 年 11 月 10 日
  - AprèsKube SLC：键盘和按键 – 2026 年 11 月 11 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 199 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `88.3` · 分级 `重点评估` · +614.3/天 (实测24h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +275.1/天 (实测24h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 3. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **信号指标**：热度 `85.9` · 分级 `重点评估` · +2370.4/天 (实测24h)
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 4. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `85.4` · 分级 `重点评估` · +2434.5/天 (实测24h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 5. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `84.2` · 分级 `重点评估` · +387.5/天 (实测24h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 75 条 · 精选 Top 5）

#### 1. [ARC-AGI-3D：模拟 3D 环境中抽象目标的任务执行基准测试](https://arxiv.org/abs/2612.28817)
- **信号指标**：热度 `75.3` · 分级 `持续跟踪` · +6.9/天 (实测24h)
- **概述**：代理在 3D 环境中通过视觉交互执行抽象目标任务的能力如何？
- **核心与特点**：
  - 我们推出 ARC-AGI-3D，这是一个基于物理的基准测试，沿着两个互补轴跨越 12 个场景、5 个域和 48 个任务 (L1-L4)：两个…
  - 每个任务在匹配的开始和谓词（96 个变体）下配对一个标准和一个抽象提示，探索规则发现、规划、记忆……
  - 在针对 10 种配置和 20 个人的高级评估中，顶级智能体解决了 45.8% 的独立变体 (44/96)，而对于…
- **工程评估**：附带开源代码仓。

#### 2. [Show HN：用于无人机和机器人的带激光雷达和 SLAM 的微型相机](https://news.ycombinator.com/item?id=50939404)
- **信号指标**：制造相关 `8` · 热度 `67.5` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：1280×800 彩色全局快门 RGB、直接飞行时间 LiDAR、60 Hz 板载 VIO，以及在一块紧凑型板上将离线度量深度升级至 1280×800。
- **核心与特点**：
  - 运行速度高达 30 fps 的硬件同步 1280×800 彩色全局快门相机可消除快速无人机、手持设备上的滚动快门失真…
  - 热评：这非常好。我有大约 50 个这样的用途。但我很抱歉，除非重量/尺寸要求确实是关键任务，否则不值得这个价格。
  - 热评：我注意到产品照片中的像素化指尖，然后想，嗯，这很奇怪，但后来是，哦！

#### 3. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **信号指标**：制造相关 `38` · 热度 `65.6` · 分级 `持续跟踪` · +38.5/天 (实测24h)
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 4. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **信号指标**：热度 `60.0` · 分级 `重点评估` · +252.4/天 (实测24h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 5. [commaai/openpilot](https://github.com/commaai/openpilot)
- **信号指标**：制造相关 `8` · 热度 `59.4` · 分级 `重点评估` · +160.7/天 (实测24h)
- **概述**：openpilot 是一个机器人操作系统。
- **核心与特点**：
  - 目前，它升级了 300 多辆支持的汽车的驾驶员辅助系统。
  - 支持的汽车：确保您拥有超过 325 辆支持的汽车之一。
  - 我们在包含 10 个逗号设备的测试室中运行最新的 openpilot，不断重放路线。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `正常` | 63 | 12486 | 63 papers (5 cats) |
| `devto` | `devto` | `部分成功` | 24 | 1051 | devops: HTTP 429; rust: HTTP 429 |
| `discourse_forums` | `community` | `正常` | 40 | 512 | 40 topics across 4 tech forums |
| `external_hotlist` | `community` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `github_rising` | `github` | `正常` | 200 | 8164 | 200 rising repos |
| `github_trending` | `github` | `正常` | 164 | 15686 | 164 repos across 13 pages |
| `hackernews` | `hackernews` | `正常` | 106 | 2175 | 106 HN stories |
| `hellogithub` | `community` | `正常` | 15 | 1568 | 15 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `正常` | 80 | 243 | 80 models |
| `huggingface_papers` | `huggingface` | `正常` | 40 | 405 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `正常` | 30 | 211 | 30 spaces |
| `lobsters` | `lobsters` | `正常` | 20 | 477 | 20 Lobsters stories |
| `reddit` | `reddit` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `rss_feeds` | `rss` | `正常` | 282 | 8590 | 282 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `正常` | 19 | 522 | 19 V2EX tech topics |
| `x` | `x` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
