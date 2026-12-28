---
layout: note
title: TCC-MVGC：面向多视图图数据的基于张量的共识聚类
venue: "Knowledge-Based Systems · 2026 · 352:116923"
topic: 多视图图聚类
tags: [张量表示, Tucker分解, 角色专门化, 跨视图注意力, 共识学习, 局部敏感哈希, Nyström近似]
---

# TCC-MVGC：面向多视图图数据的基于张量的共识聚类

## 一、主要研究内容

这篇论文处理的是**多视图图数据的无监督分组**：同一个节点集合同时带有多个视图，每个视图 \(v\) 给出一张邻接矩阵 \(A_v\in\mathbb R^{n\times n}\) 和一份节点属性 \(X_v\in\mathbb R^{n\times d_v}\)，目标是把 \(n\) 个节点划成 \(K\) 个簇 [1]。难点不在"多视图"本身，而在三处相互叠加的退化：其一，视图之间的高阶相关性（尤其是拓扑视图与属性视图之间的多方依赖）无法由成对的矩阵关系充分表达；其二，固定加权平均或早期拼接式的融合不能随节点上下文改变各视图的贡献，拓扑紧密而语义松散（或相反）的簇难以避免；其三，成对相似度 \(O(n^2d)\) 与谱分解 \(O(n^3)\) 在百万节点图上不可承受，作者称已有方法在十万节点级标准硬件上可超过 48 小时 [1]。

论文提出的 TCC-MVGC 把这三处困难串成一条可追溯的计算链。第一阶段把每个视图编码到公共隐维度 \(d\)，再沿第三模态堆叠成三阶张量 \(\mathcal T\in\mathbb R^{n\times d\times V}\)，用 Tucker 分解的核心张量 \(\mathcal G\) 和视图因子矩阵 \(U^{(3)}\) 承载多方交互与视图间线性依赖，并用簇原型对比损失拉近节点与其原型。第二阶段为每个视图学一个角色概率 \(R_v\)，通过跨视图注意力得到 \(Z_v^{\mathrm{enhanced}}\)，再按节点—视图兼容度算动态权重 \(w_i^v\)，合成 \(z_i^{\mathrm{fused}}\)。第三阶段把特征相似度、拓扑相似度、跨视图相似度按 \(\alpha,\beta,\gamma\) 合成 \(S_{\mathrm{consensus}}\)，以局部敏感哈希（LSH）近似前者、以 Nyström 近似谱嵌入，最后对近似嵌入做 K-means 得到标签 [1]。作者在七个基准数据集上与 14 个对比方法比较 ACC、NMI、F1、ARI 四项指标，并报告了消融、收敛、效率、视图权重和 t-SNE 可视化结果 [1]。

## 二、主要贡献

1. **基于 Tucker 分解的三阶张量表示。** 各视图表示先经多尺度图卷积投影到公共维度 \(d\)，再拼成 \(\mathcal T\in\mathbb R^{n\times d\times V}\)；式 (2) 的分解把多方交互集中在 \(\mathcal G\in\mathbb R^{r_1\times r_2\times r_3}\)，视图因子 \(U^{(3)}\in\mathbb R^{V\times r_3}\) 显式建模视图间依赖。作者选择 Tucker 而非 CP（无核心张量）、t-SVD（循环结构、与图数据兼容性差）或 Tensor Train（三阶可解释性低、与图神经网络联合优化复杂）[1]。表 4 中"w/o Tensor"变体在 ACM、DBLP 的 ACC 分别为 87.2%、88.6%，完整模型为 93.1%、93.7%；§4.7.2 以这两集平均下降 5.5 个百分点（相对 6.3%）说明其作用 [1]。
2. **带角色专门化的协同融合。** 式 (5) 用全局池化加 MLP/softmax 给视图分配结构专家、属性专家等角色；式 (6)–(7) 用跨视图注意力与残差连接交换知识；式 (8)–(9) 为**每个节点**计算 \(w_i^v\) 后加权融合。表 4 中"w/o Role Specialization"在 ACM 为 91.8%，"w/o Adaptive Fusion"为 90.2%，完整模型为 93.1%；§4.7.2 报告移除角色专门化带来平均相对 ACC 下降 1.6% [1]。
3. **近线性复杂度的共识学习。** LSH 把相似度计算从 \(O(n^2d)\) 降到 \(O(Lnd+n\log n)\)，Nyström 把特征分解从 \(O(n^3)\) 降到 \(O(m^3+nm^2)\)；§4.6 的引理给出固定 \(r_i,L,m\) 时关于 \(n\) 的线性时间界。表 5 中本方法处理 Amazon Computer（13,381 节点）用 285 秒、Reddit-MV（50,000 节点）用 892 秒，而 MGCC、MAGCN、O2MAC、CMGEC 在 Reddit-MV 上均为 N/A [1]。
4. **逐组件的实验与理论核销。** §4.6–4.7 给出 LSH 与 Nyström 的误差界、块坐标下降下的非递增损失和张量/角色的表征优势分析；§5 在七个数据集上同时报告主结果（表 3）、消融（表 4）、效率（表 5）、视图权重（表 6）、参数敏感性（图 3）和可视化（图 4–5），使每个设计都有对应的观察量 [1]。

