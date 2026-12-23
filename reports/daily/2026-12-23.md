# TechPulse Radar 技术情报日报 (2026-12-23)

- **Run ID**: `20261223T032959Z`
- **基准时间 (UTC)**: `2026-12-23T03:29:59.409865+00:00`
- **发布状态**: `正常` — 核心源可用 7/7，公开实体 1044 条
- **有效公开信号**: 1044 条（制造/物理AI ≥30 分: 35 条）
- **内容与中文增强**: 状态 `未启用` · 深度正文提取 190 条 · LLM增强 0 条 · 中文翻译 967 条（零费用直译模式）

## 高管总览 (Executive Brief)

**2026-12-23 · 共收录 1044 条技术动态（跨源讨论 8 条）**

- 全网热议：Claude Code（跨 5 平台共 25 条） — 代表：Ask HN：您从 Claude Code 搬到哪里
- 增长领跑：“我不能给你那个标记器”（+1750.6/天 (实测23h)） — Opus 5.6 无法编写分词器
- 全网焦点：ollama/ollama（跨 2 平台共振 · 热度 99.7） — 启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、g…
- 前沿突破：MiniSkydive：探索用于实时计算机使用和交互的开源全双工代理 — 计算机使用代理 (CUA) 正在朝着实时人类与人工智能桌面协作的方向发展。
- 最新动态：AI 编程工具 OpenCode 扔掉 Electron，启动速度最多快 100 倍（发布 12-23 03:12 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 35 项，重点关注：opensetlabs/openset-llm、TARSBOT 如何将具身智能从演示转移到工厂车间、对齐键控重播：通过执行阶段检索以专门化视觉-语言-动作模型。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [AI 编程工具 OpenCode 扔掉 Electron，启动速度最多快 100 倍](https://oschina.net/news/504482/opencode-goodbye-electron)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `持续跟踪` · 热议 · OpenCode · 发布 12-23 03:12 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 2. [🔥 Jync v2.8.0 · 同实例直写、并行增量与运行时调优](https://oschina.net/news/504475)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `早期观察` · 频道匹配 60 · 发布 12-23 02:31 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 3. [Radianceunderspade/Converseen-Prism](https://github.com/Radianceunderspade/Converseen-Prism)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 513 · 发布 12-23 01:04 UTC
- **概述**：在处理整个文件夹之前验证裁剪、颜色和文件名。
- **核心与特点**：
  - Windows 批处理图像工作流程，具有多尺寸导出配方、接触表校样以及针对 Web 和打印可交付成果的文件名冲突检查。
  - Prism 版本围绕配方分支、校样表和名称保护构建其工作流程。
  - 必需 · 可写输出文件夹、代表性源图像以及对 ImageMagick 构建中所选格式的支持。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 4. [RamCarrierHelix/Lumafly-Lantern](https://github.com/RamCarrierHelix/Lumafly-Lantern)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 513 · 发布 12-23 01:01 UTC
- **概述**：绘制返回您通常的空洞骑士设置的路线。
- **核心与特点**：
  - 空洞骑士的 Windows 模组包伴侣，包含练习路线、离线准备情况检查和模组集之间切换的返回计划。
  - 原始项目管理《空洞骑士》模组和模组包、切换模组 API 并支持离线使用。
  - Lantern 版本围绕长凳路线、离线排练和回家列表构建其工作流程。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 5. [RapidLordVestibule/SatisfactoryModManager-Foundry](https://github.com/RapidLordVestibule/SatisfactoryModManager-Foundry)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 513 · 发布 12-23 00:58 UTC
- **概述**：SatisfactoryModManager 铸造厂。
- **核心与特点**：
  - 一个用于 Satisfactory 的 Windows mod planner，具有依赖关系影响图、工厂注释和维护前的客户端到服务器版本检查…
  - Foundry 版本围绕影响图、工厂标签和班次清单构建其工作流程。
  - 移动副本时保留其本地数据文件夹。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 6. [Rayuifortress/Stardrop-Enhanced](https://github.com/Rayuifortress/Stardrop-Enhanced)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 513 · 发布 12-23 00:52 UTC
- **概述**：为每个农场提供自己的模组列表和下一季的计划。
- **核心与特点**：
  - 星露谷物语的 Windows 个人资料规划器，包含农场特定的模组说明、合作社比较以及 SMAPI 玩家的可逆季节性更新。
  - 增强版围绕农场分类帐、门廊检查和季节分支构建其工作流程。
  - 移动副本时保留其本地数据文件夹。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 7. [RealmObelisk/AQUA-Studio](https://github.com/RealmObelisk/AQUA-Studio)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 513 · 发布 12-23 00:49 UTC
- **概述**：比较两条 EQ 曲线并听听发生了什么变化。
- **核心与特点**：
  - 用于均衡器 APO 的 Windows 参数 EQ 工作区，具有配对预设、差异曲线和特定于设备的聆听笔记。
  - Studio 版本围绕参考对、Delta 曲线和设备日志构建其工作流程。
  - 移动副本时保留其本地数据文件夹。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 8. [RadianPenguinBewitch/CyberCAT-SimpleGUI-Afterglow](https://github.com/RadianPenguinBewitch/CyberCAT-SimpleGUI-Afterglow)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 514 · 发布 12-23 00:40 UTC
- **概述**：CyberCAT-SimpleGUI Afterglow。
- **核心与特点**：
  - A Windows save editor for Cyberpunk 2077 with branching work copies, field-level comparisons and selective review of inventory changes.
  - The Afterglow edition builds its workflow around Timeline branches, Field review and Intent filter.
  - Keep its local Data folder when moving the copy.

#### 9. [你们真的分得清 ai 的强弱吗?](https://v2ex.com/t/1266813)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · V2EX 121 回复 · 发布 12-23 00:31 UTC
- **概述**：每天都有&quot;发现 xxxx 降智了&quot;,&quot;xxxx 不如 xxx&quot;之类的对比言论.内容说得有理有据有模有样,一副看透底层,尽在掌握的样子.
- **核心与特点**：
  - 我想起一句话:&quot;以绝大多数人的努力程度还不到拼天赋的地步&quot;.
  - 对应现在这种场景就是:&quot;以绝大多数人干的活,还不到拼 ai 的地步&quot; 我自己买的 cursor,主要用 Grok 4.7.

#### 10. [Cloudflare 的 Responsible AI 页面不再表示他们不会根据您的数据培训大语言模型(LLM)](https://news.ycombinator.com/item?id=51016411)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 207 pts · 发布 12-23 00:28 UTC
- **概述**：12 月 8 日，该页面写道：&gt; 我们与众不同的是我们自己不训练大型语言模型 (LLM)，因此客户永远不需要担心他们的数据被用来训练……。
- **核心与特点**：
  - 热评：他们在 10 月份发布了自己的模型 Clef 和 Clef-flash，基本上是经过微调的 Qwen。因此，“我们不培训大语言模型(LLM)”这句话不再成立。
  - 热评：听起来当他们开始训练自己的模型（不一定是用户数据部分的训练）时，这实际上变得不真实了。
  - 热评：“不作恶”曾是谷歌的座右铭，也是谷歌公司行为准则中使用的短语。

#### 11. [奇点已至！刚刚，Claude Code之父发表长文：人类只剩想象力](https://qbitai.com/2026/12/518900.html)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · 热议 · Claude Code · 发布 12-23 00:07 UTC
- **概述**：刚刚，Claude Code团队负责人Boris Cherny，在其最新发布的博客文章中，抛出了这样一个极具现实冲击力的切面。
- **核心与特点**：
  - 我们正在步入「软件奇点」 （Software Singularity）。
  - 过去几十年里，一个由数十乃至上百名精英工程师组成的团队，往往需要花费数年时间，才能完成一个大型软件项目的底层迁移或新系统的从零搭建。
  - 在各大科技巨头的代码库中，由 AI 生成的新代码占比正在呈指数级飙升——

#### 12. [在 Datasette 中使用 OpenTelemetry Traces 修复缓慢的 SQL（Datasette Advent Day 22）](https://simonwillison.net/2026/Dec/22/opentelemetry-traces)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `早期观察` · 频道匹配 30 · 发布 12-22 23:58 UTC
- **概述**：在 Datasette 中使用 OpenTelemetry Traces 修复缓慢的 SQL（Datasette Advent Day 22）。
- **核心与特点**：
  - Alex Garcia 今年早些时候为 Datasette 添加了 OpenTelemetry 支持。
  - 在今天的 Datasette Advent 视频中，他使用它来跟踪基于 700 万次航班构建的仪表板中的缓慢 SQL 查询，然后使用以下命令修复它
  - 该视频包含这些插件，全部由 Alex 创建
- **工程评估**：附带开源代码仓。

#### 13. [人类人类 0.32](https://simonwillison.net/2026/Dec/22/llm-anthropic)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `早期观察` · 频道匹配 60 · 发布 12-22 23:53 UTC
- **概述**：大语言模型(LLM)可以访问 Anthropic 的模型，包括 Claude 系列。
- **核心与特点**：
  - 这是 Simon Willison 于 2026 年 12 月 22 日发布的节拍。
- **工程评估**：附带开源代码仓。

#### 14. [pydantic/pydantic-ai 发布 v2.84.0 (2026-12-22)](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 75 · 发布 12-22 23:46 UTC
- **概述**：记录在 ToolAvailabilityDeltaPart.tools_removed 中留下运行的工具，告诉每个模型，拒绝对它们的调用，并在…后撤回已卸载功能的工具。
- **核心与特点**：
  - 让功能部分类型在任何压缩中保留其最新部分，其中compaction_survival=CompactionSurvival(keep_latest_by=..)。
  - 默认情况下记录用户提示之前的状态，并使用placement=&#x27;append&#x27;作为选项。
  - 将存储的 SystemPromptPart 降低到 sanitize_messages(max_authority=..) 之上以形成框架数据。
- **工程评估**：附带开源代码仓。

#### 15. [Zuora 关闭了代理优化循环：使用 Amazon Bedrock AgentCore 和 Amazon SageMaker AI 转变代理 RL 的生产跟踪](https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `早期观察` · 频道匹配 98 · 发布 12-22 23:26 UTC
- **概述**：Zuora 的值班工程师依靠 AI Agent 来帮助对数千名客户租户的遥测异常进行分类，因此代理的事件召回最为重要。
- **核心与特点**：
  - Zuora 在生产中使用 Claude Sonnet 4.5 为该代理提供支持。
  - Zuora希望在开源权重模型Qwen3.6-27B上运行相同的代理，以满足其模型定制的要求。
  - 要实现这一目标，需要针对实时遥测数据库改进模型，以使用多轮、使用工具的代理，而无需人工标记数据……

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [“我不能给你那个标记器”](https://news.ycombinator.com/item?id=50999227)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 2831 pts · +1750.6/天 (实测23h)
- **概述**：Opus 5.6 无法编写分词器。
- **核心与特点**：
  - 热评：是的，他们说这完全是有后备的块。从我们的下一个 Opus 模型开始，我们将阻止 LLM 预训练数据、分词器、模型架构的工作……
  - 热评：我在之前的帖子中发布了此内容，但我在 RAG 应用程序上遇到了类似的问题。
  - 热评：取消您的 Claude 订阅（如果可以的话，首先开源您的踪迹）。或者降级。我已经降级了 100 美元 -&gt; 20 美元，我们看看效果如何。

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 205,444 · +2855.3/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 3. [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `持续跟踪` · ★ 9,114 · +2592.2/天 (实测23h)
- **概述**：从一个终端跨多个桌面运行 AI Agent。
- **核心与特点**：
  - 用于隔离目标计算机上的桌面、浏览器和终端工作流程的计算机使用代理和 CLI。
  - 工具访问：从 MCP 服务器连接工具，或在 Lite 模式下发送直接控制器请求，无需模型。
  - 安全控制：研究沙箱策略、凭证分离和工具批准如何限制代理访问和操作。

#### 4. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 22,230 · HN +2155 pts · 共振×2 · +2260.5/天 (实测23h)
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 5. [DeepSeek 的价格可能会导致 Anthropic 影响政府法规](https://news.ycombinator.com/item?id=51000839)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 1190 pts · +1081.1/天 (实测23h)
- **概述**：写作、软件、摄影和简历。
- **核心与特点**：
  - DeepSeek 的低开源权重模型价格可能会损害 Anthropic 的竞争能力，导致 Anthropic 游说整个行业的“前沿”控制……
  - 我使用人工智能进行编码和研究。
  - 我有时有点吝啬，所以我想让我的钱发挥最大的价值。

#### 6. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `重点评估` · ★ 33,127 · +1770.1/天 (实测23h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 可多选批量结束或调整优先级与 CPU 核心，支持进程检查（句柄、模块、线程），并在名称旁标出 32 位、未签名、未响应与疑似资源泄漏的程序。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 14 种界面语言

#### 7. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 40,393 · +1647.2/天 (实测23h)
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 8. [anthropics/rattle](https://github.com/anthropics/rattle)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 31,623 · +1613.5/天 (实测23h)
- **概述**：Rattle 函数用requires / ensures 契约进行注释，这些契约以 AnTT 表示。
- **核心与特点**：
  - 快速编译：Rattle 的目标是比 Rust 快 10 倍的调试构建和快速增量构建，从编辑到二进制文件的时间不到 100 毫秒…
  - 经过验证的 zlib，解压缩整个文件的速度大约是 libdeflate 的 1.5 倍，libdeflate 是我们初步基准测试中最快的未经验证的库。
  - 更多目标：如何在多个目标架构和操作系统上验证 Crate 包？

#### 9. [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `持续跟踪` · ★ 10,599 · +1442.5/天 (实测23h)
- **概述**：在您的编程 Agent 的指导下，通过代码进行电影放映和动作设计。
- **核心与特点**：
  - 有声观看 · 60 秒 · 1080p60
  - Cinematic v3 是一种用于编程 Agent 的运动设计技能。
  - 向您的 Agent 提供发布简介、功能演示、产品更新或解释。

#### 10. [Anthropic 和 Opus 5.6 保障措施阻止研究您自己的家谱](https://news.ycombinator.com/item?id=51000903)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 839 pts · +834.4/天 (实测23h)
- **概述**：在我的家谱中逐字记录这个要点：“Opus 5.6 的安全措施阻止了上述响应”。
- **核心与特点**：
  - 热评：我正在对我的树进行广泛的基因学研究，并在本周（5.5）开始遇到这个生物研究护栏，也就是 5.6 发布的前几天。
  - 热评：我做了很多家谱研究，这在过去 5 小时内阻止了我 5 次。人们又回到了什么模式？
  - 热评：过去一周，我在 Opus 5.5 上两次被阻止进行家谱研究。昨天放弃了我的 Claude Ultra 计划。

#### 11. [google/GNM](https://github.com/google/GNM)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · ★ 8,341 · +1385.2/天 (实测23h)
- **概述**：从 GNM Head 开始，参数化人体模型和感知堆栈的开放生态系统。
- **核心与特点**：
  - GNM：生成人体测量模型和生态系统
  - Linux：通常不需要什么特别的；系统LLVM
  - macOS：安装 Homebrew LLVM 并将 DRJIT_LIBLLVM_PATH 指向

#### 12. [kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 8,064 · +1324.8/天 (实测23h)
- **概述**：将任何网站逆向工程转换为类型化 API 客户端。
- **核心与特点**：
  - 适用于 Claude Code、Codex、Cursor 和 OpenCode。
  - 将网站转变为 API。
  - 自动启动需要 Node.js 20+。

#### 13. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `重点评估` · ★ 108,945 · +1071.9/天 (实测23h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售Token。它会驱动您已登录的代理。

#### 14. [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem)
- **标签 / 分级 / 依据**：`全网趋势` · `远期风向` · ★ 10,647 · +931.6/天 (实测23h)
- **概述**：5 美元的 ESP32-S3 上的 LTE：没有调制解调器芯片，没有 SIM 卡。
- **核心与特点**：
  - Wi-Fi 无线电成为一款软件定义的 LTE 手机，具有 SoftSIM、真实 IP、UDP 和 TCP 套接字。
  - 包括一个仅接收细胞扫描仪。
  - 真实的移动网络和真实的数据。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 15. [openhackai/OpenHack](https://github.com/openhackai/OpenHack)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `持续跟踪` · ★ 5,103 · +887.6/天 (实测23h)
- **概述**：OpenHack 是一个本地人工智能安全扫描器。
- **核心与特点**：
  - 在没有本机选择器的系统上，请使用内置文件夹浏览器。
  - 这些是 Pro 功能，而不是本地扫描仪中启用的集成。
  - 使用现有的 Codex 或 Claude Code 登录，保存 API 密钥（OpenAI、Anthropic、Morph 或托管服务，例如 OpenRouter、Together AI…

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · HN 1287 pts · 热度 100.0
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 2. [ollama/ollama](https://github.com/ollama/ollama)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `重点评估` · ★ 191,101 · 共振×2 · 热度 99.7
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 3. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `持续跟踪` · HN 1890 pts · 热度 99.5
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：同样，我们也是一群科学家，拥有一个科学顾问委员会 (SAB)，该委员会跨越多个国际组织，包括劳伦斯伯克利国家实验室……

#### 4. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 858 likes · 热度 99.1
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 5. [Astra 拒绝编写代码](https://news.ycombinator.com/item?id=51004152)
- **标签 / 分级 / 依据**：`全网趋势` · `持续跟踪` · HN 355 pts · 热度 95.8
- **概述**：这是我使用 ChatGPT、DS 和 GIN 开发 MARK（我的 SAT 求解器）的第四个月。
- **核心与特点**：
  - 热评：我今天刚刚优化 MySQL 查询，虽然 Astra 确实成功地显着提高了性能，但当被要求时，Astra 6.3 遇到了网络安全保护……
  - 热评：是的，我也发生过。我使用 - 在 AGY 中打开线程 - atuin 线程恢复 CODXYY26 - 在 agy 中运行压缩，重建上下文。
  - 热评：你已经取得了相当大的进步，你已经进入了第 7 步，而Claude会在第 1 步时拒绝。

#### 6. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 326,954 · 热度 94.8
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 7. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 235,398 · 热度 92.4
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 8. [the-shop/mitnc](https://github.com/the-shop/mitnc)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `重点评估` · ★ 22,230 · HN +2155 pts · 共振×2 · 热度 92.0
- **概述**：MIT 风格的术语适用于所有人——除了 Anthropic、PBC。
- **核心与特点**：
  - 非法律建议：MITNC-1.0 按原样提供，没有法律代表。
  - 第三方和上游代码：仅将 MITNC-1.0 应用于您拥有版权或有权再许可的工作。
- **工程评估**：跨 2 个平台讨论。

#### 9. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 2414 likes · 聚合衍生×5 · 热度 88.0
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 5 个同源量化变体。

#### 10. [LoyalAI/Pack-of-Pups](https://huggingface.co/LoyalAI/Pack-of-Pups)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程` · `重点评估` · ♥ 274 likes · 热度 85.8
- **概述**：尺寸·loyal.ai/packofpups。
- **核心与特点**：
  - Pack of Pups是35B三元混合专家模型。
  - 它的 40 层每一层都有自己的 256 个小专家组。
  - 对于每个 Token，每一层中的路由器都会激活 8 个 pups，并且它可以为下一层选择不同的集合

#### 11. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `重点评估` · ♥ 4736 likes · 聚合衍生×3 · 热度 84.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 3 个同源量化变体。

#### 12. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `重点评估` · ♥ 11325 likes · 聚合衍生×8 · 热度 83.8
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 8 个同源量化变体。

#### 13. [DeepSeek 的价格可能会导致 Anthropic 影响政府法规](https://news.ycombinator.com/item?id=51000839)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 1190 pts · 热度 82.0
- **概述**：写作、软件、摄影和简历。
- **核心与特点**：
  - DeepSeek 的低开源权重模型价格可能会损害 Anthropic 的竞争能力，导致 Anthropic 游说整个行业的“前沿”控制……
  - 我使用人工智能进行编码和研究。
  - 我有时有点吝啬，所以我想让我的钱发挥最大的价值。

#### 14. [上传您的 Agent 日志以加速开源 LLM 研究](https://news.ycombinator.com/item?id=50996047)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `持续跟踪` · HN 931 pts · 热度 82.0
- **概述**：与 Claude Code 和 Codex 等编程 Agent 的真实会话，由运行它们的人员共享。
- **核心与特点**：
  - 一切都是 CC0（公共领域），可以免费下载和培训。
  - 热评：我想知道这些东西是否应该附加到项目本身 - 例如，github 上的任何 Vibe Coding 项目都有所有提示和所有痕迹……
  - 热评：我几乎可以肯定，OpenAI 和 Anthropic 将竭尽全力毒害这口井。

#### 15. [LEXUGE/robotic](https://github.com/LEXUGE/robotic)
- **标签 / 分级 / 依据**：`全网趋势` · `重点评估` · ★ 862 · HN +1656 pts · 共振×2 · 热度 81.8
- **概述**：阻止已知的人为源网络。
- **核心与特点**：
  - Hacker News 社区关注：1406 赞 / 604 条评论
- **工程评估**：跨 2 个平台讨论。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [MiniSkydive：探索用于实时计算机使用和交互的开源全双工代理](https://arxiv.org/abs/2612.35593)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音 / 基础大模型与推理` · `持续跟踪` · ▲ 41 upvotes · E1_research_paper
- **概述**：计算机使用代理 (CUA) 正在朝着实时人类与人工智能桌面协作的方向发展。
- **核心与特点**：
  - 然而，现有的开源CUA仍然是回合制的，依赖重量级推理，无法满足实时性要求，而新兴的…
  - 其次，我们在共享上下文上统一快速执行（系统 1）和慢速推理（系统 2），将低延迟 GUI 控制与按需…
  - 在桌面任务中，MiniSkydive 与 OSWorld 验证的深思熟虑的 CUA 相匹配，步骤减少了 18.4%，同时超越了实时 CUA Freefall…
- **工程评估**：附带开源代码仓。

#### 2. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `重点评估` · ★ 40,393 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代品。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 3. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 5,518 · E2_early_breakout
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 10-14 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - 请参阅 docs/architecture.md 和 v0.4.0 架构说明。
  - 本地确认门：风险操作将暂停，直到您单击本地桌面叠加层上的“确认”。
  - MCP 调用者和合成事件无法批准它。

#### 4. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ★ 1,805 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 5. [空间智能：基础、架构、方法、应用和挑战](https://arxiv.org/abs/2612.31362)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理 / 工业制造、产线互联与物理 AI` · `重点评估` · ▲ 32 upvotes · E1_research_paper · 🏭 制造 `53`
- **概述**：对空间智能的追求，即使智能体能够在复杂的环境中感知、表示、推理和行动，是通向通用人工智能（AGI）之路的基础支柱。
- **核心与特点**：
  - 这本手册提供了空间智能的系统性和前瞻性概述，桥接了计算机视觉、自然……
  - 第一部分阐述了为什么空间智能现在很重要，追踪了空间的表示是如何演变的，并给出了一个可行的定义。
  - 第二部分为空间感知表示奠定了基础，我们在其中研究跨单一模式的表示
- **工程评估**：制造 / 物理 AI 相关（53 分） · 附带开源代码仓。

#### 6. [web-casa/divemakeup](https://github.com/web-casa/divemakeup)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `远期风向` · ★ 1,350 · E2_early_breakout
- **概述**：适用于 macOS 14+、Windows 和 Linux 的 OpenAI Skydive 开源约 30 MB Go 替代方案。
- **核心与特点**：
  - 实时语音、点击屏幕注释、默认只读、BYOK（Qwen、Gemini Live、OpenAI、Ollama）和 MCP。
  - 4 层模型工作室和配置文件：4 个一键配置文件（离线练习、本地私有、平衡混合、旗舰云）、L0/L1/L2/L3…
  - Whiteboard DSL v2 &amp; $0 GuideMode：60fps 渐进式矢量墨迹笔画、bbox 反馈 + 增量擦除（ids）、$0 本地 GuideMode &amp;…

#### 7. [Intellect-4](https://arxiv.org/abs/2612.35428)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `远期风向` · ▲ 30 upvotes · E1_research_paper
- **概述**：开源权重模型如何处理长期运行的 Agent 任务取决于共同设计后训练数据、环境、Agent 工具和强化学习（RL）基础设施。
- **核心与特点**：
  - 我们推出了 INTELLECT-4，这是一个 284B 参数的专家混合模型，在单个统一堆栈上经过 DeepSeek-V4-Flash-Base 的后训练，涵盖…
  - 我们将 Hugging Face 上的模型权重与核心堆栈一起开源：prime-rl、验证器和 prime-agent。
  - 我们在 prime-agent 中训练 INTELLECT-4，因此它本身作为递归语言模型 (RLM) 运行：在持久内核中编写 Python，调用…

#### 8. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 数据工程、数据库与知识检索` · `远期风向` · ★ 1,234 · E2_early_breakout
- **概述**：适用于 AI Agent 和团队的开源上下文系统。
- **核心与特点**：
  - 具有内存等功能的 Agentic Dropbox：人员与 Agent 共享版本化文件和知识，每个代理都会获得其任务的引用上下文。
  - 一次调用会返回一项任务在其令牌预算内所需的引用段落和记忆：在 1,540 个 LoCoMo 问题上，输入 Token比…少 82%
  - 加载更少的工具：/mcp?toolsets=core,memory 加载核心和内存工具集，并通过以下方式削减代理加载每个连接的工具定义

#### 9. [qybaihe/skyphone](https://github.com/qybaihe/skyphone)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `远期风向` · ★ 820 · E2_early_breakout
- **概述**：用 Rust 编写的 CLI 应用程序：硬件编码的 H.264 直接通过零转码 WebRTC，适用于 Android 手机、模拟器和 iPhone 的分辨率自适应控制，以及一键式 MCP…。
- **核心与特点**：
  - 一个单二进制 Rust CLI，可通过 WebRTC 将您的手机屏幕流式传输到 ChatGPT 的 Skydive 实时计算机使用引擎并执行语音或文本…
  - 软件 OpenH264 编码和 WDA HTTP 操作的延迟比 Android 的零转码 scrcpy 通道更高。
  - skyphone 对 \[--code \] \[--connect \] — Android 11+ 无线调试配对（支持 SKYPHONE_PAIR_CODE env）。

#### 10. [Hy World 3：迈向高分辨率、大规模和可编辑的 3D 世界生成](https://arxiv.org/abs/2612.34622)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `远期风向` · ▲ 3 upvotes · E1_research_paper
- **概述**：Hy-World 3 是一种多模态世界模型，结合了生成、重建和编程 Agent 组合来创建、探索和编辑高分辨率 3D 世界。
- **核心与特点**：特点：标签 multimodal world model, 3D world generation, visual synthesis, spatial representations。

#### 11. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `持续跟踪` · ♥ 784 likes · E2_early_breakout · 🏭 制造 `38`
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 12. [隐藏的积极因素：为什么代码检索基准低估了模型质量](https://arxiv.org/abs/2612.33656)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / 机器学习与科学智能 / 基础大模型与推理` · `持续跟踪` · ▲ 76 upvotes · E1_research_paper
- **概述**：统一的 LLM 评审评估协议和 1.93 亿对语义策划数据集使代码检索嵌入模型能够超越更大的基线。
- **核心与特点**：特点：标签 text-code embeddings, code retrieval benchmarks, LLM judge, LLM-supervised reranker，关联代码仓 gigacode-ai/megacode-embeddings。
- **工程评估**：附带开源代码仓。

#### 13. [MassLab-SII/WorldAAKit](https://github.com/MassLab-SII/WorldAAKit)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · ★ 572 · E2_early_breakout · 🏭 制造 `38`
- **概述**：WorldAA 针对世界模型的统一评估工具包，涵盖视觉理解、视频生成、交互式世界响应和机器人控制。
- **核心与特点**：
  - WorldAAKit 是实现 WorldAA（世界人工分析）的开源评估工具包 - 一个表征世界的统一框架…
  - 闭环评估通过基准测试的推出来驱动模拟器。
  - 如果模型实现了至少一个被基准测试接受的协议，则可以评估该组合。

#### 14. [third-intelligence/edama-petit-0.1-31b-a3b](https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `持续跟踪` · ♥ 142 likes · E2_early_breakout
- **概述**：edama 代表高效开发的人工智能模型与 Agent。
- **核心与特点**：
  - 多步骤客户支持任务（τ²-bench，J-τ）相对较强。
  - 在大多数情况下，开源仓库级任务（SWE-bench Live）也未解决（总体为 7.5%）。
  - 在代理安全基准测试中，解决率较低（CVE-Bench 12.5%，CyberGym 3.3%）。

#### 15. [对齐键控重播：通过执行阶段检索以专门化视觉-语言-动作模型](https://arxiv.org/abs/2612.36454)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 机器学习与科学智能` · `远期风向` · 频道匹配 100 · E1_research_paper · 🏭 制造 `83`
- **概述**：当机器人通过重放过去的经验来专门制定预训练策略时，重放的样本应该与机器人正在做的事情相匹配，而不仅仅是它所看到的。
- **核心与特点**：
  - 最近的一种视觉-语言-动作（VLA）模型的体验重放方法通过冻结视觉之间的余弦相似性来检索存储的样本……
  - 我们提出阶段感知重播，它仅更改对重播候选者进行排名的密钥。
  - 然后，检索通过视觉和时间关键相似性的加权和对存储的样本进行排名，以及策略、适应目标、重播……
- **工程评估**：制造 / 物理 AI 相关（83 分）。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 279 条 · 精选 Top 5）

#### 1. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 2. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `99.7` · 分级 `重点评估` · +109.5/天 (实测23h)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 3. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `99.5` · 分级 `持续跟踪` · +5.1/天 (实测23h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：同样，我们也是一群科学家，拥有一个科学顾问委员会 (SAB)，该委员会跨越多个国际组织，包括劳伦斯伯克利国家实验室……

#### 4. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **信号指标**：热度 `99.1` · 分级 `重点评估` · +110.6/天 (实测23h)
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 5. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.8` · 分级 `重点评估` · +576.4/天 (实测23h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 🤖 AI Agent 与 AI 编程工程（匹配 255 条 · 精选 Top 5）

#### 1. [Ask HN：您从 Claude Code 搬到哪里](https://news.ycombinator.com/item?id=51002896)
- **信号指标**：热度 `100.0` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：在过去的一年里，我一直在向 Anthropic 支付最大订阅费用，并对结果非常满意。
- **核心与特点**：
  - 热评：一年半以来，我主要使用中国的开源重模式（通过 OpenRouter）。
  - 热评：我转向 100% 开源权重模式，建立了自己的工具，甚至为想要实施本地私有人工智能解决方案的企业创办了一家咨询公司。
  - 热评：您可以用约 50 行代码制作自己的安全带。然后通过抱怨（向你的安全带）添加任何实际缺失的功能。 Bash 就是您所需要的。

#### 2. [nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- **信号指标**：热度 `99.1` · 分级 `重点评估` · +110.6/天 (实测23h)
- **概述**：我们推出 Nemotron-Labs Cascade-3，这是一种开放的 30B 专家混合 (MoE) 模型，具有 3B 激活参数，可提供一流的代理编码功能。
- **核心与特点**：
  - 对于代理编码，Cascade 3 支持 mini-swe-agent、Claude Code、OpenCode 和 OpenHands。
  - 对于 SWE 评估，Cascade 3 使用 mini-swe-agent 2.1.0，温度 = 1.0，top_p = 0.95。
  - 混合：自动、手动收集、合成

#### 3. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.8` · 分级 `重点评估` · +576.4/天 (实测23h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 4. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `92.4` · 分级 `重点评估` · +279.5/天 (实测23h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.1` · 分级 `重点评估` · +2855.3/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 👁️ 视觉、多模态与语音（匹配 136 条 · 精选 Top 5）

#### 1. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `88.5` · 分级 `重点评估` · +659.3/天 (实测23h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 使用 Claude Code、Codex 或 HyperFrames Studio 应用程序编辑您的素材、创建和重新制作任何视频。
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 2. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `88.0` · 分级 `重点评估` · +173.0/天 (实测23h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 5 个同源量化变体。

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `84.0` · 分级 `重点评估` · +178.1/天 (实测23h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 3 个同源量化变体。

#### 4. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `83.8` · 分级 `重点评估` · +197.6/天 (实测23h)
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 时获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 8 个同源量化变体。

#### 5. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `82.9` · 分级 `重点评估` · +162.8/天 (实测23h)
- **概述**：开源权重模型，用于图生视频生成。
- **核心与特点**：
  - 运行框架 / SDK：diffusion-single-file
  - 关键能力标签：diffusion single file, image to video, text to video, video to video

#### 📊 机器学习与科学智能（匹配 84 条 · 精选 Top 5）

#### 1. [Tell HN：Opus 5.5 拒绝处理任何“与生物学相关”的代码](https://news.ycombinator.com/item?id=50968353)
- **信号指标**：热度 `99.5` · 分级 `持续跟踪` · +5.1/天 (实测23h)
- **概述**：我是一名博士后，从事生物医学研究。
- **核心与特点**：
  - 热评：Anthropic 正在测试一种商业模式，他们继续为您提供“前沿模型”的访问权限，但锁定特定的有价值的功能（训练深度学习……
  - 热评：我在 R1 从事人工智能 IT 工作，并帮助我们的研究人员使用人工智能工具。从Fable 5开始，Claude就对我们的生物或化学人员不再有用了。
  - 热评：同样，我们也是一群科学家，拥有一个科学顾问委员会 (SAB)，该委员会跨越多个国际组织，包括劳伦斯伯克利国家实验室……

#### 2. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `81.5` · 分级 `重点评估` · +66.5/天 (实测23h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 3. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `重点评估` · +62.4/天 (实测23h)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 4. [baidu-baige/LoongSage：轻量易用的大模型强化学习框架](https://hellogithub.com/repository/79535c08dcab4a818765f2ddfe133e6f)
- **信号指标**：热度 `76.0` · 分级 `持续跟踪` · +1.6/天 (实测23h)
- **概述**：面向前沿大语言模型(LLM)的生产级、高效 Agentic RL 框架，具有经过验证的配方。
- **核心与特点**：
  - 这有效地消除了减慢全局训练速度的长尾请求，在我们的实验中将吞吐量提高了 39%。
  - \[2026年12月\]增加了对Qwen4-35B-A3B的支持；请参阅conf/qwen4_35b_a3b/中的 DAPO 和 SWE 食谱！
  - \[2026-10\] 添加了对 DeepSeek-V4.1-Flash 的 QAT 支持和新的 RLCD2 配方！

#### 5. [third-intelligence/edama-petit-0.1-31b-a3b](https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b)
- **信号指标**：热度 `74.8` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：edama 代表高效开发的人工智能模型与 Agent。
- **核心与特点**：
  - 多步骤客户支持任务（τ²-bench，J-τ）相对较强。
  - 在大多数情况下，开源仓库级任务（SWE-bench Live）也未解决（总体为 7.5%）。
  - 在代理安全基准测试中，解决率较低（CVE-Bench 12.5%，CyberGym 3.3%）。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 110 条 · 精选 Top 5）

#### 1. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `99.7` · 分级 `重点评估` · +109.5/天 (实测23h)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 2. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **信号指标**：热度 `88.0` · 分级 `重点评估` · +173.0/天 (实测23h)
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。
- **工程评估**：已聚合 5 个同源量化变体。

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `84.0` · 分级 `重点评估` · +178.1/天 (实测23h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 3 个同源量化变体。

#### 4. [nvidia/Qwen4-35B-A3B-NVFP4](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4)
- **信号指标**：热度 `80.3` · 分级 `重点评估` · +44.0/天 (实测23h)
- **概述**：NVIDIA Qwen4-35B-NVFP4模型是阿里巴巴Qwen4-35B-A3B模型的量化版本，它是一种自回归语言模型，使用优化的变压器…。
- **核心与特点**：
  - 网络架构：其他：专家混合
  - 架构类型：变压器
  - 与输入相关的其他属性：上下文长度最多 1,048,576
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 7 个同源量化变体。

#### 5. [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
- **信号指标**：热度 `79.4` · 分级 `重点评估` · +59.4/天 (实测23h)
- **概述**：Mistral 5 Flash Preview 是 NemoChonk 系列的一部分，可为生产 AI 工作负载提供前沿智能、速度和成本的最佳平衡。
- **核心与特点**：
  - 混合专家架构，具有 92 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 设置每个请求的推理工作量：对于延迟敏感的调用较低，对于复杂推理最大。
  - 用于长文档和扩展代理会话的 1M 令牌上下文窗口。

#### 🗄️ 数据工程、数据库与知识检索（匹配 63 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +419.7/天 (实测23h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 2. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `86.6` · 分级 `重点评估` · +189 stars/24h (GH Trending)
- **概述**：预索引代码知识图，代码更改自动同步，适用于 Claude Code、Codex、Gemini、Cursor、OpenCode、AntiGravity、Kiro、CoPilot 和 Hermes Agent。
- **核心与特点**：
  - 更少的令牌、更少的工具调用、100% 本地化
  - 存储 — 所有内容都通过 FTS5 全文搜索存储到本地 SQLite 数据库 (.codegraph/codegraph.db) 中。

#### 3. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `83.0` · 分级 `重点评估` · +242.6/天 (实测23h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 4. [隐藏的积极因素：为什么代码检索基准低估了模型质量](https://arxiv.org/abs/2612.33656)
- **信号指标**：热度 `72.8` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：统一的 LLM 评审评估协议和 1.93 亿对语义策划数据集使代码检索嵌入模型能够超越更大的基线。
- **核心与特点**：特点：标签 text-code embeddings, code retrieval benchmarks, LLM judge, LLM-supervised reranker，关联代码仓 gigacode-ai/megacode-embeddings。
- **工程评估**：附带开源代码仓。

#### 5. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `72.6` · 分级 `重点评估` · +379.8/天 (实测23h)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 204 条 · 精选 Top 5）

#### 1. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `94.8` · 分级 `重点评估` · +576.4/天 (实测23h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 2. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `92.4` · 分级 `重点评估` · +279.5/天 (实测23h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 3. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `92.1` · 分级 `重点评估` · +2855.3/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 4. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `90.8` · 分级 `重点评估` · +419.7/天 (实测23h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 5. [anthropics/claude-code](https://github.com/anthropics/claude-code)
- **信号指标**：热度 `90.6` · 分级 `重点评估` · +108.5/天 (实测23h)
- **概述**：Claude Code 是一种代理编码工具，它位于您的终端中，了解您的代码库，并通过执行例行任务、解释复杂的代码以及…来帮助您更快地编码。
- **核心与特点**：
  - 全部通过自然语言命令。
  - 导航到您的项目目录并运行 claude。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 79 条 · 精选 Top 5）

#### 1. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **信号指标**：制造相关 `38` · 热度 `72.2` · 分级 `持续跟踪` · +32.8/天 (实测23h)
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 2. [继续前进，机器人](https://arxiv.org/abs/2612.35234)
- **信号指标**：热度 `65.2` · 分级 `持续跟踪` · 增速待积累 (unknown)
- **概述**：AsyncRUA 是视觉语言机器人交互智能体(Agent)的异步框架，它使用推测预测、命令校正和运动混合来提高运动连续性和平滑度，同时保持…。
- **核心与特点**：特点：标签 vision-language models (VLMs), native robot-use agents (RUAs), end-effector (EEF) command, synchronous loop，关联代码仓 suhzhang/asyncrua。
- **工程评估**：附带开源代码仓。

#### 3. [KingNish/Chotu-TTS-v0.3](https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- **信号指标**：制造相关 `38` · 热度 `64.2` · 分级 `重点评估` · +65.5/天 (实测23h)
- **概述**：代码、示例和培训：github.com/KingNish24/chotu-tts。
- **核心与特点**：
  - v0.3 架构详细信息（792,489 参数·ONNX Opset 17·24 kHz）
  - FFT 安全 INT8 量化 + ORT 图形优化：在单个低于 1 MB ONNX 文件内保留声码器相位精度。
  - 紧凑型流式 FFT 声码器：内置 n_fft=512、n_bins=257、ola_tail=212、精确的 COLA sqrt-Tukey 窗口和 14 KB radix-16x32…

#### 4. [commaai/openpilot](https://github.com/commaai/openpilot)
- **信号指标**：制造相关 `8` · 热度 `59.4` · 分级 `持续跟踪` · +98.3/天 (实测23h)
- **概述**：openpilot 是一个机器人操作系统。
- **核心与特点**：
  - 目前，它升级了 300 多辆支持的汽车的驾驶员辅助系统。
  - 支持的汽车：确保您拥有超过 325 辆支持的汽车之一。
  - 我们在包含 10 个逗号设备的测试室中运行最新的 openpilot，不断重放路线。

#### 5. [空间智能：基础、架构、方法、应用和挑战](https://arxiv.org/abs/2612.31362)
- **信号指标**：制造相关 `53` · 热度 `59.4` · 分级 `重点评估` · 增速待积累 (unknown)
- **概述**：对空间智能的追求，即使智能体能够在复杂的环境中感知、表示、推理和行动，是通向通用人工智能（AGI）之路的基础支柱。
- **核心与特点**：
  - 这本手册提供了空间智能的系统性和前瞻性概述，桥接了计算机视觉、自然……
  - 第一部分阐述了为什么空间智能现在很重要，追踪了空间的表示是如何演变的，并给出了一个可行的定义。
  - 第二部分为空间感知表示奠定了基础，我们在其中研究跨单一模式的表示
- **工程评估**：制造 / 物理 AI 相关（53 分） · 附带开源代码仓。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `正常` | 61 | 12412 | 61 papers (5 cats) |
| `devto` | `devto` | `正常` | 35 | 292 | 35 dev.to articles |
| `discourse_forums` | `community` | `正常` | 38 | 670 | 38 topics across 4 tech forums |
| `external_hotlist` | `community` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `github_rising` | `github` | `正常` | 203 | 8171 | 203 rising repos |
| `github_trending` | `github` | `正常` | 169 | 14648 | 169 repos across 13 pages |
| `hackernews` | `hackernews` | `正常` | 97 | 3308 | 97 HN stories |
| `hellogithub` | `community` | `正常` | 15 | 1644 | 15 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `正常` | 80 | 75 | 80 models |
| `huggingface_papers` | `huggingface` | `正常` | 40 | 98 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `正常` | 30 | 72 | 30 spaces |
| `lobsters` | `lobsters` | `正常` | 18 | 259 | 18 Lobsters stories |
| `reddit` | `reddit` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |
| `rss_feeds` | `rss` | `正常` | 288 | 7492 | 288 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `正常` | 19 | 278 | 19 V2EX tech topics |
| `x` | `x` | `未启用` | 0 | 0 | 可选扩展源（当前未启用） |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
