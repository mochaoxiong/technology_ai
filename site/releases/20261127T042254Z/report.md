# TechPulse Radar 技术情报日报 (2026-11-27)

- **Run ID**: `20261127T042254Z`
- **基准时间 (UTC)**: `2026-11-27T04:22:54.801328+00:00`
- **发布状态**: `ok` — 核心源可用 7/7，公开实体 667 条
- **有效公开信号**: 667 条（制造/物理AI ≥30 分: 25 条）
- **内容与中文增强**: 状态 `disabled` · 深度正文提取 15 条 · LLM增强 0 条 · 中文翻译 82 条（LLM 未启用或未配置 TECH_RADAR_LLM_API_KEY）

## 高管总览 (Executive Brief)

**2026-11-27 技术情报雷达：覆盖 667 条公开技术信号**

- 增长最快 Top1：elementalsouls/Claude-BugHunter（+1632.1/天 (实测20h)）
- 高关注 Top1：Mixture-of-Loops Transformer（热度 78.6）
- 最新发布 Top1：AI made self-hosting fun again（发布 11-26 21:47 UTC）
- 未来前沿 Top1：INK-Q/agy-fast（E2_early_breakout）

> 制造业与产线聚焦：制造/视觉/物理AI高相关动态共 25 项，重点关注：The manufacturing data gap holding back physical AI、OpenCV to NVIDIA Isaac Sim: Building the Physical AI Pipeline – OpenCV Live! 228、huawei-csl/MACaQ。

## 第一部分：全网技术趋势大盘（不区分行业）

### 1. 最新技术发布榜 (Latest ≤72h)

#### 1. [AI made self-hosting fun again](https://news.ycombinator.com/item?id=50660180)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 426 pts · 发布 11-26 21:47 UTC
- **概述**：我从未真正停止过自托管，但我越来越不愿意尝试新事物。
- **核心与特点**：
  - 维持已有的跑步对我来说就足够了。
  - 然而，在过去的几个月里，我发现自己再次对自托管变得越来越兴奋。
  - 而且，有点讽刺的是，人工智能是造成这种情况的一个重要原因。

#### 2. [Rvoip: VoIP stack in Rust](https://news.ycombinator.com/item?id=50658632)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 104 pts · 发布 11-26 19:18 UTC
- **概述**：用于构建通信应用程序的 Rust 库。
- **核心与特点**：
  - 最大 CPS（每秒调用次数；RFC 7502 的会话建立速率）是
  - rvoip 被测量为终止端点：它应答每个呼叫并回显
  - G.711媒体直通；没有任何内容被转码。

#### 3. [An introduction to uncertainty in machine learning](https://news.ycombinator.com/item?id=50658498)
- **标签 / 分级 / 依据**：`机器学习与深度学习` · `track` · HN 33 pts · 发布 11-26 19:04 UTC
- **概述**：每个模型都会对不确定性做出假设，但通常不会明说。
- **核心与特点**：
  - 在数据稀缺的情况下，该假设决定了答案。
  - 本简介解释了不确定性从何而来，以及如何判断何时需要忠实才能有用。
  - 本质上，所有模型都是错误的，但有些模型是有用的。

#### 4. [Show HN: Fuck_data_brokers.py](https://news.ycombinator.com/item?id=50658191)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 225 pts · 发布 11-26 18:37 UTC
- **概述**：今天很有趣：今天早上我正在与一些卑鄙的数据经纪人打交道，试图获得一个。
- **核心与特点**：
  - 获取已注册数据代理的列表。全部600多。
  - 以您的名字为每一个写一封真正的合法删除和选择退出信，并引用您居住地的法律。
  - 从您自己的免费邮箱发送信件，或将它们交给您准备发送。

#### 5. [Benchmarking Gemma 4 E2B with Long Contexts](https://dev.to/gde/benchmarking-gemma-4-e2b-with-long-contexts-1jb9)
- **标签 / 分级 / 依据**：`基础大模型` · `watch` · ♥ 8 reactions · 发布 11-26 18:18 UTC
- **概述**：Gemma 4 E2B 丢失了大部分长文档：在 8 GB RTX 3050 上提供时，它在 16k 令牌时发现了 80 个隐藏事实中的 52 个，在 32k 令牌时发现了 14 个。
- **核心与特点**：
  - 思考有帮助，但仍然很短。
  - 将其文档保持在 16k 代币以下，或使用 12B。

#### 6. [YouTube Ad Punisher – Auto-reloads YouTube pages when an ad plays](https://news.ycombinator.com/item?id=50657530)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 310 pts · 发布 11-26 17:36 UTC
- **概述**：广告播放时自动重新加载 YouTube 页面 - 保留您的播放位置。
- **核心与特点**：
  - 自动转义：重新加载 3 次后，扩展程序会自动切换到帮助选项卡 4 秒（乔治的发现，现在已自动化），然后…
  - 无需手动切换选项卡
  - 重新加载后仍然有广告？

#### 7. [Tracking Diseases Cured by AI](https://news.ycombinator.com/item?id=50657307)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 306 pts · 发布 11-26 17:16 UTC
- **概述**：遥遥领先，也是第一种人工智能同时选择目标（TNIK）和分子的药物。
- **核心与特点**：
  - Nature Medicine 的 IIa 期（71 名患者，12 周）显示最高剂量下肺功能信号为 +98.4 mL。
  - III 期试验于 2026 年开始——320 名患者，52 周。
  - IPF 目前尚无治愈方法；即使在这里取得成功，首先也是一种治疗，而不是治愈。

#### 8. [AMD-specific fork of llama.cpp](https://news.ycombinator.com/item?id=50657265)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `track` · HN 307 pts · 发布 11-26 17:11 UTC
- **概述**：如果您有 AMD 显卡，我建议使用 llama-cpp-rdna-boosts。
- **核心与特点**：
  - 它很精简，将我的代币生成从 35 Token/秒增加到 55 Token/秒，并将我的预填充从每秒 700 Token增加到 1300 Token。
  - 截至 2026 年 11 月，定制推理引擎的数量出现爆炸式增长。
  - 他们中的许多人从迄今为止支持大部分 LLM 推理的引擎中获得灵感：llama.cpp、SGLang、vLLM 等。

#### 9. [NP_R ≠ PAR_R](https://news.ycombinator.com/item?id=50657059)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 126 pts · 发布 11-26 16:50 UTC
- **概述**：该开源仓库中的结果源自 Samuel Everett 和 Claude Fable 5.2 之间的对话。
- **核心与特点**：
  - 实多项式层次结构的第二个存在层 Σ2，
  - 不断循环的亚瑟梅林证明与真实信息，
  - 带有布尔消息的交互式证明（BIP_ℝ），

#### 10. [Show HN: Three Linux VMs in a browser tab, each running a different browser](https://news.ycombinator.com/item?id=50656036)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 122 pts · 发布 11-26 15:00 UTC
- **概述**：Firefox、Chromium 和 Epiphany 中的一个 URL，每个都在此选项卡中的 Linux VM 中运行。
- **核心与特点**：「Show HN: Three Linux VMs in a browser tab, each running a different browser」高关注技术动态。

