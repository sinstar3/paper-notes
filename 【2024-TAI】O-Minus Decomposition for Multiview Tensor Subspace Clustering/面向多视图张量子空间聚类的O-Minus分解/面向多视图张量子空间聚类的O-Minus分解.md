---
layout: note
title: 面向多视图张量子空间聚类的O-Minus分解
venue: IEEE Transactions on Artificial Intelligence · 2024
topic: 多视图张量子空间聚类
tags: [张量分解, 张量环, 子空间聚类, 多视图学习, O-Minus分解]
---

# 面向多视图张量子空间聚类的O-Minus分解

## 一、主要研究内容

这篇论文解决**多视图自表示张量的低秩捕获不足**问题：多视图子空间聚类（MVC）把各视图样本写成同一批样本线性组合的自表示矩阵，再据此建图聚类；当样本数、视图数与特征维数同时增大时，自表示天然是一个高阶张量。论文指出，直接对这个自表示张量施加现成的低秩张量约束（如 t-SVD、张量环 TR）有两个具体困难。其一，**张量展开成矩阵时各模态尺寸不平衡**，传统低秩约束在不等长模态上探索自表示的能力有限，导致全局信息获取不足。其二，**相邻模态约束只连相邻因子**（TR 的循环结构只连接相邻模态），非相邻模态之间的关系无法完整捕获，而这些关系恰恰携带聚类信息。

论文提出**O-Minus 分解（OMD，O-minus decomposition）**。它建立在张量环（TR）格式之上：保留环绕相邻因子的循环互连，同时加入一条连接"距离最远、相关性最弱"的两个非相邻因子的**高效桥（bridge）因子**。因为结构外形近似"⊖"，故名 O-minus。作者论证，这条桥以**一个**额外因子（而非 FCTN [43] 那种随阶数平方增长的 $(N^2-N)/2$ 个超参数）就强化了非相邻模态间的关系，同时保持整体结构紧凑、收缩（contraction）计算可控。随后，论文把 OMD 用于统一的多视图聚类框架 **OMD-MVC**：以 OMD 刻画多视图自表示张量的低秩性，用 ADMM 交替更新 Z、S、E、M 四类变量，最终由亲和矩阵 M 做谱聚类得到簇标签 [1]。六个真实数据集、六项指标的实验用于验证其聚类表现与运行效率 [1]。

一行核心链条：**多视图数据 → 自表示张量 → OMD 低秩近似（环 + 一条桥）→ 图拉普拉斯正则 → ADMM 求亲和矩阵 → 谱聚类得到分组** [1]。

## 二、主要贡献

1. **提出 O-Minus 分解。** 不同于只连相邻因子的张量网络，OMD 在 TR 环上增加一条桥接最远非相邻因子的高效链路，允许非相邻因子间更多有效交互，对高维数据获得更好的低秩表示；作者用模态展开等价性（定理 1）与 ALS 求因子给出了可实现的构造 [1]。

2. **构建统一的多视图聚类框架 OMD-MVC。** 将 OMD 作为自表示张量的低秩先验，融入带图拉普拉斯正则与 $\ell_{2,1}$ 噪声项的多视图子空间聚类目标；用 ADMM 给出各子问题的闭式/最小二乘更新，并给出复杂度分析 [1]。

3. **六数据集上的系统实验验证。** 在 Yale、MSRCV1、ExtendYaleB、ORL、Reuters、Handwritten 六个数据集上，与 13 个对比方法比较六项指标，并专门比较 3TR、4TR 与 OMD 的结构效益、运行时间、收敛性与参数敏感性；作者报告 OMD-MVC 在所比较方法中取得有竞争力乃至最优的结果 [1]。

## 三、主要动机

1. **相邻约束会漏掉非相邻模态的关系。** TR 把张量因子排成环，只连接相邻模态；两点相关理论 [26] 表明弱相关因子之间仍存在可由额外连接利用的有效关系。若只保留相邻连接，非相邻模态间的关系捕获不完整，聚类信息随之丢失。作者由此设计桥接因子。

