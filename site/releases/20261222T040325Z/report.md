# TechPulse Radar 技术情报日报 (2026-12-22)

- **Run ID**: `20261222T040325Z`
- **基准时间 (UTC)**: `2026-12-22T04:03:25.482114+00:00`
- **发布状态**: `正常` — 核心源可用 7/7，公开实体 1024 条
- **有效公开信号**: 1024 条（制造/物理AI ≥30 分: 36 条）
- **内容与中文增强**: 状态 `未启用` · 深度正文提取 203 条 · LLM增强 0 条 · 中文翻译 955 条（零费用直译模式）

## 高管总览 (Executive Brief)

**2026-12-22 · 共收录 1024 条技术动态（跨源讨论 13 条）**

- 全网热议：Claude Code（跨 4 平台共 24 条） — 代表：affaan-m/ECC
- 增长领跑：the-shop/mitnc（+6393.4/天 (实测26h)） — MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- 全网焦点：anthropics/rattle（跨 2 平台共振 · 热度 100.0） — Rattle 函数用requires / ensures 契约进行注释，这些契约以…
- 前沿突破：视频生成模型真的能学会推理吗？ — 单独的后训练并不能让视频生成模型学习可泛化的视觉推理；它们仅在熟悉的任务模式上有所改进…
- 最新动态：DeepSeek 将在网页和 App 端推出付费功能，但不是订阅制（发布 12-22 03:45 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 36 项，重点关注：Native-RUA：超越行动政策学习使用机器人、opensetlabs/openset-llm、TARSBOT 如何将具身智能从演示转移到工厂车间。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [DeepSeek 将在网页和 App 端推出付费功能，但不是订阅制](https://oschina.net/news/504445)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `早期观察` · 频道匹配 30 · 发布 12-22 03:45 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 2. [Kimi 发布 K3.2 Flash：最高 100 万 tokens 上下文、原生支持图片和视频输入](https://oschina.net/news/504444/kimi-k3-2-flash)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN +213 pts · 共振×2 · 发布 12-22 03:26 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。
  - 热评：对已知的限制部分感到好奇（过度解释、过度思考、范围超出）。它们与 Anthropic、OpenAI 相比有多接近？
- **工程评估**：跨 2 个平台讨论。

#### 3. [DeepSeek 的价格可能会导致 Anthropic 影响政府法规](https://news.ycombinator.com/item?id=51000839)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 134 pts · 发布 12-22 02:18 UTC
- **概述**：写作、软件、摄影和简历。
- **核心与特点**：
  - DeepSeek 的低开源权重模型价格可能会损害 Anthropic 的竞争能力，导致 Anthropic 游说整个行业的“前沿”控制……
  - 我使用人工智能进行编码和研究。
  - 我有时有点吝啬，所以我想让我的钱发挥最大的价值。

#### 4. [v8.4.253 - ultralytics 8.4.253 原生 YOLO26-OCR 和混合 PDF 支持 (#27863)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.253)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音 / 工业制造、产线互联与物理 AI` · `早期观察` · 频道匹配 100 · 发布 12-22 02:13 UTC · 🏭 制造 `76`
- **概述**：YOLO 8.4.253 添加了原生 YOLO26-OCR，用于多语言文本识别和直接 PDF 输入，同时简化了 OCR 体验并加强了一些与 Jetson 相关的修复。
- **核心与特点**：
  - 一种模型检测并读取文本：YOLO26-OCR 有五种尺寸可供选择，从 yolo26n-ocr.pt 到 yolo26x-ocr.pt。
  - 其免裁剪设计可处理九种文字，包括拉丁文、中文、日文、西里尔文、韩文、梵文、泰文和阿拉伯文。
  - PDF 作为直接输入：PDF 可以通过 YOLO 进行流式传输。
- **工程评估**：制造 / 物理 AI 相关（76 分） · 附带开源代码仓。

#### 5. [公司和家里两边 ai 协同有什么建议](https://v2ex.com/t/1266518)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · V2EX 14 回复 · 发布 12-22 01:53 UTC
- **概述**：公司有 opus 5.5, 但是代码不能拷进拷出，家里有 astra 6.3，gemini neon，可以操作下，变成跟公司一样的代码环境， 也可以拷贝代码到公司，可以看到设计文档。
- **核心与特点**：
  - 对于独立的模块用家里得做计划，opus 5.5 做实现是否可行？

#### 6. [OpenAI 的 AI 居然自己跑去结婚了](https://v2ex.com/t/1266517)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `早期观察` · V2EX 13 回复 · 发布 12-22 01:48 UTC
- **概述**：本来是让它们优化芯片的，结果办了场线上婚礼，还把派活的人也请去了。
- **核心与特点**：
  - 这算不算跟人类对齐了？
  - OpenAI 官方报告

#### 7. [显示 HN：600-1200x 实时 TTS，0.7 MB。蒸馏心TTS](https://news.ycombinator.com/item?id=51000025)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `持续跟踪` · HN 57 pts · 发布 12-22 00:48 UTC
- **概述**：完全在浏览器中运行的免费文本到语音：十个美国和英国的声音，在一个微型 WebAssembly 引擎上，应用程序总量减少到不到 1 MB。
- **核心与特点**：
  - 即时、私人、WAV 下载，无需注册。
  - Kokoro-82M 的 af_heart 声音，为 Paradee 打造。
  - 现在与 v2 版本一起搭载 v3 引擎（低于 1 MB 冷应用程序，约 1,000× 实时）。

#### 8. [Claude 5.6连发两弹！编程双超GPT-6.3 Astra，重夺基模王座](https://qbitai.com/2026/12/518477.html)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `早期观察` · 频道匹配 30 · 发布 12-22 00:34 UTC
- **概述**：周末硅谷还在轰轰烈烈地搞「去Claude化」，删库、封IP、定制反Claude许可证，各种花式抵制。
- **核心与特点**：
  - 周一美股一开盘， Anthropic股价又一度暴跌近12%，险些创下上市以来最大单日跌幅。
  - 结果距离收盘还有一个多小时，Anthropic反手甩出了两个新模型——
  - Claude Opus 5.6和Claude Sonnet 5.6，双双升级，加量不加价。

#### 9. [引用人工分析](https://simonwillison.net/2026/Dec/21/artificial-analysis)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · 热议 · Opus · 发布 12-21 23:59 UTC
- **概述**：Anthropic 发布了 Claude Opus 5.6 和 Claude Sonnet 5.6，其中 Opus 5.6 以不到一半的每任务成本在人工智能分析指数中排名第一……。
- **核心与特点**：
  - Claude Opus 5.6（最高）的智力指数得分为 65，比之前的得分最高者Fable5.2 提高了 3 分，比 Opus 5.5 提高了 10 分。
  - 它在每个努力水平上都很强：Opus 5.6（低）得分高于 Opus 5.5（最高）（59 比 55）。 — 人工分析。
  - 标签：人类、Claude、人工分析、LLM 定价、生成人工智能、AI、LLMS。

#### 10. [Opus 5.6 阻止任何数论和代数几何研究](https://news.ycombinator.com/item?id=50999499)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 221 pts · 发布 12-21 23:59 UTC
- **概述**：Opus 5.6 阻止任何数论和代数几何研究。
- **核心与特点**：
  - 热评：这不是 5.6 特有的。这是回顾性的。在 5.5 中尝试以下操作来标记您的账户。
  - 热评：虽然数论没有明确的界限，但我们是否应该审查每一种丢番图方程？
  - 热评：订阅版和api版有区别吗？

#### 11. [Claude 5.6 Sonnet 和 Opus，前提是 Anthropic 让它们为你工作](https://simonwillison.net/2026/Dec/21/claude-5-6)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · HN +174 pts · 共振×2 · 发布 12-21 23:47 UTC
- **概述**：Anthropic 今天发布了两款新型号，这可能是圣诞节前的最后一次发布。
- **核心与特点**：
  - Claude Sonnet 5.6 和 Claude Opus 5.6 的价格与其前身相同，但在功能方面似乎有重大升级。
  - 它们具有 2 倍的使用限制，并且免费重置供 Anthropic 订阅者在假期期间使用。
  - Anthropic 最近宣布了对其模型使用方式的新限制，这一发布给该版本蒙上阴影，这条推文最好地表达了这一点……
- **工程评估**：跨 2 个平台讨论。

#### 12. [苹果容器 (2025)](https://news.ycombinator.com/item?id=50999318)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 147 pts · 发布 12-21 23:42 UTC
- **概述**：容器是一种工具，可用于在 Mac 上创建 Linux 容器并将其作为轻量级虚拟机运行。
- **核心与特点**：
  - 查看项目API文档。
  - 通过构建、运行和发布简单的 Web 服务器映像来了解容器。
  - 了解如何使用各种容器功能。

#### 13. [Opus 5.6 无法编写分词器](https://news.ycombinator.com/item?id=50999227)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 1121 pts · 发布 12-21 23:34 UTC
- **概述**：Opus 5.6 无法编写分词器。
- **核心与特点**：
  - 热评：是的，他们说这完全是有后备的块。从我们的下一个 Opus 模型开始，我们将阻止 LLM 预训练数据、分词器、模型架构的工作……
  - 热评：我在之前的帖子中发布了此内容，但我在 RAG 应用程序上遇到了类似的问题。
  - 热评：取消您的 Claude 订阅（如果可以的话，首先开源您的踪迹）。或者降级。我已经降级了 100 美元 -&gt; 20 美元，我们看看效果如何。

#### 14. [CNCF 庆祝 LFX 导师计划 2026 年第 3 学期的成功学员](https://cncf.io/blog/2026/12/21/cncf-celebrates-successful-mentees-from-lfx-mentorship-2026-term-3)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 100 · 发布 12-21 22:26 UTC
- **概述**：云原生计算基金会非常高兴地祝贺 2026 年第 3 学期（9 月至 11 月）CNCF LFX 指导计划学员成功完成了…。
- **核心与特点**：
  - 本学期有 58 名优秀学员参与 24 个不同的毕业、孵化和沙盒项目，包括 HAMi…
  - 在过去的三个月里，我们的导师和学员不知疲倦地工作，以改进代码、文档和社区参与。
  - LFX 指导计划仍然是云原生生态系统新贡献者的重要渠道，培育下一代……
- **工程评估**：附带开源代码仓。

#### 15. [OpenCV 如何帮助您为欧盟网络弹性法案做好准备](https://opencv.org/opencv-eu-cyber-resilience-act)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `早期观察` · 频道匹配 53 · 发布 12-21 22:06 UTC
- **概述**：欧盟网络弹性法案 (CRA) 是一项欧盟法律，要求制造商安全地设计硬件和软件、解决漏洞并提供安全…。
- **核心与特点**：
  - 如果您的软件使用 OpenCV，本文将引导您完成为 CRA 合规性做好准备的步骤。
  - 我们将解释您的团队可以自己做什么、何时需要向 OpenCV 维护人员寻求帮助以及为您保留哪些证据……
  - 该法律是否适用于您的产品？

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 20,022 · HN +2150 pts · 共振×2 · +6393.4/天 (实测26h)
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 2. [anthropics/rattle](https://github.com/anthropics/rattle)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 30,047 · HN +813 pts · 共振×2 · +3726.6/天 (实测26h)
- **概述**：Rattle 函数用requires / ensures 契约进行注释，这些契约以 AnTT 表示。
- **核心与特点**：
  - 快速编译：Rattle 的目标是比 Rust 快 10 倍的调试构建和快速增量构建，从编辑到二进制文件的时间不到 100 毫秒…
  - 经过验证的 zlib，解压缩整个文件的速度大约是 libdeflate 的 1.5 倍，libdeflate 是我们初步基准测试中最快的未经验证的库。
  - 更多目标：如何在多个目标架构和操作系统上验证 Crate 包？
- **工程评估**：跨 2 个平台讨论。

#### 3. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 202,655 · +3158.8/天 (实测26h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 4. [再见，人类](https://news.ycombinator.com/item?id=50983207)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 1718 pts · +1542.4/天 (实测26h)
- **概述**：自 2024 年 3 月以来，我已经在 Claude 身上花费了 5,945.90 美元和数百个小时。
- **核心与特点**：
  - 今天，我将取消所有订阅、导出数据并删除该应用程序。
  - 恭喜你，人类——你刚刚让我恶心了。
  - 我为每个人工智能订阅支付尽可能高的费用，因为获得前沿情报比金钱更有价值。

#### 5. [google/GNM](https://github.com/google/GNM)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 6,988 · +2437.2/天 (实测26h)
- **概述**：从 GNM Head 开始，参数化人体模型和感知堆栈的开放生态系统。
- **核心与特点**：
  - GNM：生成人体测量模型和生态系统
  - Linux：通常不需要什么特别的；系统LLVM
  - macOS：安装 Homebrew LLVM 并将 DRJIT_LIBLLVM_PATH 指向

#### 6. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 38,784 · +2292.0/天 (实测26h)
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 7. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `持续跟踪` · ★ 9,190 · +2008.1/天 (实测26h)
- **概述**：在您的编程 Agent 的指导下，通过代码进行电影放映和动作设计。
- **核心与特点**：
  - 有声观看 · 60 秒 · 1080p60
  - Cinematic v3 是一种用于编程 Agent 的运动设计技能。
  - 向您的 Agent 提供发布简介、功能演示、产品更新或解释。

#### 8. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 31,398 · +1895.6/天 (实测26h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 可多选批量结束或调整优先级与 CPU 核心，支持进程检查（句柄、模块、线程），并在名称旁标出 32 位、未签名、未响应与疑似资源泄漏的程序。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 14 种界面语言

#### 9. [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 9,737 · +1867.5/天 (实测26h)
- **概述**：5 美元的 ESP32-S3 上的 LTE：没有调制解调器芯片，没有 SIM 卡。
- **核心与特点**：
  - Wi-Fi 无线电成为一款软件定义的 LTE 手机，具有 SoftSIM、真实 IP、UDP 和 TCP 套接字。
  - 包括一个仅接收细胞扫描仪。
  - 真实的移动网络和真实的数据。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 10. [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 133,384 · +1652.0/天 (实测26h)
- **概述**：VoiceStudio 是开源、完全本地化的 ElevenLabs 替代方案。
- **核心与特点**：
  - 646 种语言的语音克隆、语音设计、视频配音、听写、转录和有声读物创作。
  - 听写和转录 - 浮动听写小部件和本地转录

#### 11. [openhackai/OpenHack](https://github.com/openhackai/OpenHack)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `持续跟踪` · ★ 4,236 · +1118.8/天 (实测26h)
- **概述**：OpenHack 是一个本地人工智能安全扫描器。
- **核心与特点**：
  - 在没有本机选择器的系统上，请使用内置文件夹浏览器。
  - 这些是 Pro 功能，而不是本地扫描仪中启用的集成。
  - 使用现有的 Codex 或 Claude Code 登录，保存 API 密钥（OpenAI、Anthropic、Morph 或托管服务，例如 OpenRouter、Together AI…

#### 12. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 107,898 · +1108.5/天 (实测26h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售Token。它会驱动您已登录的代理。

#### 13. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 35,377 · +1106.6/天 (实测26h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配体：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 通用 3D &amp; 2D↔3D 格式转换器、导入和导出：跨 20 种格式的纯 Rust、零新依赖性导入和转换：.glb、.gltf…
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 14. [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 机器学习与科学智能` · `远期风向` · ★ 7,372 · +899.6/天 (实测26h)
- **概述**：ACE Music V1 Flash：在您自己的计算机上将整首歌曲文本化，传输速度比播放速度快。
- **核心与特点**：
  - 循环 2B 语言模型、DiT 和用于 MLX、PyTorch/vLLM 和 C++ 的音频解码器。
  - Loop 是您生成 SOTA 音乐所需的一切
  - 在WildSongBench上，Flash拥有所有开源权重模型中最快的首音频和最高的综合指数：83.28，平均质量…

#### 15. [PopostAI/popost](https://github.com/PopostAI/popost)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `持续跟踪` · ★ 8,183 · +884.6/天 (实测26h)
- **概述**：使用 AI Agent 重新制作病毒式视频和图片帖子。
- **核心与特点**：
  - 将来自 10 多个平台（包括 TikTok、Instagram 和 YouTube）的链接转换为可编辑的项目。
  - 200 多个模板并支持 20 多个代理，包括 Codex 和 Claude Code。
  - 重新制作任何病毒式传播的社交视频或图片帖子

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [anthropics/rattle](https://github.com/anthropics/rattle)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 30,047 · HN +813 pts · 共振×2 · 热度 100.0
- **概述**：Rattle 函数用requires / ensures 契约进行注释，这些契约以 AnTT 表示。
- **核心与特点**：
  - 快速编译：Rattle 的目标是比 Rust 快 10 倍的调试构建和快速增量构建，从编辑到二进制文件的时间不到 100 毫秒…
  - 经过验证的 zlib，解压缩整个文件的速度大约是 libdeflate 的 1.5 倍，libdeflate 是我们初步基准测试中最快的未经验证的库。
  - 更多目标：如何在多个目标架构和操作系统上验证 Crate 包？
- **工程评估**：跨 2 个平台讨论。

#### 2. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `持续跟踪` · HN 1885 pts · 热度 100.0
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 3. [Opus 5.6 无法编写分词器](https://news.ycombinator.com/item?id=50999227)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 1121 pts · 热度 100.0
- **概述**：Opus 5.6 无法编写分词器。
- **核心与特点**：
  - 热评：是的，他们说这完全是有后备的块。从我们的下一个 Opus 模型开始，我们将阻止 LLM 预训练数据、分词器、模型架构的工作……
  - 热评：我在之前的帖子中发布了此内容，但我在 RAG 应用程序上遇到了类似的问题。
  - 热评：取消您的 Claude 订阅（如果可以的话，首先开源您的踪迹）。或者降级。我已经降级了 100 美元 -&gt; 20 美元，我们看看效果如何。

#### 4. [ollama/ollama](https://github.com/ollama/ollama)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `重点评估` · ★ 190,994 · 共振×2 · 热度 99.6
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 5. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 1344 likes · 聚合衍生×8 · 热度 99.5
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 8 个同源量化变体。

#### 6. [Meta 被指监听 Muse 对话](https://news.ycombinator.com/item?id=50989599)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 473 pts · 热度 98.7
- **概述**：当然，Meta 正在监视你与其人工智能模型的对话——他们怎么能抵抗呢？
- **核心与特点**：
  - 现在他们已经将其正式化，推出了“兴趣”：我们正在推出兴趣，这是一个可选的新连接器，使 Muse 能够…
  - 热评：开场白就说明了一切“当然他们这样做”。有了人工智能，甚至可以很容易地监视同事。
  - 热评：间谍活动是指在未经某人、团体或组织同意的情况下秘密监视、监听或收集有关他们的信息。

#### 7. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 20,022 · HN +2150 pts · 共振×2 · 热度 98.0
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 8. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 326,391 · 热度 94.8
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 9. [Anthropic 设计 Rattle 来阻止机器学习研究](https://news.ycombinator.com/item?id=50984921)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 301 pts · 热度 93.3
- **概述**：Anthropic 设计 Rattle 来阻止机器学习研究。
- **核心与特点**：
  - 热评：我觉得更有可能的是，拨浪鼓是一种 Vibe Coding，不完整的研究预览……是不是更有可能它只是有缺陷且不完整？
  - 热评：同样，我不希望我的电子邮件连接到我的推理提供商。我也不希望我的编程语言与它们连接。
  - 热评：从 emrah 在此分享的完整文章可以清楚地看出，Rattle 是为破坏而设计的。

#### 10. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 202,655 · 热度 92.0
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 11. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 658 likes · 热度 90.0
- **概述**：Clef-2 是一个多模态决策模型。
- **核心与特点**：
  - 骨干网：BF16 中的 Qwen/Qwen4-35B-A3B，包括其视觉编码器。
  - 联合模式头：一个变压器头，读取主干的最终隐藏状态并对所有问题的选项进行联合评分。
  - 输出：每个允许的选项一个 logit。对每个问题应用 softmax 来获取概率。

#### 12. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 2245 likes · 聚合衍生×5 · 热度 88.0
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 5 个同源量化变体。

#### 13. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 4562 likes · 聚合衍生×4 · 热度 84.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 14. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 11132 likes · 聚合衍生×10 · 热度 83.9
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 10 个同源量化变体。

#### 15. [OpenAI Voyager 简介](https://openai.com/index/voyager)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN +568 pts · 共振×2 · 热度 83.8
- **概述**：OpenAI Voyager 是一个新计划，让公司和研究人员能够实现人工智能功能的下一个重大飞跃，以解决长期存在的问题并实现以前不可能实现的目标……。
- **核心与特点**：
  - 热评：作为消费者，未来看起来有点严峻，因为两层系统正在（快速）制定，可能会持续越来越长的期限，类似于……
- **工程评估**：跨 2 个平台讨论。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [Native-RUA：超越行动政策学习使用机器人](https://arxiv.org/abs/2612.28879)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `重点评估` · ▲ 21 upvotes · E1_research_paper · 🏭 制造 `98`
- **概述**：机器人操纵需要精确的运动以及在场景变化或运动失败时修改计划的能力。
- **核心与特点**：
  - 机器人交互智能体(Agent)将预训练的视觉语言模型（VLM）扩展到多轮控制，通常将感知和抓取委托给外部……
  - 我们展示了 Native-RUA，这是一个经过培训的开源重 VLM，可以根据 RGB 视图和机器人状态编写可执行的 Python 子目标。
  - VLM 在 2D 中定位目标，校准后的相机几何形状将这些点提升到 3D 锚点以实现对象相对运动。
- **工程评估**：制造 / 物理 AI 相关（98 分） · 附带开源代码仓。

#### 2. [视频生成模型真的能学会推理吗？](https://arxiv.org/abs/2612.19990)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `持续跟踪` · ▲ 60 upvotes · E1_research_paper
- **概述**：单独的后训练并不能让视频生成模型学习可泛化的视觉推理；它们仅在熟悉的任务模式上有所改进，而在未见过的或组合规则的任务上失败，这表明大规模……。
- **核心与特点**：特点：标签 pretrained video generation models, visual reasoning, post-training, generalizable reasoning，关联代码仓 videogym/videogym。
- **工程评估**：附带开源代码仓。

#### 3. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 5,028 · E2_early_breakout
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 10-14 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - 请参阅 docs/architecture.md 和 v0.4.0 架构说明。
  - 本地确认门：风险操作将暂停，直到您单击本地桌面叠加层上的“确认”。
  - MCP 调用者和合成事件无法批准它。

#### 4. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 38,784 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 5. [哪些具体推理领域很重要？ VLA 的干预引导紧凑文本界面](https://arxiv.org/abs/2612.32213)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理 / 端侧大模型与本地推理` · `远期风向` · 频道匹配 75 · E1_research_paper · 🏭 制造 `75`
- **概述**：视觉-语言-动作模型中的显式推理使我们能够在机器人行动之前检查和编辑决策。
- **核心与特点**：
  - 体现的思维链(CoT)的哪些部分值得保留，以及保持它们可编辑的成本是多少？
  - 我们对 1B 模型中的七个推理领域进行干预。
  - SparseSpec 在 3,330 个 LIBERO-90 剧集中取得了 91.0% 的成功率。
- **工程评估**：制造 / 物理 AI 相关（75 分）。

#### 6. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ★ 1,755 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 7. [web-casa/divemakeup](https://github.com/web-casa/divemakeup)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `远期风向` · ★ 1,296 · E2_early_breakout
- **概述**：适用于 macOS 14+、Windows 和 Linux 的 OpenAI Skydive 开源约 30 MB Go 替代方案。
- **核心与特点**：
  - 实时语音、点击屏幕注释、默认只读、BYOK（Qwen、Gemini Live、OpenAI、Ollama）和 MCP。
  - 4 层模型工作室和配置文件：4 个一键配置文件（离线练习、本地私有、平衡混合、旗舰云）、L0/L1/L2/L3…
  - Whiteboard DSL v2 &amp; $0 GuideMode：60fps 渐进式矢量墨迹笔画、bbox 反馈 + 增量擦除（ids）、$0 本地 GuideMode &amp;…

#### 8. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · ♥ 752 likes · E2_early_breakout · 🏭 制造 `38`
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 9. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 1,131 · E2_early_breakout
- **概述**：适用于 AI Agent 和团队的开源上下文系统。
- **核心与特点**：
  - 具有内存等功能的 Agentic Dropbox：人员与 Agent 共享版本化文件和知识，每个代理都会获得其任务的引用上下文。
  - 一次调用会返回一项任务在其令牌预算内所需的引用段落和记忆：在 1,540 个 LoCoMo 问题上，输入 Token比…少 82%
  - 加载更少的工具：/mcp?toolsets=core,memory 加载核心和内存工具集，并通过以下方式削减代理加载每个连接的工具定义

#### 10. [WorldWalker：将导航作为通用代理的子任务](https://arxiv.org/abs/2612.30215)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 工业制造、产线互联与物理 AI` · `远期风向` · ▲ 2 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：扩展具有导航功能的通用编程 Agent，并通过监督微调和闭环强化学习对其进行训练，可以产生强大的体现导航性能，并且具有更小的…。
- **核心与特点**：特点：标签 embodied AI, vision-language models, vision-and-language navigation, general-purpose agents，关联代码仓 zyt-aim/worldwalker。
- **工程评估**：附带开源代码仓。

#### 11. [Delta3R：用于流式 3D 重建的 Delta 内存](https://arxiv.org/abs/2612.31363)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `持续跟踪` · ▲ 82 upvotes · E1_research_paper
- **概述**：流式 3D 重建可从视频流中在线恢复相机姿势和场景几何形状。
- **核心与特点**：
  - 为了应对这一挑战，我们提出了 Delta3R，这是一种围绕逐帧 Delta Attention (FDA) 构建的流式重建模型。
  - 配备定制的分块更新实现，与 token-wise KDA 相比，它可将模块级峰值内存减少约 40%。
  - 锚定滑动窗口注意力通过局部对应补充循环记忆，而中间摄像机监督和残差……
- **工程评估**：附带开源代码仓。

#### 12. [MassLab-SII/WorldAAKit](https://github.com/MassLab-SII/WorldAAKit)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · ★ 496 · E2_early_breakout · 🏭 制造 `38`
- **概述**：WorldAA 针对世界模型的统一评估工具包，涵盖视觉理解、视频生成、交互式世界响应和机器人控制。
- **核心与特点**：
  - WorldAAKit 是实现 WorldAA（世界人工分析）的开源评估工具包 - 一个表征世界的统一框架…
  - 闭环评估通过基准测试的推出来驱动模拟器。
  - 如果模型实现了至少一个被基准测试接受的协议，则可以评估该组合。

#### 13. [MiroHOI：从多视角人机交互到跨实体机器人学习](https://arxiv.org/abs/2612.32280)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 视觉、多模态与语音` · `远期风向` · 频道匹配 75 · E1_research_paper · 🏭 制造 `83`
- **概述**：从人类行为中学习是通向灵巧、通用的身体智能的可扩展途径。
- **核心与特点**：
  - 然而，将人类演示转变为跨实体机器人策略需要捕获完整的人-物体-场景交互……
  - 我们的视觉校准将相机连接到一个没有棋盘或标记装备的单一公制世界框架中，我们在其中重建……
  - 然后，重定向算法将重建的人类交互映射到跨实施例的机器人上。
- **工程评估**：制造 / 物理 AI 相关（83 分）。

#### 14. [遵循指令还是选择行为？ LIBERO 上 $π_{0.5}$ 的实证研究](https://arxiv.org/abs/2612.32277)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `远期风向` · 频道匹配 75 · E1_research_paper · 🏭 制造 `75`
- **概述**：视觉-语言-行动 (VLA) 政策在 LIBERO 基准上的成功率接近 100%。
- **核心与特点**：
  - 然而，最近的研究表明，当设置发生变化时，这些策略并不稳健，并且它们在很大程度上忽略了更改后的指令。
  - 目前尚不清楚这种弱点是特定于语言理解还是反映了该政策的更根本的限制。
  - 在本文中，我们提出了一项在 LIBERO 上通过 24 个模拟实验（10,059 集）进行微调的 $π_{0.5}$ 的系统研究。
- **工程评估**：制造 / 物理 AI 相关（75 分）。

#### 15. [相同的目标，不同的时刻：用于 VLA 延续的残差引导时间重采样](https://arxiv.org/abs/2612.32184)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `远期风向` · 频道匹配 75 · E1_research_paper · 🏭 制造 `75`
- **概述**：持续调整适应任务的视觉-语言-行动（VLA）政策旨在在有限的培训预算下提高绩效。
- **核心与特点**：
  - 我们引入残差引导时间重采样 (ReTime)，它使用冻结启动策略中的流匹配残差来确定优先级……
  - 在具有 Florence 主干的 SimplerEnv 上，500 个额外的更新将成功率比起始策略提高了 24.91 个百分点，并将成功率提高了 12.76 个百分点。
  - 在单独的消融中，在同一时间提案下添加重要性校正将严格成功率提高了 4.69 个百分点。
- **工程评估**：制造 / 物理 AI 相关（75 分）。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 273 条 · 精选 Top 5）

#### 1. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · +47.8/天 (实测26h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 2. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `99.6` · 分级 `重点评估` · +103.1/天 (实测26h)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 3. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **信号指标**：热度 `99.5` · 分级 `重点评估` · +227.7/天 (实测26h)
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 8 个同源量化变体。

#### 4. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **信号指标**：热度 `98.0` · 分级 `重点评估` · +6393.4/天 (实测26h)
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 5. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.8` · 分级 `重点评估` · +550.0/天 (实测26h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 🤖 AI Agent 与 AI 编程工程（匹配 255 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.8` · 分级 `重点评估` · +550.0/天 (实测26h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.0` · 分级 `重点评估` · +3158.8/天 (实测26h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 3. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.7` · 分级 `重点评估` · +378.6/天 (实测26h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 4. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.6` · 分级 `重点评估` · +132.1/天 (实测26h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

#### 5. [garrytan/gstack](https://github.com/garrytan/gstack)
- **信号指标**：热度 `90.0` · 分级 `重点评估` · +142.4/天 (实测26h)
- **概述**：gstack：您可以信任的交付 Agent 编写的代码。
- **核心与特点**：
  - 审查、QA、破坏性命令警卫和带有自己证据的 PR，用于 Claude Code 和其他编程 Agent。
  - /gstack-ship 审查小组发现了 78.9% 的植入错误，而在 Claude Opus 5.5（2026 年 11 月 23 日）上简单阅读时发现了 42.2%。
  - 守卫捕获了 98.1% 的破坏性命令（2026 年 11 月 21 日）。

#### 👁️ 视觉、多模态与语音（匹配 140 条 · 精选 Top 5）

#### 1. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **信号指标**：热度 `99.5` · 分级 `重点评估` · +227.7/天 (实测26h)
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 8 个同源量化变体。

#### 2. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **信号指标**：热度 `90.0` · 分级 `重点评估` · +42.2/天 (实测26h)
- **概述**：Clef-2 是一个多模态决策模型。
- **核心与特点**：
  - 骨干网：BF16 中的 Qwen/Qwen4-35B-A3B，包括其视觉编码器。
  - 联合模式头：一个变压器头，读取主干的最终隐藏状态并对所有问题的选项进行联合评分。
  - 输出：每个允许的选项一个 logit。对每个问题应用 softmax 来获取概率。

#### 3. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.5` · 分级 `重点评估` · +514.4/天 (实测26h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 使用 Claude Code、Codex 或 HyperFrames Studio 应用程序编辑您的素材、创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 4. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `88.0` · 分级 `重点评估` · +217.4/天 (实测26h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 5 个同源量化变体。

#### 5. [huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `86.5` · 分级 `重点评估` · +51.5/天 (实测26h)
- **概述**：这是 Qwen/Qwen4-35B-A3B 的未经审查版本，通过删节创建（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 这是一个粗略的概念验证实现，可以在不使用 TransformerLens 的情况下消除 LLM 模型中的拒绝。
  - 该补丁还支持ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF量化版本。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 9 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 93 条 · 精选 Top 5）

#### 1. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · +47.8/天 (实测26h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 2. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `81.4` · 分级 `重点评估` · +90.0/天 (实测26h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 3. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `重点评估` · +45.0/天 (实测26h)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 4. [baidu-baige/LoongSage：轻量易用的大模型强化学习框架](https://hellogithub.com/repository/79535c08dcab4a818765f2ddfe133e6f)
- **信号指标**：热度 `76.0` · 分级 `持续跟踪` · +1.7/天 (实测26h)
- **概述**：面向前沿大语言模型(LLM)的生产级、高效 Agentic RL 框架，具有经过验证的配方。
- **核心与特点**：
  - 这有效地消除了减慢全局训练速度的长尾请求，在我们的实验中将吞吐量提高了 39%。
  - \[2026年12月\]增加了对Qwen4-35B-A3B的支持；请参阅conf/qwen4_35b_a3b/中的 DAPO 和 SWE 食谱！
  - \[2026-10\] 添加了对 DeepSeek-V4.1-Flash 的 QAT 支持和新的 RLCD2 配方！

#### 5. [用图像揭开思维的神秘面纱](https://arxiv.org/abs/2612.12272)
- **信号指标**：热度 `76.0` · 分级 `重点评估` · 增速待积累 (unknown)
- **概述**：系统性消融表明，用图像思考的主要功能是作为一种学习的分辨率填补空白策略，而不是一般的推理支架，其增益与分辨率不匹配和裁剪反馈相关。
- **核心与特点**：特点：标签 Thinking With Images (TWI), multimodal intelligence, supervised fine-tuning (SFT), reinforcement learning (RL)，关联代码仓 irisicy4/demystifyingtwi。
- **工程评估**：附带开源代码仓。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 109 条 · 精选 Top 5）

#### 1. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `99.6` · 分级 `重点评估` · +103.1/天 (实测26h)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 2. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `89.3` · 分级 `重点评估` · +167.7/天 (实测26h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 通过 AI/ML API 运行 Muse Glimmer 1.5 30B Uncensored。
  - BF16 适配器单独测量 KLD 与原始适配器相比为 0.0077 (top-1 97.0%)；之前的每层强度 1.0 适配器测量为 0.0165…
  - 还为标准 GGUF 提供了 1 级 LoRA 适配器。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 3. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `88.0` · 分级 `重点评估` · +217.4/天 (实测26h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 5 个同源量化变体。

#### 4. [huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `86.5` · 分级 `重点评估` · +51.5/天 (实测26h)
- **概述**：这是 Qwen/Qwen4-35B-A3B 的未经审查版本，通过删节创建（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 这是一个粗略的概念验证实现，可以在不使用 TransformerLens 的情况下消除 LLM 模型中的拒绝。
  - 该补丁还支持ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF量化版本。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 9 个同源量化变体。

#### 5. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `84.0` · 分级 `重点评估` · +211.8/天 (实测26h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 🗄️ 数据工程、数据库与知识检索（匹配 60 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.7` · 分级 `重点评估` · +378.6/天 (实测26h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `83.0` · 分级 `重点评估` · +409.5/天 (实测26h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.5` · 分级 `重点评估` · +380.4/天 (实测26h)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 4. [MnemoCore v7.0.2：用于编程 Agent 的本地优先 SQLite 内存和只读 MCP 服务器](https://discuss.huggingface.co/t/mnemocore-v7-0-2-local-first-sqlite-memory-and-read-only-mcp-server-for-coding-agents/194015)
- **信号指标**：热度 `70.7` · 分级 `持续跟踪` · +4.7/天 (实测26h)
- **概述**：MnemoCore v7.0.2：用于编程 Agent 的本地优先 SQLite 内存和只读 MCP 服务器。
- **核心与特点**：
  - 涉及方向：抱脸讨论

#### 5. [Graphicle-AI/graphicle](https://github.com/Graphicle-AI/graphicle)
- **信号指标**：热度 `58.3` · 分级 `持续跟踪` · +0.9/天 (实测26h)
- **概述**：在一个 Rust 程序中为您的编程 Agent 提供代码图和内存。
- **核心与特点**：
  - 适用于 Claude Code、Codex、Cursor 和任何 MCP 客户端。
  - Graphify，移植到 Rust。
  - 引用预算的背景。图形上下文和 MCP 工具返回摘录及其来源，而不调用模型。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 187 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.8` · 分级 `重点评估` · +550.0/天 (实测26h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.0` · 分级 `重点评估` · +3158.8/天 (实测26h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 3. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.7` · 分级 `重点评估` · +378.6/天 (实测26h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 4. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.6` · 分级 `重点评估` · +132.1/天 (实测26h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

#### 5. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.5` · 分级 `重点评估` · +514.4/天 (实测26h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 使用 Claude Code、Codex 或 HyperFrames Studio 应用程序编辑您的素材、创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 71 条 · 精选 Top 5）

#### 1. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **信号指标**：制造相关 `38` · 热度 `72.2` · 分级 `持续跟踪` · +41.2/天 (实测26h)
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 2. [KingNish/Chotu-TTS-v0.3](https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- **信号指标**：制造相关 `38` · 热度 `61.9` · 分级 `持续跟踪` · +45.9/天 (实测26h)
- **概述**：代码、示例和培训：github.com/KingNish24/chotu-tts。
- **核心与特点**：
  - v0.3 架构详细信息（792,489 参数·ONNX Opset 17·24 kHz）
  - FFT 安全 INT8 量化 + ORT 图形优化：在单个低于 1 MB ONNX 文件内保留声码器相位精度。
  - 紧凑型流式 FFT 声码器：内置 n_fft=512、n_bins=257、ola_tail=212、精确的 COLA sqrt-Tukey 窗口和 14 KB radix-16x32…

#### 3. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **信号指标**：热度 `60.0` · 分级 `重点评估` · +196.8/天 (实测26h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 4. [commaai/openpilot](https://github.com/commaai/openpilot)
- **信号指标**：制造相关 `8` · 热度 `59.4` · 分级 `持续跟踪` · +98.4/天 (实测26h)
- **概述**：openpilot 是一个机器人操作系统。
- **核心与特点**：
  - 目前，它升级了 300 多辆支持的汽车的驾驶员辅助系统。
  - 支持的汽车：确保您拥有超过 325 辆支持的汽车之一。
  - 我们在包含 10 个逗号设备的测试室中运行最新的 openpilot，不断重放路线。

#### 5. [PrimePCB：自主 Agent 能否实现电路板的物理设计收敛？](https://arxiv.org/abs/2612.31262)
- **信号指标**：制造相关 `30` · 热度 `59.4` · 分级 `远期风向` · 增速待积累 (unknown)
- **概述**：虽然自主 Agent 越来越多地掌握软件代码和符号推理，但综合物理硬件仍然是一个未跨越的鸿沟。
- **核心与特点**：
  - 为了弥补这一差距，我们推出了 PrimePCB，这是一个源自现实世界开放硬件的基准测试，它挑战代理商对未布线的布局和布线…
  - 评估16个前沿系统，总体试验成功率为17.2%。
  - 最好的 avg@3 为 52.7%，任务覆盖率达到 76.0%，三个试验的最高可重复闭合率为 26.0%。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `正常` | 63 | 12429 | 63 papers (5 cats) |
| `devto` | `devto` | `部分成功` | 25 | 657 | python: HTTP 429; rust: HTTP 429 |
| `discourse_forums` | `community` | `正常` | 37 | 799 | 37 topics across 4 tech forums |
| `external_hotlist` | `community` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `github_rising` | `github` | `正常` | 202 | 7488 | 202 rising repos |
| `github_trending` | `github` | `正常` | 159 | 13711 | 159 repos across 13 pages |
| `hackernews` | `hackernews` | `正常` | 99 | 2547 | 99 HN stories |
| `hellogithub` | `community` | `正常` | 15 | 1256 | 15 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `正常` | 80 | 272 | 80 models |
| `huggingface_papers` | `huggingface` | `正常` | 40 | 308 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `正常` | 30 | 218 | 30 spaces |
| `lobsters` | `lobsters` | `正常` | 20 | 298 | 20 Lobsters stories |
| `reddit` | `reddit` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `rss_feeds` | `rss` | `正常` | 287 | 10306 | 287 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `正常` | 18 | 690 | 18 V2EX tech topics |
| `x` | `x` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