#### 11. [ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `track` · ♥ 128 likes · 发布 11-26 13:01 UTC
- **概述**：该开源仓库提供 Inkling-2-Mini 四种尺寸的 GGUF 量化：IQ2_S（每个权重 2.75 位）、Q2_K_XL (3.00)、IQ3_XXS (3.25) 和 IQ3_S (3.50)。
- **核心与特点**：
  - \`token_embd.weight\`（201,024 x 2304 权重，0.93 GB）在每个构建中存储在 BF16 中，即它在已发布检查点中的精度。
  - 原因是 llama.cpp 保存它的地方
  - 嵌入是一个查找表。每个输入标记读取一行；它永远不是矩阵乘积的操作数，因此它的类型对…没有影响

#### 12. [Introducing the llama.cpp benchmark dashboard for AMD Ryzen and Radeon](https://huggingface.co/blog/ggml-org/llamacpp-amd-bench)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `watch` · 频道匹配 30 · 发布 11-26 11:37 UTC
- **概述**：ggml-org 关于 Hugging Face 的博客文章。
- **核心与特点**：
  - llama.cpp × AMD Benchmark 仪表板可在 Hugging Face 上找到。
  - 它允许您跨 llama.cpp 构建、模型和量化跟踪提示处理和文本生成性能，以便您可以探索如何…
  - 本地推理性能随着模型、内核和构建的发展而变化。

#### 13. [Presentation: Finetuning Your Embedding Model for Better Search: Learning from Agentic Search at Dell](https://infoq.com/presentations/fine-tune-enterprise-rag-embeddings)
- **标签 / 分级 / 依据**：`基础大模型 / 知识图谱与RAG / AI Agent` · `watch` · 频道匹配 60 · 发布 11-26 11:00 UTC
- **概述**：Rachel Shalom 解释了戴尔如何通过微调开源嵌入模型来解决企业 RAG 检索内部术语失败的问题。
- **核心与特点**：
  - 她讨论了使用硬底片进行数据准备、H100 GPU 上的分布式 InfoNCE 损失训练、自动超参数调整和生产……

#### 14. [Intel One Mono font (2023)](https://news.ycombinator.com/item?id=50653667)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 487 pts · 发布 11-26 10:11 UTC
- **概述**：隆重推出 Intel One Mono，这是一种富有表现力的等宽字体系列，其构建时考虑到了清晰度、易读性并考虑了开发人员的需求。
- **核心与特点**：
  - VSCode - 在“设置”中，搜索字体系列，然后指定“Intel One Mono”
  - Sublime Text - 转到 Sublime Text -&gt; 首选项 -&gt; 设置并将 \`font_face\` 设置为 \`Intel One Mono\`
  - 我们建议桌面使用 .otf 或 .ttf 格式。

#### 15. [Ansible Fails waiting for privilege escalation on Ubuntu 26](https://lobste.rs/s/3lkriu)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · Lobsters 13 pts · 发布 11-26 09:45 UTC
- **概述**：今年我慢慢地将服务器从 Ubuntu 22 和 24 迁移到 26，并注意到如果我为 sudo 使用密码保护，我的 Ansible 自动化就会开始失败： $ ansible-playbook main.yml -K…。
- **核心与特点**：
  - 显然 Ubuntu 一直在用 Rust 重写系统实用程序，并且 Ubuntu 26.04 上附带的 sudo-rs 版本与…不兼容。
  - 它会在密码提示之前打印一个额外的字符串，而 sudo 不会这样做，这可能会混淆像 Ansible 这样等待…的自动化工具。
  - Ansible 项目中有一个线程涵盖了这个问题：针对 sudo-rs 验证 sudo 成为插件。

### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)

#### 1. [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程` · `track` · ★ 24,837 · +1632.1/天 (实测20h)
- **概述**：用于错误查找和外部红队工作的 Claude Code 技能包。
- **核心与特点**：
  - 85 项技能、16 个斜杠命令、涵盖 24 个核心漏洞类别的 681 个披露报告模式，以及企业身份 +…
  - 通过漏洞赏金活动和授权渗透测试积累的可操作情报技术，已编入Claude技能中。
  - 思考 —“bb 方法论”+“红队思维”：5 阶段非线性工作流程、批判性思维框架和红队操作员纪律。

#### 2. [boykopovar/AnyPS5](https://github.com/boykopovar/AnyPS5)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 62,362 · +931.8/天 (实测20h)
- **概述**：自动将 PS5 可执行文件移植到 Linux 和 Windows 的工具。
- **核心与特点**：
  - 系统库：迄今为止项目已知功能的百分比（在 core/libs/prx 中声明），而不是每个 PS5 系统功能。
  - 随着更多函数的声明，总数也会增加。
  - 仅重新链接器版本可在 macOS 上运行，包括 Apple 芯片。

#### 3. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 327,610 · +851.9/天 (实测20h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 从 Anthropic 的官方市场安装插件
  - 在 Codex 应用程序中，单击侧栏中的插件。
  - 您应该在“编码”部分中看到“Superpowers”。

#### 4. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 211,081 · +849.5/天 (实测20h)
- **概述**：知识基础设施让您的AI Agent变得更加聪明。
- **核心与特点**：
  - 通过一个 API 搜索、抓取和访问 550 多个数据提供商。
  - Firecrawl Local
  - 在您自己的计算机上将 Firecrawl 作为一个二进制文件运行，将网站转换为干净的 markdown，作为 MCP 服务器插入您的 AI Agent并提供服务…

#### 5. [XiaoYouChR/Ghost-Downloader-3](https://github.com/XiaoYouChR/Ghost-Downloader-3)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 19,296 · +847.2/天 (实测20h)
- **概述**：最初是一个热情项目，旨在帮助 Bilibili 创作者管理资源。
- **核心与特点**：
  - 下载器的集大成者
  - 视频后面有一个下载按钮，任何您想要的质量。
  - 扩展弹出窗口列出了页面上的每个媒体。

#### 6. [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 73,980 · +747.3/天 (实测20h)
- **概述**：Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 和 Pi 的出版级图表设计。
- **核心与特点**：
  - 一种Agent 技能，可在您的品牌中将图表绘制为一个独立的 HTML + SVG 文件。
  - *“给我制作一个我的应用程序的架构图：前端、后端、数据库、Redis 缓存。”*