2. **加桥的成本必须可控。** 直接增环（如 FCTN [43]）会产生 $(N^2-N)/2$ 个预定义秩超参数，随张量阶数平方增长，环过多还使张量收缩困难。为什么恰好只加**一条**桥？因为 TR 具有指数相关衰减 [27]：模态间相关随"间隔的子张量数"指数下降，故距离最远的一对非相邻模态相关最弱、最需要被强化；一条连接这一对因子的桥，就以最小代价补上了最弱一环，而不引入平方级超参数。

3. **展开矩阵的不平衡需要更平衡的架构。** 传统低秩约束作用在不平衡的展开矩阵上，自表示探索不足。OMD 的环加桥架构在作者描述中是"平衡"的，能同时捕获视图内与视图间的高阶相关，增强全局低秩信息捕获 [1]。

4. **从分解到聚类需要可求解的统一目标。** 仅有更好的分解并不足以完成聚类；作者把 OMD 嵌入自表示 + 图正则 + 噪声分离的优化目标，用变量分离使 Z 子问题可由 OMD-ALS 求解、其余子问题有闭式解，从而让结构优势真正落到可运行的聚类算法上 [1]。

## 四、具体算法

**输入**：$V$ 个视图的特征矩阵 $\{X_v\in\mathbb R^{I\times C_v}\}_{v=1}^V$（$I$ 为样本数，$C_v$ 为第 $v$ 视图特征维）；OMD 秩 $[D_1,\dots,D_6]^\top$；惩罚参数 $\mu,\lambda>0$；自适应近邻数 $K$；算法常数 $\beta=1.5$、$\tau_{\max}$、容差 $tol=10^{-7}$、最大迭代 $\mathrm{iter}_{\max}=150$ [1]。
**输出**：$N=I$ 个样本的簇标签（由亲和矩阵 $M$ 谱聚类/K-means 得到）[1]。

### 1 模型

#### 1.1 核心符号

| 符号 | 含义与维度 |
|---|---|
| $N,V,I$ | 样本数、视图数、样本数（原文两种记法混用，此处 $N=I$） |
| $X_v\in\mathbb R^{I\times C_v}$ | 第 $v$ 视图特征矩阵；$X=\Omega(X^1,\dots,X^V)$ 为堆叠张量 |
| $Z_v,E_v\in\mathbb R^{I\times I}$ | 第 $v$ 视图自表示系数与噪声；$Z=\Phi(\mathrm{TC}(\{G^{(n)}\}_{n=1}^5),[I,I,V])$ |
| $M\in\mathbb R^{I\times I}$ | 亲和矩阵，满足 $M^\top\mathbf 1=\mathbf 1,\ 0\le M\le1$ |
| $L=D-(M+M^\top)/2$ | 图拉普拉斯；$D$ 对角元为 $\sum_j(m_{ij}+m_{ji})/2$ |
| $\{G^{(n)}\}_{n=1}^5$ | OMD 的 5 个因子；$G^{(1)}\!\in\!\mathbb R^{D_4\times I_1\times D_1\times D_5}$，$G^{(2)}\!\in\!\mathbb R^{D_1\times I_2\times D_2}$，$G^{(3)}\!\in\!\mathbb R^{D_2\times I_3\times D_3\times D_6}$，$G^{(4)}\!\in\!\mathbb R^{D_3\times I_4\times D_4}$，$G^{(5)}\!\in\!\mathbb R^{D_5\times D_6}$ |
| $D_1,\dots,D_6$ | 张量秩（开边界维度）；$R=D_1=\dots=D_6$ 时用于复杂度分析 |
| $S,W,Y,\tau$ | 分离变量、乘子与惩罚参数（ADMM） |

