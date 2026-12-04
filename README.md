# paper-summary

`paper-summary` 是一个 Codex Skill，用于把论文整理成极简、高信息密度、面向深度复盘的 Typora 友好 Markdown 笔记。它先确立论文的核心问题与顶层框架机制，再系统组织图表、公式、实验逻辑与批判性思考；论文本身始终为唯一事实依据。

## 安装与识别

将本目录放置于 Codex 的用户技能目录下：

```text
${CODEX_HOME:-~/.codex}/skills/paper-summary/
```

目录中包含 `SKILL.md`。Codex 会自动识别本技能；若未立即出现，重启 Codex 会话即可。

## 使用方法

在包含论文链接的 Markdown 笔记中直接调用：

```text
使用 $paper-summary 总结当前笔记中的论文。
```

或显式指定论文链接与输出路径：

```text
使用 $paper-summary 总结 https://arxiv.org/abs/... 并写入 papers/example.md。
```

## 输入要求

- 可访问的论文链接（出版社、DOI、OpenReview、arXiv、会议论文集等）。
- 明确的目标笔记路径或输出位置。
- 若在已有笔记中追加，技能会自动保留原笔记的 frontmatter、标题及已有内容，不随意覆盖。

## 输出结构与规范

默认生成**中文为主（融合 Hazy Research 问题驱动流、Maarten Grootendorst 渐进直观讲解与 Lil'Log 克制学术风格）**的 Markdown 笔记：正文严禁使用 `**...**` 加粗污染，真实专有技术术语保留英文、普通描述性语句坚持自然中文。`Contribution`、`Motivation`、`Experiment` 与 `Critical Thinking` 每个要点严格控制在**单句（约 30–60 字，无分号拼接）**，而 `Core Mechanism` 按博客式渐进小节展开，主线轻快直白、详尽推导与细节全部收纳至 `> [!NOTE]` 块中。

### 1. 论文元数据
置于笔记顶部，仅此处保留论文标题与刊物年份加粗，作者多于 3 人时自动截断：
```markdown
**<Full Paper Title>**. <Author 1, Author 2, Author 3 | First Author et al.> (<Affiliation / Team>). **<Venue>**, **<Year>**. [(Paper)](URL) [(Project)](URL) (Citations __N__)
```

### 2. 标准 7 大板块
1. **Takeaway**：严格 1 句中文主导混排因果洞察句（Insight Punchline），按 `[核心机制] + [技术集成/约束] → [缓解的瓶颈/目标能力]` 结构提炼，克制客观，严禁 `Method = A + B + C` 堆砌或绝对化夸大（如“一举根治”、“彻底消除”）。
2. **Contribution**：紧随 Takeaway 之后，以克制准确的中文单句定位论文在学术演化树上的坐标（阐明其统一了哪些割裂范式、在何种前提下生效，以及为后续代表工作确立了何种基础协议），严禁空洞公关口号。
3. **Motivation**：以中文阐述无加粗标签 `Core Problem:`（形式化能力鸿沟与边界限制）与 `Why Existing Routes Fail:`（现有替代路线的结构性失效断面），按需附加 `> [!NOTE]` 量化边界说明，不使用夸张比喻或提前剧透具体方案。
4. **Core Mechanism**：
   - **博客式渐进叙事与 `> [!NOTE]` 详尽手推（Hazy Research × Maarten Grootendorst × Heptabase DDPM）**：摒弃机械的 `Core Framework:` / `Component:` 八股前缀标签，以 1–2 句总领脉络开篇，在 2 空格 Typora 列表下分为 3–5 个自然主题小节（不额外新增 `#`/`##`/`###` Markdown 章节）；
   - **直白设问 + Numbered List**：禁用“首先、其次、最后”“其实只干了一件很通透的事”“自然落为三步闭环”等 AI 过渡腔；多点实现或定理直接用“具体实现有三点：”配合标准 `1. / 2. / 3.` Markdown 编号列表；
   - **统一 `> [!NOTE]` 承载数学手推与工程细节**：彻底废除普通 `>` 引用块与“补充说明（……）：”冗余前缀；非显而易见的贝叶斯后验、KL 化简、极限证明、变量代换与数值重写（如 `expm1`/`softplus`）必须在对应公式下方的 `> [!NOTE]` 内采用独立 `\begin{aligned}` 块纵向对齐逐步推导（一行一步变形，不把长分数连等式塞进行内）；
   - **轻量化公式与规范图注**：参数下标保持非粗体（如 $\theta, \eta$），范数写为 `\| \cdot \|_2^2`，箭头生成链不堆宽 `\underbrace`；核心机理插图按 `scan-figures` 确定性选图协议嵌入并紧跟独立 `> [!NOTE]` 图注（相邻 `> [!NOTE]` 之间须由正文、公式或图片隔开）。
