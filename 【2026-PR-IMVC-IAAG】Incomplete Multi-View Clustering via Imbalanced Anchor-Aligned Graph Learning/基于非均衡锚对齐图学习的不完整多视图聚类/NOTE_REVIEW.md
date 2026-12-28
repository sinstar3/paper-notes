# 阅读笔记复核记录 — 基于非均衡锚对齐图学习的不完整多视图聚类

## 来源与对齐
- 笔记：`基于非均衡锚对齐图学习的不完整多视图聚类.md`，按 `paper-reading-notes` 技能 governance 与 S0→S3 流程产出。
- 对照源：已核验的中文 LaTeX 译稿（同目录 `.tex`）与原始 PDF（`raw.txt` 为逐页文本抽取）。
- 对齐日期：2026-12-03。
- 中文题目、文件名、front matter title、HTML `<title>`/`<h1>` 均一致为「基于非均衡锚对齐图学习的不完整多视图聚类」。

## S2 结构检查
- 命令：`python scripts/check_notes.py <笔记> --report _note_check.json`
- 结果：`errors: []`，标题与文件名一致，公式 57、图片 4，本地图片路径全部有效。
- 笔记输入字节 SHA-256：`8fdb3f245fcf89e52ef2b23dcb9b0c712316449dfc9626f3d7037fa6ebd04c4d`。
- 图片：`images/fig1.png`、`images/table2.png`、`images/table5.png`、`images/table6.png`（表格为原 PDF 截图，保留表号与完整表头）。

## S3 HTML 导出（2026-12-03）
- 命令：`python scripts/render_html.py <笔记> --out "<论文目录>/基于非均衡锚对齐图学习的不完整多视图聚类-HTML" --expected-sha256 "8fdb3f245fcf89e52ef2b23dcb9b0c712316449dfc9626f3d7037fa6ebd04c4d"`。
- 输出：`基于非均衡锚对齐图学习的不完整多视图聚类-HTML/index.html`（standalone 模板，离线 katex/style.css 已复制）。
- 校验：build.json title/sha256/formulas=57/images=4/errors=[]；`<title>` 与 `<h1>` 均为中文译题且仅 1 个 h1；4 张 `<img>` 相对路径全部存在；katex.min.js×2、katex.min.css×1、style.css 已复制；无「待确认」标记。
- 复核状态：待人工审核（内容编辑会使此哈希失效）。本次仅补导出 HTML，笔记内容未改动。
