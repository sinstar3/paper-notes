# S0 证据台账：面向深度多视图聚类的可学习锚点方法

- 生成日期：2026-12-04
- 论文：*Towards Learnable Anchor for Deep Multi-View Clustering*，AAAI 2025，arXiv:2503.12427v1
- 证据来源：`_work/raw.txt`（英文 PDF 文本抽取，635 行）+ 源码包 `Formatting-Instructions-LaTeX-2025.tex` / `.bbl`（只读，逐项核实精确数值）
- 说明：下列每个公式/表格/图形的"事实"均已对照原文 LaTeX 源码核实；"差异/警示"记录抽取文本与源码之间的不一致或需人工复核之处。数值口径：ACC/NMI 均为作者报告的百分比。

## 1. 公式（方法主线，编号与原文一致）

| 编号 | 事实（经源码核实） | 差异/警示 |
|---|---|---|
| eq(1) | 视图特有嵌入 $\mathbf{Z}^{(a)}=\mathrm{Encoder}_{a}(\mathbf{X}^{(a)})$。 | 无 |
| eq(2) | 融合嵌入 $\mathbf{Z}=\frac{1}{v}\sum_{i}^{v}\mathbf{Z}^{(i)}$（简单平均加权）。 | 原文求和上标写作 $\sum_i^v$，非笔误。 |
| eq(3) | 初始扰动 $\epsilon\sim N(0,\mathbf{I})$（标准多元高斯）。 | 无 |
| eq(4) | $\mu=\mathrm{MLP}_{\mu}(\widehat{\mathbf{U}}),\ \sigma=\mathrm{MLP}_{\sigma}(\widehat{\mathbf{U}})$（伪孪生感知机）。 | 无 |
| eq(5) | $\varepsilon=\mu+\sigma\odot\epsilon$，满足重参数化技巧，可反向传播优化。 | 无 |
| eq(6) | $\mathbf{U}=\widehat{\mathbf{U}}+\varepsilon$；$\widehat{\mathbf{U}}$ 为在 $\mathbf{Z}$ 上执行 k-means 得到的 $m$ 个初始共享锚点。 | 无 |
| eq(7) | 相似度 $q_{ij}^{(a)}=\frac{(1+\|\mathbf{Z}_{i}^{(a)}-\mathbf{U}_{j}\|_2^2)^{-1}}{\sum_{k}^{m}(1+\|\mathbf{Z}_{i}^{(a)}-\mathbf{U}_{k}\|_2^2)^{-1}}$。 | 无 |
| eq(8) | 正噪声定义 $E(\mathcal{T}\mid\epsilon_{\pi})<E(\mathcal{T})$（Definition 1）。 | 无 |
| eq(9) | 锚点学习损失 ${\cal L}_{AL}^{(a)}=\frac{1}{n}\sum_{i}^{n}E(q_i^{(a)})=-\frac{1}{n}\sum_i^n\sum_j^m q_{ij}^{(a)}\log q_{ij}^{(a)}$。最小化使每个样本强关联锚点。 | 无 |
| eq(10) | 锚点图学习：$\min_{\mathbf{S}^{(a)}}\sum_{i,j}\|\mathbf{Z}_i^{(a)}-\mathbf{U}_j\|_2^2 s_{ij}^{(a)}+\gamma\|\mathbf{S}^{(a)}\|_F^2$，约束每行 $\ell_1=1$、$0\le s\le1$；有闭式解，回避 $\gamma$ 选择。 | 无 |
| eq(11) | AGCN 前向：$\mathbf{F}^{(a)(l+1)}=\varphi(\mathbf{D}_{\mathbf{S}^{(a)}}^{-1}(\mathbf{S}^{(a)})^{\mathrm T}\mathbf{S}^{(a)}\mathbf{F}^{(a)(l)}\mathbf{W}^{(l)})$；$\mathbf{F}^{(a)(0)}=\mathbf{U}$，末层 softmax 输出 $m\times c$ 锚点聚类分布。 | 无 |
| eq(12)/(13) | 一致性损失 ${\cal L}_{CM}^{(a)}=-\frac{1}{m}\sum_{b=a+1}^{v}\sum_i^{m}MI(\mathbf{F}_i^{(a)},\mathbf{F}_i^{(b)})$；MI 按离散分布求和 $p(x,y)\log\frac{p(x,y)}{p(x)p(y)}$。 | 无 |
| eq(14) | 全样本图 $\mathbf{G}^{(a)}=\mathbf{S}^{(a)}\mathbf{D}_{\mathbf{S}^{(a)}}^{-1}(\mathbf{S}^{(a)})^{\mathrm T}$，对称双随机。 | 无 |
| eq(15) | 结构保持损失 ${\cal L}_{SP}^{(a)}=\sum_{i,j}^{n}\|\mathbf{Z}_i-\mathbf{Z}_j\|_2^2 g_{ij}^{(a)}$。 | 无 |
| eq(16) | 总体目标 ${\cal L}=\sum_{a}^{v}({\cal L}_{AL}^{(a)}+\alpha{\cal L}_{CM}^{(a)}+\beta{\cal L}_{SP}^{(a)})$。 | 无 |
| eq(17)/(18) | 定理1（锚点学习损失惩罚表示坍缩）逆否证明链：$\mathbf{Z}\to\mathbf{Z}^*\Rightarrow\mathbf{U}\to\mathbf{U}^*\Rightarrow\forall i,j\ q_{ij}^{(a)}\to 1/m\Rightarrow{\cal L}_{AL}^{(a)}\to\log m\not\to0$。 | 原文 eq(18) 为证明内推导式（非独立编号），译文保留为式(18)推导链。 |
| eq(19) | 加速迹形式 $\mathrm{Tr}(\mathbf{Z}^{\mathrm T}\mathbf{D}_{\mathbf{G}}^{(a)}\mathbf{Z}-\mathbf{Z}^{\mathrm T}\mathbf{S}^{(a)}\mathbf{D}_{\mathbf{S}^{(a)}}^{-1}(\mathbf{S}^{(a)})^{\mathrm T}\mathbf{Z})$；$\mathbf{D}_{\mathbf{G}}^{(a)}$ 为单位阵，开销 $O(nm)$。 | 无 |

