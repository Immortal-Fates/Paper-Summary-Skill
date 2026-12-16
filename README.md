# paper-summary

面向 Typora 的增量论文笔记排版与验收。可单独整理已有稿件；直接总结论文需同时安装 knowledge-aware-learning，由后者一次完成知识锚点匹配、逻辑重构、证据核验和默认领域维护。要求只读可禁止维护。不会递归生成第二份总结。

将本目录链接到所用客户端的 skills/paper-summary（Pi、Codex 或 Gemini），保留 references、templates 与 scripts。已有入口先核对实际路径，不覆盖。示例：「用 paper-summary 总结这篇论文，只读，不更新档案。」

可编辑展示名与完整原题开头的独立元数据之后主章节采用 Markdown 二级标题。方法论文依次为 Takeaway、Motivation、Contribution、Prerequisite、Core Mechanism、Pipeline、Experiment、Critical Thinking；其他类型按证据适配。保留关键公式、算法时序、原图表和比较条件，允许适度加粗，不限制句数。

详见 [排版与验收](SKILL.md) 和 [图表工具及核验](references/assets.md)。未经明确授权不改原笔记。

## 工具链（Python 3.9+）

先检查目标及资产；命令示例在本技能目录运行，D 指单篇论文目录。默认发送题名、arXiv ID 和 DOI 至公开服务，不上传正文；--openalex 仅兼容旧命令。失败保留已知值。Agentero metadata.json 提供原题、作者等；版本取明确字段、文件名或同 ID PDF 首页（可选 pdftotext）。人工核对机构等后用 JSON 补充，如 {"affiliations":"City University of Hong Kong, Huawei Technologies"}。勿覆盖原 metadata.json。

prepare、render 与 refresh-metadata 默认联网自动取证，无需人工提供录用信息；--offline 禁网，validate 只读离线。按完整题名和有序作者名单逐项核对，记录可回查的来源链接。会议官网正式入选、期刊正式刊载或 OpenReview 明确录用 > DBLP / OpenAlex 正式出版记录 > 作者明确声明（arXiv comments / journal-ref） > arXiv 回退。投稿、在审、论坛页面、预印本索引均不算录用。保留 workshop 名称，不得推为主会；将录用或刊载年份、arXiv v1 首发日期、实际阅读版本分列，不能用最新版代替本地阅读版；离线、查询失败或较弱证据不降级。保留自定义 H1、作者前的完整题名、论文与索引链接及引用数。

自动查询本年度 NeurIPS、ICML、ICLR 公开主会节目表（要求明确 Accept 和 Conference 轨道）、OpenReview 公开决定、DBLP、OpenAlex 正式出版记录及 arXiv 作者声明。会议索引可能较大；覆盖并不穷尽，限流、结构变化或身份不符时跳过，不代表未录用。prepare 输出 publications 中的来源与证据，笔记保存来源链接。仅在需要补证时才使用 --verified 的 publications；同级保留旧证据。仅有预印本时以首发年为准，未知不取更新年份。

```sh
python3 scripts/note.py prepare "$D"
python3 scripts/note.py render "$D" --body body.md --display-title PSD
python3 scripts/note.py validate "$D"
python3 scripts/note.py refresh-metadata "$D"
python3 -B -m unittest discover -s tests -v
```

body.md 仅含正文，从 Takeaway 开始，节名见上；支持旧式星号列表、编号或 Markdown 标题。理论、综述和其他稿在 render 与 validate 同传 --kind theory、survey 或 other，可省 Pipeline、Experiment。用 [extract_assets.py](references/assets.md) 提取图表并目检；正文写 ![图1](fig.png)，下一行写 > 原图注，自动补 assets/NOTES.assets/ 和 NOTE。--note 指定其他 Markdown 文件名时资产目录随之变化。静态校验不替代图像目检、KaTeX 试排或事实核查。

默认不覆盖 NOTES.md。refresh-metadata 只替换可识别的文首元数据行，已有值优先，明确核验字段与匹配的在线结果除外。仅经授权全量替换正文时才传 --replace-sha256 加已审阅版本的哈希；先备份并把手写内容合入正文，工具保留 YAML 和展示名，不代做正文合并。
