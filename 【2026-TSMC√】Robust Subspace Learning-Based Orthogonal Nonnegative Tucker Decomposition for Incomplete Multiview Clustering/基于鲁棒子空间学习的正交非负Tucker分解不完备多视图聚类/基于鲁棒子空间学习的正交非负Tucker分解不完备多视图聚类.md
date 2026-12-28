---
layout: note
title: 基于鲁棒子空间学习的正交非负Tucker分解不完备多视图聚类
venue: "IEEE Transactions on Systems, Man, and Cybernetics: Systems, 2026"
topic: 多视图聚类
tags: [多视图聚类, 聚类分析]
---

# 基于鲁棒子空间学习的正交非负Tucker分解不完备多视图聚类

## 一、主要研究内容

不完备多视图聚类（incomplete multiview clustering, IMVC）的目标是在部分视图存在样本缺失的情况下，同时完成数据补全与样本划分。多数现有 IMVC 方法以矩阵分解获得低维表示，但存在两点不足：一是矩阵形式难以刻画视图之间的高阶相关性；二是所得表示判别性不足。本文提出 SONTDML（Subspace learning-based Orthogonal Nonnegative Tucker Decomposition-based Multi-view Learning），一种以正交非负 Tucker 分解（ONTD）为核心的 IMVC 模型，整体链路为：

1. **鲁棒自表示**：对每个视图做不完备子空间学习，引入补全矩阵 \(A^{(h)}\) 与索引矩阵 \(P^{(h)}\)，在自表达约束下同时学习自表示矩阵 \(Z^{(h)}\) 与重构误差 \(E^{(h)}\)，并以 \(\ell_{2,1}\) 范数约束误差以增强对异常值与复杂扰动的鲁棒性。
2. **自表达张量与低秩约束**：将各视图的 \(Z^{(h)}\) 堆叠为自表达张量 \(Z\in\mathbb{R}^{N\times N\times H}\)，用张量核范数 \(\|Z\|_{\circledast}\) 约束其低秩性，从高阶结构上保留跨视图一致性。
3. **判别性低维表示**：对 \(Z\) 做非负 Tucker 分解，得到核心张量 \(G\) 与因子矩阵 \(U,V,W\)；对因子矩阵的 Kronecker 积 \((W\otimes U)\) 施加正交约束，使 \(F=VG_{(2)}\) 成为判别性更强、旋转不变的低维表示，并叠加流形正则 \(\mathrm{Tr}(F^TLF)\) 保留数据的几何结构。
4. **求解与验证**：设计基于 ADMM 的迭代算法，给出复杂度与收敛性分析，在七个基准数据集的不同缺失率下与十一种先进 IMVC 方法比较。

方法在 YaleA、MSRC-v1、MSRC-v6、COIL20、100Leaves、Hdigit、Cifar 上以 ACC、NMI、Purity、F-score、Precision、Recall、ARI 七个指标评估，验证了其在处理不完备数据、提取低秩特征与捕获流形结构方面的有效性。

## 二、主要贡献

1. **统一的 ONTD-IMVC 框架**（第 III、IV 节）：把不完备子空间学习得到的自表示矩阵堆叠为张量，用 Tucker 分解同时获得跨视图高阶相关性与低维判别表示，并设计 ADMM 求解器，给出复杂度 \(O(HN^2\log N+HN^3)\) 与收敛到驻点的证明。

2. **自表达张量 + 张量核范数的低秩保持**（式 (9)、定义 3）：将各视图自表示组织为 \(Z\in\mathbb{R}^{N\times N\times H}\)，以 \(\|Z\|_{\circledast}=\sum_{i}\sum_{j}\sigma_j(Z^{(i)})\) 约束低秩，替代逐视图的 Frobenius 对齐 \(\sum_{i,j}\|Z^{(i)}-Z^{(j)}\|_F^2\)，从而刻画视图间高阶相关。

