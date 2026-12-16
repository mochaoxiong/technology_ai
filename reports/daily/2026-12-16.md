# TechPulse Radar 技术情报日报 (2026-12-16)

- **Run ID**: `20261216T081917Z`
- **基准时间 (UTC)**: `2026-12-16T08:19:17.724728+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 875 条
- **有效公开信号**: 844 条（制造/物理AI ≥30 分: 8 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 420 条 · LLM增强 0 条 · 中文翻译 848 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-16 · 共收录 844 条技术动态（跨源讨论 4 条）**

- 增长领跑：stablyai/orca（+3253.9/天 (实测32h)） — Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude C…
- 全网焦点：LLM 时代的 Go 贡献（跨 2 平台共振 · 热度 88.0） — LLM 对 Go 做出贡献的期望和政策。
- 前沿突破：即时世界：无论你走到哪里，代理世界模型都会增长 — JiT-World 通过 2D 盒子连接编程 Agent 和流视频模型，以实现按需、持…
- 最新动态：ollama/ollama 发布 v0.40.23（发布 12-16 06:47 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 8 项，重点关注：TARSBOT 如何将装备智能从演示转移到工厂车间、发布 Anomalib 库 v2.9.0、发布 Anomalib 库 v2.9.1。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [proto-v0.7.0: vllm-proto 0.7.0](https://github.com/vllm-project/vllm/releases/tag/proto-v0.7.0)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `watch` · 频道匹配 45 · 发布 12-16 07:44 UTC
- **概述**：加载时出错。
- **核心与特点**：
  - 请重新加载此页面。
- **工程评估**：附带开源代码仓。

#### 2. [ollama/ollama 发布 v0.40.23](https://github.com/ollama/ollama/releases/tag/v0.40.23-rc2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `watch` · 频道匹配 100 · 发布 12-16 06:47 UTC
- **概述**：ollama/ollama 发布 v0.40.23。
- **核心与特点**：特点：关联代码仓 ollama/ollama。
- **工程评估**：附带开源代码仓。

#### 3. [GPT Astra 6.3 很有可能也要像 gta6 一样被禁了](https://v2ex.com/t/1265158)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · V2EX 42 回复 · 发布 12-16 06:15 UTC
- **概述**：我问了一个问题：现在写一本小说，如果要穿越回上一个世纪刺杀一个人，刺杀哪一个人对中国帮助最大。
- **核心与特点**：
  - 6.3 Astra 居然回答是那个人，这个比前面姆巴佩事件更严重。

#### 4. [财报CT 发布 Python 零依赖 SDK 与远程免 Key MCP 服务：支持 5,580+ 家 A 股法定财报硬红线核查](https://oschina.net/news/504322)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-16 04:18 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 5. [astral-sh/uv 发布 0.13.16](https://github.com/astral-sh/uv/releases/tag/0.13.16)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-16 03:51 UTC
- **概述**：astral-sh/uv 发布 0.13.16。
- **核心与特点**：特点：关联代码仓 astral-sh/uv。
- **工程评估**：附带开源代码仓。

#### 6. [Elliptic Curve Discrete Logarithms in L\[1/2\] Time](https://news.ycombinator.com/item?id=50914594)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 76 pts · 发布 12-16 03:48 UTC
- **概述**：数学预印本、形式证明和可重复的实验。
- **核心与特点**：
  - 椭圆曲线的精益定理未指定 $c&gt;0$。
  - \\sqrt{12} 界限等待完整的形式验证。
  - \[单个\]：预印本/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026/proof-guide.md

#### 7. [AI attack tools are making margin calls on tech debt](https://news.ycombinator.com/item?id=50914441)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 174 pts · 发布 12-16 03:26 UTC
- **概述**：最近，易于使用的基于人工智能的网络攻击平台的激增，在美国企业界和美国引发了一系列数据泄露和技术中断事件。
- **核心与特点**：
  - 政府最近几周。
  - 安全专家警告说，这些攻击平台有助于简化和加速入侵，网络犯罪分子正在取得猖獗的成功……
  - FBI 最近与许多安全公司一起警告 ARTEX（一种基于人工智能的自主渗透测试）的自动攻击激增……

#### 8. [各位是如何给自己的产品起名字的](https://v2ex.com/t/1265105)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · V2EX 13 回复 · 发布 12-16 03:20 UTC
- **概述**：最近在做一个图书审校的软件，结果发现出版社编辑评价还蛮高的，之前是做着玩的，所以就给它随随便便起了个名字叫“图书捉虫”。
- **核心与特点**：
  - 结果现在有不少出版社还有呼声愿意付费使用。
  - 那问题来了，我得给这个产品起个名字。

#### 9. [有个非常困惑的问题，现在 AI 提效后，测试瓶颈比较明显，大家都是如何解决的。](https://v2ex.com/t/1265085)
- **标签 / 分级 / 依据**：`全网趋势` · `watch` · V2EX 32 回复 · 发布 12-16 02:43 UTC
- **概述**：我们的业务关联性强，分支逻辑超级多，动不动几百上千的组合，界面也很复杂。
- **核心与特点**：
  - 测试用例是传统的 xmind+Excel 表格组合，到底该如何让测试能快点。
  - 有主流程的接口自动化集成测试，但疏于维护。

#### 10. [Skydive 成功操作微信](https://v2ex.com/t/1265069)
- **标签 / 分级 / 依据**：`全网趋势` · `watch` · V2EX 34 回复 · 发布 12-16 02:06 UTC
- **概述**：让它直接操作 UU 远程里的微信。
- **核心与特点**：
  - 涉及方向：openai

#### 11. [Way faster lossless compression with LLMs](https://news.ycombinator.com/item?id=50913660)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 122 pts · 发布 12-16 01:42 UTC
- **概述**：使用 LLM 实现更快的无损压缩。
- **核心与特点**：「Way faster lossless compression with LLMs」高关注技术动态。

#### 12. [v8.4.240 - ultralytics 8.4.240 Release saved-video fix for the Platform SDK and recent training speedups (#27767)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.240)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音 / 基础大模型与推理` · `watch` · 频道匹配 53 · 发布 12-16 01:04 UTC
- **概述**：Ultralytics 8.4.240 修复了 Platform SDK 中保存的视频预测，并提高了训练速度、推理可靠性和模型兼容性。
- **核心与特点**：
  - 主要更改修复了在推理循环之外保存预测视频的问题。
  - 现在，当没有推理循环编码器可用时，帧会内联写入，从而为 Platform SDK 云预测恢复 save=True。
  - 提高培训和评估绩效。
