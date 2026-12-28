# 证据台账 · 投影式不完整多视图聚类

本台账记录笔记与译文中的关键事实、数值、图像资产的原文出处与核验状态。溯源信息（页码/bbox/哈希）仅保留在此处与 review 记录中，不写入笔记正文或 HTML。

## E1 · 出版信息（tier 1，verified）
- 声明：S. Deng, J. Wen, C. Liu, K. Yan, G. Xu, and Y. Xu, "Projective Incomplete Multi-View Clustering," IEEE Transactions on Neural Networks and Learning Systems, vol. 35, no. 8, pp. 10539–10551, Aug. 2024.
- 来源：PDF 页眉 "IEEE TRANSACTIONS ON NEURAL NETWORKS AND LEARNING SYSTEMS, VOL. 35, NO. 8, AUGUST 2024 10539"（_raw.txt 第 2 行）；DOI 10.1109/TNNLS.2023.3242473（[DOI 官方页](https://doi.org/10.1109/tnnls.2023.3242473)、[PubMed 37022886](https://pubmed.ncbi.nlm.nih.gov/37022886/)）；作者顺序见 PDF 首页。
- scope：在线优先发表于 2023-02-10，纸质版 Vol35 No8 Aug2024。文件夹标注 2023（在线优先年份），PDF 为 2024 纸质卷期——非虚构差异。

## E2 · 问题与贡献（tier 1，verified）
- 声明：MF 类 IMVC 的两缺陷（无法处理新样本、视图信息不平衡）；PIMVC 通过投影学习同时解决二者；首次以投影学习处理 IMVC；不相关约束+图正则化。
- 来源：_raw.txt 第 105–116 行（"This type of method has the following two disadvantages. 1) It cannot handle new samples... 2) The data dimensions of different views differ greatly, making the information of each view imbalanced..."；"the proposed PIMVC is of the first work that addresses the information imbalance issue and incomplete learning issue of MVC via projection learning"）。

## E3 · 模型与闭式解（tier 1，verified）
- 声明：投影共识模型（式 6）；散度修正 $S_t^{(v)}=X^{(v)}H{X^{(v)}}^{\top}+\lambda I$（式 5）；相似矩阵 $S^{(v)}=G^{(v)}W^{(v)}{G^{(v)}}^{\top}$（式 7）；Y-Step 闭式解式 11；P-Step 归为正交普氏问题（式 18）、SVD 解式 19–20。
- 来源：译文 main.tex 中式 c5/c6/c7/c9–c11/c12–c20；_raw.txt 第 198–248 行（模型）、674–790 行（算法 1）。

## E4 · 数据集设置（tier 1，verified）
- 声明：BBCSport（116 样本 4 视图 1991/2063/2113/2158）；Handwritten（10 类数字 200 样本 5 视图 240/76/216/47/64）；Caltech7（1474 样本 6 视图 48/40/254/1984/512/928）；Animal（10158 样本 50 类 2 视图 4096/4096）；缺失率每视图 10/30/50/70%，Animal 用配对率 30/50/70%；指标 ACC/NMI/Purity。
- 来源：_raw.txt 第 693–705 行（BBCSport）、779–787 行（Handwritten）、788–799 行（Caltech7）、801–809 行（Animal）、1112–1127 行（对比方法与指标）。

## E5 · 表 II–VI 图像资产（tier 1，verified）
- 声明：表 II（BBCSport+Handwritten ACC/NMI）、表 III（Caltech7 ACC/NMI）、表 IV（Caltech7 ACC/NMI/Purity）、表 V（Animal ACC/NMI/Purity）、表 VI（运行时间）。
- 资产与坐标：`note/images/original-table2.png`（p7 [50,56,562,266]）、`original-table3.png`（p7 [50,265,562,470]）、`original-table4.png`（p8 [50,56,562,265]）、`original-table5.png`（p8 [50,265,562,470]）、`original-table6.png`（p11 [49,185,300,300]）。
- 核验：crop_pdf_assets.py（scale 3）导出，assets.json 含 source_sha256=deefab015b7dfc20e58aa2e7957a265b17f1e35598a644ccf64dfce4c6532b79、各资产 bbox/尺寸/哈希。

## E6 · 实验结论（tier 1，verified，作者报告）
- 声明：多数情况下 PIMVC 优于对比方法；Caltech7 上较 EEIMVC/OSLF-IMVC 的 ACC/NMI 提升超 20%，较图类方法 ACC 提升约 10%；MF 类方法 Caltech7 上 ACC/NMI 至少低 18%/10%；Handwritten 70% 缺失时 BSV/Concat/MultiNMF 的 ACC 不到 10% 缺失时的一半；MIC/OMVC 临界缺失率约 50%/30%；大规模数据集 Animal 上显现效率优势。
- 来源：_raw.txt 第 1150–1199 行（结论 1–4）、1285–1291 行（效率）。
- scope：作者在其数据集与设置下的实验报告，未独立复现。

## E7 · 消融与收敛（tier 1，verified）
- 声明：以 $\beta=0$ 近似验证图正则化有效性；Handwritten 上 $\lambda\ge0.1$ 或 $\beta\le100$ 时接近最优；目标函数值随迭代趋稳，理论与实验均证明收敛。
- 来源：_raw.txt 第 1215–1230 行（消融与参数）、1236–1252 行（收敛）。

## 边界与未决
- 表 II–VI 为截图资产，完整数值以原 PDF 为准；t-SNE（图 3）与曲线图（图 2、4–7）未嵌入笔记，结论按正文文字表述。
- 作者明确指出难以对图正则化项做严格消融（不相关约束与图正则相互耦合），仅以 $\beta=0$ 近似验证。
- `code/` 目录为作者公开代码（https://github.com/Dshijie/PIMVC），本次翻译与笔记未改动。