3. **Kronecker 积正交约束的判别性表示**（式 (4)–(6)）：对 \((W\otimes U)^T(W\otimes U)=I\) 施加正交约束，使 \(VG_{(2)}\) 在低维嵌入中保留类间可分性；文中借鉴 Ding 的单侧正交 NMF [24] 并将其推广到 NTD，且以乘法规则更新各因子。

## 三、主要动机

- **跨视图一致性的高阶结构被忽略**：主流 IMVC 用 \(\sum_{i,j}\|Z^{(i)}-Z^{(j)}\|_F^2\) 做视图对齐，只能刻画两两低阶关系，无法表达视图间高阶相关性。本文改用张量堆叠 + Tucker 分解 + 张量核范数，从张量结构上建模一致性（第 I、III-B 节）。

- **Frobenius 范数对异常值敏感**：以 \(\|\cdot\|_F\) 约束重构误差在存在离群点与复杂扰动时鲁棒性不足。本文对误差 \(E^{(h)}\) 采用 \(\ell_{2,1}\) 范数（式 (9) 的 \(\lambda_1\) 项），按列抑制离群样本的影响（第 I、III-A 节）。

- **低维表示的判别性不足**：现有方法获得表示后较少显式约束其类间可分性。本文对因子矩阵 Kronecker 积施加正交约束（式 (6)），使分解所得表示兼具低秩与判别特性，并用图拉普拉斯 \(\mathrm{Tr}(F^TLF)\) 保持局部几何（第 I、III-C 节）。

## 四、具体算法

### 4.1 输入与输出

- **输入**：不完备多视图数据 \(\{X^{(h)}\}_{h=1}^{H}\)、索引矩阵 \(\{P^{(h)}\}_{h=1}^{H}\)、参数 \(\lambda_1,\lambda_2,\lambda_3,\lambda_4,\beta\)、惩罚参数 \(\mu=10^{-2}\)、\(\mu_{\max}=10^{8}\)、\(\rho=1.2\)、\(\varepsilon=10^{-8}\)、\(m_1=m_2=30\)、\(m_3\in\{2,3\}\)。
- **输出**：因子矩阵 \(V\) 与核心张量 \(G\)；由此得到表示 \(F=VG_{(2)}\)，在 \(F\) 上执行 K-means 得到聚类标签。

### 4.2 核心符号与维度表

| 符号 | 维度 | 含义 |
|---|---|---|
| \(N\), \(H\) | 标量 | 样本总数、视图总数 |
| \(X^{(h)}\) | \(\mathbb{R}^{d_h\times N_h}\) | 第 \(h\) 视图已观测数据 |
| \(P^{(h)}\) | \(\mathbb{R}^{N_h\times N}\) | 索引矩阵，缺失样本对应列为 0 |
| \(A^{(h)}\) | \(\mathbb{R}^{d_h\times N_h}\) | 第 \(h\) 视图补全矩阵 |
| \(Y^{(h)}=X^{(h)}+A^{(h)}P^{(h)}\) | \(\mathbb{R}^{d_h\times N}\) | 补全后的数据矩阵 |
| \(Z^{(h)}\) | \(\mathbb{R}^{N\times N}\) | 第 \(h\) 视图自表示矩阵 |
| \(E^{(h)}\) | \(\mathbb{R}^{d_h\times N}\) | 重构误差矩阵 |
| \(Z\) | \(\mathbb{R}^{N\times N\times H}\) | 堆叠自表达张量 |
| \(G\) | \(\mathbb{R}^{m_1\times m_2\times m_3}\) | 核心张量 |
| \(U,V\) | \(\mathbb{R}^{N\times m_1}\), \(\mathbb{R}^{N\times m_2}\) | 模式 1、2 因子矩阵 |
| \(W\) | \(\mathbb{R}^{H\times m_3}\) | 模式 3 因子矩阵 |
| \(F=VG_{(2)}\) | \(\mathbb{R}^{N\times m_1m_3}\) | 判别性低维表示 |
| \(S^*\), \(D_S\), \(L\) | \(\mathbb{R}^{N\times N}\) | 相似矩阵、度矩阵、拉普拉斯矩阵 \(L=D_S-S^*\) |

