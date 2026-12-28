# 证据台账（evidence ledger）

论文：Unified Tensor Framework for Incomplete Multi-view Clustering and Missing-view Inferring（AAAI 2021）
译文子文件夹：用于不完整多视图聚类与缺失视图推断的统一张量框架
核实中文题目：用于不完整多视图聚类与缺失视图推断的统一张量框架

## 来源与原文定位（页码为 PDF 物理页）
- 元数据：作者 Jie Wen, Zheng Zhang, Zhao Zhang, Lei Zhu, Lunke Fei, Bob Zhang, Yong Dong Xu；DOI 10.1609/aaai.v35i11.17231（scholarly_get 核实）。
- 式(1) 逐视图低秩基线：原文第 4 页（PDF page index 3）。
- 式(2) 恢复+张量低秩模型、式(3) W 先验、式(4) 语义一致性最终模型：原文第 4–5 页。
- 式(5)–(20) ADMM 求解与 Algorithm 1：原文第 4–5 页。
- 复杂度 O(τ(ln³+ln²log n+l²n²))：原文第 5 页。
- 表 1 数据集描述：原文第 6 页。
- 表 2 主实验（Handwritten/MNIST/NUSWIDE）：原文第 7 页。
- 表 3 主实验（Caltech7/NH face）：原文第 7 页。
- 四点实验结论、参数分析：原文第 6 页。
- 图 1 流程图：原文第 3 页（跨双栏）。
- 图 2 参数敏感性、图 3 视图恢复、图 4 图恢复、图 5 收敛：原文第 6 页。

## 图片/表格裁切（裁图前判定单栏/跨栏）
| 资源 | 版面 | 页码 | note_images 文件 | 核对方式 |
|---|---|---|---|---|
| Figure 1 流程图 | 跨双栏 | PDF 第 3 页 | figure1.png | get_text(clip) textlen=504 / ink 14.6% |
| Table 1 数据集 | 单栏 | PDF 第 6 页 | table1.png | textlen=253 / ink 15.1% |
| Figure 2 参数 | 单栏 | PDF 第 6 页 | figure2.png | textlen=283 / ink 13.9% |
| Figure 3 视图恢复 | 单栏 | PDF 第 6 页 | figure3.png | textlen=566 / ink 35.6% |
| Figure 4 图恢复 | 单栏 | PDF 第 6 页 | figure4.png | textlen=158 / ink 7.7% |
| Figure 5 收敛 | 单栏 | PDF 第 6 页 | figure5.png | textlen=159 / ink 12.5% |
| Table 2 主实验 | 跨双栏 | PDF 第 7 页 | table2.png | textlen=5040 / ink 20.7% |
| Table 3 主实验 | 跨双栏 | PDF 第 7 页 | table3.png | textlen=2278 / ink 19.4% |

裁切由 paper-reading-notes/scripts/crop_pdf_assets.py 按 bbox 生成，尺寸缩放 scale=3。右半 ink 用 get_text(clip) 与灰度 ink 比例核对，全部含图注/表注。源 PDF sha256 = 622a10f5c72656cf14dcc03a4a7ba5911961be4d762a5f932f97100564a68197。

## 关键数值（可追溯）
- Caltech7 缺失率 30% NMI：Ours 53.84±2.72 vs IMVSC_AGL 42.61±1.92 → 提升约 11 个百分点（原文第 6 页叙述 + 表 3）。
- Handwritten 缺失率 30% NMI：Ours 98.21±0.35 vs IMVSC_AGL 90.55±0.76 → 提升约 8 个百分点（原文第 6 页叙述 + 表 2）。
- NH face 缺失率 50% ACC：Ours 95.21±2.34 vs IMVSC_AGL 81.21±8.96 → 高约 14 个百分点（原文第 6 页叙述 + 表 3）。
- Handwritten 缺失率 10%→70%：BSV ACC 68.27→27.15（降约 41%），Concat 75.06→28.31（降约 47%）（原文第 6 页叙述 + 表 2）。
- 参数：λ2 最优 0.005；λ1∈[1e-5,1e-2]、λ3∈[1e-3,1e-2] 不敏感（原文第 6 页）。
- PMVC_CGAN 数值引自其原论文（Wang 等 2018, 2020a），'--' 为未报告（表 2 表注）。

## 笔记边界
仅写论文方法、可追溯推导与作者报告的实验；不写复现计划、训练日志或个人判断。
