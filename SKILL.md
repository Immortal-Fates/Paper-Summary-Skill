---
name: paper-summary
description: Summarize a paper into a concise, insight-led Typora-friendly markdown note with Takeaway, Contribution, Motivation, Core Mechanism, Pipeline, Experiment, and Critical Thinking.
---

## What I do

This skill transforms a reliable paper link into a structured, insight-led paper summary in Typora-friendly markdown.

Summaries are written in Chinese-dominant mixed-language style across all sections (preserving English technical proper nouns inside concise Chinese prose). The note opens with `Takeaway` and `Contribution` for immediate executive orientation, defines the unresolved problem in `Motivation`, establishes the `Core Mechanism` followed immediately by its runtime `Pipeline` (KaTeX 原生数学环境伪代码框), delivers experimental evidence in `Experiment`, and concludes with rigorous `Critical Thinking`.

## Core conventions

- **Source grounding & anti-fabrication**: Every equation, symbol, complexity bound, hardware spec, and numerical claim must come directly from the paper's ground-truth source (`source/` LaTeX or PDF). Never invent synthetic `\underbrace` equations, fake summations, or unverified metrics just to fill a template slot; when the paper states an inequality, scaling bound, or recurrence instead of a multi-term loss, present the paper's actual formulation faithfully.
- **Editorial voice & tone (Blog Clarity × Encyclopedic Restraint — Hazy Research + Maarten Grootendorst + Lil'Log)**: Combine Hazy Research's roadmap-and-question-driven flow, Maarten Grootendorst's intuition-before-formalism building-blocks progression, and Lilian Weng's encyclopedic objectivity:
  1. *Encyclopedic restraint over PR hype*: Strip all promotional adjectives, exclamation marks, and absolute claims (strictly forbid phrases like "一举根治", "彻底打破", "完美解决", "革命性突破", "一举推高"); frame gains accurately as "缓解", "抑制", "提升至……", or "在……条件下降低……".
  2. *Taxonomy & lineage grounding*: Precisely define the formal problem boundary, internal mechanism, and coordinate on the academic evolution tree (what prior limitation it addresses and what protocol/foundation it establishes for successor works).
  3. *Direct plain Chinese — zero AI translationese & zero padded transitions*: Ban hollow bureaucratic boilerplate ("并非……而是……具体涵盖……", "动态诱导的高层认知状态", "通过……从而构建了……", "其实只干了一件很通透的事", "整套工程实现由此自然落为三步闭环") as well as sequence-word essays ("首先……其次……最后……") and juvenile metaphors ("蒙着眼睛", "撞南墙", "刹车片", "一坨文本", "死胡同"). Use direct lead-ins (e.g., `具体实现有三点：`) with standard Markdown numbered lists (`1.`, `2.`, `3.`).
  4. *Natural reader self-questions & intuition anchors*: At key transitions, ask natural engineering or mathematical questions directly (*"为什么……成立？"*, *"步数越多下界真的越紧吗？"*, *"既然……为什么不……？"*), explain physical intuition in plain Chinese first, and immediately ground it in clean equations.
- **Granularity split across sections (Single-sentence scans vs. blog-flow Core Mechanism)**:
  - Keep every bullet across `Contribution`, `Motivation`, `Experiment`, and `Critical Thinking` strictly to **1 concise sentence** (~30–60 Chinese characters, stating causality directly; no semicolon chaining or vacuous filler), and never leak meta-instruction prefixes (`单句说明……：`, `一句话概括……：`).
  - Let `Core Mechanism` breathe like a well-written technical blog post: short crisp paragraphs, clear transition questions, key milestone equations, and Markdown numbered lists (`1.`, `2.`, `3.`)—never suffocating `Core Mechanism` under dense 120-character single-sentence run-ons.
- **Unified `> [!NOTE]` callout blocks (Ban plain `>` & `"补充说明"` prefixes)**: Never use plain `>` quote blocks for explanations, and strictly forbid redundant boilerplate labels like `> 补充说明（……）：`. Use `> [!NOTE]` callouts everywhere:
  1. *Derivation / Detail `> [!NOTE]`*: Placed beneath milestone formulas, claims, or numbered engineering lists to hold step-by-step `\begin{aligned}` proofs, symbol dimensions, toy-dimension sandboxes, buffer lifecycles, numerical-stability identities (`expm1`/`softplus`), or hyperparameter details—keeping the main narrative fast and readable. Open directly with the concrete topic or question (e.g., `> 从 Bayes 后验推导 KL 坍缩：...` or `> 为什么最小化 $(\mathcal{L}_\infty^{\mathrm{MC}})^2$ 等价于压低方差？`).
  2. *Figure / Table `> [!NOTE]`*: Placed immediately beneath every image at the exact same indentation level.
  3. *Anti-merge separation rule*: Always ensure any two `> [!NOTE]` blocks are separated by non-blockquote content (main prose, equation, heading bullet, or image) so Markdown/Typora never merges consecutive callouts.
  4. *Selective scope*: Omit detail `> [!NOTE]` blocks on `Takeaway`, `Contribution`, `Experiment` (already paired with image `> [!NOTE]`), and routine off-the-shelf layers; keep `> [!NOTE]` inside `Motivation` and `Critical Thinking` strictly on demand.
- **Strict Zero-Bold Policy & Unbolded Captions**:
  - **Strictly zero `**...**` bold formatting inside note bodies**: Do NOT bold prose phrases, section sub-bullets, `1. / 2. / 3.` numbered items, bullet prefix captions (`Core Problem:`, `Why Existing Routes Fail:`, `Algorithm 1:`, `Pros:`, `Cons:`, `Failure Mode:`, `Trade-offs:`, `Empirical Support:`, `Future Directions:`), or text inside `> [!NOTE]`. Rely cleanly on list indentation, numbered lists, inline `code`, and math for scannability. Reserve bold ONLY for the top citation metadata line (`**<Title>**` and `**<Venue>**, **<Year>**`).
  - In `Core Mechanism`, prefer natural narrative topic bullets (`* 从 Markov Hierarchical VAE 说起：...`, `* 工程实现`) over mechanical boilerplate labels like `Core Formulation:` or `Component:`.
- **Preserve English for true technical terms, write prose in natural Chinese**: Genuine technical proper nouns, architecture/algorithm names, and mathematical frameworks (`Hierarchical VAE`, `SNR`, `VLB`, `NELBO`, `Variance-Preserving (VP)`, `U-Net`, `Fourier Features`, `Encoder`, `Decoder`, `Vector Quantizer`, `Codebook`, `Straight-Through Estimator (STE)`, `Online Softmax`, `Tensor Parallelism`, `BB-ANS`, `FID`, `BPD`) must remain in English. However, **never leave 4–5 word descriptive English noun-chains in prose or titles** when natural Chinese is clearer (e.g., write `逐维离散解码完成采样` or `工程实现`, never `Discrete Pixel Reconstruction & Reverse Closure`).
- **Micro-mechanism transparency**: Ban abstract, vacuous filler phrases (such as "提取高层表征", "压缩信息瓶颈", "通过优化实现目标", "实现无损全局局部累加"). Every mechanism must penetrate to the **paper-faithful operator and physical-boundary level**:
  1. *Concrete operators & execution tricks*: State the exact mathematical operation, rescaling rule, or communication primitive present in the paper (e.g., forward quantization with STE via $z = z_e + \text{sg}[z_q - z_e]$, or `Online Softmax` log-sum-exp rescaling overlapped with P2P `KV` transfer).
  2. *Counterfactual purpose or physical bottleneck*: For multi-term losses, state which parameters each term updates and what degeneration $\text{sg}$/regularizers prevent; for systems/parallelism papers, state the exact bottleneck inequality or threshold (e.g., arithmetic intensity $c \ge F/B$ and minimum per-device length $s = 6c$ required to hide communication).
  3. *Explicit tensor shapes, memory bounds & granularity*: Clearly state data representations or resource footprints (e.g., $H \times W \times D$ feature grids, discrete 1D token sequences, or per-layer activation memory bound $6bch$).
- **Mathematical Transparency, Heptabase DDPM-Grade Proofs & Clean KaTeX Aesthetics Protocol**:
  1. *Zero Undefined Symbols Rule*: 凡在公式中首次出现的关键矩阵、向量或参数，必须显式交代集合、维度与物理含义（如 $\mathbf{x} \in [-1, 1]^d$、行随机阵 $\mathbf{Q}_t \in [0, 1]^{K \times K}$），并点明关键代数动作的含义。
  2. *Step-by-Step `\begin{aligned}` Derivation inside `> [!NOTE]` (DDPM Hand-Derivation Standard)*: 严禁把跨步跳跃或嵌套分数连等式塞进正文行内（One-line Formula Dump）。凡涉及非显而易见的贝叶斯后验、KL 化简、步数收敛证明（如上黎曼和 $\mathcal{L}_{2T} < \mathcal{L}_T$）、变量代换、方差最小化证明或数值稳定恒等式，必须在紧随对应结果公式的 `> [!NOTE]` 中使用独立块 `$$ \begin{aligned} ... \end{aligned} $$` 纵向等号对齐展开，**一行只做一步清晰变形或消元**（拒绝死板的 `Step 1..4` 模板前缀，让问题与算式自然推进）。
  3. *Clean KaTeX Formula Aesthetics*:
     - **Lightweight subscripts**: Reserve `\mathbf{...}` / `\boldsymbol{...}` for vectors/matrices ($\mathbf{x}, \mathbf{z}_t, \boldsymbol{\epsilon}$), and keep scalar/model parameter subscripts clean non-bold ($\theta, \eta$, e.g., $\hat{\mathbf{x}}_\theta, \gamma_\eta(t)$ rather than bulky $\hat{\mathbf{x}}_{\boldsymbol{\theta}}, \gamma_{\boldsymbol{\eta}}(t)$);
     - **Standard delimiters & norms**: Write `\| \cdot \|_2^2` instead of `\big\Vert{} ... \big\Vert{}_2^2`; use `\mathrm{SNR}`, `\mathrm{VLB}`, `\mathrm{sigmoid}`, `\mathrm{expm1}`, `\mathrm{softplus}`;
     - **Compact expectation subscripts**: Keep `\mathbb{E}_{\boldsymbol{\epsilon}}` or `\mathbb{E}_{i, \boldsymbol{\epsilon}}` short and declare sample distributions cleanly in adjacent prose, instead of cramming 40-character multi-distribution clauses into the subscript;
     - **No wide underbraced chains**: Keep `\underbrace{...}_{Label}` only for short multi-term objective decomposition (`NELBO` / loss terms). For sampling/inference flow chains, write crisp compact arrow equations ($\mathbf{z}_1 \sim \mathcal{N}(\mathbf{0}, \mathbf{I}) \longrightarrow \mathbf{z}_s \sim q(\mathbf{z}_s \mid \mathbf{z}_t, \hat{\mathbf{x}}_\theta(\mathbf{z}_t; \gamma_t)) \longrightarrow \mathbf{x} \sim \prod_{j=1}^d p(x_j \mid z_{0,j})$) explained in text above;
     - **Strict `$$` spacing**: Standalone `$$...$$` blocks (including inside `> [!NOTE]`, where blank lines are `>` lines) must have a blank line before and after.
  4. *Loss Multiplier & Boundary Grounding*: Clarify the mathematical origin and extreme-$t$ / SNR optimization bias of weighting terms (e.g., $\gamma'_\eta(t)$ vs $w(\mathrm{SNR}(t)) = 1/\gamma'(t)$).
  5. *Brevity applies to prose, never to mathematical logic*: 剔除废话绝不等于跳过数学推导；具备线性代数与概率论基础的读者无需翻阅原论文即可顺畅推通每一步代数变形。
- **Deterministic Figure Selection via Caption & Citation Protocol (基于 Caption 与章节引用的确定性选图协议，彻底免除肉眼盲猜)**:
  1. *Automated Caption & Label Inventory (图表全量清单扫描)*: 选图前必须使用 `python3 scripts/extract_assets.py scan-figures --source <dir|file>` 自动提取全量图表清单（提取图号、文件路径、Label、Caption、定义与首次引用的 Section）。
  2. *Section Citation Priority (方法章节引用最高优先级)*: 在方法论章节（`\section{Method}`、`\section{Approach}`、`\section{Architecture}`）中首次被 `\ref{fig:...}` 引用的总览图拥有绝对最高优先级，必须直接作为 `Core Framework` 的配图（例如 LLaDA 在 Approach 开篇引用的 `Fig.~\ref{fig:overview}` 对应 `imgs/overview.pdf`，而非前言的实验对比图）。
  3. *Caption Keyword Whitelist & Hard Blacklist (关键词白名单与绝对黑名单)*:
     - **Core Framework 白名单**: Caption 含有 `Overview`, `Architecture`, `Framework`, `Pipeline`, `Diagram`, `Workflow`, `Generator`, `Sampling Process`, `Training Process` 或方法/理论机理图解（`Illustration` of mechanism/objective）；
     - **Core Framework 绝对黑名单 (Hard Ban)**: **严禁将实验对照表或训练指标图（Caption 含有 `Benchmark`, `Comparison`, `vs.`, `Accuracy`, `Ablation`, `Scaling Curves`, `Results`, `Evaluation`, `Scatter` 或实测 `Training/Test Loss` 曲线）放入 `Core Mechanism`**。一旦属于实验实测结果，只能放入 `* Experiment`。
  4. *Caption-Forced NOTE Rule (NOTE 标题强绑定)*: `> [!NOTE]` 的第一行概览直接复用解析得到的真实 `\caption` 原文（如 `Figure 2. Overview of LLaDA.`），消除杜撰，并在结构上杜绝文不对题。
- **Direct autonomous execution**: Upon receiving a paper link or command, immediately execute reading and generation. Never prompt the user with scope, depth, or extension queries; summary scope is strictly bounded to the target paper itself.
- **Skill-relative script resolution**: Every `scripts/extract_assets.py` command written in this skill resolves against **this `SKILL.md`'s own directory**, never against the current working directory. Because the runtime cwd is usually the user's vault or project root (e.g. `~/ws/docs/research`), first locate the script inside the active skill directory and invoke its **absolute path** (`python3 <skill-dir>/scripts/extract_assets.py ...`); if that path is missing, search the active skill folder for `extract_assets.py` before running any `render` / `crop` / `find` / `arxiv` / `scan-figures` step, and never claim asset extraction succeeded without a command that actually ran.
- **Typora list hierarchy**: Main summary sections are list items (`* Section Name` or `- Section Name`) under the note topic. All child content (prose, `> [!NOTE]` callouts, formulas, images, numbered lists, and Mermaid diagrams) must be indented by 2 spaces under its owning bullet to fold correctly in Typora; do NOT insert `#`/`##`/`###` Markdown headings inside bullet sections.
- **Preserve existing scaffolding**: If editing an existing note file, preserve existing frontmatter, title, TOC, and unrelated note content.

## Note template and section order

Follow this exact section order:
1. `Takeaway`
2. `Contribution`
3. `Motivation`
4. `Core Mechanism`
5. `Pipeline`
6. `Experiment`
7. `Critical Thinking`

```markdown
**<Full Paper Title>**. <Author 1, Author 2, Author 3 | First Author et al.> (<Affiliation / Research Team>). **<Venue>**, **<Year>**. [(Paper)](URL) [(Project)](URL) (Citations __N__)

* Takeaway

  通过 Straight-Through Estimator (STE) 将连续 Latent Space 分布替换为离散可学习的 Codebook，从而缓解了 VAE 中的 Posterior Collapse 并支持高维离散自回归建模。

* Contribution

  <用 1 句克制而精准的中文定位论文在学术脉络树上的坐标（阐明其将哪些原本割裂的机制或范式统一进同一框架、在何种训练/推理前提下生效，以及为后续代表性工作确立了何种基础交互协议或理论基石；严禁空洞口号或过度吹捧）。>

* Motivation

  * Core Problem: <以约 30–60 字中文直击形式化能力鸿沟与系统边界限制；严禁剧透论文已达成的方案，亦不使用夸张类比。>

  * Why Existing Routes Fail: <以约 30–60 字中文说明现有替代路线在机理或约束边界上的结构性失效原因（严禁分号拼接）。>

    > [!NOTE]
    > <按需补充量化原因、数值量级或概念桥梁（无冗余前缀，全篇零加粗）。>

* Core Mechanism

  <1–2 句整体脉络导读（说明先确立什么建模出发点、通过什么推导或约束突破了哪类瓶颈、最终如何落到工程实现，零加粗）。>

  * <阶段 1：建模出发点与核心目标分解（如从已知框架出发推到关键损失）>

    <用直白流畅的短段落建立直观图像，并写出核心目标方程（仅保留必要的短 `\underbrace` 分项命名）。>

    $$
    \mathcal L = \underbrace{-\log p_\theta(x\mid z_q)}_{\mathcal L_{\mathrm{rec}}} + \underbrace{\|\operatorname{sg}[z_e]-z_q\|_2^2}_{\mathcal L_{\mathrm{codebook}}} + \underbrace{\beta\|z_e-\operatorname{sg}[z_q]\|_2^2}_{\mathcal L_{\mathrm{commit}}}
    $$

    > [!NOTE]
    > <符号定义、张量维度、边界设定与各项损失分工；多步代数推导使用独立 `\begin{aligned}` 块纵向对齐展开。>

  * <阶段 2：关键化简、极限推演或反问验证（如“……成立吗？从……到……”）>

    <围绕关键问题层层推进：先提出直觉问题，给出关键结果式，在下方 `> [!NOTE]` 中用 `\begin{aligned}` 补全每一步消元或上界证明，并嵌入核心机理配图（保留图注 `> [!NOTE]`）。>

    ![Framework or Mechanism Illustration](assets/<note-file-base>.assets/framework.png)

    > [!NOTE]
    > Figure 1: <Original caption>. Left/Right: <对应面板的几何直觉与公式锚点，零加粗>。

  * <阶段 3：核心定理或统一视角（若涉及理论推导/等价性/边界定理）>

    <用变量代换或主导不等式自然引出核心定理：>

    1. 定理 1（<名称>）：<清晰说明结论与成立边界。>
    2. 定理 2（<名称>）：<阐明统一视角或权重对比。>

    > [!NOTE]
    > <严谨前提与 `\begin{aligned}` 换元/等价性逐步推演，零“补充说明”前缀。>

  * 工程实现

    结合上述机理，具体实现有三点：

    1. <要点一（如端点与方差解耦、关键算子技巧 Forward/STE）>：<输入 → 变换 → 输出及其设计原因。>
    2. <要点二（如网络主干改造、高频特征或稀疏/并行调度）>：<物理依据与关键改动。>
    3. <要点三（如离散解码或推理采样闭环）>：<与前文闭环收敛。>

    整条推理/生成链如下：

    $$
    \mathbf{z}_1 \sim p(\mathbf{z}_1) \;\longrightarrow\; \mathbf{z}_s \sim p_\theta(\mathbf{z}_s \mid \mathbf{z}_t) \;\longrightarrow\; \hat{\mathbf{x}} \sim p(\mathbf{x} \mid \mathbf{z}_0)
    $$

    > [!NOTE]
    > <各实现要点的具体公式（`\begin{aligned}`）、数值稳定恒等式、参数容量与架构超参配置细节。>

* Pipeline

  <!-- 规范：全量采用 KaTeX 原生数学环境伪代码框排版。禁止输出原生 \begin{algorithm} 源码块，禁止使用 Mermaid -->
  <!-- 数量决策：按论文机制闭环判定写 1 个还是 2 个算法。解耦的多阶段/训练与推理分离写 2 个；单阶段/纯推理/纯训练仅写 1 个 -->
  * Algorithm 1: <Name of Primary / Training / Forward Routine> (<中文简述>):

    $$
    \begin{array}{l}
    \hline\hline
    \textbf{Algorithm 1: } \text{<Algorithm Title>} \\
    \hline
    \textbf{Require: } \text{<Input state / model parameters / dataset>} \\
    \hline
    \textbf{1: } \textbf{repeat} \\
    \textbf{2: } \quad x_0 \sim p_{\text{data}} \quad \text{\color{gray}\# <step comment>} \\
    \textbf{3: } \quad \text{Compute intermediate representations / losses} \\
    \textbf{4: } \quad \text{Update parameters via } \theta \gets \theta - \eta \nabla_\theta \mathcal{L} \\
    \textbf{5: } \textbf{until } \text{converged} \\
    \textbf{6: } \textbf{return } \theta \\
    \hline\hline
    \end{array}
    $$

  <!-- 若论文具备独立的解耦阶段（如训练与推理采样解耦、环境交互与策略更新解耦），按需补充 Algorithm 2；若是单阶段/纯推理/纯训练算法，则只需写 1 个 Algorithm -->
  * Algorithm 2: <Name of Secondary / Inference / Sampling Routine> (<中文简述>):

    $$
    \begin{array}{l}
    \hline\hline
    \textbf{Algorithm 2: } \text{<Algorithm Title>} \\
    \hline
    \textbf{Require: } \text{<Trained model, query / prompt, schedule hyperparameters>} \\
    \hline
    \textbf{1: } \text{Initialize candidate state } s_1 \\
    \textbf{2: } \textbf{for } t \gets 1 \textbf{ down to } \frac{1}{N} \textbf{ step } \frac{1}{N} \textbf{ do} \\
    \textbf{3: } \quad \text{Predict candidate token distribution} \\
    \textbf{4: } \quad \textbf{if } \text{confidence threshold met} \textbf{ then} \\
    \textbf{5: } \quad\quad \text{Lock high-confidence tokens} \\
    \textbf{6: } \quad \textbf{else} \\
    \textbf{7: } \quad\quad \text{Remask uncertain positions} \\
    \textbf{8: } \quad \textbf{end if} \\
    \textbf{9: } \textbf{end for} \\
    \textbf{10:} \textbf{return } s_0 \\
    \hline\hline
    \end{array}
    $$

* Experiment

  ```mermaid
  flowchart LR
      Problem["What failure occurs?<br/>Observed behavior and context"]
      Learn["Is preference learnable?<br/>Consistency and similarity"]
      Predict["Can the model predict it?<br/>Comparison and coverage"]
      Explain["Why does it fail?<br/>Stratified error analysis"]

      Problem -->|"Defines target behavior"| Learn
      Learn -->|"Motivates model signals"| Predict
      Predict -->|"Explains performance limits"| Explain
      Explain -.->|"Revises assumptions"| Learn
  ```

  * <Experiment or Benchmark Name>: <以精炼单句总结实验设置与核心定量结论（约 30–60 字），随后放置主要结果表截图；严禁在下方复读纯文本表格。>

    ![Principal result table](assets/<note-file-base>.assets/main-results.png)

    > [!NOTE]
    > Table 1. <Original caption or concise overview>. <说明对比基线、关键提升幅度及解释边界。>

* Critical Thinking

  * Pros:
    * <纯架构与原理优势（严格单句，不复述实验结果）。>
    * Paradigm Demonstration: <（仅限里程碑论文）说明示范的范式及后续采纳的具体代表工作。>
  * Cons:
    * Failure Mode: <Name>: <说明理论假设破裂、病态场景或极端环境下的退化机制。>
  * Trade-offs:
    * <指出为了获得性能优势所牺牲的成本（如算力、通信、灵活性），评估该置换在实际中是否合理有益。>
  * Empirical Support:
    * <评估评测基线是否公正充足、是否存在消融盲区或评测环境合成化偏差（不复述数值结果）。>
  * Future Directions:
    * <指出该方向下一个亟待解决的瓶颈或关键突破口。>
```

## Section specifications

### Takeaway
- **Chinese-dominant mixed-language single-sentence punchline**: Exactly 1 high-density sentence in concise, encyclopedic Chinese prose with technical proper nouns preserved in English, articulating the core insight without hyperbole.
- **Causal insight structure**: Follow `[Core Mechanism/Action] + [Technical Integration/Constraint] -> [Alleviated Bottleneck / Target Capability]`. State realistic bounds (e.g., "缓解", "抑制", "以零梯度更新的方式……") rather than absolute PR claims ("一举根治", "彻底消除").
- **Strict prohibition on noun-stacking formulas**: Do NOT write `Method = A + B + C` or chain proper nouns with `+` signs. The takeaway must explain *how* the innovation works and *what fundamental bottleneck* it mitigates.
- Never wrap in backticks, quotes, or code fences. Do NOT write an English-only sentence in this section.

### Contribution
- **Strictly 1 concise, taxonomy-grounded sentence in Chinese**: Placed directly after `Takeaway` for immediate executive orientation.
- **Exact academic lineage & protocol positioning (技术演化树精准落位)**: Define the paper's true scholarly delta on the global academic tree in restrained, precise prose. State clearly *which previously separated mechanisms or paradigms were unified*, *under what training/inference regime it operates*, and *what foundational protocol, benchmark, or theoretical baseline it established for downstream works* (e.g., "首次将……与……统一进同一套……范式，为后续……确立了基础交互协议"); avoid inflated PR slogans ("打破……垄断", "奠定第一块基石") unsupported by concrete lineage.

### Motivation
- **Content strictly in Chinese**: Only the prefix captions (`Core Problem:`, `Why Existing Routes Fail:`) are in English Title Case without bold formatting. The explanation body must be written in concise, restrained **Chinese-dominant** prose. Never write English paragraphs in Motivation.
- Strictly 2 concise bullets, each strictly **1 single sentence** (target ~30–60 Chinese characters, no semicolon chaining):
  - `Core Problem:`: State the formal capability separation or physical/algorithmic constraint boundary cleanly in Chinese, strictly avoiding juvenile analogies or dramatic metaphors. Apply the completed-outcome test: if the sentence reads as an accomplished method, move that capability to `Core Mechanism`.
  - `Why Existing Routes Fail:` (or `Limitation of Existing Work:`): Explain in a single crisp sentence why existing alternatives structurally fail under that regime (e.g., closed-loop hallucination in static CoT vs. unguided policy drift in Act-only baselines).
- Do NOT introduce the proposed framework name, solution, or architecture here; keep motivation pure.

### Core Mechanism
- **Blog-style Progressive Narrative (Hazy Research × Maarten Grootendorst × Heptabase DDPM)**: Write `Core Mechanism` as a clear, cohesive technical blog walkthrough—never as a rigid checklist of robotic `Core Framework:` / `Component:` labels. Open with a 1–2 sentence causal roadmap directly under `* Core Mechanism` (2 spaces indent, zero bold), then organize into 3–5 progressive `* <自然主题小节>` bullets indented by 2 spaces (never insert `#`/`##`/`###` Markdown headings inside Typora lists).
- **Intuition-first main narrative + `> [!NOTE]` for full proofs & details**:
  - Keep the main narrative smooth and visual: pose natural questions (*"……真的成立吗？"*, *"为什么不直接……？"*), build intuition step by step, show key milestone formulas, and embed mechanism figures right beside the concept they illuminate (each image immediately followed by its own `> [!NOTE]` caption).
  - Put full algebraic derivations (`\begin{aligned}`), complete symbol/dimension specs, `expm1`/`softplus` stability proofs, hyperparameter specs, and ablation comparisons inside `> [!NOTE]` callouts beneath the corresponding paragraph/formula—NEVER using plain `>` and NEVER writing redundant `补充说明（……）：` prefixes. Separate any two `> [!NOTE]` blocks with text, formula, or an image.
- **Direct prose & Markdown numbered lists (Zero bolding anywhere)**:
  - Strictly forbid `**...**` bold formatting inside `* Core Mechanism` prose, headings, lists, and `> [!NOTE]` callouts.
  - When listing multiple realizations, properties, or steps, use crisp direct phrasing (e.g., `具体实现有三点：`) with standard Markdown numbered lists (`1.`, `2.`, `3.`), banning `"首先、其次、最后"` and filler transitions like `"由此自然落为三步闭环"`.
- **Adapt structure to the paper's true nature**:
  - *Theoretical / mathematical / generative diffusion papers*: Progress naturally along *Probabilistic Setup & Objective Decomposition $\to$ Step-by-step KL/Bound Simplification & Continuous/Riemann Limit $\to$ Core Theorems (Invariance / Weighting) $\to$ Concrete Engineering Implementations* (e.g., variance-minimizing schedule, Fourier features, discrete pixel reconstruction).
  - *Multi-module architecture / representation papers*: Introduce the closed loop first, then unpack novel states (`Codebook` / `Memory`), non-differentiable operators (`Forward` / `STE`), and inference pipelines via numbered sub-items and `> [!NOTE]` `\begin{aligned}` blocks, omitting bloated explanations for off-the-shelf layers.
  - *Systems / parallelism / kernel-scheduling papers* (e.g., `Ring Attention`, `FlashAttention`): Present partitioning, computation-communication overlap, governing thresholds ($c \ge F/B$), and tensor buffer lifecycles directly without forcing neural/VQ-VAE component splits or synthetic `\underbrace` terms.
- **Clean formulas & embedded visuals**:
  - Keep parameter subscripts non-bold ($\theta, \eta$), norms crisp ($\|\cdot\|_2^2$), `\mathbb{E}` subscripts compact, and inference arrow chains compact (without wide `\underbrace{...}_{\text{长中文}}`); expand every non-trivial derivation line-by-line via `\begin{aligned}` in `> [!NOTE]`.
  - Embed figures and equations directly under the paragraph they explain (zero separate "Math" or "Figure" sections).

### Pipeline
- Placed immediately after `Core Mechanism` as the runtime/dynamic execution view of the method.
- **KaTeX 原生数学环境伪代码框规范 (Strict KaTeX Pseudocode Boxes, Zero Mermaid, Zero Raw Algorithm Source)**:
  1. *彻底摒弃 Mermaid 与图片截取*: `Pipeline` 小节一律禁止使用 Mermaid 流程图，亦无需截取外部算法图片。统一采用 **KaTeX 原生数学环境伪代码框**（`$$ \begin{array}{l} \hline\hline ... \hline\hline \end{array} $$`），确保在 Typora、Obsidian、Agentero 以及任何标准 Markdown 渲染器中无需安装外部插件即可直接呈现出学术出版物级别的算法排版效果。
  2. *严禁输出原生 LaTeX 源码块 (No Raw Algorithm Source)*: 严禁输出带有 `\begin{algorithm}` / `\begin{algorithmic}` 的独立代码块，所有伪代码必须全部收敛在 KaTeX 渲染框中。
- **流程数量决策机制：写几个流程？（Scope & Number of Algorithms Protocol）**:
  严格依据论文的动态运行闭环与核心范式决定算法数量，拒绝机械僵化的固定数量：
  1. *三阶段全生命周期模型（写 3 个流程）*:
     - **涵盖预训练、对齐微调与迭代推理的完整管线**（典型如 LLaDA 等扩散语言大模型）：
       - `Algorithm 1`: 预训练闭环（Pre-training：全序列连续均匀加噪/掩码预测及加权损失优化）。
       - `Algorithm 2`: 指令微调闭环（SFT：Prompt 保持干净不加噪，仅对 Response 加噪，将 `[EOS]` 视为普通词元一同掩码以学习变长生成）。
       - `Algorithm 3`: 反向推理采样闭环（Inference：从全掩码画布出发，基于置信度低分重掩码 Low-Confidence Remasking 或半自回归块级解码）。
  2. *双阶段/核心解耦模型（写 2 个流程）*:
     - **基础训练与推理机制分离的生成模型**（如未设计独立 SFT 的基础扩散模型：前向加噪优化 vs 反向迭代采样）。
     - **强化学习 / 在线对齐范式（RL / Online Alignment）**:
       - `Algorithm 1`: 环境交互与轨迹采样（Rollout / Environment Interaction / Action Masking）。
       - `Algorithm 2`: 策略与价值网络更新（PPO / Actor-Critic Loss Step / Generalized Advantage Estimation）。
     - **两阶段级联架构（Two-stage Cascades）**:
       - 如两阶段差异巨大的检索与重排（Retrieval + Rerank）、草稿推演与并行验证修正（Drafting + Verification）。
  3. *单阶段/统一闭环模型（只需写 1 个流程）*:
     - **纯推理 / 测试时计算算法（Inference-only / Test-Time Compute）**:
       - 如投机采样解码（Speculative Decoding）、树搜索算法（Tree Search / MCTS Decoding）、自洽性采样、动态 KV-Cache 逐出或自适应窗口注意力调度。此类工作没有专门的训练阶段，只提出了一种全新的推理循环，**只需且必须集中写好这 1 个最核心的推理算法框**。
     - **纯离线优化 / 目标函数创新（Training-only / Optimization Formulation）**:
       - 如提出全新优化器（Optimizer Update Routine）、自监督表征预训练目标、离线直接偏好优化（Offline DPO Batch Update）等。推理时遵循标准的单向 Greedy/Sampling 解码，无需单独写推理算法，**只需写 1 个完整的训练/优化流程算法框**。
     - **端到端前向统一步长（Unified Forward / Step Loop）**:
       - 模型直接通过单次前向或标准因果展开即可完成完整业务闭环的系统。
- **KaTeX 伪代码排版技术规范 (KaTeX Array Layout Protocol)**:
  - **外层与框线**: 使用独立数学块 `$$...$$`，前后各空一行；内嵌 `\begin{array}{l}`；顶底边界使用学术双横线 `\hline\hline`，标题行与主体之间、`Require:` 声明与正文步骤之间使用单横线 `\hline`。
  - **标题与列表层级**: 每个算法上方配以 Typora 列表子项标题，缩进 2 格：
    `* Algorithm <N>: <Name> (<中文简述>):`
    框内第一行为加粗标题：`\textbf{Algorithm <N>: } \text{<Name of Algorithm>} \\`
  - **输入声明**: `\textbf{Require: }` 或 `\textbf{Input: }` / `\textbf{Output: }`，清晰列出网络参数、Prompt、生成画布长度 $L$、采样步数 $N$ 等关键变量。
  - **步骤行号与关键字**:
    - 每一步前附带加粗行号：`\textbf{1: }`、`\textbf{2: }`、`\textbf{10:} `（冒号后留空格）。
    - 控制流关键字必须全部加粗：`\textbf{repeat}`, `\textbf{until}`, `\textbf{for}`, `\textbf{to}`, `\textbf{down to}`, `\textbf{step}`, `\textbf{while}`, `\textbf{do}`, `\textbf{if}`, `\textbf{then}`, `\textbf{else}`, `\textbf{end if}`, `\textbf{return}`。
    - 循环/分支必须使用 `\quad` 严格缩进（一级 `\quad`，二级 `\quad\quad`，三级 `\quad\quad\quad`）。
  - **数学与注释规范**:
    - 赋值统一使用 $\gets$，采样统一使用 $\sim$，极值统一使用 $\arg\max$，指示函数统一使用 $\mathbf{1}[\cdot]$。
    - 行内步骤注释统一采用灰色文本：`\quad \text{\color{gray}\# <清晰的注释文本>}`。
  - **严禁使用非法 KaTeX 宏**: 严禁使用 KaTeX 不支持的 `\multicolumn`, `\toprule`, `\midrule`, `\bottomrule` 或外部 package 命令。

### Experiment
- Placed immediately after `Pipeline` to evaluate the mechanism established above.
- Open with a compact Mermaid research-logic overview diagram showing the study evidence chain (`Problem -> Learnability -> Predictability -> Analysis/Boundaries`).
- Merge all discussion of the same experiment/benchmark into one child bullet (strictly 1 single sentence combining setup and quantitative conclusion).
- Follow each experiment bullet with the principal cropped result table screenshot and its single `> [!NOTE]` callout. Never duplicate the same experiment across benchmarks.
- **No text table duplication**: Quantitative conclusions belong strictly in the single experiment bullet. Never dump an unformatted or redundant markdown/ASCII text table below that merely repeats the numbers already stated in the sentence.

### Critical Thinking
- Pure, encyclopedic reflection and objective critical analysis across 5 dimensions (each bullet strictly 1 concise sentence, matching the restrained Lilian Weng / Lil'Log tone):
  1. `Pros:`: Concrete architectural/methodological strengths (e.g., training-free integration, human editability, memory efficiency) without celebratory fluff. Include `Paradigm Demonstration:` only for verified milestone papers as a factual evidence inventory citing the specific downstream successor papers, foundation models, or open-source systems that adopted its core framework or formulation. Omit this bullet for ordinary papers.
  2. `Cons:`: Grounded failure mechanisms under `Failure Mode: <Name>:` specifying exact breakdown conditions, pathological regimes (e.g., context contamination under open-loop greedy decoding, distribution drift, reward hacking), and empirical error proportions if audited in the paper.
  3. `Trade-offs:`: Crisp cost-benefit engineering balance detailing what resource (multi-turn API latency, context window tokens, compute, batch-size lower bounds) was sacrificed for the target capability gain.
  4. `Empirical Support:`: Objective assessment of baseline fairness, benchmark/environment realism vs. synthetic cleanliness (e.g., simplified 3-API sandbox vs. noisy production web), training sample bias (e.g., positive-only trajectory bootstrapping vs. negative RL penalties), numerical precision (`Full` vs `Mixed`), and ablation gaps.
  5. `Future Directions:`: The logical next technical milestone exposed on the academic evolution tree (e.g., replacing open-loop greedy sampling with MCTS backtracking or online RL).
- Do NOT recap quantitative experiment results already covered in `Experiment`.

## Formatting and asset rules

### Citation metadata, authors, and research team
- Title line format:
  ```markdown
  **<Full Paper Title>**. <Authors> (<Affiliation / Research Team>). **<Venue>**, **<Year>**. [(Paper)](URL) [(Project)](URL) (Citations __N__)
```
- **Author list constraint**:
  - 1 to 3 authors: list all names (`Author 1, Author 2, Author 3`).
  - More than 3 authors: strictly truncate to first author plus et al.: `First Author et al.`.
- **Mandatory Affiliation / Research Team**: Append the primary research institution, key university/lab, or enterprise research team in parentheses immediately after the author string, e.g., `Shen Nie et al. (RUC & Ant Group)` or `Jacob Austin et al. (Google Research)`. This establishes immediate research lineage, compute tier, and institutional credibility upfront.
- **Mandatory citation count**: Include `(Citations __N__)` verified from Semantic Scholar (`[(S2)](URL)`), OpenAlex, Google Scholar, or Crossref. If truly unresolvable, write `(Citations __unknown__)`. Never omit this field.

### Formulas and callouts
- **Math delimiters & blank lines**: Strictly `$...$` for inline math; standalone `$$` blocks for display equations. Standalone `$$...$$` blocks (including inside `> [!NOTE]`, where blank lines start with `>`) must have a blank line before and after. Never place a display formula on the same line as a markdown bullet (`*`) or text. Never use LaTeX `\( ... \)` or `\[ ... \]`.
- **Unified `> [!NOTE]` callouts**: Every figure/table AND every on-demand derivation/detail block uses `> [!NOTE]` at the owning indentation level (zero plain `>` blocks, zero `补充说明` prefixes, zero bold formatting). Separate consecutive `> [!NOTE]` blocks by prose, an equation, a bullet, or an image.
- **Figure & Table NOTE**: Every embedded image must be immediately followed by exactly one `> [!NOTE]` at the same indentation level. First line must be a concise overview reusing original caption; followed by explanation using English visual anchors (`Top: ...`, `Left: ...`, `(b) ...`, `Row: ...`) that accurately match each panel's actual visual role and theoretical correspondence.
- **Asset capture & Visual QA**: After cropping/saving any figure, table, or algorithm image, **inspect the saved image directly** before referencing it. Every table screenshot must capture the **caption/header plus all principal data rows** (never leave a header-only or truncated crop); multi-panel figures must keep all cited subfigures intact; algorithm blocks must capture the full algorithm boundary including input, loop body, and output. Every number, hardware spec, and anchor in `> [!NOTE]` and the surrounding prose must be verified against both the visible image pixels and the paper source—never extrapolate or fill numbers from memory.
- **Asset extraction toolchain**: Use the bundled script `scripts/extract_assets.py` (resolved as an absolute path under this skill's own directory, see *Skill-relative script resolution*) for all figure, table, and algorithm extraction:
  1. *Locate targets in PDF*: `python3 scripts/extract_assets.py find --pdf <paper.pdf> --query "Algorithm 1"` (or `"Figure 1"`).
  2. *Render PDF page*: `python3 scripts/extract_assets.py render --pdf <paper.pdf> --page <N> --output /tmp/page_<N>.png`.
  3. *Visual coordinate calibration*: Call `view_image /tmp/page_<N>.png` to visually locate bounding box percentages (`--pct top,left,bottom,right`).
  4. *Crop with auto-trim*: `python3 scripts/extract_assets.py crop --image /tmp/page_<N>.png --pct <top,left,bottom,right> --trim --output assets/<note-file-base>.assets/<filename>.png` (supports direct PDF cropping via `--pdf <paper.pdf> --page <N>`).
  5. *arXiv direct extraction*: For arXiv papers, run `python3 scripts/extract_assets.py arxiv --id <arxiv_id_or_url> --output-dir assets/<note-file-base>.assets/` to unpack original vector/raster assets directly.
  6. *Visual QA*: Execute `view_image` on the cropped image to verify full visual integrity prior to embedding in the note.
- **Asset paths**: Save images locally to `assets/<note-file-base>.assets/<filename>` and reference with relative paths (`assets/<note-file-base>.assets/<filename>` or `./assets/<note-file-base>.assets/<filename>`).

## Source priority and PDF fallback

- **Priority**: Paper official publication (proceedings, DOI, OpenReview, arXiv) is sole ground truth > official project/code repo/appendix > Semantic Scholar / technical blogs as secondary aids for context, intuition, and citation counts.
- **PDF-first fallback**: When HTML/source is poor or unavailable:
  1. Read Title, Abstract, Intro, and Conclusion to establish missing capability, framework, and main claims.
  2. Scan all figures and tables before detailed reading; extract only claim-bearing visuals and their governing equations.
  3. Paraphrase core claims; never copy raw text walls, long derivations, or full abstracts into the note.

## Hard invariants (Completion checklist)

Before completing the summary, verify every invariant:
1. **Metadata line**: Begins with full paper title in bold; author list truncated to `First Author et al.` when > 3 authors; includes mandatory research team / institution in parentheses `(<Affiliation / Team>)`; contains mandatory `(Citations __N__)` or `(Citations __unknown__)`.
2. **Scoped brevity & zero meta-prefixes**: Every bullet across `Contribution`, `Motivation`, `Experiment`, and `Critical Thinking` is strictly **1 concise sentence** (~30–60 Chinese characters, no semicolon chaining, zero meta-prefixes like `单句说明……：`). `Core Mechanism` uses natural blog-style narrative flow and `1. / 2. / 3.` numbered lists instead of crammed run-on bullets, without `"首先、其次、最后"` or bloated transitions.
3. **Top-level orientation**: `Takeaway` is immediately followed by `Contribution` (single high-stature sentence establishing macro-level academic positioning and paradigm value).
4. **Pure motivation**: `Motivation` contains exactly 2 bullets (`Core Problem` and `Why Existing Routes Fail`) without leaking solution/method names.
5. **Blog-flow Core Mechanism & Pipeline continuity**: Organize `Core Mechanism` as 3–5 progressive `* <自然主题小节>` bullets (without `#`/`##`/`###` headings and without robotic `Core Formulation:` / `Component:` tags), routing cleanly to theoretical derivations, multi-module loops, or systems thresholds without fabricating constructs. Followed immediately by `Pipeline` before `Experiment`.
6. **Source-grounded micro-mechanism transparency**: Ban abstract hand-waving (e.g., "提取特征", "压缩瓶颈") and formula fabrication. Every equation, operator, tensor shape/memory bound ($H \times W \times C$, $6bch$), and threshold ($c \ge F/B$) must come faithfully from the paper source.
7. **Direct autonomous execution**: Immediately execute without scope/depth confirmation prompts.
8. **Language policy & Zero Bold in Body**: Every section uses concise Chinese-dominant prose with genuine English technical proper nouns preserved (`Motivation` / `Pipeline` / `Critical Thinking` use unbolded English Title Case prefix captions; `Core Mechanism` uses natural narrative titles and numbered lists). Strictly **zero `**...**` bolding** inside note bodies and `> [!NOTE]` callouts (bolding appears only on the top metadata line).
9. **Proper nouns vs. natural Chinese**: Preserve standard English terminology for real technical nouns (`Hierarchical VAE`, `SNR`, `VLB`, `Fourier Features`, `Vector Quantizer`, `Online Softmax`), while keeping ordinary descriptive titles and clauses in crisp natural Chinese (never leaving awkward 4–5 word pseudo-English phrases).
10. **Takeaway**: Exactly 1 Chinese-dominant mixed-language causal insight punchline (Mechanism + Innovation -> Solved Bottleneck), preserving English technical proper nouns without noun-stacking formulas (`Method = A + B + C`), quotes, code fences, or backticks.
11. **Pipeline & KaTeX pseudocode algorithm**: `Pipeline` presents the runtime/dynamic execution view of the method using pure KaTeX mathematical array pseudocode boxes (`\begin{array}{l}` with `\hline\hline` borders, bold line numbers `\textbf{1: }`, bold control keywords, mathematical assignments `\gets`, and `\color{gray}\#` comments). Never use Mermaid in Pipeline, and never output raw `\begin{algorithm}` LaTeX source blocks. Determine the number of algorithms strictly by the paper's operational architecture: write 3 algorithms for full-lifecycle models (e.g., pre-training, SFT with prompt-protection, and inference remasking in diffusion LLMs like LLaDA), write 2 decoupled algorithms when training and inference dynamics are separated (e.g., base diffusion forward/sampling, RL rollout/policy update), and write 1 focused algorithm when the work is single-phase (e.g., inference-only speculative decoding/tree search, or training-only optimization objective). Never generate redundant text tables duplicating bullet sentences.
12. **Figures, tables, Visual QA & NOTEs**: Every image is saved under `assets/<note-file-base>.assets/`, visually inspected after cropping (table screenshots must include header + full data rows; multi-panel figures must keep all cited panels unclipped), and immediately followed by a `> [!NOTE]` whose English visual anchors and numbers match both the image and the paper source. Every `extract_assets.py` invocation uses the absolute script path inside the skill directory (never a bare `scripts/...` relative to cwd), and skipped or failed extractions are reported explicitly instead of silently omitting figures.
13. **Delimiters, callout separation & foldability**: Math uses only `$...$` and standalone `$$...$$` with blank lines before/after (or `>` blank lines inside `> [!NOTE]`); all child content is indented with 2 spaces under its owning list item without added `#`/`##`/`###` headings; no two `> [!NOTE]` blocks touch consecutively.
14. **Unified `> [!NOTE]` detail & derivation container**: Never use plain `>` quote blocks or `补充说明` prefixes. Move `\begin{aligned}` proofs, symbol bounds, hyperparameter configurations, and ablation contrasts cleanly into `> [!NOTE]` blocks beneath the relevant paragraph/formula in `Core Mechanism` (and on demand in `Motivation` / `Critical Thinking`), keeping the main narrative focused on intuition and key equations.
15. **DDPM-grade mathematical transparency & LaTeX aesthetics**: Declare every symbol's dimensions and physical meaning (Zero Undefined Symbols); expand non-trivial posteriors, KL collapses, limit proofs, variable substitutions, variance identities, and numerical rewrites line-by-line via `\begin{aligned}` inside `> [!NOTE]` (paired with natural self-questions instead of rigid `Step 1..4` tags); keep parameter subscripts light ($\theta, \eta$), norms as `\|...\|_2^2`, `\mathbb{E}` subscripts compact, and arrow chains free of wide Chinese underbraces.
16. **Deterministic figure selection invariant**: Select core figures via method-section `\ref` citation priority or verified captions (`Overview`, `Architecture`, `Framework`, or theoretical `Illustration`); figures depicting empirical benchmarks, ablations, scaling curves, or experimental loss runs belong strictly in `* Experiment`; `> [!NOTE]` first line reuses the exact raw caption text.
17. **Editorial voice & tone**: Combine Hazy Research's roadmap-and-question flow, Maarten Grootendorst's intuition-first pacing, and Lilian Weng's encyclopedic restraint; ban exaggerated PR hype ("一举根治", "彻底消除", "完美解决"), AI filler ("并非……而是……", "其实只干了一件很通透的事", "自然落为三步闭环", "首先、其次、最后"), and juvenile slang ("刹车片", "死胡同", "蒙着眼睛").