### 4.3 模型构造

**（1）不完备子空间学习。** 完备情形的自表达模型为

\[
\min_{Z^{(h)},E^{(h)}}\ \sum_{h=1}^{H}\Psi\!\left(Z^{(h)}\right)+\omega\,\Omega\!\left(E^{(h)}\right),\quad \mathrm{s.t.}\ \bar{X}^{(h)}=\bar{X}^{(h)}Z^{(h)}+E^{(h)}. \tag{1}
\]

引入补全矩阵后，不完备情形写成

\[
\min_{Z^{(h)},E^{(h)}}\ \sum_{h=1}^{H}\Psi\!\left(Z^{(h)}\right)+\omega\,\Omega\!\left(E^{(h)}\right),\quad \mathrm{s.t.}\ X^{(h)}+A^{(h)}P^{(h)}=\left(X^{(h)}+A^{(h)}P^{(h)}\right)Z^{(h)}+E^{(h)}. \tag{2}
\]

其中 \(P^{(h)}_{i,j}=1\) 表示第 \(h\) 视图第 \(i\) 个缺失样本对应全局第 \(j\) 个样本，否则为 0。

**（2）正交非负 Tucker 分解。** 对 \(Z\in\mathbb{R}^{N\times N\times H}_+\)，Tucker 分解为

\[
\min_{G,U,V,W}\ \left\|Z-G\times_1 U\times_2 V\times_3 W\right\|_F^2,\quad \mathrm{s.t.}\ G,U,V,W\geq 0. \tag{3}
\]

沿模式 2 展开为

\[
\min\ \left\|Z_{(2)}-VG_{(2)}(W\otimes U)^T\right\|_F^2,\quad \mathrm{s.t.}\ G_{(2)},U,V,W\geq 0, \tag{4}
\]

其中 \(W\otimes U\in\mathbb{R}^{N^2\times m_3m_1}\)。借鉴单侧正交 NMF [24]：

\[
\min_{F,G\geq 0}\ \|X-FG^T\|_F^2,\quad \mathrm{s.t.}\ G^TG=I, \tag{5}
\]

本文对 NTD 的因子矩阵的 Kronecker 积施加正交约束：

\[
\min\ \left\|Z_{(2)}-VG_{(2)}(W\otimes U)^T\right\|_F^2,\quad \mathrm{s.t.}\ (W\otimes U)^T(W\otimes U)=I,\ G_{(2)},U,V,W\geq 0. \tag{6}
\]

此时 \(VG_{(2)}\) 成为强低维表示，\(U,W\) 相当于刚性旋转，从而提升判别性。

**（3）流形正则。** 对称 KNN 相似图定义为 \(S^{(h)}_{ij}=1\) 当且仅当 \(x_i\in\mathcal{N}_k(x_j)\) 且 \(x_j\in\mathcal{N}_k(x_i)\)，取平均相似矩阵

\[
S^*=\frac{1}{H}\sum_{h=1}^{H}S^{(h)}, \tag{7}
\]

并以 \(F=VG_{(2)}\) 构造图正则项

\[
\mathrm{Tr}\!\left(F^TLF\right),\quad L=D_S-S^*. \tag{8}
\]

**（4）统一目标函数。**