## 2. 表格（数值均对照源码 .tex 核实）

### 表 1：数据集描述
| 数据集 | n | 视图数 | 类别数 | 各视图维度 |
|---|---|---|---|---|
| Yale | 165 | 3 | 15 | 4096, 3304, 6750 |
| PIE | 680 | 3 | 68 | 484, 256, 279 |
| BBC | 685 | 4 | 5 | 4659, 4633, 4665, 4684 |
| NUS | 2400 | 6 | 10 | 64, 144, 73, 128, 225, 500 |
| CCV | 6773 | 3 | 20 | 4000, 5000, 5000 |
| ALOI | 10800 | 4 | 100 | 77, 13, 64, 125 |
警示：无。图像型 Yale/PIE/ALOI，文本型 BBC/NUS，视频型 CCV；均 $\ell_2$ 归一化。

### 表 2：聚类性能（ACC / NMI，%）
DMAC（作者方法）经核实：Yale 78.18/78.06；PIE 43.24/68.16；BBC 88.61/74.49；NUS 29.29/16.20；CCV 36.18/33.17；ALOI 60.35/74.29；**Avg 55.98/57.40**（均最优或次优）。
次优基线（源码加下划线）：LMVSC(PIE ACC 36.32, ALOI ACC 58.51)、CMGEC(BBC 87.37/71.44)、GCFAggMVC(CCV 35.43/32.92, Avg ACC 45.17)、SURER(PIE NMI 64.16, NUS NMI 16.17, Avg NMI 50.52)、DealMVC(Yale 75.18/76.81)、DFP-GNN(NUS ACC 29.42)。
警示：raw.txt 文本抽取会打乱表格列对齐，所有数值均取自源码 `.tex`，并以 `_work/images/` 原表图片交叉核对；笔记中仅使用原表图片，不转录未核实单元格。

