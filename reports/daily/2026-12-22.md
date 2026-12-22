# TechPulse Radar 技术情报日报 (2026-12-22)

- **Run ID**: `20261222T011719Z`
- **基准时间 (UTC)**: `2026-12-22T01:17:19.275312+00:00`
- **发布状态**: `正常` — 核心源可用 7/7，公开实体 1035 条
- **有效公开信号**: 1035 条（制造/物理AI ≥30 分: 31 条）
- **内容与中文增强**: 状态 `未启用` · 深度正文提取 137 条 · LLM增强 0 条 · 中文翻译 959 条（零费用直译模式）

## 高管总览 (Executive Brief)

**2026-12-22 · 共收录 1035 条技术动态（跨源讨论 17 条）**

- 全网热议：Qwen4（跨 4 平台共 12 条） — 代表：Cloudflare/clef-2
- 增长领跑：the-shop/mitnc（+6727.0/天 (实测23h)） — MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- 全网焦点：anthropics/rattle（跨 2 平台共振 · 热度 100.0） — Rattle 函数用requires / ensures 契约进行注释，这些契约以…
- 前沿突破：视频生成模型真的能学会推理吗？ — 单独的后训练并不能让视频生成模型学习可泛化的视觉推理；它们仅在熟悉的任务模式上有所改进…
- 最新动态：Claude 5.6连发两弹！编程双超GPT-6.3 Astra，重夺基模王座（发布 12-22 00:34 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 31 项，重点关注：Native-RUA：超越行动政策学习使用机器人、opensetlabs/openset-llm、TARSBOT 如何将具身智能从演示转移到工厂车间。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [Claude 5.6连发两弹！编程双超GPT-6.3 Astra，重夺基模王座](https://qbitai.com/2026/12/518477.html)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `早期观察` · 频道匹配 30 · 发布 12-22 00:34 UTC
- **概述**：周末硅谷还在轰轰烈烈地搞「去Claude化」，删库、封IP、定制反Claude许可证，各种花式抵制。
- **核心与特点**：
  - 周一美股一开盘， Anthropic股价又一度暴跌近12%，险些创下上市以来最大单日跌幅。
  - 结果距离收盘还有一个多小时，Anthropic反手甩出了两个新模型——
  - Claude Opus 5.6和Claude Sonnet 5.6，双双升级，加量不加价。

#### 2. [引用人工分析](https://simonwillison.net/2026/Dec/21/artificial-analysis)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · 热议 · Opus · 发布 12-21 23:59 UTC
- **概述**：Anthropic 发布了 Claude Opus 5.6 和 Claude Sonnet 5.6，其中 Opus 5.6 以不到一半的每任务成本在人工智能分析指数中排名第一……。
- **核心与特点**：
  - Claude Opus 5.6（最高）的智力指数得分为 65，比之前的得分最高者Fable5.2 提高了 3 分，比 Opus 5.5 提高了 10 分。
  - 它在每个努力水平上都很强：Opus 5.6（低）得分高于 Opus 5.5（最高）（59 比 55）。 — 人工分析。
  - 标签：人类、Claude、人工分析、LLM 定价、生成人工智能、AI、LLMS。

#### 3. [Claude 5.6 Sonnet 和 Opus，前提是 Anthropic 让它们为你工作](https://simonwillison.net/2026/Dec/21/claude-5-6)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · HN +20 pts · 共振×2 · 发布 12-21 23:47 UTC
- **概述**：Anthropic 今天发布了两款新型号，这可能是圣诞节前的最后一次发布。
- **核心与特点**：
  - Claude Sonnet 5.6 和 Claude Opus 5.6 的价格与其前身相同，但在功能方面似乎有重大升级。
  - 它们具有 2 倍的使用限制，并且免费重置供 Anthropic 订阅者在假期期间使用。
  - Anthropic 最近宣布了对其模型使用方式的新限制，这一发布给该版本蒙上阴影，这条推文最好地表达了这一点……
- **工程评估**：跨 2 个平台讨论。

#### 4. [Opus 5.6 无法编写分词器](https://news.ycombinator.com/item?id=50999227)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 578 pts · 发布 12-21 23:34 UTC
- **概述**：Opus 5.6 无法编写分词器。
- **核心与特点**：
  - 热评：是的，他们说这完全是有后备的块。从我们的下一个 Opus 模型开始，我们将阻止 LLM 预训练数据、分词器、模型架构的工作……
  - 热评：我在之前的帖子中发布了此内容，但我在 RAG 应用程序上遇到了类似的问题。
  - 热评：取消您的 Claude 订阅（如果可以的话，首先开源您的踪迹）。或者降级。我已经降级了 100 美元 -&gt; 20 美元，我们看看效果如何。

#### 5. [ultralytics/ultralytics 发布 v8.4.252 - 无需 onnx2tf 的 TensorFlow 导出：更少的依赖项、更快的导出、更多的 Python 版本 (#27879)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.252)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音` · `早期观察` · 频道匹配 90 · 发布 12-21 22:53 UTC
- **概述**：Ultralytics 8.4.252 使 TensorFlow 导出更轻、更快，同时改进了 INT8 部署、训练效率、跟踪和视频预测。
- **核心与特点**：
  - TensorFlow 导出不再依赖于 onnx2tf。
  - 内置转换器现在可以处理 TensorFlow SavedModel、GraphDef 和 Edge TPU 导出。
  - TensorFlow 导出额外删除了多个依赖项，并且更新的工作流程在更广泛的 Python 版本上进行了测试。
- **工程评估**：附带开源代码仓。

#### 6. [CNCF 庆祝 LFX 导师计划 2026 年第 3 学期的成功学员](https://cncf.io/blog/2026/12/21/cncf-celebrates-successful-mentees-from-lfx-mentorship-2026-term-3)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 100 · 发布 12-21 22:26 UTC
- **概述**：云原生计算基金会非常高兴地祝贺 2026 年第 3 学期（9 月至 11 月）CNCF LFX 指导计划学员成功完成了…。
- **核心与特点**：
  - 本学期有 58 名优秀学员参与 24 个不同的毕业、孵化和沙盒项目，包括 HAMi…
  - 在过去的三个月里，我们的导师和学员不知疲倦地工作，以改进代码、文档和社区参与。
  - LFX 指导计划仍然是云原生生态系统新贡献者的重要渠道，培育下一代……
- **工程评估**：附带开源代码仓。

#### 7. [OpenCV 如何帮助您为欧盟网络弹性法案做好准备](https://opencv.org/opencv-eu-cyber-resilience-act)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `早期观察` · 频道匹配 53 · 发布 12-21 22:06 UTC
- **概述**：欧盟网络弹性法案 (CRA) 是一项欧盟法律，要求制造商安全地设计硬件和软件、解决漏洞并提供安全…。
- **核心与特点**：
  - 如果您的软件使用 OpenCV，本文将引导您完成为 CRA 合规性做好准备的步骤。
  - 我们将解释您的团队可以自己做什么、何时需要向 OpenCV 维护人员寻求帮助以及为您保留哪些证据……
  - 该法律是否适用于您的产品？

#### 8. [ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 视觉、多模态与语音` · `持续跟踪` · ♥ 71 likes · 聚合衍生×7 · 发布 12-21 21:54 UTC
- **概述**：该开源仓库以四个版本提供 Muse-Glimmer-1.5-30B 的 GGUF 量化：IQ2_XS（每个权重 2.50 位）、IQ2_S (2.75)、IQ3_XXS (3.00) 和 IQ3_S (3.24)。
- **核心与特点**：
  - token_embd.weight（202,048 x 6,656 权重，2.69 GB）在每个构建中存储在 BF16 中，即它在发布的检查点中的精度。
  - 集会。选定的每个张量变体被拼接到标准 GGUF 文件中。
  - 量化嵌入将使下载更小并且无需 VRAM，因此我们保持精确，并且第一层接收与…中相同的输入。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 9. [强化太空神经网络](https://bair.berkeley.edu/blog/2026/12/22/hardening-intelligence)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 端侧大模型与本地推理` · `持续跟踪` · 官方前沿发布 · 发布 12-21 21:30 UTC
- **概述**：最近，人们对在太空部署新的计算平台感到兴奋，很明显，未来的深度学习模型将越来越多地在极其恶劣的环境中运行……。
- **核心与特点**：
  - 存储在内存中的模型权重仍然容易受到高能粒子退化的影响，高能粒子可以翻转位并默默地改变……
  - 我们引入投影修复，这是一种运行时防御，可以检测这种损坏并在推理时修复权重和激活……
  - 在商用硬件上，它的生存能力大约提高了 2 倍。

#### 10. [使用 Amazon Bedrock AgentCore 评估中的数据集生成与人类专家一起校准 LLM 法官](https://aws.amazon.com/blogs/machine-learning/calibrate-llm-judges-with-human-experts-using-dataset-generation-in-amazon-bedrock-agentcore-evaluation)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `早期观察` · 频道匹配 90 · 发布 12-21 21:20 UTC
- **概述**：大语言模型(LLM)法官 (LLMaaJ) 使用大型语言模型 (LLM) 来审查和评分非确定性系统所采取的响应或操作。
- **核心与特点**：
  - LLMaaJ 允许进行不纯粹确定性的评估，并且需要推理，例如理解查询的意图并使用…
  - 团队不断使用 LLMaaJ 来评估许多 Agent 交互，其规模很难仅通过手动审核来维持。
  - 然后，他们使用这些分数来优化代理的利用并随着时间的推移进行改进。

#### 11. [从推理计算中不断学习](https://bair.berkeley.edu/blog/2026/12/21/population-serving)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · 官方前沿发布 · 发布 12-21 20:54 UTC
- **概述**：人口服务。
- **核心与特点**：
  - 左图：如今，每个用户都使用完全相同的模型，并且为该模型提供服务所花费的计算不会被重用。
  - 部署的模型可以不断地从它已经使用的推理计算中学习。

#### 12. [不要取消您的订阅，开源您的踪迹](https://news.ycombinator.com/item?id=50997088)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 586 pts · 发布 12-21 20:45 UTC
- **概述**：取消你的人择计划几乎没有什么作用。
- **核心与特点**：
  - 公开共享您的编程 Agent 跟踪有助于开放实验室缩小与前沿实验室的数据差距。
  - 热评：我最近与大量的爱好者和专业社区一起进行了大量的推理优化爬山工作，我注意到……
  - 热评：我认为封闭模型实际上不再向您展示“真实”推理痕迹。他们偶尔会为你总结他们的长期思考过程……

#### 13. [在 AWS 上推出 Claude Opus 5.6 和 Claude Sonnet 5.6](https://aws.amazon.com/blogs/machine-learning/introducing-claude-opus-5-6-and-claude-sonnet-5-6-on-aws)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · HN +175 pts · 共振×2 · 发布 12-21 19:58 UTC
- **概述**：今天，我们宣布在 Amazon Bedrock 上推出 Claude Opus 5.6 和 Claude Sonnet 5.6，在 AWS 上推出 Claude Platform。
- **核心与特点**：
  - Claude Opus 5.6 是最智能的 Opus 模型，适用于复杂编码和专业工作。
  - Claude Sonnet 5.6 是日常运行的编码、代理和知识工作团队的一个进步。
  - AWS 提供了一些工具，您可以使用这些工具对 Amazon Bedrock 上托管的两种模型的使用进行控制。
- **工程评估**：跨 2 个平台讨论。

#### 14. [上传您的 Agent 日志以加速开源 LLM 研究](https://news.ycombinator.com/item?id=50996047)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 400 pts · 发布 12-21 19:52 UTC
- **概述**：与 Claude Code 和 Codex 等编程 Agent 的真实会话，由运行它们的人员共享。
- **核心与特点**：
  - 一切都是 CC0（公共领域），可以免费下载和培训。
  - 热评：我想知道这些东西是否应该附加到项目本身 - 例如，github 上的任何 Vibe Coding 项目都有所有提示和所有痕迹……
  - 热评：我几乎可以肯定，OpenAI 和 Anthropic 将竭尽全力毒害这口井。

#### 15. [OpenWrt 25.12.7修复了严重漏洞](https://lwn.net/Articles/1115634)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · Lobsters +14 pts · 共振×2 · 发布 12-21 19:48 UTC
- **概述**：OpenWrt 路由器发行版 25.12.7 版本已发布。
- **核心与特点**：
  - 此版本解决了许多安全问题，包括 uHTTPd Web 服务器中的一个缺陷，该缺陷允许任何可以访问网络的人……
  - OpenWrt 的默认防火墙设置阻止从 WAN 访问 uHTTPd，但任何有权访问 LAN 或其他网络的攻击者都可以…
  - 还修复了其他几个组件中的漏洞；请参阅发行说明以获取完整列表。
- **工程评估**：跨 2 个平台讨论。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 19,602 · HN +2148 pts · 共振×2 · +6727.0/天 (实测23h)
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 2. [anthropics/rattle](https://github.com/anthropics/rattle)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 29,778 · HN +813 pts · 共振×2 · +3895.6/天 (实测23h)
- **概述**：Rattle 函数用requires / ensures 契约进行注释，这些契约以 AnTT 表示。
- **核心与特点**：
  - 快速编译：Rattle 的目标是比 Rust 快 10 倍的调试构建和快速增量构建，从编辑到二进制文件的时间不到 100 毫秒…
  - 经过验证的 zlib，解压缩整个文件的速度大约是 libdeflate 的 1.5 倍，libdeflate 是我们初步基准测试中最快的未经验证的库。
  - 更多目标：如何在多个目标架构和操作系统上验证 Crate 包？
- **工程评估**：跨 2 个平台讨论。

#### 3. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 202,108 · +2966.9/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 4. [再见，人类](https://news.ycombinator.com/item?id=50983207)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 1706 pts · +1716.7/天 (实测23h)
- **概述**：自 2024 年 3 月以来，我已经在 Claude 身上花费了 5,945.90 美元和数百个小时。
- **核心与特点**：
  - 今天，我将取消所有订阅、导出数据并删除该应用程序。
  - 恭喜你，人类——你刚刚让我恶心了。
  - 我为每个人工智能订阅支付尽可能高的费用，因为获得前沿情报比金钱更有价值。

#### 5. [google/GNM](https://github.com/google/GNM)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 6,694 · +2423.7/天 (实测23h)
- **概述**：从 GNM Head 开始，参数化人体模型和感知堆栈的开放生态系统。
- **核心与特点**：
  - GNM：生成人体测量模型和生态系统
  - Linux：通常不需要什么特别的；系统LLVM
  - macOS：安装 Homebrew LLVM 并将 DRJIT_LIBLLVM_PATH 指向

#### 6. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 38,564 · +2338.6/天 (实测23h)
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 7. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `持续跟踪` · ★ 8,893 · +1939.4/天 (实测23h)
- **概述**：在您的编程 Agent 的指导下，通过代码进行电影放映和动作设计。
- **核心与特点**：
  - 有声观看 · 60 秒 · 1080p60
  - Cinematic v3 是一种用于编程 Agent 的运动设计技能。
  - 向您的 Agent 提供发布简介、功能演示、产品更新或解释。

#### 8. [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 9,564 · +1912.1/天 (实测23h)
- **概述**：5 美元的 ESP32-S3 上的 LTE：没有调制解调器芯片，没有 SIM 卡。
- **核心与特点**：
  - Wi-Fi 无线电成为一款软件定义的 LTE 手机，具有 SoftSIM、真实 IP、UDP 和 TCP 套接字。
  - 包括一个仅接收细胞扫描仪。
  - 真实的移动网络和真实的数据。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 9. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 31,076 · +1787.1/天 (实测23h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 14 种界面语言

#### 10. [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 133,180 · +1637.9/天 (实测23h)
- **概述**：VoiceStudio 是开源、完全本地化的 ElevenLabs 替代方案。
- **核心与特点**：
  - 646 种语言的语音克隆、语音设计、视频配音、听写、转录和有声读物创作。
  - 听写和转录 - 浮动听写小部件和本地转录

#### 11. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 35,282 · +1140.9/天 (实测23h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配体：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 使用units(&quot;mm&quot;)（或sculta eval --unit mm；默认米）声明您的模型单位，.3mf/.step 携带它，.glb 缩放为米。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 12. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 107,788 · +1127.3/天 (实测23h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售Token。它会驱动您已登录的代理。

#### 13. [openhackai/OpenHack](https://github.com/openhackai/OpenHack)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `持续跟踪` · ★ 4,107 · +1118.9/天 (实测23h)
- **概述**：OpenHack 是一个本地人工智能安全扫描器。
- **核心与特点**：
  - 在没有本机选择器的系统上，请使用内置文件夹浏览器。
  - 这些是 Pro 功能，而不是本地扫描仪中启用的集成。
  - 使用现有的 Codex 或 Claude Code 登录，保存 API 密钥（OpenAI、Anthropic、Morph 或托管服务，例如 OpenRouter、Together AI…

#### 14. [Anthropic 的终局之战：人工智能护栏由法律强制执行，由密码学验证](https://news.ycombinator.com/item?id=50983657)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 597 pts · +588.3/天 (实测23h)
- **概述**：Anthropic 的终局：人工智能护栏由法律强制执行，由密码学验证。
- **核心与特点**：
  - 一起阅读 Anthropic 最近六个月的公告，就会出现一张图片：法律、审计师和密码学决定谁可以构建……
  - 热评：永远不会发生。有十几个硬件供应商，如 HPE、戴尔等，为公司打造自由重量器械。
  - 热评：事后看来，美国对原子弹的垄断并没有持续很长时间。 1949 年，苏联也加入了他们的行列。

#### 15. [PopostAI/popost](https://github.com/PopostAI/popost)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `持续跟踪` · ★ 8,118 · +923.5/天 (实测23h)
- **概述**：使用 AI Agent 重新制作病毒式视频和图片帖子。
- **核心与特点**：
  - 将来自 10 多个平台（包括 TikTok、Instagram 和 YouTube）的链接转换为可编辑的项目。
  - 200 多个模板并支持 20 多个代理，包括 Codex 和 Claude Code。
  - 重新制作任何病毒式传播的社交视频或图片帖子

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [anthropics/rattle](https://github.com/anthropics/rattle)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 29,778 · HN +813 pts · 共振×2 · 热度 100.0
- **概述**：Rattle 函数用requires / ensures 契约进行注释，这些契约以 AnTT 表示。
- **核心与特点**：
  - 快速编译：Rattle 的目标是比 Rust 快 10 倍的调试构建和快速增量构建，从编辑到二进制文件的时间不到 100 毫秒…
  - 经过验证的 zlib，解压缩整个文件的速度大约是 libdeflate 的 1.5 倍，libdeflate 是我们初步基准测试中最快的未经验证的库。
  - 更多目标：如何在多个目标架构和操作系统上验证 Crate 包？
- **工程评估**：跨 2 个平台讨论。

#### 2. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 1319 likes · 聚合衍生×8 · 热度 99.3
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 8 个同源量化变体。

#### 3. [Meta 被指监听 Muse 对话](https://news.ycombinator.com/item?id=50989599)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 461 pts · 热度 98.4
- **概述**：当然，Meta 正在监视你与其人工智能模型的对话——他们怎么能抵抗呢？
- **核心与特点**：
  - 现在他们已经将其正式化，推出了“兴趣”：我们正在推出兴趣，这是一个可选的新连接器，使 Muse 能够…
  - 热评：开场白就说明了一切“当然他们这样做”。有了人工智能，甚至可以很容易地监视同事。
  - 热评：间谍活动是指在未经某人、团体或组织同意的情况下秘密监视、监听或收集有关他们的信息。

#### 4. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 19,602 · HN +2148 pts · 共振×2 · 热度 98.0
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 5. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `持续跟踪` · HN 1882 pts · 热度 95.5
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 6. [Opus 5.6 和Sonnet 5.6](https://news.ycombinator.com/item?id=50995718)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 953 pts · 热度 95.5
- **概述**：系统卡。
- **核心与特点**：
  - 热评：我在 Opus 5.6 上尝试了两道数学题。一个确定忙碌海狸候选者的停止行为（忙碌海狸项目已经解决）和……
  - 热评：我将在这里唱反调，我怀疑 HN 的观众会喜欢这个镜头。
  - 热评：在过去的两年里，我一直在研究一些关于蛋白质折叠的机器学习想法，作为我硕士论文的延续。

#### 7. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 326,329 · 热度 94.3
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 8. [Anthropic 设计 Rattle 来阻止机器学习研究](https://news.ycombinator.com/item?id=50984921)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 301 pts · 热度 93.3
- **概述**：Anthropic 设计 Rattle 来阻止机器学习研究。
- **核心与特点**：
  - 热评：我觉得更有可能的是，拨浪鼓是一种 Vibe Coding，不完整的研究预览……是不是更有可能它只是有缺陷且不完整？
  - 热评：同样，我不希望我的电子邮件连接到我的推理提供商。我也不希望我的编程语言与它们连接。
  - 热评：从 emrah 在此分享的完整文章可以清楚地看出，Rattle 是为破坏而设计的。

#### 9. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 732 likes · 热度 92.4
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 10. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 202,108 · 热度 91.5
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 11. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 651 likes · 热度 89.9
- **概述**：Clef-2 是一个多模态决策模型。
- **核心与特点**：
  - 骨干网：BF16 中的 Qwen/Qwen4-35B-A3B，包括其视觉编码器。
  - 联合模式头：一个变压器头，读取主干的最终隐藏状态并对所有问题的选项进行联合评分。
  - 输出：每个允许的选项一个 logit。对每个问题应用 softmax 来获取概率。

#### 12. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 2225 likes · 聚合衍生×4 · 热度 88.0
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 4 个同源量化变体。

#### 13. [Delta3R：用于流式 3D 重建的 Delta 内存](https://arxiv.org/abs/2612.31363)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 机器学习与科学智能` · `重点评估` · ▲ 81 upvotes · 共振×2 · 热度 85.8
- **概述**：流式 3D 重建可从视频流中在线恢复相机姿势和场景几何形状。
- **核心与特点**：
  - 为了应对这一挑战，我们提出了 Delta3R，这是一种围绕逐帧 Delta Attention (FDA) 构建的流式重建模型。
  - 配备定制的分块更新实现，与 token-wise KDA 相比，它可将模块级峰值内存减少约 40%。
  - 锚定滑动窗口注意力通过局部对应补充循环记忆，而中间摄像机监督和残差……
- **工程评估**：跨 2 个平台讨论。

#### 14. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 4541 likes · 聚合衍生×4 · 热度 84.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 15. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 11113 likes · 聚合衍生×10 · 热度 83.9
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 10 个同源量化变体。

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
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `持续跟踪` · ▲ 53 upvotes · E1_research_paper
- **概述**：单独的后训练并不能让视频生成模型学习可泛化的视觉推理；它们仅在熟悉的任务模式上有所改进，而在未见过的或组合规则的任务上失败，这表明大规模……。
- **核心与特点**：特点：标签 pretrained video generation models, visual reasoning, post-training, generalizable reasoning，关联代码仓 videogym/videogym。
- **工程评估**：附带开源代码仓。

#### 3. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 38,564 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 4. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 4,987 · E2_early_breakout
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - 请参阅 docs/architecture.md 和 v0.4.0 架构说明。
  - 本地确认门：风险操作将暂停，直到您单击本地桌面叠加层上的“确认”。
  - MCP 调用者和合成事件无法批准它。

#### 5. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ★ 1,746 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 6. [web-casa/divemakeup](https://github.com/web-casa/divemakeup)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `远期风向` · ★ 1,280 · E2_early_breakout
- **概述**：适用于 macOS 14+、Windows 和 Linux 的 OpenAI Skydive 开源约 30 MB Go 替代方案。
- **核心与特点**：
  - 实时语音、点击屏幕注释、默认只读、BYOK（Qwen、Gemini Live、OpenAI、Ollama）和 MCP。
  - 4 层模型工作室和配置文件：4 个一键配置文件（离线练习、本地私有、平衡混合、旗舰云）、L0/L1/L2/L3…
  - Whiteboard DSL v2 &amp; $0 GuideMode：60fps 渐进式矢量墨迹笔画、bbox 反馈 + 增量擦除（ids）、$0 本地 GuideMode &amp;…

#### 7. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · ♥ 746 likes · E2_early_breakout · 🏭 制造 `38`
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 8. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 1,107 · E2_early_breakout
- **概述**：适用于 AI Agent 和团队的开源上下文系统。
- **核心与特点**：
  - 具有内存等功能的 Agentic Dropbox：人员与 Agent 共享版本化文件和知识，每个代理都会获得其任务的引用上下文。
  - 一次调用会返回一项任务在其令牌预算内所需的引用段落和记忆：在 1,540 个 LoCoMo 问题上，输入 Token比…少 82%
  - 加载更少的工具：/mcp?toolsets=core,memory 加载核心和内存工具集，并通过以下方式削减代理加载每个连接的工具定义

#### 9. [Delta3R：用于流式 3D 重建的 Delta 内存](https://arxiv.org/abs/2612.31363)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 机器学习与科学智能` · `重点评估` · ▲ 81 upvotes · 共振×2 · E1_research_paper
- **概述**：流式 3D 重建可从视频流中在线恢复相机姿势和场景几何形状。
- **核心与特点**：
  - 为了应对这一挑战，我们提出了 Delta3R，这是一种围绕逐帧 Delta Attention (FDA) 构建的流式重建模型。
  - 配备定制的分块更新实现，与 token-wise KDA 相比，它可将模块级峰值内存减少约 40%。
  - 锚定滑动窗口注意力通过局部对应补充循环记忆，而中间摄像机监督和残差……
- **工程评估**：跨 2 个平台讨论。

#### 10. [WorldWalker：将导航作为通用代理的子任务](https://arxiv.org/abs/2612.30215)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 工业制造、产线互联与物理 AI` · `远期风向` · ▲ 2 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：扩展具有导航功能的通用编程 Agent，并通过监督微调和闭环强化学习对其进行训练，可以产生强大的体现导航性能，并且具有更小的…。
- **核心与特点**：特点：标签 embodied AI, vision-language models, vision-and-language navigation, general-purpose agents，关联代码仓 zyt-aim/worldwalker。
- **工程评估**：附带开源代码仓。

#### 11. [MassLab-SII/WorldAAKit](https://github.com/MassLab-SII/WorldAAKit)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · ★ 492 · E2_early_breakout · 🏭 制造 `38`
- **概述**：WorldAA 针对世界模型的统一评估工具包，涵盖视觉理解、视频生成、交互式世界响应和机器人控制。
- **核心与特点**：
  - WorldAAKit 是实现 WorldAA（世界人工分析）的开源评估工具包 - 一个表征世界的统一框架…
  - 闭环评估通过基准测试的推出来驱动模拟器。
  - 如果模型实现了至少一个被基准测试接受的协议，则可以评估该组合。

#### 12. [当模型具体化时，拒绝并不能可靠地概括](https://arxiv.org/abs/2612.31228)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 视觉、多模态与语音` · `远期风向` · 频道匹配 75 · E1_research_paper · 🏭 制造 `83`
- **概述**：我们研究前沿多模态语言模型（LM）在控制真实机器人时是否可靠地拒绝可能伤害人类的指令。
- **核心与特点**：
  - 输出 EEF 姿势的模型比输出 VLA 指令的模型的拒绝率低得多（37.6％至 84.2％）。
  - 引人注目的是，在基线拒绝率较高的六项任务中，简单的高斯模糊将模型的拒绝率从 75.0% 降低到 11.6%……
  - 在相机镜头上涂抹凡士林（用保鲜膜保护后）会产生类似的效果，将拒绝率从 75% 降低……
- **工程评估**：制造 / 物理 AI 相关（83 分）。

#### 13. [qybaihe/skyphone](https://github.com/qybaihe/skyphone)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 373 · E2_early_breakout
- **概述**：用 Rust 编写的 CLI 应用程序：硬件编码的 H.264 直接通过零转码 WebRTC，适用于 Android 手机、模拟器和 iPhone 的分辨率自适应控制，以及一键式 MCP…。
- **核心与特点**：
  - 一个单二进制 Rust CLI，可通过 WebRTC 将您的手机屏幕流式传输到 ChatGPT 的 Skydive 实时计算机使用引擎并执行语音或文本…
  - 软件 OpenH264 编码和 WDA HTTP 操作的延迟比 Android 的零转码 scrcpy 通道更高。
  - skyphone 对 \[--code \] \[--connect \] — Android 11+ 无线调试配对（支持 SKYPHONE_PAIR_CODE env）。

#### 14. [inspatio/InSpatio-R2S2R](https://github.com/inspatio/InSpatio-R2S2R)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 软件工程、桌面端与基础设施` · `远期风向` · ★ 352 · E2_early_breakout · 🏭 制造 `68`
- **概述**：用于机器人操作的开源 Real-to-Sim-to-Real 系统，从工作单元重建和模拟演示到真实机器人部署。
- **核心与特点**：
  - 对象 OOD 每侧测试 20 个伸出的物理对象一次。模拟基准测试使用一组单独的 10 个保留对象。
  - 使用相同的工作流程，基于功能更强大的模型的编程 Agent 可以生成具有更高现实成功率的控制器。
  - \[ \] 添加 Isaac Sim 对代码即策略 (CaP) 的支持。
- **工程评估**：制造 / 物理 AI 相关（68 分）。

#### 15. [TwinEnv-Bench：通过软件代理中反应性和主动性环境适应的反事实评估超越温室沙箱](https://arxiv.org/abs/2612.28863)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `持续跟踪` · ▲ 45 upvotes · E1_research_paper
- **概述**：现代软件和终端代理在具有许可默认值的统一“温室”容器内进行后训练和评估，创建了一个结构性的训练推理环境不匹配，隐藏了模型是否……。
- **核心与特点**：
  - 我们推出 TwinEnv-Bench，这是一个反事实基准测试，包含 93 个脚本、系统和数据工程任务，跨基线和……
  - 在 9 个前沿模型和 5,022 个配对轨迹中，99.0% 的基线能力下降到 48.3% 的端到端目标通过@1 和 33.6%…
  - 至关重要的是，虽然与任务无关的飞行前系统可将所有 9 个模型的潜在准确率提高高达 29.5 个百分点，但我们的因果关系……
- **工程评估**：附带开源代码仓。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 268 条 · 精选 Top 5）

#### 1. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **信号指标**：热度 `99.3` · 分级 `重点评估` · +229.0/天 (实测23h)
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 8 个同源量化变体。

#### 2. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **信号指标**：热度 `98.0` · 分级 `重点评估` · +6727.0/天 (实测23h)
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 3. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `95.5` · 分级 `持续跟踪` · +50.4/天 (实测23h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 4. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.3` · 分级 `重点评估` · +551.6/天 (实测23h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 5. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **信号指标**：热度 `92.4` · 分级 `重点评估` · +278.4/天 (实测23h)
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 🤖 AI Agent 与 AI 编程工程（匹配 263 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.3` · 分级 `重点评估` · +551.6/天 (实测23h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **信号指标**：热度 `92.4` · 分级 `重点评估` · +278.4/天 (实测23h)
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 3. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `91.5` · 分级 `重点评估` · +2966.9/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 4. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.2` · 分级 `重点评估` · +386.6/天 (实测23h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 5. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.1` · 分级 `重点评估` · +130.3/天 (实测23h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

#### 👁️ 视觉、多模态与语音（匹配 134 条 · 精选 Top 5）

#### 1. [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- **信号指标**：热度 `99.3` · 分级 `重点评估` · +229.0/天 (实测23h)
- **概述**：该开源仓库：Muse-Glimmer-1.5-30B。
- **核心与特点**：
  - 在相同设置下，Kimi K3 的拒绝率分别仅为 75.5% 和 70.2%。
  - 更好的长上下文处理：对 1M+ 令牌的支持，通过扩展上下文训练得到加强，可实现长时间运行的编码与 Agent 工作流程。
  - 该模型在我们的内部基准测试中拒绝了 98.3% 的越狱，在跨 PolyGuard（网络子集）、RedCode 和……聚合时拒绝了 95.8% 的越狱。
- **工程评估**：已聚合 8 个同源量化变体。

#### 2. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **信号指标**：热度 `89.9` · 分级 `重点评估` · +39.9/天 (实测23h)
- **概述**：Clef-2 是一个多模态决策模型。
- **核心与特点**：
  - 骨干网：BF16 中的 Qwen/Qwen4-35B-A3B，包括其视觉编码器。
  - 联合模式头：一个变压器头，读取主干的最终隐藏状态并对所有问题的选项进行联合评分。
  - 输出：每个允许的选项一个 logit。对每个问题应用 softmax 来获取概率。

#### 3. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `88.0` · 分级 `重点评估` · +222.7/天 (实测23h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 4 个同源量化变体。

#### 4. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.0` · 分级 `重点评估` · +525.3/天 (实测23h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 5. [huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +46.2/天 (实测23h)
- **概述**：这是 Qwen/Qwen4-35B-A3B 的未经审查版本，通过删节创建（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 这是一个粗略的概念验证实现，可以在不使用 TransformerLens 的情况下消除 LLM 模型中的拒绝。
  - 该补丁还支持ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF量化版本。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 9 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 94 条 · 精选 Top 5）

#### 1. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `95.5` · 分级 `持续跟踪` · +50.4/天 (实测23h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：这是一个很好的论据，说明了为什么 Anthropic 应该作为一个公用事业受到监管，向所有人提供服务，而不允许以某种方式挑选和选择其客户。

#### 2. [Delta3R：用于流式 3D 重建的 Delta 内存](https://arxiv.org/abs/2612.31363)
- **信号指标**：热度 `85.8` · 分级 `重点评估` · 增速待积累 (unknown)
- **概述**：流式 3D 重建可从视频流中在线恢复相机姿势和场景几何形状。
- **核心与特点**：
  - 为了应对这一挑战，我们提出了 Delta3R，这是一种围绕逐帧 Delta Attention (FDA) 构建的流式重建模型。
  - 配备定制的分块更新实现，与 token-wise KDA 相比，它可将模块级峰值内存减少约 40%。
  - 锚定滑动窗口注意力通过局部对应补充循环记忆，而中间摄像机监督和残差……
- **工程评估**：跨 2 个平台讨论。

#### 3. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `81.4` · 分级 `重点评估` · +83.0/天 (实测23h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 4. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `重点评估` · +43.1/天 (实测23h)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 5. [baidu-baige/LoongSage：轻量易用的大模型强化学习框架](https://hellogithub.com/repository/79535c08dcab4a818765f2ddfe133e6f)
- **信号指标**：热度 `76.0` · 分级 `持续跟踪` · +1.6/天 (实测23h)
- **概述**：面向前沿大语言模型(LLM)的生产级、高效 Agentic RL 框架，具有经过验证的配方。
- **核心与特点**：
  - 这有效地消除了减慢全局训练速度的长尾请求，在我们的实验中将吞吐量提高了 39%。
  - \[2026年12月\]增加了对Qwen4-35B-A3B的支持；请参阅conf/qwen4_35b_a3b/中的 DAPO 和 SWE 食谱！
  - \[2026-10\] 添加了对 DeepSeek-V4.1-Flash 的 QAT 支持和新的 RLCD2 配方！

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 108 条 · 精选 Top 5）

#### 1. [AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- **信号指标**：热度 `89.0` · 分级 `重点评估` · +166.0/天 (实测23h)
- **概述**：Meta 的 Muse Glimmer 1.5 30B 的实验性 GGUF 版本，其中包含拒绝方向编辑。
- **核心与特点**：
  - 通过 AI/ML API 运行 Muse Glimmer 1.5 30B Uncensored。
  - BF16 适配器单独测量 KLD 与原始适配器相比为 0.0077 (top-1 97.0%)；之前的每层强度 1.0 适配器测量为 0.0165…
  - 还为标准 GGUF 提供了 1 级 LoRA 适配器。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 2. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `88.0` · 分级 `重点评估` · +222.7/天 (实测23h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `86.4` · 分级 `重点评估` · +46.2/天 (实测23h)
- **概述**：这是 Qwen/Qwen4-35B-A3B 的未经审查版本，通过删节创建（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 这是一个粗略的概念验证实现，可以在不使用 TransformerLens 的情况下消除 LLM 模型中的拒绝。
  - 该补丁还支持ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF量化版本。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 9 个同源量化变体。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `84.0` · 分级 `重点评估` · +215.4/天 (实测23h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **信号指标**：热度 `78.5` · 分级 `重点评估` · +73.5/天 (实测23h)
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 🗄️ 数据工程、数据库与知识检索（匹配 63 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.2` · 分级 `重点评估` · +386.6/天 (实测23h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `82.5` · 分级 `重点评估` · +424.4/天 (实测23h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.5` · 分级 `重点评估` · +382.4/天 (实测23h)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 4. [MnemoCore v7.0.2：用于编程 Agent 的本地优先 SQLite 内存和只读 MCP 服务器](https://discuss.huggingface.co/t/mnemocore-v7-0-2-local-first-sqlite-memory-and-read-only-mcp-server-for-coding-agents/194015)
- **信号指标**：热度 `70.7` · 分级 `持续跟踪` · +5.3/天 (实测23h)
- **概述**：MnemoCore v7.0.2：用于编程 Agent 的本地优先 SQLite 内存和只读 MCP 服务器。
- **核心与特点**：
  - 涉及方向：抱脸讨论

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `57.9` · 分级 `持续跟踪` · +18.9/天 (实测23h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - AI 构建者之夜 – 2026 年 11 月 9 日
  - ClickHouse ClubHouse - 亚特兰大 – 2026 年 11 月 10 日
  - AprèsKube SLC：键盘和按键 – 2026 年 11 月 11 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 198 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.3` · 分级 `重点评估` · +551.6/天 (实测23h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `91.5` · 分级 `重点评估` · +2966.9/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 3. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.2` · 分级 `重点评估` · +386.6/天 (实测23h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 4. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.1` · 分级 `重点评估` · +130.3/天 (实测23h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

#### 5. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.0` · 分级 `重点评估` · +525.3/天 (实测23h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 72 条 · 精选 Top 5）

#### 1. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **信号指标**：制造相关 `38` · 热度 `72.2` · 分级 `持续跟踪` · +39.9/天 (实测23h)
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 2. [PrimePCB：自主 Agent 能否实现电路板的物理设计收敛？](https://arxiv.org/abs/2612.31262)
- **信号指标**：制造相关 `30` · 热度 `70.9` · 分级 `重点评估` · 增速待积累 (unknown)
- **概述**：虽然自主 Agent 越来越多地掌握软件代码和符号推理，但综合物理硬件仍然是一个未跨越的鸿沟。
- **核心与特点**：
  - 为了弥补这一差距，我们推出了 PrimePCB，这是一个源自现实世界开放硬件的基准测试，它挑战代理商对未布线的布局和布线…
  - 评估16个前沿系统，总体试验成功率为17.2%。
  - 最好的 avg@3 为 52.7%，任务覆盖率达到 76.0%，三个试验的最高可重复闭合率为 26.0%。
- **工程评估**：跨 2 个平台讨论。

#### 3. [KingNish/Chotu-TTS-v0.3](https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- **信号指标**：制造相关 `38` · 热度 `61.3` · 分级 `持续跟踪` · +37.8/天 (实测23h)
- **概述**：8 个内置可混合声音（每个 896 B，224 x float32）。
- **核心与特点**：
  - v0.3 架构详细信息（792,489 参数·ONNX Opset 17·24 kHz）
  - FFT 安全 INT8 量化 + ORT 图形优化：在单个低于 1 MB ONNX 文件内保留声码器相位精度。
  - 紧凑型流式 FFT 声码器：内置 n_fft=512、n_bins=257、ola_tail=212、精确的 COLA sqrt-Tukey 窗口和 14 KB radix-16x32…

#### 4. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **信号指标**：热度 `60.0` · 分级 `重点评估` · +200.7/天 (实测23h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 5. [commaai/openpilot](https://github.com/commaai/openpilot)
- **信号指标**：制造相关 `8` · 热度 `59.4` · 分级 `持续跟踪` · +104.0/天 (实测23h)
- **概述**：openpilot 是一个机器人操作系统。
- **核心与特点**：
  - 目前，它升级了 300 多辆支持的汽车的驾驶员辅助系统。
  - 支持的汽车：确保您拥有超过 325 辆支持的汽车之一。
  - 我们在包含 10 个逗号设备的测试室中运行最新的 openpilot，不断重放路线。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `正常` | 66 | 12489 | 66 papers (5 cats) |
| `devto` | `devto` | `正常` | 35 | 729 | 35 dev.to articles |
| `discourse_forums` | `community` | `正常` | 37 | 684 | 37 topics across 4 tech forums |
| `external_hotlist` | `community` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `github_rising` | `github` | `正常` | 203 | 7897 | 203 rising repos |
| `github_trending` | `github` | `正常` | 158 | 11717 | 158 repos across 13 pages |
| `hackernews` | `hackernews` | `正常` | 102 | 10345 | 102 HN stories |
| `hellogithub` | `community` | `正常` | 15 | 1375 | 15 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `正常` | 80 | 147 | 80 models |
| `huggingface_papers` | `huggingface` | `正常` | 40 | 172 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `正常` | 30 | 143 | 30 spaces |
| `lobsters` | `lobsters` | `正常` | 22 | 609 | 22 Lobsters stories |
| `reddit` | `reddit` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `rss_feeds` | `rss` | `正常` | 287 | 7733 | 287 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `正常` | 15 | 687 | 15 V2EX tech topics |
| `x` | `x` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
