# 证据账本（S0）

论文：Breaking the Periodicity Assumption: Robust Tensorial Multi-View Clustering via Graph-Spectral Low-Rank Learning（arXiv:2607.25295；PDF 带 KDD'27 camera-ready 排版，DOI 10.1145/3862868.3871234）。所有数值/公式均对照 `_work/raw.txt` 逐条核验；行号指该文件。

## 一、方程与理论

| 计划段落 | 问题 | 原始方程/表/页 | 事实 | 差异/备注 |
| --- | --- | --- | --- | --- |
| 四.1 模型-张量运算 | TMC 用什么变换与低秩定义 | 式(1)-(6)，raw 163-229 | 面乘、模-3 积、变换、T-积、GT-SVD（定义2.1）、广义张量秩（定义2.2，[28]）；FFT 域 GTR 记为 $\|\mathcal X\|_{\mathrm{fft\text{-}GTR}}$ | 式(6) GTR 定义为各频谱切片对角元的秩和平均 |
| 四.1 模型-TMC 框架 | 核心约束与近端子问题 | 式(7)-(8)，raw 170-199 | $\min \|\mathcal Z\|_{\mathrm{fft\text{-}GTR}}^{\psi}+\alpha R_1+\beta R_2$；ADMM 近端子问题 $\min_{\mathcal Z}\lambda\|\mathcal Z\|_{\mathrm{fft\text{-}GTR}}^{\psi}+\tfrac12\|\mathcal Z-\mathcal Y\|_F^2$；SVT 求解（算法1） | 算法1 输入 $\mathcal Y$、$\lambda$、$\psi$，FFT→逐切片 SVD→逆 FFT |
| 四.1 模型-定理3.1 | FFT 为何对置换敏感 | 式(9)-(10)，raw 324-350 | 非等变性 $T_{\mathrm{fft}}(\mathcal X',F,3)\ne T_{\mathrm{fft}}(\mathcal X,F,3)$ 且 $\ne T_{\mathrm{fft}}(\mathcal X,F,3)\times_3P$；非直流能量向量 $\boldsymbol e(\mathcal X\times_3P)\ne\boldsymbol e(\mathcal X)$ | 证明在在线附录[20] A 节 |
| 四.1 模型-CTV 与命题3.2 | 小 CTV 为何有利 | 式(11)-(12)，raw 301-349 | $\mathrm{CTV}(\mathcal X)=\sum_{t=1}^{n-1}\|\mathcal X_{(t+1)}-\mathcal X_{(t)}\|_F+\|\mathcal X_{(1)}-\mathcal X_{(n)}\|_F$；$\|\bar{\mathcal X}^{(k)}\|_F\le \mathrm{CTV}(\mathcal X)/(2|\sin(\pi(k-1)/n)|),\ k=2..n$ | 命题3.2 证明在在线附录[20] B 节 |
| 四.1 模型-定义4.1 GFT | 数据自适应基如何定义 | 式(13)，raw 363-370 | $L=U\Lambda U^\top$；$\bar{\mathcal X}=T_{\mathrm{gft}}(\mathcal X,U^\top,3)=\mathcal X\times_3U^\top$ | 逐管 $U^\top$ 变换 |
| 四.1 模型-定理4.2 | GFT 的置换等变性 | 式(14)-(15)，raw 378-420 | 频谱子空间等变性 $U'=PUQ$ 且 $T_{\mathrm{gft}}(\mathcal X',U'^\top,3)=T_{\mathrm{gft}}(\mathcal X,U^\top,3)\times_3Q^\top$；简单频谱下 $\|\mathcal X'\|_{\mathrm{gft\text{-}GTR}}=\|\mathcal X\|_{\mathrm{gft\text{-}GTR}}$ | 证明在附录 A.1（raw 1281-1307） |
| 四.1 模型-式(16)/算法2 | GFT 低秩子问题如何解 | 式(16)，raw 430-449；算法2 raw 357-365 | $\min_{\mathcal Z}\lambda\|\mathcal Z\|_{\mathrm{gft\text{-}GTR}}^{\psi}+\tfrac12\|\mathcal Z-\mathcal Y\|_F^2$；GFT→逐图谱切片 SVT→逆 GFT | Prox 阈值 $\mathrm{Prox}_{\psi,\lambda/n}$（每切片按 $1/n$ 缩放） |
| 四.1 模型-SimG | 图如何构造 | 式(17)-(18)，raw 377-419 | 统一特征 $X_{\mathrm{unified}}=[X^{(1)};\dots;X^{(m)}]\in\mathbb R^{d_{\mathrm{all}}\times n}$；kNN 邻接 $W(i,j)=1$ 当互为 $k_n$ 近邻；归一化拉普拉斯 $L=I-D^{-1/2}WD^{-1/2}$ | $k_n=10$（raw 460-461） |
| 四.1 模型-定义4.3 AGFT | 锚点如何降复杂度 | 式(19)，raw 436-453 | $A\in\mathbb R^{d_{\mathrm{all}}\times k_a}$ 锚；$S\in\mathbb R^{n\times k_a}$ 锚图；$\hat S=D^{-1/2}S\Delta^{-1/2}$；$\hat S^\top\hat S=V\Sigma^2V^\top$；$U_{k_a}=\hat S V\Sigma^{-1}$；$\bar{\mathcal X}=\mathcal X\times_3U_{k_a}^\top\in\mathbb R^{d\times m\times k_a}$ | 每管 $O(nk_a)$，$k_a\ll n$；$U_{k_a}^\top U_{k_a}=I$ |
| 四.1 模型-注4.4/4.5 | AGFT 等变性与直观 | raw 464-498 | 一致锚构造下 $\hat S'=P\hat S$；$U'=PU_{k_a}Q$；AGFT 是截断投影而非可逆变换，保留锚图主导平滑分量 | — |
| 四.1 模型-附录A.2 | 非单谱等变误差 | 式(36)-(56)，raw 1320-1383 | $E_{\mathrm{equiv}}\le 2L_\psi\sqrt{E_R(\mathcal Y)}$；标准收缩 $L_\psi=1$，单谱时 $E_R=0\Rightarrow E_{\mathrm{equiv}}=0$ | $\varepsilon_\ell\le 2L_\psi\|\bar{\mathcal Y}_\ell\|_F\min\{1,\|Q_\ell-I\|_\ell\|_2\}$ |

## 二、实验设置（raw 602-626、456-479）

| 项 | 事实 | 来源 |
| --- | --- | --- |
| 数据集（8） | MSRCv1、NGs、BBCSport、Caltech101-20、CCV、Caltech101-all、Aloi-100、Animal | raw 605-606 |
| 置换协议 | 每次试验随机置换样本索引，对所有视图与真实标签施加同一置换，消除类别连续排序、保留跨视图对应 | raw 607-609 |
| 基线（5） | t-SVD-MVC（IJCV 2018）[41]、TLSpNM（TPAMI 2023）[15]、ASR-ETR（ICCV 2023）[16]、ESTMC（TPAMI 2025）[19]、TLRLF4MVC（TPAMI 2025）[26] | raw 616-618 |
| 指标 | ACC、NMI、Purity、F-score、ARI；另记 CPU 运行时间（含图构造） | raw 621-625 |
| 图策略 | SimG（$k_n=10$）、GMC[38]、Ideal（oracle）；AGFT 锚点 BKHK[30]，$k_a=2\min(c,10)$ | raw 460-468 |
| 变体 | +FFT、+FFT(view mode)[24]、+GFT(SimG)、+GFT(GMC)、+AGFT、+GFT(Ideal) | raw 456-479；表1 |
| 统计 | 主结果五次独立试验平均；超参网格搜索 | raw 476-479 |

## 三、实验表格/图（逐数值核验）

| 资产 | 设计/问题 | 关键事实（对照 raw 行号） | 插入点/选择理由 |
| --- | --- | --- | --- |
| 表1（原表图 note_images/original-table-1.png，p7） | 5 基线×6 变体在打乱 MSRCv1/NGs 上的 5 指标 | Shuffled MSRCv1：TLSpNM +FFT ACC 47.05(3.17) → +GFT(GMC) 74.48(4.59)（raw 640,644）；正文述"47.05%→74.48%"（raw 612-614 附近）。FFT(view mode) 在 TLSpNM 上比 +GFT(GMC) 低 19.53 pp ACC；在 ASR-ETR 上仅比原始 +FFT 高 0.22 pp NMI（raw 613-615）。GFT(Ideal) 用真实标签，仅 oracle（raw 619-620）。 | 五.2 性能对比：支撑"GFT 普遍优于 FFT、FFT(view mode) 不稳定、Ideal 仅 oracle" |
| 表2（原表图 note_images/original-table-2.png，p7；数值 raw 668-676） | TLRLF4MVC 运行时间（主执行+图/基构造）与 ACC | Caltech101-all：+FFT 110.59+0 s vs +AGFT 37.98+12.81 s（主执行近 3× 加速），AGFT ACC 30.54% 为最高非理想值（raw 672,676,686-688）；每管 $O(n^2)$→$O(nk_a)$（raw 682-684）。 | 五.4 效率：支撑 AGFT 加速与可扩展性 |
| 表3（数值 raw 883-892） | ESTMC 不同变换 ACC%（打乱） | +Random 77.62/74.80/80.33/42.46；+FFT 77.81/85.84/83.42/41.93；+GFT(SimG) 85.05/96.60/94.85/54.32；+DCT 74.76/69.24/68.64/36.48；+Wavelet 73.33/74.80/80.33/42.85（MSRCv1/NGs/BBCSport/Caltech101-20）；GFT 比 FFT 提升 7.24/10.76/11.43/12.39 pp（raw 870-872）。 | 五.3 组件消融：支撑"数据自适应基优于固定变换" |
| 图2（images/fig2.png，p4） | 置换率对 TLSpNM 的影响 | 随置换率增加归一化 CTV 上升、ACC 下降；低频能量集中减弱、能量向高频重分配（raw 296-298）。 | 三/五.3：支撑"置换→CTV↑→能量分散→ACC↓"机制 |
| 图3（images/fig3.png，p8） | 置换率对各变换变体的影响 | FFT 性能随置换急剧下降；GFT(SimG)/GFT(GMC)/AGFT 近平台（raw 681-695）。 | 五.3：支撑置换鲁棒性 |
| 图4（images/fig4.png，p8） | 累积能量比 CER（置换率 0/0.5/1） | FFT 的 CER 曲线随置换明显变化；GFT 变体高度一致（raw 796-798 及消融正文）。 | 五.3：支撑频谱稳定性 |
| 图5（images/fig5.png，p8） | MSRCv1 变换基可视化 | FFT 固定周期基与簇不对齐；GFT 基呈清晰分块、低频与簇结构对齐（raw 801-861）。 | 五.3：支撑结构感知解释 |
| 图1（images/fig1.png，p2） | 框架工作流 | 展示从多视图输入到图频谱低秩学习的流程 | 四.1/一：方法总览 |

## 四、需人工复核的差异/不确定项

1. 参考文献 [45]/[46] 在 raw.txt 中两栏文本交错损坏；按可辨字段重建（详见翻译审阅记录），建议核对。
2. 定理 3.1、命题 3.2 的证明位于在线附录[20]（A/B 节），正文未给；笔记只引用结论与机制，不虚构推导。
3. GFT(Ideal) 使用真实标签，属 oracle 参考，非无监督竞争者——所有性能结论均排除它。
4. 图像裁剪仅经 PDF 文本区域坐标核验，无像素级视觉确认（当前模型无视觉输入），建议人工复查裁切边界。
5. 表2/表5 中"+SimG/GMC/Ideal"为全图 GFT 变体时间，"主执行+图构造"分列；引用时保留原始口径。