\[
\begin{aligned}
\min_{\Pi}\ &\|Z-G\times_1 U\times_2 V\times_3 W\|_F^2
+\lambda_1\sum_{h=1}^{H}\|E^{(h)}\|_{2,1}
+\lambda_2\,\mathrm{Tr}\!\left(F^TLF\right)
+\lambda_3\sum_{h=1}^{H}\|A^{(h)}\|_F^2
+\lambda_4\|Z\|_{\circledast}\\
\mathrm{s.t.}\ &X^{(h)}+A^{(h)}P^{(h)}=\left(X^{(h)}+A^{(h)}P^{(h)}\right)Z^{(h)}+E^{(h)},\quad Z=\Phi\!\left(Z^{(1)},\ldots,Z^{(H)}\right),\\
&(W\otimes U)^T(W\otimes U)=I,\quad G,U,V,W\geq 0,\quad Z^{(h)}\geq 0,\ \mathrm{diag}\!\left(Z^{(h)}\right)=0,\ Z^{(h)}\mathbf{1}=1,
\end{aligned} \tag{9}
\]

其中 \(\Pi=\{Z^{(h)},A^{(h)},E^{(h)},G,U,V,W\}\)，\(\|Z\|_{\circledast}=\sum_{i=1}^{I_3}\sum_j\sigma_j(Z^{(i)})\) 为张量核范数（定义 3，通过对第三维切片做矩阵核范数求和）。

### 4.4 交替优化求解

引入辅助变量 \(D=Z\)、\(C=Z\) 以分离 Frobenius 拟合项与张量核范数项，采用 ADMM 求解，增广拉格朗日函数为

\[
\begin{aligned}
\mathcal{L}(\bar{\Pi})=\ &\|D-G\times_1 U\times_2 V\times_3 W\|_F^2+\lambda_4\|C\|_{\circledast}\\
&+\sum_{h=1}^{H}\Big[\frac{\mu}{2}\Big\|Y^{(h)}-Y^{(h)}Z^{(h)}-E^{(h)}+\frac{Q_1^{(h)}}{\mu}\Big\|_F^2
+\frac{\mu}{2}\Big\|Z^{(h)}-C^{(h)}+\frac{Q_2^{(h)}}{\mu}\Big\|_F^2\\
&\qquad+\frac{\mu}{2}\Big\|Z^{(h)}-D^{(h)}+\frac{Q_3^{(h)}}{\mu}\Big\|_F^2
+\lambda_1\|E^{(h)}\|_{2,1}+\lambda_3\|A^{(h)}\|_F^2\Big]
+\lambda_2\,\mathrm{Tr}\!\left(F^TLF\right),
\end{aligned} \tag{10}
\]

约束同式 (9)，其中 \(Q_1^{(h)},Q_2^{(h)},Q_3^{(h)}\) 为拉格朗日乘子，\(\mu\) 为惩罚参数。各变量按如下闭式或乘法规则交替更新：

- **\(Z^{(h)}\)（式 (11)–(15)）**：令
  \(\breve{Z}^{(h)}=\left(\mu Y^{(h)T}Y^{(h)}+2\mu I_N\right)^{-1}Z_1^{(h)}\)，其中
  \(Z_1^{(h)}=\mu Y^{(h)T}Y^{(h)}-\mu Y^{(h)T}E^{(h)}+Y^{(h)T}Q_1^{(h)}+\mu C^{(h)}+\mu D^{(h)}-Q_3^{(h)}-Q_2^{(h)}\)；再投影到行随机约束：
  \[
  Z^{(h)}_{ij}=\begin{cases}0,&i=j,\\ \left(\breve{Z}^{(h)}_{ij}+\vartheta\right)_+,&i\neq j,\end{cases}
  \quad \vartheta=\frac{1}{n-1}-\frac{1}{n-1}\sum_{j\neq i}\breve{Z}^{(h)}_{ij}. \tag{14-15}
  \]

- **\(E^{(h)}\)（式 (16)–(18)，引理 1）**：按列做 \(\ell_{2,1}\) 收缩，
  \(E^*_{(:,i)}=E^{(h)}_{1(:,i)}-\frac{\lambda}{2}\frac{E^{(h)}_{1(:,i)}}{\|E^{(h)}_{1(:,i)}\|_2}\) 当 \(\|E^{(h)}_{1(:,i)}\|_2>\frac{\lambda}{2}\)，否则为 0。