## 三、主要动机

1. **成对视图关系不足以表达拓扑—属性的多方依赖。** 论文指出矩阵表示主要捕获视图间的两两关系，已有张量方法又多聚焦特征视图而未把连通模式与节点语义统一建模；作者在 DBLP 上的初步实验显示，只捕获成对相关的方法准确率比考虑三向交互的方法低约 7%–8% [1]。这直接引出式 (1)–(2) 的张量堆叠与 Tucker 分解，以及 \(U^{(3)}\) 上的跨视图相关性建模。
2. **静态融合无法表达依上下文变化的互补角色。** 固定加权平均或拼接不能随节点与簇的不同改变视图贡献，结果是拓扑内聚但语义碎片化，或语义一致但拓扑松散。论文因此在式 (5)–(9) 中依次引入角色分配、跨视图注意力和节点特定的自适应权重，使融合策略随局部上下文调整 [1]。
3. **全局成对计算挡住了百万节点场景。** 作者以 \(O(n^2d)\) 相似度与 \(O(n^3)\) 特征分解为瓶颈，指出大规模应用不能以牺牲聚类质量为代价换取可扩展性。式 (10)–(12) 因而把特征、拓扑、跨视图三类证据统一成一份共识图，并用 LSH 与 Nyström 近似替代全局运算 [1]。

## 四、具体算法

**输入**：多视图图 \(\{\mathcal G_v\}_{v=1}^V\)，其中 \(\mathcal G_v=(A_v,X_v)\)；簇数 \(K\)、角色数 \(C\)、温度 \(\tau\)、跨视图系数 \(\lambda\)、损失权重 \(\lambda_1,\lambda_2,\lambda_3\)；公共隐维度 \(d\)、Tucker 秩 \(r_1,r_2,r_3\)、哈希函数数 \(L\)、标志节点数 \(m\)、稀疏化近邻数 \(k\)。
**输出**：训练好的模型参数与 \(n\) 个节点的簇标签；算法 3 另输出共识图 \(S_{\mathrm{consensus}}\)。

图 1 把流程画成三条流水线：张量表示、协同融合、高效聚类；算法 1–3 逐条实现，算法 4 将其串为训练循环 [1]。

[![图 1 · TCC-MVGC 系统架构：三条计算流水线及其交互](images/fig1.png)](images/fig1.png)

*图 1 · TCC-MVGC 系统架构：张量表示、协同融合与高效聚类三条流水线的交互。*

### 1 模型

#### 1.1 核心符号与维度

