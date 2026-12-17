# TechPulse Radar 技术情报日报 (2026-12-17)

- **Run ID**: `20261217T011935Z`
- **基准时间 (UTC)**: `2026-12-17T01:19:35.035500+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 834 条
- **有效公开信号**: 802 条（制造/物理AI ≥30 分: 12 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 18 条 · LLM增强 0 条 · 中文翻译 810 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-17 · 共收录 802 条技术动态（跨源讨论 15 条）**

- 全网热议：Skydive（跨 4 平台共 9 条） — 代表：saadkamal/opensky
- 增长领跑：stablyai/orca（+2393.7/天 (实测17h)） — Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude C…
- 全网焦点：Qwen/Qwen4-35B-A3B（聚合衍生×14 · 热度 95.5） — 这些工件与 Hugging Face Transformers、vLLM、SGLa…
- 前沿突破：灵巧操作的分层策略学习：现状与未来 — 多指灵巧手以人手为模型，可以直接复用为人手设计的工具和操纵策略，因此被认为是通用目的的…
- 最新动态：ollama/ollama 发布 v0.40.23（发布 12-17 01:05 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 12 项，重点关注：TARSBOT 如何将装备智能从演示转移到工厂车间、使用 NVIDIA Jetson 上的开源权重模型构建您的下一…、发布 Anomalib 库 v2.9.0。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [ollama/ollama 发布 v0.40.23](https://github.com/ollama/ollama/releases/tag/v0.40.23)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `watch` · 频道匹配 90 · 发布 12-17 01:05 UTC
- **概述**：ollama/ollama 发布 v0.40.23。
- **核心与特点**：特点：关联代码仓 ollama/ollama。
- **工程评估**：附带开源代码仓。

#### 2. [chatgpt 的 plus 用户今早重置了](https://v2ex.com/t/1265332)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · V2EX 21 回复 · 发布 12-17 00:37 UTC
- **概述**：不知道 pro 重置了吗。
- **核心与特点**：
  - 涉及方向：openai

#### 3. [\[$\] LWN.net Weekly Edition for December 17, 2026](https://lwn.net/Articles/1112856)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · 热议 · December · 发布 12-17 00:15 UTC
- **概述**：本周的 LWN.net 周报内容： 前面：openSUSE 治理；删除高内存； Python 后期绑定参数； BPF 取消；异构的正确调度…。
- **核心与特点**：
  - 简介：shadow-utils 安全性；家庭助理安全； OpenWrt 安全策略； Xenomai 解释； Fedora 选举；克登利夫 26.12；引用;…
  - 公告：新闻通讯、会议、安全更新、补丁等。

#### 4. [I don&#x27;t want your goddamn Claude output](https://news.ycombinator.com/item?id=50927814)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 692 pts · 发布 12-16 23:28 UTC
- **概述**：天哪，这么多人用他们的Claude生成的文字墙轰炸我，简直要把我活埋了。
- **核心与特点**：
  - 不，您能够将一两句话串在一起并作为提示发送，这一事实并不能使您成为专家或在任何事情上都有用处。
  - 我不想看到你他妈的Claude输出，就像你是一个两岁的孩子自豪地指着厕所里的便便一样。

#### 5. [pydantic/pydantic-ai 发布 v2.82.0 (2026-12-16)](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 75 · 发布 12-16 23:06 UTC
- **概述**：pydantic/pydantic-ai 发布 v2.82.0 (2026-12-16)。
- **核心与特点**：特点：关联代码仓 pydantic/pydantic-ai。
- **工程评估**：附带开源代码仓。

#### 6. [Show HN: I&#x27;m 80 and built a wisdom playground with AI](https://news.ycombinator.com/item?id=50927560)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 82 pts · 发布 12-16 23:02 UTC
- **概述**：解决人生重大问题的游乐场。
- **核心与特点**：
  - 无论有什么问题，都可以在一张桌子上聆听历史上最明智的声音如何回答。

#### 7. [v8.4.244 - Improve Ultralytics Tracker confidence calibration and overlap recovery (#27763)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.244)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `watch` · 频道匹配 98 · 发布 12-16 21:57 UTC
- **概述**：Ultralytics 8.4.244 改进了对象跟踪，尤其是当目标重叠或检测置信度较弱时，并添加了更清晰的 OCR 指导、AMD FP16 基准测试和更安全的…。
- **核心与特点**：
  - 主要变化更可靠的跟踪：跟踪器现在使用运动、物体大小、检测置信度和场景条件来决定何时…
  - 它优先考虑更强的检测，可以使用较弱的观察来更新现有轨迹，并且可以恢复隐藏在…中的某些同类框。
  - 改进的 YOLO26 跟踪结果：HOTA 和 IDF1 在 110 个测试设置中的 108 个中与 8.4.243 相比都有所改进，在所有 110 个设置中…
- **工程评估**：附带开源代码仓。

#### 8. [Building planetary resilience against disease outbreaks](https://research.google/blog/building-planetary-resilience-against-disease-outbreaks)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · 官方前沿发布 · 发布 12-16 21:50 UTC
- **概述**：谷歌研究院杰出工程师 Shravya Shetty 和全球健康与生态系统支持主管 Anna Carter。
- **核心与特点**：
  - 建立疫情抵御能力意味着帮助卫生系统和社区为疾病威胁做好准备、吸收疾病威胁并从中恢复，同时保持……
  - 在这里，我们分享了如何使用 Google Earth AI 来加强预期行动、卫生系统准备工作和疫情应对能力……
  - 作为谷歌更广泛的危机恢复计划的一部分，该计划将人工智能应用于洪水预报、野火等现实世界的紧急情况……

#### 9. [astral-sh/uv 发布 0.13.17](https://github.com/astral-sh/uv/releases/tag/0.13.17)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-16 21:39 UTC
- **概述**：astral-sh/uv 发布 0.13.17。
- **核心与特点**：特点：关联代码仓 astral-sh/uv。
- **工程评估**：附带开源代码仓。

#### 10. [Faster Program Loading on Linux](https://lobste.rs/s/csoobw)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · Lobsters 7 pts · 发布 12-16 21:17 UTC
- **概述**：如果程序依赖于许多或大型共享库，则在 Linux 上加载程序会很慢。
- **核心与特点**：
  - 即使所有文件都在页面缓存中，某些程序也需要 100 毫秒或更长时间才能到达 main。
  - 对于前两个，我们以兼容的方式扩展了 ELF，因此我们的链接器生成的文件仍然加载在未经修改的 Linux 系统上，但没有……
  - 通过我们的原型，包括 FFmpeg、Clang 和 LibreOffice 在内的 12 个程序的加载速度提高了 2.7 倍到 11 倍。

#### 11. [Build agentic customer research workflows with AWS Quick and Listen Labs](https://aws.amazon.com/blogs/machine-learning/build-agentic-customer-research-workflows-with-aws-quick-and-listen-labs)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-16 20:36 UTC
- **概述**：这篇文章是与 Listen Labs 的 Allie Rawson、Jin Baik 和 Erica Won 共同撰写的。
- **核心与特点**：
  - 产品团队有 3 个用于入职的早期消息传递方向和一个发布日期。
  - 在编写最终副本之前，团队希望了解客户关心什么以及为什么。
  - 团队经常在发布后对完成的副本进行 A/B 测试。

#### 12. [Evaluating AI agents on open-ended computer architecture design](https://news.ycombinator.com/item?id=50925475)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · HN 15 pts · 发布 12-16 20:19 UTC
- **概述**：自主 AI Agent 正在改变软件工程，但架构设计对于代理来说更加困难。
- **核心与特点**：
  - 回答这个问题需要一个基准，构建这样的基准面临三个挑战：已发布的设计出现在训练中……
  - 使用 ArchEval 基础设施，计算机体系结构的博士生构建了 ArchEval-Bench，这是计算机十个领域的一套包含 15 个任务的套件……
  - 我们的第二个发现是，人工智能辅助使小团队可以建立严格的架构基准。

#### 13. [Gemini Live 1 and Gemini Live Duplex 1](https://news.ycombinator.com/item?id=50925298)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 220 pts · 发布 12-16 20:07 UTC
- **概述**：Google 推出 Gemini Live 1 和 Gemini Live Duplex 1，支持实时、全双工音频和视频对话。
- **核心与特点**：
  - 今天，我们宣布推出 Gemini Live 1 和 Gemini Live Duplex 1。
  - Gemini Live Duplex 1 建立在低延迟视听对话的共享基础上，作为我们的全双工模型首次亮相，可以看到、听到……
  - 谷歌 DeepMind 研究副总裁

#### 14. [Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · 官方前沿发布 · 发布 12-16 20:03 UTC
- **概述**：Google 推出 Gemini Live 1 和 Gemini Live Duplex 1，支持实时、全双工音频和视频对话。
- **核心与特点**：
  - 今天，我们宣布推出 Gemini Live 1 和 Gemini Live Duplex 1。
  - Gemini Live Duplex 1 建立在低延迟视听对话的共享基础上，作为我们的全双工模型首次亮相，可以看到、听到……
  - 谷歌 DeepMind 研究副总裁

#### 15. [ClickHouse: Add the \`KDB\` table engine and the \`kdb\` table function](https://news.ycombinator.com/item?id=50924795)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · HN 42 pts · 发布 12-16 19:34 UTC
- **概述**：ClickHouse® 是一个开源的面向列的数据库管理系统，可以实时生成分析数据报告。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 188,945 · +2393.7/天 (实测17h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 2. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 108,603 · +1599.1/天 (实测17h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 3. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `deep_eval` · ★ 23,063 · +1450.9/天 (实测17h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 手动添加：单击客户端配置卡片中的复制配置，合并到 AI 客户端的 MCP 配置文件中。
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。

#### 4. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 349,627 · +1218.0/天 (实测17h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 5. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 102,983 · +1088.2/天 (实测17h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售 Token。它会驱动您已登录的代理。

#### 6. [openai/plugins](https://github.com/openai/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 10,110 · +1007.7/天 (实测17h)
- **概述**：该开源仓库包含 Codex 插件示例的精选集合。
- **核心与特点**：
  - 用于 Expo 和 React Native 应用程序、SDK 升级、EAS 工作流程和 Codex Run 操作的插件/expo
  - plugins/netlify、plugins/remotion 和 plugins/google-slides 用于其他公共技能和 MCP 支持的插件包
  - 用于 use_figma、Code to Canvas、Code Connect 和设计系统规则的插件/figma

#### 7. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 214,742 · +755.1/天 (实测17h)
- **概述**：让你的 AI Agent 像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - Ponytail 5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

#### 8. [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 2,618 · +719.8/天 (实测17h)
- **概述**：快速、原生的 Microsoft Teams 聊天客户端。
- **核心与特点**：
  - 本地 MCP 服务器，默认关闭（设置 &gt; MCP）
  - 安装：首次启动时，应用程序会自动将其安装到 ~/.local/share/rusty-teams/teams 并添加一个菜单条目。
  - 1:1 和群组通话、来电提示、活动中的未接来电

#### 9. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 21,236 · +663.3/天 (实测17h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开源权重模型
  - 免费、私有、开源：无 Token 成本，没有任何东西离开您的机器，Apache 2.0

#### 10. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 64,920 · +628.1/天 (实测17h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 11. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 339,216 · +575.8/天 (实测17h)
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 12. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 141,537 · +503.9/天 (实测17h)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent 生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开源权重 LLM 实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 13. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 3279 likes · 聚合衍生×4 · +410.7/天 (实测17h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 14. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 10173 likes · 聚合衍生×14 · +227.2/天 (实测17h)
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 14 个同源量化变体。

#### 15. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 224 upvotes · +180.7/天 (实测17h)
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `deep_eval` · ★ 2,956 · HN +428 pts · 共振×2 · 热度 100.0
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。
- **工程评估**：跨 2 个平台讨论。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 10173 likes · 聚合衍生×14 · 热度 95.5
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 14 个同源量化变体。

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 3279 likes · 聚合衍生×4 · 热度 93.5
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 4. [New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://news.ycombinator.com/item?id=50922254)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 211 pts · 热度 89.6
- **概述**：DeepSeek V4.1 Flash 1214 在我们的编码基准测试中解决了 129 个真实 Go 后端任务中的 113 个（87.6%），在 36 个模型中排名第 4，总成本为 14.86 美元。
- **核心与特点**：
  - 在每个解决任务的成本大致相同的情况下，这比 1017 多了 15 个点。
  - 这使得它在 36 款车型中与 Claude Sonnet 5.5 和 GPT-6 Astra 并列第四。
  - 整个运行成本为 14.86 美元，或每个解决任务 0.13 美元。

#### 5. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 18,587 · 热度 87.9
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕代理，适用于任何型号。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 6. [LadybirdBrowser/ladybird](https://github.com/LadybirdBrowser/ladybird)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · ★ 71,986 · HN +100 pts · 共振×2 · 热度 82.0
- **概述**：Ladybird 是一款真正独立的网络浏览器，使用基于网络标准的新颖引擎。
- **核心与特点**：
  - Ladybird 采用多进程架构，有一个主 UI 进程
  - 目前很多核心库支持组件都是继承自SerenityOS
  - LibUnicode：Unicode 和区域设置支持
- **工程评估**：跨 2 个平台讨论。

#### 7. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `deep_eval` · ★ 51,563 · HN +42 pts · 共振×2 · 热度 82.0
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日
- **工程评估**：跨 2 个平台讨论。

#### 8. [I don&#x27;t want your goddamn Claude output](https://news.ycombinator.com/item?id=50927814)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 692 pts · 热度 82.0
- **概述**：天哪，这么多人用他们的Claude生成的文字墙轰炸我，简直要把我活埋了。
- **核心与特点**：
  - 不，您能够将一两句话串在一起并作为提示发送，这一事实并不能使您成为专家或在任何事情上都有用处。
  - 我不想看到你他妈的Claude输出，就像你是一个两岁的孩子自豪地指着厕所里的便便一样。

#### 9. [Go Contributions in the LLM Era](https://lobste.rs/s/3dxee8)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · Lobsters 141 pts · 热度 82.0
- **概述**：LLM 对 Go 做出贡献的期望和政策。
- **核心与特点**：
  - 2026 年初的某个时候，公开的生成式人工智能系统生成工作代码的能力变得更加强大。
  - 今年以来，这些系统不断得到显着改进。
  - 如今，具有推理功能和复杂 Agent 工具的大型语言模型 (LLM) 可以在…

#### 10. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 473 likes · 热度 81.1
- **概述**：Clef-2 是一个多模态决策模型。
- **核心与特点**：
  - 骨干网：BF16 中的 Qwen/Qwen4-35B-A3B，包括其视觉编码器。
  - 联合模式头：一个变压器头，读取主干的最终隐藏状态并对所有问题的选项进行联合评分。
  - 输出：每个允许的选项一个 logit。对每个问题应用 softmax 来获取概率。

#### 11. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `deep_eval` · ★ 84,381 · 热度 80.3
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 12. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 224 upvotes · 热度 80.0
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

#### 13. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 端侧大模型与本地推理` · `deep_eval` · ★ 25,308 · 热度 79.7
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 14. [nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · ♥ 341 likes · 聚合衍生×1 · 热度 77.8
- **概述**：Qwen4-35B-A3B，未经审查，固定模型的粗糙边缘。
- **核心与特点**：
  - Tool-Eval-Bench 从 87.0% 上升到 91.7%，并且在所有三轮运行中 1.4 都超过了 1.3。
  - 在高度努力的情况下，在相似的准确率下，它使用的令牌减少了 13%，因此答案会更快到达。
  - 知识。 MMLU从77.7%上升到81.3%。拒绝率保持在 0.2%，unboundBench 的截止值减少了一半，从 1,200 份中的 32 份减少到 16 份。
- **工程评估**：已聚合 1 个同源量化变体。

#### 15. [ollama/ollama](https://github.com/ollama/ollama)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `deep_eval` · ★ 190,396 · rss +0 pts · 共振×2 · 热度 77.6
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [Hierarchical Policy Learning for Dexterous Manipulation: Status and Future](https://arxiv.org/abs/2612.24999)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 机器学习与科学智能` · `deep_eval` · ▲ 14 upvotes · 共振×2 · E1_research_paper · 🏭 制造 `45`
- **概述**：多指灵巧手以人手为模型，可以直接复用为人手设计的工具和操纵策略，因此被认为是通用目的的关键末端执行器。
- **核心与特点**：
  - 近年来，基于模拟的强化学习、演示学习以及视觉-语言-动作等基础模型……
  - 这项调查将灵巧操纵系统分为用于任务决策的 System~2、用于运动生成的 System~1 和用于…的 System~0。
  - 我们回顾每一层的代表性方法以及连接相邻层的接口，然后检查任务注释、运动……
- **工程评估**：跨 2 个平台讨论。

#### 2. [Just-in-Time Worlds: An Agentic World Model That Grows Where You Go](https://arxiv.org/abs/2612.22951)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ▲ 64 upvotes · E1_research_paper
- **概述**：JiT-World 通过 2D 盒子连接编程 Agent 和流视频模型，以实现按需、持久和不断发展的交互式世界，而无需昂贵的 3D 注释。
- **核心与特点**：特点：标签 agentic world model, coding agents, streaming video model, video priors，关联代码仓 tencentarc/jit-world。
- **工程评估**：附带开源代码仓。

#### 3. [Edge-Expert VLA: Efficient Multi-View Integration for Vision-Language-Action Models](https://arxiv.org/abs/2612.15996)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI` · `horizon` · ▲ 17 upvotes · E1_research_paper
- **概述**：EE-VLA 将轻量级视觉专家分配给额外的摄像机视图，生成用于动作生成的紧凑令牌并减少计算，同时匹配或提高机器人操作性能。
- **核心与特点**：特点：标签 Vision-Language-Action (VLA) models, multi-view processing, visual encoding, visual tokens。

#### 4. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 18,587 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕代理，适用于任何型号。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 5. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ♥ 571 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 6. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `track` · ★ 1,180 · E2_early_breakout
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源 16 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任何型号 + stdio MCP。
- **核心与特点**：
  - 微秒操作系统检查 + 可选 RTX 4090 CUDA 工作线程（引擎/）：快速本地窗口焦点谓词以微秒为单位验证例行操作…
  - 在 git 外部本地保存 API 密钥，或将 deskdive.example.toml 指向 Ollama 或任何 OpenAI 兼容端点
  - 任何模型规划器和语音路由：预配置的配置文件支持 Deepseek-chat 快速模式（快速）、低思维模式（推理）、双向…

#### 7. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 224 upvotes · E1_research_paper
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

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

#### 10. [EschatiaLabs/localdive](https://github.com/EschatiaLabs/localdive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `horizon` · ★ 316 · E2_early_breakout
- **概述**：OpenAI Skydive 的完全本地、免费和开源替代方案。
- **核心与特点**：
  - 适用于 Mac、Windows 和 Linux 的音频计算机，全部在您的机器上。
  - 决策模型选择每个动作，Deixis 指向并点击、聆听、VoxCPM 或本地语音回复以及语言模型答案。
  - MCP 为其他 AI Agent 提供本地屏幕、输入和语音工具。

#### 11. [AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue](https://arxiv.org/abs/2612.11004)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `track` · ▲ 41 upvotes · E1_research_paper
- **概述**：AV-DuplexBench 提供了一个统一的全双工视听基准，评估助理是否应该改变或保留跨说话/静音状态和音频/视觉提示的行为，同时揭示当前的差距…。
- **核心与特点**：特点：标签 full-duplex audio-visual interaction, audio-visual interaction systems, real-time audio-visual interaction systems, continuous visual streams，关联代码仓 seerray-lab/av-duplexbench。
- **工程评估**：附带开源代码仓。

#### 12. [InnovatorVL-v2: A Multimodal Large Language Model for Scientific Discovery and Industry](https://arxiv.org/abs/2612.21257)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `horizon` · ▲ 36 upvotes · E1_research_paper
- **概述**：我们推出 InnovatorVL-v2，这是一种基于 Qwen3.5-9B-Base 构建的密集 9B 参数多模态模型，通过以系统管理公共信息为中心的培训管道，加强一般和科学理解。
- **核心与特点**：
  - 训练管道结合了数据选择、指令合成、混合优化和令牌级信用分配。
  - 然后，基于排名的混合优化采用 MergeMix 的模型合并代理来使用基准内选择保留数据的比例…
  - 在 22 个基准测试中，InnovatorVL-v2 在一般、科学和空间理解方面的平均得分为 80.18、59.71 和 61.56……
- **工程评估**：附带开源代码仓。

#### 13. [Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video](https://arxiv.org/abs/2612.24835)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `horizon` · ▲ 12 upvotes · E1_research_paper
- **概述**：从人类以自我为中心的视频中扩展灵巧的机器人操作需要将原始 RGB 记录转换为帧对齐的监督：双手和头部摄像头的公制 3D 姿势，与每只手的动作配对……。
- **核心与特点**：
  - 我们推出 Anneal，一个统一的以自我为中心的视频注释器，通过对单个冻结的 Cosmos 3 进行参数有效的适应而构建……
  - 一次处理一个视频剪辑，通过确定性的方法，在一个 GPU 上将 15.2B 主干分摊为每 16 秒剪辑 6.7 秒…
  - 生成塔通过相机本征调节来回归连续 3D 手部骨骼和公制相机运动；的理解…

#### 14. [Sage Evolve: A Self-Evolving Framework Driven by Blackbox Dynamic Observation](https://arxiv.org/abs/2612.24800)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `track` · ▲ 35 upvotes · E1_research_paper
- **概述**：培训后持续的自我进化并不取决于培训的执行，而是取决于评估是否不断地暴露出真正的能力差距，因为静态的、公开的基准很快就会饱和并导致过度拟合或……。
- **核心与特点**：
  - 我们推出了 1.0，一个基于双环架构的开源框架，将模型优化与动态能力观察相结合。
  - 虽然观察不断引导培训优先事项，但其评估组件 Sage Atlas 独立于培训反馈而发展，以…
  - 在执行方面，通过实验树内存、严格的数据门和跨轮技能将诊断转化为迭代更新……
- **工程评估**：附带开源代码仓。

#### 15. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `deep_eval` · ★ 2,956 · HN +428 pts · 共振×2 · E2_early_breakout
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。
- **工程评估**：跨 2 个平台讨论。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 200 条 · 精选 Top 5）

#### 1. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **信号指标**：热度 `100.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。
- **工程评估**：跨 2 个平台讨论。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +227.2/天 (实测17h)
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 14 个同源量化变体。

#### 3. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +194.8/天 (实测17h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 4. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +112.9/天 (实测17h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 5. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +86.1/天 (实测17h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 🤖 AI Agent 与 AI 编程工程（匹配 172 条 · 精选 Top 5）

#### 1. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **信号指标**：热度 `100.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。
- **工程评估**：跨 2 个平台讨论。

#### 2. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `94.5` · 分级 `deep_eval` · +56.5/天 (实测17h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 3. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **信号指标**：热度 `87.9` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕代理，适用于任何型号。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 4. [langbot-app/LangBot](https://github.com/langbot-app/LangBot)
- **信号指标**：热度 `79.7` · 分级 `deep_eval` · +217.4/天 (实测17h)
- **概述**：AI agents that work in your chats - 让 AI 在对话里干活 / Workflow、Agent、Knowledge、Plugins / Bots for Discord / Slack / LINE / Telegram / WeChat(企业微信, 企微智能机器人, 公众号) / 飞书 / 钉钉 / QQ…。
- **核心与特点**：
  - 开源项目 · 主力语言 Python

#### 5. [banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF)
- **信号指标**：热度 `77.9` · 分级 `deep_eval` · +91.7/天 (实测17h)
- **概述**：《神鬼寓言 5》的编码和调试工作流程被提炼为本地 35B-A3B MoE — 每个 Token仅 3B 激活参数。
- **核心与特点**：
  - 包括原始 BF16 LoRA。 adapter_bf16.safetensors 允许您将此摘要合并到您自己的 Qwen4-35B-A3B 构建中。
  - 总共 35B，活跃 3B。专家混合架构 — 将专家保留在系统 RAM (--n-cpu-moe) 中，甚至可以在 8 GB 笔记本电脑 GPU 上运行。
  - 《神鬼寓言 5》本地编码风格。提炼出《神鬼寓言 5》的编码和调试轨迹：阅读问题、推理、修复、解释。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 👁️ 视觉、多模态与语音（匹配 103 条 · 精选 Top 5）

#### 1. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +227.2/天 (实测17h)
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 14 个同源量化变体。

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +194.8/天 (实测17h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +112.9/天 (实测17h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 4. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +86.1/天 (实测17h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 5. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +410.7/天 (实测17h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 54 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +84.7/天 (实测17h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 2. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `63.4` · 分级 `track` · +39.5/天 (实测17h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数变压器，它在 50,000 个开源权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。

#### 3. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `63.0` · 分级 `track` · +53.6/天 (实测17h)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)

#### 4. [Sage Evolve: A Self-Evolving Framework Driven by Blackbox Dynamic Observation](https://arxiv.org/abs/2612.24800)
- **信号指标**：热度 `62.8` · 分级 `track` · +14.1/天 (实测17h)
- **概述**：培训后持续的自我进化并不取决于培训的执行，而是取决于评估是否不断地暴露出真正的能力差距，因为静态的、公开的基准很快就会饱和并导致过度拟合或……。
- **核心与特点**：
  - 我们推出了 1.0，一个基于双环架构的开源框架，将模型优化与动态能力观察相结合。
  - 虽然观察不断引导培训优先事项，但其评估组件 Sage Atlas 独立于培训反馈而发展，以…
  - 在执行方面，通过实验树内存、严格的数据门和跨轮技能将诊断转化为迭代更新……
- **工程评估**：附带开源代码仓。

#### 5. [InnovatorVL-v2: A Multimodal Large Language Model for Scientific Discovery and Industry](https://arxiv.org/abs/2612.21257)
- **信号指标**：热度 `61.2` · 分级 `horizon` · +12.7/天 (实测17h)
- **概述**：我们推出 InnovatorVL-v2，这是一种基于 Qwen3.5-9B-Base 构建的密集 9B 参数多模态模型，通过以系统管理公共信息为中心的培训管道，加强一般和科学理解。
- **核心与特点**：
  - 训练管道结合了数据选择、指令合成、混合优化和令牌级信用分配。
  - 然后，基于排名的混合优化采用 MergeMix 的模型合并代理来使用基准内选择保留数据的比例…
  - 在 22 个基准测试中，InnovatorVL-v2 在一般、科学和空间理解方面的平均得分为 80.18、59.71 和 61.56……
- **工程评估**：附带开源代码仓。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 82 条 · 精选 Top 5）

#### 1. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **信号指标**：热度 `100.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。
- **工程评估**：跨 2 个平台讨论。

#### 2. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +194.8/天 (实测17h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 3. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +112.9/天 (实测17h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 4. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +86.1/天 (实测17h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 5. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `94.5` · 分级 `deep_eval` · +56.5/天 (实测17h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 🗄️ 数据工程、数据库与知识检索（匹配 38 条 · 精选 Top 5）

#### 1. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `82.0` · 分级 `deep_eval` · +21.2/天 (实测17h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日
- **工程评估**：跨 2 个平台讨论。

#### 2. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `67.0` · 分级 `track` · +29.6/天 (实测17h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 的页面渲染来查找表格
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。

#### 3. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.7` · 分级 `deep_eval` · +455.9/天 (实测17h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 4. [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **信号指标**：热度 `59.6` · 分级 `track` · +7.1/天 (实测17h)
- **概述**：simdjson：每秒解析 GB 字节的 JSON。
- **核心与特点**：
  - 由 Facebook/Meta Velox、Node.js 运行时、ClickHouse、WatermelonDB、Apache Doris、Milvus、StarRocks 使用
  - 快速：比常用的生产级 JSON 解析器快 4 倍以上。
  - API包含自动生成的API文档。

#### 5. [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **信号指标**：热度 `57.0` · 分级 `track` · +23.2/天 (实测113h)
- **概述**：DuckDB是一个高性能分析数据库系统。
- **核心与特点**：
  - DuckDB 直接从本地磁盘或远程读取和写入各种文件格式，包括 CSV、Parquet、JSON 和 Excel…
  - 要测试性能，您可以运行 BUILD_BENCHMARK=1 BUILD_TPCH=1 make ，然后通过以下方式从根目录执行多个标准基准测试
  - 基准测试的详细信息请参阅我们的基准测试指南。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 130 条 · 精选 Top 5）

#### 1. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **信号指标**：热度 `100.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。
- **工程评估**：跨 2 个平台讨论。

#### 2. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **信号指标**：热度 `87.9` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕代理，适用于任何型号。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 3. [I Built a 60fps Three.js &amp; Canvas Studio for 14 YouTube Shorts—Got 16.9K Views, 16 Subs, and Pulled the Plug](https://dev.to/dj29/i-built-a-60fps-threejs-canvas-studio-for-14-youtube-shorts-got-169k-views-16-subs-and-pulled-4n49)
- **信号指标**：热度 `72.9` · 分级 `track` · 增速待积累 (unknown)
- **概述**：首次上传于 12 月 4 日上线。
- **核心与特点**：
  - 不到两周后（总共 12 天），而不是编辑……
  - 标记为 webdev、Threejs、Python、buildinpublic。
  - 开发者大脑的巅峰对工程乐趣

#### 4. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **信号指标**：热度 `71.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源 16 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任何型号 + stdio MCP。
- **核心与特点**：
  - 微秒操作系统检查 + 可选 RTX 4090 CUDA 工作线程（引擎/）：快速本地窗口焦点谓词以微秒为单位验证例行操作…
  - 在 git 外部本地保存 API 密钥，或将 deskdive.example.toml 指向 Ollama 或任何 OpenAI 兼容端点
  - 任何模型规划器和语音路由：预配置的配置文件支持 Deepseek-chat 快速模式（快速）、低思维模式（推理）、双向…

#### 5. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.6` · 分级 `deep_eval` · +2393.7/天 (实测17h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 28 条 · 精选 Top 5）

#### 1. [Hierarchical Policy Learning for Dexterous Manipulation: Status and Future](https://arxiv.org/abs/2612.24999)
- **信号指标**：制造相关 `45` · 热度 `54.9` · 分级 `deep_eval` · +2.8/天 (实测17h)
- **概述**：多指灵巧手以人手为模型，可以直接复用为人手设计的工具和操纵策略，因此被认为是通用目的的关键末端执行器。
- **核心与特点**：
  - 近年来，基于模拟的强化学习、演示学习以及视觉-语言-动作等基础模型……
  - 这项调查将灵巧操纵系统分为用于任务决策的 System~2、用于运动生成的 System~1 和用于…的 System~0。
  - 我们回顾每一层的代表性方法以及连接相邻层的接口，然后检查任务注释、运动……
- **工程评估**：跨 2 个平台讨论。

#### 2. [How TARSBOT Is Moving Embodied AI From Demonstrations to Factory Floors](https://spectrum.ieee.org/tarsbot-embodied-ai-factory-robots)
- **信号指标**：制造相关 `83` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：在过去的几年里，“具身智能”经常通过备受瞩目的演示来讨论：人形机器人在舞台上表演，灵巧的双手操纵物体，或者……。
- **核心与特点**：
  - 然而，更重要的转变正在其他地方进行：在真实的生产线上。
  - TARSBOT 认为，仅仅通过将大型语言模型 (LLM) 附加到机器人上，实体智能不会成熟。
  - 工业部署需要一种不同类型的基础模型——一种针对物理世界而不仅仅是信息世界进行训练的模型。
- **工程评估**：制造 / 物理 AI 相关（83 分）。

#### 3. [Ping-Pong Robot Is a Breakthrough for Humanoids](https://spectrum.ieee.org/ping-pong-humanoid-robot)
- **信号指标**：制造相关 `53` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：第一个仅依靠机载摄像头打乒乓球的人形机器人进行了突破性演示，这可能为大幅降低人形机器人成本铺平道路……。
- **核心与特点**：
  - 新功能还可以极大地扩展人形机器人可以执行的环境范围和任务范围，从而实现部署……
  - SMASH 人形系统由香港大学和中国具身智能公司 Kinetix 的研究团队开发…
  - 但是，虽然早期的机器人乒乓球冠军需要复杂且昂贵的外部动作捕捉系统来跟踪乒乓球……
- **工程评估**：制造 / 物理 AI 相关（53 分）。

#### 4. [Build Your Next AI Project Using Open Models on NVIDIA Jetson](https://developer.nvidia.com/blog/build-your-next-ai-project-using-open-models-on-nvidia-jetson)
- **信号指标**：制造相关 `61` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：将相机变成了解您工作空间的助手，为机器人提供对话界面，或构建一个视频监视器来检测事件并…。
- **核心与特点**：
  - 开源权重模型提供了这些应用程序背后的感知、推理和行动能力。
  - NVIDIA Jetson 汇集了加速计算、AI 软件以及相机和机器人接口，可帮助您……来源
- **工程评估**：制造 / 物理 AI 相关（61 分）。

#### 5. [Ash drives a real robot arm from an 8 GB Jetson, with skills learned in simulation](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm)
- **信号指标**：制造相关 `15` · 热度 `48.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：多元宇宙计算关于Hugging Face部的博客文章。
- **核心与特点**：
  - 在我们的第一篇文章中，我们说过 Ash 是为边缘而设计的。
  - 它正在驱动 Jetson Orin Nano Super (8 GB) 上的真实手臂，执行它在模拟中学到的任务。
  - 我们针对 SO-101（一款低成本开源机器人手臂）对 Ash-Droid 进行了微调。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 55 | 12916 | 55 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 2389 | 35 dev.to articles |
| `discourse_forums` | `community` | `ok` | 38 | 2109 | 38 topics across 4 tech forums |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `partial` | 25 | 1954 | global_viral_7d: HTTP 403 (rate limited) |
| `github_trending` | `github` | `ok` | 170 | 19573 | 170 repos across 13 pages |
| `hackernews` | `hackernews` | `ok` | 50 | 2547 | 50 HN stories |
| `huggingface_models` | `huggingface` | `ok` | 80 | 982 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1231 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 29 | 908 | 29 spaces |
| `lobsters` | `lobsters` | `ok` | 20 | 947 | 20 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 283 | 12847 | 283 items across 35 feeds |
| `v2ex_hot` | `v2ex` | `ok` | 17 | 2149 | 17 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
