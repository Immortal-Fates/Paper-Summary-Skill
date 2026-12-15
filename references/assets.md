# Paper Summary Asset Extraction & Visual QA Reference

本文件供 `paper-summary` 及其衍生技能在提取论文图表、校验截图和执行 PDF 回退阅读时参考。

## 1. 脚本路径解析

本技能内置脚本 `scripts/extract_assets.py` 位于 `paper-summary` 技能目录下。由于运行时的当前工作目录通常是用户的笔记库或论文目录，调用任何子命令前必须先将其解析为**技能目录下的绝对路径**：

```bash
python3 <paper-summary-skill-dir>/scripts/extract_assets.py <subcommand> ...
```

不要直接执行相对路径 `python3 scripts/extract_assets.py`，也不要在未实际运行命令的情况下宣称图表提取成功。若某张图表提取失败或跳过，需明确说明。

## 2. 常用工具链命令

先确认笔记写入权限。默认笔记为 `NOTES.md`，下文的 `<note-file-base>` 默认为 `NOTES`，仅明确另存时替换为实际笔记主文件名。图片统一保存到笔记同级目录的 `assets/<note-file-base>.assets/<filename>`，并在 Markdown 中使用相对路径引用（`assets/<note-file-base>.assets/<filename>`）。

1. **扫描全量图表清单（推荐先运行）**：
   ```bash
   python3 <skill-dir>/scripts/extract_assets.py scan-figures --source <tex-dir-or-pdf>
   ```
   自动提取图号、文件路径、Label、Caption 以及定义/首次引用的章节。
2. **arXiv 源码直接解包原图**：
   ```bash
   python3 <skill-dir>/scripts/extract_assets.py arxiv --id <arxiv_id_or_url> --output-dir assets/<note-file-base>.assets/
   ```
3. **在 PDF 中定位图表页码**：
   ```bash
   python3 <skill-dir>/scripts/extract_assets.py find --pdf <paper.pdf> --query "Figure 1"
   ```
4. **渲染 PDF 单页用于坐标校准**：
   ```bash
   python3 <skill-dir>/scripts/extract_assets.py render --pdf <paper.pdf> --page <N> --output /tmp/page_<N>.png
   ```
5. **查看渲染图定位裁剪框（`--pct top,left,bottom,right`）并自动裁边**：
   ```bash
   python3 <skill-dir>/scripts/extract_assets.py crop --image /tmp/page_<N>.png --pct <top,left,bottom,right> --trim --output assets/<note-file-base>.assets/<filename>.png
   ```
   也支持直接对 PDF 页面裁剪（传 `--pdf <paper.pdf> --page <N>`）。其他可用子命令：`info`（查看页数与尺寸）、`extract-raw`（通过 `pdfimages` 提取嵌入位图）。

## 3. 按证据选图，不限定数量

1. **先扫描再选图**：优先用 `scan-figures` 获取所有图表的真实 Caption 与引用位置，避免盲猜。
2. **方法章节优先**：在方法章节（如 `Method` / `Approach` / `Architecture`）首次被 `\ref{fig:...}` 引用的总览或机理图，优先放入 `Core Mechanism`。
3. **优先取原图表而非重绘或重复抄表；按论点就近放置**：
   - `Core Mechanism` 优先放框架总览、架构图、工作流或机理示意图（Caption 常含 `Overview`, `Architecture`, `Framework`, `Pipeline`, `Workflow`, `Illustration`）。
   - 实验对比、消融、Scaling 曲线、实测 Loss 曲线、评测表（Caption 常含 `Benchmark`, `Comparison`, `Ablation`, `Results`, `Evaluation`, `Scaling`）有对应实测章节时放入 `Experiment`。
4. **图注绑定原文 Caption**：每张图片下方紧跟一个同级缩进的 `> [!NOTE]`，首行直接复用真实 Caption（如 `Figure 1: Overview of ...`），随后用清晰视觉锚点（`Left:`、`Right:`、`(a)`、`Row:` 等）解释各面板含义。

## 4. Visual QA 检查

保存任何图表截图后，**必须直接查看保存后的图片文件**再写入笔记：

- **表格截图**：必须包含完整表头/标题和主要数据行，不能截断。
- **多面板图**：被引用的所有子图必须完整保留。
- **图文一致**：正文与 `> [!NOTE]` 中提到的数值、硬件配置和面板锚点必须同时与截图可见内容及论文原文一致，不凭记忆补全。

- **读图指引**：原编号和图注之后指出先看哪个轴、面板或行列，固定什么、比较什么、读出什么差异及证据边界。缺图时保留原文定位和文字解释，不造图注或占位链接。
- **路径回读**：从最终笔记所在目录逐条解析新图片相对路径，检查大小写、文件存在、非空且能解码，核对图片与图号，禁止绝对路径、越界和覆盖原资产。移动或改名后重查；未完成视觉核验时明确说明。

## 5. 信源优先级与 PDF 回退阅读

- **信源优先级**：论文正式发表版（会议/期刊/OpenReview/arXiv）> 官方代码库/项目页/附录 > Semantic Scholar 或技术博客（仅作背景、直觉和引用数辅助）。
- **无 LaTeX 源码时的 PDF 阅读顺序**：
  1. 先读 Title、Abstract、Introduction 和 Conclusion，明确核心问题、方法和主要结论；
  2. 通览全部图表，仅抽取支撑核心论点的关键图表与对应公式；
  3. 用自己的话提炼核心机理，不直接搬运大段原文或整篇摘要。