**张量运算基础**（均沿用原文编号）：模态-$n$ 展开 $A_{(n)}\in\mathbb R^{I_n\times I_1\cdots I_{n-1}I_{n+1}\cdots I_N}$；$n$-展开 $A_{\langle n\rangle}\in\mathbb R^{I_1\cdots I_n\times I_{n+1}\cdots I_N}$；模态-$n$ 乘积 $X=A\times_n B$，式 (1)；张量网络收缩 $G=\sum_{r^1_1,r^2_1,\dots,d_1,d_2,\dots}\prod_{n=1}^N G^{(n)}(\{r^1_n,r^2_n,\dots,d_1,d_2,\dots\})=\mathrm{TC}(\{G^{(n)}\}_{n=1}^N)$，式 (2)。其中 $D_k$ 为两因子共享并收缩的几何指标，$R_k$ 为只属于单一因子的开边界 [1]。

#### 1.2 从图聚类目标到 OMD-MVC

通用多视图图聚类目标把每对样本的第 $v$ 视图特征差加权求和并约束 $M^\top\mathbf1=\mathbf1,\ 0\le m_{ij}\le1$，写成矩阵形式为式 (3)；引入图拉普拉斯 $L=D-(M+M^\top)/2$ 后化为式 (4)：

$$
\min_{M}\ \sum_{v=1}^{V}\mathrm{tr}(X_vLX_v^\top)+\lambda\|M\|_F^2
\quad\text{s.t. } M^\top\mathbf1=\mathbf1,\ 0\le M\le1 . \tag{4}
$$

OMD-MVC 在此之上引入自表示 $X_v=X_vZ_v+E_v$、对 $Z$ 施加 OMD 低秩结构、对噪声施加 $\ell_{2,1}$ 范数，得到式 (11)：

$$
\begin{aligned}
\min_{G,Z,E,M}\ &\mu\sum_{v=1}^{V}\mathrm{tr}(Z_v^\top L Z_v)+\lambda\|M\|_F^2+\|E\|_{2,1}\\
\text{s.t. }& X_v=X_vZ_v+E_v,\ v=1,\dots,V;\\
& M^\top\mathbf1=\mathbf1,\ 0\le M\le1;\\
& Z=\Phi(\mathrm{TC}(\{G^{(n)}\}_{n=1}^5),[I,I,V]),\\
& Z=\Omega(Z^1,\dots,Z^V),\quad E=[E^1;\dots;E^V].
\end{aligned} \tag{11}
$$

其中 $\Omega(\cdot)$ 把 $\{Z_v\}$ 堆叠成三阶张量，$\Phi(\cdot,[I,I,V])$ 把收缩结果重塑为 $[I,I,V]$ 的自表示张量；获得 $M$ 后用 K-means/谱聚类给出最终标签 [1]。

**OMD 分解本体**（四阶 $X\in\mathbb R^{I_1\times I_2\times I_3\times I_4}$，式 (5)）：

$$
X=\sum_{i_1,\dots,i_4}\sum_{d_1,\dots,d_6}
G^{(1)}(d_4,i_1,d_1,d_5)\,G^{(2)}(d_1,i_2,d_2)\,G^{(3)}(d_2,i_3,d_3,d_6)\,G^{(4)}(d_3,i_4,d_4)\,G^{(5)}(d_5,d_6)
=\mathrm{TC}(\{G^{(n)}\}_{n=1}^5). \tag{5}
$$

这里 $G^{(1)}\!-\!G^{(4)}$ 沿四个模态形成 TR 环（共享 $D_1\!\dots\!D_4$ 依次相邻收缩，$D_4$ 闭合环），$G^{(5)}$ 是连接 $G^{(1)}$ 与 $G^{(3)}$ 的桥（共享 $D_5,D_6$，对应"间隔最远"的弱相关因子对），整体外形近似"⊖"。**定理 1** 给出模态展开等价性 $X_{(n)}=G^{(n)}_{(2)}(A^{\Leftarrow=n})$，使最小二乘更新可实现 [1]。

