# TechPulse Radar 技术情报日报 (2026-12-18)

- **Run ID**: `20261218T023502Z`
- **基准时间 (UTC)**: `2026-12-18T02:35:02.673251+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 918 条
- **有效公开信号**: 877 条（制造/物理AI ≥30 分: 12 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 420 条 · LLM增强 0 条 · 中文翻译 880 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-18 · 共收录 877 条技术动态（跨源讨论 9 条）**

- 全网热议：Skydive（跨 4 平台共 11 条） — 代表：walidboulanouar/freefall
- 增长领跑：walidboulanouar/freefall（+6928.1/天 (实测23h)） — OpenAI Skydive 的排名第一的开源替代方案。
- 全网焦点：AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF（聚合衍生×11 · 热度 95.5） — Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- 前沿突破：规划者应该告诉行动模型什么？视觉-语言-动作模型中情境条件的实证研究 — 对于视觉-语言-动作模型，传递策略无法看到或推断的简洁的、与动作相关的信息，并将训练上…
- 最新动态：ollama/ollama 发布 v0.40.24（发布 12-18 02:19 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 12 项，重点关注：TARSBOT 如何将具身智能从演示转移到工厂车间、使用 NVIDIA Jetson 上的开源权重模型构建您的下一…、使用 OpenShell 和 NVIDIA NeMo Rela…。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [ollama/ollama 发布 v0.40.24](https://github.com/ollama/ollama/releases/tag/v0.40.24-rc2)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · 频道匹配 90 · 发布 12-18 02:19 UTC
- **概述**：MolmoWeb2 Ai2 的 molmoweb2 现在在 Ollama 本地得到支持。
- **核心与特点**：
  - 它是一个开放浏览器代理系列，有 2B、4B、9B 和 27B 大小，通过阅读屏幕截图来完成网站上的任务。
  - ollama pull molmoweb2:9b 注意：MolmoWeb2 是一个浏览器代理，通过 Ai2 的 Chrome 扩展程序运行。
  - 设置步骤位于模型主页上。
- **工程评估**：附带开源代码仓。

#### 2. [chatgpt 把 codex 和 chat 合并之后，额度掉的飞快。应该是出现问题了](https://v2ex.com/t/1265604)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · V2EX 14 回复 · 发布 12-18 01:41 UTC
- **概述**：早上我让 codex 看一下 ds 写的代码，review 一下，结果一下就干了 5 小时的 30%额度。
- **核心与特点**：
  - 太恐怖了。
  - 出现的问题修复一下，结果直接 5 小时见底。

#### 3. [🔥Jync v2.7.5 · IoTDB 接入、ETL 工作流与 CDC 加固](https://oschina.net/news/504379)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `watch` · 频道匹配 30 · 发布 12-18 01:26 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 4. [gpt 咋在今天重置了](https://v2ex.com/t/1265596)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · V2EX 29 回复 · 发布 12-18 01:22 UTC
- **概述**：我的自然重置日是在周六，本来计划好工作日每天用 20%额度，刚才发现额度被重置了，本来留给今天的额度还没开始用，这提前一天重置有啥意义，打乱工作计划还吞额度。
- **核心与特点**：
  - 涉及方向：openai

#### 5. [Quoting Gilad Edelman](https://simonwillison.net/2026/Dec/18/gilad-edelman)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 53 · 发布 12-18 00:27 UTC
- **概述**：这里的受害者是那些不作弊的作家，他们以老式的方式选择自己的文字——也就是说，以痛苦的情感成本——然后把它们写下来，一个……。
- **核心与特点**：
  - 受害者也是读者，他们相信期刊和出版社的把关人能够表现出真正的文学品味。
  - 当然，受害者也包括文学机构本身，他们可能会发现，读者的信任一旦受到破坏，就不会那么糟糕了……

#### 6. [科技爱好者周刊（第 424 期）：Awesome 仓库不再 awesome](http://ruanyifeng.com/blog/2026/12/weekly-issue-424.html)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 30 · 发布 12-18 00:12 UTC
- **概述**：这里记录每周值得分享的科技内容，周五发布。
- **核心与特点**：
  - 本杂志 开源，欢迎 投稿。
  - 另有 《谁在招人》 服务，发布程序员招聘信息。
  - 合作请 邮件联系 （yifeng.ruan@gmail.com）。

#### 7. [microsoft/playwright 发布 v1.66.1](https://github.com/microsoft/playwright/releases/tag/v1.66.1)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-18 00:10 UTC
- **概述**：\[Bug\]：macOS 上的 WebKit：navigator.language 与某些语言环境的 Accept-Language 不匹配（ja-JP 变为 ja） feat(firefox): roll to r1587 feat(firefox): roll to r1588…。
- **核心与特点**：特点：关联代码仓 microsoft/playwright。
- **工程评估**：附带开源代码仓。

#### 8. [astral-sh/uv 发布 0.14.0](https://github.com/astral-sh/uv/releases/tag/0.14.0)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-17 22:59 UTC
- **概述**：随着 uv 的成熟，我们越来越注重使其行为一致且可预测。
- **核心与特点**：
  - 自从我们在 10 月份发布 uv 0.13.0 以来，我们已经积累了许多提高正确性、安全性和可重复性的更改。
  - 通过这个版本，我们还实现了我们的长期目标，即使 uv 的缓存内容寻址，这可以显着节省空间……
  - 与之前的版本一样，我们已将其中许多更改标记为超出了高度的谨慎。
- **工程评估**：附带开源代码仓。

#### 9. [Fine-Tuning NVIDIA Nemotron 3.5 Decision for Model Handoff in Agents](https://huggingface.co/blog/nvidia/nemotron-decide-handoff)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · 官方前沿发布 · 发布 12-17 22:51 UTC
- **概述**：NVIDIA 关于 Hugging Face 的博客文章。
- **核心与特点**：
  - 我们对 Nemotron 3.5 Decision 进行了微调，以预测编程 Agent 何时可以将执行移交给不同的模型。
  - 与单独使用功能模型相比，Nemotron 3.5 Decision 引导的 Switchyard 切换将 Actor API 在 Terminal-Bench 上的支出减少了 44.2%…
  - 例如，在 Terminal-Bench 2.1 的 fix-git 任务中，开发人员在切换分支后无法找到最近的网站编辑。

#### 10. [UK mountains in the Grand Canyon](https://simonwillison.net/2026/Dec/17/fits-in-grand-canyon)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 53 · 发布 12-17 22:32 UTC
- **概述**：工具：大峡谷中的英国山脉 几年前，当我参观亚利桑那州的大峡谷并俯视南缘时，我的第一个想法是思考是否…。
- **核心与特点**：
  - 感谢 GPT-6.3 Astra 和大量的提示，我现在有了答案！
  - 如果你先把它翻过来。
  - 下载视频 (MP4) 标签：gpt、vib-coding、工具、地理空间、ai、llms、generative-ai

#### 11. [Show HN: My DeepSeek Harness Plugins: Kanban, Handoff, Sidecar, YAML Workflows](https://news.ycombinator.com/item?id=50943885)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · HN 38 pts · 发布 12-17 22:30 UTC
- **概述**：@lukstei/dsh-plugins 工作区套件和 DeepSeek Harness 实用程序的用户指南。
- **核心与特点**：
  - 侧边栏仅列出正在运行的会话和等待您的会话，而不是每个会话。
  - 董事会计划任务。

#### 12. [AI companies said the quiet part out loud](https://news.ycombinator.com/item?id=50943084)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 127 pts · 发布 12-17 21:33 UTC
- **概述**：为什么人工智能领导者不断承诺人工智能超级神，以及他们关于合并到一家公司的言论揭示了他们的商业模式。
- **核心与特点**：
  - 在一月份的达沃斯论坛上，埃隆·马斯克表示：“我认为，到今年年底或最晚明年，我们的人工智能可能会比任何人类都聪明。”
  - 这是科技界首席执行官们几乎每天都在使用的夸张说法。
  - 当我第一次听到它时，我相信了。

#### 13. [Magnolia, a free post-quantum CA operated in Europe](https://lobste.rs/s/bkiyn5)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 104 pts · 发布 12-17 20:21 UTC
- **概述**：宣布推出 Magnolia，这是一个新的公共后量子认证机构，由 Geomys 在欧洲运营。
- **核心与特点**：
  - 我们很高兴地宣布，Geomys 正在建立一个公共后量子认证机构 (CA)。
  - 我们称之为木兰。
  - Magnolia 在欧洲运营，将通过 ACME 在全球范围内提供 Merkle Tree 证书 (MTC)，无需单独…

#### 14. [Show HN: Whiteboard (YC W26) – code review for the 10k-line PR](https://news.ycombinator.com/item?id=50941287)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `track` · HN 33 pts · 发布 12-17 19:35 UTC
- **概述**：白板将拉取请求转变为可视化的交互式 RFC。
- **核心与特点**：
  - 从架构开始，然后单击任何图表以缩小差异。
  - 从视频和架构图开始。
  - 点击查看下面的代码。

#### 15. [Adding segmentation and text-free pointing to vLLM for Molmo 3](https://huggingface.co/blog/allenai/molmo3-vllm)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理` · `track` · 官方前沿发布 · 发布 12-17 19:24 UTC
- **概述**：几周前，我们发布了 Molmo 3，这是 Molmo 2 视觉语言模型 (VLM) 的更新，支持许多新的 3D 和基础任务。
- **核心与特点**：
  - Molmo 3 采用了一种新的基础架构方法，其中模型使用基于注意力的指向和分割头来构建点……
  - 我会将 Molmo 3 的详细信息留给原始帖子和技术报告。
  - 在这里，我将描述我将 Molmo 3 移植到 vLLM 的冒险经历，vLLM 是一个用于优化 LLM 和 VLM 推理的代码库。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 26,325 · +6928.1/天 (实测23h)
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 192,167 · +2866.4/天 (实测23h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - 代理 IDE 内的机器人。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 3. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `deep_eval` · ★ 4,903 · +1737.3/天 (实测23h)
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。

#### 4. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `deep_eval` · ★ 24,566 · +1393.8/天 (实测23h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 14 种界面语言

#### 5. [SirilLM/siri-llm](https://github.com/SirilLM/siri-llm)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ★ 1,619 · +1219.4/天 (实测23h)
- **概述**：Siri 大模型：把 Siri 的通用问答和画图改成你自己的大模型。
- **核心与特点**：
  - @shine1973：提交了 DeepSeek 联网搜索和来源引用卡片的实现。
  - @flipped0119：提交了中转的 Responses 格式、Responses 与 Claude 格式的联网搜索，以及 gpt-image 画图默认 JPEG，并在自己的中转上测试。
  - @find-deer-by-dust：在 Shadowrocket 2.2.93、iOS 27.3 的真机上测试了各项功能，并反馈了账号名刷新和更新模块后失效的问题。

#### 6. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 350,950 · +1201.6/天 (实测23h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 7. [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 72,604 · +1162.7/天 (实测23h)
- **概述**：从氛围编码到 Agent 工程。
- **核心与特点**：
  - 练习使Claude变得完美
  - Andrej Karpathy（OpenAI 创始成员）工作流程
  - Peter Steinberger（OpenClaw 的创建者）工作流程

#### 8. [openai/plugins](https://github.com/openai/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 11,329 · +1106.0/天 (实测23h)
- **概述**：该开源仓库包含 Codex 插件示例的精选集合。
- **核心与特点**：
  - 用于 Expo 和 React Native 应用程序、SDK 升级、EAS 工作流程和 Codex Run 操作的插件/expo
  - plugins/netlify、plugins/remotion 和 plugins/google-slides 用于其他公共技能和 MCP 支持的插件包
  - 用于 use_figma、Code to Canvas、Code Connect 和设计系统规则的插件/figma

#### 9. [morluto/rea](https://github.com/morluto/rea)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 503,008 · +1104.1/天 (实测27h)
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 10. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 2,345 · +1088.2/天 (实测23h)
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：简化的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 11. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 104,060 · +1003.1/天 (实测23h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售Token。它会驱动您已登录的代理。

#### 12. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 109,671 · +912.7/天 (实测23h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

#### 13. [azakhary/humanoit](https://github.com/azakhary/humanoit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 1,668 · +905.4/天 (实测23h)
- **概述**：开源 3D 角色编辑器，用于身体和面部雕刻、基于发丝的头发修饰、服装设计和动画。
- **核心与特点**：
  - 在浏览器中对 3D 角色进行造型、装扮和动画处理。
  - 使用 npm run test:public 在没有字符文件的情况下进行测试。使用本地包对全套套件运行 npm test。
  - 使用浏览器和 MCP 指南托管编辑器或连接助手。配套指南涵盖了本机工具和硬件支持。

#### 14. [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 机器学习与科学智能` · `track` · ★ 3,935 · +836.1/天 (实测23h)
- **概述**：ACE Music V1 Flash：在您自己的计算机上将整首歌曲文本化，传输速度比播放速度快。
- **核心与特点**：
  - 循环 2B 语言模型、DiT 和 MLX、PyTorch/vLLM 和 C++ 的音频解码器。
  - Loop 是您生成 SOTA 音乐所需的一切
  - 在WildSongBench上，Flash在所有开源权重模型中拥有最快的首音频和最高的综合指数：83.28，平均质量…

#### 15. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 215,475 · +671.2/天 (实测23h)
- **概述**：让你的 AI Agent 像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - Ponytail 5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 4222 likes · 聚合衍生×11 · 热度 95.5
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 11 个同源量化变体。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 3620 likes · 聚合衍生×4 · 热度 93.5
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 26,325 · 热度 84.0
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 4. [Goodbye Electron: Native desktop and web on Rune](https://news.ycombinator.com/item?id=50936753)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 824 pts · 热度 82.0
- **概述**：Windows 任务管理器中速度提升高达 100 倍，CPU 占用量低至 40 MB / 90 MB GPU，安装程序体积减少高达 40%。
- **核心与特点**：
  - 我们放弃了 Electron，转而使用带有流体的 Rust on Rune……
  - 在选项卡模式下，将任何选项卡从条带拉入其自己的窗口或将其放入另一个窗口。
  - 从撤消 toast 恢复关闭的窗口，并使用 Cmd/Ctrl+Shift+T 重新打开关闭的草稿选项卡（带附件）长达 7 天。 #70567

#### 5. [Tell HN: Opus5.5 safeguards trigger when asking about Huawei GPU, local models](https://news.ycombinator.com/item?id=50933107)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 715 pts · 热度 82.0
- **概述**：我的提示对华为 Atlas300i 进行一些研究，我很好奇如何在设置中使用其中两个来运行本地模型。
- **核心与特点**：
  - 192GB VRAM 应该足以满足很多需求。
  - Linux 上有哪些驱动程序，需要什么硬件，可以达到什么速度？

#### 6. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ★ 84,505 · 热度 80.3
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 7. [Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space](https://arxiv.org/abs/2612.23913)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理` · `deep_eval` · ▲ 34 upvotes · 热度 80.3
- **概述**：Cosmos-Latent-Policy 在冻结的视频世界模型中使用轻量级潜在网关和动作专家，无需生成视频即可实现高效的机器人控制，从而实现强大的模拟和真实世界…。
- **核心与特点**：特点：标签 World-action models (WAMs), video world model, latent states, motion priors。

#### 8. [nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · ♥ 376 likes · 聚合衍生×1 · 热度 78.8
- **概述**：Qwen4-35B-A3B，未经审查，打磨并修复了模型的细节短板。
- **核心与特点**：
  - Tool-Eval-Bench 从 87.0% 上升到 91.7%，并且在所有三轮运行中 1.4 都超过了 1.3。
  - 在高度努力的情况下，在相似的准确率下，它使用的令牌减少了 13%，因此答案会更快到达。
  - 知识。 MMLU从77.7%上升到81.3%。拒绝率保持在 0.2%，unboundBench 的截止值减少了一半，从 1,200 份中的 32 份减少到 16 份。
- **工程评估**：已聚合 1 个同源量化变体。

#### 9. [morluto/rea](https://github.com/morluto/rea)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 503,008 · 热度 76.0
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 10. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 2,345 · 热度 75.7
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：简化的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 11. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 350,950 · 热度 75.2
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 12. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 339,841 · 热度 75.0
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 13. [Nanbeige/Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ♥ 1700 likes · 聚合衍生×1 · 热度 74.4
- **概述**：Nanbeige4.3-3B是一个基于Nanbeige4.2-3B构建的紧凑型 Agent 模型，具有仅具有3B非嵌入参数的Looped Transformer架构。
- **核心与特点**：
  - 强大的跨评测框架(Harness)泛化能力：在所有评估的评测基准框架(Harness)组合中排名第一（涵盖 CodeBuddy Code、DeepSeek…
  - 快速、强大的非思考模式：禁用思考（enable_thinking=False）以实现低延迟交互，仍然优于……
  - 3B 跨规模性能：在所有 41 个基准测试中，性能优于每个 ≤4B 基准，涵盖编码、工具使用、专业办公室工作……
- **工程评估**：已聚合 1 个同源量化变体。

#### 14. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `deep_eval` · ★ 4,903 · 热度 74.1
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。

#### 15. [ACE-Music/ACE-Music-V1-Flash](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · ♥ 1096 likes · 聚合衍生×1 · 热度 74.0
- **概述**：Loop 是您生成 SOTA 音乐所需的一切。
- **核心与特点**：
  - 中间8层，循环块，默认每个token运行两次；相同的重量支持一次、两次或三次通过。
  - 在WildSongBench上，Flash在所有开源权重模型中拥有最快的首音频和最高的综合指数：83.28，平均质量…
  - 在YuE2论文的基准WildSongBench上，Flash在开源权重模型中的SongBench得分最高：6.582，领先于YuE2…
- **工程评估**：已聚合 1 个同源量化变体。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models](https://arxiv.org/abs/2612.23105)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程` · `horizon` · ▲ 17 upvotes · E1_research_paper
- **概述**：对于视觉-语言-动作模型，传递策略无法看到或推断的简洁的、与动作相关的信息，并将训练上下文与部署上下文相匹配，可以提高机器人任务的成功率。
- **核心与特点**：特点：标签 vision-language model (VLM), vision-language-action (VLA) model, agentic robotic systems, context conditioning，关联代码仓 choiszt/context-for-vla。
- **工程评估**：附带开源代码仓。

#### 2. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 26,325 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 3. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ♥ 637 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 4. [Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space](https://arxiv.org/abs/2612.23913)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理` · `deep_eval` · ▲ 34 upvotes · E1_research_paper
- **概述**：Cosmos-Latent-Policy 在冻结的视频世界模型中使用轻量级潜在网关和动作专家，无需生成视频即可实现高效的机器人控制，从而实现强大的模拟和真实世界…。
- **核心与特点**：特点：标签 World-action models (WAMs), video world model, latent states, motion priors。

#### 5. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 2,345 · E2_early_breakout
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：简化的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 6. [PLAMI: Efficient Robot Agents for Long-Horizon Manipulation](https://arxiv.org/abs/2612.19034)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程` · `horizon` · ▲ 6 upvotes · E1_research_paper
- **概述**：PLAMI 是一个 Agent 框架，它通过冻结的视觉-语言-动作策略进行规划、监控和干预，以提高长程(Long-Horizon)机器人任务的成功率，同时降低推理成本。
- **核心与特点**：特点：标签 vision-language-action models, VLA policy, frozen policy, long-horizon reasoning，关联代码仓 sarapieri/plami。
- **工程评估**：附带开源代码仓。

#### 7. [Beyond Trial and Error: A Paradigm Shift toward Reliable Omni-Modal Video Generation](https://arxiv.org/abs/2612.25958)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理` · `track` · ▲ 55 upvotes · E1_research_paper
- **概述**：据我们所知，我们推出了 PixVerse-Omni，这是世界上第一个原生生成 2K 分辨率 90 秒视频的视频模型。
- **核心与特点**：
  - 单个主干支持从文本、图像和多模态参考生成和编辑，无需基于任务或模态的路由到…
  - PixVerse Omni-One 是我们的多模态架构，在 OmniCore 计算引擎上运行。
  - 双分支设计可在高达 99% 的视频注意力稀疏度下保留局部细节和全局连贯性。
- **工程评估**：附带开源代码仓。

#### 8. [What Matters Right Now? Unpacking Attention Misalignment in Multi-Turn Human-AI Interaction](https://arxiv.org/abs/2612.11568)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `track` · ▲ 98 upvotes · E1_research_paper
- **概述**：对于当前的大语言模型(LLM)和相关方法来说，预测用户在助理回复中的直接焦点仍然很困难，尽管预先加载预测焦点可以减少对话次数并提高任务完成度。
- **核心与特点**：特点：标签 User Attention Prediction, large language models, LLMs, supervised fine-tuning，关联代码仓 linxi000/attention-misalignment。
- **工程评估**：附带开源代码仓。

#### 9. [REINFORCE-K: Stable Asynchronous RL with KL-Regularized Importance Sampling](https://arxiv.org/abs/2612.27713)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `horizon` · 频道匹配 76 · E1_research_paper
- **概述**：异步强化学习 (RL) 让语言模型在其 rollout 仍在生成的同时继续学习，但代价是不匹配：rollout 引擎和学习器为……分配不同的概率。
- **核心与特点**：
  - 诸如掩模和剪裁之类的常见校正通过放弃精确性来购买稳定性，而训练器推理不变性（TII）则保持重要性……
  - 我们提出了 REINFORCE-K，这是一种更简单的方法：它保持未裁剪的 IS 并添加一个损失项，即使学习器保持接近的前向 KL 惩罚……
  - 惩罚针对的是 IS 不稳定的原因：我们证明，对于有界比率，它限制了重要性权重的方差，而……

#### 10. [Harmonizing Past and Present: Streaming Video Understanding via Complementary On-Policy Self-Distillation](https://arxiv.org/abs/2612.26075)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `track` · ▲ 42 upvotes · E1_research_paper
- **概述**：StreamDuo 通过将历史和实时教师提炼为统一的学生，在固定内存下实现流式视频理解，从而协调过去和现在。
- **核心与特点**：特点：标签 streaming video understanding, multimodal large language models, memory budget, historical memory，关联代码仓 polyu-vclab/streamduo。
- **工程评估**：附带开源代码仓。

#### 11. [Pull-Push Vector Quantization: Learning Every Code without Auxiliary Losses](https://arxiv.org/abs/2612.21769)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 视觉、多模态与语音` · `track` · ▲ 40 upvotes · E1_research_paper
- **概述**：拉推矢量量化通过高斯内核将重建梯度传递给所有代码，从而取代了辅助代码本和承诺损失，改进了 VQ 分词器训练和自回归图像…。
- **核心与特点**：特点：标签 Autoregressive image generators, vector-quantized tokenizer, discrete tokens, nearest-code assignment。

#### 12. [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 软件工程、桌面端与基础设施` · `horizon` · ★ 3,464 · E2_early_breakout
- **概述**：基于 vLLM 构建的性能设计生产 LLM 推理引擎和适用于 AWS Trainium 的 NKI 内核堆栈。
- **核心与特点**：
  - 基准套件和标准 — 可重复的 1 小时 AgentX C1–C32 P90 方法和历史运行。
  - Trainium 设置指南 — AWS Neuron SDK 先决条件、DLAMI 环境和实例配置。
  - Amazon Ergo 服务指南 — 分词器设置、权重分片缓存、并行性标志和准确性结果。

#### 13. [AuraWorld: An Agent Harness for Self-Evolving Code to World](https://arxiv.org/abs/2612.26709)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `track` · ▲ 34 upvotes · E1_research_paper
- **概述**：在代码驱动的世界模型中，编程 Agent 将世界编写为可执行程序，其粗代理视频引导视频扩散模型实现真实观察。
- **核心与特点**：
  - 作为这个世界的创造者，特工应该负责观察它，修正它，让它变得越来越真实和忠实……
  - 我们介绍 AuraWorld，一个用于自我进化代码世界模型的代理运行框架，其中 Agent 运行框架其编码和审查功能来…
  - 具体来说，将代理置于世界创建的中心，我们的工具为每个世界优化了专用渲染器，以便渲染器……
- **工程评估**：附带开源代码仓。

#### 14. [Digital World Models: Foresight on Cloud by Learning the Physics of Infrastructure](https://arxiv.org/abs/2612.26213)
- **标签 / 分级 / 依据**：`机器学习与科学智能 / 工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程` · `horizon` · ▲ 6 upvotes · E1_research_paper · 🏭 制造 `38`
- **概述**：我们介绍数字世界模型 (DWM)，这是一系列学习云物理的新颖世界模型。
- **核心与特点**：
  - 在云中，我们将系统负载、API 调用和遥测建模为动态系统。
  - 我们提出了两种 DWM：(1) cloud-1，一种潜在预测模型，旨在了解环境如何响应用户与 Agent、预测事件……
  - (2) cloud-g，一种扩散模型，可生成真实的云场景并充当模拟器。

#### 15. [nexu-io/opentv](https://github.com/nexu-io/opentv)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 视觉、多模态与语音` · `horizon` · ★ 1,093 · E2_early_breakout
- **概述**：开源 Higgsfield 和 LibTV 替代方案。
- **核心与特点**：
  - 200 多个病毒式短剧和动作漫画模板，具有一键可重新混合的工作流程。
  - 专为 20 多个编程 Agent（Claude Code、Codex、DeepSeek）而构建，具有 0 美元本地和 1/10 成本模型。
  - 在 ReelShort、DramaBox、ShortMax、PineDrama、红果和 TikTok 上发布 100 万次观看和 10 万美元的电视剧。

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 239 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +168.1/天 (实测23h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 11 个同源量化变体。

#### 2. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +100.8/天 (实测23h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 3. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `94.8` · 分级 `deep_eval` · +48.3/天 (实测23h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +324.6/天 (实测23h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- **信号指标**：热度 `90.8` · 分级 `deep_eval` · +47.3/天 (实测23h)
- **概述**：Qwen4-35B-A3B 适用于分层。
- **核心与特点**：
  - 一个确定的词是指原始词的概率为 90% 或以上的词。
  - 36 个提示中最难的提示，Ultra 得分为 91.87%，Balanced 得分为 90.62%，Compact 得分为 75.62%。
  - 超级和平衡非常接近。当原文确定下一个单词时，Ultra 在 0.04% 的情况下会更改它，而 Balanced 在 0.13% 的情况下会更改它。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 🤖 AI Agent 与 AI 编程工程（匹配 208 条 · 精选 Top 5）

#### 1. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `94.8` · 分级 `deep_eval` · +48.3/天 (实测23h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 2. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **信号指标**：热度 `84.0` · 分级 `deep_eval` · +6928.1/天 (实测23h)
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 3. [banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF)
- **信号指标**：热度 `80.4` · 分级 `deep_eval` · +84.0/天 (实测23h)
- **概述**：《神鬼寓言 5》的编码和调试工作流程被提炼为本地 35B-A3B MoE — 每个 Token仅 3B 激活参数。
- **核心与特点**：
  - 包括原始 BF16 LoRA。 adapter_bf16.safetensors 允许您将此摘要合并到您自己的 Qwen4-35B-A3B 构建中。
  - 总共 35B，活跃 3B。专家混合架构 — 将专家保留在系统 RAM (--n-cpu-moe) 中，甚至可以在 8 GB 笔记本电脑 GPU 上运行。
  - 《神鬼寓言 5》本地编码风格。提炼出《神鬼寓言 5》的编码和调试轨迹：阅读问题、推理、修复、解释。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 4. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **信号指标**：热度 `75.7` · 分级 `deep_eval` · +1088.2/天 (实测23h)
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：简化的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 5. [mattpocock/skills](https://github.com/mattpocock/skills)
- **信号指标**：热度 `75.2` · 分级 `deep_eval` · +1201.6/天 (实测23h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 👁️ 视觉、多模态与语音（匹配 128 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +168.1/天 (实测23h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 11 个同源量化变体。

#### 2. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +100.8/天 (实测23h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 3. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +324.6/天 (实测23h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 4. [nokeepai/Qwen4-35B-A3B-Unbound-GGUF](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF)
- **信号指标**：热度 `85.2` · 分级 `deep_eval` · +38.9/天 (实测23h)
- **概述**：从 llama.cpp 的 Q4_K_M 开始。
- **核心与特点**：
  - 愿景 — 下载 BF16 或 Q8_0 并添加 --mmproj，后跟其本地路径。两台投影机均匹配 1.3。
  - 从这里开始 — Q4_K_M 总计 37.31 GB，其中主文件为 23.23 GB。
  - 下载量较小 — IQ4_XS 为 32.23 GB。最小的一对是 IQ2_M，容量为 25.52 GB。

#### 5. [shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB](https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB)
- **信号指标**：热度 `81.8` · 分级 `deep_eval` · +41.0/天 (实测23h)
- **概述**：早期版本 · 磁盘空间为 18.56 GB。
- **核心与特点**：
  - layer_00_packed.safetensors … layer_39_packed.safetensors：蒸馏密集投影和 RAM 驻留热门专家。
  - layer_00_cold.bin …layer_39_cold.bin 和 layer_XX_meta.json：4,096 字节对齐的冷路由专家通过 os.pread 进行流式传输，具有 256 MB LRU…
  - Steering.safetensors 和 luts.safetensors：精炼的 16 位规范、状态门、紧凑的 16 级密集适配器（~28 MB）、split.ram_mask，两者……
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 71 条 · 精选 Top 5）

#### 1. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `80.3` · 分级 `deep_eval` · +114.5/天 (实测23h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 2. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +67.2/天 (实测23h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 3. [vllm-project/vllm](https://github.com/vllm-project/vllm)
- **信号指标**：热度 `73.8` · 分级 `deep_eval` · +76.7/天 (实测23h)
- **概述**：适用于大语言模型(LLM)的高吞吐量和内存高效推理和服务引擎。
- **核心与特点**：
  - 简单、快速、廉价的 LLM 为每个人提供服务
  - 支持 NVIDIA GPU、AMD GPU、Intel GPU 和 x86/ARM/PowerPC CPU。
  - 使用各种解码算法提供高吞吐量服务，包括*并行采样*、*波束搜索*等
- **工程评估**：跨 2 个平台讨论。

#### 4. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `63.9` · 分级 `track` · +27.3/天 (实测23h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数变压器，它在 50,000 个开源权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。

#### 5. [facebook/universal-brain-base](https://huggingface.co/facebook/universal-brain-base)
- **信号指标**：热度 `63.8` · 分级 `track` · +45.2/天 (实测23h)
- **概述**：通用大脑模型（基础）。
- **核心与特点**：
  - 来自 MNI 空间中 fMRI 体积的年龄组，使用 Connectome Workbench (Colab) 投影到 fs_LR
  - 来自 EEG 和 MEG 的刺激 (Colab)
  - 来自 iEEG 的握力 (Colab)

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 112 条 · 精选 Top 5）

#### 1. [AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +168.1/天 (实测23h)
- **概述**：Qwen4-35B-A3B 未经审查的原子动力学 GGUF。
- **核心与特点**：
  - 对于报告拒绝计数的 GGUF 构建，我们测试了 20 个英文有害提示和 20 个安全 XSTest 提示。
  - 每次 GGUF 运行中的所有 40 个响应均到达序列末尾。
  - 在同样的提示下，最初的 BF16 有 19/20 的英语拒绝和 1/20 的安全拒绝。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 11 个同源量化变体。

#### 2. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +100.8/天 (实测23h)
- **概述**：该开源仓库在两个系列的八个版本中提供 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 3. [orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF)
- **信号指标**：热度 `94.8` · 分级 `deep_eval` · +48.3/天 (实测23h)
- **概述**：基于 qwen/qwen4-35b-a3b 的社区量化版本，适合本地低显存推理。
- **核心与特点**：
  - 衍生量化/打包版本：基于 qwen/qwen4-35b-a3b
  - 核心任务：文本生成与指令推理
  - 运行框架 / SDK：gguf
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 4. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +324.6/天 (实测23h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 5. [strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)
- **信号指标**：热度 `90.8` · 分级 `deep_eval` · +47.3/天 (实测23h)
- **概述**：Qwen4-35B-A3B 适用于分层。
- **核心与特点**：
  - 一个确定的词是指原始词的概率为 90% 或以上的词。
  - 36 个提示中最难的提示，Ultra 得分为 91.87%，Balanced 得分为 90.62%，Compact 得分为 75.62%。
  - 超级和平衡非常接近。当原文确定下一个单词时，Ultra 在 0.04% 的情况下会更改它，而 Balanced 在 0.13% 的情况下会更改它。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 🗄️ 数据工程、数据库与知识检索（匹配 39 条 · 精选 Top 5）

#### 1. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `67.5` · 分级 `track` · +35.7/天 (实测23h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 渲染的页面来查找表格
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。

#### 2. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.7` · 分级 `deep_eval` · +358.2/天 (实测23h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 3. [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai)
- **信号指标**：热度 `61.1` · 分级 `track` · +36.8/天 (实测23h)
- **概述**：官方 Crawl4AI Cloud：用于 AI Agent 的托管网络抓取、提取和搜索 API。
- **核心与特点**：
  - 免费 API 密钥，每月 1,000 个积分，无需卡。
  - 完全开源：这个开源仓库是为其提供支持的 Apache-2.0 爬虫，您可以自行托管它。
  - 库文档、指南和 API 参考：docs.crawl4ai.com

#### 4. [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **信号指标**：热度 `59.6` · 分级 `track` · +7.4/天 (实测23h)
- **概述**：simdjson：每秒解析 GB 字节的 JSON。
- **核心与特点**：
  - 由 Facebook/Meta Velox、Node.js 运行时、ClickHouse、WatermelonDB、Apache Doris、Milvus、StarRocks 使用
  - 快速：比常用的生产级 JSON 解析器快 4 倍以上。
  - API包含自动生成的API文档。

#### 5. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `57.9` · 分级 `track` · +21.0/天 (实测23h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - AI 构建者之夜 – 2026 年 11 月 9 日
  - ClickHouse ClubHouse - 亚特兰大 – 2026 年 11 月 10 日
  - AprèsKube SLC：键盘和按键 – 2026 年 11 月 11 日

#### 🖥️ 软件工程、桌面端与基础设施（匹配 146 条 · 精选 Top 5）

#### 1. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **信号指标**：热度 `84.0` · 分级 `deep_eval` · +6928.1/天 (实测23h)
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 2. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `80.3` · 分级 `deep_eval` · +114.5/天 (实测23h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 3. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **信号指标**：热度 `75.7` · 分级 `deep_eval` · +1088.2/天 (实测23h)
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：简化的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 4. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **信号指标**：热度 `74.1` · 分级 `deep_eval` · +1737.3/天 (实测23h)
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。

#### 5. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)
- **信号指标**：热度 `72.4` · 分级 `deep_eval` · +671.2/天 (实测23h)
- **概述**：让你的 AI Agent 像房间里最懒的高级开发人员一样思考。
- **核心与特点**：
  - 最好的代码是你从未编写过的代码。
  - Ponytail 5：从头开始重建。
  - 然而：98% 的风险逻辑都带有测试。

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 31 条 · 精选 Top 5）

#### 1. [Controlling and Tracing Durable Simulation Agents with OpenShell and NVIDIA NeMo Relay](https://developer.nvidia.com/blog/controlling-and-tracing-durable-simulation-agents-with-nvidia-openshell-and-nvidia-nemo-relay)
- **信号指标**：制造相关 `60` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：物理人工智能和模拟代理可以运行数小时或数天。
- **核心与特点**：
  - 考虑一个代理构建一个模拟仓库包装单元。
  - 它编写代码来安排设备…
- **工程评估**：制造 / 物理 AI 相关（60 分）。

#### 2. [How TARSBOT Is Moving Embodied AI From Demonstrations to Factory Floors](https://spectrum.ieee.org/tarsbot-embodied-ai-factory-robots)
- **信号指标**：制造相关 `83` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：在过去的几年里，“具身智能”经常通过备受瞩目的演示来讨论：人形机器人在舞台上表演，灵巧的双手操纵物体，或者……。
- **核心与特点**：特点：标签 Foundation-models, Factory-automation, Embodied-ai, Robot-evaluation。
- **工程评估**：制造 / 物理 AI 相关（83 分）。

#### 3. [Ping-Pong Robot Is a Breakthrough for Humanoids](https://spectrum.ieee.org/ping-pong-humanoid-robot)
- **信号指标**：制造相关 `53` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：第一个仅依靠机载摄像头打乒乓球的人形机器人进行了突破性演示，这可能为大幅降低人形机器人成本铺平道路……。
- **核心与特点**：特点：标签 Table-tennis, Robotics, Humanoid-robots。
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
- **概述**：Ash 通过 8 GB Jetson 驱动真正的机器人手臂，并通过模拟学习技能。
- **核心与特点**：「Ash drives a real robot arm from an 8 GB Jetson, with skills learned in simulation」高关注技术动态。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 67 | 12468 | 67 papers (5 cats) |
| `devto` | `devto` | `partial` | 28 | 983 | devops: HTTP 429 |
| `discourse_forums` | `community` | `ok` | 40 | 878 | 40 topics across 4 tech forums |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 94 | 5055 | 94 rising repos |
| `github_trending` | `github` | `ok` | 164 | 13097 | 164 repos across 13 pages |
| `hackernews` | `hackernews` | `ok` | 56 | 2958 | 56 HN stories |
| `huggingface_models` | `huggingface` | `ok` | 80 | 450 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 317 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 241 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 20 | 297 | 20 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 283 | 7063 | 283 items across 35 feeds |
| `v2ex_hot` | `v2ex` | `ok` | 26 | 1277 | 26 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
