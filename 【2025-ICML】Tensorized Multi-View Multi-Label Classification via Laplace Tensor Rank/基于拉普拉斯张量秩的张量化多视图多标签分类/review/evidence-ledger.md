# 证据账本（Evidence Ledger）

论文：基于拉普拉斯张量秩的张量化多视图多标签分类（Tensorized Multi-View Multi-Label Classification via Laplace Tensor Rank，ICML 2025，PMLR 267）。
源 PDF：`【2025-ICML】Tensorized Multi-View Multi-Label Classification via Laplace Tensor Rank.pdf`（共 15 页）。页码为 PDF 物理页；源文本抽取见 `_work/raw.txt`。

## 公式与模型对象

| 源位置 | 对象 | 事实主张 | 用于笔记位置 |
| --- | --- | --- | --- |
| p.2 式(1) | 传统 MVML 标签映射 | $\min_{\mathbf W^v}\sum_v\|Y-X^v\mathbf W^v\|_F^2+\sum_v\mathcal R(\mathbf W^v)$；逐视图独立映射，无法捕获跨视图高阶一致性 | 四、4.2 |
| p.3 式(2) | TMvML 目标 | $\sum_v\|S(Y-Z^vW^v)\|_F^2+\alpha\|E\|_{2,1}+\beta\|W\|_{\mathrm{LTR}}$，约束 $X^v=Z^v(A^v)^\top+E^v,\ A^v(A^v)^\top=I$ | 四、4.2 |
| p.3 张量构造 | $\mathcal W\in\mathbb R^{k\times q\times V}$ 重排为 $q\times V\times k$ | 以 $q\times V$ 为正面切片使每一行为标签维、每一列为视图维，从而沿标签/视图方向分别施加低秩与稀疏约束 | 四、4.1/4.2 |
| p.4 式(3)、定义 1 | 拉普拉斯张量秩 LTR | $\|\mathcal W\|_{\mathrm{LTR}}=\frac1{n_3}\sum_k\|W^k_f\|_{\mathrm{LTR}}=\frac1{n_3\delta}\sum_k\sum_i(1-\exp(-e^\delta S^k_f(i,i)/\delta))$；$f(x)=1-\exp(-e^\delta x/\delta)$ | 四、4.3 |
| p.4 定义 1 性质 | $f_{\mathrm{LTR}}$ 极限行为 | $f(0)=0$；$x\to\infty$ 趋于 1；$x\to0$ 时 $f(x)\approx e^{\delta^2}x/(\delta+x)\gg\log(1+x^p)\gg x$，比 TNN/LTS$_p$N/ETR 更接近真实秩 | 四、4.3、5.4 |
| p.4 定理 3.1 | LTR 近端算子 | 闭式解 $G^*=\mathcal U*\mathrm{ifft}(\mathrm{Prox}_{f,\gamma}(S_f),[],3)*\mathcal V^\top$，$\mathrm{Prox}$ 可由 DC 规划求解 | 四、4.3/4.4 |
| p.5 式(4)(5) | 增广拉格朗日目标与 $W=G$ | 引入辅助变量 $G$ 分离 LTR 项，ADMM 交替更新五个子问题 | 四、4.4 |
| p.5 式(6)–(8) | $Z^v$ 子问题 | 按已标注/未标注样本分为 $Z^v_l$、$Z^v_u$ 闭式更新 | 四、4.4 |
| p.5 式(9)(10) | $E^v$ 子问题 | $\ell_{2,1}$ 行范数软阈值，$\hat E$ 由 $X^v-Z^vA^v+B^v/\mu$ 水平拼接 | 四、4.4 |
| p.5 式(11)–(18) | $G$ 子问题 | 由定理 3.1 的 t-SVD 近端算子求解 | 四、4.4 |
| p.6 式(19) | $W^v$ 子问题 | $(2(Z^v)^\top S^\top S Z^v+\rho I)^{-1}(-C^v+2(Z^v)^\top S^\top S Y+\rho G^v)$ | 四、4.4 |
| p.6 式(20) | $A^v$ 子问题 | 正交 Procrustes 解 $A^{v*}=U^v(V^v)^\top$，$M^v=(Z^v)^\top(\mu X^v+B^v-\mu E^v)$ 的 SVD | 四、4.4 |
| p.6 式(21) | 乘子与参数更新、停止准则 | $B^v\leftarrow B^v+\mu(X^v-Z^vA^v-E^v)$，$C\leftarrow C+\rho(W-G)$，$\mu,\rho$ 乘以 $>1$ 因子；$|L_i-L_{i-1}|\le\varepsilon$ | 四、4.4 |