- **\(A^{(h)}\)（式 (19)–(20)）**：
  \(A^{(h)}=-\mu Y_1^{(h)}Y_2^{(h)T}\left[2\lambda_3 I_{N_h}+\mu Y_2^{(h)}Y_2^{(h)T}\right]^{-1}\)，其中 \(Y_1^{(h)}=X^{(h)}-X^{(h)}Z^{(h)}-E^{(h)}+Q_1^{(h)}/\mu\)，\(Y_2^{(h)}=P^{(h)}-P^{(h)}Z^{(h)}\)。

- **\(U\)（式 (21)–(25)）**：
  \[
  U^*\leftarrow U\odot\frac{\left[D\times_2 V^T\times_3 W^T\right]_{(1)}G_{(1)}^T}{\left[G\times_1 U\times_2 V^TV\times_3 W^TW\right]_{(1)}G_{(1)}^T+\beta U\,\mathrm{Tr}(W^TW)}. \tag{25}
  \]

- **\(V\)、\(W\)（式 (26)、(27)）**：
  \[
  V^*\leftarrow V\odot\frac{\left[D\times_1 U^T\times_3 W^T\right]_{(2)}G_{(2)}^T+\lambda_2 S^*VG_{(2)}G_{(2)}^T}{\left[G\times_1 U^TU\times_2 V\times_3 W^TW\right]_{(2)}G_{(2)}^T+\lambda_2 D_SVG_{(2)}G_{(2)}^T}, \tag{26}
  \]
  \[
  W^*\leftarrow W\odot\frac{\left[D\times_1 U^T\times_2 V^T\right]_{(3)}G_{(3)}^T}{\left[G\times_1 U^TU\times_2 V^TV\times_3 W\right]_{(3)}G_{(3)}^T+\beta W\,\mathrm{Tr}(U^TU)}. \tag{27}
  \]

- **\(G\)（式 (28)–(31)）**：
  \[
  G^*\leftarrow G\odot\frac{D\times_1 U^T\times_2 V^T\times_3 W^T+\lambda_2\,G\times_2 V^TS^*V}{G\times_1 U^TU\times_2 V^TV\times_3 W^TW+\lambda_2\,G\times_2 V^TD_SV}. \tag{31}
  \]

- **\(D\)（式 (32)–(33)）**：\(\mathrm{vec}(D^*)=\frac{2\,\mathrm{vec}(K)+\mu\,\mathrm{vec}(Z)+\mathrm{vec}(Q_3)}{2+\mu}\)，其中 \(K=G\times_1U\times_2V\times_3W\)，再 reshape 为 \(N\times N\times H\)。

- **\(C\)（式 (34)，引理 2）**：由张量 tubal-收缩算子 \(\mathcal{B}_{n_3\eta}(M)=\mathcal{U}*\mathcal{B}_{n_3\eta}(\mathcal{S})*\mathcal{V}^T\) 求解，其中频域对角元素为 \(\left[1-\frac{n_3\eta}{\mathcal{S}^{(j)}(i,i)}\right]_+\)。

- **乘子与惩罚参数（式 (35)）**：\(Q_1^{(h)}+=\mu(Y^{(h)}-Y^{(h)}Z^{(h)}-E^{(h)})\)、\(Q_2^{(h)}+=\mu(Z^{(h)}-C^{(h)})\)、\(Q_3^{(h)}+=\mu(Z^{(h)}-D^{(h)})\)、\(\mu=\min(\mu_{\max},\rho\mu)\)。

**收敛条件（式 (36)）**：当 \(\|Y^{(h)}-Y^{(h)}Z^{(h)}-E^{(h)}\|_\infty\)、\(\|Z^{(h)}-C^{(h)}\|_\infty\)、\(\|Z^{(h)}-D^{(h)}\|_\infty\) 均小于 \(\varepsilon\) 时停止。算法 1 的初始化中，\(Z^{(h)}\) 由 \(X^{(h)}\) 的二值 KNN 图初始化，缺失样本对应元素置 0；因子矩阵与核心张量随机生成。

