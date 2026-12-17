# TechPulse Radar 技术情报日报 (2026-12-17)

- **Run ID**: `20261217T000002Z`
- **基准时间 (UTC)**: `2026-12-17T00:00:02.217402+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 860 条
- **有效公开信号**: 834 条（制造/物理AI ≥30 分: 11 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 108 条 · LLM增强 0 条 · 中文翻译 837 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-17 · 共收录 834 条技术动态（跨源讨论 12 条）**

- 增长领跑：stablyai/orca（+2326.7/天 (实测16h)） — Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude C…
- 全网焦点：ClickHouse/ClickHouse（跨 2 平台共振 · 热度 88.0） — ClickHouse® 是一个实时分析数据库管理系统
- 前沿突破：灵巧操作的分层策略学习：现状与未来 — 多指灵巧手以人手为模型，可以直接复用为人手设计的工具和操纵策略，因此被认为是通用目的的…
- 最新动态：ollama/ollama 发布 v0.40.23（发布 12-16 23:54 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 11 项，重点关注：TARSBOT 如何将装备智能从演示转移到工厂车间、使用 NVIDIA Jetson 上的开源权重模型构建您的下一…、发布 Anomalib 库 v2.9.0。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [ollama/ollama 发布 v0.40.23](https://github.com/ollama/ollama/releases/tag/v0.40.23)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `watch` · 频道匹配 100 · 发布 12-16 23:54 UTC
- **概述**：ollama/ollama 发布 v0.40.23。
- **核心与特点**：特点：关联代码仓 ollama/ollama。
- **工程评估**：附带开源代码仓。

#### 2. [I don&#x27;t want your goddamn Claude output](https://news.ycombinator.com/item?id=50927814)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 139 pts · 发布 12-16 23:28 UTC
- **概述**：天哪，这么多人用他们的Claude生成的文字墙轰炸我，简直要把我活埋了。
- **核心与特点**：
  - 不，您能够将一两句话串在一起并作为提示发送，这一事实并不能使您成为专家或在任何事情上都有用处。
  - 我不想看到你他妈的Claude输出，就像你是一个两岁的孩子自豪地指着厕所里的便便一样。

#### 3. [pydantic/pydantic-ai 发布 v2.82.0 (2026-12-16)](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 75 · 发布 12-16 23:06 UTC
- **概述**：pydantic/pydantic-ai 发布 v2.82.0 (2026-12-16)。
- **核心与特点**：特点：关联代码仓 pydantic/pydantic-ai。
- **工程评估**：附带开源代码仓。

#### 4. [xkcd 3338: Internet Friends](https://simonwillison.net/2026/Dec/16/xkcd-3338-internet-friends)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 38 · 发布 12-16 22:17 UTC
- **概述**：今天的 xkcd 很漂亮，值得花一些时间（很长）。
- **核心与特点**：
  - 这是 Simon Willison 于 2026 年 12 月 16 日发布的链接帖子。

#### 5. [v8.4.244 - Improve Ultralytics Tracker confidence calibration and overlap recovery (#27763)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.244)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `watch` · 频道匹配 98 · 发布 12-16 21:57 UTC
- **概述**：Ultralytics 8.4.244 改进了对象跟踪，尤其是当目标重叠或检测置信度较弱时，并添加了更清晰的 OCR 指导、AMD FP16 基准测试和更安全的…。
- **核心与特点**：
  - 主要变化更可靠的跟踪：跟踪器现在使用运动、物体大小、检测置信度和场景条件来决定何时…
  - 它优先考虑更强的检测，可以使用较弱的观察来更新现有轨迹，并且可以恢复隐藏在…中的某些同类框。
  - 改进的 YOLO26 跟踪结果：HOTA 和 IDF1 在 110 个测试设置中的 108 个中与 8.4.243 相比都有所改进，在所有 110 个设置中…
- **工程评估**：附带开源代码仓。

#### 6. [astral-sh/uv 发布 0.13.17](https://github.com/astral-sh/uv/releases/tag/0.13.17)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-16 21:39 UTC
- **概述**：astral-sh/uv 发布 0.13.17。
- **核心与特点**：特点：关联代码仓 astral-sh/uv。
- **工程评估**：附带开源代码仓。

#### 7. [Faster Program Loading on Linux](https://lobste.rs/s/csoobw)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · Lobsters 6 pts · 发布 12-16 21:17 UTC
- **概述**：如果程序依赖于许多或大型共享库，则在 Linux 上加载程序会很慢。
- **核心与特点**：
  - 即使所有文件都在页面缓存中，某些程序也需要 100 毫秒或更长时间才能到达 main。
  - 对于前两个，我们以兼容的方式扩展了 ELF，因此我们的链接器生成的文件仍然加载在未经修改的 Linux 系统上，但没有……
  - 通过我们的原型，包括 FFmpeg、Clang 和 LibreOffice 在内的 12 个程序的加载速度提高了 2.7 倍到 11 倍。

#### 8. [Build agentic customer research workflows with AWS Quick and Listen Labs](https://aws.amazon.com/blogs/machine-learning/build-agentic-customer-research-workflows-with-aws-quick-and-listen-labs)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-16 20:36 UTC
- **概述**：这篇文章是与 Listen Labs 的 Allie Rawson、Jin Baik 和 Erica Won 共同撰写的。
- **核心与特点**：
  - 产品团队有 3 个用于入职的早期消息传递方向和一个发布日期。
  - 在编写最终副本之前，团队希望了解客户关心什么以及为什么。
  - 团队经常在发布后对完成的副本进行 A/B 测试。

#### 9. [Evaluating AI agents on open-ended computer architecture design](https://news.ycombinator.com/item?id=50925475)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · HN 11 pts · 发布 12-16 20:19 UTC
- **概述**：自主 AI Agent 正在改变软件工程，但架构设计对于代理来说更加困难。
- **核心与特点**：
  - 回答这个问题需要一个基准，构建这样的基准面临三个挑战：已发布的设计出现在训练中……
  - 使用 ArchEval 基础设施，计算机体系结构的博士生构建了 ArchEval-Bench，这是计算机十个领域的一套包含 15 个任务的套件……
  - 我们的第二个发现是，人工智能辅助使小团队可以建立严格的架构基准。

#### 10. [Gemini Live 1 and Gemini Live Duplex 1](https://news.ycombinator.com/item?id=50925298)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 204 pts · 发布 12-16 20:07 UTC
- **概述**：Google 推出 Gemini Live 1 和 Gemini Live Duplex 1，支持实时、全双工音频和视频对话。
- **核心与特点**：
  - 今天，我们宣布推出 Gemini Live 1 和 Gemini Live Duplex 1。
  - Gemini Live Duplex 1 建立在低延迟视听对话的共享基础上，作为我们的全双工模型首次亮相，可以看到、听到……
  - 谷歌 DeepMind 研究副总裁

#### 11. [Own Your Phone Initiative](https://news.ycombinator.com/item?id=50925154)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 565 pts · Lobsters +33 pts · 共振×2 · 发布 12-16 19:58 UTC
- **概述**：银行、公共服务和身份应用程序不包括非工厂系统，限制了我们如何使用我们的手机。
- **核心与特点**：
  - 在所有硬件上使用自定义密钥无条件引导加载程序解锁和重新锁定，无需制造商许可或保修损失。
- **工程评估**：跨 2 个平台讨论。

#### 12. [ClickHouse: Add the \`KDB\` table engine and the \`kdb\` table function](https://news.ycombinator.com/item?id=50924795)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `track` · HN 35 pts · 发布 12-16 19:34 UTC
- **概述**：ClickHouse® 是一个开源的面向列的数据库管理系统，可以实时生成分析数据报告。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日

#### 13. [Further theorems beyond the 41 dropped by Alpöge–Anon–Claude](https://news.ycombinator.com/item?id=50924467)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 121 pts · 发布 12-16 19:15 UTC
- **概述**：Alpöge-Anonymous-Claude Lean 证明的验证。
- **核心与特点**：
  - Andrew Sutherland（麻省理工学院），使用 Claude Code 进行检查。
  - 页面最后更新时间为 2026 年 12 月 16 日 15:38 UTC。
  - 所有检查均已完成。

#### 14. [v8.4.243 - Ultralytics Plots replaces Matplotlib in 8.4.243 (#27780)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.243)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 53 · 发布 12-16 18:59 UTC
- **概述**：Ultralytics 8.4.243 用内置的 Ultralytics Plots 取代了 Matplotlib，默认启用训练和验证图表，同时减少依赖性并刷新图表…。
- **核心与特点**：
  - 主要变化 新的图表渲染器：Ultralytics Plots 使用已包含的依赖项处理训练、验证、调整和分析图表…
  - 它生成 SVG 图表，并可以创建用于集成的光栅预览。
  - 更新的可视化效果：图表使用一致的平台风格，具有更清晰的布局和改进的对指标曲线的支持，混乱……
- **工程评估**：附带开源代码仓。

#### 15. [Performant Profiling: Mapping CUDA Graph Kernels to Fully Qualified PyTorch Layer Names](https://pytorch.org/blog/performant-profiling-mapping-cuda-graph-kernels-to-fully-qualified-pytorch-layer-names)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 机器学习与科学智能 / 软件工程、桌面端与基础设施` · `watch` · 频道匹配 100 · 发布 12-16 18:50 UTC
- **概述**：如果您在 SGLang、TensorRT-LLM 或 vLLM 中调整性能，您可能会看到一个充满内核的分析器跟踪，但没有提示每个内核来自哪个 PyTorch 层。
- **核心与特点**：
  - 这使得将性能热点与其定义联系起来成为一个具有挑战性的问题。
  - 这篇文章介绍了一个新的 PyTorch 编译器功能，该功能将每个内核映射回其 PyTorch 层的完全限定名称 (FQN)，即使…
  - 完整的描述位于 PyTorch Issue #186026 中，并且实现已与 PR #187061 合并。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 188,769 · +2326.7/天 (实测16h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 2. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 108,530 · +1622.5/天 (实测16h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 3. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 29,923 · +1467.9/天 (实测16h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 使用units(&quot;mm&quot;)（或sculta eval --unit mm；默认米）声明您的模型单位，.3mf/.step 携带它，.glb 缩放为米。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 4. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `deep_eval` · ★ 22,977 · +1441.9/天 (实测16h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 手动添加：单击客户端配置卡片中的复制配置，合并到 AI 客户端的 MCP 配置文件中。
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。

