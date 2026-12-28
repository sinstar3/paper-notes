# 证据台账（Evidence Ledger）

论文：Scalable Incomplete Multi-View Clustering with Structure Alignment（SIMVC-SA），ACM MM 2023，DOI 10.1145/3581783.3611981，arXiv:2308.16541。
用途：阅读笔记中每个重要事实的出处映射。页码指源 PDF 页码（10 页版）。

## A. 问题与动机

| ID | 出处（页/式/图/表） | 事实主张 |
|----|----------------------|----------|
| E1 | p1 摘要；p1 引言 | 现有 MVC 假设所有视图完整；现实因数据损坏/传感器故障样本仅部分可得，催生 IMVC。[1][2] |
| E2 | p1 引言；p2 图1 caption | 现有基于锚点的 IMVC 两大缺陷：(i) 强制跨视图表示一致、忽视视图间差异，损害表示能力；(ii) 不同视图样本差异导致锚点错位，即**锚点未对齐问题 AUP-ID**（Anchor-Unaligned Problem for Incomplete Data），造成不准确的图融合、降低聚类性能。[1] |
| E3 | p1 引言 itemize | 三项贡献：(1) 新对齐模块捕获视图特有结构、精化跨视图锚点对应；(2) SIMVC-SA 学习锚点并构建各自锚图（区别于固定锚点）；(3) 七个不完整基准数据集上的大量实验证明有效性与效率。[1] |

## B. 方法与公式

| ID | 出处 | 事实主张 |
|----|------|----------|
| E4 | p2 式(1)；p2 §2.3 | 基于图的 IMVC 典型目标：\(\min_{F}\sum_{v}\frac{1}{2}\mathrm{Tr}(F^{\top}(D^{(v)}-S^{(v)})F)\) 类拉普拉斯形式（源式(1)），锚图/图学习动机。[2] |
| E5 | p2 式(2)；p2 图1 | AUP-ID 示意：不同颜色样本/锚点表示来自不同簇/锚点；样本缺失不同且锚点随机初始化 → 锚点未对齐 → 错误对应。[2] |
| E6 | p3 §3.1 式(3) | 结构对齐的对齐约束：\(\min_{P_v}\|P_vZ_v-F\|_F^2\) s.t. \(P_v^{\top}P_v=I_m\)，\(Z_v\in\mathbb{R}^{m\times n}\) 为视图特有锚图。[3] |
| E7 | p3 式(4)+约束式 | SIMVC-SA 总目标：\(\min_{\gamma,\{Z_v\},\{A_v\},\{P_v\},F}\sum_v\frac{\gamma_v}{2}\|X_vH_v-A_vZ_vH_v\|_F^2+\lambda\sum_v\|P_vZ_v-F\|_F^2+\mu\sum_v\|Z_v\|_F^2\)，s.t. \(\gamma^{\top}\mathbf1=1,\ A_v^{\top}A_v=I_m,\ P_v^{\top}P_v=I_m,\ Z_v\ge0,\ Z_v^{\top}\mathbf1_m=\mathbf1_n\)。\(Z_vH_v\) 为锚点与可用样本相似度；正交约束提升判别性。[3] |
| E8 | p3 图2 caption；p3 三条优势 | 与两阶段“先对齐再聚类”不同，本文为**联合对齐—聚类框架**；与 FMVACC（选第一视图为参考）、MvCLN（迭代选参考视图）不同，采用无参考视图的一致表示 \(F\)；软对齐对应关系替代严格一一映射。[3] |
| E9 | p4 式(5)(6) | 锚点矩阵 \(A_v\) 更新：转化为 \(\max_{A_v}\mathrm{Tr}(A_v^{\top}M_v)\) s.t. \(A_v^{\top}A_v=I_m\)，\(M_v=(X_v\odot R_v)Z_v^{\top}\)，最优解 \(U_mV_m^{\top}\)（SVD）。[4] |
| E10 | p4 式(7)(8)(9) | 锚图 \(Z_v\) 更新：保留 \(\frac{\gamma_v}{2}\|X_vH_v-A_vZ_vH_v\|_F^2+\lambda\|P_vZ_v-F\|_F^2+\mu\|Z_v\|_F^2\) 与非负/行和约束；按列化简为 \(\min_{z_j^{(v)}}\frac12\|z_j^{(v)}-f_j^{(v)}\|_F^2\) s.t. 非负且和为1；KKT 解 \(z_j^{(v)}=\max(f_j^{(v)}+\alpha_j\mathbf1_m,0)\)。[4] |
| E11 | p4 式(10)(11) | 一致表示 \(F\) 更新：\(\max_F\mathrm{Tr}(FQ)\) s.t. \(FF^{\top}=I_m\)，\(Q=\sum_vZ_v^{\top}P_v^{\top}\)，SVD 求解；对齐矩阵 \(P_v\) 更新：\(\max_{P_v}\mathrm{Tr}(P_v^{\top}W_v)\) s.t. \(P_v^{\top}P_v=I_m\)，\(W_v=FZ_v^{\top}\)，秩k截断SVD。[4] |
| E12 | p4 式(12) | 视图权重 \(\gamma_v=\frac{1/\tau_v}{\sum_{v}1/\tau_v}\)，\(\tau_v=\|X_vH_v-A_vZ_vH_v\|_F^2\)（Cauchy–Schwarz）。[4] |
| E13 | p4 算法1；p5 §3.3 复杂度 | 交替迭代五步（更新 \(A_v,Z_v,F,P_v,\gamma\)）；复杂度：\(Z_v\) 为 \(O(nmd)\)，\(P_v\) 为 \(O(nm^2+nm^3)\)，\(A_v\) 为 \(O(nmd+m^2d)\)，\(F\) 为 \(O(nm^2V)\)；构造锚图而非全图使时间/空间复杂度与样本数线性相关。[4][5] |