| 符号 | 含义与维度 |
|---|---|
| \(V,n,K\) | 视图数、节点数、簇数 |
| \(\mathcal G_v=(A_v,X_v)\) | 视图 \(v\) 的邻接矩阵 \(A_v\in\mathbb R^{n\times n}\) 与特征矩阵 \(X_v\in\mathbb R^{n\times d_v}\) |
| \(d,d_v,r_i\) | 公共隐维度、视图 \(v\) 原始特征维度、Tucker 第 \(i\) 模态秩 |
| \(\mathcal T,\mathcal G\) | 三阶表示 \(\mathcal T\in\mathbb R^{n\times d\times V}\)；核心张量 \(\mathcal G\in\mathbb R^{r_1\times r_2\times r_3}\) |
| \(U^{(1)},U^{(2)},U^{(3)}\) | 因子矩阵，维度分别为 \(n\times r_1\)、\(d\times r_2\)、\(V\times r_3\)；\(U^{(3)}\) 承载视图间依赖 |
| \(Z_v^{\mathrm{topo}},Z_v\) | 视图 \(v\) 的拓扑编码与对齐到公共维度后的表示，形状均为 \(n\times d\) |
| \(Z_v^{\mathrm{enhanced}},Z_v^{\mathrm{exchanged}}\) | 跨注意力增强与知识交换后的视图表示 |
| \(R_v,C,w_i^v\) | 视图角色概率 \(R_v\in\mathbb R^C\)；角色数 \(C\)；节点 \(i\) 对视图 \(v\) 的融合权重 |
| \(z_i^{\mathrm{fused}},Z_{\mathrm{fused}}\) | 节点 \(i\) 的融合表示与全体融合表示 \(n\times d\) |
| \(S_{\mathrm{feature}},S_{\mathrm{topology}},S_{\mathrm{cross\text{-}view}}\) | 三类 \(n\times n\) 相似度分量 |
| \(S_{\mathrm{consensus}}\) | 共识相似度，\(\alpha+\beta+\gamma=1\) 的加权和 |
| \(L,m,W,C_{\mathrm{land}}\) | 哈希函数数、标志节点数（\(m\ll n\)）；标志—标志矩阵 \(W\in\mathbb R^{m\times m}\)、节点—标志矩阵 \(C_{\mathrm{land}}\in\mathbb R^{n\times m}\) |
| \(\tau,\lambda\) | 对比损失温度、跨视图残差系数 |
| \(\lambda_1,\lambda_2,\lambda_3\) | 张量、协同、聚类三项损失的权重 |
| \(\mathcal L_{\mathrm{tensor}},\mathcal L_{\mathrm{collab}},\mathcal L_{\mathrm{cluster}},\mathcal L_{\mathrm{total}}\) | 张量对比、视图一致性、簇分配与总损失 |

#### 1.2 张量表示与原型对比

各视图表示先在公共空间对齐，再沿第三模态拼接：

$$
\mathcal T = [Z_1, Z_2, \ldots, Z_V].
\tag{1}
$$

这里 \(Z_v\in\mathbb R^{n\times d}\)，\(d\) 是**预定义公共隐维度**而非任一视图的原始维度；把 \(d_v\) 投影到 \(d\) 的是式 (3) 中的 \(W_k\in\mathbb R^{d_v\times d}\)。对 \(\mathcal T\) 做 Tucker 分解：

$$
\mathcal T \approx \mathcal G \times_1 U^{(1)} \times_2 U^{(2)} \times_3 U^{(3)}.
\tag{2}
$$

因子 \(U^{(1)}\) 对应节点、\(U^{(2)}\) 对应特征、\(U^{(3)}\) 对应视图；后者使视图重要性能从分解中被学出。视图内的多尺度拓扑编码为

$$
Z_v^{\mathrm{topo}} = \sigma\!\left(\sum_{k=0}^{K}\theta_k\,\hat A_v^{\,k} X_v W_k\right),
\tag{3}
$$

其中 \(\hat A_v\) 是归一化邻接，\(\theta_k\) 是可学习的邻域范围缩放参数，\(k=0\) 保留属性自身信息。原型对比损失把节点表示拉向其簇质心 \(p_v^{\mathrm{pos}}\)：

$$
\mathcal L_{\mathrm{tensor}} = -\frac{1}{nV}\sum_{i=1}^{n}\sum_{v=1}^{V}
\log\frac{\exp\big(\operatorname{sim}(z_i^v,p_v^{\mathrm{pos}})/\tau\big)}
{\sum_{u=1}^{V}\exp\big(\operatorname{sim}(z_i^v,p_u^{\mathrm{pos}})/\tau\big)}.
\tag{4}
$$

