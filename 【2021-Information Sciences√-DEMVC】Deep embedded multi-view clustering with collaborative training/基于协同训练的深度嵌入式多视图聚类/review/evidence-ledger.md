# DEMVC 解读证据账本（S0）

- **来源**：Deep embedded multi-view clustering with collaborative training（本地预印本 PDF，2020-07-28；正式发表 Information Sciences 573 (2021) 279–290）。
- **来源 PDF SHA-256**：见 `note_images/assets.json` 的 `source_sha256`。
- **提取文本**：`raw.txt`（每页 `========== PAGE N ==========` 分隔）。

## 问题—证据—事实表

| 段落/问题 | 原文位置 | 原文事实 | 差异/备注 |
|---|---|---|---|
| 方法动机与问题定义 | 摘要、§1（raw.txt:11–90） | 已有多视图聚类或计算/空间复杂度高，或表示能力弱；深度单视图聚类忽略多视图共识与互补 | 无 |
| 深度嵌入与重建损失 L_r | §3.1，式(1)(2)(4)（raw.txt:132–180） | $z_i^v=f_{\Theta^v}(x_i^v)$，$\hat x_i^v=g_{\Omega^v}(f_{\Theta^v}(x_i^v))$，$L_r^v=\frac1N\sum_i\|x_i^v-\hat x_i^v\|^2$ | 原文编码上下标错乱，按标准自编码器形式重建 |
| 聚类损失 L_c 与 t 分布 Q | §3.2，式(5)(6)（raw.txt:180–230） | $L_c^v={\rm KL}(P^v\|Q^v)$，$q_{ij}^v$ 为 Student-t 核归一化 | 指数 $-1$ 与分母下标按 IDEC 标准形式重建 |
| 辅助目标分布 P | §3.2，式(7)（raw.txt:230–250） | $p_{ij}^v=(q_{ij}^v)^2/\sum_i q_{ij}^v$，再按 j 归一化 | 与原文一致 |
| 协同训练（共享 P^r） | §3.2，式(8)(9)（raw.txt:250–290） | 参照视图 $V_r$ 的辅助目标 $P^r$ 共享给所有视图：$L_c^v={\rm KL}(P^r\|Q^v)$；视图轮流作参照视图；总损失保留重建项 | 核心机制；协同训练交替进行 |
| 中心初始化一致性策略 | §3.3，式(12)(13)（raw.txt:295–320） | 用第一参照视图 $V_s$ 的 k-means 中心 $c_j^{V_s}$ 统一初始化所有视图的簇中心 $\mu_j^v$；仅初始化阶段共享，微调阶段各视图中心独立学习、仅辅助目标共享 | 无 |
| 最终聚类与复杂度 | §3.3，式(10)(11)、Algorithm1（raw.txt:320–343） | $s_i^v=\arg\max_j q_{ij}^v$；$s_i=\arg\max_j\frac1V\sum_v q_{ij}^v$；O(N) 复杂度 | 无 |
| 数据集与基线 | §4.1–4.4（raw.txt:345–413） | 4 个数据集（NoisyMnist-RotatingMnist 70000 2v、Mnist-USPS 5000/view 2v、Fashion-10K 10000 2/3v、Mnist-10K 10000 2/3v）；多视图基线 DCCA/DCCAE/DiMSC/LMSC/BMVC/COMIC；单视图基线 DEC/IDEC/DEC-DA/DCN/k-SCN/NCSC；ACC/NMI/ARI，5 次独立运行取均值 | 原文 “Nosiy” 为拼写错误，笔记用 Noisy |
| 表 1 · 多视图对比 | p8（raw.txt:376–389；note_images/table1.png） | DEMVC Noisy-Rotating ACC 99.87/NMI 99.53，Mnist-USPS 99.83/99.49，均优于 DCCA/DCCAE/BMVC/COMIC 等 | `*` 取自 [11]，`†` 取自 [10]，`--` 因复杂度过高未报告 |
| 表 2 · 单视图深度聚类对比 | p9（raw.txt:424–436；note_images/table2.png） | DEMVC-2views Mnist-10K 99.87/99.60、Fashion-10K 84.75/87.14；DEMVC-3views Mnist-10K 99.99/99.96、Fashion-10K 78.99/90.88 | `‡` 取自 [39]；Fashion 上 3 视图 ACC 低于 2 视图，笔记如实记录 |
| 表 3 · 模块消融 | p12（raw.txt:507–516；note_images/table3.png） | IDEC-V1 Noisy 88.91/83.54/79.67；IDEC-V2 59.22/60.81/44.05；Coo-V1 88.53/93.46/86.51；Coo+SetC-V1 99.51/98.37/98.92；DEMVC 99.87/99.53/99.71（Noisy）等 | Coo=无共享中心的协同训练；Coo+SetC=含中心初始化一致性策略 |
| 图 4 · 重建结果 | p9（raw.txt:443–447；note_images/fig4.png） | 解码器去噪、去旋转、补全缺失（数字“6”空心），Fashion 聚焦轮廓 | 正文描述，未逐张肉眼核对 |
| 图 5 · t-SNE | p10（raw.txt:465–467, 488–496；note_images/fig5.png） | 同类点高度聚集、不同类分离；Fashion 的 pullover/coat/shirt 因 28×28 相似而部分重叠 | 正文描述 |
| 图 6 · 训练过程 | p11（raw.txt:485–487, 502–524；note_images/fig6.png） | IDEC vs Coo vs Coo+SetC；协同训练使各视图交替提升；Coo+SetC 远优于 Coo | 正文描述 |
| 结论与复杂度 | §6（raw.txt:528–534） | 协同训练 + 中心初始化一致性 + 共识/互补原则；O(N)，可扩展大规模 | 无 |

## 选用的原始素材（note_images/）
- table1.png（p8，表 1，完整表头 ACC/NMI）
- table2.png（p9，表 2，完整表头 ACC/NMI）
- table3.png（p12，表 3，完整表头 ACC/NMI/ARI，跨 4 数据集）
- fig1.png / fig2.png / fig3.png（p4/p5/p6，方法机制与框架）
- fig4.png / fig5.png / fig6.png（p9/p10/p11，重建、t-SNE、训练过程）
- assets.json：记录每项来源页、bbox、尺寸、SHA-256 与源 PDF SHA-256。