**复杂度**（原文假设 $R=D_1=\dots=D_6$）：Z 更新 $O(T_1I^2V(R^3+R^2))$，S 子问题 $O(VI^3)$，E 更新 $O(VI^2)$，M 更新 $O(I^2)$；单次迭代 $O(VI^2(T_1(R^3+R^2)+I+1)+I^2)$，谱聚类 $O(N^3)$，总体 $O(T_2VI^2(T_1(R^3+R^2)+I+1)+T_2I^2+I^3)$；$T_1,T_2$ 分别为 OMD-ALS 与 OMD-MVC 迭代数 [1]。

### 2 求解步骤

为解决式 (11) 中 $Z$ 与收缩因子的耦合，先引入分离变量 $S$ 使 $Z=S$，写出增广拉格朗日式 (13)（乘子 $W,Y$、惩罚参数 $\tau$），再按块交替更新 [1]。

1. **Z 子问题（式 14–15）**：固定 $S,E,M,W,Y,\tau$，解带 OMD 结构的最小二乘
   $\min_{G}\ \tfrac{\tau}{2}\|Z-S+W/\tau\|_F^2+\mu\sum_v\mathrm{tr}(Z_v^\top LZ_v)$，其中 $Z=\Phi(\mathrm{TC}(\{G^{(n)}\}),[I,I,V])$。OMD-ALS 把 $Z$ 的重构转成 ALS：对 $n=1,\dots,4$，固定其余因子，由式 (9)
   $\min\|X_{(n)}-G^{(n)}_{(2)}A^{\Leftarrow=n}\|_F$ 更新 $G^{(n)}=\Phi(G^{(n)}_{(2)},\mathrm{size}(G^{(n)}))$；对桥因子 $G^{(5)}$，令 $\tilde A=\mathrm{TC}(\{G^{(n)}\}_{n=1}^4)$，由式 (10) $\min\|x-g^{(5)}\tilde A_{\langle2\rangle}\|_F$ 更新。四个模态因子与桥因子轮流更新，直到 OMD-ALS 的停止判据 $\|X-X_{\mathrm{last}}\|_F/\|X_{\mathrm{last}}\|_F\le tol$；初始化用随机化或截断 SVD（实验用随机化）[1]。

2. **S 子问题（式 17，闭式）**：固定 $Z$，$\tau^t$ 下解 $\min_S \tfrac{\tau}{2}\|S-Z+W/\tau\|_F^2+\mathrm{tr}$ 型正则项，得
   $S_v^{t+1}=\big(\tau^t(\mathbf t+\mathbf t+X_v^\top X_v)+2\mu L\big)^{-1}\big(\tau^tZ_v^{t+1}+Y^t+\tau^tX_v^\top(X_v-E_v^t+W_v^t/\tau^t)\big)$（原文式 17 含 $\mathbf t+\mathbf t$ 占位项，疑为排版遗留；实现时按可用的闭式重写）[1]。矩阵 $X_v^\top X_v$ 一次形成、每轮复用。

3. **E 子问题（式 19，闭式软阈值）**：令 $H_v^t=X_v-X_vS_v^{t+1}+W_v^t/\tau^t$，则
   $E_i^{t+1}=\dfrac{\|H_i^t\|_2-1/\tau^t}{\|H_i^t\|_2}H_i^t$（当 $1/\tau^t<\|H_i^t\|_2$），否则 $E_i^{t+1}=0$ [1]。这里 $H_i^t$、$E_i^{t+1}$ 为 $H^t$、$E^{t+1}$ 的第 $i$ **列**；该 $\ell_{2,1}$ 软阈值按列收缩，保留组稀疏结构。

4. **M 子问题（式 20–22）**：由 $S$ 构造亲和，采用自适应邻居——每行只保留 $K$ 个最大值，再按 $M^\top\mathbf1=\mathbf1,\ 0\le M\le1$ 归一化 [1]。

