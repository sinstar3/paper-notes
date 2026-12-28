# 证据台账（Evidence Ledger）

- 论文：局部稀疏的不完整多视图聚类（Localized Sparse Incomplete Multi-view Clustering, IEEE TMM 2023）
- 来源 PDF：`../Localized Sparse Incomplete Multi-view Clustering.pdf`
- 译文：`../局部稀疏的不完整多视图聚类.tex`（同目录 PDF 16 页，XeLaTeX 编译通过，静态检查 OK，Overfull ≥10pt = 0）
- 发表元数据：DOI 10.1109/TMM.2022.3194332，IEEE Transactions on Multimedia, vol. 25, pp. 5539–5551, 2023（译项目标头已标注）

## 对象与数据流
- 输入：$\{X^{(v)}\in\mathbb R^{m_v\times n_v}\}_{v=1}^{l}$（不完整多视图数据），指示矩阵 $\{G^{(v)}\}$，相似图 $\{S^{(v)}\}\to W^{(v)}=\gamma S^{(v)}+I$。
- 中间量：正交基 $\{U^{(v)}\}$ → 个体表示 $\{P^{(v)}\}$ → 共识表示 $Q$ → 视图权重 $\alpha$。
- 输出：$Q$ 上的 $k$-means 聚类标签。

## 关键主张—证据对照
| 主张 | 原文/译文位置 | 事实 |
|---|---|---|
| KCCA-IV 在所有视图不完整时失效 | 第 2 节 KCCA-IV | 需重构完整核矩阵 $K_2$，要求至少一个完整视图 |
| PMVC 依赖配对样本 | 第 2 节 PMVC | 共识主要来自对齐部分 $P_c$，共享样本少时失效 |
| 融合图 $W^{(v)}=\gamma S^{(v)}+I$ | 式(8)，第 3.1 节 | $\gamma=0$ 退化为式(6)；实验取 $\gamma=1$；高斯核 $k=e^{-\|x_i-x_j\|^2/(2\sigma^2)}$ |
| 图约束聚合进共识项 | 式(7) 与第 3.1 节末 | 约束施于 $P_{(:,i)}^{(v)}-QG_{(:,j)}^{(v)}$（跨视图），区别于 GPMVC 的 $\mathrm{Tr}(P^{(v)}L^{(v)}P^{(v)^T})$ |
| P1–P4 闭式解 | 式(12)/(17)/(20)/(23) | SVD、shrinkage、正对角阵求逆、$\alpha_v=e_v^{1/(1-r)}/\sum_v e_v^{1/(1-r)}$ |
| 复杂度 | 第 3.3 节 | $O(t\sum_v m_v c^2)$；$c$ 为簇数并设作潜在维数 |
| Handwritten 30% 提升 | 第 4.2 节观察(1)、表 IV | ACC/NMI/Purity 相对 PIC 提升约 10%/3%/8% |
| Animal 配对 70% 提升 | 第 4.2 节观察(1)、表 IV | ACC 比 DAIMC 高 8.41%，NMI 比 BSV 高 7.22%，Purity 比 DAIMC 高 7.05% |
| 消融：图嵌入项贡献 | 表 V（译自 arXiv v3 补充材料/原文表格） | BBCSport 10% 去图项 ACC 62.07±4.99 vs 完整 80.69±3.69 |
| 深度方法表现不佳 | 第 4.2 节观察(4) | COMPLETER/SURE 在 Animal 上过拟合高层特征、对比学习破坏最近邻结构 |

## 数值来源与保真说明
- 表 I–IV 数值译自原文表格；源 PDF 表格无文本层，数据经 arXiv 版 v3（2208.02998）解析核对后填入译文表格（20/20/22/8 行）。
- 表 IV 原文标题写"十种/十二种 IMC 方法"，与实际列数存在表述不一致，笔记按表中实际方法列表叙述，不猜测。
- 译文算法 1 第 4 步原文误写为更新 $Q$，实为更新 $\alpha$，译注已明示（原文内部不一致，非译文错误）。

## 使用的原始资产
- 译文项目 `images/` 含从源 PDF 提取的 5 张有效图（fig1–fig5.png，均通过 check_tex 图像校验）；笔记正文的数值以译文表格文字为准，未插入原表裁图。
