# TechPulse Radar 技术情报日报 (2026-12-17)

- **Run ID**: `20261217T033805Z`
- **基准时间 (UTC)**: `2026-12-17T03:38:05.607644+00:00`
- **发布状态**: `ok` — 核心源可用 6/7，公开实体 833 条
- **有效公开信号**: 798 条（制造/物理AI ≥30 分: 16 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 389 条 · LLM增强 0 条 · 中文翻译 801 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-17 · 共收录 798 条技术动态（跨源讨论 9 条）**

- 全网热议：Qwen4-35B-A3B（跨 3 平台共 17 条） — 代表：AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- 增长领跑：stablyai/orca（+2700.3/天 (实测19h)） — Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude C…
- 全网焦点：unsloth/Qwen4-35B-A3B-GGUF（聚合衍生×13 · 热度 95.5） — Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- 前沿突破：即时世界：无论你走到哪里，Agent 世界模型都会增长 — JiT-World 通过 2D 盒子连接编程 Agent 和流视频模型，以实现按需、持…
- 最新动态：微信拒绝与 OpenAI Skydive 共存，若观测到就强制退出登录（发布 12-17 03:35 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 16 项，重点关注：Narcissus：任何视频、任何机器人从模拟到真实的代理进化、TARSBOT 如何将具身智能从演示转移到工厂车间、LLM$^{2}$RBTP：经过验证的多机器人行为树规划和运行…。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [微信拒绝与 OpenAI Skydive 共存，若观测到就强制退出登录](https://oschina.net/news/504363)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `track` · 热议 · Skydive · 发布 12-17 03:35 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 2. [Herebase AI原生应用后端BaaS平台上线](https://oschina.net/news/504361)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 75 · 发布 12-17 03:21 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 3. [听说 6.3Astra 破解了马赛克 我赶紧去试了下](https://v2ex.com/t/1265388)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · V2EX 8 回复 · 发布 12-17 03:08 UTC
- **概述**：听说 6.3Astra 破解了马赛克 我赶紧去试了下。
- **核心与特点**：
  - 涉及方向：programmer

#### 4. [ollama/ollama 发布 v0.40.23](https://github.com/ollama/ollama/releases/tag/v0.40.23)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理` · `watch` · 频道匹配 90 · 发布 12-17 01:05 UTC
- **概述**：Nemotron 3.5 Decision 8B NVIDIA 的 nemotron-3.5-decision 现在在 Ollama 本地得到支持。
- **核心与特点**：
  - 这是 NVIDIA 的第一个开放决策模型。
  - 它接受文本并返回您提供的问题的选项、是/否概率和分数。
  - 下载的大小为 7.2 GB。
- **工程评估**：附带开源代码仓。

#### 5. [用 AI 构建这种策略网页网游需要多少 token](https://v2ex.com/t/1265336)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `watch` · V2EX 11 回复 · 发布 12-17 00:58 UTC
- **概述**：这个游戏我最近玩的，摸鱼大杂烩游戏，挂机升级和大地图策略战争还有各种爬塔小游戏，一堆杂烩，我看代码注释和文本内容的风格，这整个游戏都完全是 AI 用 Node.js+sqlite 构建的 我没有用 AI 做过大型应用，想知道做一个像这样的游戏得花多少 token。
- **核心与特点**：
  - 涉及方向：programmer

#### 6. [\[$\] LWN.net Weekly Edition for December 17, 2026](https://lwn.net/Articles/1112856)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 30 · 发布 12-17 00:15 UTC
- **概述**：本周的 LWN.net 周报内容： 本期看点：openSUSE 治理；删除高内存； Python 后期绑定参数； BPF 取消；异构的正确调度…。
- **核心与特点**：
  - 简介：shadow-utils 安全性；家庭助理安全； OpenWrt 安全策略； Xenomai 解释； Fedora 选举；Kdenlive 26.12；引用;…
  - 公告：新闻通讯、会议、安全更新、补丁等。

#### 7. [pydantic/pydantic-ai 发布 v2.82.0 (2026-12-16)](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 75 · 发布 12-16 23:06 UTC
- **概述**：将 DirectionDeltaPart 的权限存储为源，并从中派生权限 添加 ModelProfile.announcement_omits_quoted_content 将“或引用的内容”排除在…之外。
- **核心与特点**：特点：关联代码仓 pydantic/pydantic-ai。
- **工程评估**：附带开源代码仓。

#### 8. [Show HN: I&#x27;m 80 and built a wisdom playground with AI](https://news.ycombinator.com/item?id=50927560)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 155 pts · 发布 12-16 23:02 UTC
- **概述**：解决人生重大问题的游乐场。
- **核心与特点**：
  - 无论有什么问题，都可以在一张桌子上聆听历史上最明智的声音如何回答。

#### 9. [v8.4.244 - Improve Ultralytics Tracker confidence calibration and overlap recovery (#27763)](https://github.com/ultralytics/ultralytics/releases/tag/v8.4.244)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `watch` · 频道匹配 98 · 发布 12-16 21:57 UTC
- **概述**：Ultralytics 8.4.244 改进了对象跟踪，尤其是当目标重叠或检测置信度较弱时，并添加了更清晰的 OCR 指导、AMD FP16 基准测试和更安全的…。
- **核心与特点**：
  - 主要变化更可靠的跟踪：跟踪器现在使用运动、物体大小、检测置信度和场景条件来决定何时…
  - 它优先考虑更强的检测，可以使用较弱的观察来更新现有轨迹，并且可以恢复隐藏在…中的某些同类框。
  - 改进的 YOLO26 跟踪结果：HOTA 和 IDF1 在 110 个测试设置中的 108 个中与 8.4.243 相比都有所改进，在所有 110 个设置中…
- **工程评估**：附带开源代码仓。

#### 10. [astral-sh/uv 发布 0.13.17](https://github.com/astral-sh/uv/releases/tag/0.13.17)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-16 21:39 UTC
- **概述**：允许使用 --tls-ca-store 选择捆绑的 TLS 根、系统 TLS 根或两者都遵循 PEP 832.venv 重定向文件，包括使用 uv venv 创建环境时，无需…。
- **核心与特点**：特点：关联代码仓 astral-sh/uv。
- **工程评估**：附带开源代码仓。

#### 11. [Faster Program Loading on Linux](https://lobste.rs/s/csoobw)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `track` · Lobsters 10 pts · 发布 12-16 21:17 UTC
- **概述**：如果程序依赖于许多或大型共享库，则在 Linux 上加载程序会很慢。
- **核心与特点**：
  - 即使所有文件都在页面缓存中，某些程序也需要 100 毫秒或更长时间才能到达 main。
  - 对于前两个，我们以兼容的方式扩展了 ELF，因此我们的链接器生成的文件仍然加载在未经修改的 Linux 系统上，但没有……
  - 通过我们的原型，包括 FFmpeg、Clang 和 LibreOffice 在内的 12 个程序的加载速度提高了 2.7 倍到 11 倍。

#### 12. [Build agentic customer research workflows with AWS Quick and Listen Labs](https://aws.amazon.com/blogs/machine-learning/build-agentic-customer-research-workflows-with-aws-quick-and-listen-labs)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 45 · 发布 12-16 20:36 UTC
- **概述**：这篇文章是与 Listen Labs 的 Allie Rawson、Jin Baik 和 Erica Won 共同撰写的。
- **核心与特点**：
  - 产品团队有 3 个用于入职的早期消息传递方向和一个发布日期。
  - 在编写最终副本之前，团队希望了解客户关心什么以及为什么。
  - 团队经常在发布后对完成的副本进行 A/B 测试。

#### 13. [Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `deep_eval` · HN +248 pts · 共振×2 · 发布 12-16 20:03 UTC
- **概述**：Google 推出 Gemini Live 1 和 Gemini Live Duplex 1，支持实时、全双工音频和视频对话。
- **核心与特点**：
  - 今天，我们宣布推出 Gemini Live 1 和 Gemini Live Duplex 1。
  - Gemini Live Duplex 1 建立在低延迟视听对话的共享基础上，作为我们的全双工模型首次亮相，可以看到、听到……
  - 杰出研究科学家，代表 Gemini 音频和视觉领域
- **工程评估**：跨 2 个平台讨论。

#### 14. [Further theorems beyond the 41 dropped by Alpöge–Anon–Claude](https://news.ycombinator.com/item?id=50924467)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 137 pts · 发布 12-16 19:15 UTC
- **概述**：Alpöge-Anonymous-Claude Lean 证明的验证。
- **核心与特点**：
  - 该版本的内容和名称是由作者选择的，而不是由作者选择的。
  - 62 个中的另外 2 个是 Artin L 函数的两个定理的条件形式，其假设需要大约 1,500 行…
  - 源定理旁边的链接“探索”在资源管理器中打开它，位于 41 个陈述之一的证明中，其证明文件……

#### 15. [Own Your Phone initiative](https://lobste.rs/s/m1joiz)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 44 pts · 发布 12-16 19:08 UTC
- **概述**：银行、公共服务和身份应用程序不包括非工厂系统，限制了我们如何使用我们的手机。
- **核心与特点**：
  - 在所有硬件上使用自定义密钥无条件引导加载程序解锁和重新锁定，无需制造商许可或保修损失。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 189,422 · +2700.3/天 (实测19h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 2. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 108,795 · +1646.5/天 (实测19h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 3. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `deep_eval` · ★ 23,232 · +1487.5/天 (实测19h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 手动添加：单击客户端配置卡片中的复制配置，合并到 AI 客户端的 MCP 配置文件中。
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。

#### 4. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 349,794 · +1279.9/天 (实测19h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 5. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 103,101 · +1104.7/天 (实测19h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售Token。它会驱动您已登录的代理。

#### 6. [openai/plugins](https://github.com/openai/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 10,268 · +1083.6/天 (实测19h)
- **概述**：该开源仓库包含 Codex 插件示例的精选集合。
- **核心与特点**：
  - 用于 Expo 和 React Native 应用程序、SDK 升级、EAS 工作流程和 Codex Run 操作的插件/expo
  - plugins/netlify、plugins/remotion 和 plugins/google-slides 用于其他公共技能和 MCP 支持的插件包
  - 用于 use_figma、Code to Canvas、Code Connect 和设计系统规则的插件/figma

#### 7. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 214,831 · +775.4/天 (实测19h)
- **概述**：让你的 AI Agent 像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - Ponytail 5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

#### 8. [danieldaeschle/rusty-teams](https://github.com/danieldaeschle/rusty-teams)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 2,674 · +703.3/天 (实测19h)
- **概述**：快速、原生的 Microsoft Teams 聊天客户端。
- **核心与特点**：
  - 本地 MCP 服务器，默认关闭（设置 &gt; MCP）
  - 在 macOS 上，Firefox Dock 图标可以激活 Headless Teams 会话，而无需打开窗口。
  - 安装：首次启动时，应用程序会自动将其安装到 ~/.local/share/rusty-teams/teams 并添加一个菜单条目。

#### 9. [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 21,301 · +664.8/天 (实测19h)
- **概述**：开源推理引擎，可将模型分布在 GPU、RAM 和 SSD 上，以便它们可以在日常 Mac 和 PC 上运行。
- **核心与特点**：
  - 适用于 Apple Silicon、NVIDIA、AMD、Intel 或仅 CPU。
  - 在您已有的硬件上运行强大的开源权重模型
  - 免费、私有、开源：无 Token 成本，没有任何东西离开您的机器，Apache 2.0

#### 10. [Niko1221/Strata](https://github.com/Niko1221/Strata)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 64,983 · +631.3/天 (实测19h)
- **概述**：任何消费类硬件上的大型人工智能模型。
- **核心与特点**：
  - 适用于 Windows / Linux / Mac 的一键安装。
  - Strata 推理引擎支持所有 Intel、AMD、Nvidia 和 Apple 硬件。
  - 在您自己的计算机上运行强大的人工智能。

#### 11. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 339,258 · +559.2/天 (实测19h)
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 12. [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 141,616 · +541.8/天 (实测19h)
- **概述**：流行品牌设计系统的 DESIGN.md 文件分析集合。
- **核心与特点**：
  - 将一个项目放入您的项目中，让编程 Agent 生成匹配的 UI。
  - Ghost - 开源出版。 Bold Inter、白色、板岩色和海军蓝条纹，黑色 6 像素小按钮
  - DeepSeek - 开源权重 LLM 实验室。淡蓝色天空中的玻璃提示框，薄薄的蒙特塞拉特标题

#### 13. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 3310 likes · 聚合衍生×4 · +400.1/天 (实测19h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 14. [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 10197 likes · 聚合衍生×14 · +229.9/天 (实测19h)
- **概述**：自Qwen3.8-Flash-Next发布以来，社区以非凡的创造力拥抱了Qwen4架构。
- **核心与特点**：
  - Work360：我们的内置基准，用于评估模型在工业和专业工作流程中的能力。
  - ChartoGraphy：我们模型的分数是在 min_pixels 设置为 4096×32×32 的情况下获得的。
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
- **工程评估**：已聚合 14 个同源量化变体。

#### 15. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 240 upvotes · +178.9/天 (实测19h)
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 4156 likes · 聚合衍生×13 · 热度 95.5
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 3310 likes · 聚合衍生×4 · 热度 93.5
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [Opensky – Open-source alternative to OpenAI Skydive](https://news.ycombinator.com/item?id=50920909)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 453 pts · 热度 87.7
- **概述**：Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
- **核心与特点**：
  - 失败的请求永远不会将您切换到 API 计费。
  - 借助兼容 OpenAI 的 API，您无需 Whisper 即可打字。
  - 对于语音，即使您的模型接受音频，Opensky 也会使用本地 Whisper 来转录语音。

#### 4. [New DeepSeek Flash beats Sonnet 5.5 and GPT-6 Astra on our coding benchmark](https://news.ycombinator.com/item?id=50922254)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 214 pts · 热度 86.3
- **概述**：DeepSeek V4.1 Flash 1214 在我们的编码基准测试中解决了 129 个真实 Go 后端任务中的 113 个（87.6%），在 36 个模型中排名第 4，总成本为 14.86 美元。
- **核心与特点**：
  - 在每个解决任务的成本大致相同的情况下，这比 1017 多了 15 个点。
  - 这使得它在 36 款车型中与 Claude Sonnet 5.5 和 GPT-6 Astra 并列第四。
  - 整个运行成本为 14.86 美元，或每个解决任务 0.13 美元。

#### 5. [Dynamic Weird Machine Programming](https://openai.com/index/dynamic-weird-machine-programming)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · HN +101 pts · 共振×2 · 热度 84.8
- **概述**：OpenAI 使用 GPT-6 Cyber 和动态Weird Machine 编程来评估 NGINX HTTP/2 漏洞。
- **核心与特点**：
  - 有些缺陷可能比以前想象的更容易被利用。
  - 使用推理模型驱动实时堆损坏漏洞利用。
  - 作者：Dave Aitel，OpenAI 技术人员
- **工程评估**：跨 2 个平台讨论。

#### 6. [LadybirdBrowser/ladybird](https://github.com/LadybirdBrowser/ladybird)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · ★ 71,991 · HN +110 pts · 共振×2 · 热度 82.0
- **概述**：Ladybird 是一款真正独立的网络浏览器，使用基于网络标准的新颖引擎。
- **核心与特点**：
  - Ladybird 采用多进程架构，有一个主 UI 进程
  - 目前很多核心库支持组件都是继承自SerenityOS
  - LibUnicode：Unicode 和区域设置支持
- **工程评估**：跨 2 个平台讨论。

#### 7. [Go Contributions in the LLM Era](https://lobste.rs/s/3dxee8)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · Lobsters 141 pts · 热度 82.0
- **概述**：LLM 对 Go 做出贡献的期望和政策。
- **核心与特点**：
  - 2026 年初的某个时候，公开的生成式人工智能系统生成工作代码的能力变得更加强大。
  - 今年以来，这些系统不断得到显着改进。
  - 如今，具有推理功能和复杂 Agent 工具的大型语言模型 (LLM) 可以在…

#### 8. [Pushing the frontier of natural conversations with Gemini Live 1 and Gemini Live Duplex 1](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `deep_eval` · HN +248 pts · 共振×2 · 热度 80.7
- **概述**：Google 推出 Gemini Live 1 和 Gemini Live Duplex 1，支持实时、全双工音频和视频对话。
- **核心与特点**：
  - 今天，我们宣布推出 Gemini Live 1 和 Gemini Live Duplex 1。
  - Gemini Live Duplex 1 建立在低延迟视听对话的共享基础上，作为我们的全双工模型首次亮相，可以看到、听到……
  - 杰出研究科学家，代表 Gemini 音频和视觉领域
- **工程评估**：跨 2 个平台讨论。

#### 9. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `deep_eval` · ★ 84,396 · 热度 80.3
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 10. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 240 upvotes · 热度 80.0
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

#### 11. [nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · ♥ 345 likes · 聚合衍生×1 · 热度 78.0
- **概述**：Qwen4-35B-A3B，未经审查，打磨并修复了模型的细节短板。
- **核心与特点**：
  - Tool-Eval-Bench 从 87.0% 上升到 91.7%，并且在所有三轮运行中 1.4 都超过了 1.3。
  - 在高度努力的情况下，在相似的准确率下，它使用的令牌减少了 13%，因此答案会更快到达。
  - 知识。 MMLU从77.7%上升到81.3%。拒绝率保持在 0.2%，unboundBench 的截止值减少了一半，从 1,200 份中的 32 份减少到 16 份。
- **工程评估**：已聚合 1 个同源量化变体。

#### 12. [ollama/ollama](https://github.com/ollama/ollama)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `deep_eval` · ★ 190,411 · rss +0 pts · 共振×2 · 热度 77.6
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 13. [Decoupling the Unix Dynamic Linker from the C Library](https://news.ycombinator.com/item?id=50919789)
- **标签 / 分级 / 依据**：`全网趋势` · `deep_eval` · HN 219 pts · Lobsters +17 pts · 共振×2 · 热度 77.4
- **概述**：加载器或动态链接器在程序运行之前构建进程的内存映像。
- **核心与特点**：
  - 它的工作包括将共享库映射到内存、解析符号和应用重定位。
  - 在类 Unix 系统上，加载器与 C 库紧密耦合。
  - 其中，加载器拥有加载、链接和线程本地存储，而 libc 拥有其他一切。
- **工程评估**：跨 2 个平台讨论。

#### 14. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 349,794 · 热度 75.2
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 15. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 339,258 · 热度 75.0
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [Just-in-Time Worlds: An Agentic World Model That Grows Where You Go](https://arxiv.org/abs/2612.22951)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · ▲ 70 upvotes · E1_research_paper
- **概述**：JiT-World 通过 2D 盒子连接编程 Agent 和流视频模型，以实现按需、持久和不断发展的交互式世界，而无需昂贵的 3D 注释。
- **核心与特点**：特点：标签 agentic world model, coding agents, streaming video model, video priors，关联代码仓 tencentarc/jit-world。
- **工程评估**：附带开源代码仓。

#### 2. [Edge-Expert VLA: Efficient Multi-View Integration for Vision-Language-Action Models](https://arxiv.org/abs/2612.15996)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI` · `horizon` · ▲ 18 upvotes · E1_research_paper
- **概述**：EE-VLA 将轻量级视觉专家分配给额外的摄像机视图，生成用于动作生成的结构令牌并减少计算，同时匹配或提高机器人操作性能。
- **核心与特点**：特点：标签 Vision-Language-Action (VLA) models, multi-view processing, visual encoding, visual tokens。

#### 3. [Hierarchical Policy Learning for Dexterous Manipulation: Status and Future](https://arxiv.org/abs/2612.24999)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 工业制造、产线互联与物理 AI` · `horizon` · ▲ 16 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：灵巧操纵系统可以分为任务决策层、动作生成层和接触执行层，其中接触执行和接触数据成为未来进展的关键瓶颈。
- **核心与特点**：特点：标签 multi-fingered dexterous hands, embodied manipulation, simulation-based reinforcement learning, learning from demonstration。

#### 4. [Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution](https://arxiv.org/abs/2612.26114)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `horizon` · 频道匹配 83 · E1_research_paper · 🏭 制造 `98`
- **概述**：视觉上令人信服的真实到模拟回放并不能保证控制器能够在物理硬件上生存。
- **核心与特点**：
  - 对于实体代理来说，数字孪生在为模拟到真实提供真实到模拟服务时会带来回报——让代理在真实的硬件下进行练习……
  - 我们推出了 Narcissus，这是一个用于任何视频、任何机器人从真实到模拟的开源框架，专为从模拟到真实的代理进化而构建。
  - 在各种桌面机器人、双手机器人、移动机器人和人形机器人中，Narcissus 构建了忠实的双胞胎，盲人视觉语言法官对真实的……
- **工程评估**：制造 / 物理 AI 相关（98 分）。

#### 5. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ♥ 574 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 6. [Knowing When to Stop: Risk-Controlled Internal Stopping for Vision-Language-Action Policies](https://arxiv.org/abs/2612.19947)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `horizon` · ▲ 4 upvotes · E1_research_paper
- **概述**：机器人策略可以解决一项任务，然后撤消自己的工作。
- **核心与特点**：
  - 在 Meta-World MT50 上，SmolVLA 在 52.6% 的剧集中达到了目标，但在标准范围内仅保持了 26.8%。
  - 持续少于 10 个连续步骤的成功仅占这些回归的 1-6%。
  - 我们通过学习然后测试以 5% 的风险预算来校准停止规则。

#### 7. [360°-JEPA: Latent Prediction Is All You Need](https://arxiv.org/abs/2612.22573)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 240 upvotes · E1_research_paper
- **概述**：一个简单的潜在预测目标使冻结的预训练视觉编码器适应 360° 全景，在不改变推理成本的情况下提高几何和语义性能。
- **核心与特点**：特点：标签 visual encoders, latent prediction, 360° panoramic geometry, equirectangular grid。

#### 8. [Rethinking High-Fidelity View Synthesis: Simple Homography Augmentation for Viewpoint-Robust VLAs](https://arxiv.org/abs/2612.25825)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 视觉、多模态与语音 / 基础大模型与推理` · `horizon` · 频道匹配 75 · E1_research_paper
- **概述**：视觉-语言-动作 (VLA) 模型在各种语言条件操作任务中表现出色，但对相机视点变化仍然敏感。
- **核心与特点**：
  - 最近的 3D 感知增强方法通过学习视图合成或……从新颖的视角生成观察结果来解决这一挑战。
  - 然而，生成这些视图的计算成本很高，并且需要额外的预训练模型。
  - 对于结合了第三人称和手腕相机观察的 VLA，SHARP 在…期间将随机采样的单应性应用于第三人称图像。

#### 9. [Web-VLA: Pretraining Generalist Vision-Language-Action Models on In-the-Wild Internet Videos](https://arxiv.org/abs/2612.25745)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 基础大模型与推理` · `horizon` · 频道匹配 75 · E1_research_paper
- **概述**：通才视觉-语言-动作（VLA）模型仍然受到操纵数据规模和多样性的瓶颈：远程操作、手持界面和精心策划的以自我为中心的记录等机器人对齐的来源可以轻松……。
- **核心与特点**：
  - 我们提出 Web-VLA 来系统地研究第三人称丰富的野外互联网视频是否提供有效的、互补的……
  - 我们构建了一个自动化管理流程，集成了从粗到精的操作剪辑提取、3D 手部运动估计、质量过滤……
  - 在统一的状态-动作空间内，Web-VLA 遵循三阶段训练范例：在 85K 小时互联网语料库上进行动作预训练……

#### 10. [Residual Ordered Action Tokenization](https://arxiv.org/abs/2612.00919)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 端侧大模型与本地推理` · `horizon` · ▲ 0 upvotes · E1_research_paper
- **概述**：残差有序动作标记化通过添加残差细化和交错对建模来改善机器人动作重建和任务成功，同时保留灵活的随时自回归解码，而无需……。
- **核心与特点**：特点：标签 action tokenization, autoregressive policies, vision-language-action (VLA) models, continuous control，关联代码仓 intcomp/roat。
- **工程评估**：附带开源代码仓。

#### 11. [Poisson-Kernel Attention Initialization for Sparse MoE Pretraining](https://arxiv.org/abs/2612.12933)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 软件工程、桌面端与基础设施` · `horizon` · ▲ 9 upvotes · E1_research_paper
- **概述**：稀疏专家混合 (MoE) 架构极大地提高了语言模型的扩展性，但随着专家稀疏性的增长，浅层中的路由专家被发现会在预训练中提前停止更新和收缩……。
- **核心与特点**：
  - 给定标准旋转注意力，我们的方法通过 RoPE 的频率层次结构将旋转查询键偏差初始化为本地到全局的回溯……
  - 在每个 Token激活 512 个路由专家中的 8 个的 5B 参数 MoE 上，我们的初始化达到了标准的 20k 步验证损失……
  - 它还激活了所有层的注意力，并使浅层专家在不改变模型架构或训练的情况下积极学习……
- **工程评估**：附带开源代码仓。

#### 12. [Unlimited SVG Works: Trace On - Projection of Visual Worlds into SVG-Anything](https://arxiv.org/abs/2612.24780)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 机器学习与科学智能` · `horizon` · ▲ 8 upvotes · E1_research_paper
- **概述**：Unlimited SVG 是一个具有 0.5B 激活参数的 3B Mixture-of-Experts 模型，可通过细粒度的视觉感知、显式视觉逻辑和…将复杂的视觉场景转换为结构化的 SVG 表示。
- **核心与特点**：特点：标签 Mixture-of-Experts (MoE), active parameters, fine-grained visual perception, explicit visual logic，关联代码仓 baidu/unlimited-svg。
- **工程评估**：附带开源代码仓。

#### 13. [Zyphra/ZAYA1.5-8B-Diffusion](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `horizon` · ♥ 284 likes · E2_early_breakout
- **概述**：ZAYA1.5-8B-Diffusion 是一种自推测扩散语言模型，共有 8.8B 总数和 1.3B 激活参数。
- **核心与特点**：
  - 接受过 Agent 任务培训 · SWE-bench 上 61.1% 已验证
  - 在 16 个编码中，Agent 与推理评测的平均值为 49.5%，与 Nemotron 3.5 Lightning 持平，大小不到三分之一。
  - vLLM 从第 0 天开始在 NVIDIA Blackwell、H200 和 DGX Spark 以及 AMD Instinct MI355X 上支持它。

#### 14. [PoseSpecGS: Pose-Aligned Multimodal Gaussian Splatting with Spectrum-Response Rendering](https://arxiv.org/abs/2612.22300)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `horizon` · ▲ 3 upvotes · E1_research_paper
- **概述**：PoseSpecGS 对齐相机并根据共享高斯光谱特征和响应算子渲染特定模态图像，从而通过高效的零镜头传输实现准确的多模态新颖视图合成。
- **核心与特点**：特点：标签 multimodal novel-view synthesis, pose-aligned Gaussian splatting, spectrum-response rendering, sensor spectral responses，关联代码仓 zju3dv/posespecgs。
- **工程评估**：附带开源代码仓。

#### 15. [Follow the BEEP: Belief over Entities for Embodied Spatial Perception](https://arxiv.org/abs/2612.14252)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理` · `horizon` · ▲ 1 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：我们引入了 BEEP（对实体空间感知的信念），这是一种空间模型，可以直接从 RGB 视图中将场景状态预测为对其实体的信念。
- **核心与特点**：
  - 给定指定对象、房间或摄像机集的查询，BEEP 估计每个匹配实体的度量 3D 属性分布，例如……
  - 冻结视觉语言模型（VLM）代理使用这种信念作为空间推理和主动探索的单一界面，并且……
  - 仅通过 3D 注释进行训练，BEEP 在被动空间问答、来自未摆设 RGB 的 3D 基础的 13 个基准测试中领先 12 个……

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 194 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +196.3/天 (实测19h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +111.8/天 (实测19h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +84.5/天 (实测19h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 4. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `94.5` · 分级 `deep_eval` · +59.6/天 (实测19h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 5. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +400.1/天 (实测19h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 🤖 AI Agent 与 AI 编程工程（匹配 163 条 · 精选 Top 5）

#### 1. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `94.5` · 分级 `deep_eval` · +59.6/天 (实测19h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 2. [banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF)
- **信号指标**：热度 `78.4` · 分级 `deep_eval` · +104.4/天 (实测19h)
- **概述**：《神鬼寓言 5》的编码和调试工作流程被提炼为本地 35B-A3B MoE — 每个 Token仅 3B 激活参数。
- **核心与特点**：
  - 包括原始 BF16 LoRA。 adapter_bf16.safetensors 允许您将此摘要合并到您自己的 Qwen4-35B-A3B 构建中。
  - 总共 35B，活跃 3B。专家混合架构 — 将专家保留在系统 RAM (--n-cpu-moe) 中，甚至可以在 8 GB 笔记本电脑 GPU 上运行。
  - 《神鬼寓言 5》本地编码风格。提炼出《神鬼寓言 5》的编码和调试轨迹：阅读问题、推理、修复、解释。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 3. [oracomputing/Qwen4-35B-A3B-Ora-GGUF](https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF)
- **信号指标**：热度 `76.8` · 分级 `deep_eval` · +39.8/天 (实测19h)
- **概述**：Qwen4-35B-A3B 用于 llama.cpp，最多缩小 6 倍。
- **核心与特点**：
  - 多回合工具调用效果最好。在 BFCL 多圈上，3.5bpw 模型保持了原始分数的 99%
  - BFCL单匝：所有型号均与原装一致。 UD-IQ2_XXS 比 2.6bpw 模型高 1.1 ± 0.4 个点。
  - 噪声内：IFEval 和 MBPP+。在 MBPP+ ISTA IQ3_XXS 上，比 3.5bpw 模型高 2.6 ± 1.4 个点。在 IFEval 上
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 4. [mattpocock/skills](https://github.com/mattpocock/skills)
- **信号指标**：热度 `75.2` · 分级 `deep_eval` · +1279.9/天 (实测19h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 5. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `75.0` · 分级 `deep_eval` · +559.2/天 (实测19h)
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 👁️ 视觉、多模态与语音（匹配 106 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +196.3/天 (实测19h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +111.8/天 (实测19h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +84.5/天 (实测19h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +400.1/天 (实测19h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [nokeepai/Qwen4-35B-A3B-Unbound-GGUF](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF)
- **信号指标**：热度 `84.6` · 分级 `deep_eval` · +54.7/天 (实测19h)
- **概述**：从 llama.cpp 的 Q4_K_M 开始。
- **核心与特点**：
  - 愿景 — 下载 BF16 或 Q8_0 并添加 --mmproj，后跟其本地路径。两台投影机均匹配 1.3。
  - 从这里开始 — Q4_K_M 总计 37.31 GB，其中主文件为 23.23 GB。
  - 下载量较小 — IQ4_XS 为 32.23 GB。最小的一对是 IQ2_M，容量为 25.52 GB。

#### 📊 机器学习与科学智能（匹配 48 条 · 精选 Top 5）

#### 1. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +78.3/天 (实测19h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 2. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `63.5` · 分级 `track` · +38.5/天 (实测19h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数变压器，它在 50,000 个开源权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。

#### 3. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `63.0` · 分级 `track` · +49.7/天 (实测19h)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)

#### 4. [prometheus/prometheus](https://github.com/prometheus/prometheus)
- **信号指标**：热度 `59.6` · 分级 `track` · +12.4/天 (实测19h)
- **概述**：Prometheus监控系统和时间序列数据库。
- **核心与特点**：
  - 访问 prometheus.io 获取完整文档
  - 多种图形和仪表板支持模式
  - 支持分层和水平联合

#### 5. [The Main Challenges in Evaluating AI Agent Performance](https://agentic-affairs.com/ai-agent-performance-evaluation-2)
- **信号指标**：热度 `58.1` · 分级 `track` · +8.7/天 (实测19h)
- **概述**：AI Agent 性能评估：一个模型在相同的90个任务上得分为81.1%和30.0%。
- **核心与特点**：
  - 解释了基准、分级机、安全性和可重复性。
  - AI Agent 的性能评估提出了一个比最初看起来更难的问题：不是代理是否可以一次性给出好的答案，而是……
  - 基准分数或单个成功的演示很少能回答这个问题。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 81 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +196.3/天 (实测19h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 14 个同源量化变体。

#### 2. [unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +111.8/天 (实测19h)
- **概述**：Unsloth Dynamic v3.1 GGUF 实现了卓越的本地推理精度。
- **核心与特点**：
  - 高效的模型架构设计：Qwen4 架构建立在线性注意力和稀疏注意力的混合之上，提供出色的…
  - 对于支持内部推理和最终输出的独立 Token 限制的框架，我们建议在…中进行以下配置
  - 该架构与 n-gram 嵌入相结合，可以提高模型质量，而无需额外的计算或加速器内存开销。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 3. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +84.5/天 (实测19h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 4. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `94.5` · 分级 `deep_eval` · +59.6/天 (实测19h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 13 个同源量化变体。

#### 5. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +400.1/天 (实测19h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 🗄️ 数据工程、数据库与知识检索（匹配 37 条 · 精选 Top 5）

#### 1. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `67.1` · 分级 `track` · +33.6/天 (实测19h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 的页面渲染来查找表格
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.7` · 分级 `deep_eval` · +463.5/天 (实测19h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **信号指标**：热度 `59.6` · 分级 `track` · +9.9/天 (实测19h)
- **概述**：simdjson：每秒解析 GB 字节的 JSON。
- **核心与特点**：
  - 由 Facebook/Meta Velox、Node.js 运行时、ClickHouse、WatermelonDB、Apache Doris、Milvus、StarRocks 使用
  - 快速：比常用的生产级 JSON 解析器快 4 倍以上。
  - API包含自动生成的API文档。

#### 4. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `57.9` · 分级 `track` · +18.6/天 (实测19h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - AI 构建者之夜 – 2026 年 11 月 9 日
  - ClickHouse ClubHouse - 亚特兰大 – 2026 年 11 月 10 日
  - AprèsKube SLC：键盘和按键 – 2026 年 11 月 11 日

#### 5. [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **信号指标**：热度 `57.0` · 分级 `track` · +23.5/天 (实测115h)
- **概述**：DuckDB是一个高性能分析数据库系统。
- **核心与特点**：
  - DuckDB 直接从本地磁盘或远程读取和写入各种文件格式，包括 CSV、Parquet、JSON 和 Excel…
  - 要测试性能，您可以运行 BUILD_BENCHMARK=1 BUILD_TPCH=1 make ，然后通过以下方式从根目录执行多个标准基准测试
  - 基准测试的详细信息请参阅我们的基准测试指南。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 123 条 · 精选 Top 5）

#### 1. [stablyai/orca](https://github.com/stablyai/orca)
- **信号指标**：热度 `71.6` · 分级 `deep_eval` · +2700.3/天 (实测19h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 2. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **信号指标**：热度 `68.3` · 分级 `deep_eval` · +1646.5/天 (实测19h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 3. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **信号指标**：热度 `68.2` · 分级 `deep_eval` · +1487.5/天 (实测19h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 手动添加：单击客户端配置卡片中的复制配置，合并到 AI 客户端的 MCP 配置文件中。
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。

#### 4. [longbridge/gpui-kit](https://github.com/longbridge/gpui-kit)
- **信号指标**：热度 `68.2` · 分级 `deep_eval` · +120.5/天 (实测19h)
- **概述**：Rust GUI 组件，用于使用 GPUI 构建出色的跨平台桌面应用程序。
- **核心与特点**：
  - 75 多个组件和基元：表单、导航、叠加、数据显示、编辑、反馈和布局，以及精美的交互…
  - 原生感觉：受 macOS 和 Windows 启发的现代控件，由语义主题和多种尺寸支持。

#### 5. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)
- **信号指标**：热度 `64.2` · 分级 `track` · +80.8/天 (实测19h)
- **概述**：100 多个 AI Agent、Agent 技能和 RAG 应用程序。
- **核心与特点**：
  - AI x402 付费代理 - 带有钱包的代理，可按每次调用为其所需的数据付费 - 无需 API 密钥
  - AI VC尽职调查代理团队 - 使用Gemini 3进行多 Agent 创业投资分析

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 35 条 · 精选 Top 5）

#### 1. [How TARSBOT Is Moving Embodied AI From Demonstrations to Factory Floors](https://spectrum.ieee.org/tarsbot-embodied-ai-factory-robots)
- **信号指标**：制造相关 `83` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：在过去的几年里，“具身智能”经常通过备受瞩目的演示来讨论：人形机器人在舞台上表演，灵巧的双手操纵物体，或者……。
- **核心与特点**：
  - 然而，更重要的转变正在其他地方进行：在真实的生产线上。
  - TARSBOT 认为，仅通过在机器人上附加大型语言模型（LLM），具身智能不会成熟。
  - 工业部署需要一种不同类型的基础模型——一种针对物理世界而不仅仅是信息世界进行训练的模型。
- **工程评估**：制造 / 物理 AI 相关（83 分）。

#### 2. [Ping-Pong Robot Is a Breakthrough for Humanoids](https://spectrum.ieee.org/ping-pong-humanoid-robot)
- **信号指标**：制造相关 `53` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：第一个仅依靠机载摄像头打乒乓球的人形机器人进行了突破性演示，这可能为大幅降低人形机器人成本铺平道路……。
- **核心与特点**：
  - 新功能还可以极大地扩展人形机器人可以执行的环境范围和任务范围，从而实现部署……
  - SMASH 人形系统由香港大学和中国具身智能公司 Kinetix 的研究团队开发…
  - 但是，虽然早期的机器人乒乓球冠军需要复杂且昂贵的外部动作捕捉系统来跟踪乒乓球……
- **工程评估**：制造 / 物理 AI 相关（53 分）。

#### 3. [Build Your Next AI Project Using Open Models on NVIDIA Jetson](https://developer.nvidia.com/blog/build-your-next-ai-project-using-open-models-on-nvidia-jetson)
- **信号指标**：制造相关 `61` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：将相机变成了解您工作空间的助手，为机器人提供对话界面，或构建一个视频监视器来检测事件并…。
- **核心与特点**：
  - 开源权重模型提供了这些应用程序背后的感知、推理和行动能力。
  - NVIDIA Jetson 汇集了加速计算、AI 软件以及相机和机器人接口，可帮助您……来源
- **工程评估**：制造 / 物理 AI 相关（61 分）。

#### 4. [Ash drives a real robot arm from an 8 GB Jetson, with skills learned in simulation](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm)
- **信号指标**：制造相关 `15` · 热度 `48.0` · 分级 `track` · 增速待积累 (unknown)
- **概述**：多元宇宙计算关于Hugging Face部的博客文章。
- **核心与特点**：
  - 在我们的第一篇文章中，我们说过 Ash 是为边缘而设计的。
  - 它正在驱动 Jetson Orin Nano Super (8 GB) 上的真实手臂，执行它在模拟中学到的任务。
  - 我们针对 SO-101（一款低成本开源机器人手臂）对 Ash-Droid 进行了微调。

#### 5. [Edge-Expert VLA: Efficient Multi-View Integration for Vision-Language-Action Models](https://arxiv.org/abs/2612.15996)
- **信号指标**：制造相关 `24` · 热度 `46.7` · 分级 `horizon` · +8.7/天 (实测19h)
- **概述**：EE-VLA 将轻量级视觉专家分配给额外的摄像机视图，生成用于动作生成的结构令牌并减少计算，同时匹配或提高机器人操作性能。
- **核心与特点**：特点：标签 Vision-Language-Action (VLA) models, multi-view processing, visual encoding, visual tokens。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 69 | 12435 | 69 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 204 | 35 dev.to articles |
| `discourse_forums` | `community` | `ok` | 38 | 554 | 38 topics across 4 tech forums |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `error` | 0 | 2040 | global_viral_3d: UnsafeTargetError: DNS resolved api.github.com to non-public IP 127.0.0.2; global_viral_7d: UnsafeTargetError: DNS resolved api.github.com to non-public IP 127.0.0.2; agent_ecosystem: UnsafeTargetError: DNS resolved api.github.com to non-public IP 127.0.0.2 |
| `github_trending` | `github` | `ok` | 170 | 18073 | 170 repos across 13 pages |
| `hackernews` | `hackernews` | `ok` | 48 | 1301 | 48 HN stories |
| `huggingface_models` | `huggingface` | `ok` | 80 | 272 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 307 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 29 | 256 | 29 spaces |
| `lobsters` | `lobsters` | `ok` | 22 | 535 | 22 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 283 | 8458 | 283 items across 35 feeds |
| `v2ex_hot` | `v2ex` | `ok` | 22 | 578 | 22 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
