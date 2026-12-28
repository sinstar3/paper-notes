# 证据账本（Evidence Ledger）

论文：面向多视图聚类的增强型张量嵌入锚点学习（Enhanced Tensor Based Embedding Anchor Learning for Multi-View Clustering，ETEAL；Information Sciences 690 (2025) 121532，DOI 10.1016/j.ins.2024.121532）。

源 PDF：`【2025-Information Sciences√】Enhanced Tensor Based Embedding Anchor Learning for Multi-View Clustering.pdf`（共 17 页）。页码为 PDF 物理页（1-based）；源文本抽取见译文子文件夹 `raw.txt`。已核实中文标题：面向多视图聚类的增强型张量嵌入锚点学习。

## 出处核实（S0）
- Scholarly/Crossref + OpenAlex 查询：Yang, B., Song, P., Cheng, Y., Zhou, S., Liu, Z. (2025-02). Enhanced tensor based embedding anchor learning for multi-view clustering. *Information Sciences*, 690, 121532. DOI 10.1016/j.ins.2024.121532。交叉核对标题、作者顺序、摘要方法（embedding anchor + tensor low-rank）一致；引用 19。 Semantic Scholar(429)/Europe PMC(504) 本次查询失败，未据此作否定判断。
- 版本：仅此期刊版本；无匿名手稿标记。

## 公式与模型对象