> **读法**：式 (3) 解决的是"视图能不能拼"——\(W_k\) 把不同 \(d_v\) 统一到 \(d\)；式 (2) 解决的是"拼完之后怎么读"——\(\mathcal G\) 保存三方交互，\(U^{(3)}\) 暴露视图间的线性依赖；式 (4) 再让表示朝簇结构对齐，使后续聚类有可分的空间。

#### 1.3 角色专门化、跨视图交换与自适应融合

视图级角色由全局摘要经 MLP 与 softmax 得到：

$$
R_v = \operatorname{softmax}\big(\operatorname{MLP}(\operatorname{GlobalPool}(Z_v))\big).
\tag{5}
$$

跨视图知识以残差形式注入：

$$
Z_v^{\mathrm{enhanced}} = Z_v + \lambda\,\operatorname{CrossAttention}\big(Z_v,\{Z_u\}_{u\neq v}\big),
\tag{6}
$$

$$
\begin{aligned}
A_{QK} &= \operatorname{softmax}\!\left(\frac{QW^Q(KW^K)^T}{\sqrt d}\right),\\
\operatorname{CrossAttention}(Q,K) &= A_{QK}\,KW^V.
\end{aligned}
\tag{7}
$$

此处 \(Q=Z_v\)，\(K=\operatorname{concat}(\{Z_u\}_{u\neq v})\)，\(\lambda\) 控制吸收程度。融合权重同时依赖节点表示与视图角色：

$$
w_i^v = \frac{\exp\big(f(z_i,r_v)\big)}{\sum_{u=1}^{V}\exp\big(f(z_i,r_u)\big)},
\tag{8}
$$

$$
z_i^{\mathrm{fused}} = \sum_{v=1}^{V} w_i^v \cdot z_i^v.
\tag{9}
$$

> **读法**：\(R_v\) 是视图级"专长"，\(w_i^v\) 是节点级"用哪个视图"。式 (7) 的注意力决定从其他视图取多少信息，式 (8) 的兼容函数 \(f\) 决定这份信息对该节点是否可信；两步共同替代固定权重平均。

#### 1.4 共识图、Nyström 近似与总目标

共识图把三类证据线性组合：

$$
S_{\mathrm{consensus}} = \alpha\,S_{\mathrm{feature}} + \beta\,S_{\mathrm{topology}} + \gamma\,S_{\mathrm{cross\text{-}view}}.
\tag{10}
$$

其中 \(S_{\mathrm{feature}}\) 由 LSH 近似余弦相似度并保留每节点前 \(k\) 个邻居；\(S_{\mathrm{topology}}=\frac{1}{V}\sum_v\operatorname{sparsify}(A_v,k)\) 对视图邻接做 top-\(k\) 稀疏后平均；\(S_{\mathrm{cross\text{-}view}}[i,j]\) 在两节点互为拓扑邻居的视图集合 \(\mathcal V_{ij}\) 上取平均属性相似度。对 PSD 共识矩阵采样 \(m\ll n\) 个标志节点，记标志—标志矩阵 \(W\) 与节点—标志矩阵 \(C_{\mathrm{land}}\)，Nyström 近似为

$$
\hat S = C_{\mathrm{land}} W^{+} C_{\mathrm{land}}^T,
\tag{11}
$$

其谱误差界为 \(\|S_{\mathrm{consensus}}-\hat S\|_2\le(1+n/m)\sigma_{m+1}\)；取 \(m=\Omega(r/\epsilon)\) 且谱衰减时得到相对误差 \(\le\epsilon\|S_{\mathrm{consensus}}\|_2\) [1]。最终标签来自近似谱嵌入上的 K-means：

$$
\mathrm{Labels} = \mathrm{K\text{-}means}(Z_{\mathrm{spectral}}, K).
\tag{12}
$$

总训练目标合并四项：

$$
\mathcal L_{\mathrm{total}} = \sum_{v=1}^{V}\mathcal L_v^{\mathrm{proto}} + \lambda_1\mathcal L_{\mathrm{tensor}} + \lambda_2\mathcal L_{\mathrm{collab}} + \lambda_3\mathcal L_{\mathrm{cluster}}.
\tag{13}
$$