#### 7. [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 基础大模型` · `track` · ★ 1,794 · +734.4/天 (实测20h) · 🏭 制造 `39`
- **概述**：在普通 CPU 上进行快速本地 LLM 推理。
- **核心与特点**：
  - 无 GPU，8 GB RAM · OpenAI 兼容服务器
  - ik 的贪婪输出与我们的不同（重新包装后的算法不同），但它的 WikiText-2 困惑度是 7.5681 vs
  - \`--multi 4\`：每个流的贪婪输出与同一请求的字节相同。

#### 8. [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 17,089 · +698.0/天 (实测20h)
- **概述**：一个链接，一键出片：开源 AI 视频剪辑桌面工具。
- **核心与特点**：
  - 将播客、访谈、课程等长视频自动剪成短视频
  - 生成字幕、封面和发布文案
  - 适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。

#### 9. [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 66,487 · +669.8/天 (实测20h)
- **概述**：CLI-Anything：使所有软件 Agent 原生化。
- **核心与特点**：
  - 2026-05-30 提出 Hermes 技能 (#320)，添加 CLI-Anything 编排技能以及安装程序脚本和 HARNESS 后备指导。
  - ArcGIS Pro 被提议作为公共注册表 (#318) 作为 Windows/ArcPy CLI，用于制图、地理处理、要素编辑和实时 Pro…
  - 2026-05-27 CLI-Hub 注册表日期更新现在处理 \`python -m pip\` 安装命令 (#312)，改进注册表的包日期检测…

#### 10. [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 75,879 · +639.2/天 (实测20h)
- **概述**：AI Agent技能可研究 Reddit、X、YouTube、HN、Polymarket 和网络上的任何主题。
- **核心与特点**：
  - 然后综合一个有依据的总结
  - 一个AI Agent主导的搜索引擎，通过点赞、点赞和真钱来评分，而不是编辑。
  - 我构建它是为了跟上人工智能的发展

#### 11. [jingyaogong/minimind](https://github.com/jingyaogong/minimind)
- **标签 / 分级 / 依据**：`基础大模型` · `track` · ★ 71,792 · +619.2/天 (实测20h)
- **概述**：注：本项目基于 Apache 2.0 协议开源，完全免费。
- **核心与特点**：
  - 在 2 小时内从头开始训练您自己的 64M LLM。
  - 此开源项目旨在完全从 0 开始，仅用 3 块钱成本与 2 小时训练时间，即可训练出规模约为 64M 的超小语言模型 MiniMind。
  - MiniMind 系列极其轻量，主线最小版本体积约为 GPT-3 的 \\frac{1}{2700}，力求让普通个人 GPU 也能快速完成训练与复现。

#### 12. [mjmirza/app-store-compliance](https://github.com/mjmirza/app-store-compliance)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 7,107 · +529.9/天 (实测20h)
- **概述**：避免常见的 App Store 和 Google Play 拒绝。
- **核心与特点**：
  - 打开剧本和预提交防护，其中包含 125 个记录的拒绝模式和修复、隐私清单和数据安全检查、117 个跟踪…
  - 当你仍然可以廉价地修复它时，警卫就会针对你的项目并指出风险，而不是在审阅者已经拒绝之后。
  - 你不再猜测原因

#### 13. [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://news.ycombinator.com/item?id=50651117)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 473 pts · +341.9/天 (实测20h)
- **概述**：OpenAI 减少了 GPT-6.2 的使用：Astra 达到极限的速度加快了 40%，Sol 的速度加快了 25%。
- **核心与特点**：「OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster」高关注技术动态。

#### 14. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 6284 likes · +223.3/天 (实测21h)
- **概述**：Inkling 2 Mini 是一种通用多模式模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 要通过 Tinker 访问我们的模型，您可以通过参考此处的 Tinker Cookbook 并在此处安装 tml-renderers 包来开始。
  - Tinker Playground 还提供对模型的仅推理访问。
  - 具有 32GB 或更多内存的 Apple 芯片设备（MacBook、Mac mini 和 Studio）

#### 15. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 201,117 · +485.3/天 (实测20h)
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - Using skills in Claude
  - 如何创建自定义技能
  - 为现实世界的代理配备Agent 技能

### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)

#### 1. [Mixture-of-Loops Transformer](https://arxiv.org/abs/2611.34923)
- **标签 / 分级 / 依据**：`基础大模型` · `deep_eval` · ▲ 66 upvotes · 共振×2 · 热度 78.6
- **概述**：循环 Transformer通过跨循环重用共享层来提高表现力，但代价是效率。
- **核心与特点**：
  - 在循环残差下，MoLT-R 保留残差流并跨循环读取局部 KV 以提高表现力。
  - 在循环 KV 下，MoLT-KV 相反从嵌入重新启动，并读取当前循环本地 KV 以及较早位置的前循环内存 KV…
  - 为了平衡效率和质量，我们引入了 U 形 MoLT (U-MoLT)，它将内存构建与预测读出分开并跳过……

#### 2. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 6284 likes · 热度 76.0
- **概述**：Inkling 2 Mini 是一种通用多模式模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 要通过 Tinker 访问我们的模型，您可以通过参考此处的 Tinker Cookbook 并在此处安装 tml-renderers 包来开始。
  - Tinker Playground 还提供对模型的仅推理访问。
  - 具有 32GB 或更多内存的 Apple 芯片设备（MacBook、Mac mini 和 Studio）

#### 3. [Marginalia Search, Money, C++, Rust, AI, stuff](https://lobste.rs/s/srb0dp)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · Lobsters 114 pts · 热度 75.2
- **概述**：该项目已经过去了几个月。
- **核心与特点**：
  - SerpApi 不久前资助了该项目 1 万美元。
  - 自今年夏天以来，其他捐款和 API 密钥销售量逐月上升。
  - Claude似乎也对边缘搜索有疑问，因为我一直在Claude创作的搜索引擎列表中非常清楚地看到它，并且……

#### 4. [obra/superpowers](https://github.com/obra/superpowers)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 327,610 · 热度 74.8
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 从 Anthropic 的官方市场安装插件
  - 在 Codex 应用程序中，单击侧栏中的插件。
  - 您应该在“编码”部分中看到“Superpowers”。

#### 5. [Slow Ubuntu security response times](https://lobste.rs/s/wzlzlh)
- **标签 / 分级 / 依据**：`IT架构与系统工程` · `track` · Lobsters 111 pts · 热度 74.8
- **概述**：11 月 16 日，有关 Linux 内核 TCP 堆栈中名为 NoisyTCP (CVE-2026-99288) 的远程内存损坏的详细信息于今天，九天后，Ubuntu 仍然没有发布修复程序：…。
- **核心与特点**：
  - 尽管如此，我希望 Linux 内核中的远程损坏漏洞能够在数小时内提供更新，…
  - 在最新的 Ubuntu LTS 系统上，内核版本是 7.0.0-44。
  - 这似乎表明 Ubuntu 并不依赖于 kernel.org 的长期支持内核，而是将补丁向后移植到旧版本…

#### 6. [Intel One Mono font (2023)](https://news.ycombinator.com/item?id=50653667)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 487 pts · 热度 73.5
- **概述**：隆重推出 Intel One Mono，这是一种富有表现力的等宽字体系列，其构建时考虑到了清晰度、易读性并考虑了开发人员的需求。
- **核心与特点**：
  - VSCode - 在“设置”中，搜索字体系列，然后指定“Intel One Mono”
  - Sublime Text - 转到 Sublime Text -&gt; 首选项 -&gt; 设置并将 \`font_face\` 设置为 \`Intel One Mono\`
  - 我们建议桌面使用 .otf 或 .ttf 格式。

#### 7. [OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster](https://news.ycombinator.com/item?id=50651117)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 473 pts · 热度 73.2
- **概述**：OpenAI 减少了 GPT-6.2 的使用：Astra 达到极限的速度加快了 40%，Sol 的速度加快了 25%。
- **核心与特点**：「OpenAI cuts GPT-6.2 usage: Astra hits limits 40% faster, Sol 25% faster」高关注技术动态。

#### 8. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `track` · ♥ 1507 likes · 热度 73.2
- **概述**：请阅读我们的如何运行 Inkling-2-Mini 指南。
- **核心与特点**：
  - 要通过 Tinker 访问我们的模型，您可以通过参考此处的 Tinker Cookbook 并在此处安装 tml-renderers 包来开始。
  - Tinker Playground 还提供对模型的仅推理访问。
  - 具有 32GB 或更多内存的 Apple 芯片设备（MacBook、Mac mini 和 Studio）

#### 9. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 229,451 · 热度 72.7
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 默认拒绝文件编辑

#### 10. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 211,081 · 热度 72.2
- **概述**：知识基础设施让您的AI Agent变得更加聪明。
- **核心与特点**：
  - 通过一个 API 搜索、抓取和访问 550 多个数据提供商。
  - Firecrawl Local
  - 在您自己的计算机上将 Firecrawl 作为一个二进制文件运行，将网站转换为干净的 markdown，作为 MCP 服务器插入您的 AI Agent并提供服务…

#### 11. [anthropics/skills](https://github.com/anthropics/skills)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ★ 201,117 · 热度 72.0
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - Using skills in Claude
  - 如何创建自定义技能
  - 为现实世界的代理配备Agent 技能

#### 12. [AI made self-hosting fun again](https://news.ycombinator.com/item?id=50660180)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · HN 426 pts · 热度 71.9
- **概述**：我从未真正停止过自托管，但我越来越不愿意尝试新事物。
- **核心与特点**：
  - 维持已有的跑步对我来说就足够了。
  - 然而，在过去的几个月里，我发现自己再次对自托管变得越来越兴奋。
  - 而且，有点讽刺的是，人工智能是造成这种情况的一个重要原因。

#### 13. [microsoft/markitdown](https://github.com/microsoft/markitdown)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 198,641 · 热度 71.9
- **概述**：用于将文件和 Office 文档转换为 Markdown 的 Python 工具。
- **核心与特点**：
  - MarkItDown 使用当前进程的权限执行 I/O。
  - 图像（EXIF 元数据和字幕）
  - 基于文本的格式（CSV、JSON、XML）

#### 14. [harness-hub/Qwen3.8-27B-pi-adapted](https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted)
- **标签 / 分级 / 依据**：`基础大模型` · `track` · ♥ 1157 likes · 热度 70.5
- **概述**：适用于 Qwen/Qwen3.8-27B 的 LoRA 适配器，通过强化学习进行训练以用作模型。
- **核心与特点**：
  - SWE-bench Pro（硬 51）：39.2% → 64.7%（+25.5 分；新解决了 15 个任务，丢失了 2 个任务）。
  - 接近思维水平的准确性，无需思考：与基础模型处于最高推理水平的水平
  - 每个任务的工作量更少：基本模型的任务轮数不到一半即可解决。

#### 15. [github/spec-kit](https://github.com/github/spec-kit)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ★ 151,745 · 热度 70.3
- **概述**：帮助您开始使用 SDD 或任何其他流程的工具包！
- **核心与特点**：
  - 与您的编程 Agent一起构建规范、修复错误或评估想法。
  - 规格套件将即用型流程与可组合机制相结合
  - 使用“指定扩展搜索”等命令搜索活动目录，

### 4. 未来前沿技术风向 (Future Frontier)

#### 1. [INK-Q/agy-fast](https://github.com/INK-Q/agy-fast)
- **标签 / 分级 / 依据**：`基础大模型 / AI Agent / IT架构与系统工程` · `track` · ★ 1,760 · E2_early_breakout
- **概述**：适用于 Google Antigravity 的非侵入式 MCP 加速器插件（CLI/桌面/IDE）。
- **核心与特点**：
  - 减少 LLM 转数 (-34%)、Token 配额 (-31%) 和上传流量 (-40%)，而不影响本机 UI 或差异。
  - Google Antigravity 的延迟、Token 配额和工具调用加速器插件
  - \`agy-fast\` 永远不会取代快速的本机读取。

#### 2. [Minglink/dsh-jailbreak-workflow](https://github.com/Minglink/dsh-jailbreak-workflow)
- **标签 / 分级 / 依据**：`AI Agent / 基础大模型 / IT架构与系统工程` · `track` · ★ 1,275 · E2_early_breakout
- **概述**：AI 检索索引 (\`llms.txt\`) · 工作流合集 \`dsh-workflows\` · 破甲技术交流论坛（邀请码 \`CESFAVBR\`）· QQ 群 \`1108766989\`。
- **核心与特点**：
  - DeepSeek Harness 的可视化软工作流程插件 (dsh-workflow-lite 0.11.0)：canvas-to-plan-prompt 引擎与 Minglink/dsh-workflows 配合使用…
  - 在侧边栏打开「插件」，点击「添加插件」→「安装第三方插件」。
  - 填入\`@minglink/dsh-jailbreak-workflow\`，点击「安装」。

#### 3. [gogoymh/auto-ontology-mcp](https://github.com/gogoymh/auto-ontology-mcp)
- **标签 / 分级 / 依据**：`知识图谱与RAG / 基础大模型 / AI Agent` · `horizon` · ★ 549 · E2_early_breakout
- **概述**：NVIDIA Auto Ontology 的语义层和个人知识库作为 Claude、ChatGPT 和其他 MCP 客户端的 MCP 服务器。
- **核心与特点**：
  - No LLM API key needed
  - Auto Ontology MCP (\`auto-ontology-mcp\`) 将 NVIDIA Auto Ontology 的语义层带到任何 MCP 客户端，以实现两项工作
  - Ask your databases

#### 4. [jackson-cmd/risk-aware-trading-agents](https://github.com/jackson-cmd/risk-aware-trading-agents)
- **标签 / 分级 / 依据**：`AI Agent / 机器学习与深度学习 / 基础大模型` · `horizon` · ★ 484 · E2_early_breakout
- **概述**：美股AI交易代理，新闻回测看不到未来：公开的LLM交易代理排行榜（rta-bench-1），冻结时间点2020/2022/2026市场……。
- **核心与特点**：
  - 风险感知美股交易智能体 · 新闻回测 · LLM 榜单
  - 主力开发语言 Python · MIT 协议

#### 5. [jushengzhang/robot-weight-debugging](https://github.com/jushengzhang/robot-weight-debugging)
- **标签 / 分级 / 依据**：`制造业与工业物理AI` · `track` · ★ 478 · E2_early_breakout
- **概述**：大语言模型(LLM)能否通过编辑权重来调试机器人？
- **核心与特点**：
  - 代码、65 行编辑、16 条实验日志和证据。
  - V2 和真实机器人实验正在进行中。
  - GPT-6 Astra 读取预训练的机器人策略的权重，并通过编辑 65 个Token 嵌入行来修复一类指令故障。

#### 6. [ShutongLiang/Neural-State-OS](https://github.com/ShutongLiang/Neural-State-OS)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 机器学习与深度学习` · `track` · ★ 430 · E2_early_breakout · 🏭 制造 `30`
- **概述**：本地密集语言模型的校准内部状态调制、读出和神经可观察性。
- **核心与特点**：
  - 用于本地人工智能中的情感、感觉和体现的神经操作系统*
  - 写下情绪、感觉、关系状态或动机
  - 在生成之前读取活动状态，而不是仅从中推断

