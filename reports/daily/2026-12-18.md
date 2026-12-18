# TechPulse Radar 技术情报日报 (2026-12-18)

- **Run ID**: `20261218T062436Z`
- **基准时间 (UTC)**: `2026-12-18T06:24:36.147411+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 1046 条
- **有效公开信号**: 999 条（制造/物理AI ≥30 分: 20 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 420 条 · LLM增强 0 条 · 中文翻译 952 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-12-18 · 共收录 999 条技术动态（跨源讨论 7 条）**

- 全网热议：Skydive（跨 4 平台共 9 条） — 代表：walidboulanouar/freefall
- 增长领跑：walidboulanouar/freefall（+6692.8/天 (实测27h)） — OpenAI Skydive 的排名第一的开源替代方案。
- 全网焦点：ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF（聚合衍生×10 · 热度 95.5） — 该开源仓库在两个系列的八个版本中提供了 Qwen4-35B-A3B 的 GGUF…
- 前沿突破：COOK-E：超越单独任务，迈向长期厨房任务中的人机协作 — 当前的具体政策是否准备好与真人合作？
- 最新动态：ollama/ollama 发布 v0.40.24（发布 12-18 06:08 UTC）

> 制造业与产线聚焦：工业制造/物理 AI 高相关动态共 20 项，重点关注：TARSBOT 如何将具身智能从演示转移到工厂车间、zengxiong111/Foundation_of_Embo…、使用 NVIDIA Jetson 上的开源权重模型构建您的下一…。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [ollama/ollama 发布 v0.40.24](https://github.com/ollama/ollama/releases/tag/v0.40.24)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · 频道匹配 90 · 发布 12-18 06:08 UTC
- **概述**：MolmoWeb2 Ai2 的 molmoweb2 现在在 Ollama 本地得到支持。
- **核心与特点**：
  - 它是一个开放浏览器代理系列，有 2B、4B、9B 和 27B 大小，通过阅读屏幕截图来完成网站上的任务。
  - ollama pull molmoweb2:9b 注意：MolmoWeb2 是一个浏览器代理，通过 Ai2 的 Chrome 扩展程序运行。
  - 设置步骤位于模型主页上。
- **工程评估**：附带开源代码仓。

#### 2. [Open-source ~30 MB Go alternative to OpenAI Skydive](https://news.ycombinator.com/item?id=50947359)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 19 pts · 发布 12-18 05:30 UTC
- **概述**：开源、跨平台的 Skydive 替代方案 — 100% Go + MyGo Native GPU 实时视觉桌面导师和可控制的 AI 计算机使用伴侣，适用于 macOS 14+、Windows 10/11…。
- **核心与特点**：
  - 4 层模型工作室和配置文件：4 个一键配置文件（离线练习、本地私有、平衡混合、旗舰云）、L0/L1/L2/L3…
  - Whiteboard DSL v2 &amp; $0 GuideMode：60fps 渐进式矢量墨迹笔画、bbox 反馈 + 增量擦除（ids）、$0 本地 GuideMode &amp;…
  - MCP 2.0 和正式 Linux M4：观察第一守卫

#### 3. [Arabic ASR with NVIDIA Nemotron 3.5 Transcribe: Why the Prompt Language Matters](https://huggingface.co/blog/nvidia/nemotron-transcribe-arabic-prompts)
- **标签 / 分级 / 依据**：`视觉、多模态与语音` · `track` · 热议 · NVIDIA Nemotron · 发布 12-18 05:00 UTC
- **概述**：NVIDIA 关于 Hugging Face 的博客文章。
- **核心与特点**：
  - 如果提示已经显示“仅使用阿拉伯文字”，那么它是用英语还是阿拉伯语书写有关系吗？
  - 对于阿拉伯语转录，两者都值得测试。
  - 在 6,189 个剪辑的 SADA 测试集上，使用阿拉伯语指令时，NVIDIA Nemotron 3.5 Transcribe 的单词错误率 (WER) 降低了 19.9%。

#### 4. [Go 1.28 构建速度将提升 20%](https://oschina.net/news/504386/golang-1-28-release-notes)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `watch` · 频道匹配 60 · 发布 12-18 04:10 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 5. [5 天蹬了 140 亿 token](https://v2ex.com/t/1265638)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · V2EX 22 回复 · 发布 12-18 02:50 UTC
- **概述**：用大模型网关集中管理 ai key 还是爽，一共 反代了 3 个模型 1.
- **核心与特点**：
  - 订阅的 gpt，开了 4 个号 2.
  - 自建的 glm5.3 和 deepseek 4.1 小团队就应该这样用，方便报销管理，集中配置，每个人发一个 key 就行

#### 6. [分享一个最大化利用 ChatGPT（Codex）5 小时额度的小技巧](https://v2ex.com/t/1265635)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `watch` · V2EX 10 回复 · 发布 12-18 02:45 UTC
- **概述**：ChatGPT（Codex）的 5 小时额度重置机制，是从你第一次开始使用才计算倒计时的。
- **核心与特点**：
  - 如果一直闲置不用，重置时间就会一直停在 5 小时。
  - 这样一来，等你真正要跑大任务时，额度很快见底，接着就只能干等 5 小时。

#### 7. [一觉醒来，全公司的账号全部被封.....](https://v2ex.com/t/1265609)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · V2EX 76 回复 · 发布 12-18 01:50 UTC
- **概述**：一觉醒来，全公司的账号全部被封…..
- **核心与特点**：
  - 涉及方向：claude

#### 8. [chatgpt 把 codex 和 chat 合并之后，额度掉的飞快。应该是出现问题了](https://v2ex.com/t/1265604)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · V2EX 29 回复 · 发布 12-18 01:41 UTC
- **概述**：早上我让 codex 看一下 ds 写的代码，review 一下，结果一下就干了 5 小时的 30%额度。
- **核心与特点**：
  - 太恐怖了。
  - 出现的问题修复一下，结果直接 5 小时见底。

#### 9. [🔥Jync v2.7.5 · IoTDB 接入、ETL 工作流与 CDC 加固](https://oschina.net/news/504379)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索` · `watch` · 频道匹配 30 · 发布 12-18 01:26 UTC
- **概述**：OSCHINA.NET 是面向开发者的开源与 AI 生态社区。
- **核心与特点**：
  - 我们倡导开源协作，以内容为核心，并以 AI 提升知识的获取与创作效率，围绕智库、造物与交流形成实践闭环，让开发者在同一生态中发现项目、应用方案并与社区共建。

#### 10. [gpt 咋在今天重置了](https://v2ex.com/t/1265596)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · V2EX 36 回复 · 发布 12-18 01:22 UTC
- **概述**：我的自然重置日是在周六，本来计划好工作日每天用 20%额度，刚才发现额度被重置了，本来留给今天的额度还没开始用，这提前一天重置有啥意义，打乱工作计划还吞额度。
- **核心与特点**：
  - 涉及方向：openai

