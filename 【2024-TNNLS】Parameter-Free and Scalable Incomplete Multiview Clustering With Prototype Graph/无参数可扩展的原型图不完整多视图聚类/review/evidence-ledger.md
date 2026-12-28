# 证据台账 — PSIMVC-PG

来源 PDF：`Parameter-Free_and_Scalable_Incomplete_Multiview_Clustering_With_Prototype_Graph.pdf`（11 页，IEEE TNNLS 35(1) 2024，DOI 10.1109/TNNLS.2022.3173742）。页码为 PDF 页序（1–11），括号内为期刊印刷页码（300–309）。

| ID | 论断/事实 | 来源位置 | 核对状态 |
|---|---|---|---|
| E1 | 摘要：多数 IMVC 方法受立方时间与平方空间复杂度限制，且超参数过多；PSIMVC-PG 用不完整原型图免于超参搜索 | PDF p1 (300) 摘要 | 已核对 |
| E2 | 符号表：$X^{(i)}\in\mathbb R^{d_i\times n}$、$G^{(i)}\in\mathbb R^{n\times n_i}$、$W^{(i)}\in\mathbb R^{d_i\times k}$、$C\in\mathbb R^{k\times k}$、$Z\in\mathbb R^{k\times n}$、$\beta\in\mathbb R^{v\times 1}$ | PDF p1 (300) NOMENCLATURE | 已核对 |
| E3 | 多图 IMVC 两步框架式 (2)、融合式 (3)，瓶颈 $O(vn^2)$ / $O(n^3)$ | PDF p3 (302) | 已核对 |
| E4 | 原型图目标式 (5)：$\sum_i\beta_i^2\|X^{(i)}G^{(i)}-W^{(i)}CZG^{(i)}\|_F^2$，约束 $W^{(i)\top}W^{(i)}=I_k$、$C^\top C=I_k$、$Z\ge0,Z^\top\mathbf 1=\mathbf 1$ | PDF p3 (302) | 已核对 |
| E5 | 恒等式 $X^{(i)}G^{(i)}G^{(i)\top}=X^{(i)}\otimes P^{(i)}$，复杂度 $vn^2\to dn$；图 1 示例（5 样本、观测 x1/x3/x5） | PDF p4 (303) Fig.1 | 已核对 |
| E6 | $W^{(i)}$ 更新：$\max\mathrm{Tr}(W^{(i)\top}B^{(i)})$, $B^{(i)}=(X^{(i)}\otimes P^{(i)})Z^\top C^\top$，SVD 解析解，$O(d(nk+k^2))$ | PDF p4 (303) 式 (6)–(8) | 已核对 |
| E7 | $C$ 更新：$\max\mathrm{Tr}(C^\top R)$, $R=\sum_i\beta_i^2W^{(i)\top}(X^{(i)}\otimes P^{(i)})Z^\top$，SVD 解析解，$O(ndk+nk^2+k^3)$ | PDF p4 (303) 式 (9)(10) | 已核对 |
| E8 | $Z$ 更新闭式解式 (15)：$Z_{:,j}=\max(f_j+\alpha_j\mathbf 1,0)$, $\alpha_j=(1-\mathbf 1^\top f_j)/k$；$O(nk(d+k))$ | PDF p4 (303) 式 (11)–(15) | 已核对 |
| E9 | 输出：$Z^\top\Xi^{-1}Z$, $\Xi_{ii}=\sum_jZ_{ji}$，谱嵌入后 $k$-means [61]；$\beta$ 由 Cauchy–Schwarz [35] | PDF p4 (303) | 已核对 |
| E10 | 空间复杂度 $O(nd+nk+k^2)\to O(n)$；总时间 $O(n(dk+k^2)+dk^2)$；后处理 $O(nr^2)$ | PDF p5 (304) | 已核对 |
| E11 | 表 I 复杂度：Ours 空间 $O(nd+nk+k^2)$、时间 $O(ndk+nk^2+dk^2)$；其余各方法数值见原表 | PDF p5 (304) 表 I | 已核对；LaTeX 中 MIC/DAIMC/APMC 行初稿有误，已按原表修正 |
| E12 | 算法 1：初始化 $C,Z,\beta$；循环解 $W^{(i)}$(8)、$C$(10)、$Z$(12)、$\beta$；输出对 $Z$ 做 $k$-means | PDF p5 (304) 算法 1 | 已核对 |
| E13 | 定理 1：非凸，四子问题目标非增 (16)–(20)，有下界 0，依 [62] 收敛到局部极小 | PDF p5 (304) 定理 1 | 已核对 |
| E14 | 表 II 数据集：NGs 500/5/3；Caltech101-20 2386/20/6/48-40-254-198-512-928；BDGP 2500/5/3；SUNRGBD 10335/45/2/4096-4096；Cifar-10/100 50000；MNIST 60000/10/3 | PDF p5 (304) 表 II | 已核对；LaTeX 中 Caltech 维度 28→928、SUNRGBD 2048→4096 已修正 |
| E15 | 设置：缺失率 $\varepsilon=n_p/n$，$0.1:0.1:0.9$ [65]；20 次重复；4 指标；9 对比方法；硬件 i9-10900X/64G/MATLAB 2021b | PDF p8 (307) | 已核对 |
| E16 | 对比方法参数：MIC α=β=1e-3、MKKM-IK λ=22、DAIMC α=β=100、UEAF λ1-3∈(1e-1,1e0,1e1) λ4=1e0、MKKM-IK-MKC λ1∈(1e-3,1e0,1e3) λ2=1e0、FLSD λ1,2∈(1e-5,1e-2,…,1e5), r=3, τ=7 | PDF p8 (307) | 已核对 |
| E17 | 表 III ACC：Ours NGs 88.79±0.02、Caltech101-20 49.27±1.17、BDGP 43.19±0.28、SUNRGBD 17.72±0.33、Cifar-10 96.18±0.00、Cifar-100 98.62±0.63、MNIST 98.24±0.00 | PDF p6 (305) 表 III | 已核对 |
| E18 | 作者报告相对 DAIMC 的 ACC 增益：15.9%、53.6%、0.4%、9.9%、0.7%（Caltech、BDGP、Cifar-10、Cifar-100、MNIST） | PDF p8 (307) §IV-A | 已核对；Caltech 的 15.9% 与表 III 数值不符（实际相对约 +7.9%），记为未解决项 |
| E19 | 作者报告 PSIMVC-PG 在 NGs/Caltech/BDGP/SUNRGBD 运行时间更短；Cifar-10/100/MNIST 上其余方法内存溢出，唯一可运行的 DAIMC 也更慢 | PDF p8–9 (307–308) | 已核对 |
| E20 | 图 2 运行时间比较；图 3/4/5 不同缺失率下 ACC/Purity/Fscore 曲线（性能随缺失率下降，所提方法在高缺失率仍最佳） | PDF p6–7 (305–306) | 已核对 |
| E21 | 图 6/7/8：NGs 上不同迭代的原型图、t-SNE 分布、视图系数 | PDF p8 (307) | 已核对 |
| E22 | 表 IV 固定锚点 vs Ours：NGs ACC 85.82±0.07→88.79±0.02，MNIST 95.68±0.00→98.24±0.00 等，全部数据集/指标均提升 | PDF p6 (305) 表 IV | 已核对 |
| E23 | 表 V 标题 "ACC OF OUR METHOD WITH DIFFERENT INITIATIONS UNDER SAME MISSING RATE"，列 0.1–0.9；NGs 80.28±0.10→94.20±0.00 | PDF p9 (308) 表 V | 已核对；标题措辞与列值语义不一致，记为未解决项 |
| E24 | 图 9 目标函数在六个数据集上单调下降 | PDF p9 (308) Fig.9 | 已核对 |
| E25 | 出版元数据：作者、期刊、卷期、年份、DOI（Crossref/Europe PMC 核对） | scholarly_get DOI 10.1109/tnnls.2022.3173742 | 已核对 |

## 原始表格裁切（位于 images/）

| 文件 | 来源页 | 内容 |
|---|---|---|
| original-table-1.png | p5 (304) | 表 I 复杂度分析 |
| original-table-2.png | p5 (304) | 表 II 数据集 |
| original-table-3.png | p6 (305) | 表 III 主结果（全宽跨栏） |
| original-table-4.png | p6 (305) | 表 IV 固定锚点对比 |
| original-table-5.png | p9 (308) | 表 V 不同初始化 ACC |

裁切依据：crops.json（PDF 页坐标，scale=3），由 crop_pdf_assets.py 生成；表 III 按跨栏全宽裁切（x=48–564），避免丢右半。裁切已逐张目视确认含完整表头、数值与表注。
