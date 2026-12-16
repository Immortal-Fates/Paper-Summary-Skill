---
name: paper-summary
description: 仅用于增量论文笔记的 Typora Markdown 排版、元数据、公式、算法框和图表规范。内容由 knowledge-aware-learning 负责。
---

# 论文增量排版

只做 Typora 呈现与验收。已有筛选稿直接排版，缺证据标出，不重跑学习。直接收到论文总结任务时，标记本规范已加载，复用上下文中的 knowledge-aware-learning；否则先查同客户端已发现的入口，再依次查 ~/.pi/agent/skills、~/.codex/skills、~/.gemini/skills、~/.agents/skills 下的 knowledge-aware-learning/SKILL.md，最后查本文件真实目录上两级的 skills/knowledge-aware-learning/SKILL.md（子模块布局）。取首个可读入口及其 references/paper.md，在当前任务内遵循其知识匹配、内容核验和自动维护规则一次，随后按本规范验收，不回调、不递归、不另跑总结。缺少主技能时只排版已有稿件，说明限制。

## 论文笔记保存

单篇和批量均默认每篇写入各自论文目录的 `NOTES.md`，图表用相对路径 `assets/NOTES.assets/`。不自动加版本号。仅用户明确要求另存或不覆盖时改用指定文件名，未指定名称且需避开冲突时先询问；另存图表目录随笔记主文件名变化。
写前先读已有的 `NOTES.md` 和已存在的另存目标，保留原笔记、批注、元数据和资产。仅在明确授权范围内合并，写后回读核对；需修改已有笔记但未获授权时，先询问，不覆盖、不另起版本，也不写入该篇图表。批量中多篇共用同一目标时先确认各篇目录。

优先使用本目录 scripts/note.py，按 [命令示例](README.md) prepare → render → validate。仅获授权刷新元数据时用 refresh-metadata，不重排正文。未知链接明示 unknown，不生成假链接。

## 结构验收
保留 YAML aliases，唯一 H1 是展示名，默认完整原题，可指定 PSD。重排和刷新保留手改标题。元数据另起一段，以完整原题开头，已有句末标点不重复。方法型按下列顺序用 Markdown 二级标题独立成节；其他类型依主技能按证据适配，理论或综述无流程、实测时省略对应节，不凑算法框。

```markdown
# <Display Title>

<Full Paper Title>. <Authors> (<Affiliation / Team>). **<Venue>**, **<Year>**. [(official)](SourceURL) arXiv 首发：YYYY-MM-DD. 阅读版本：arXiv:<IDvN>. [(Paper)](URL) [(OpenAlex)](URL) (Citations __N__)

## Takeaway

<核心变化与有条件的判断>

## Motivation

<已有锚点、瓶颈与目标>

## Contribution

<相对已有工作的创新对比>

## Prerequisite

<实际依赖和假设>

## Core Mechanism

<按依赖展开 Why、直觉、How、算例和边界>

## Pipeline

<阶段、算法框及逐步时序>

## Experiment

<配置、基线与分母、主结果、消融、开销及证据缺口>

## Critical Thinking

<区分原文、反例和可证伪推论>
```

验收时逐项对照内容稿。去重只删重复解释，不丢关键公式、排序坐标、校准统计与约束、参数、失败分支或证据定位。算法框须能对应正文的离线与在线阶段、输入可用时点与更新顺序；不能用框替代时序解释。缺项交由当前内容流程补核或显式标注，不编造。

### 文首元数据行

prepare、render 与 refresh-metadata 默认联网自动取证，无需人工提供录用信息；--offline 禁网，validate 只读离线。按完整题名和有序作者名单逐项核对，记录可回查的来源链接。会议官网正式入选、期刊正式刊载或 OpenReview 明确录用 > DBLP / OpenAlex 正式出版记录 > 作者明确声明（arXiv comments / journal-ref） > arXiv 回退。投稿、在审、论坛页面、预印本索引均不算录用。保留 workshop 名称，不得推为主会；将录用或刊载年份、arXiv v1 首发日期、实际阅读版本分列，不能用最新版代替本地阅读版；离线、查询失败或较弱证据不降级。保留自定义 H1、作者前的完整题名、论文与索引链接及引用数。

- **作者截断**：1–3 位作者写全名；4 位及以上写 `First Author et al.`。
- **团队与引用数**：作者后必须附括号注明主要研究机构/团队，如 `(RUC & Ant Group)`；末尾必须带核实后的引用数 `(Citations __N__)`（来自 Semantic Scholar、OpenAlex、Google Scholar 或 Crossref，实在无法核实时写 `(Citations __unknown__)`）。只附核实过的项目或索引链接，机构等未知项明示未核实。

## 格式规范
- **中文为主，术语保留英文**：正文使用自然流畅的中文，真正的专业名词、架构和指标名（如 `VLB`、`SNR`、`STE`、`Online Softmax`、`FID`）保留英文；避免把普通中文描述硬写成多词英文短语。
- **自然简洁与克制加粗**：表达精炼直接（不设句数或字数限制）；允许对**核心结论词、关键概念和小节引导词**适度使用 `**...**` 加粗以提供扫读锚点，避免整段乱加粗。
- **正文排版**：段落、图表、图注和独立公式按正常块级排版，不统一缩进；节内可用列表和三级标题。编辑已有笔记时保留原有的 frontmatter、标题、目录与无关内容。
- **统一 `> [!NOTE]` 承接图注与细节**：新增图注不用普通 `>` 引用块，不加“补充说明：”等冗余前缀。每张图片紧跟一个`> [!NOTE]`（首行复用原 caption）；任意两个 `> [!NOTE]` 之间必须用正文、公式或图片隔开，防止渲染合并。
- **干净的数学排版与按需推导**：行内公式用 `$...$`，独立公式用 `$$...$$` 且前后各空一行（在 `> [!NOTE]` 内用单独的 `>` 空行），严禁使用 `\(...\)` 或 `\[...\]`。标量/模型参数下标保持非加粗（如 $\theta, \eta$）。只在上下文中顺手解释理解当前公式必需的关键符号，不堆砌符号声明表；仅当某步推导对理解核心洞察确实关键时，才放在紧随公式的 `> [!NOTE]` 中用 `\begin{aligned}` 展开。
- **图表提取与核验**：提取论文图表、筛选框架图/实验图以及 Visual QA 的完整规范见本 skill 目录下的 `references/assets.md`。调用 `scripts/extract_assets.py` 时务必解析为**本 `SKILL.md` 所在目录的绝对路径**，图片统一保存至 `assets/<note-file-base>.assets/`。
- 有算法时使用 **KaTeX 原生数学环境伪代码框**（`\begin{array}{l}`、顶底 `\hline\hline`、分隔 `\hline`、加粗行号 `\textbf{1: }`、加粗控制关键字、`\gets` 赋值、`\quad` 缩进、`\color{gray}\#` 灰色注释）；不使用 Mermaid、不输出原生 `\begin{algorithm}` 代码块、不使用 KaTeX 不支持的宏（如 `\multicolumn`、`\toprule`）。算法框数量按论文实际阶段自然决定。