#### 11. [Quoting Gilad Edelman](https://simonwillison.net/2026/Dec/18/gilad-edelman)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `watch` · 频道匹配 53 · 发布 12-18 00:27 UTC
- **概述**：这里的受害者是那些不作弊的作家，他们以老式的方式选择自己的文字——也就是说，以痛苦的情感成本——然后把它们写下来，一个……。
- **核心与特点**：
  - 受害者也是读者，他们相信期刊和出版社的把关人会表现出真正的文学品味。
  - 当然，受害者也包括文学机构本身，他们可能会发现，读者的信任一旦受到破坏，就不会那么糟糕了……

#### 12. [科技爱好者周刊（第 424 期）：Awesome 仓库不再 awesome](http://ruanyifeng.com/blog/2026/12/weekly-issue-424.html)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 30 · 发布 12-18 00:12 UTC
- **概述**：这里记录每周值得分享的科技内容，周五发布。
- **核心与特点**：
  - 本杂志 开源，欢迎 投稿。
  - 另有 《谁在招人》 服务，发布程序员招聘信息。
  - 合作请 邮件联系 （yifeng.ruan@gmail.com）。

#### 13. [microsoft/playwright 发布 v1.66.1](https://github.com/microsoft/playwright/releases/tag/v1.66.1)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 60 · 发布 12-18 00:10 UTC
- **概述**：\[Bug\]：macOS 上的 WebKit：navigator.language 与某些语言环境的 Accept-Language 不匹配（ja-JP 变为 ja） feat(firefox): roll to r1587 feat(firefox): roll to r1588…。
- **核心与特点**：特点：关联代码仓 microsoft/playwright。
- **工程评估**：附带开源代码仓。

#### 14. [astral-sh/uv 发布 0.14.0](https://github.com/astral-sh/uv/releases/tag/0.14.0)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `watch` · 频道匹配 45 · 发布 12-17 22:59 UTC
- **概述**：随着 uv 的成熟，我们越来越注重使其行为一致且可预测。
- **核心与特点**：
  - 自从我们在 10 月份发布 uv 0.13.0 以来，我们已经积累了许多提高正确性、安全性和可重复性的更改。
  - 通过这个版本，我们还实现了我们的长期目标，即使 uv 的缓存内容寻址，这可以显着节省空间……
  - 与之前的版本一样，我们已将其中许多更改标记为超出了高度的谨慎。
- **工程评估**：附带开源代码仓。