#### 7. [OS-Omni: Benchmarking Generalist Computer-Using Agents on Long-Horizon Workflows Across Platforms](https://arxiv.org/abs/2611.34232)
- **标签 / 分级 / 依据**：`AI Agent` · `track` · ▲ 34 upvotes · E1_research_paper
- **概述**：实时跨平台基准测试在跨 Windows、Ubuntu、macOS、iOS、Android 和 Web 的长期工作流程上评估使用计算机的代理，表明当前的代理距离平台稳健的计算机使用还很远……。
- **核心与特点**：特点：标签 computer-using agents, generalist agent, long-horizon workflows, cross-platform benchmark，关联代码仓 os-copilot/os-omni。

#### 8. [maomada/KubeAtlas](https://github.com/maomada/KubeAtlas)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程` · `track` · ★ 253 · E2_early_breakout
- **概述**：自托管 Kubernetes 操作控制台，具有集线器/代理、多集群可见性、Helm 和范围内的 MCP 访问。
- **核心与特点**：
  - 调查工作负载运行状况、日志、事件和资源更改时间表的问题。集群检查·升级影响检查
  - 探索应用程序及其资源依赖性，在源可用时检查实时流量，并查看 Helm 版本和 Argo CD 或…
  - 通过调度请求、节点容量和成本分配来审查容量和成本。