#### 5. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 349,556 · +1212.3/天 (实测16h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 6. [morluto/rea](https://github.com/morluto/rea)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 501,785 · +1163.3/天 (实测16h)
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 7. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 102,948 · +1126.6/天 (实测16h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售 Token。它会驱动您已登录的代理。

#### 8. [openai/plugins](https://github.com/openai/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 10,068 · +1028.6/天 (实测16h)
- **概述**：该开源仓库包含 Codex 插件示例的精选集合。
- **核心与特点**：
  - 用于 Expo 和 React Native 应用程序、SDK 升级、EAS 工作流程和 Codex Run 操作的插件/expo
  - plugins/netlify、plugins/remotion 和 plugins/google-slides 用于其他公共技能和 MCP 支持的插件包
  - 用于 use_figma、Code to Canvas、Code Connect 和设计系统规则的插件/figma

#### 9. [rokartur/rscode](https://github.com/rokartur/rscode)
- **标签 / 分级 / 依据**：`全网趋势` · `horizon` · ★ 11,797 · +958.2/天 (实测16h)
- **概述**：Visual Studio Code，用 Rust 重建。
- **核心与特点**：
  - 扩展 API：扩展程序对编辑器进行的调用 · 57 个已验证，2 个有空白，31 个遗漏
  - 内置扩展：语言、主题、Git、Markdown、npm · 89 个已验证，1 个有间隙，6 个未验证
  - 工作台功能：调试、Git、终端、搜索、设置、扩展视图 · 65 个已验证，8 个有间隙，34 个遗漏

#### 10. [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 2,597 · +748.5/天 (实测16h)
- **概述**：快速、原生的 Microsoft Teams 聊天客户端。
- **核心与特点**：
  - 本地 MCP 服务器，默认关闭（设置 &gt; MCP）
  - 安装：首次启动时，应用程序会自动将其安装到 ~/.local/share/rusty-teams/teams 并添加一个菜单条目。
  - 1:1 和群组通话、来电提示、活动中的未接来电

#### 11. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 214,695 · +747.0/天 (实测16h)
- **概述**：让你的 AI Agent 像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - Ponytail 5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

#### 12. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 21,196 · +658.2/天 (实测16h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开源权重模型
  - 免费、私有、开源：无 Token 成本，没有任何东西离开您的机器，Apache 2.0

#### 13. [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 121,394 · +636.8/天 (实测16h)
- **概述**：让您的 AI Agent 有一双能够看到整个互联网的眼睛。
- **核心与特点**：
  - 阅读和搜索 Twitter、Reddit、YouTube、GitHub、Bilibili、小红书 — 一个 CLI，零 API 费用。
  - 让 AI Agent 够得着它自己上不去的互联网
  - 干净的结构化数据：雪球行情、V2EX 帖子和回复、GitHub 仓库和 issue，拿到的是整理好的内容。

#### 14. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 64,885 · +627.6/天 (实测16h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 15. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 339,203 · +604.6/天 (实测16h)
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `deep_eval` · ★ 51,561 · HN +35 pts · 共振×2 · 热度 88.0
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日
- **工程评估**：跨 2 个平台讨论。

#### 2. [ollama/ollama](https://github.com/ollama/ollama)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `deep_eval` · ★ 190,401 · rss +0 pts · 共振×2 · 热度 83.6
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 3. [Own Your Phone Initiative](https://news.ycombinator.com/item?id=50925154)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 565 pts · Lobsters +33 pts · 共振×2 · 热度 83.1
- **概述**：银行、公共服务和身份应用程序不包括非工厂系统，限制了我们如何使用我们的手机。
- **核心与特点**：
  - 在所有硬件上使用自定义密钥无条件引导加载程序解锁和重新锁定，无需制造商许可或保修损失。
- **工程评估**：跨 2 个平台讨论。

#### 4. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `deep_eval` · ★ 139,443 · rss +0 pts · 共振×2 · 热度 81.8
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - llama.cpp 项目构建在 ggml 库之上。
- **工程评估**：跨 2 个平台讨论。

#### 5. [vllm-project/vllm](https://github.com/vllm-project/vllm)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `deep_eval` · ★ 98,963 · rss +0 pts · 共振×2 · 热度 79.8
- **概述**：适用于大语言模型(LLM)的高吞吐量和内存高效推理和服务引擎。
- **核心与特点**：
  - 简单、快速、廉价的 LLM 为每个人提供服务
  - 支持 NVIDIA GPU、AMD GPU、Intel GPU 和 x86/ARM/PowerPC CPU。
  - 使用各种解码算法提供高吞吐量服务，包括*并行采样*、*波束搜索*等
- **工程评估**：跨 2 个平台讨论。

#### 6. [morluto/rea](https://github.com/morluto/rea)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 501,785 · 热度 76.0
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 7. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 10163 likes · 聚合衍生×14 · 热度 76.0
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 14 个同源量化变体。

#### 8. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 3253 likes · 聚合衍生×4 · 热度 76.0
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 9. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 221 upvotes · 热度 76.0
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

#### 10. [Go Contributions in the LLM Era](https://lobste.rs/s/3dxee8)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · Lobsters 139 pts · 热度 76.0
- **概述**：LLM 对 Go 做出贡献的期望和政策。
- **核心与特点**：
  - 2026 年初的某个时候，公开的生成式人工智能系统生成工作代码的能力变得更加强大。
  - 今年以来，这些系统不断得到显着改进。
  - 如今，具有推理功能和复杂 Agent 工具的大型语言模型 (LLM) 可以在…

#### 11. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ★ 396,327 · 热度 76.0
- **概述**：OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack、Teams、Telegram、WhatsApp 和 20…。
- **核心与特点**：
  - 任何平台·龙虾之路
  - 网关是会话、工具、事件和通道连接的本地控制平面。
  - 配套应用程序和节点在支持的平台上添加语音、画布、相机、屏幕和设备本地操作。

#### 12. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 349,556 · 热度 75.2
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 13. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 339,203 · 热度 75.0
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 14. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 323,946 · 热度 74.8
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 15. [Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · ♥ 1649 likes · 聚合衍生×1 · 热度 74.1
- **概述**：Nanbeige4.3-3B是一个基于Nanbeige4.2-3B构建的紧凑型 Agent 模型，具有仅具有3B非嵌入参数的Looped Transformer架构。
- **核心与特点**：
  - 强大的跨评测框架(Harness)泛化能力：在所有评估的评测基准框架(Harness)组合中排名第一（涵盖 CodeBuddy Code、DeepSeek…
  - 快速、强大的非思考模式：禁用思考（enable_thinking=False）以实现低延迟交互，仍然优于……
  - 3B 跨规模性能：在所有 41 个基准测试中，性能优于每个 ≤4B 基准，涵盖编码、工具使用、专业办公室工作……
- **工程评估**：已聚合 1 个同源量化变体。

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
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ▲ 63 upvotes · E1_research_paper
- **概述**：JiT-World 通过 2D 盒子连接编程 Agent 和流视频模型，以实现按需、持久和不断发展的交互式世界，而无需昂贵的 3D 注释。
- **核心与特点**：特点：标签 agentic world model, coding agents, streaming video model, video priors，关联代码仓 tencentarc/jit-world。
- **工程评估**：附带开源代码仓。

#### 3. [Edge-Expert VLA: Efficient Multi-View Integration for Vision-Language-Action Models](https://arxiv.org/abs/2612.15996)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI` · `horizon` · ▲ 16 upvotes · E1_research_paper
- **概述**：EE-VLA 将轻量级视觉专家分配给额外的摄像机视图，生成用于动作生成的紧凑令牌并减少计算，同时匹配或提高机器人操作性能。
- **核心与特点**：特点：标签 Vision-Language-Action (VLA) models, multi-view processing, visual encoding, visual tokens。

#### 4. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ♥ 561 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 LLM 规划师的操纵器，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 5. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 221 upvotes · E1_research_paper
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

#### 6. [Camera is All You Need: Teaching VLA Contact-rich Manipulation without Force Sensors](https://arxiv.org/abs/2612.24864)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `horizon` · 频道匹配 98 · E1_research_paper
- **概述**：视觉-语言-动作模型（VLA）在视觉引导操作方面已经变得非常有能力，但它们仍然难以处理诸如插入和按压等接触丰富的任务，这取决于机器人的努力程度……。
- **核心与特点**：
  - 通常的补救措施是添加力/扭矩传感器或触觉皮肤并将其读数提供给策略，从而增加成本和硬件。
  - 我们认为，示威游行中已经有这支部队了。
  - ExTra 不需要力传感器，不需要演示，也不需要对 VLA 架构进行任何更改。

#### 7. [HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling](https://arxiv.org/abs/2612.24933)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 工业制造、产线互联与物理 AI` · `horizon` · 频道匹配 60 · E1_research_paper · 🏭 制造 `45`
- **概述**：建造多面手机器人需要学习机器人演示之外的不同世界经验。
- **核心与特点**：
  - 我们引入HWM-0（地平线世界模型），这是一个集成了具体理解、世界预测和行动预测的统一世界模型。
  - 通过联合建模任务语义、视觉动力学和共享任务空间动作，HWM-0 从人类、机器人和……的超过 100,000 小时的学习中学习。
  - 单个检查点即可在五个机器人基准测试中实现具有竞争力的性能，而无需特定于基准测试的后期培训。

#### 8. [AV-DuplexBench: Benchmarking Interaction Dynamics in Full-Duplex Audio-Visual Dialogue](https://arxiv.org/abs/2612.11004)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `horizon` · ▲ 41 upvotes · E1_research_paper
- **概述**：AV-DuplexBench 提供了一个统一的全双工视听基准，评估助理是否应该改变或保留跨说话/静音状态和音频/视觉提示的行为，同时揭示当前的差距…。
- **核心与特点**：特点：标签 full-duplex audio-visual interaction, audio-visual interaction systems, real-time audio-visual interaction systems, continuous visual streams，关联代码仓 seerray-lab/av-duplexbench。
- **工程评估**：附带开源代码仓。

#### 9. [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 7,683 · E2_early_breakout
- **概述**：给 Fast Anything 感觉慢的命令。
- **核心与特点**：
  - CLI、MCP 服务器和编程 Agent 插件。
  - 代理指南涵盖了 15 个 MCP 工具和四项技能。
  - 使用 Set 替换重复搜索可将数字枚举工作负载的运行时间缩短 41.4%。

#### 10. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 29,923 · E2_early_breakout
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 使用units(&quot;mm&quot;)（或sculta eval --unit mm；默认米）声明您的模型单位，.3mf/.step 携带它，.glb 缩放为米。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 11. [google/anneal](https://github.com/google/anneal)
- **标签 / 分级 / 依据**：`机器学习与科学智能` · `horizon` · ★ 4,673 · E2_early_breakout
- **概述**：Lean 4 中 Rust 程序的形式化验证。
- **核心与特点**：
  - Anneal 是 Rust 的形式验证者。
  - 现有语义权威中的基础语义：而不是判断
  - 程序类型检查，则内存安全。\[^1\] 不安全则不然

#### 12. [clipy-recorder/clipy](https://github.com/clipy-recorder/clipy)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,993 · E2_early_breakout
- **概述**：开源、人工智能原生屏幕录像机。
- **核心与特点**：
  - 录制您的屏幕并讲话； Claude Code、Codex 和 Cursor 等 AI Agent 可以获取文字记录、关键时刻和屏幕截图。
  - 当您停止时·观众无需账户即可观看
  - 随处记录。 macOS、Windows、Linux

#### 13. [InnovatorVL-v2: A Multimodal Large Language Model for Scientific Discovery and Industry](https://arxiv.org/abs/2612.21257)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `horizon` · ▲ 36 upvotes · E1_research_paper
- **概述**：我们推出 InnovatorVL-v2，这是一种基于 Qwen3.5-9B-Base 构建的密集 9B 参数多模态模型，通过以系统管理公共信息为中心的培训管道，加强一般和科学理解。
- **核心与特点**：
  - 训练管道结合了数据选择、指令合成、混合优化和令牌级信用分配。
  - 然后，基于排名的混合优化采用 MergeMix 的模型合并代理来使用基准内选择保留数据的比例…
  - 在 22 个基准测试中，InnovatorVL-v2 在一般、科学和空间理解方面的平均得分为 80.18、59.71 和 61.56……
- **工程评估**：附带开源代码仓。

#### 14. [Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video](https://arxiv.org/abs/2612.24835)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `horizon` · ▲ 12 upvotes · E1_research_paper
- **概述**：从人类以自我为中心的视频中扩展灵巧的机器人操作需要将原始 RGB 记录转换为帧对齐的监督：双手和头部摄像头的公制 3D 姿势，与每只手的动作配对……。
- **核心与特点**：
  - 我们推出 Anneal，一个统一的以自我为中心的视频注释器，通过对单个冻结的 Cosmos 3 进行参数有效的适应而构建……
  - 一次处理一个视频剪辑，通过确定性的方法，在一个 GPU 上将 15.2B 主干分摊为每 16 秒剪辑 6.7 秒…
  - 生成塔通过相机本征调节来回归连续 3D 手部骨骼和公制相机运动；的理解…

#### 15. [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,471 · E2_early_breakout
- **概述**：基于 vLLM 构建的性能设计生产 LLM 推理引擎和适用于 AWS Trainium 的 NKI 内核堆栈。
- **核心与特点**：
  - 基准套件和标准 — 可重复的 1 小时 AgentX C1–C32 P90 方法和历史运行。
  - Trainium 设置指南 — AWS Neuron SDK 先决条件、DLAMI 环境和实例配置。
  - Amazon Ergo 服务指南 — 分词器设置、权重分片缓存、并行性标志和准确性结果。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 219 条 · 精选 Top 5）

#### 1. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `83.6` · 分级 `deep_eval` · +98.0/天 (实测16h)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 2. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `81.8` · 分级 `deep_eval` · +133.2/天 (实测16h)
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - llama.cpp 项目构建在 ggml 库之上。
- **工程评估**：跨 2 个平台讨论。

#### 3. [vllm-project/vllm](https://github.com/vllm-project/vllm)
- **信号指标**：热度 `79.8` · 分级 `deep_eval` · +57.0/天 (实测168h)
- **概述**：适用于大语言模型(LLM)的高吞吐量和内存高效推理和服务引擎。
- **核心与特点**：
  - 简单、快速、廉价的 LLM 为每个人提供服务
  - 支持 NVIDIA GPU、AMD GPU、Intel GPU 和 x86/ARM/PowerPC CPU。
  - 使用各种解码算法提供高吞吐量服务，包括*并行采样*、*波束搜索*等
- **工程评估**：跨 2 个平台讨论。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +405.6/天 (实测16h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +231.1/天 (实测16h)
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 14 个同源量化变体。

#### 🤖 AI Agent 与 AI 编程工程（匹配 193 条 · 精选 Top 5）

#### 1. [morluto/rea](https://github.com/morluto/rea)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +1163.3/天 (实测16h)
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 2. [openclaw/openclaw](https://github.com/openclaw/openclaw)
- **信号指标**：热度 `76.0` · 分级 `track` · +67.4/天 (实测16h)
- **概述**：OpenClaw 是一款开源 AI 助手，可以在您自己的计算机上运行，并在您已使用的渠道中与您见面：Discord、iMessage、Slack、Teams、Telegram、WhatsApp 和 20…。
- **核心与特点**：
  - 任何平台·龙虾之路
  - 网关是会话、工具、事件和通道连接的本地控制平面。
  - 配套应用程序和节点在支持的平台上添加语音、画布、相机、屏幕和设备本地操作。

#### 3. [mattpocock/skills](https://github.com/mattpocock/skills)
- **信号指标**：热度 `75.2` · 分级 `deep_eval` · +1212.3/天 (实测16h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 4. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `75.0` · 分级 `deep_eval` · +604.6/天 (实测16h)
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 5. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `74.9` · 分级 `track` · +47.5/天 (实测16h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 👁️ 视觉、多模态与语音（匹配 106 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +405.6/天 (实测16h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 2. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +231.1/天 (实测16h)
- **概述**：这些工件与 Hugging Face Transformers、vLLM、SGLang、TokenSpeed 等兼容。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 14 个同源量化变体。

#### 3. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +182.2/天 (实测16h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 4. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +173.0/天 (实测16h)
- **概述**：开源权重模型，用于图生视频生成。
- **核心与特点**：
  - 运行框架 / SDK：diffusion-single-file
  - 关键能力标签：diffusion single file, image to video, text to video, video to video

#### 5. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +101.0/天 (实测16h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 61 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +87.3/天 (实测16h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 2. [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- **信号指标**：热度 `68.4` · 分级 `track` · +50.5/天 (实测16h)
- **概述**：在 PyTorch 中从头开始一步步实现类似 ChatGPT 的 LLM。
- **核心与特点**：
  - 该开源仓库包含用于开发、预训练和微调类似 GPT 的 LLM 的代码，并且是本书的官方代码开源仓库…
  - 在 50k IMDb 电影评论数据集上微调不同模型
  - 使用 Llama 3.1 70B 和 Ollama 生成偏好数据集

#### 3. [prometheus/prometheus](https://github.com/prometheus/prometheus)
- **信号指标**：热度 `65.6` · 分级 `track` · +12.2/天 (实测16h)
- **概述**：Prometheus监控系统和时间序列数据库。
- **核心与特点**：
  - 访问 prometheus.io 获取完整文档
  - 多种图形和仪表板支持模式
  - 支持分层和水平联合

#### 4. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `63.3` · 分级 `track` · +35.2/天 (实测16h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数变压器，它在 50,000 个开源权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。

#### 5. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `62.9` · 分级 `track` · +49.0/天 (实测16h)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 102 条 · 精选 Top 5）

#### 1. [ollama/ollama](https://github.com/ollama/ollama)
- **信号指标**：热度 `83.6` · 分级 `deep_eval` · +98.0/天 (实测16h)
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 2. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `81.8` · 分级 `deep_eval` · +133.2/天 (实测16h)
- **概述**：C/C++ 中的 LLM 推理。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - llama.cpp 项目构建在 ggml 库之上。
- **工程评估**：跨 2 个平台讨论。

#### 3. [vllm-project/vllm](https://github.com/vllm-project/vllm)
- **信号指标**：热度 `79.8` · 分级 `deep_eval` · +57.0/天 (实测168h)
- **概述**：适用于大语言模型(LLM)的高吞吐量和内存高效推理和服务引擎。
- **核心与特点**：
  - 简单、快速、廉价的 LLM 为每个人提供服务
  - 支持 NVIDIA GPU、AMD GPU、Intel GPU 和 x86/ARM/PowerPC CPU。
  - 使用各种解码算法提供高吞吐量服务，包括*并行采样*、*波束搜索*等
- **工程评估**：跨 2 个平台讨论。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +405.6/天 (实测16h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +182.2/天 (实测16h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 🗄️ 数据工程、数据库与知识检索（匹配 39 条 · 精选 Top 5）

#### 1. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `88.0` · 分级 `deep_eval` · +19.9/天 (实测16h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - ClickHouse Meetup - 西雅图：生产中的实时分析 - 2026 年 11 月 19 日
  - Slack 和 Telegram 允许与 ClickHouse 用户实时聊天。
  - ClickStack 基础知识的可观察性（KubeCon 培训）——2026 年 11 月 9 日
- **工程评估**：跨 2 个平台讨论。

#### 2. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `70.7` · 分级 `deep_eval` · +417.9/天 (实测16h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 3. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `66.9` · 分级 `track` · +23.0/天 (实测16h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 的页面渲染来查找表格
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。

#### 4. [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **信号指标**：热度 `63.0` · 分级 `track` · +23.6/天 (实测112h)
- **概述**：DuckDB是一个高性能分析数据库系统。
- **核心与特点**：
  - DuckDB 直接从本地磁盘或远程读取和写入各种文件格式，包括 CSV、Parquet、JSON 和 Excel…
  - 要测试性能，您可以运行 BUILD_BENCHMARK=1 BUILD_TPCH=1 make ，然后通过以下方式从根目录执行多个标准基准测试
  - 基准测试的详细信息请参阅我们的基准测试指南。

#### 5. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.7` · 分级 `deep_eval` · +476.0/天 (实测16h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 163 条 · 精选 Top 5）

#### 1. [morluto/rea](https://github.com/morluto/rea)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +1163.3/天 (实测16h)
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 2. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `74.8` · 分级 `deep_eval` · +419.4/天 (实测16h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 3. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `deep_eval` · +264.8/天 (实测16h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

#### 4. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **信号指标**：热度 `72.3` · 分级 `deep_eval` · +747.0/天 (实测16h)
- **概述**：让你的 AI Agent 像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - Ponytail 5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

#### 5. [n8n-io/n8n](https://github.com/n8n-io/n8n)
- **信号指标**：热度 `72.3` · 分级 `deep_eval` · +120.9/天 (实测16h)
- **概述**：具有原生 AI 功能的公平代码工作流程自动化平台。
- **核心与特点**：
  - 将可视化构建与自定义代码、自托管或云、400 多个集成相结合。
  - 用于构建和部署 AI Agent 和工作流程的公平代码平台。
  - 利用现有的：1500 多个集成和 9,000 多个工作流程模板将 AI 与您的现有系统连接起来

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 28 条 · 精选 Top 5）

#### 1. [Hierarchical Policy Learning for Dexterous Manipulation: Status and Future](https://arxiv.org/abs/2612.24999)
- **信号指标**：制造相关 `45` · 热度 `54.9` · 分级 `deep_eval` · +3.1/天 (实测16h)
- **概述**：多指灵巧手以人手为模型，可以直接复用为人手设计的工具和操纵策略，因此被认为是通用目的的关键末端执行器。
- **核心与特点**：
  - 近年来，基于模拟的强化学习、演示学习以及视觉-语言-动作等基础模型……
  - 这项调查将灵巧操纵系统分为用于任务决策的 System~2、用于运动生成的 System~1 和用于…的 System~0。
  - 我们回顾每一层的代表性方法以及连接相邻层的接口，然后检查任务注释、运动……
- **工程评估**：跨 2 个平台讨论。

#### 2. [Edge-Expert VLA: Efficient Multi-View Integration for Vision-Language-Action Models](https://arxiv.org/abs/2612.15996)
- **信号指标**：制造相关 `24` · 热度 `44.9` · 分级 `horizon` · +7.7/天 (实测16h)
- **概述**：EE-VLA 将轻量级视觉专家分配给额外的摄像机视图，生成用于动作生成的紧凑令牌并减少计算，同时匹配或提高机器人操作性能。
- **核心与特点**：特点：标签 Vision-Language-Action (VLA) models, multi-view processing, visual encoding, visual tokens。

#### 3. [Anneal: Hand Pose, Camera Trajectory, and Action Language from a Single World Model for Egocentric Video](https://arxiv.org/abs/2612.24835)
- **信号指标**：制造相关 `8` · 热度 `40.6` · 分级 `horizon` · +7.7/天 (实测16h)
- **概述**：从人类以自我为中心的视频中扩展灵巧的机器人操作需要将原始 RGB 记录转换为帧对齐的监督：双手和头部摄像头的公制 3D 姿势，与每只手的动作配对……。
- **核心与特点**：
  - 我们推出 Anneal，一个统一的以自我为中心的视频注释器，通过对单个冻结的 Cosmos 3 进行参数有效的适应而构建……
  - 一次处理一个视频剪辑，通过确定性的方法，在一个 GPU 上将 15.2B 主干分摊为每 16 秒剪辑 6.7 秒…
  - 生成塔通过相机本征调节来回归连续 3D 手部骨骼和公制相机运动；的理解…

#### 4. [Open Robotics joins the Space Grade Linux Foundation](https://discourse.ros.org/t/open-robotics-joins-the-space-grade-linux-foundation/60782)
- **信号指标**：制造相关 `23` · 热度 `35.0` · 分级 `watch` · +3.1/天 (实测16h)
- **概述**：Open Robotics 加入太空级 Linux 基金会。
- **核心与特点**：
  - 涉及方向：ROS Discourse

#### 5. [Independent evaluation opportunity — Spatial policy enforcement in multi-robot systems](https://discourse.ros.org/t/independent-evaluation-opportunity-spatial-policy-enforcement-in-multi-robot-systems/60747)
- **信号指标**：制造相关 `15` · 热度 `32.2` · 分级 `watch` · +4.6/天 (实测16h)
- **概述**：独立评估机会——多机器人系统中的空间策略执行。
- **核心与特点**：
  - 涉及方向：ROS Discourse

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 55 | 12884 | 55 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 3381 | 35 dev.to articles |
| `discourse_forums` | `community` | `ok` | 39 | 2139 | 39 topics across 4 tech forums |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 75 | 12470 | 75 rising repos |
| `github_trending` | `github` | `ok` | 170 | 18958 | 170 repos across 13 pages |
| `hackernews` | `hackernews` | `ok` | 29 | 22491 | 29 HN stories (Firebase fallback) |
| `huggingface_models` | `huggingface` | `ok` | 80 | 945 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 1342 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 29 | 880 | 29 spaces |
| `lobsters` | `lobsters` | `ok` | 19 | 976 | 19 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 283 | 14625 | 283 items across 35 feeds |
| `v2ex_hot` | `v2ex` | `ok` | 17 | 2200 | 17 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
