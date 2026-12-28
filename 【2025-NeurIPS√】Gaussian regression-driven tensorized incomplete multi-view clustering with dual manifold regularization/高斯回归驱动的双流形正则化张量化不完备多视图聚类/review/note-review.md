# 笔记复核记录（S2 / S3）

## 交付物

- 笔记 md：`高斯回归驱动的双流形正则化张量化不完备多视图聚类.md`（六章 + 来源齐全）
- HTML：`../高斯回归驱动的双流形正则化张量化不完备多视图聚类-HTML/index.html`
- 官方来源：NeurIPS 2025 proceedings PDF 与 OpenReview forum（见 evidence-ledger.md）

## S2：结构检查（check_notes.py）

- 命令：`python scripts/check_notes.py <note.md> --report review/note-check.json`（技能目录下执行）
- 结果：错误数 **0**；报告见 `review/note-check.json`
- 输入 SHA-256（即审核 hash，后续 S3 锁定）：`7ade10344a222747bcc195391c3ba7aee9995f3f9280be6ceebd2a6b98629907`
- 公式数：166（保留原文编号（1）–（7）、（11）、（20）等，行内 `\(\)`、独立 `$$…\tag{N}$$`）
- 图片数：9（assets/note-tab1..4.png 原 PDF bbox 裁剪；images/fig1..5.png 复用译文图）
- 标题一致性：md 文件名 / front matter title / h1 均等于核实中文题目「高斯回归驱动的双流形正则化张量化不完备多视图聚类」
- 引用格式：全篇 Markdown `[N]` 风格；`grep` 扫描 `cite{`/`ref{` 残留 **0 处**
- 维度/公式号/数值/设置/数学边界/相对资源/表格全宽裁剪：逐项核对通过（数值台账见 evidence-ledger.md）

## S3：HTML 导出（render_html.py，用户已跳过人工批准门槛）

- 命令：`python scripts/render_html.py <note.md> --out <...-HTML> --expected-sha256 7ade10344a222747bcc195391c3ba7aee9995f3f9280be6ceebd2a6b98629907`
- 导出成功，生成 `index.html`、`build.json`、`style.css`、`katex/`（含 css/js/auto-render/字体）、`assets/`、`images/`
- `build.json`：`sha256=7ade10344a222747bcc195391c3ba7aee9995f3f9280be6ceebd2a6b98629907`、`errors=[]`、`formulas=166`、`images=9`
- HTML 核对（Python 脚本实测，非目视）：
  - `<title>` 与 `<h1>` 各 1 个，均等于核实中文题目（TITLE_MATCH / H1_MATCH = True）
  - KaTeX CSS + JS + auto-render 齐全，delimiters 含 `$$…$$`（display）与 `\(\)`（inline）
  - 9 个 `<img>` 相对路径全部存在（MISSING = []）
  - 侧边栏目录锚点、移动端表格滚动、公式溢出样式由模板提供
- S2 之后未再编辑笔记 md；导出 hash 与当前 md SHA-256 一致

## 原文疑点（照录 translation-review.md，笔记对应处已标注，不当结论/不擅自修正）

1. **谱聚类 vs k-means**：摘要/正文（line178）写对拼接系数左奇异向量做谱聚类，算法 1（line582）末行写 k-means。笔记四节 1.4 末照录两处，标注疑点 1。
2. **[2] 与 [22] 重复**：同一文献两个编号。来源部分仅一条标准参考文献，未展开参考文献列，此处记录备查。
3. **[10] 与 [49] 页码不一致**：原 PDF 两处页码表述不同。笔记未引用具体页码结论。
4. **式（43）乱码**：附录 A.5 收敛证明中式（43）原 PDF 为乱码，译文删除。笔记四节 2 定理 1 处标注疑点 4。
5. **checklist 理由为译者补写**：NeurIPS checklist 第 3/6/7/14 题理由依正文补写，原 PDF 未逐题给出。笔记未引用 checklist 理由作证据。

另有表 2 内可复核现象：Yale3「仅 GRN」行 ACC=7.88% 低于「全关」行 43.03%，与作者「移除 GRN 显著下降」的文字叙述方向相反。笔记照录表中数值与作者表述并注明，不代作者消解；此为表内事实，不属于上述 5 条登记疑点。

## 清理

- 自产 `_` 前缀临时文件（工作区根目录 15 个：`_verify_html.py`、`_check_tab1.py`、`_tables_dump.txt`、`_note_crop_manifest.json`、`_bbox*.py/txt`、`_crop*.py`、`_dump_pages.py`、`_make_crops.py`、`_pages_dump.txt`、`_probe_pdf.py`、`_table_bounds.py` 等）已全部删除。
- 保留不动：译文本次任务前已存在的 `images/_inspect_p02/p09/p21.png`、`_bibitems.tex`、`_table1_full.tex` 以及工作区根预存的 `_tmpmathtest/`、`_work/`——这些非本任务自产，依「不碰译文/其他目录」要求未删除。
- 正式交付仅保留笔记 md、HTML 目录、review 台账（`evidence-ledger.md`、`note-check.json`、`note-review.md`）、`assets/` 四张裁剪表图与 `images/fig1–5.png`。
- 未修改译文 tex、code/、数据集或其他论文目录；笔记 md 在 S2 后未再编辑，HTML 导出 hash 与当前 md 一致。