## C. 实验设置与结果

| ID | 出处 | 事实主张 |
|----|------|----------|
| E14 | p5 表1 | 七个基准数据集：ORL(400,40,3)、ProteinFold(694,27,12)、BDGP(2500,5,3)、SUNRGBD(10335,45,2)、NUSWIDEOBJ(30000,31,5)、Cifar10(50000,10,3)、MNIST(60000,10,3)；每个视图随机移除样本，列含维度。[5] |
| E15 | p5 §4.2 | 十二种基线：BSV, MIC, MKKM-IK, AWP, DAIMC, APMC, UEAF, MKKM-IK-MKC, EEIMVC, FLSD, V3H, FIMVC-VIA；SIMVC-SA 参数网格搜索 \(\lambda\in[10^{-4},10^{-2},1,10^{2},10^{4}]\)，\(\mu\in[0,10^{-4},10^{-2},1,10^{2},10^{4}]\)。[5] |
| E16 | p6 表2（完整数值） | 13 方法 × 7 数据集 × 4 指标(ACC/NMI/Purity/Fscore)。作者报告：SIMVC-SA 在 ProteinFold ACC 30.17±1.23（次优 UEAF 28.72±1.53），BDGP ACC 48.11±0.21，NUSWIDEOBJ ACC 15.40±0.32，Cifar10 ACC 96.32±0.22，MNIST ACC 98.40±0.04，SUNRGBD ACC 17.18±0.48；ORL ACC 76.06±2.36（FIMVC-VIA 76.36 略高）；细节见原表裁剪。N/A = 超时/内存溢出。[6] |
| E17 | p6 表2；p6 §4.3 | 最优结果红色、次优蓝色标记；随缺失率变化的比较见原图3。[6] |
| E18 | p7 图4 caption；p6–7 §4.4 | 运行时间：构建锚图显著减少相对全图方法的运行时间；相对锚点方法 FIMVC-VIA 需更多时间（视图特有表示与结构对齐开销随视图数增加，NUSWIDEOBJ 5 视图最明显），但多数数据集上性能优于 FIMVC-VIA，额外时间值得。[6][7] |
| E19 | p7 图5；p8 §4.5 | 结构对齐消融：固定对齐矩阵 P 得最终结果；结构对齐策略在 ORL / ProteinFold / BDGP / Cifar10 / MNIST 上使 ACC 分别提升 **18.46%、11.16%、6.43%、23.38%、28.55%**。[7][8] |
| E20 | p7 图6/图7；p8 §4.5/§4.6 | 锚点学习消融：“Fixed”=k-means 初始化且优化中不更新；本文锚点学习显著提升聚类性能并避免 k-means 高时间开销。收敛性：目标值每次迭代单调递减。[7][8] |
| E21 | p8 图8/图9；p8 §4.6 | 敏感性：锚点数 m 对性能影响很小；\(\lambda\) 为结构对齐参数、\(\mu\) 为稀疏正则项系数，二者性能影响见图9。[8] |
| E22 | p3 §3.1 式(4) 后复杂度；p9 结论 | 复杂度：锚图构建代替全图，时间与空间复杂度与样本数线性相关；更新复杂度见 E13。[3][9] |

## C. 来源裁剪（阅读笔记插图）

| ID | 文件 | 说明 |
|----|------|------|
| T1 | `note_images/original-table-1.png` | 源 PDF p5 表1 原图裁剪（含表号与表头 Dataset/Size/Clusters/Views/Dimensionality，7 数据集）。 |
| T2 | `note_images/original-table-2.png` | 源 PDF p6 表2 原图裁剪（跨双栏，含表号、13 方法表头、ACC/NMI/Purity/Fscore 全部数值与 N/A、脚注）。 |

注：图中实验数值均为**作者报告**的结果，未做复现；N/A 表示原文因超时/内存溢出不可用。原文红/蓝着色表示最优/次优，笔记中以文字说明代替着色。