#### 9. [jackulau/coding.sh](https://github.com/jackulau/coding.sh)
- **标签 / 分级 / 依据**：`AI Agent / IT架构与系统工程 / 基础大模型` · `track` · ★ 191 · E2_early_breakout
- **概述**：AI Agent 的开源、本地优先可观察性和评估。
- **核心与特点**：
  - 看看 Claude Code、Codex、Cursor 和其他人做了什么以及花费了多少。
  - coding.sh 记录您的 AI Agent所做的事情：每次提示、模型调用、工具调用、文件更改及其成本。
  - \`coding.sh run -- \` 包装任何其他代理并在之前和之后对开源仓库进行快照。

#### 10. [db-branch/db-branch](https://github.com/db-branch/db-branch)
- **标签 / 分级 / 依据**：`IT架构与系统工程 / AI Agent` · `horizon` · ★ 117 · E2_early_breakout
- **概述**：ZFS 克隆上的即时 MySQL 数据库分支，通过 ProxySQL 路由跨虚拟机集群。
- **核心与特点**：
  - MySQL 和 PostgreSQL 的即时数据库分支位于您自己的服务器上。
  - 在您的浏览器中，0 分钟。实时控制台演示完全在页面中运行（没有创建任何实际内容）
  - 在 Mac 或 Windows 计算机上，大约 2 分钟。

#### 11. [Mixture-of-Loops Transformer](https://arxiv.org/abs/2611.34923)
- **标签 / 分级 / 依据**：`基础大模型` · `deep_eval` · ▲ 66 upvotes · 共振×2 · E1_research_paper
- **概述**：循环 Transformer通过跨循环重用共享层来提高表现力，但代价是效率。
- **核心与特点**：
  - 在循环残差下，MoLT-R 保留残差流并跨循环读取局部 KV 以提高表现力。
  - 在循环 KV 下，MoLT-KV 相反从嵌入重新启动，并读取当前循环本地 KV 以及较早位置的前循环内存 KV…
  - 为了平衡效率和质量，我们引入了 U 形 MoLT (U-MoLT)，它将内存构建与预测读出分开并跳过……

#### 12. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速 / 基础大模型` · `track` · ♥ 944 likes · E2_early_breakout
- **概述**：了解如何在本地运行 Inkling 2 Mini Uncensored - 阅读我们的指南。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。
  - 更强的编辑成本更高：强度 1.25 时为 -2.2 点。

#### 13. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **标签 / 分级 / 依据**：`端侧大模型与算力加速` · `track` · ♥ 1507 likes · E2_early_breakout
- **概述**：请阅读我们的如何运行 Inkling-2-Mini 指南。
- **核心与特点**：
  - 要通过 Tinker 访问我们的模型，您可以通过参考此处的 Tinker Cookbook 并在此处安装 tml-renderers 包来开始。
  - Tinker Playground 还提供对模型的仅推理访问。
  - 具有 32GB 或更多内存的 Apple 芯片设备（MacBook、Mac mini 和 Studio）

#### 14. [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ♥ 6284 likes · E2_early_breakout
- **概述**：Inkling 2 Mini 是一种通用多模式模型，可接受文本和图像输入并生成文本输出。
- **核心与特点**：
  - 要通过 Tinker 访问我们的模型，您可以通过参考此处的 Tinker Cookbook 并在此处安装 tml-renderers 包来开始。
  - Tinker Playground 还提供对模型的仅推理访问。
  - 具有 32GB 或更多内存的 Apple 芯片设备（MacBook、Mac mini 和 Studio）

#### 15. [Stable Gated DeltaNet-2: Understanding and Mitigating Recurrent State Instability](https://arxiv.org/abs/2611.34051)
- **标签 / 分级 / 依据**：`全网趋势` · `track` · ▲ 50 upvotes · E1_research_paper
- **概述**：线性注意力通过线性复杂度和固定大小的循环状态为长序列建模提供了有效的解决方案。
- **核心与特点**：
  - 门控 DeltaNet-2 (GDN-2) 引入了对擦除和写入的独立通道控制，增强了状态更新表达能力并…
  - 我们将这些失败追溯到擦除期间读取和修改方向之间的不对称，这会产生非正常的擦除操作符……
  - 对~1.6B 参数模型的实验表明，在改进长上下文检索的同时实现了稳定的训练。

## 第二部分：自选关注频道速递（允许跨界重叠）

### 🤖 AI Agent（匹配 113 条 · 精选 Top 5）

#### 1. [obra/superpowers](https://github.com/obra/superpowers)
- **信号指标**：热度 `74.8` · 分级 `track` · +851.9/天 (实测20h)
- **概述**：有效的Agent 技能框架和软件开发方法。
- **核心与特点**：
  - 从 Anthropic 的官方市场安装插件
  - 在 Codex 应用程序中，单击侧栏中的插件。
  - 您应该在“编码”部分中看到“Superpowers”。

#### 2. [anomalyco/opencode](https://github.com/anomalyco/opencode)
- **信号指标**：热度 `72.7` · 分级 `track` · +205.6/天 (实测20h)
- **概述**：开源人工智能编程 Agent。
- **核心与特点**：
  - build - 用于开发工作的默认、完全访问代理
  - plan - 用于分析和代码探索的只读代理
  - 默认拒绝文件编辑

#### 3. [anthropics/skills](https://github.com/anthropics/skills)
- **信号指标**：热度 `72.0` · 分级 `track` · +485.3/天 (实测20h)
- **概述**：注意：此开源仓库包含 Anthropic 对 Claude 技能的实现。
- **核心与特点**：
  - Using skills in Claude
  - 如何创建自定义技能
  - 为现实世界的代理配备Agent 技能

#### 4. [hugging-apps/bfs-best-face-swap](https://huggingface.co/spaces/hugging-apps/bfs-best-face-swap)
- **信号指标**：热度 `70.1` · 分级 `track` · +11.7/天 (实测21h)
- **概述**：BFS \`bfs_head_v1_qwen_2.1\` 的头/脸交换演示。
- **核心与特点**：
  - Qwen-Image-2.1 上的 LoRA，带有可选
  - Viggle turbo 6-step mode.
  - Qwen-Image-2.1 和 Viggle Turbo LoRA 均获得 Qwen 研究许可（非商业）。

#### 5. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.1` · 分级 `track` · +196.2/天 (实测20h)
- **概述**：AI Agent 工具包：统一LLM API、代理循环、TUI、编程 AgentCLI。
- **核心与特点**：
  - Pi 是一个最小的、可扩展的Agent 工具，您可以自己制作。
  - Gondolin 扩展：将“pi”和提供者身份验证保留在主机上，同时将内置工具和“!”命令路由到本地 Linux 微虚拟机。
  - 普通 Docker：在本地容器中运行整个“pi”进程以进行简单隔离。

### 🧠 基础大模型（匹配 107 条 · 精选 Top 5）

#### 1. [Mixture-of-Loops Transformer](https://arxiv.org/abs/2611.34923)
- **信号指标**：热度 `78.6` · 分级 `deep_eval` · +47.0/天 (实测20h)
- **概述**：循环 Transformer通过跨循环重用共享层来提高表现力，但代价是效率。
- **核心与特点**：
  - 在循环残差下，MoLT-R 保留残差流并跨循环读取局部 KV 以提高表现力。
  - 在循环 KV 下，MoLT-KV 相反从嵌入重新启动，并读取当前循环本地 KV 以及较早位置的前循环内存 KV…
  - 为了平衡效率和质量，我们引入了 U 形 MoLT (U-MoLT)，它将内存构建与预测读出分开并跳过……

