# 证据台账（Evidence Ledger）

> 本文件是溯源标签的唯一存放处。论文笔记正文、图注、alt 文本与 HTML 中不得出现这里的页码、bbox、OCR/校验说明等溯源标签。

## 来源 PDF

- 来源标签 `PDF-SOURCE`：原始英文 PDF（论文文件夹根部）`Sample-Level Cross-View Similarity Learning for Incomplete Multi-View Clustering.pdf`（AAAI-24，SCSL）。
- 来源标签 `PDF-SHA256`：`e3a5d914c6c82162d0ba2c88f54f34fc2f60ecbf955e3ebc092f9f475b0c21e0`（由 note/images/assets.json 记录，裁剪脚本核对）。
- 页尺寸：约 595.3 × 841.9 pt（A4）。文本宽约 x=36→560（双栏）；页眉/页码在 y<40 与 y>790。

## 中文题目核实

- 来源标签 `TITLE-VERIFY`：英文原题见 PDF 首页标题 `Sample-Level Cross-View Similarity Learning for Incomplete Multi-View Clustering`；会议 AAAI-24，缩写 SCSL。
- 中文定稿：`面向不完整多视图聚类的样本级跨视图相似性学习`。忠实对应：Sample-Level=样本级、Cross-View Similarity Learning=跨视图相似性学习、Incomplete Multi-View Clustering=不完整多视图聚类。

## 图表裁剪溯源（页码 + bbox + 校验）

所有 bbox 用 PyMuPDF 坐标（pt），scale=3 导出 PNG。裁剪前先量水平跨度（span=single 单栏 / full 全宽）。用 `page.get_text(clip=Rect(...))` 校验裁剪区包含完整表头、数值与表注；本环境无图像输入，改用文本抽取 + 墨迹覆盖率核对，不靠肉眼。

| 资产 | PDF 页 | bbox (x0,y0,x1,y1) | span | 校验要点 |
|---|---|---|---|---|
| note/images/original-table-2.png | 5 | (325,208,556,312) | single | 含表头 `Datasets MSRCV ORL ProteinFold Wiki CCV SUNRGBD`、6 行数据集的 Size/#Classes/#Views/#Features；表注 `Table 2: Datasets used in our experiments.` |
| note/images/original-table-3.png | 6 | (88,52,530,460) | full | 跨双栏全宽；含 ACC/NMI/Purity 三段、10 个方法（含 Proposed）六列数值、`'-' means out of CPU memory` 表注 |
| note/images/original-table-4.png | 6 | (80,466,530,550) | full | 跨双栏全宽；含 w/ 与 w/o 两行、表注 `Table 4 ... with and without the Laplacian regularization term` |
| note/images/original-figure-2.png | 7 | (54,52,558,266) | full | 六数据集 ACC 子图、缺失率 0.2–0.8、图例 10 方法、`Figure 2: ACC metrics ... different missing rates` 图注 |
| note/images/original-figure-3.png | 7 | (316,292,563,465) | single | (a) β/λ 敏感性 (b) 收敛曲线、`Figure 3: Sensitivity analysis ... MSRCV datasets` 图注 |

- 来源标签 `CROP-TOOL`：`python scripts/crop_pdf_assets.py --pdf <原PDF> --manifest <清单> --out note/images --scale 3`，输出 5 个资产与 assets.json（source_sha256 见上）。
- 来源标签 `INK-COVERAGE`：跨栏表 table-3 在译 PDF 第 7 页左右半墨迹覆盖比约 0.90，右半 SUNRGBD 的 Purity 值（35.93/34.89/33.37/32.92/27.06/13.06）在文本层可检索，确认跨栏右半真实渲染。

## 数值与公式溯源

- 来源标签 `EQ-SOURCE`：原文式 (1)–(15) 见原 PDF 第 3–5 页；译文式编号 eq:c1..eq:c15 与原文印刷号一致（必要时 \tag{N}）。
- 来源标签 `NUM-SOURCE`：表 3 主结果数值（SCSL ACC 79.21/71.55/32.62/48.19/17.70/17.61，相对次优提升 6.01/4.61/4.79/0.92/3.63/3.41 个百分点）见原 PDF 第 6–7 页表 3 与正文结论段。
- 来源标签 `SETUP-SOURCE`：数据集表（表 2）、缺失率 0.1–0.9（步长 0.1）、20 次重复、指标 ACC/NMI/Purity、β∈[0.001,1,10]、λ∈[0.001,0.1,1]、硬件配置见原 PDF 第 5–6 页实验设置段。
- 来源标签 `COMPLEXITY-SOURCE`：复杂度 O(knd+kv²n²+n²d+(n+k)d²+k²d)、关于 n 二次阶见原 PDF 第 5–6 页 Complexity Analysis 段。

## 文献核实

- 来源标签 `REF-VERIFY`：AAAI-24 论文，DOI `10.1609/aaai.v38i12.29310`，Vol 38 No 12，pp 14017–14025，published 2024-03-24，作者顺序 Suyuan Liu, Junpu Zhang, Yi Wen, Xihong Yang, Siwei Wang, Yi Zhang, En Zhu, Chang Tang, Long Zhao, Xinwang Liu。核实来源：https://doi.org/10.1609/aaai.v38i12.29310 ；AAAI 官方 citation 页 https://ojs.aaai.org/index.php/AAAI/citationstylelanguage/get/acm-sig-proceedings?publicationId=27594&submissionId=29310 。代码仓库 https://github.com/Tracesource/SCSL 。
