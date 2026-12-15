---
name: paper-summary
description: 仅用于增量论文笔记的 Typora Markdown 排版、元数据、公式、算法框和图表规范。内容由 knowledge-aware-learning 负责。
---

# 论文增量排版

只排版已筛选的内容。若直接收到论文而非已筛选的稿件，先读取 knowledge-aware-learning 的知识匹配、内容与自动维护规则，并在同一流程中完成一次增量分析；当前排版规范已加载，不得重复加载或递归调用。缺少主技能时仅排版已有稿件，说明缺项，不另跑完整总结。

## 必备结构
增量去重只压缩重复讲解，不能省掉标题、Motivation 或 Prerequisite。第一行使用唯一的 Markdown 一级标题，写完整原文题名，不以加粗行或文件名代替。元数据另起一行，不重复题名。正文仍用可折叠列表，顺序如下：

```markdown
# <Full Paper Title>

<Authors> (<Affiliation / Research Team>). **<Venue>**, **<Year>**. [(Paper)](URL) [(Project)](URL) (Citations __N__)

* Takeaway

  <核心增量>

* Motivation

  <现有做法 → 具体瓶颈或反例 → 本文要解决的问题和约束>

* Prerequisite

  * **<必要概念或符号>**：<最短提示；指出后文哪一步依赖它。>
  * **<适用假设>**：<若不成立，哪个结论会失效。>

* Core Mechanism

  <已筛选的关键机制>
```

Prerequisite 紧挨 Core Mechanism 之前。列出被压缩但后文实际依赖的前提，已知内容一句回忆，陌生处补最短解释；若无额外前提，明确说明，不凑条数。后续依次按需保留 Pipeline、Experiment、Critical Thinking。以已核验的原文为准，不编造元数据、公式或数值。
### 文首元数据行
- **作者截断**：1–3 位作者写全名；4 位及以上写 `First Author et al.`。
- **团队与引用数**：作者后必须附括号注明主要研究机构/团队，如 `(RUC & Ant Group)`；末尾必须带核实后的引用数 `(Citations __N__)`（来自 Semantic Scholar、OpenAlex、Google Scholar 或 Crossref，实在无法核实时写 `(Citations __unknown__)`）。没有可核实项目页时省略 `[(Project)](URL)`。

## 格式规范
- **中文为主，术语保留英文**：正文使用自然流畅的中文，真正的专业名词、架构和指标名（如 `VLB`、`SNR`、`STE`、`Online Softmax`、`FID`）保留英文；避免把普通中文描述硬写成多词英文短语。
- **自然简洁与克制加粗**：表达精炼直接（通常 1–2 句把因果讲透即可，不设机械的字数或单句/分号禁令）；允许对**核心结论词、关键概念和小节引导词**适度使用 `**...**` 加粗以提供扫读锚点，避免整段乱加粗。
- **Typora 列表折叠层级**：主章节使用顶层列表项 `* Section Name`，所有子内容（段落、公式、图片、`> [!NOTE]`、列表）统一缩进 2 空格；正文内不插入 `#`/`##`/`###` 标题。编辑已有笔记时保留原有的 frontmatter、标题、目录与无关内容。
- **统一 `> [!NOTE]` 承接图注与细节**：不用普通 `>` 引用块，不加“补充说明：”等冗余前缀。每张图片紧跟一个同级缩进的 `> [!NOTE]`（首行复用原 caption）；任意两个 `> [!NOTE]` 之间必须用正文、公式或图片隔开，防止渲染合并。
- **干净的数学排版与按需推导**：行内公式用 `$...$`，独立公式用 `$$...$$` 且前后各空一行（在 `> [!NOTE]` 内用单独的 `>` 空行），严禁使用 `\(...\)` 或 `\[...\]`。标量/模型参数下标保持非加粗（如 $\theta, \eta$）。只在上下文中顺手解释理解当前公式必需的关键符号，不堆砌符号声明表；仅当某步推导对理解核心洞察确实关键时，才放在紧随公式的 `> [!NOTE]` 中用 `\begin{aligned}` 展开。
- **图表提取与核验**：提取论文图表、筛选框架图/实验图以及 Visual QA 的完整规范见本 skill 目录下的 `references/assets.md`。调用 `scripts/extract_assets.py` 时务必解析为**本 `SKILL.md` 所在目录的绝对路径**，图片统一保存至 `assets/<note-file-base>.assets/`。
- 统一使用 **KaTeX 原生数学环境伪代码框**（`\begin{array}{l}`、顶底 `\hline\hline`、分隔 `\hline`、加粗行号 `\textbf{1: }`、加粗控制关键字、`\gets` 赋值、`\quad` 缩进、`\color{gray}\#` 灰色注释）；不使用 Mermaid、不输出原生 `\begin{algorithm}` 代码块、不使用 KaTeX 不支持的宏（如 `\multicolumn`、`\toprule`）。算法框数量按论文实际阶段自然决定。