5. **Pipeline**：紧跟 Core Mechanism 作为动态运行时执行视图。彻底摒弃 Mermaid 与外部图片截取，全量采用 **KaTeX 原生数学环境伪代码框**（`$$ \begin{array}{l} \hline\hline ... \hline\hline \end{array} $$`），依据生命周期与阶段解耦数量弹性输出 1～3 个算法框。
6. **Experiment**：以 Mermaid 研究逻辑图开篇（串联“问题发现 → 可学习性 → 模型预测 → 边界分析”），随后单条目提炼各关键实验（严格单句），并截取主结果表图片（严禁在单句下方重复堆砌内容一致的纯文本表格）。
7. **Critical Thinking**：百科全书式的客观批判与反思，每个子要点严格单句、标签不加粗，涵盖 `Pros`（含里程碑论文可选的 `Paradigm Demonstration`）、`Cons`（具象的 `Failure Mode: <Name>` 及审计比例）、`Trade-offs`（性能与系统代价权衡）、`Empirical Support`（基线公正性、环境真实度与采样偏差）及 `Future Directions`（演化树上的下一突破口）。

## 核心设计原则

- **博客式清透叙事 + 严谨手推（Blog Clarity × DDPM Rigor）**：主线保持“直观概念 $\to$ 关键公式 $\to$ 核心定理 $\to$ 工程实现”的顺畅节奏，全篇正文零加粗、零 AI 腔；所有代数推演用 `\begin{aligned}` 收进 `> [!NOTE]`，做到不翻原文即可独立推通。
- **严格自包含**：所有结构与提取规则均内建于 `SKILL.md`，无需任何外部参考仓库。
- **真实专有术语保留英文、普通表述写自然中文**：模块名、架构组件与核心学术专有名词（如 `Hierarchical VAE`, `SNR`, `VLB`, `Fourier Features`, `Encoder`, `Decoder`, `Vector Quantizer`, `Codebook`, `Straight-Through Estimator (STE)`, `Posterior Collapse` 等）保持标准英文；严禁将一般描述性短语强行保留为 4–5 词长英文标签。
- **微观机理穿透（Micro-Mechanism Transparency）**：严禁“提取高层表征”、“压缩信息流”等抽象套话；必须写透具体算子技巧（如 STE 梯度直通、数值稳定恒等式）、张量数据形态与损失项的反事实物理目的。
- **直接自主执行（Direct Autonomous Execution）**：收到总结指令后默认仅针对目标论文本身直接执行，严禁停下来主动向用户询问总结范围、衍生工作或内容深度。
- **认知流顺畅（Cognitive Flow）**：顶层方案与定位先行（Takeaway + Contribution） → 问题与机制（Motivation + Core Mechanism + Pipeline） → 验证与批判（Experiment + Critical Thinking）。
- **本地相对资产与提取工具**：图表截图统一下载到相对路径 `assets/<note-file-base>.assets/`；内置 `scripts/extract_assets.py` 工具支持 PDF 页面高清渲染、精确坐标裁剪、自动白边修剪、arXiv 源码包图表直接抽取及 `scan-figures` 确定性选图扫描，确保跨平台与 Typora 本地离线正常渲染。
- **严谨排版**：行内公式严格使用 `$...$`，独立块公式使用 `$$`（前后严格留空行）；层级统一缩进 2 格以适配 Typora 大纲折叠；全文细节块统一使用 `> [!NOTE]`。

更多详细规则以 [SKILL.md](SKILL.md) 为准。