\(\mathcal L_v^{\mathrm{proto}}\) 管簇内紧致，\(\mathcal L_{\mathrm{tensor}}\) 管判别性，\(\mathcal L_{\mathrm{collab}}\) 管视图一致性（以交换后表示间的 KL 散度实现），\(\mathcal L_{\mathrm{cluster}}\) 以轮廓系数直接约束分配 [1]。

### 2 求解步骤

#### 2.1 算法 1：基于张量的多视图表示学习

输入 \(\{\mathcal G_v\},K,\tau\)，输出 \(\mathcal T_{\mathrm{recon}}\) 与 \(\{Z_v^{\mathrm{enhanced}}\}\) [1]。

1. **视图编码（1–5 行）**：逐视图归一化 \(A_v\)，按式 (3) 聚合多尺度拓扑，再经 MLP 对齐到 \(d\) 得 \(Z_v\)。
2. **张量构造与分解（6–8 行）**：\(\mathcal T=\operatorname{stack}([Z_1,\ldots,Z_V])\in\mathbb R^{n\times d\times V}\)；做 Tucker 分解得 \(\mathcal G,U^{(1)},U^{(2)},U^{(3)}\)，并重构 \(\mathcal T_{\mathrm{recon}}\)。
3. **对比学习（9–17 行）**：逐节点—视图对计算正原型 \(p_v^{\mathrm{pos}}=\frac{1}{|C_i|}\sum_{j\in C_i}z_j^v\)、相似度 \(s_{i,v}^{+}=\operatorname{sim}(z_i^v,p_v^{\mathrm{pos}})/\tau\)，按式 (4) 累加并除以 \(nV\)。
4. **表示提取（18–19 行）**：\(\{Z_v^{\mathrm{enhanced}}\}=\operatorname{unstack}(\mathcal T_{\mathrm{recon}})\)，交给算法 2。

#### 2.2 算法 2：带角色专门化的协同融合

输入 \(\{Z_v^{\mathrm{enhanced}}\}\) 与 \(C\)，输出 \(Z_{\mathrm{fused}}\) 与 \(\{R_v\}\) [1]。

1. **角色专门化（1–4 行）**：\(g_v=\operatorname{GlobalMeanPool}(Z_v^{\mathrm{enhanced}})\)，\(R_v=\operatorname{softmax}(\operatorname{MLP}(g_v))\)。
2. **知识交换（5–9 行）**：\(Z_{\mathrm{other}}=\operatorname{concat}(\{Z_u^{\mathrm{enhanced}}\}_{u\neq v})\)，多头注意力得 \(\operatorname{attn}_v\)，残差增强 \(Z_v^{\mathrm{exchanged}}=Z_v^{\mathrm{enhanced}}+\lambda\operatorname{attn}_v\)。
3. **自适应融合（10–17 行）**：\(c_{iv}=f_{\mathrm{compat}}(z_i,r_v)\)，按式 (8) 归一得 \(w_i^v\)，按式 (9) 求和得 \(z_i^{\mathrm{fused}}\)。
4. **一致性正则（18–19 行）**：\(\mathcal L_{\mathrm{collab}}=\frac{1}{V(V-1)}\sum_{u\neq v}\operatorname{KL}(Z_u^{\mathrm{exchanged}}\|Z_v^{\mathrm{exchanged}})\)。

#### 2.3 算法 3：高效共识图学习与聚类

输入 \(Z_{\mathrm{fused}},\{\mathcal G_v\},m\)，输出标签与共识图 [1]。

1. **LSH（1–7 行）**：初始化 \(L\) 个哈希函数，\(b_{il}=h_l(z_i^{\mathrm{fused}})\)，由桶共现近似得 \(S_{\mathrm{feature}}\)。
2. **共识图（8–11 行）**：算 \(S_{\mathrm{topology}}\)、\(S_{\mathrm{cross\text{-}view}}\)，按式 (10) 合成 \(S_{\mathrm{consensus}}\)。
3. **Nyström（12–15 行）**：\(\mathcal L=\operatorname{UniformSample}(n,m)\)，\(W=S_{\mathrm{consensus}}[\mathcal L,\mathcal L]\)，\(C_{\mathrm{land}}=S_{\mathrm{consensus}}[:,\mathcal L]\)，求 \(U_{\mathrm{approx}}\)。
4. **聚类（16–18 行）**：\(\mathrm{Labels}=\mathrm{K\text{-}means}(U_{\mathrm{approx}},K)\)，\(\mathcal L_{\mathrm{cluster}}=\operatorname{SilhouetteLoss}(U_{\mathrm{approx}},\mathrm{Labels})\)。

