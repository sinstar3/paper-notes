# 证据台账 · 不完整多视图聚类综述

本台账记录笔记与译文中的关键事实、数值、图像资产的原文出处与核验状态。溯源信息（页码/bbox/哈希）仅保留在此处与 review 记录中，不写入笔记正文或 HTML。

## E1 · 出版信息（tier 1，verified）
- 声明：J. Wen, Z. Zhang, L. Fei, B. Zhang, Y. Xu, Z. Zhang, and J. Li, "A Survey on Incomplete Multiview Clustering," IEEE Transactions on Systems, Man, and Cybernetics: Systems, vol. 53, no. 2, pp. 1136–1149, Feb. 2023.
- 来源：PDF 页眉 "IEEE TRANSACTIONS ON SYSTEMS, MAN, AND CYBERNETICS: SYSTEMS, VOL. 53, NO. 2, FEBRUARY 2023"；DOI 10.1109/TSMC.2022.3192635（[bishtref 条目](https://bishtref.com/articles/10.1109/tsmc.2022.3192635)、[IEEE Xplore 9845473](https://ieeexplore.ieee.org/abstract/document/9845473)）；作者顺序见 [Jie Wen 出版列表](https://sites.google.com/view/jerry-wen-hit/publications)。
- scope：已发表版本；预印本 arXiv:2208.08040（2022-08-02）。

## E2 · 分类体系（tier 1，verified）
- 声明：IMC 方法按学习模型归为四类：基于 MF、核学习、图学习、深度学习。
- 来源：PDF 摘要与第 III–VI 节标题（raw.txt 中 "based matrix factorization"、"kernel learning"、"graph learning"、"deep learning" 相关章节）。

## E3 · 表 I 全表图像（tier 1，verified）
- 声明：表 I 列出 BUAA 与 BDGP 数据集上各方法的 ACC(%)、NMI(%)、Purity(%)。
- 资产：`note/images/original-table1.png`，裁剪自 PDF 第 11 页，bbox [50,50,562,368]，文本抽取 120 字符（完整表头与图注）。
- 核验：crop_pdf_assets.py 导出，assets.json 含页码/bbox/哈希。原表数值见 PDF 第 11 页，正文截图资产见 note/images/。

## E4 · 实验设置（tier 1，verified）
- 声明：五数据集 BUAA、BDGP、Caltech101、BBCSport、NUSWIDE；指标 ACC、NMI、Purity、ARI；BUAA 配对率 p∈{10,30,50}，其余数据集每视图随机删除 p% 实例（保证每样本至少一个视图）。
- 来源：raw.txt 第 1333–1345 行（"Four well-known metrics, i.e., clustering accuracy (ACC), normalized mutual information (NMI), purity, and adjusted rand index (ARI)"；"For BUAA dataset, we randomly select p% samples as paired samples... p is defined as {10, 30, 50}"）。

## E5 · 主要实验结论（tier 1，verified，作者报告）
- 声明：在 BUAA、BBCSport、Caltech101 上 PIC、IMSC_AGL 在 ACC/NMI/Purity 上普遍优于 MF 类方法；在 BDGP 上图/核类方法（PIC、IMSC_AGL、MKKM-IK-MKC）表现较差，因部分原始实例为自然缺失的零向量、高斯核/距离图难构建高质量核或图；PIC、IMSC_AGR、MKKM-IK-MKC 在 64GB 内存机器上无法完成 NUSWIDE 聚类。
- 来源：raw.txt 第 1324–1336 行、1357–1362 行（"On the BUAA, BBCSport, and Caltech101 datasets, PIC and IMSC_AGL generally perform much better than the MF-based IMC methods..."；"on the BDGP dataset, these two graph learning-based methods and the kernel learning-based method, e.g., MKKM-IK-MKC, perform worse..."；"some original instances in this dataset are naturally unavailable and set as a zero vector"；"not suitable to the clustering task of the NUSWIDE dataset on a computer with 64-GB RAM memory"）。
- scope：作者在其数据集与设置下的实验报告，未独立复现。

## E6 · 开放问题（tier 1，verified）
- 声明：大规模、信息不平衡、混合数据类型、噪声鲁棒、缺失视图恢复等开放问题。
- 来源：PDF 第 VIII 节结论（raw.txt 末段 "large-scale"、"imbalanced"、"noisy" 相关讨论）。

## 边界与未决
- 表 I 为截图资产，数值以 PDF 第 11 页为准；Caltech101/BBCSport/NUSWIDE 完整结果与 ARI 结果在补充材料中，未纳入笔记。
- 综述中引用的各方法（PMVC、IMG、PIC、IMSC_AGL 等）性能数字来自其原始论文，本笔记未逐条回溯原始文献。
- 出版年份：文件夹标注 2023，PDF 页眉亦为 2023（vol.53 no.2），无年份差异。