#### 15. [Show HN: Kitten Red – compression ratios close to zlib -9, LZ4-like decode speed](https://news.ycombinator.com/item?id=50944081)
- **标签 / 分级 / 依据**：`全网趋势` · `watch` · HN 65 pts · 发布 12-17 22:46 UTC
- **概述**：C99 中的字节对齐、SIMD 友好的 LZSS 无损数据压缩库，压缩率接近。
- **核心与特点**：
  - Gemini 3.8 Flash重写了我原来用过的手写惰性匹配压缩器
  - Claude Opus 5.5 在字节流中实现了未压缩的数据块，修复了一些错误并
  - level 9 输出比 zlib -9 小约 1.5%，解压速度为 5.1 GB/s，大约快 10 倍

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 27,168 · +6692.8/天 (实测27h)
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 2. [stablyai/orca](https://github.com/stablyai/orca)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 192,734 · +2965.4/天 (实测27h)
- **概述**：Orca 允许您使用自己的订阅编排运行多个编程 Agent（例如 Claude Code、Grok、Agy、Codex）。
- **核心与特点**：
  - 可在桌面、移动和远程运行时使用。
  - Agent IDE 内置自动化 Bot。
  - 使用情况和账户：查看您已使用的 Agent 额度上限以及重置时间，并无需注销即可切换账户。

#### 3. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `deep_eval` · ★ 5,054 · +1624.0/天 (实测27h)
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。

#### 4. [Ray-lea/Argus](https://github.com/Ray-lea/Argus)
- **标签 / 分级 / 依据**：`软件工程、桌面端与基础设施` · `deep_eval` · ★ 24,889 · +1484.5/天 (实测27h)
- **概述**：快速、现代、信息丰富的 Windows 任务管理器。
- **核心与特点**：
  - AI 访问：本机的 AI 客户端可通过 MCP 只读查询进程、性能、历史记录、服务与启动项，默认关闭
  - 隐私策略（Privacy policy）。 说明默认开启的更新检查、代理回退、按需下载 PawnIO、主动反馈及第三方服务的数据处理。
  - 外观与语言 Mica 材质，跟随系统强调色与深浅主题； · 支持 14 种界面语言

#### 5. [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 31,573 · +1302.2/天 (实测30h)
- **概述**：用于 AI Agent 的 1.2 MB 纯 Rust 3D 建模引擎，无头 Blender 的独立替代品。
- **核心与特点**：
  - B-rep 建模、CLI 和 MCP 服务器
  - 导出装配体：使用 CLI 或 MCP 将两个命名零件保留在一个 GLB 中。
  - 使用units(&quot;mm&quot;)（或sculta eval --unit mm；默认米）声明您的模型单位，.3mf/.step 携带它，.glb 缩放为米。
- **工程评估**：GPL-3.0 协议，商业集成需进程隔离。

#### 6. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 351,153 · +1211.9/天 (实测27h)
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 7. [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 72,793 · +1166.0/天 (实测27h)
- **概述**：从氛围编码到 Agent 工程。
- **核心与特点**：
  - 练习使Claude变得完美
  - Andrej Karpathy（OpenAI 创始成员）工作流程
  - Peter Steinberger（OpenClaw 的创建者）工作流程

#### 8. [SirilLM/siri-llm](https://github.com/SirilLM/siri-llm)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `track` · ★ 1,744 · +1157.0/天 (实测27h)
- **概述**：Siri 大模型：把 Siri 的通用问答和画图改成你自己的大模型。
- **核心与特点**：
  - @shine1973：提交了 DeepSeek 联网搜索和来源引用卡片的实现。
  - @flipped0119：提交了中转的 Responses 格式、Responses 与 Claude 格式的联网搜索，以及 gpt-image 画图默认 JPEG，并在自己的中转上测试。
  - @find-deer-by-dust：在 Shadowrocket 2.2.93、iOS 27.3 的真机上测试了各项功能，并反馈了账号名刷新和更新模块后失效的问题。

#### 9. [openai/plugins](https://github.com/openai/plugins)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 11,535 · +1132.7/天 (实测27h)
- **概述**：该开源仓库包含 Codex 插件示例的精选集合。
- **核心与特点**：
  - 用于 Expo 和 React Native 应用程序、SDK 升级、EAS 工作流程和 Codex Run 操作的插件/expo
  - plugins/netlify、plugins/remotion 和 plugins/google-slides 用于其他公共技能和 MCP 支持的插件包
  - 用于 use_figma、Code to Canvas、Code Connect 和设计系统规则的插件/figma

#### 10. [morluto/rea](https://github.com/morluto/rea)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 503,196 · +1113.6/天 (实测30h)
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 11. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 2,460 · +1035.5/天 (实测27h)
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：轻松的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 12. [pingdotgg/t3code](https://github.com/pingdotgg/t3code)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 104,205 · +989.7/天 (实测27h)
- **概述**：从任何计算机或手机控制 Claude Code、Codex 等的最佳方式。
- **核心与特点**：
  - 用于编程 Agent 的开源控制平面。
  - 远程就绪。在任何机器上运行 Agent。通过本地网络、Tailscale 或 T3 Connect 进行连接。
  - 您的订阅。 T3 Code 不转售Token。它会驱动您已登录的代理。

#### 13. [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash)
- **标签 / 分级 / 依据**：`端侧大模型与本地推理 / 基础大模型与推理 / 机器学习与科学智能` · `track` · ★ 4,187 · +942.9/天 (实测27h)
- **概述**：ACE Music V1 Flash：在您自己的计算机上将整首歌曲文本化，传输速度比播放速度快。
- **核心与特点**：
  - 循环 2B 语言模型、DiT 和用于 MLX、PyTorch/vLLM 和 C++ 的音频解码器。
  - Loop 是您生成 SOTA 音乐所需的一切
  - 在WildSongBench上，Flash拥有所有开源权重模型中最快的首音频和最高的综合指数：83.28，平均质量…

#### 14. [azakhary/humanoit](https://github.com/azakhary/humanoit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 1,764 · +861.9/天 (实测27h)
- **概述**：开源 3D 角色编辑器，用于身体和面部雕刻、基于发丝的头发修饰、服装设计和动画。
- **核心与特点**：
  - 在浏览器中对 3D 角色进行造型、装扮和动画处理。
  - 使用 npm run test:public 在没有字符文件的情况下进行测试。使用本地包对全套套件运行 npm test。
  - 使用浏览器和 MCP 指南托管编辑器或连接助手。配套指南涵盖本机工具和硬件支持。

#### 15. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 109,757 · +859.2/天 (实测27h)
- **概述**：开源 AI 视频编辑器：创建、编辑、重制。
- **核心与特点**：
  - 编写 HTML，渲染 MP4 · 作者：HeyGen
  - HTML 原生：使用 HTML、CSS 和 JavaScript 以编程方式制作视频；合成是具有数据属性的 HTML 文件。

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 2474 likes · 聚合衍生×10 · 热度 95.5
- **概述**：该开源仓库在两个系列的八个版本中提供了 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 端侧大模型与本地推理` · `deep_eval` · ♥ 3666 likes · 聚合衍生×4 · 热度 93.5
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理 / 视觉、多模态与语音` · `deep_eval` · ★ 84,526 · 热度 86.3
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 4. [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / AI Agent 与 AI 编程工程` · `deep_eval` · ♥ 699 likes · 聚合衍生×3 · 热度 85.0
- **概述**：Swift Qwen4-35B-A3B 是 UkisAI Qwen4-35B-A3B 的推理高效衍生品。
- **核心与特点**：
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - 注意：Qwen 使用完整的 1M 令牌上下文窗口在代理任务上对 Qwen4-35B-A3B 进行了基准测试。
- **工程评估**：已聚合 3 个同源量化变体。

#### 5. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 27,168 · 热度 84.2
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 6. [Cloudflare/clef-2](https://huggingface.co/Cloudflare/clef-2)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音` · `deep_eval` · ♥ 524 likes · 热度 82.1
- **概述**：Clef-2 是一个多模态决策模型。
- **核心与特点**：
  - 骨干网：BF16 中的 Qwen/Qwen4-35B-A3B，包括其视觉编码器。
  - 联合模式头：一个变压器头，读取主干的最终隐藏状态并对所有问题的选项进行联合评分。
  - 输出：每个允许的选项一个 logit。对每个问题应用 softmax 来获取概率。

#### 7. [Goodbye Electron: Native desktop and web on Rune](https://news.ycombinator.com/item?id=50936753)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 888 pts · 热度 82.0
- **概述**：Windows 任务管理器中速度提升高达 100 倍，CPU 占用量低至 40 MB / 90 MB GPU，安装程序体积减少高达 40%。
- **核心与特点**：
  - 我们放弃了 Electron，转而使用带有流体的 Rust on Rune……
  - 在选项卡模式下，将任何选项卡从条带拉入其自己的窗口或将其放入另一个窗口。
  - 从撤消 toast 恢复关闭的窗口，并使用 Cmd/Ctrl+Shift+T 重新打开关闭的草稿选项卡（带附件）长达 7 天。 #70567

#### 8. [nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- **标签 / 分级 / 依据**：`基础大模型与推理` · `deep_eval` · ♥ 377 likes · 聚合衍生×1 · 热度 78.8
- **概述**：Qwen4-35B-A3B，未经审查，打磨并修复了模型的细节短板。
- **核心与特点**：
  - Tool-Eval-Bench 从 87.0% 上升到 91.7%，并且在所有三轮运行中 1.4 都超过了 1.3。
  - 在高度努力的情况下，在相似的准确度下，它使用的标记数量减少了 13%，因此答案会更快到达。
  - 知识。 MMLU从77.7%上升到81.3%。拒绝率保持在 0.2%，unboundBench 的截止数减少了一半，从 1,200 份中的 32 份减少到 16 份。
- **工程评估**：已聚合 1 个同源量化变体。

#### 9. [ollama/ollama](https://github.com/ollama/ollama)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `deep_eval` · ★ 190,554 · rss +0 pts · 共振×2 · 热度 77.6
- **概述**：启动并运行 Inkling、Kimi、GLM、MiniMax、DeepSeek、gpt-oss、Qwen、Gemma 和其他模型。
- **核心与特点**：
  - 开始使用开源权重模型进行构建。
  - LiteLLM - 适用于 100 多家 LLM 提供商的统一 API
  - MindsDB - 将 Ollama 与 200 多个数据平台连接
- **工程评估**：跨 2 个平台讨论。

#### 10. [huggingface/transformers](https://github.com/huggingface/transformers)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 视觉、多模态与语音 / 机器学习与科学智能` · `deep_eval` · ★ 169,992 · rss +0 pts · 共振×2 · 热度 77.0
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 11. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 2,460 · 热度 76.0
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：轻松的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 12. [morluto/rea](https://github.com/morluto/rea)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 503,196 · 热度 76.0
- **概述**：对任何事物进行逆向工程，重新构想一切。
- **核心与特点**：
  - RE 从应用程序行为到本机二进制文件的任何内容。
  - 查看您喜欢的功能。
  - 代理的练习环境。构建已记录网络的本地副本

#### 13. [mattpocock/skills](https://github.com/mattpocock/skills)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 351,153 · 热度 75.2
- **概述**：软件工程基础知识比以往任何时候都更加重要。
- **核心与特点**：
  - 直接来自 my.agents 目录
  - 询问您想要使用哪个问题跟踪器（GitHub、GitLab、本地文件或您描述的任何其他内容）
  - Grill-me、grill-with-docs、triage、wayfinder 和 Improve-codebase-architecture 背后的可重用采访原语。

#### 14. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `deep_eval` · ★ 339,951 · 热度 75.0
- **概述**：有效的 Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 完成开发分支 - 合并/PR 决策工作流程
  - 从本地检出安装
  - 系统调试 - 4 阶段根本原因流程（包括根本原因追踪、深度防御、基于条件的等待技术）

#### 15. [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- **标签 / 分级 / 依据**：`基础大模型与推理 / 端侧大模型与本地推理` · `track` · ♥ 986 likes · 热度 74.9
- **概述**：Mistral 5 Nano Preview 是 NemoChonk 系列的一部分，在专家混合包中与其他开源前沿模型的前沿性能相匹配，总大小为 95.2B…。
- **核心与特点**：
  - 专家混合架构，具有 72 个子层、512 个路由专家（前 10 名）以及共享专家、快捷 MoE、多 Token预测…
  - 仅 6.7B 激活参数的前沿级智能，可在大批量时保持较低的推理成本。
  - GPU 占用空间小：在一台 H100 或 H200 上运行。

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in Long-Horizon Kitchen Tasks](https://arxiv.org/abs/2612.27404)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / 视觉、多模态与语音 / 基础大模型与推理` · `track` · ▲ 34 upvotes · E1_research_paper · 🏭 制造 `38`
- **概述**：当前的具体政策是否准备好与真人合作？
- **核心与特点**：
  - 虽然可靠的人机协作 (HRC) 需要对机器人操作、规划、通信和延迟进行联合评估……
  - 我们推出 COOK-E（协作开放式厨房评估），这是一个 HRC 基准，包含五个长期厨房任务，旨在捕捉…
  - 对前沿通才体现代理的评估，包括 GPT-6 Astra、Gemini 4 Argon、Claude Opus 5.5 和 Claude Fable 5.2…
- **工程评估**：附带开源代码仓。

#### 2. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 27,168 · E2_early_breakout
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 3. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 软件工程、桌面端与基础设施 / 基础大模型与推理` · `horizon` · ★ 5,907 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 调用轮次 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响原生界面或代码 Diff。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件
  - 它将批量本地 MCP 工具与 Antigravity 本地允许的 read_file 相结合（~7 毫秒，46 KB/调用内联，零远程检查）

#### 4. [RoboForcing: Streaming Action-Conditioned World Models across Embodiments](https://arxiv.org/abs/2612.28590)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 基础大模型与推理 / 工业制造、产线互联与物理 AI` · `horizon` · ▲ 1 upvotes · E1_research_paper · 🏭 制造 `38`
- **概述**：动作条件视频世界模型提供了一种有前途的方法来模拟身体智能的物理交互。
- **核心与特点**：
  - 为了支持政策学习、评估和规划等应用，这些模型需要从不同的物理来源学习……
  - 我们在 7,227 小时内训练了一个混合专家 (MoE) 扩散变压器，总参数为 30B，每个 Token有 2.9B 激活参数……
  - 我们评估人类和机器人交互的视频预测，并在以自我为中心的人类视频基准上测量动作可控性。

#### 5. [EgoCraft: A Recipe for Turning Human Experience into Robot Skills](https://arxiv.org/abs/2612.29351)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI` · `horizon` · 频道匹配 100 · E1_research_paper · 🏭 制造 `45`
- **概述**：以自我为中心的人类视频大规模捕捉日常操作，为机器人策略学习提供多样化的交互和环境背景。
- **核心与特点**：
  - 然而，与机器人遥操作数据不同，它们缺乏可靠的动作标签，并且在视觉视角和末端执行器运动学方面存在差异。
  - 首先，我们设计了一个自动化数据处理管道，它将原始录音转换为涵盖……的综合训练语料库。
  - 在此管道的基础上，我们推出了 EgoCraft，这是一种视觉-语言-动作 (VLA) 模型，经过超过 100,000 小时的以自我为中心的人类预训练……

#### 6. [SteelmanLabs/Dexter-1-0.8B](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `deep_eval` · ♥ 638 likes · E2_early_breakout
- **概述**：Dexter-1 旨在成为 面向 LLM 规划器的 GUI 执行模型，但也可以单独使用。
- **核心与特点**：
  - 代码：Steelman-Labs/dexter 包含服务器、客户端和 MCP。
  - 基础模型：Hcompany/Holo-3.1-0.8B，基于Qwen 3.5 0.8B构建。
  - 最新的屏幕帧和 200 毫秒前的帧

#### 7. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理 / 软件工程、桌面端与基础设施` · `deep_eval` · ★ 2,460 · E2_early_breakout
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：轻松的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 8. [Pelican-Sim 2.0: A Unified World Model Simulator for Open-World Embodied Interaction](https://arxiv.org/abs/2612.28983)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程` · `horizon` · ▲ 9 upvotes · E1_research_paper · 🏭 制造 `30`
- **概述**：Pelican-Sim 2.0 是一个统一的世界模型模拟器，可使用可组合的动作视频…。
- **核心与特点**：特点：标签 embodied intelligence, generative world models, composable control, heterogeneous supervision，关联代码仓 open-x-humanoid/pelican-sim2.0。
- **工程评估**：附带开源代码仓。

#### 9. [REINFORCE-K: Stable Asynchronous RL with KL-Regularized Importance Sampling](https://arxiv.org/abs/2612.27713)
- **标签 / 分级 / 依据**：`基础大模型与推理 / AI Agent 与 AI 编程工程 / 机器学习与科学智能` · `horizon` · ▲ 6 upvotes · E1_research_paper
- **概述**：异步强化学习 (RL) 让语言模型在其 rollout 仍在生成的同时继续学习，但代价是不匹配：rollout 引擎和学习器为……分配不同的概率。
- **核心与特点**：
  - 诸如掩模和剪裁之类的常见校正通过放弃精确性来购买稳定性，而训练器推理不变性（TII）则保持重要性……
  - 我们提出了 REINFORCE-K，这是一种更简单的方法：它保持未裁剪的 IS 并添加一个损失项，即使学习器保持接近的前向 KL 惩罚……
  - 在真实软件环境中的长期工具调用代理上，这是一项比推理困难得多的任务，REINFORCE-K 给出了最佳的保留结果……

#### 10. [PLAMI: Efficient Robot Agents for Long-Horizon Manipulation](https://arxiv.org/abs/2612.19034)
- **标签 / 分级 / 依据**：`工业制造、产线互联与物理 AI / AI Agent 与 AI 编程工程` · `horizon` · ▲ 6 upvotes · E1_research_paper
- **概述**：PLAMI 是一个 Agent 框架，它通过冻结的视觉-语言-动作策略进行规划、监控和干预，以提高长程(Long-Horizon)机器人任务的成功率，同时降低推理成本。
- **核心与特点**：特点：标签 vision-language-action models, VLA policy, frozen policy, long-horizon reasoning，关联代码仓 sarapieri/plami。
- **工程评估**：附带开源代码仓。

#### 11. [gogoymh/ontology-anything](https://github.com/gogoymh/ontology-anything)
- **标签 / 分级 / 依据**：`数据工程、数据库与知识检索 / AI Agent 与 AI 编程工程 / 视觉、多模态与语音` · `horizon` · ★ 1,195 · E2_early_breakout
- **概述**：将任何数据（文本、PDF、Office、HWP、图像、音频、视频）转换为经过验证、基于模式且具有来源的本体。
- **核心与特点**：
  - 无状态 Rust CLI、HTTP 和 gRPC 引擎。
  - 文本、文档、图像、音频和视频成为基于模式的实体和关系
  - 从 auto-ontology-mcp 或 Meta Ontology Lean 导出的模式

#### 12. [Dataset as Policy: Generalizing Dexterity through Agentic Composition](https://arxiv.org/abs/2612.14378)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 工业制造、产线互联与物理 AI` · `horizon` · ▲ 1 upvotes · E1_research_paper
- **概述**：模仿学习为多指机器人手带来了精细的操作，但每个新的物体、场景或任务仍然需要新的远程操作演示和进一步的培训。
- **核心与特点**：
  - 基于大型语言模型构建的编程 Agent 在没有机器人数据的情况下遵循新指令，但它们很难产生接触丰富的手指……
  - 我们将数据集作为策略（DaP），其中编程 Agent 将人类演示中的接触动作改编并组合成新的程序……
  - 我们将两个 22-DoF 触觉手在手与物体接触变化时的公共 300 小时远程操作数据集分割成接触片段，简短…

#### 13. [mirabase/mirabase](https://github.com/mirabase/mirabase)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 数据工程、数据库与知识检索 / 基础大模型与推理` · `horizon` · ★ 513 · E2_early_breakout
- **概述**：Mirabase 是您为代理提供更好上下文所需的一切：一个用于版本化文件的开源引擎、知识库、长期记忆和上下文…。
- **核心与特点**：
  - 文件输入，内存输出：人和 AI Agent 在一个地方共享文件、知识和内存，每个代理都可以获得精确的上下文。
  - 该 API 是 1.0 之前的版本，并且可以在次要版本之间进行更改 (docs/versioning.md)。
  - 一次调用会在令牌预算内返回任务所需的段落和记忆及其来源：在 LoCoMo 测试中，输入 Token减少了 82%…

#### 14. [MassLab-SII/WorldAAKit](https://github.com/MassLab-SII/WorldAAKit)
- **标签 / 分级 / 依据**：`视觉、多模态与语音 / 工业制造、产线互联与物理 AI / 机器学习与科学智能` · `horizon` · ★ 294 · E2_early_breakout · 🏭 制造 `38`
- **概述**：WorldAA 针对世界模型的统一评估工具包，涵盖视觉理解、视频生成、交互式世界响应和机器人控制。
- **核心与特点**：
  - WorldAAKit 是实现 WorldAA（世界人工分析）的开源评估工具包 - 一个表征世界的统一框架…
  - 闭环评估通过基准测试的推出来驱动模拟器。
  - 如果模型实现了至少一个被基准测试接受的协议，则可以评估该组合。

#### 15. [nexu-io/opengame](https://github.com/nexu-io/opengame)
- **标签 / 分级 / 依据**：`AI Agent 与 AI 编程工程 / 基础大模型与推理` · `horizon` · ★ 7,158 · E2_early_breakout
- **概述**：超级游戏代理 — 推出您的第一款价值 10 万美元的 AI 游戏。
- **核心与特点**：
  - Unity 和 Unreal 适用于 20 多个编程 Agent（Claude Code、Codex、DeepSeek）以及 100 多个病毒游戏可供重新混合。
  - 将 3D 和迷你游戏发布到 TapTap、微信、抖音、Telegram 和 itch.io，并将可玩广告发布到 9 个网络（AppLovin、Meta、TikTok 等）。
  - 我们还感谢更广泛的开源生态系统为我们的堆栈提供支持：Puppeteer 和 Chrome for Test、FFmpeg、Dockview、CodeMirror 6、Lexical…

## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）

### AI 模型与智能体

#### 🧠 基础大模型与推理（匹配 287 条 · 精选 Top 5）

#### 1. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +90.0/天 (实测27h)
- **概述**：该开源仓库在两个系列的八个版本中提供了 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +319.4/天 (实测27h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- **信号指标**：热度 `88.4` · 分级 `deep_eval` · +45.0/天 (实测27h)
- **概述**：Basalt 的模型文件，这是 NVIDIA Blackwell GPU 的本地推理引擎 (sm_120)。
- **核心与特点**：
  - 上下文：最多 1,048,576 Token（--max-context，默认 8,192）； --kv int8 缩小缓存。
  - 图像和视频：图像最多 16,384 个合并令牌，视频默认为 12,288 个（--video-max-tokens 最多 262,144 个）。
  - 卡牌：布莱克威尔卡一张； 16 GB 卡将剩余的专家保存在 RAM 中。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 4. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.3` · 分级 `deep_eval` · +117.0/天 (实测27h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 5. [nokeepai/Qwen4-35B-A3B-Unbound-GGUF](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF)
- **信号指标**：热度 `85.2` · 分级 `deep_eval` · +36.0/天 (实测27h)
- **概述**：从 llama.cpp 的 Q4_K_M 开始。
- **核心与特点**：
  - 愿景 — 下载 BF16 或 Q8_0 并添加 --mmproj，后跟其本地路径。两台投影机均匹配 1.3。
  - 从这里开始 — Q4_K_M 总计 37.31 GB，其中主文件为 23.23 GB。
  - 下载量较小 — IQ4_XS 为 32.23 GB。最小的一对是 IQ2_M，容量为 25.52 GB。

#### 🤖 AI Agent 与 AI 编程工程（匹配 270 条 · 精选 Top 5）

#### 1. [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- **信号指标**：热度 `85.0` · 分级 `deep_eval` · +57.6/天 (实测27h)
- **概述**：Swift Qwen4-35B-A3B 是 UkisAI Qwen4-35B-A3B 的推理高效衍生品。
- **核心与特点**：
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - 注意：Qwen 使用完整的 1M 令牌上下文窗口在代理任务上对 Qwen4-35B-A3B 进行了基准测试。
- **工程评估**：已聚合 3 个同源量化变体。

#### 2. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **信号指标**：热度 `84.2` · 分级 `deep_eval` · +6692.8/天 (实测27h)
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 3. [ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `82.2` · 分级 `deep_eval` · +39.6/天 (实测27h)
- **概述**：Swift Qwen4-35B-A3B 的紧凑、混合精度 GGUF 量化，基于 ISTA-DASLab 的 GSQ-RCO 版本的每个张量分配和未更改的 GSQ-RCO 张量而构建。
- **核心与特点**：
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - 注意：Qwen 使用完整的 1M 令牌上下文窗口在代理任务上对 Qwen4-35B-A3B 进行了基准测试。
  - 分片 1 (-00001-of-00002.gguf) — 混合精度 GSQ-RCO 模型权重 (13.39–16.61 GB)。
- **工程评估**：已聚合 2 个同源量化变体。

#### 4. [banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF)
- **信号指标**：热度 `80.6` · 分级 `deep_eval` · +77.4/天 (实测27h)
- **概述**：《神鬼寓言 5》的编码和调试工作流程被提炼为本地 35B-A3B MoE — 每个 Token仅 3B 激活参数。
- **核心与特点**：
  - 包括原始 BF16 LoRA。 adapter_bf16.safetensors 允许您将此摘要合并到您自己的 Qwen4-35B-A3B 构建中。
  - 总共 35B，活跃 3B。专家混合架构 — 将专家保留在系统 RAM (--n-cpu-moe) 中，甚至可以在 8 GB 笔记本电脑 GPU 上运行。
  - 《神鬼寓言 5》本地编码风格。提炼出《神鬼寓言 5》的编码和调试轨迹：阅读问题、推理、修复、解释。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 5. [ukisai/Swift-Qwen4-35B-A3B-Basalt](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt)
- **信号指标**：热度 `77.6` · 分级 `deep_eval` · +26.1/天 (实测27h)
- **概述**：Swift Qwen4-35B-A3B 是 UkisAI Qwen4-35B-A3B 的推理高效衍生品。
- **核心与特点**：
  - Swift-Qwen4-35B-A3B-MXFP8.basalt (Basalt 0.7.2+)：用于较大 VRAM 卡的 8 位包（96 GB 卡可容纳每个专家）。
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - Swift-Qwen4-35B-A3B-NVFP4.basalt (Basalt 0.7.0+)：校准超过 2,600 个对话/174 万 Token（HuggingFaceTB/smoltalk、非英语…
- **工程评估**：已聚合 2 个同源量化变体。

#### 👁️ 视觉、多模态与语音（匹配 141 条 · 精选 Top 5）

#### 1. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +90.0/天 (实测27h)
- **概述**：该开源仓库在两个系列的八个版本中提供了 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +319.4/天 (实测27h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.3` · 分级 `deep_eval` · +117.0/天 (实测27h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 4. [nokeepai/Qwen4-35B-A3B-Unbound-GGUF](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF)
- **信号指标**：热度 `85.2` · 分级 `deep_eval` · +36.0/天 (实测27h)
- **概述**：从 llama.cpp 的 Q4_K_M 开始。
- **核心与特点**：
  - 愿景 — 下载 BF16 或 Q8_0 并添加 --mmproj，后跟其本地路径。两台投影机均匹配 1.3。
  - 从这里开始 — Q4_K_M 总计 37.31 GB，其中主文件为 23.23 GB。
  - 下载量较小 — IQ4_XS 为 32.23 GB。最小的一对是 IQ2_M，容量为 25.52 GB。

#### 5. [ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- **信号指标**：热度 `85.0` · 分级 `deep_eval` · +57.6/天 (实测27h)
- **概述**：Swift Qwen4-35B-A3B 是 UkisAI Qwen4-35B-A3B 的推理高效衍生品。
- **核心与特点**：
  - 我们认为这对于本地使用来说不切实际，因此我们以大多数人实际上可以运行的代币预算运行这两个模型：200,000 Token……
  - 注意：Qwen 使用完整的 1M 令牌上下文窗口在代理任务上对 Qwen4-35B-A3B 进行了基准测试。
- **工程评估**：已聚合 3 个同源量化变体。

#### 📊 机器学习与科学智能（匹配 86 条 · 精选 Top 5）

#### 1. [huggingface/transformers](https://github.com/huggingface/transformers)
- **信号指标**：热度 `77.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：Transformers：文本、视觉、音频和多模态模型中最先进的机器学习模型的模型定义框架，用于推理和训练。
- **核心与特点**：
  - 管道：预处理输入，运行模型，并对具有一个类的任务的输出进行后处理。
  - 与模型聊天：在终端中使用 Transformers Chat 开始聊天，或将聊天历史记录传递到管道。
  - Serve CLI：使用变压器服务启动与 OpenAI SDK 兼容的本地服务器。
- **工程评估**：跨 2 个平台讨论。

#### 2. [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +61.2/天 (实测27h)
- **概述**：开源权重模型，用于文本生成与指令推理。
- **核心与特点**：
  - 运行框架 / SDK：transformers
  - 关键能力标签：transformers, llama, text generation, facebook

#### 3. [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm)
- **信号指标**：热度 `73.1` · 分级 `track` · 增速待积累 (unknown)
- **概述**：采用纯 x86-64 NASM 和手工组装的 NVIDIA Ampere SASS 编写的自我进化的 Ring-0 AI 操作系统和 GPU 推理引擎。
- **核心与特点**：
  - 裸机 UEFI Ring-0 自进化 AI 操作系统，在纯 x86-64 NASM 和 SM86 SASS 中的单个 RTX 3090 上运行 Qwen4-35B-A3B（150 tok/s，22 中 64K ctx）
  - 内置 Tiny C 编译器和 RAM-FS：编译标准 C 子集（canvas API）
  - 交互式操作系统控件、斜杠命令和模型工具（在 00-engine/baremetal/os/ 中验证）

#### 4. [f/prompts.chat](https://github.com/f/prompts.chat)
- **信号指标**：热度 `65.3` · 分级 `track` · 增速待积累 (unknown)
- **概述**：全球最大的人工智能开源提示库。
- **核心与特点**：
  - 分享、发现并收集社区中的提示。
  - 免费和开源——为您的组织自行托管，并具有完全的隐私。
  - 提示内容和数据（prompts.csv、PROMPTS.md、用户提交的提示）专用于 CC0 1.0 Universal 下的公共领域。

#### 5. [weightspacelabs/theta-3B](https://huggingface.co/weightspacelabs/theta-3B)
- **信号指标**：热度 `63.9` · 分级 `track` · +23.4/天 (实测27h)
- **概述**：Theta 3B 是神经网络基础模型 Theta 的 3B 参数检查点。
- **核心与特点**：
  - 其最大的检查点是一个 3B 参数变压器，它在 50,000 个开源权重模型上进行了训练，这些模型是从超过 320 万个模型中挑选出来的……
  - 今天的神经网络从文本、图像或代码中学习。
  - Theta 通过直接编码和解码模型权重来向网络本身学习。

### 算力、数据与工程

#### ⚡ 端侧大模型与本地推理（匹配 130 条 · 精选 Top 5）

#### 1. [ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- **信号指标**：热度 `95.5` · 分级 `deep_eval` · +90.0/天 (实测27h)
- **概述**：该开源仓库在两个系列的八个版本中提供了 Qwen4-35B-A3B 的 GGUF 量化。
- **核心与特点**：
  - token_embd.weight（248,320 x 2048 权重，1.02 GB）在每个构建中存储在 BF16 中，它在发布的检查点中具有的精度。
  - ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf 在 Q8_0 (21.76 GB) 上保存相同的表。
  - 量化嵌入将使下载量减少约 0.7 GB，并且没有 VRAM，因此我们保持精确，第一层接收…
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 2. [deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- **信号指标**：热度 `93.5` · 分级 `deep_eval` · +319.4/天 (实测27h)
- **概述**：DeepSeek-V4.1-Flash-1214 是基于 DeepSeek-V4.1-Flash 和 DeepSeek-V4.1-Flash-1017 构建的升级版本，系统地解决了早期版本的关键限制。
- **核心与特点**：
  - THU-ResearchMath 是清华大学的私人基准测试，包含 65 个研究级数学问题。
  - 在我们的基准测试中，DeepSeek-V4.1-Flash-1214 的整体性能与开源模型相当，大小是其大小的几倍，尽管它…
  - 在 OSWorld V2.1 上，标有 * 的分数是在官方离线子集（没有互联网访问的 82 个任务）上评估的，以防止模型…
- **工程评估**：已聚合 4 个同源量化变体。

#### 3. [jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- **信号指标**：热度 `88.4` · 分级 `deep_eval` · +45.0/天 (实测27h)
- **概述**：Basalt 的模型文件，这是 NVIDIA Blackwell GPU 的本地推理引擎 (sm_120)。
- **核心与特点**：
  - 上下文：最多 1,048,576 Token（--max-context，默认 8,192）； --kv int8 缩小缓存。
  - 图像和视频：图像最多 16,384 个合并令牌，视频默认为 12,288 个（--video-max-tokens 最多 262,144 个）。
  - 卡牌：布莱克威尔卡一张； 16 GB 卡将剩余的专家保存在 RAM 中。
- **工程评估**：第三方社区量化版，落地前请核验校验和 · 已聚合 10 个同源量化变体。

#### 4. [unslothai/unsloth](https://github.com/unslothai/unsloth)
- **信号指标**：热度 `86.3` · 分级 `deep_eval` · +117.0/天 (实测27h)
- **概述**：在本地运行和训练大语言模型(LLM)和扩散模型。
- **核心与特点**：
  - 支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等。
  - 完整支持：支持强化学习、LoRA、QLoRA、全面微调、预训练、RL、GRPO、DPO、FP8。
  - 我们支持多 GPU 设置、NVIDIA、AMD、Intel GPU、CPU 和 Vulkan 后端。

#### 5. [nokeepai/Qwen4-35B-A3B-Unbound-GGUF](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF)
- **信号指标**：热度 `85.2` · 分级 `deep_eval` · +36.0/天 (实测27h)
- **概述**：从 llama.cpp 的 Q4_K_M 开始。
- **核心与特点**：
  - 愿景 — 下载 BF16 或 Q8_0 并添加 --mmproj，后跟其本地路径。两台投影机均匹配 1.3。
  - 从这里开始 — Q4_K_M 总计 37.31 GB，其中主文件为 23.23 GB。
  - 下载量较小 — IQ4_XS 为 32.23 GB。最小的一对是 IQ2_M，容量为 25.52 GB。

#### 🗄️ 数据工程、数据库与知识检索（匹配 59 条 · 精选 Top 5）

#### 1. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)
- **信号指标**：热度 `70.7` · 分级 `deep_eval` · +356.7/天 (实测30h)
- **概述**：将任何代码库及其文档、SQL 架构、配置和 PDF 转换为可查询的知识图。
- **核心与特点**：
  - 适用于 Claude Code、Cursor、Codex 和 Gemini CLI 的 /graphify 技能：本地确定性 AST 解析，每条边均已解释，无向量存储。
  - 网站：graphify.com · 文档：docs.graphify.com
  - 设置 GRAPHIFY_QUERY_LOG_DISABLE=1 以选择退出，或将 GRAPHIFY_QUERY_LOG=/dev/null 设置为静默而不禁用代码路径。

#### 2. [llamaindex/OCRia-nano](https://huggingface.co/llamaindex/OCRia-nano)
- **信号指标**：热度 `67.5` · 分级 `track` · +33.3/天 (实测27h)
- **概述**：OCRia-nano-1.5 是一个 32M 参数模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 表格和布局：LayoutNet 通过 HGNetV2-B0 主干读取 768×768 的页面渲染来查找表格
  - 准确度：ParseBench-2 上为 63.1，OmniParseBench 上为 78.3。比较
  - 速度：在 16 个 vCPU 的计算机上，仅使用 CPU，每秒超过 26 页。请参阅速度和成本。

#### 3. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **信号指标**：热度 `66.5` · 分级 `track` · 增速待积累 (unknown)
- **概述**：Firecrawl 是让您的 AI Agent 变得更聪明的知识基础设施。
- **核心与特点**：
  - 它将您的 Agent 连接到网络以及我们的图书馆 Alexandria。
  - Firecrawl 本地版。您自己的机器上的一个二进制文件。 Clean Markdown、代理的 MCP 服务器以及本地主机上的 Firecrawl API。
  - Firecrawl Cloud。 Local 所做的一切都是大规模的，无需任何运行。 Cloud 添加了搜索和 Alexandria。
- **工程评估**：AGPL-3.0 协议，商业集成需进程隔离。

#### 4. [mksglu/context-mode](https://github.com/mksglu/context-mode)
- **信号指标**：热度 `62.8` · 分级 `deep_eval` · +365.3/天 (实测27h)
- **概述**：免费的本地插件，可将工具输出保留在编程 Agent 的上下文窗口之外。
- **核心与特点**：
  - 沙箱和 SQLite FTS5 搜索，上下文字节数减少 99%。
  - 可与 Claude Code、Codex、Pi、OMP、OpenCode、Gemini CLI、Copilot CLI 和另外 4 个代理配合使用。
  - 小回复。在具有 10 KB 或更多原始输出的 36 个工作台行上，插件的中值回复比原始输出小 99.4%。

#### 5. [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **信号指标**：热度 `59.6` · 分级 `track` · +7.2/天 (实测27h)
- **概述**：simdjson：每秒解析 GB 字节的 JSON。
- **核心与特点**：
  - 由 Facebook/Meta Velox、Node.js 运行时、ClickHouse、WatermelonDB、Apache Doris、Milvus、StarRocks 使用
  - 快速：比常用的生产级 JSON 解析器快 4 倍以上。
  - API包含自动生成的API文档。

#### 🖥️ 软件工程、桌面端与基础设施（匹配 187 条 · 精选 Top 5）

#### 1. [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall)
- **信号指标**：热度 `84.2` · 分级 `deep_eval` · +6692.8/天 (实测27h)
- **概述**：OpenAI Skydive 的排名第一的开源替代方案。
- **核心与特点**：
  - 适用于 macOS 的语音 + 屏幕 Agent，可与任意模型配合使用。
  - 在一张屏幕截图中，OpenAI Decisions API 上的五个输入判断花费了 736 毫秒，而 Responses API 上的第一个文本花费了 2,619 毫秒

#### 2. [lymvista/DeskDive](https://github.com/lymvista/DeskDive)
- **信号指标**：热度 `76.0` · 分级 `deep_eval` · +1035.5/天 (实测27h)
- **概述**：适用于 Linux、Windows 和 macOS 的 OpenAI Skydive 开源约 17 MB Rust 替代品。 &lt;6 毫秒捕获，DeepSeek / Gemini Live / Ollama / 任意模型 + stdio MCP。
- **核心与特点**：
  - v0.3.0 在每一层提供本地交互和平台修复：轻松的指针移动、本机 Holonorm1000 解码…
  - 通过 MCP 将编程 Agent 指向您的实时浏览器，以重现布局错误、应用修复并验证渲染结果。
  - 使用本地 Ollama + 本地 Whisper STT（openai-transcribe）完全离线运行，因此屏幕框架和音频永远不会离开您的机器。

#### 3. [affaan-m/ECC](https://github.com/affaan-m/ECC)
- **信号指标**：热度 `74.8` · 分级 `deep_eval` · +396.2/天 (实测30h)
- **概述**：Agent 运行框架性能优化系统。
- **核心与特点**：
  - Claude Code、Codex、Opencode、Cursor 等的技能、直觉、记忆、安全性和研究优先的开发。
  - 仅官方来源。
  - ECC 2.0 参考架构

#### 4. [saadkamal/opensky](https://github.com/saadkamal/opensky)
- **信号指标**：热度 `74.2` · 分级 `deep_eval` · +1624.0/天 (实测27h)
- **概述**：适用于 macOS、Windows 和 Linux 的 OpenAI Skydive 的最佳开源替代方案。
- **核心与特点**：
  - 使用 ChatGPT 或 Gemini Live 通过语音或文本控制您的桌面，或使用 Ollama 和 Whisper 离线运行。
  - Opensky 是一款适用于 macOS、Windows 和 Linux 的免费 AI 桌面代理。
  - 失败的请求永远不会将您切换到 API 计费。

#### 5. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.8` · 分级 `deep_eval` · +313.3/天 (实测30h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 在运行 bash 命令之前请求许可

### 产业与物理世界

#### 🏭 工业制造、产线互联与物理 AI（匹配 39 条 · 精选 Top 5）

#### 1. [COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in Long-Horizon Kitchen Tasks](https://arxiv.org/abs/2612.27404)
- **信号指标**：制造相关 `38` · 热度 `62.3` · 分级 `track` · 增速待积累 (unknown)
- **概述**：当前的具体政策是否准备好与真人合作？
- **核心与特点**：
  - 虽然可靠的人机协作 (HRC) 需要对机器人操作、规划、通信和延迟进行联合评估……
  - 我们推出 COOK-E（协作开放式厨房评估），这是一个 HRC 基准，包含五个长期厨房任务，旨在捕捉…
  - 对前沿通才体现代理的评估，包括 GPT-6 Astra、Gemini 4 Argon、Claude Opus 5.5 和 Claude Fable 5.2…
- **工程评估**：附带开源代码仓。

#### 2. [Controlling and Tracing Durable Simulation Agents with OpenShell and NVIDIA NeMo Relay](https://developer.nvidia.com/blog/controlling-and-tracing-durable-simulation-agents-with-nvidia-openshell-and-nvidia-nemo-relay)
- **信号指标**：制造相关 `60` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：物理人工智能和模拟代理可以运行数小时或数天。
- **核心与特点**：
  - 考虑一个代理构建一个模拟仓库包装单元。
  - 它编写代码来安排设备…
- **工程评估**：制造 / 物理 AI 相关（60 分）。

#### 3. [How TARSBOT Is Moving Embodied AI From Demonstrations to Factory Floors](https://spectrum.ieee.org/tarsbot-embodied-ai-factory-robots)
- **信号指标**：制造相关 `83` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：在过去的几年里，“具身智能”经常通过备受瞩目的演示来讨论：人形机器人在舞台上表演，灵巧的双手操纵物体，或者……。
- **核心与特点**：特点：标签 Foundation-models, Factory-automation, Embodied-ai, Robot-evaluation。
- **工程评估**：制造 / 物理 AI 相关（83 分）。

#### 4. [Ping-Pong Robot Is a Breakthrough for Humanoids](https://spectrum.ieee.org/ping-pong-humanoid-robot)
- **信号指标**：制造相关 `53` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：第一个仅依靠机载摄像头打乒乓球的人形机器人进行了突破性演示，这可能为大幅降低人形机器人成本铺平道路……。
- **核心与特点**：特点：标签 Table-tennis, Robotics, Humanoid-robots。
- **工程评估**：制造 / 物理 AI 相关（53 分）。

#### 5. [Build Your Next AI Project Using Open Models on NVIDIA Jetson](https://developer.nvidia.com/blog/build-your-next-ai-project-using-open-models-on-nvidia-jetson)
- **信号指标**：制造相关 `61` · 热度 `48.0` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：将相机变成了解您工作空间的助手，为机器人提供对话界面，或构建一个视频监视器来检测事件并…。
- **核心与特点**：特点：标签 Agentic AI / Generative AI, Edge Computing, Agent Skill, AI Agent。
- **工程评估**：制造 / 物理 AI 相关（61 分）。

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 64 | 12417 | 64 papers (5 cats) |
| `devto` | `devto` | `ok` | 35 | 1014 | 35 dev.to articles |
| `discourse_forums` | `community` | `ok` | 41 | 289 | 41 topics across 4 tech forums |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 205 | 7668 | 205 rising repos |
| `github_trending` | `github` | `ok` | 164 | 8755 | 164 repos across 13 pages |
| `hackernews` | `hackernews` | `ok` | 53 | 566 | 53 HN stories |
| `hellogithub` | `community` | `ok` | 14 | 1218 | 14 HelloGitHub picks |
| `huggingface_models` | `huggingface` | `ok` | 80 | 192 | 80 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 240 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 179 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 22 | 369 | 22 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 283 | 7579 | 283 items across 34 feeds |
| `v2ex_hot` | `v2ex` | `ok` | 25 | 375 | 25 V2EX tech topics |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