- **工程评估**：附带开源代码仓。

#### 13. [We call upon Congress to protect open source and open-weight A.I.](https://news.ycombinator.com/item?id=50913048)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 727 pts · 发布 12-16 00:36 UTC
- **概述**：知识不是违禁品。
- **核心与特点**：
  - 学习、创造和创新的自由是自由社会的基础。
  - 我们，以下签名的公民、研究人员、工程师、教育工作者、企业家、学生和组织，呼吁国会保护开放……
  - 不断加速的人工智能立法浪潮可能会重塑谁可以开发、访问和分发人工智能。

#### 14. [Using Fly Sprites as a sandboxed code execution environment for Datasette Agent (Advent Day 15)](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-15 23:54 UTC
- **概述**：使用 Fly Sprites 作为 Datasette Agent 的沙盒代码执行环境（Advent Day 15） Fly.io 今天发布了 Sprites 2.0 - 他们的 Sprites 的升级版本…。
- **核心与特点**：
  - 我一直在寻找将沙盒代码执行添加到 Datasette Agent 的方法，以支持诸如导入任意数据和运行数据之类的操作…
  - 今天的视频是全新的 datasette-agent-sandbox-sprites 插件的演示，它是我计划的通用的第一个后端……
- **工程评估**：附带开源代码仓。