### 表 3：消融（ACC / NMI，%，列序 wo/PD → wo/CM → DMAC）
| 数据集 | wo/PD ACC / NMI | wo/CM ACC / NMI | DMAC ACC / NMI |
|---|---|---|---|
| Yale | 66.02 / 66.90 | 72.73 / 75.15 | 78.18 / 78.06 |
| PIE | 34.12 / 62.94 | 33.82 / 62.97 | 43.24 / 68.16 |
| BBC | 87.15 / 70.68 | 88.47 / 73.99 | 88.61 / 74.49 |
| NUS | 24.53 / 14.29 | 27.67 / 15.35 | 29.29 / 16.20 |
| CCV | 32.28 / 29.96 | 34.26 / 31.72 | 36.18 / 33.17 |
| ALOI | 44.45 / 65.86 | 54.79 / 70.10 | 60.35 / 74.29 |
警示：无。wo/PD=移除扰动生成网络与锚点学习损失；wo/CM=暂停一致性最大化损失。原文表注"best in bold"。

## 3. 图（使用源码包原始高清插画）

| 图 | 事实 | 处理 |
|---|---|---|
| 图 1 | DMAC 整体流程（编码器省略）：每视图 Encoder→Z^(a)；锚点图 S^(a)；AGCN→F^(a)（锚点聚类分布）；融合 Z；共享可学习锚点 U（注入扰动）；最终 k-means(Z)；按式(16)联合更新。 | 源码 `Figure/flowchart.png`（3883×1300）→ `images/fig1_flowchart.png` |
| 图 2 | 四个数据集（Yale/BBC/CCV/ALOI）上深度模型的运行时间（秒，log₂），DMAC 最快。 | 源码 `Figure/speed/speed.png` → `images/fig2_speed.png` |
| 图 3 | BBC 锚点相似度矩阵 $\mathbf{U}\mathbf{U}^{\mathrm T}$：wo/PD、wo/CM、DMAC 三列；DMAC 对角线最清晰（锚点最分散）。 | 源码 `Figure/BBCAnchor/{woNI,woAC,DMAC}.png` → `images/fig3_anchor_{woPD,woCM,DMAC}.png` |
| 图 4 | BBC 融合嵌入 Z 的 UMAP 可视化，wo/PD、wo/CM、DMAC 三列；DMAC 类间分离最明显。 | 源码 `Figure/BBCFuse/{woNI,woAC,DMAC}.png` → `images/fig4_fuse_{woPD,woCM,DMAC}.png` |
| 图 5 | Yale/PIE/BBC/NUS 上 α、β 参数敏感性（ACC）；β 影响更显著（直接作用于 Z）。 | 源码 `Figure/sensitivity/{Yale,PIE,BBC,NUS}.png` → `images/fig5_sens_{Yale,PIE,BBC,NUS}.png` |

## 4. 实验设置（经核实）

- 竞争方法（9 种）：浅层 GMC、MSGL、LMVSC、UDBGL；深度 CMGEC、DealMVC、GCFAggMVC、DFP-GNN、SURER。
- 锚点数 $m=\lfloor\sqrt{n\times c}\rfloor$（KMM, Nie et al. 2019）；$\alpha,\beta\in\{10^{-3},10^{-2},10^{-1},1,10,100,1000\}$；最大迭代 100；每种算法重复 10 次。
- 硬件：深度模型 PyTorch + NVIDIA RTX-3090；传统方法 Matlab 2019a + Intel i9-12900HX CPU。
- 指标：ACC、NMI，均正相关（定义见 Wang et al. 2020，原文参考文献 metric）。

## 5. 方法要点（供笔记第三节"具体算法"核对）

1. DMAC 以线性时间（$O(nm)\approx O(n)$，$m\ll n$）实现深度多视图聚类，优于全样本图 $O(n^2)$ 方法。
2. 正激励扰动从高斯 $N(0,I)$ 采样，经伪孪生 MLP 输出 μ、σ，重参数化得 $\varepsilon=\mu+\sigma\odot\epsilon$，注入初始锚得可学习锚 U。
3. 锚点学习损失（式9）为相似度分布的熵，最小化使样本—锚关系尖锐化，提升锚点质量并抑制表示坍缩（定理1）。
4. AGCN（式11）推断各视图锚点聚类分布 F^(a)；互信息最大化（式12/13）对齐多视图锚点聚类分布，提供跨视图聚类指导。
5. 学习到的锚点经式(14)计算全样本图，结构保持损失（式15/19）导出判别性融合嵌入 Z；最终对收敛 Z 执行 k-means。