## 表格与图片

| 源位置 | 对象 | 事实主张 | 使用方式 |
| --- | --- | --- | --- |
| p.6 表 1 | 六个多标签数据集统计 | Emotions/Yeast/Corel5k/Plant/Espgame/Human；样本数 $n$、视图数 $v$、标签数 $q$、各视图特征维 | 原表裁图 `notes-images/table1.png` 嵌入 5.1 |
| p.7 表 2 | 六数据集 × 多方法 × 五指标 | TMvML 在多数数据集/指标上最优；Emotions AP 0.811±0.020、Yeast AP 0.771±0.008、Corel5k AP 0.440±0.008、Plant AP 0.608±0.007、Espgame AP 0.306±0.001、Human AP 0.631±0.010 | 原表裁图 `notes-images/table2.png` 嵌入 5.2；文字解读 5.2 |
| p.7 表 3 | Friedman 统计量 $\tau_F$ | AP 8.696、HL 4.805、OE 7.714、RL 13.129、COV 7.600；临界值 2.421（Methods=7, Datasets=6, α=0.05） | 原表裁图 `notes-images/table3.png` 嵌入 5.3 |
| p.7–8 图 4 | Bonferroni-Dunn CD 图 | CD=3.213，TMvML 在全部指标上稳定排名第一 | 5.3 文字（未嵌原图） |
| p.8 图 5 | 参数 $\delta$ 敏感性 | $\delta\in\{10^{-4},\ldots,1\}$；TMvML 在较宽范围内稳定且优于 ETR/TNN | 5.4 文字 |
| p.8 图 6 | 参数 $\alpha,\beta$ 敏感性 | 在 Yeast、Corel5k 上测试；$\delta$ 对分类性能影响较小 | 5.4 文字 |
| p.8 图 7 | 收敛曲线 | Emotions、Corel5k 上目标值在若干迭代内下降并趋稳 | 5.4 文字 |

## 数据集与设置（p.6–7）
- 数据集：Emotions、Yeast、Corel5k、Plant、Espgame、Human（多视图多标签基准）。
- 对比方法：LrMMC、SIMM、FIMAN、ICM2L、ML-BVAE、IMvMLC，及作者变体 TMvML-ETR/TMvML-TNN。
- 指标：Average Precision (AP)↑、Hamming Loss (HL)↓、OneError (OE)↓、RankingLoss (RL)↓、Coverage (COV)↓。
- 划分：每数据集 70% 训练 / 10% 验证 / 20% 测试；每种算法独立 5 次取均值±标准差。

## 核验说明
- 源 PDF 表格为文本层可抽取，表格原图由 `crop_pdf_assets.py` 按 bbox 从源 PDF 裁出：`notes-images/table1.png`(p6)、`table2.png`(p7)、`table3.png`(p7)；裁切坐标与源哈希记录于 `notes-images/assets.json`。
- 中文译题、front matter title、正文 h1 三处一致；笔记仅含论文方法、可追溯推导与作者报告的实验，未写入复现计划或个人判断。
- LTR 定义中的指数为 $e^{\delta}$（$e$ 的 $\delta$ 次方），与中文译文工程一致；笔记已按此修正（曾误写为 $e\delta$，已更正）。