5. **乘子与 $\tau$ 更新（式 23）**：$W_v^{t+1}=W_v^t+\tau^t(X_v-X_vS_v^{t+1}-E_v^{t+1})$；$Y^{t+1}=Y^t+\tau^t(Z^{t+1}-S^{t+1})$；$\tau^{t+1}=\min(\beta\tau^t,\tau_{\max})$，$\beta>1$ [1]。

6. **停止与输出**：Algorithm 2 取 $\tau=1$、$S,Z,E,M,W,Y$ 初始化为 0；收敛判据
   $\max\left(\|X_v-X_vS_v^{t+1}-E_v^{t+1}\|_\infty,\ \|Z^{t+1}-S^{t+1}\|_\infty\right)\le tol$；达到判据或 $\mathrm{iter}_{\max}=150$ 后，用 $M$ 谱聚类输出标签 [1]。作者注明：ADMM 的两块变量块收敛已有证明 [64]，三块及以上变量的收敛性尚不明确，故论文以经验收敛曲线补充 [1]。

## 五、实验与结果分析

### 1 实验设置与数据集

实验在四类应用（人脸、通用物体、文本、数字）的六个多视图数据集上进行，对比 13 个方法（按原文口径为六种矩阵类：GMC [41]、GFSC [52]、LMSC [53]、SFMC [54]、EOMSC-CA [55]、JMSC [58]；六种张量类：LTMSC [8]、t-SVD-MSC [9]、ETLMSC [10]、UGLTL [11]、HLR-M²VC [56]、TBGL [18]；COMSC [57] 原文归为图/其他类）。指标为 F-score、Precision、Recall、NMI、AR、ACC 六项，数值越高越好；十次试验取均值（标准差），粗体为最优、下划线为次优 [1]。表 II 给出数据集统计与 OMD 使用的四阶输入尺寸 $(I_1,I_2,I_3,I_4)$——这是理解后续各表设置（K、μ 与秩）的基础。

[![表 II · 六个数据集的统计与 OMD 输入尺寸](images/tableII.png)](images/tableII.png)

*表 II · 六个数据集的统计与 OMD 输入尺寸。*

其中 Yale 为 15 人×11 幅=165 样本、3 视图；MSRCV1 为 210 幅/7 簇/6 视图（CENT、CMT、GIST、HOG、LBP、SIFT）；ExtendYaleB 为 10 人 640 幅/3 视图；ORL 为 40 人×10 幅=400 样本/3 视图；Reuters 为 1200 篇文档/5 语言（英法德意西）/5 视图；Handwritten 为 2000 幅数字 0–9/6 视图 [1]。

### 2 主结果：与对比方法的六指标比较

各数据集上 OMD-MVC 的超参数为：Yale (K=10, μ=1)、MSRCV1 (K=13, μ=10)、ExtendYaleB (K=6, μ=5)、ORL (K=10, μ=30)、Reuters (K=11, μ=30)、Handwritten (K=10, μ=15)，逐表标题标注 [1]。表 III（Yale）中，OMD-MVC 的六项指标为 0.938/0.937/0.939/0.962/0.934/0.970（均为 0.000 标准差、表中粗体）；在同表对比方法中，t-SVD-MSC 的 F-score 为 0.902、ACC 为 0.934，UGLTL 的 ACC 为 0.912。表 V（ExtendYaleB）中，OMD-MVC 为 0.872/0.860/0.885/0.898/0.858/0.933；同表 t-SVD-MSC 的 F-score 为 0.575、ACC 为 0.676。表 VII（Reuters）中，OMD-MVC 为 0.984/0.983/0.984/0.981/0.980/0.992；同表 UGLTL 的 ACC 为 0.966。这些数值均限于各自表的超参数设置与十次均值口径，不应脱离设置做全局排序 [1]。

[![表 III · Yale 数据集聚类结果（K=10, μ=1）](images/tableIII.png)](images/tableIII.png)

*表 III · Yale 数据集聚类结果（K=10, μ=1）。*