#### 2. [harness-hub/Qwen3.8-27B-pi-adapted](https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted)
- **信号指标**：热度 `70.5` · 分级 `track` · +42.1/天 (实测21h)
- **概述**：适用于 Qwen/Qwen3.8-27B 的 LoRA 适配器，通过强化学习进行训练以用作模型。
- **核心与特点**：
  - SWE-bench Pro（硬 51）：39.2% → 64.7%（+25.5 分；新解决了 15 个任务，丢失了 2 个任务）。
  - 接近思维水平的准确性，无需思考：与基础模型处于最高推理水平的水平
  - 每个任务的工作量更少：基本模型的任务轮数不到一半即可解决。

#### 3. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **信号指标**：热度 `69.7` · 分级 `track` · +124.6/天 (实测20h)
- **概述**：LLM inference in C/C++。
- **核心与特点**：
  - 文本转语音 (TTS) 模型
  - 性能故障排除
  - \`llama.cpp\` 项目构建在 ggml 库之上。

#### 4. [earendil-works/pi](https://github.com/earendil-works/pi)
- **信号指标**：热度 `69.1` · 分级 `track` · +196.2/天 (实测20h)
- **概述**：AI Agent 工具包：统一LLM API、代理循环、TUI、编程 AgentCLI。
- **核心与特点**：
  - Pi 是一个最小的、可扩展的Agent 工具，您可以自己制作。
  - Gondolin 扩展：将“pi”和提供者身份验证保留在主机上，同时将内置工具和“!”命令路由到本地 Linux 微虚拟机。
  - 普通 Docker：在本地容器中运行整个“pi”进程以进行简单隔离。

#### 5. [AtomicChat/Inkling-2-Mini-Uncensored-GGUF](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **信号指标**：热度 `68.5` · 分级 `track` · +101.7/天 (实测21h)
- **概述**：了解如何在本地运行 Inkling 2 Mini Uncensored - 阅读我们的指南。
- **核心与特点**：
  - MMLU：79.15% 对 80.65%（−1.5 分，2,000 个问题 p = 0.006）。
  - 以同样的方式应用随机方向会花费 0.75 分 (p = 0.08)，因此大约一半的损失来自对每个作者的编辑。
  - 更强的编辑成本更高：强度 1.25 时为 -2.2 点。

### 📱 端侧大模型与算力加速（匹配 60 条 · 精选 Top 5）

#### 1. [deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- **信号指标**：热度 `76.0` · 分级 `track` · +71.3/天 (实测21h)
- **概述**：DeepSeek-V4.1-Flash-1017 是 DeepSeek-V4.1-Flash 的一个小更新，在推理、编码、代理任务和视觉基准方面提供了实质性改进。
- **核心与特点**：
  - 除了这些收益之外，该模型还减少了任务执行时间和输出长度，使用户能够以更低的成本更快地完成任务……
  - † 表示 HLE 的纯文本子集。
  - 我们对 Terminal-Bench 4.0 使用 Claude Code 线束，对 DeepSWE v1.1 使用 Mini-SWE-V2 线束。*

#### 2. [DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF](https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +63.1/天 (实测21h)
- **概述**：重要提示：这是第一个超过 730“arc-c”（“735”：比 Qwen 3.8 27B 高 144 分）和 880 ARC-E（OpenAI、Claude 和 Gemini“智力区域”）的微调。
- **核心与特点**：
  - 提高通用模型智能和解决问题的能力。
  - 将思维块大小从 1/2 减少到 1/10 \[中值减少：大约 2/3\]。
  - 重新格式化思维块，并改进它。

#### 3. [huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +46.8/天 (实测21h)
- **概述**：这是使用删节创建的 Qwen/Qwen3.8-27B 的未经审查版本（请参阅remove-refusals-with-transformers 了解更多信息）。
- **核心与特点**：
  - 支持我们在 Ko-fi 上的工作！
  - 这是一个粗略的概念验证实现，可在不使用 TransformerLens 的情况下消除 LLM 模型的拒绝。
  - 新添加的Huihui-Qwen3.8-27B-abliterated-patch-all-5.gguf包含27个新添加的权重，并支持…的量化版本

#### 4. [DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF](https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF)
- **信号指标**：热度 `76.0` · 分级 `track` · +33.5/天 (实测69h)
- **概述**：绝对火力：640 ARC-C，适用于 8 位和 4 位。
- **核心与特点**：
  - 模型在“指示”模式下进行测试，因为这通常与测试工具配合使用效果更好。
  - 通过“思考”模式进行的测试也显示了指标（和变化），但不是真实的程度。
  - 事实上，当模型处于思维模式时，大多数情况下都会超过 INSTRUCT 基准分数。

#### 5. [unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- **信号指标**：热度 `73.2` · 分级 `track` · +132.1/天 (实测21h)
- **概述**：请阅读我们的如何运行 Inkling-2-Mini 指南。
- **核心与特点**：
  - 要通过 Tinker 访问我们的模型，您可以通过参考此处的 Tinker Cookbook 并在此处安装 tml-renderers 包来开始。
  - Tinker Playground 还提供对模型的仅推理访问。
  - 具有 32GB 或更多内存的 Apple 芯片设备（MacBook、Mac mini 和 Studio）

### 👁️ 计算机视觉与多模态（匹配 49 条 · 精选 Top 5）

#### 1. [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- **信号指标**：热度 `76.0` · 分级 `track` · +163.6/天 (实测21h)
- **概述**：用于图像到视频的趋势拥抱面部开放权重 AI 模型。
- **核心与特点**：
  - 核心任务：image to video
  - 运行栈 / 框架：diffusion-single-file
  - 关键标签能力：扩散单个文件、图像转视频、文本转视频、视频转视频

#### 2. [facebook/sam-3d-body-dinov3](https://huggingface.co/facebook/sam-3d-body-dinov3)
- **信号指标**：热度 `76.0` · 分级 `track` · +93.5/天 (实测21h)
- **概述**：Trending Hugging Face open-weight AI model.
- **核心与特点**：
  - 运行栈 / 框架：sam-3d-body
  - 关键能力标签：sam 3d body, sam 3d, 3d human mesh recovery, human pose estimation

#### 3. [facebook/sam3](https://huggingface.co/facebook/sam3)
- **信号指标**：热度 `76.0` · 分级 `track` · +87.7/天 (实测21h)
- **概述**：Trending Hugging Face open-weight AI model for mask generation.
- **核心与特点**：
  - 核心任务：mask generation
  - 运行栈 / 框架：transformers
  - 关键能力标签：transformers, sam3_video, feature extraction, sam3

#### 4. [sand-ai/MAGI-2-preview](https://huggingface.co/sand-ai/MAGI-2-preview)
- **信号指标**：热度 `57.2` · 分级 `track` · +85.3/天 (实测21h)
- **概述**：Magi-2 Preview是一个114B参数统一音视频生成模型，。
- **核心与特点**：
  - NVIDIA Hopper GPU，其中 8 个。
  - Python 3.12 和最新的 CUDA 工具包。
  - “PATH”上的“ffmpeg”，用于混合音轨。没有它，视频仍然是

#### 5. [llamaindex/OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1)
- **信号指标**：热度 `56.6` · 分级 `track` · +47.9/天 (实测21h)
- **概述**：OCRia-nano-1 是一个 810 万参数的模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 准确度：ParseBench-2 上为 59.2，领先于 CPU 解析器 Indra (55.1) 和
  - 速度：16 个 vCPU 上每秒 27.8 页，一个内核上每页 426 毫秒，是 LiteParse 与 Tesseract 的两倍。
  - 表格和布局：LayoutNet 查找表格（行、列、跨标题单元格）并对布局块进行分类

### 📊 机器学习与深度学习（匹配 56 条 · 精选 Top 5）

#### 1. [DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents](https://arxiv.org/abs/2611.34852)
- **信号指标**：热度 `61.7` · 分级 `deep_eval` · 增速待积累 (unknown)
- **概述**：深度研究代理从多个来源收集信息，并将其合成为有关复杂、开放式问题的报告。
- **核心与特点**：
  - 我们推出了 DRBench Pro，这是一个将结构化知识覆盖率作为首要评估目标的基准测试。
  - 我们的自动化管道从维基百科构建本地知识树，并使用采样子图来生成研究查询和基于证据的…
  - 该基准包括 24 个领域的 144 个案例和 44,102 个评分标准。

#### 2. [ggml-org/ggml](https://github.com/ggml-org/ggml)
- **信号指标**：热度 `57.1` · 分级 `track` · +17.6/天 (实测20h)
- **概述**：用于机器学习的张量库。
- **核心与特点**：
  - 没有任何依赖的纯 C/C++ 实现
  - 跨平台 - x86、ARM、RISC-V、LoongArch、PowerPC、s390x 和 WebAssembly
  - 适用于 x86、ARM 和 RISC-V 的 SIMD 优化内核

#### 3. [pytorch/torchtitan](https://github.com/pytorch/torchtitan)
- **信号指标**：热度 `51.2` · 分级 `track` · +9.4/天 (实测20h)
- **概述**：用于训练生成式 AI 模型的 PyTorch 原生平台。
- **核心与特点**：
  - 可组合并行性。模型声明它们如何分片； FSDP2、TP、PP、CP、
  - 专为研究而建。最少的、可破解的代码；每次运行都是Python
  - 在一个堆栈中预训练 RL。 TitanRL 运行

#### 4. [DexEngine: Scaling Human Demonstrations into Physically Executable Whole-Robot Data](https://arxiv.org/abs/2611.33579)
- **信号指标**：热度 `46.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：最近越来越多的工作致力于将人类手部物体演示重新定位到机器人手。
- **核心与特点**：
  - 我们推出了 DexEngine，这是一种模拟管道，可将人类操作数据转化为训练就绪的、物理上可执行的手臂轨迹。
  - 从 9 个人类手部对象数据集中，我们为四只灵巧的手每只生成约 5,200 个剪辑，并增强为 65,000 个轨迹（116 小时）…
  - 即使连接了手臂，DexEngine 也比之前的浮手方法更准确地跟踪物体，并且运行速度比基于 RL 的方法快 10 倍以上。

