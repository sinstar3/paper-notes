# 阅读笔记复核记录 · 投影式不完整多视图聚类

## S2 状态
- 结果：通过（`errors: []`）
- SHA-256：`cdd318f2e248a8fe4d03e975fab8a1ac5f7c7f0f44f60183d76509aef48ea74d`
- 公式：77；图片：5
- 笔记无 YAML front matter，标题回退为文件名 `投影式不完整多视图聚类`，与 h1、译文标题、HTML title 一致。
- 溯源标签扫描：首次检查发现第 107 行"原 PDF 截图"标签，已删除；复查 `errors: []`。笔记正文/图注/alt 现无"原 PDF 截图"、页码、bbox、坐标等生产标签。

## 标题一致性
- 译文 LaTeX 标题 = 笔记 h1 = 文件名 = 目标 HTML `<title>`：`投影式不完整多视图聚类`
- 英文原题：Projective Incomplete Multi-View Clustering。

## 原始图像溯源（裁剪自原始 PDF）
| 资产 | 原文编号 | PDF 页 | bbox（pt） | 内容 |
|---|---|---|---|---|
| original-table2.png | 表 II | 7 | [50,56,562,266] | BBCSport + Handwritten ACC/NMI |
| original-table3.png | 表 III | 7 | [50,265,562,470] | Caltech7 ACC/NMI |
| original-table4.png | 表 IV | 8 | [50,56,562,265] | Caltech7 ACC/NMI/Purity |
| original-table5.png | 表 V | 8 | [50,265,562,470] | Animal ACC/NMI/Purity |
| original-table6.png | 表 VI | 11 | [49,185,300,300] | 运行时间 |
- 裁剪清单：`_crop_manifest.json`；crop_pdf_assets.py --scale 3；source_sha256=deefab015b7dfc20e58aa2e7957a265b17f1e35598a644ccf64dfce4c6532b79；各资产 bbox/尺寸/哈希见 `note/images/assets.json`。

## 数值与原文核对
- 四数据集样本数/视图数/维度：与 _raw.txt 第 693–809 行一致（BBCSport 116 样本 4 视图；Handwritten 10 类 200 样本 5 视图；Caltech7 1474 样本 6 视图含 40/1984 极端维度；Animal 10158 样本 2 视图 4096 维）。
- 实验结论 1–4（Caltech7 提升幅度、MF 类低 18%/10%、缺失填补失真、临界缺失率、t-SNE）逐条对应 _raw.txt 第 1150–1199 行。
- 求解公式：Y-Step 闭式解（式 11）、P-Step 正交普氏（式 18–20）与译文 main.tex 的 eq:c11/c18/c19/c20 一致。
- 图正则消融以 $\beta=0$ 近似（作者明示难以严格消融），与 _raw.txt 第 1215–1223 行一致。

## 来源核验
- DOI 10.1109/TNNLS.2023.3242473 经 [DOI 官方页](https://doi.org/10.1109/tnnls.2023.3242473)、[PubMed 37022886](https://pubmed.ncbi.nlm.nih.gov/37022886/)、PDF 页眉交叉验证；在线优先 2023-02-10，纸质 Vol35 No8 Aug2024 pp10539–10551。

## 边界与未决
- 文件夹标注 2023（在线优先年份），PDF 页眉为 2024 纸质卷期——属版本差异，非虚构。
- t-SNE（图 3）与曲线图（图 2、4–7）未嵌入笔记，结论按正文表述；完整数值以原表为准。
- `code/` 目录为作者公开代码，本次翻译与笔记未改动。