[![表 V · ExtendYaleB 数据集聚类结果（K=6, μ=5）](images/tableV.png)](images/tableV.png)

*表 V · ExtendYaleB 数据集聚类结果（K=6, μ=5）。*

在 MSRCV1（表 IV）、ORL（表 VI）、Handwritten（表 VIII）上，OMD-MVC 的六项指标均为 1.000（标准差 0.000），但同表 UGLTL、TBGL、t-SVD-MSC、HLR-M²VC 等也有多项达到 1.000（表中以粗体/下划线区分最优与次优，具体以原表为准）。例如 Handwritten 上 t-SVD-MSC 的前五项为 0.999、ACC 为 1.000，UGLTL 与 HLR-M²VC 各项均为 1.000——因此这三张表体现的是**达到最优/并列最优**，而非 OMD 独占总优 [1]。作者按"六指标平均"口径报告：OMD-MVC 在 Yale、ORL、Reuters 上分别比次优方法高 3.59%、1.13%、8.72%，在 ExtendYaleB 上相对次优的 t-SVD-MSC 至少高 30%；这些是作者原话的平均值口径，从单表 F-score 可核对量级但不逐项重算 [1]。

作者进一步归纳：图类方法 GMC/GFSC/JSMC 在部分指标可比，但整体低于矩阵类与张量类（原文推测图聚类较难处理离群点与噪声）；张量类方法在多数指标上高于矩阵类，作者据此认为对自表示张量施加张量低秩约束更有利于捕获高阶相关 [1]。

### 3 结构效益：3TR、4TR 与 OMD 及运行时间

[![图 2 · 3TR-MVC、4TR-MVC 与 OMD-MVC 的聚类结果与运行时间](images/fig2.png)](images/fig2.png)

*图 2 · 3TR-MVC、4TR-MVC 与 OMD-MVC 在 Yale、MSRCV1、ExtendYaleB 上的六指标聚类结果与运行时间。*

该图直接检验"加一条桥是否值得"：作者报告，在 Yale 与 MSRCV1 上，4TR-MVC 相对 3TR-MVC 的六指标平均值提升约 53.10%、48.37%，而 OMD-MVC 相对 4TR-MVC 再提升 6.80%、0.96%；ExtendYaleB 上 4TR 与 3TR 接近，OMD 仍比 4TR 高 8.61%。运行时间方面，Yale 上 OMD 与 3TR 相差不大，而在样本较多的 MSRCV1、ExtendYaleB 上 OMD 明显快于 TR 类方法 [1]。曲线图的坐标数值无法从文本层逐点读取，这里只引用作者在正文给出的百分比结论与定性描述，不从图上臆读数值。

### 4 表示可视化

[![图 3 · ORL 数据集上的亲和矩阵可视化](images/fig3.png)](images/fig3.png)

*图 3 · LMSC、t-SVD-MSC 与 OMD-MVC 在 ORL 上的亲和矩阵可视化。*

[![图 4 · Yale 与 MSRCV1 上的混淆矩阵](images/fig4.png)](images/fig4.png)

*图 4 · Yale 与 MSRCV1 上的混淆矩阵。*

作者报告 OMD-MVC 学到的亲和矩阵块对角结构更清晰，对应更准确的簇划分；混淆矩阵进一步展示逐类识别情况 [1]。这些是定性证据，用于支撑"表示更可分"的论断，不替代数值指标。

### 5 收敛性、参数敏感性与秩调优

[![图 5 · MSRCV1、Reuters、ORL 上的经验收敛曲线](images/fig5.png)](images/fig5.png)

*图 5 · OMD-MVC 在 MSRCV1、Reuters、ORL 上的经验收敛曲线。*

论文定义 Reconstruction Error $=(1/V)\sum_v\|X_v-X_vS_v-E_v\|_\infty$、Match Error $=(1/V)\sum_v\|Z_v-S_v\|_\infty$，经验观察迭代次数通常落在 100–150 之间；因三块及以上变量的 ADMM 收敛尚缺理论，作者以曲线作经验补充 [1]。