### 4.5 复杂度分析

\(Z^{(h)}\) 更新中式 (12) 求逆为 \(O(HN^3)\)；\(E^{(h)}\) 为 \(O(HN^2d_h)\)；\(A^{(h)}\) 为 \(O(Hd_hN^2+Hd_hNN_h)\)；\(U\) 为 \(O(Nm_1+2m_2N^2H)\)；\(V\) 为 \(O(Nm_2+2N^2Hm_1)\)；\(W\) 为 \(O(Hm_3+2N^2Hm_1)\)；\(G\) 为 \(O(m_1m_2m_3+2N^2m_1H)\)；\(C\) 的 FFT 与 t-SVD 为 \(O(HN^2\log N+H^2N^2)\)；\(D\) 为 \(O(HN^2)\)。考虑 \(N_h,d_h,\{m_i\}_{i=1}^3,H\leq N\)，算法整体复杂度为

\[
O\!\left(HN^2\log N+HN^3\right). \tag{复杂度}
\]

**收敛性**：由于问题非凸且为多块结构，ADMM 的理论分析具有挑战性 [28],[29]。作者证明算法 1 生成的序列 \(\{P^k\}\) 有界，各变量序列满足 Cauchy 性质从而收敛，极限点 \(P^*\) 是优化问题的一个驻点（证明见补充材料附录 A、B）。

## 五、实验与结果分析

**实验设置。** 七个基准数据集的统计见表 I。十一种对比方法为 HCLS_CGL [30]、SLESC [17]、IMSC_AGL [31]、FIMVC-VIA [32]、SIMVC-SA [33]、SIMC_ADC [34]、MIMB [35]、PIMVC [18]、TAA-IMC [36]、ASRC [37]、PBDAL [38]。七个指标 ACC、NMI、Purity、F-score、Precision、Recall、ARI 均越高越好。Hdigit 与 Cifar 的结果见补充材料表 II、表 III。

![表 I：七个基准数据集统计](note_images/table1.png)

![表 II：不同 IMVC 方法的能力比较](note_images/table2.png)

**（1）主结果。** MSRC-v6（表 III）上，SONTDML 在全部七个指标、五个缺失率下均为第二佳，ACC 在不同缺失率下保持约 90%；ASRC 在该数据集各缺失率下取得最佳。原文报告：在缺失率 0.1 时，相对第三佳模型，SONTDML 的 ACC 提高 4%、NMI 提高 6%、Purity 提高 4%，F-score、Precision、Recall 均提高 9%，ARI 提高 10%。表 III 中 SONTDML 的 ACC 在缺失率 0.1→0.5 依次为 94.67±0.00、93.16±0.50、92.83±1.45、92.73±0.16、91.83±0.92。

![表 III：MSRC-v6 不同缺失率下各方法的聚类性能](note_images/table3.png)

YaleA（表 IV）上，SONTDML 的 ACC 在缺失率 0.1/0.3/0.5 分别为 91.88/82.67/79.56，NMI 在 0.1 缺失率下为 90.99、Purity 为 92.06，原文指出 0.1 缺失率下 ACC 超过 90%。MSRC-v1（表 V）上，SONTDML 的 ACC 在 0.1/0.3/0.5 缺失率下分别为 86.49/90.33/92.24。

![表 IV：YaleA 数据集各方法聚类结果](note_images/table4.png)

![表 V：MSRC-v1 数据集各方法聚类结果](note_images/table5.png)