#### 15. [datasette-agent-sandbox-sprites 0.1a0](https://simonwillison.net/2026/Dec/15/datasette-agent-sandbox-sprites)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 30 · 发布 12-15 22:58 UTC
- **概述**：发布：datasette-agent-sandbox-sprites 0.1a0 Datasette Agent 的新插件，可让您的 Agent 会话在由 Fly 的新 Sprites 2.0 提供支持的沙箱中执行代码。
- **核心与特点**：特点：标签 datasette-agent, datasette, fly, sandboxing，关联代码仓 datasette/datasette-agent-sandbox-sprites。
- **工程评估**：附带开源代码仓。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 187,249 · +3253.9/天 (实测32h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 2. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 107,470 · +2502.4/天 (实测32h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 3. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 28,964 · +2103.7/天 (实测32h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 使用units(&quot;mm&quot;)（或sculta eval --unit mm；默认米）声明您的模型单位，.3mf/.step 携带它，.glb 缩放为米。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 4. [rokartur/rscode](https://github.com/rokartur/rscode)
- **标签 / 分级 / 依据**：`全网趋势` · `horizon` · ★ 11,171 · +2057.6/天 (实测32h)
- **概述**：Visual Studio Code，用 Rust 重建。
- **核心与特点**：
  - 扩展 API：扩展程序对编辑器进行的调用 · 57 个已验证，2 个有空白，31 个遗漏
  - 内置扩展：语言、主题、Git、Markdown、npm · 89 个已验证，1 个有间隙，6 个未验证
  - 工作台功能：调试、Git、终端、搜索、设置、扩展视图 · 65 个已验证，8 个有间隙，34 个遗漏

#### 5. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `deep_eval` · ★ 22,035 · +1673.7/天 (实测32h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 手动添加：单击客户端配置卡片中的复制配置，合并到 AI 客户端的 MCP 配置文件中。
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。

#### 6. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 102,212 · +1202.1/天 (实测96h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售 Token。它会驱动您已登录的代理。

#### 7. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 214,207 · +977.5/天 (实测56h)
- **概述**：让你的 AI Agent 像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - Ponytail 5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

#### 8. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 数据工程、数据库与知识检索` · `deep_eval` · ★ 41,447 · +853.2/天 (实测32h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 9. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 20,766 · +837.6/天 (实测32h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开源权重模型
  - 免费、私有、开源：无 Token 成本，没有任何东西离开您的机器，Apache 2.0

#### 10. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 2988 likes · 聚合衍生×4 · +781.2/天 (实测32h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 11. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 64,475 · +727.7/天 (实测32h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 12. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 273,244 · +715.8/天 (实测32h)
- **概述**：由 Nous Research 构建的自我改进的 AI Agent。
- **核心与特点**：
  - 300 多个模型 — 使用 /model 选择其中任何一个
  - API 密钥 — 列入白名单的机密（Telegram、OpenRouter、OpenAI、Anthropic、ElevenLabs），仅适用于
  - 但如果您不想为模型、网络搜索、图像生成、TTS 和云浏览器收集五个单独的 API 密钥，Nous Portal…

#### 13. [tt-a1i/archify](https://github.com/tt-a1i/archify)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 111,161 · +618.5/天 (实测32h)
- **概述**：将任何想法、计划或代码库转化为交互式图表或一页答案。
- **核心与特点**：
  - 10 种图表类型、架构诊断、故事视频和 PR 演练。
  - Claude Code、Codex、Cursor 等的 Agent 技能。
  - 将您想要理解、计划或分享的任何内容转变为交互式视觉效果。

#### 14. [cursor/plugins](https://github.com/cursor/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 25,443 · +616.2/天 (实测56h)
- **概述**：Cursor 插件规范和官方插件。
- **核心与特点**：
  - 它不会编辑或删除任何内容，也不会触及任何其他插件、工作流程或文件。
  - 该插件没有技能、规则、钩子、命令或代理，每个 MCP 服务器都是固定的 https:// URL 而不是本地命令。
  - 新文件夹仅包含 .cursor-plugin/plugin.json、mcp.json、README.md、CHANGELOG.md、LICENSE 和 asset/ 中的图像。

#### 15. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 10012 likes · 聚合衍生×15 · +310.4/天 (实测32h)
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 15 个同源量化变体。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Go Contributions in the LLM Era](https://news.ycombinator.com/item?id=50905666)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · HN 412 pts · Lobsters +123 pts · 共振×2 · 热度 88.0
- **概述**：LLM 对 Go 做出贡献的期望和政策。
- **核心与特点**：
  - 2026 年初的某个时候，公开的生成式人工智能系统生成工作代码的能力变得更加强大。
  - 今年以来，这些系统不断得到显着改进。
  - 如今，具有推理功能和复杂 Agent 工具的大型语言模型 (LLM) 可以在…
- **工程评估**：跨 2 个平台讨论。

#### 2. [ollama/ollama](https://github.com/ollama/ollama)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `deep_eval` · ★ 190,337 · rss +0 pts · 共振×2 · 热度 83.6
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 3. [morluto/rea](https://github.com/morluto/rea)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 501,025 · 热度 76.0
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 4. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 10012 likes · 聚合衍生×15 · 热度 76.0
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 15 个同源量化变体。

#### 5. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 2988 likes · 聚合衍生×4 · 热度 76.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 6. [We call upon Congress to protect open source and open-weight A.I.](https://news.ycombinator.com/item?id=50913048)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 727 pts · 热度 76.0
- **概述**：知识不是违禁品。
- **核心与特点**：
  - 学习、创造和创新的自由是自由社会的基础。
  - 我们，以下签名的公民、研究人员、工程师、教育工作者、企业家、学生和组织，呼吁国会保护开放……
  - 不断加速的人工智能立法浪潮可能会重塑谁可以开发、访问和分发人工智能。

#### 7. [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · HN 606 pts · 热度 76.0
- **概述**：我是一名初级开发人员，随着新的人工智能开发，我的生产力变得疯狂，但这也只是预期的增长。
- **核心与特点**：
  - 我如何确保我不仅仅是我的代理人的代理人，而且能够真正学习和发展我留在这个领域所需的正确技能，或者……
  - 我发现自己对过去的人工智能日志一目了然，并没有真正记住任何新信息

#### 8. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 396,283 · 热度 75.9
- **概述**：OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack、Teams、Telegram、WhatsApp 和 20…。
- **核心与特点**：
  - 任何平台·龙虾之路
  - 网关是会话、工具、事件和通道连接的本地控制平面。
  - 配套应用程序和节点在支持的平台上添加语音、画布、相机、屏幕和设备本地操作。

#### 9. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 348,764 · 热度 75.2
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 10. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 338,808 · 热度 75.0
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 11. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `track` · ★ 323,672 · 热度 74.8
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 12. [Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · ♥ 1610 likes · 聚合衍生×1 · 热度 73.8
- **概述**：Nanbeige4.3-3B是一个基于Nanbeige4.2-3B构建的紧凑型 Agent 模型，具有仅具有3B非嵌入参数的Looped Transformer架构。
- **核心与特点**：
  - 强大的跨评测框架(Harness)泛化能力：在所有评估的评测基准框架(Harness)组合中排名第一（涵盖 CodeBuddy Code、DeepSeek…
  - 快速、强大的非思考模式：禁用思考（enable_thinking=False）以实现低延迟交互，仍然优于……
  - 3B 跨规模性能：在所有 41 个基准测试中，性能优于每个 ≤4B 基准，涵盖编码、工具使用、专业办公室工作……
- **工程评估**：已聚合 1 个同源量化变体。

#### 13. [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 273,244 · 热度 73.8
- **概述**：由 Nous Research 构建的自我改进的 AI Agent。
- **核心与特点**：
  - 300 多个模型 — 使用 /model 选择其中任何一个
  - API 密钥 — 列入白名单的机密（Telegram、OpenRouter、OpenAI、Anthropic、ElevenLabs），仅适用于
  - 但如果您不想为模型、网络搜索、图像生成、TTS 和云浏览器收集五个单独的 API 密钥，Nous Portal…

#### 14. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `track` · ★ 233,427 · 热度 72.8
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 15. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 96 upvotes · 热度 72.5
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [Just-in-Time Worlds: An Agentic World Model That Grows Where You Go](https://arxiv.org/abs/2612.22951)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ▲ 50 upvotes · E1_research_paper
- **概述**：JiT-World 通过 2D 盒子连接编程 Agent 和流视频模型，以实现按需、持久和不断发展的交互式世界，而无需昂贵的 3D 注释。
- **核心与特点**：特点：标签 agentic world model, coding agents, streaming video model, video priors，关联代码仓 tencentarc/jit-world。
- **工程评估**：附带开源代码仓。

#### 2. [Hierarchical Policy Learning for Dexterous Manipulation: Status and Future](https://arxiv.org/abs/2612.24999)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 机器学习与科学智能` · `deep_eval` · ▲ 12 upvotes · 共振×2 · E1_research_paper · 🏭 制造 `45`
- **概述**：多指灵巧手以人手为模型，可以直接复用为人手设计的工具和操纵策略，因此被认为是通用目的的关键末端执行器。
- **核心与特点**：
  - 近年来，基于模拟的强化学习、演示学习以及视觉-语言-动作等基础模型……
  - 这项调查将灵巧操纵系统分为用于任务决策的 System~2、用于运动生成的 System~1 和用于…的 System~0。
  - 我们回顾每一层的代表性方法以及连接相邻层的接口，然后检查任务注释、运动……
- **工程评估**：跨 2 个平台讨论。

#### 3. [HiDream Video: Advancing Physical and Causal Intelligence from Native Generation to Agentic, Programmable, and Interactive Worlds](https://arxiv.org/abs/2612.22396)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音 / 机器学习与科学智能` · `horizon` · ▲ 47 upvotes · E1_research_paper
- **概述**：视频生成智能不仅取决于视觉保真度，还取决于忠实的物理动力学和因果后果。
- **核心与特点**：
  - 本报告介绍了一系列 HiDream Video 模型，即 HiDream-O1-Video 和 HiDream-A1，作为实现这一目标的补充途径。
  - 在Artificial Analysis的图像到视频领域，HiDream-O1-Video-1.1在没有音频的情况下排名第四（1131 Elo），在有音频的情况下排名第九（1129 Elo）。
  - 语义推出引导视频传播，而基于实体的世界记忆则支持视觉连续性。
- **工程评估**：附带开源代码仓。

#### 4. [Edge-Expert VLA: Efficient Multi-View Integration for Vision-Language-Action Models](https://arxiv.org/abs/2612.15996)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI` · `horizon` · ▲ 11 upvotes · E1_research_paper
- **概述**：EE-VLA 将轻量级视觉专家分配给额外的摄像机视图，生成用于动作生成的紧凑令牌并减少计算，同时匹配或提高机器人操作性能。
- **核心与特点**：特点：标签 Vision-Language-Action (VLA) models, multi-view processing, visual encoding, visual tokens。

#### 5. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ♥ 517 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 6. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 96 upvotes · E1_research_paper
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

#### 7. [Agent Memory Scaling Laws for Verified Trainium Kernel Generation](https://arxiv.org/abs/2612.04978)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 机器学习与科学智能 / 软件工程、桌面端与基础设施` · `horizon` · ▲ 1 upvotes · E1_research_paper
- **概述**：在经过验证的编程 Agent 任务中，与任务相关的上下文课程可降低搜索成本并提高解决率，并通过基于可能性的分数预测下游加速。
- **核心与特点**：特点：标签 coding agents, formal verification, proof-of-correctness, language model。

#### 8. [Camera is All You Need: Teaching VLA Contact-rich Manipulation without Force Sensors](https://arxiv.org/abs/2612.24864)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `horizon` · 频道匹配 98 · E1_research_paper
- **概述**：视觉-语言-动作模型（VLA）在视觉引导操作方面已经变得非常有能力，但它们仍然难以处理诸如插入和按压等接触丰富的任务，这取决于机器人的努力程度……。
- **核心与特点**：
  - 通常的补救措施是添加力/扭矩传感器或触觉皮肤并将其读数提供给策略，从而增加成本和硬件。
  - 我们认为，示威游行中已经有这支部队了。
  - ExTra 不需要力传感器，不需要演示，也不需要对 VLA 架构进行任何更改。

#### 9. [HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling](https://arxiv.org/abs/2612.24933)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业制造、产线互联与物理 AI` · `horizon` · 频道匹配 60 · E1_research_paper · 🏭 制造 `45`
- **概述**：建造多面手机器人需要学习机器人演示之外的不同世界经验。
- **核心与特点**：
  - 我们引入HWM-0（地平线世界模型），这是一个集成了具体理解、世界预测和行动预测的统一世界模型。
  - 通过联合建模任务语义、视觉动力学和共享任务空间动作，HWM-0 从人类、机器人和……的超过 100,000 小时的学习中学习。
  - 单个检查点即可在五个机器人基准测试中实现具有竞争力的性能，而无需特定于基准测试的后期培训。

#### 10. [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 16,965 · E2_early_breakout
- **概述**：用 Rust 一点一点重写你的应用程序，每一步都与原始版本进行检查。
- **核心与特点**：
  - 适用于 TypeScript、JavaScript、Python、Go、Ruby、Java、C、PHP、C#、Kotlin、PowerShell 和 Swift。
  - 根据它所替换的程序检查 Rust 端口。
  - CPU 和中值响应时间是 Ruby 的一半，服务器响应时间中值下降了 48%；

#### 11. [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 7,649 · E2_early_breakout
- **概述**：给 Fast Anything 感觉慢的命令。
- **核心与特点**：
  - CLI、MCP 服务器和编程 Agent 插件。
  - 代理指南涵盖了 15 个 MCP 工具和四项技能。
  - 使用 Set 替换重复搜索可将数字枚举工作负载的运行时间缩短 41.4%。

#### 12. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 28,964 · E2_early_breakout
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 使用units(&quot;mm&quot;)（或sculta eval --unit mm；默认米）声明您的模型单位，.3mf/.step 携带它，.glb 缩放为米。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 13. [google/anneal](https://github.com/google/anneal)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `horizon` · ★ 4,651 · E2_early_breakout
- **概述**：Lean 4 中 Rust 程序的形式化验证。
- **核心与特点**：
  - Anneal 是 Rust 的形式验证者。
  - 现有语义权威中的基础语义：而不是判断
  - 程序类型检查，则内存安全。\[^1\] 不安全则不然

#### 14. [clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,988 · E2_early_breakout
- **概述**：开源、人工智能原生屏幕录像机。
- **核心与特点**：
  - 录制您的屏幕并讲话； Claude Code、Codex 和 Cursor 等 AI Agent 可以获取文字记录、关键时刻和屏幕截图。
  - 当您停止时·观众无需账户即可观看
  - 随处记录。 macOS、Windows、Linux

#### 15. [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,475 · E2_early_breakout
- **概述**：基于 vLLM 构建的性能设计生产 LLM 推理引擎和适用于 AWS Trainium 的 NKI 内核堆栈。
- **核心与特点**：
  - 基准套件和标准 — 可重复的 1 小时 AgentX C1–C32 P90 方法和历史运行。
  - Trainium 设置指南 — AWS Neuron SDK 先决条件、DLAMI 环境和实例配置。
  - Amazon Ergo 服务指南 — 分词器设置、权重分片缓存、并行性标志和准确性结果。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 229 条 · 精选 Top 5）

#### 1. [Go Contributions in the LLM Era](https://news.ycombinator.com/item?id=50905666)
- **信号指标**：热度 `88.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：LLM 对 Go 做出贡献的期望和政策。
- **核心与特点**：
  - 2026 年初的某个时候，公开的生成式人工智能系统生成工作代码的能力变得更加强大。
  - 今年以来，这些系统不断得到显着改进。
  - 如今，具有推理功能和复杂 Agent 工具的大型语言模型 (LLM) 可以在…
- **工程评估**：跨 2 个平台讨论。

#### 2. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `83.6` · 分级 `deep_eval` · +947 stars/7d (135.3/天)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 3. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +217.6/天 (实测32h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 15 个同源量化变体。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +781.2/天 (实测32h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +310.4/天 (实测32h)
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 15 个同源量化变体。

#### 🤖 AI Agent 与 AI 编程工程（匹配 194 条 · 精选 Top 5）

#### 1. [Ask HN: How do I stop getting dumber](https://news.ycombinator.com/item?id=50906074)
- **信号指标**：热度 `76.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：我是一名初级开发人员，随着新的人工智能开发，我的生产力变得疯狂，但这也只是预期的增长。
- **核心与特点**：
  - 我如何确保我不仅仅是我的代理人的代理人，而且能够真正学习和发展我留在这个领域所需的正确技能，或者……
  - 我发现自己对过去的人工智能日志一目了然，并没有真正记住任何新信息

#### 2. [morluto/rea](https://github.com/morluto/rea)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 3. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **信号指标**：热度 `75.9` · 分级 `track` · +69.0/天 (实测56h)
- **概述**：OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack、Teams、Telegram、WhatsApp 和 20…。
- **核心与特点**：
  - 任何平台·龙虾之路
  - 网关是会话、工具、事件和通道连接的本地控制平面。
  - 配套应用程序和节点在支持的平台上添加语音、画布、相机、屏幕和设备本地操作。

#### 4. [mattpocock/skills](https://github.com/mattpocock/skills)
- **信号指标**：热度 `75.2` · 分级 `deep_eval` · +953 stars/24h (GH Trending)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 5. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `75.0` · 分级 `deep_eval` · +588 stars/24h (GH Trending)
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 👁️ 视觉、多模态与语音（匹配 107 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +217.6/天 (实测32h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 15 个同源量化变体。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +781.2/天 (实测32h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +310.4/天 (实测32h)
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 15 个同源量化变体。

#### 4. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +173.0/天 (实测32h)
- **概述**：开源权重模型，用于图生视频生成。
- **核心与特点**：
  - 运行框架 / SDK：diffusion-single-file
  - 关键能力标签：diffusion single file, image to video, text to video, video to video

#### 5. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +144.8/天 (实测32h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 64 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +70.5/天 (实测32h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 2. [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- **信号指标**：热度 `68.4` · 分级 `track` · 增速待积累 (unknown)
- **概述**：在 PyTorch 中从头开始一步步实现类似 ChatGPT 的 LLM。
- **核心与特点**：
  - 该开源仓库包含用于开发、预训练和微调类似 GPT 的 LLM 的代码，并且是本书的官方代码开源仓库…
  - 在 50k IMDb 电影评论数据集上微调不同模型
  - 使用 Llama 3.1 70B 和 Ollama 生成偏好数据集

#### 3. [prometheus/prometheus](https://github.com/prometheus/prometheus)
- **信号指标**：热度 `65.6` · 分级 `track` · +306 stars/7d (43.7/天)
- **概述**：Prometheus监控系统和时间序列数据库。
- **核心与特点**：
  - 访问 prometheus.io 获取完整文档
  - 多种图形和仪表板支持模式
  - 支持分层和水平联合

#### 4. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `62.9` · 分级 `deep_eval` · +55.7/天 (实测32h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数变压器，它在 50,000 个开源权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。

#### 5. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `62.3` · 分级 `deep_eval` · +69.8/天 (实测32h)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 101 条 · 精选 Top 5）

#### 1. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `83.6` · 分级 `deep_eval` · +947 stars/7d (135.3/天)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +217.6/天 (实测32h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 15 个同源量化变体。

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +781.2/天 (实测32h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 4. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +144.8/天 (实测32h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 5. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +104.7/天 (实测32h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 🗄️ 数据工程、数据库与知识检索（匹配 36 条 · 精选 Top 5）

#### 1. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **信号指标**：热度 `72.0` · 分级 `deep_eval` · +248.3/天 (实测152h)
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 内置转换器不支持视频，仅支持基本的音频转录。
  - 适用于所有模式的单一 API — 一个 cu_endpoint 通过自动分析器路由处理文档、图像、音频和视频。

#### 2. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `70.7` · 分级 `deep_eval` · +369.0/天 (实测128h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 3. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `66.7` · 分级 `track` · +37.9/天 (实测32h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 的页面渲染来查找表格
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。

#### 4. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +25.2/天 (实测32h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日

#### 5. [milvus-io/milvus](https://github.com/milvus-io/milvus)
- **信号指标**：热度 `63.4` · 分级 `track` · +9 stars/24h (GH Trending)
- **概述**：Milvus 是一个高性能的云原生矢量数据库，专为可扩展的矢量 ANN 搜索而构建。
- **核心与特点**：
  - 除了通过密集向量进行语义搜索之外，Milvus 还原生支持 BM25 的全文搜索以及学习稀疏…
  - Milvus 采用计算与存储分离的分布式架构。
  - 通过在多个查询节点上加载数据段，对副本的支持进一步增强了容错能力和吞吐量。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 156 条 · 精选 Top 5）

#### 1. [morluto/rea](https://github.com/morluto/rea)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 2. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `74.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 3. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `track` · 增速待积累 (unknown)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 4. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **信号指标**：热度 `72.3` · 分级 `deep_eval` · +977.5/天 (实测56h)
- **概述**：让你的 AI Agent 像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - Ponytail 5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

#### 5. [n8n-io/n8n](https://github.com/n8n-io/n8n)
- **信号指标**：热度 `72.3` · 分级 `track` · 增速待积累 (unknown)
- **概述**：具有原生 AI 功能的公平代码工作流程自动化平台。
- **核心与特点**：
  - 将可视化构建与自定义代码、自托管或云、400 多个集成相结合。
  - 用于构建和部署 AI Agent 和工作流程的公平代码平台。
  - 利用现有的：1500 多个集成和 9,000 多个工作流程模板将 AI 与您的现有系统连接起来

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 23 条 · 精选 Top 5）

#### 1. [Hierarchical Policy Learning for Dexterous Manipulation: Status and Future](https://arxiv.org/abs/2612.24999)
- **信号指标**：制造相关 `45` · 热度 `52.6` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：多指灵巧手以人手为模型，可以直接复用为人手设计的工具和操纵策略，因此被认为是通用目的的关键末端执行器。
- **核心与特点**：
  - 近年来，基于模拟的强化学习、演示学习以及视觉-语言-动作等基础模型……
  - 这项调查将灵巧操纵系统分为用于任务决策的 System~2、用于运动生成的 System~1 和用于…的 System~0。
  - 我们回顾每一层的代表性方法以及连接相邻层的接口，然后检查任务注释、运动……
- **工程评估**：跨 2 个平台讨论。

#### 2. [Edge-Expert VLA: Efficient Multi-View Integration for Vision-Language-Action Models](https://arxiv.org/abs/2612.15996)
- **信号指标**：制造相关 `24` · 热度 `39.4` · 分级 `horizon` · 增速待积累 (unknown)
- **概述**：EE-VLA 将轻量级视觉专家分配给额外的摄像机视图，生成用于动作生成的紧凑令牌并减少计算，同时匹配或提高机器人操作性能。
- **核心与特点**：特点：标签 Vision-Language-Action (VLA) models, multi-view processing, visual encoding, visual tokens。

#### 3. [Open Robotics joins the Space Grade Linux Foundation](https://discourse.ros.org/t/open-robotics-joins-the-space-grade-linux-foundation/60782)
- **信号指标**：制造相关 `23` · 热度 `33.6` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：Open Robotics 加入太空级 Linux 基金会。
- **核心与特点**：
  - 涉及方向：ROS Discourse

#### 4. [Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video](https://arxiv.org/abs/2612.24835)
- **信号指标**：制造相关 `8` · 热度 `33.0` · 分级 `horizon` · 增速待积累 (unknown)
- **概述**：从人类以自我为中心的视频中扩展灵巧的机器人操作需要将原始 RGB 记录转换为帧对齐的监督：双手和头部摄像头的公制 3D 姿势，与每只手的动作配对……。
- **核心与特点**：
  - 我们推出 Anneal，一个统一的以自我为中心的视频注释器，通过对单个冻结的 Cosmos 3 进行参数有效的适应而构建……
  - 一次处理一个视频剪辑，通过确定性的方法，在一个 GPU 上将 15.2B 主干分摊为每 16 秒剪辑 6.7 秒…
  - 生成塔通过相机本征调节来回归连续 3D 手部骨骼和公制相机运动；的理解…

#### 5. [🤖 ros2-agent-kit: agent skills and policy gates for AI-assisted ROS 2 development](https://discourse.ros.org/t/ros2-agent-kit-agent-skills-and-policy-gates-for-ai-assisted-ros-2-development/60884)
- **信号指标**：制造相关 `30` · 热度 `30.5` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：ros2-agent-kit: Agent 技能 and policy gates for AI-assisted ROS 2 development。
- **核心与特点**：
  - 涉及方向：ROS Discourse

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 55 | 12767 | 55 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 6799 | 35 dev.to articles |
| `discourse_forums` | `community` | `ok` | 37 | 2151 | 37 topics across 4 tech forums |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 75 | 12431 | 75 rising repos |
| `github_trending` | `github` | `ok` | 163 | 24879 | 163 repos across 13 pages |
| `hackernews` | `hackernews` | `ok` | 48 | 3123 | 48 HN stories |
| `huggingface_models` | `huggingface` | `ok` | 80 | 963 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1267 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 28 | 893 | 28 spaces |
| `lobsters` | `lobsters` | `ok` | 23 | 1095 | 23 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 284 | 15367 | 284 items across 35 feeds |
| `v2ex_hot` | `v2ex` | `partial` | 16 | 9246 | 16 V2EX topics (linux: FetchTimeoutError: Source deadline exceeded for https://www.v2ex.com/api/topics/show.json) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