#### 5. [RikiyaT/lm_understand-logs](https://github.com/RikiyaT/lm_understand-logs)
- **信号指标**：热度 `42.2` · 分级 `track` · +1.2/天 (实测20h)
- **概述**：Complete logs of the experiments in the blog post &#x27;LLMs can understand and write neural network weights&#x27;。
- **核心与特点**：特点：主力语言 Python。

### 🕸️ 知识图谱与RAG（匹配 26 条 · 精选 Top 5）

#### 1. [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE)
- **信号指标**：热度 `66.5` · 分级 `track` · +459.4/天 (实测20h)
- **概述**：不仅仅是 Notion 和 Miro。
- **核心与特点**：
  - AFFiNE（发音为 \[ə‘fain\]）是一个集规划、分类和创建于一体的下一代知识库。
  - 隐私第一、开源、可定制且随时可用。
  - 写、画、计划同时进行

#### 2. [colbymchenry/codegraph](https://github.com/colbymchenry/codegraph)
- **信号指标**：热度 `66.4` · 分级 `track` · +98.7/天 (实测20h)
- **概述**：预索引代码知识图，代码更改自动同步，适用于 Claude Code、Codex、Gemini、Cursor、OpenCode、AntiGravity、Kiro、CoPilot 和 Hermes Agent。
- **核心与特点**：
  - 更少的令牌、更少的工具调用、100% 本地化
  - Run \`codegraph upgrade\`
  - 框架感知路由

#### 3. [ModernRelay/omnigraph](https://github.com/ModernRelay/omnigraph)
- **信号指标**：热度 `47.7` · 分级 `track` · +22.3/天 (实测20h)
- **概述**：具有分支和类型本体的对象存储本机图形数据库。
- **核心与特点**：
  - 引擎范围内的强制执行：每个写入路径都经过相同的 Cedar 门，因此 HTTP 服务器、CLI 和嵌入式 SDK 遵循相同的…
  - 在集群中声明：策略包通过“policies:”→“applies_to”绑定到图（或整个服务器）。
  - 范围：规则适用于每个图、每个分支或服务器范围。

#### 4. [RAG vs GraphRAG vs Knowledge Graphs: Choosing the Right Enterprise Knowledge Architecture](https://dev.to/quokkalabs/rag-vs-graphrag-vs-knowledge-graphs-choosing-the-right-enterprise-knowledge-architecture-fi7)
- **信号指标**：热度 `37.3` · 分级 `watch` · 增速待积累 (unknown)
- **概述**：Microsoft 现在报告使用 GraphRAG Zero 实现亚秒级检索。
- **核心与特点**：
  - 然而独立基准显示…
  - 标记为 rag、ai、graphrag、webdev。
  - RAG 与 GraphRAG 与知识图并不是一场添加节点的竞赛。

#### 5. [gogoymh/auto-ontology-mcp](https://github.com/gogoymh/auto-ontology-mcp)
- **信号指标**：热度 `37.2` · 分级 `horizon` · +1.2/天 (实测20h)
- **概述**：NVIDIA Auto Ontology 的语义层和个人知识库作为 Claude、ChatGPT 和其他 MCP 客户端的 MCP 服务器。
- **核心与特点**：
  - No LLM API key needed
  - Auto Ontology MCP (\`auto-ontology-mcp\`) 将 NVIDIA Auto Ontology 的语义层带到任何 MCP 客户端，以实现两项工作
  - Ask your databases

### 🏭 制造业与工业物理AI（匹配 47 条 · 精选 Top 5）

#### 1. [alibaba/MNN](https://github.com/alibaba/MNN)
- **信号指标**：制造相关 `31` · 热度 `57.3` · 分级 `track` · +9.4/天 (实测20h)
- **概述**：MNN：一款经过阿里巴巴久经考验的超快、轻量级推理引擎，为高性能设备上 LLM 和边缘 AI 提供支持。
- **核心与特点**：
  - MNN是一个高效、轻量级的深度学习框架。
  - 针对设备进行了优化，无依赖关系，可以轻松部署到移动设备和各种嵌入式设备。
  - iOS平台：armv7+arm64平台全选项静态库大小约为12MB，链接可执行文件大小增加约为2M。

#### 2. [llamaindex/OCRia-nano-1](https://huggingface.co/llamaindex/OCRia-nano-1)
- **信号指标**：制造相关 `30` · 热度 `56.6` · 分级 `track` · +47.9/天 (实测21h)
- **概述**：OCRia-nano-1 是一个 810 万参数的模型管道，用于在 LlamaIndex 的 CPU 上进行文档解析。
- **核心与特点**：
  - 准确度：ParseBench-2 上为 59.2，领先于 CPU 解析器 Indra (55.1) 和
  - 速度：16 个 vCPU 上每秒 27.8 页，一个内核上每页 426 毫秒，是 LiteParse 与 Tesseract 的两倍。
  - 表格和布局：LayoutNet 查找表格（行、列、跨标题单元格）并对布局块进行分类

#### 3. [Entangle: Scaling Human-Video In-Context World-Action Models across Unseen Tasks and Contexts](https://arxiv.org/abs/2611.28732)
- **信号指标**：制造相关 `8` · 热度 `52.2` · 分级 `track` · 增速待积累 (unknown)
- **概述**：上下文学习 (ICL) 使基础模型能够在上下文中执行看不见的任务，而无需更新参数。
- **核心与特点**：
  - 在机器人操作中，人类视频提供了指定如何执行任务的上下文。
  - 然而，在世界动作模型 (WAM) 上扩展人类视频 ICL 面临两个挑战：任务级人类机器人对在时间上不对齐……
  - 在没有针对特定任务进行微调的情况下，Entangle 随着训练数据规模的调整而稳步提高，在六个项目中达到了 83.5/100 的平均分数…

#### 4. [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm)
- **信号指标**：制造相关 `39` · 热度 `44.1` · 分级 `track` · +734.4/天 (实测20h)
- **概述**：在普通 CPU 上进行快速本地 LLM 推理。
- **核心与特点**：
  - 无 GPU，8 GB RAM · OpenAI 兼容服务器
  - ik 的贪婪输出与我们的不同（重新包装后的算法不同），但它的 WikiText-2 困惑度是 7.5681 vs
  - \`--multi 4\`：每个流的贪婪输出与同一请求的字节相同。

#### 5. [intrinsic-ai/intrinsic-core](https://github.com/intrinsic-ai/intrinsic-core)
- **信号指标**：制造相关 `16` · 热度 `39.4` · 分级 `track` · +9.4/天 (实测20h)
- **概述**：Intrinsic Core™ 为工业机器人提供开放的本地运行时、SDK 和硬件无关的实时控制框架。
- **核心与特点**：
  - Intrinsic Core 还包括一个开源机器维护参考设计intrinsic-omts，适用于现实世界的机械车间用例，提供…
  - 目标是通过提供开放的基础构建块，让构建人工智能机器人应用程序变得更容易、更快速——来自……
  - 预配置的本地运行时，可标准化设置，并集成核心机器人功能和服务以协同工作。

### 🖥️ IT架构与系统工程（匹配 73 条 · 精选 Top 5）

#### 1. [Slow Ubuntu security response times](https://lobste.rs/s/wzlzlh)
- **信号指标**：热度 `74.8` · 分级 `track` · +58.8/天 (实测20h)
- **概述**：11 月 16 日，有关 Linux 内核 TCP 堆栈中名为 NoisyTCP (CVE-2026-99288) 的远程内存损坏的详细信息于今天，九天后，Ubuntu 仍然没有发布修复程序：…。
- **核心与特点**：
  - 尽管如此，我希望 Linux 内核中的远程损坏漏洞能够在数小时内提供更新，…
  - 在最新的 Ubuntu LTS 系统上，内核版本是 7.0.0-44。
  - 这似乎表明 Ubuntu 并不依赖于 kernel.org 的长期支持内核，而是将补丁向后移植到旧版本…

#### 2. [Minipg: PostgreSQL as a Single Executable](https://news.ycombinator.com/item?id=50650892)
- **信号指标**：热度 `67.4` · 分级 `track` · +235.0/天 (实测20h)
- **概述**：minipg 是 PostgreSQL 作为一个可执行文件，随时可用，无需配置服务器。
- **核心与特点**：
  - A.pgdb 目录是数据库：它的数据、配置、凭据和 Postgres 版本都位于其中，并且 minipg app.pgdb 打开一个 psql shell…
  - 服务器在命令需要时启动，并在空闲时自行停止。
  - minipg 嵌入 Docker Hub 的 postgres:18-alpine 映像并使用 h9 运行它，用作 Zig 库。

#### 3. [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **信号指标**：热度 `63.9` · 分级 `track` · +24.7/天 (实测20h)
- **概述**：ClickHouse® 是一个实时分析数据库管理系统。
- **核心与特点**：
  - 官方网站主页上有 ClickHouse 的快速高级概述。
  - ClickHouse Cloud ClickHouse 作为一项服务，由创建者和维护者构建。
  - 教程展示了如何设置和查询小型 ClickHouse 集群。

#### 4. [juspay/hyperswitch](https://github.com/juspay/hyperswitch)
- **信号指标**：热度 `63.2` · 分级 `track` · +9.4/天 (实测20h)
- **概述**：开源、可组合的支付平台 \|符合 PCI 标准 \| SaaS 和自托管选项 \|实现与多个支付、支出、欺诈、保险库和标记化提供商的连接…。
- **核心与特点**：
  - 我可以使用 Hyperswitch 做什么？
  - 快速入门（本地设置）
  - 托管沙箱（无需设置）

#### 5. [Why Your AI Release Notes Hallucinate: The &quot;Why vs What&quot; Problem in Git History](https://dev.to/necoz/why-your-ai-release-notes-hallucinate-the-why-vs-what-problem-in-git-history-5ch0)
- **信号指标**：热度 `61.7` · 分级 `track` · 增速待积累 (unknown)
- **概述**：将原始 git diff 传递给大语言模型(LLM)会产生看似合理但幻觉的变更日志。
- **核心与特点**：
  - 这就是为什么提取真正的“原因”需要关联问题和反事实评估。
  - 标记为人工智能、devops、github、编程。
  - 评论建议将问题与追踪推理联系起来

## 数据源健康度 (Source Telemetry)

| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |
|---|---|---|---:|---:|---|
| `arxiv` | `arxiv` | `ok` | 56 | 14947 | 56 papers (5 cats) |
| `devto` | `devto` | `ok` | 33 | 20478 | 33 dev.to articles |
| `external_hotlist` | `community` | `disabled` | 0 | 0 | Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow) |
| `github_rising` | `github` | `ok` | 56 | 21118 | 56 rising repos |
| `github_trending` | `github` | `ok` | 127 | 43096 | 127 repos across 10 pages |
| `hackernews` | `hackernews` | `ok` | 48 | 6082 | 48 HN stories |
| `huggingface_models` | `huggingface` | `ok` | 40 | 2300 | 40 models |
| `huggingface_papers` | `huggingface` | `ok` | 40 | 2889 | 40 daily papers |
| `huggingface_spaces` | `huggingface` | `ok` | 30 | 2067 | 30 spaces |
| `lobsters` | `lobsters` | `ok` | 22 | 2400 | 22 Lobsters stories |
| `reddit` | `reddit` | `disabled` | 0 | 0 | Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, or set sources.yaml reddit.allow_public_json=true for local paced runs |
| `rss_feeds` | `rss` | `ok` | 220 | 59210 | 220 items across 16 feeds |
| `v2ex_hot` | `v2ex` | `disabled` | 0 | 0 | Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads) |
| `x` | `x` | `disabled` | 0 | 0 | Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, or sources.yaml x.custom_rss_urls |

---
*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与关注频道匹配度，不替代企业许可证合规、产线兼容性及安全验收。*