COIL20（表 VI）上，SONTDML 的 ACC 在缺失率 0.1→0.5 为 82.73±2.74、81.09±3.05、80.61±2.99、80.95±2.88、80.14±3.20，NMI 全程约 90%；原文指出 PBDAL 在 COIL 数据集上同样表现良好。100Leaves（表 VII）上，SONTDML 的 ACC 在缺失率 0.1→0.5 为 71.32±1.41、70.78±1.61、69.49±1.74、68.91±1.49、68.34±1.77；原文指出 ASRC 对 100Leaves 数据集适应性较高。补充材料表 II 中 HCLS_CGL 取得较好效果、所提模型结果可比；补充表 III 中 ASRC 效果更好、SONTDML 亦有良好表现。

![表 VI：COIL20 数据集不同缺失率下各方法聚类结果](note_images/table6.png)

![表 VII：100Leaves 数据集不同缺失率下各方法聚类结果](note_images/table7.png)

**（2）可视化分析。** 图 3 的雷达图显示 SONTDML 在 MSRC-v6 上多数指标包围面积更大、整体性能占优；图 4 的雷达图显示其在所有数据集多数指标上保持优势，且随缺失率上升优势明显。图 5 的 YaleA 热力图将 165 个样本划为 15 个簇，SONTDML 的 15 个黄色方块比对比方法更完整；MIMB 与 PIMVC 的大亮块缺乏清晰块对角结构，其余方法呈杂乱或模糊块。

**（3）收敛性。** 图 6 显示式 (36) 的三个残差在七个数据集上均在第 80 次迭代内达到稳定。

**（4）参数分析。** 在缺失率 0.2 的 MSRC-v1 上：\(\lambda_1=10^{-1}\)、\(\lambda_2=10^{-3}\) 时多数指标最优（Recall 例外，为 \(\lambda_1=10^{2}\)、\(\lambda_2=10^{-3}\)）；\(\lambda_4=10\) 时取值较高、\(\lambda_4=10^{2}\) 时最低，\(\lambda_3\in\{10^{-3},10^{-2},10^{-1}\}\) 时各指标最大；\(\beta=10\) 时各指标最大，\(\beta\geq 100\) 时明显下降。

**（5）消融实验。** 在 YaleA 上设计四个退化模型 SONTDML-d1～d4，分别对应 \(\lambda_1\)～\(\lambda_4\) 四个正则项。图 7（ACC、NMI）显示完整模型在噪声处理、流形学习、拟合度与低秩特性方面均优于退化模型，验证了各模块的贡献。

## 六、总结

本文提出 SONTDML，一种面向不完备多视图聚类的正交非负 Tucker 分解模型。其以不完备子空间学习获得鲁棒自表示，将自表示矩阵堆叠为张量并以张量核范数保持低秩，再对因子矩阵 Kronecker 积施加正交约束得到判别性低维表示，同时以图拉普拉斯保持几何结构；配套的 ADMM 算法具有 \(O(HN^2\log N+HN^3)\) 复杂度并收敛到驻点。七个数据集、多种缺失率下的实验验证了模型在处理缺失数据、提取低秩特征与捕获流形结构上的有效性。作者提出的后续方向是将模型扩展到动态数据场景，并融合深度学习技术进行特征提取。

## 来源

- 原文：Jingfeng Su, Hangjun Che, You Zhao, Deqiang Ouyang, Xing He, Man-Fai Leung, Shiping Wen, "Robust Subspace Learning-Based Orthogonal Nonnegative Tucker Decomposition for Incomplete Multiview Clustering," IEEE Transactions on Systems, Man, and Cybernetics: Systems, 2026, DOI: 10.1109/TSMC.2026.3717430.
- 公式与实验数值均取自原文正文（第 II–VI 节、式 (1)–(36)、表 I–VII、图 1–7）；补充材料（附录 A/B、补充表 II/III、补充图 1–3）不在 14 页正文内，文中仅转述正文对其的引用说明。
- 代码：https://github.com/suxiao1824308603/SONTDML
- 数值核对：表格数值单元格为矢量图形，正文文本层无法直接读出，数值经 OCR 双重核对。