#### 2.4 算法 4：完整训练与停止

Xavier 初始化；每个 epoch 依次调用算法 1→2→3，按式 (13) 算总损失，用 Adam 加余弦退火做 \(\theta\leftarrow\theta-\eta\nabla_\theta\mathcal L_{\mathrm{total}}\)；每 10 个 epoch 依四项损失做一次 \(\lambda_1,\lambda_2,\lambda_3\) 自适应调整；当 \(\|\mathcal L_{\mathrm{total}}^{t}-\mathcal L_{\mathrm{total}}^{t-1}\|<\epsilon\) 时早停并返回标签 [1]。§4.7.1 把该过程解释为块坐标下降加整模型梯度更新，使总损失在完整轮次中非递增，并在所有数据集上经验性收敛（图 2）。

#### 2.5 复杂度、近似保证与参数

§4.6 的引理假设 \(|\mathcal E|=O(n)\) 且 \(r_i,L,m\ll n\)，给出

$$
O(nr_1r_2r_3 + VKnd + Lnd + m^3 + nm^2),\qquad
O\big(n\max(d,V) + r_1r_2r_3 + Ln + nm\big),
$$

分别为时间与空间复杂度；固定参数时对 \(n\) 线性。LSH 取 \(L=\Omega(\epsilon^{-2}\log(1/\delta))\) 时任意节点对近似误差 \(\le\epsilon\) 的概率至少 \(1-\delta\)；Nyström 误差界如上文式 (11)。实际选择为 \(L=32\)（\(\epsilon\approx0.05\)）、\(m=512\)、\(r_1=64,r_2=32,r_3=8\)（保留超过 95% 张量能量）[1]。§4.7.2 的收敛条件写作 \(0<\eta<1/L\)，其中 \(L\) 指 Lipschitz 常数；这与复杂度式中的哈希函数数 \(L\) 同号异义，原文未区分，此处如实保留（见第五节一致性说明）[1]。

## 五、实验与结果分析

### 1 设置：数据集、对比方法与指标

实验覆盖七个数据集：ACM、DBLP、Cora-MV 为学术网络；IMDB、Reddit-MV 为社交网络；Amazon Photo 与 Amazon Computer 为电子商务图。节点数从 Cora-MV 的 2,708 到 Reddit-MV 的 50,000；视图数为 1–3，DBLP 三视图、Amazon 两集各单视图。所有数据集经特征归一化、图稀疏化和邻接归一化预处理。表 2 给出完整统计（含每视图边数与簇数）。

[![表 2 · 七个基准数据集的统计信息](images/note/original-table-2.png)](images/note/original-table-2.png)

*表 2 · 七个基准数据集的统计信息（原文表 2）。*

对比方法共 14 个：单视图基线 DeepWalk、node2vec（各视图取最好结果），以及 MNE、AMGGCN、MAGCN、O2MAC、CMGEC、MAGAF、CMV-HyperGCN、MGCC、MAGC、CausalMVC、TMSL；指标为 ACC、NMI、F1-score、ARI [1]。

### 2 主结果与排名

表 3 报告 ACC（%）。TCC-MVGC 的值为 ACM 93.1、DBLP 93.7、IMDB 77.9、Amazon Photo 48.1、Amazon Computer 86.1、Cora-MV 73.6、Reddit-MV 65.2；其中 ACM、DBLP、Cora-MV 为该表最高值，Reddit-MV 65.2 也是表中唯一有数值的深度多视图方法（其余深度多视图方法在该列均为 N/A）。同一表内，Amazon Computer 上对比方法 CausalMVC 为 87.0，高于本方法的 86.1；IMDB 上 MGCC 为 79.1，高于本方法的 77.9；Amazon Photo 上 CausalMVC 为 49.2、MGCC 为 48.6，高于本方法的 48.1。§5.2 按成功完成的实验计算平均排名：TCC-MVGC 为 1.9，对比方法中 CausalMVC 为 3.4、MGCC 为 5.0 [1]。