| 源位置 | 对象 | 事实主张 | 用于笔记位置 |
| --- | --- | --- | --- |
| p.4 式(1) | MVSC 通用框架 | $\min\sum_m\|X_m-X_mC_m\|_F^2+\Omega(C,C_m)$，s.t. diag(C_m)=0, C_m^T1=1, C_m≥0 | 三/四、1 |
| p.4 式(2) | 基于锚点的 MVSC | $\min_{A_m,Z_m}\sum_m\|X_m-A_mZ_m^T\|_F^2+\Omega(Z_m)$，锚图 $Z_m\in\mathbb R^{n\times r}$ 取代 $C_m\in\mathbb R^{n\times n}$ | 三 |
| p.6 表1 | 符号表 | X_m(d_m×n)、B_m(d_m×d_h)、H_m(d_h×n)、W_m(d_h×r)、R_m(r×n)、R 三阶张量(r×n×M) | 四、1.1 |
| p.6 定义1 式(3) | t-SVD | H=U∗S∗V^T，U,V 正交张量，S 为 f-对角张量 | 四、1.1 |
| p.6 定义2 式(4) | 多秩 | rank_m(H)=[rank(Ĥ_1);…;rank(Ĥ_{m3})] | 四、1.1 |
| p.6 定义3 式(5) | 张量核范数 | ‖H‖_⊛=(1/m3)∑_v∑_p δ_p(Ĥ_v)，即各视图核范数简单相加 | 三、四、1.2 |
| p.6 式(6) | 潜在嵌入空间学习 | $\min_{B_m,H_m}\sum_m\|X_m-B_mH_m\|_F^2$，s.t. B_m^T B_m=I_{d_h} | 四、1.2 |
| p.7 式(7) | 嵌入锚图学习 | $\min\lambda\sum_m\|H_m-W_mR_m\|_F^2$，s.t. W_m^T W_m=I_r | 四、1.2 |
| p.7 式(8) | 张量低秩锚图模型 | 重构项+λ重构项+α‖R‖_⊛，s.t. B_m^T B_m=I, W_m^T W_m=I, R_m≥0, R_m^T1=1, R={R_m} | 四、1.2 |
| p.7 式(9) | 增强张量核范数 | ‖R‖_{γ,⊛}=∑_p∑_v ψ_γ(δ_p(R̂_v)) | 四、1.2 |
| p.7 式(10) | Laplace 函数 | ψ_γ(x)=1−exp(−x/γ)，γ∈R^+；ψ_γ(x)=x 时退化为张量核范数 | 三、四、1.2 |
| p.7 式(11) | ETEAL 最终目标 | $\sum_m\|X_m-B_mH_m\|_F^2+\lambda\sum_m\|H_m-W_mR_m\|_F^2+\alpha\|R\|_{γ,⊛}$（同式(8)约束） | 四、1.3 |
| p.7 式(12)(13) | 完整图恢复 | S_m=R_m^T Σ^{-1}R_m，Σ=diag(R_m1)；S_m=R̂_m^T R̂_m，R̂_m=Σ^{-1/2}R_m | 四、1.4 |
| p.8 式(14) | 锚图拼接 | R̄=[R̂_1;…;R̂_M]∈R^{Mr×n} | 四、1.4 |
| p.8 命题1 式(15) | 命题与证明 | R̄^T R̄=PΛ²P^T，R̄ 的右奇异向量等于融合图 S̄ 的特征向量 | 四、1.4 |
| p.8 式(16)(17) | 变量分裂与增广拉格朗日 | 引入 Φ=R；Γ^T(Y,Z)=⟨Y,Z⟩+μ/2‖Z‖_F² | 四、2 |
| p.8 式(18)(19) | 更新 B_m | Frobenius→迹形式 max Tr(B_m^T C_m)，C_m=X_m H_m^T；解 U_C V_C^T | 四、2 |
| p.9 式(20)–(22) | 更新 H_m | 闭式 H_m=(2B_m^T B_m+2λI)^{-1}(2B_m^T X_m+2λW_m R_m) | 四、2 |
| p.9 式(23)(24) | 更新 W_m | 迹形式 max Tr(W_m^T P_m)，P_m=λH_m R_m^T；解 U_P V_P^T | 四、2 |
| p.9 式(25)–(28) | 更新 R_m | 近端投影 → E[:,j]=max(Z[:,j]+η_j1,0)，η_j=(1+Z^T1)/n，Z=2λW_m^T H_m+μQ_m−Y | 四、2 |
| p.9 式(29)(30) | 更新 Φ | 频域 n 个独立子问题；非凸 → 线性化 | 四、2 |
| p.10 式(31)(32) | 线性化不等式 | ψ_γ(δ_p)≤ψ_γ(δ_p^t)+∇ψ_γ(δ_p^t)(δ_p−δ_p^t)，由梯度反单调性+奇异值降序 | 四、2 |
| p.10 式(33) | 加权奇异值阈值 | Φ_v^{t+1}=U ħ_{α∇ψ/μ^t}(Σ) V^T；ħ=diag(max(0,Σ_pp−α∇ψ(δ_p^t)/μ^t)) | 四、2 |
| p.10 式(34)(35) | 更新 Y 与 μ | Y^{t+1}=Y^t+μ(R^{t+1}−Φ^{t+1})；μ^{t+1}=min(δμ^t,μ_max) | 四、2 |
| p.10 算法1 | ETEAL 流程 | 输入 X_m,λ,α,γ,d_h,r,k；初始化 μ_max=1e−3,δ=1.3；交替更新 B,H,W,R,Φ,Y,μ 至收敛；构造 R̄ 送 k-means | 四、2 |
| p.11 复杂度 | 时间复杂度 | 总复杂度 O((Mnr²log(Mn)+M²rn+d_h³+nd_hd_m+d_md_h²+nrd_h+d_hr²)t)，近似线性于样本规模 | 四、3 |

## 表格与图片（原 PDF 裁图）

