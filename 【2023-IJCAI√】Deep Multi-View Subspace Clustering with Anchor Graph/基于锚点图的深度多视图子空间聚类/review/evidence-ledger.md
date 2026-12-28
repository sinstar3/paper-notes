# 证据台账 · 基于锚点图的深度多视图子空间聚类

本台账记录精读笔记中每条主张对应的原始来源（英文源 PDF、官方出版元数据、译文 .tex）与页面/位置，以及核对中发现并处理的差异。所有主张均来自本论文本身，未从其他论文复制。

## 来源文件

| 代号 | 文件 | 说明 |
|---|---|---|
| PDF | `../Deep Multi-View Subspace Clustering with Anchor.pdf` | 英文原始论文，9 页，IJCAI 2023 |
| TEX | `../基于锚点图的深度多视图子空间聚类/基于锚点图的深度多视图子空间聚类.tex` | 中文全文翻译（只读，XeLaTeX，408 行） |
| WEB | IJCAI 官方 proceedings 页面 / DOI 10.24963/ijcai.2023/398 | 出版元数据（作者、卷页、年份、DOI） |
| IMG | `../基于锚点图的深度多视图子空间聚类/images/` | 原始图与表格裁图（见下） |

## 主张台账

| ID | 主张 | 来源与位置 | 置信度 / 处理 |
|---|---|---|---|
| EV1 | 中文题名 `基于锚点图的深度多视图子空间聚类`； authors C. Cui, Y. Ren, J. Pu, X. Pu, L. He；IJCAI-23 Main Track, pp.3577–3585 | TEX 第 24 行 `\title{}`；PDF 第 1 页；WEB 官方 bibtex（ijcai2023p398） | verified；出版元数据以 IJCAI 官方为准 |
| EV2 | 动机：MVSC 复杂度至少 $O(n^2k)$；自监督误用单视图伪标签；跨视图分配不一致 | PDF 第 3 页 §3.1（Motivation）第 (1)(2)(3) 点；TEX §引言/动机分析 | verified |
| EV3 | 问题定义 $X=\{X^v\in\mathbb{R}^{d_v\times n}\}$、$k$ 簇；式 (1) 传统子空间表示及其约束 | PDF 第 3 页 §3 Problem Statement + 式 (1)；TEX 式 (1) | verified |
| EV4 | 式 (2) 自编码器重建损失 $L_r=\sum_v\|X^v-g_{\phi^v}(f_{\theta^v}(X^v))\|_F^2$；$Z^v\in\mathbb{R}^{l\times n}$ | PDF 第 3 页 §3.2 + 式 (2)；TEX 式 (2) | verified |
| EV5 | 式 (3) 锚点图 QP：$\min\|Z^v-A^v(C^v)^{\!\top}\|_F^2+\gamma\|C^v\|_F^2$，$C^v\ge0,(C^v)^{\!\top}\mathbf{1}=\mathbf{1}$；$A^v\in\mathbb{R}^{l\times m}$ | PDF 第 3 页 §3.2 + 式 (3)；TEX 式 (3) | verified |
| EV6 | 定理 1：$S=(C)^{\!\top}C$，$\max\operatorname{Tr}(Q^{\!\top}SQ)\iff\min\|C-QH^{\!\top}\|_F^2$，$Q^{\*}=U$（$C$ 的 SVD 左奇异向量）；证明链 $H^{\*}=C^{\!}Q\to\min\|C-QQ^{\!\top}C\|_F^2\to\max\operatorname{Tr}(Q^{\!\top}CC^{\!\top}Q)$ | PDF 第 4 页 §3.3 + 式 (4) 与定理 1；TEX §谱自监督学习 | verified |
| EV7 | 全局目标分布 $P$（式 (9)，学生 $t$ 分布归一）；视图软分配 $q_{ij}^v$；式 (10) $L_c^v=D_{\mathrm{KL}}(P\|Q^v)$；式 (11) $L_s=\sum_v(L_r^v+L_c^v)$ | PDF 第 4–5 页 §3.3 + 式 (9)(10)(11)；TEX 式 (9)(10)(11) | verified |
| EV8 | 式 (12) 对比损失 $L_Q^{mn}$（余弦距离 $d$、温度 $\tau$、$(V-1)$ 正对 + $V(k-1)$ 负对）；式 (13) $L_Q=\frac12\sum_{m}\sum_{n\neq m}L_Q^{mn}+\sum_m\sum_j s_j^m\log s_j^m$ | PDF 第 5 页 §3.4 + 式 (12)(13)；TEX 式 (12)(13) | verified（笔记中 $e^{1/\tau}$ 一项按源文保留） |
| EV9 | 算法 1 初始化 / 三步循环更新 / 输出；式 (14) $y_i=\arg\max_j(p_{ij})$；Adam 优化器 | PDF 第 5 页 Algorithm 1 + §3.5 + 式 (14)；TEX Algorithm 1 | verified |
| EV10 | 表 1 数据集统计（原始 PDF）：MNIST-USPS 5000/2、Multi-COIL-10 720/3、BDGP 2500/2、UCI-digits 2000/3、Fashion-MV 10000/3、HW 2000/6 及各自维度 | PDF 第 5 页表 1（裁图 `images/original-table-1.png`）；ar5iv 2305.06939 同值 | verified；**译文 .tex 表 1 将 MNIST-USPS 记为 2500、BDGP 记为 5000，两值互换，系译文笔误；笔记采用原始 PDF 数值** |
| EV11 | 对比方法：3 单视图（k-means/SC/DEC）+ 6 多视图（CSMSC/FMR/SAMVC/LMVSC/CGMSC/FMVACC）；指标 ACC/NMI/ARI；实现细节（CAE/FC 结构、锚点 $[10,100]$、$\gamma\in\{0.1,1,10\}$、$\tau=1$、$\alpha=0.001$、硬件） | PDF 第 6 页 §4.1 + 表 2；TEX §实验设置 | verified |
| EV12 | 表 2 DMCAG ACC 六数据集：99.58 / 100.00 / 98.00 / 95.60 / 97.89 / 97.90，均最优；NMI/ARI 见原表；FMR 在 Fashion-MV 上 24h 无结果 | PDF 第 6 页表 2（裁图 `images/original-table-2.png`，含完整表头 ACC/NMI/ARI 与 bold/下划线标注）；TEX 表 2 | verified |
| EV13 | 表 3 消融 (A)–(D) 全部 ACC/NMI/ARI：MNIST-USPS 64.26/83.44/84.10/99.58 等；完整模型 (D) 最优 | PDF 第 6 页表 3（裁图 `images/original-table-3.png`）；TEX 表 3 | verified |
| EV14 | 参数敏感性（锚点数与 $\gamma$）在 HW 上结论；t-SNE 可视化四数据集的结构清晰；方法整体效果图 | PDF 第 7 页图 2、图 3；原图 `images/fig2-parameter-sensitivity-HW.png`、`fig3a–d`、`fig1-framework.png`；TEX §参数敏感性/可视化 | verified |
| EV15 | 未来工作：提升锚点子空间构建效率以处理大规模数据、寻找更鲁棒目标分布 | PDF 第 7 页 §5 Conclusion；TEX 结论 | verified |

## 图片与裁图索引

- `images/fig1-framework.png` ← 译文目录 `1.png`（DMCAG 框架图，对应 PDF 第 3 页 Fig. 1）。
- `images/fig2-parameter-sensitivity-HW.png` ← `2.png`（PDF 第 7 页 Fig. 2）。
- `images/fig3a-tsne-HW.png` ← `3a.png`；`fig3b`←`3b.png`；`fig3c`←`3c.png`；`fig3d`←`3d.png`（PDF 第 7 页 Fig. 3(a)–(d)）。
- `images/original-table-1.png`、`original-table-2.png`、`original-table-3.png`：由 `crop_pdf_assets.py` 从英文源 PDF 第 5/6/6 页按 PDF 点坐标裁出（4×），含完整表头、表体与表注；坐标与源 PDF SHA-256 见 `review/table-crops-assets.json`。

## 未纳入笔记的内容

- 译文目录中的 `4.png`–`7.png` 经视觉核对为**其他论文**的图（Paired Ratio / PDR、3sources/bbc/bbcsport 的 α/β 参数与收敛曲线），与 DMCAG 无关，未引用、未复制。
- 未加入任何复现计划、训练日志或主观评判；笔记仅含论文方法、可追溯推导与作者报告的实验。