[![表 3 · 多视图图数据集上的聚类准确率 ACC（%）与平均排名](images/note/original-table-3.png)](images/note/original-table-3.png)

*表 3 · 多视图图数据集上的聚类准确率（ACC，%）及平均排名（原文表 3，含"最优加粗、次优下划线、N/A 定义"注释）。*

摘要与 §1.2 另称平均排名 1.3、次优方法 MGCC 排名 2.8，与表 3 及 §5.2 的 1.9/3.4 不符；本笔记两处均按原文照录，并登记于下文一致性说明 [1]。

### 3 消融实验

表 4 对四个数据集报告 ACC/NMI/ARI（%）。完整模型在 ACM 为 93.1/88.5/90.2。去掉张量模块后为 87.2/81.1/82.5；去掉融合为 90.9/85.2/87.1；去掉自适应融合为 90.2/84.8/86.5；去掉角色专门化为 91.8/86.7/88.3；去掉 LSH 与 Nyström 为 92.8/88.0/89.7。§5.3 汇总为平均 ACC 下降：张量 5.7 个百分点、融合 3.0、自适应融合 2.8、角色专门化 1.6、LSH 与 Nyström 0.6；即高阶建模与结构化融合是主要收益来源，而两项近似在降低复杂度的同时几乎不损失精度 [1]。

[![表 4 · 所选数据集上的消融结果（ACC/NMI/ARI，%）](images/note/original-table-4.png)](images/note/original-table-4.png)

*表 4 · 所选数据集上的消融结果，数值为 ACC/NMI/ARI（%）（原文表 4）。*

### 4 收敛与运行效率

图 2 显示七个数据集上的收敛行为：学术网络 ACM、DBLP、Cora-MV 在 30–80 次迭代收敛；Reddit-MV 需 80–140 次；Amazon Computer 与 Amazon Photo 为 40–120 次且噪声更高；IMDB 为 40–100 次，阴影区域标出典型窗口 50–100 次 [1]。

[![图 2 · 七个基准数据集上的收敛行为](images/fig2.png)](images/fig2.png)

*图 2 · TCC-MVGC 在七个基准数据集上的收敛行为。*

表 5 给出最大两集的耗时：TCC-MVGC 在 Amazon Computer 用 285 秒、Reddit-MV 用 892 秒；MGCC 为 1025/N/A，MAGCN 为 1541/N/A，O2MAC 为 1237/N/A，CMGEC 为 1028/N/A；单视图 DeepWalk 为 845/2856、node2vec 为 932/3124（各视图最佳结果）。§5.4.2 据此报告相对深度多视图基线 3–5 倍加速，并说明本方法是唯一扩展到百万节点 Reddit-MV 的深度多视图方法；表中 N/A 表示受内存/计算约束未能完成 [1]。

[![表 5 · 最大数据集上的计算效率比较](images/note/original-table-5.png)](images/note/original-table-5.png)

*表 5 · 最大数据集（Amazon Computer 与 Reddit-MV）上的计算效率比较（原文表 5，含脚注）。*

### 5 视图权重与参数敏感性

表 6 列出学到的视图权重：ACM 为 0.52（Co-paper）与 0.48（Co-subject）；DBLP 为 0.48（Co-author）与 0.35（Co-conference）；IMDB 为 0.52（Co-actor）与 0.48（Co-director）；Amazon Photo 为 0.58（Co-purchase）与 0.42（Attributes）。§5.5 据此说明 IMDB 两个视图贡献近乎相当，DBLP 合著视图判别力更高 [1]。

[![表 6 · 学到的视图重要性权重](images/note/original-table-6.png)](images/note/original-table-6.png)

*表 6 · 学到的视图重要性权重（原文表 6）。*

图 3 报告参数敏感性：秩 \(r_1=64,r_2=32,r_3=8\) 取得最佳性能，\(L=32\) 与 \(m=512\) 在近似质量和成本间提供折中；§5.5 同时指出极端参数选择会导致性能下降 [1]。

[![图 3 · 参数敏感性分析](images/fig3.png)](images/fig3.png)

*图 3 · 参数敏感性分析。*