[![图 6 · MSRCV1 上 μ 与 K 的参数敏感性](images/fig6.png)](images/fig6.png)

*图 6 · MSRCV1 上惩罚参数 μ 与近邻数 K 的敏感性（F-score/ACC/NMI）。*

作者报告在 $\mu\in[0.1,10]$、$K\in[5,20]$ 范围内性能相对稳定 [1]。

[![表 IX · 不同秩下 OMD-MVC 在 Yale 与 ExtendYaleB 的聚类结果](images/tableIX.png)](images/tableIX.png)

*表 IX · 不同秩下 OMD-MVC 在 Yale 与 ExtendYaleB 的聚类结果。*

表 IX 显示：Yale 的最优秩为 $(5,5,5,5,3,3)$，六指标 0.938/0.937/0.939/0.962/0.934/0.970；ExtendYaleB 的最优秩为 $(5,5,5,5,5,5)$，六指标 0.872/0.860/0.885/0.898/0.858/0.933。作为对照，Yale 取 $(2,2,2,2,2,2)$ 时 F-score 仅 0.584、ACC 0.648，取 $(4,4,4,4,4,4)$ 时 F-score 0.854、ACC 0.927。**疑点**：正文文字把 $(5,5,5,5,5,5)$ 说成 "MSRCV1 的最优秩"，但表 IX 标题与数据均为 Yale 与 ExtendYaleB，且该秩恰为 ExtendYaleB 的最优——此处按表 IX 事实记为 ExtendYaleB，正文出入记为原文疑点，不予臆断 [1]。

## 六、总结

1. **结构设计的依据是弱相关模态的补连。** OMD 在 TR 环上只加一条桥，连接由指数相关衰减判定为最弱相关的、距离最远的一对非相邻因子；相比 FCTN 式增环的平方级超参数，这条桥以最小额外因子强化非相邻关系，并保持收缩计算可行 [1]。

2. **从分解到聚类是可求解的统一目标。** OMD-MVC 把 OMD 作为自表示张量的低秩先验，配合图拉普拉斯正则与 $\ell_{2,1}$ 噪声项；变量分离后，Z 子问题由 OMD-ALS 求因子，S、E 有闭式解，M 由自适应近邻给出，整体用 ADMM 交替更新，最终由亲和矩阵谱聚类输出标签 [1]。

3. **性能结论需带设置与范围理解。** 在六个数据集的十次均值口径下，OMD-MVC 在所比较方法中取得有竞争力乃至最优的六指标结果；例如 Yale (K=10, μ=1) 的 ACC=0.970、ExtendYaleB (K=6, μ=5) 的 ACC=0.933、Reuters (K=11, μ=30) 的 ACC=0.992，而 MSRCV1、ORL、Handwritten 上多方法并列达到 1.000。作者报告的 3.59%/1.13%/8.72% 等增幅为"六指标平均"口径，应据此理解 [1]。

4. **成本与严谨性边界。** 总体复杂度含 OMD-ALS 内层 $T_1$ 与 ADMM 外层 $T_2$，并含谱聚类的 $O(N^3)$；运行时间优势在较大样本数据集上更明显 [1]。三块及以上变量的 ADMM 收敛性尚不明确，论文以经验曲线补充；秩调优的正文字句与表 IX 存在出入，已作为疑点标记而非臆断；原始 PDF 表 II–IX 的数值主体为矢量图形、无文本层，笔记数值取自已验证译稿并用原表裁切图对照 [1]。

## 来源

- Yingcong Lu, Yipeng Liu, Zhen Long, Zhangxin Chen, and Ce Zhu. "O-minus Decomposition for Multiview Tensor Subspace Clustering." *IEEE Transactions on Artificial Intelligence*, vol. 5, no. 3, pp. 1207–1220, Mar. 2024. DOI: 10.1109/TAI.2023.3293479.