| 源位置 | 对象 | 事实主张 | 使用方式 |
| --- | --- | --- | --- |
| p.10 表2 | 基准数据集统计 | ORL 400/3/40、BBC4view 685/4/5、UCI 2000/3/10、Notting-Hill 4660/3/5、MNIST-10k 10000/3/10、YTF10 38654/4/10、YTF20 63896/4/20、YTF50 126054/4/50（#样本/#视图/#聚类） | 原表裁图 `notes-images/table2.png` 嵌入 5.1 |
| p.11 表3 | 四数据集聚类性能 | 11 方法×4 指标（ACC/NMI/PUR/F-score）；ETEAL 在 ORL 0.8750/0.9328/0.9025/0.8244、BBC4view 0.8657/0.7067/0.8657/0.7999；UCI 上 FESRL(0.9235 ACC) 优于 ETEAL(0.8790)；Notting-Hill ETEAL 0.9148/0.8295/0.9148/0.8853（相对 UDBGL 0.9075/0.8583/0.9075/0.8818 非全面占优） | 原表裁图 `notes-images/table3.png` 嵌入 5.2；文字解读 5.2 |
| p.12 表4 | 四数据集聚类性能 | MNIST-10k ETEAL 0.8075/0.7002/0.8075/0.6857（ORTH-NTF ACC 0.7446 次优）；YTF10 ETEAL 0.8340/0.8242/0.8387/0.7747（OMSC NMI 0.8275 高于 ETEAL 0.8242）；YTF20 ETEAL 0.7528/0.7969/0.7824/0.6500；YTF50 ETEAL 0.7291/0.8684/0.7823/0.6438（OMSC NMI 0.8527、FPMVS-CAG NMI 0.8364 低于 ETEAL） | 原表裁图 `notes-images/table4.png` 嵌入 5.2；文字解读 5.2 |
| p.5 图1 | 方法示意 | 原始多视图数据→各视图潜在嵌入 H_m→嵌入锚图 R_m→增强张量低秩正则→融合一致图 | 四、1 文字说明（未嵌原图） |
| p.12 图2 | 消融 | ETEAL 在全部数据集 ACC/NMI 优于 ETEAL_1/ETEAL_2；变体定义：ETEAL_1 令式(11)第一部分为零（原始空间锚点学习），ETEAL_2 令 α=0（无增强张量低秩） | 5.3 文字 |
| p.13 图3/4 | α、λ 敏感性 | ACC/NMI 表面；UCI 参数范围 [10,10⁵]，BBC4view [10⁻²,10²]，YTF10 [10⁻⁵,10³] | 5.4 文字 |
| p.13 图5 | d_h 敏感性 | ORL/BBC4view/Notting-Hill/MNIST-10k 上 d_h∈[60,200]；维度越大未必越好，过大引入残余噪声 | 5.4 文字 |
| p.14 图6 | r 敏感性 | ORL/BBC4view/Notting-Hill/MNIST-10k 上 r∈[1k,5k]；r=1k 时性能较理想，指标不随 r 线性增长 | 5.4 文字 |
| p.14 图7 | 收敛曲线 | 八数据集上目标函数在 30 次迭代内快速下降并趋稳 | 5.4 文字 |
| p.15 图8/9 | t-SNE 可视化 | BBC4view、UCI 各视图与最终聚类结果可视化，聚类效果令人满意 | 5.4 文字 |

## 数据集与设置（p.10–12）
- 数据集：ORL、BBC4view、UCI、Notting-Hill、MNIST-10k、YTF10、YTF20、YTF50（八个基准，文本/人脸/手写数字/视频）。
- 对比方法（原文称七种，实际列出方法含）：K-means、LMVSC、FPMVS-CAG、SMVSC、OMSC、FESRL、FDAGF、UDBGL、OMVCDR、ORTH-NTF；均为约 O(n) 复杂度。
- 指标：Purity (PUR)、NMI、ACC、F-score，越接近 1 越好；每方法在预设阈值范围调参，记录均值±标准差；最优粗体、次优下划线。
- 注意：2.2 节（p.10）称"以下八种流行的竞争方法"后列出 10 个条目，表格实际含 10 个基线；笔记按表内实际方法计数并标注此不一致。

## 版本差异与待核实
- 定义3 式(5) 文字称"δ_p(Ĥ_v) 表示 Ĥ_v 的第 v 个奇异值"，但下标 p 才是奇异值序号、v 是视图序号；按公式语义记为第 p 个奇异值，记为原文笔误并保留。
- 式(27) 前一句误写"式(c24) 可重写"，按上下文应为式(25)；笔记按式(25)→(26)→(27) 的推导链表述。
- 表3 BBC4view 的 OMVCDR NMI 原 PDF 为 0.3386，译文按 raw.txt 校正为 0.3382（记入译文审阅记录）；笔记采用校正值并保留说明。
- 上述均非臆造，依据源 PDF/raw.txt 与译文核实。