### 6 可视化分析

图 4（ACM）与图 5（DBLP）用 t-SNE 展示节点嵌入：作者描述基线 (a) MAGCN 边界模糊且簇重叠明显，(b) CMGEC 出现碎片化簇，(c) VGMGC 内聚性改善但仍有残留重叠，(d) TCC-MVGC 形成边界清晰的分离簇；对应的 ACM ACC 为 93.1%、DBLP 为 93.7% [1]。需注意 VGMGC 出现在可视化子图说明中，但不在 §5.2 列出的 14 个对比方法内。

[![图 4 · ACM 数据集上的 t-SNE 可视化](images/fig4.png)](images/fig4.png)

*图 4 · ACM 数据集上的节点嵌入 t-SNE 可视化（a–d 四个子图）。*

[![图 5 · DBLP 数据集上的 t-SNE 可视化](images/fig5.png)](images/fig5.png)

*图 5 · DBLP 数据集上的节点嵌入 t-SNE 可视化（a–d 四个子图）。*

### 7 原文数据一致性说明

以下四处为原文自相矛盾之处，笔记不擅自改动数据，逐项登记：

1. **平均排名。** 摘要与 §1.2 写"最佳平均排名 1.3，次优方法 MGCC 2.8"；表 3 与 §5.2 为 TCC-MVGC 1.9、次优 CausalMVC 3.4（MGCC 为 5.0）[1]。
2. **DBLP 第三视图权重。** §5.5 文字称会议共现视图与研究词视图权重分别为 0.35 和 0.17；表 6 只有"视图 1/视图 2"两列，DBLP 仅列出 Co-author 0.48 与 Co-conference 0.35，无 0.17 对应列 [1]。
3. **重复文献。** 参考文献 [11] 与 [12] 逐字重复，均为 P. Drineas、M. W. Mahoney 关于 Nyström 近似 Gram 矩阵的 JMLR 6 (2005) 2153–2175 一文；正文分别用于 Nyström 近似与误差界引用 [1]。
4. **符号 \(L\) 双义。** §4.6 复杂度 \(O(Lnd)\) 中 \(L\) 为哈希函数个数；§4.7.2 收敛条件 \(0<\eta<1/L\) 中 \(L\) 为损失梯度的 Lipschitz 常数 [1]。

## 六、总结

1. **方法链条与数据形态对应。** 多视图图同时给出拓扑与属性，TCC-MVGC 的回应是先把视图对齐成三阶张量、用 Tucker 核心张量保存多方交互，再用角色与节点级权重决定融合方式，最后把三类相似度压成一份共识图并近似谱分解 [1]。每一步都能在式 (1)–(13) 中找到对应变量。
2. **收益主要来自高阶建模与结构化融合。** 表 4 中去掉张量模块平均 ACC 下降 5.7 个百分点、去掉融合下降 3.0、去掉自适应融合下降 2.8，均大于去掉 LSH/Nyström 的 0.6；表 3 中 ACM 93.1、DBLP 93.7、Cora-MV 73.6 为表内最高，但 Amazon Computer 86.1 低于 CausalMVC 的 87.0，说明优势依数据集与指标而异 [1]。
3. **可扩展性由近似与固定参数条件支撑。** 近线性时间界依赖 \(|\mathcal E|=O(n)\) 且 \(r_i,L,m\ll n\)；表 5 的 285 秒与 892 秒是在该条件下的作者报告值，不能脱离参数设定单独引用 [1]。
4. **结论需与原文疑点一并阅读。** 平均排名存在 1.3/1.9 两组数字、DBLP 权重存在文字与表格不一致、文献 [11]/[12] 重复、符号 \(L\) 双义；本笔记保留原文表述并标注位置，供后续查证 [1]。作者同时声明假设视图互补、对严重或系统性噪声敏感，且在更同质数据集（如 IMDB）上增益较窄 [1]。

## 来源

- Ning Pang, Shuai Yu. 2026. *TCC-MVGC: Tensor-based Consensus Clustering for multi-view graph data*. Knowledge-Based Systems 352 (2026) 116923. DOI: [10.1016/j.knosys.2026.116923](https://doi.org/10.1016/j.knosys.2026.116923).
