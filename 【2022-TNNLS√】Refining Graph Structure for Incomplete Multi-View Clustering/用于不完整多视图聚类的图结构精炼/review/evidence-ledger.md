# 证据台账（Evidence Ledger）

- 论文：用于不完整多视图聚类的图结构精炼（Refining Graph Structure for Incomplete Multi-View Clustering, IEEE TNNLS 2024）
- 来源 PDF：`../Refining Graph Structure for Incomplete Multi-View Clustering.pdf`
- 译文：`../用于不完整多视图聚类的图结构精炼.tex`（同目录 PDF 18 页，XeLaTeX 编译通过，静态检查 OK，Overfull ≥10pt = 0）
- 发表元数据：DOI 10.1109/TNNLS.2022.3189763，IEEE TNNLS, vol. 35, no. 2, pp. 2300–2313, Feb. 2024（译项目标头已标注）

## 对象与数据流
- 输入：$\{X^v\in\mathbb R^{d_v\times n_v}\}_{v=1}^{V}$（不完整多视图数据），$k$NN 偏置邻接 $\{B^v\}$，指示矩阵 $\{C^v\}$。
- 中间量：未精炼图张量 $\mathcal{S}$ → 分解 $\mathcal{S}=\mathcal{Z}+\mathcal{E}$（$\mathcal{Z}$ 精炼图，$\mathcal{E}$ 偏置误差）→ 跨视图图学习 → 平均图。
- 输出：平均图 $\frac{1}{V}\sum_v(\mathcal{Z}^v+\mathcal{Z}^{v\mathrm{T}})$ 上单视图谱聚类的标签。

## 关键主张—证据对照
| 主张 | 原文/译文位置 | 事实 |
|---|---|---|
| 不做特征恢复，只恢复图结构 | 摘要/第 1、4 节 | 跳过特征填补，避免错误累积 |
| 偏置误差定义 | 第 1 节、图 1 | 样本缺失使类内边稀、类间边稠，边界样本难划分；三环人工数据示例 |
| 用 $C^v$ 掩码避免零填充伪约束 | 式(10)–(11) | $\min\sum_v\|(\mathcal{S}^v-B^v)\circ C^v\|_F^2$，只对可用边拟合 |
| 偏置误差分离 | 式(12)–(14) | $\mathcal{S}=\mathcal{Z}+\mathcal{E}$，$\|\mathcal{Z}\|_*+\lambda_1\|\mathcal{E}\|_{2,1}$ |
| 跨视图图学习 | 式(15) | $\sum_v\|\mathcal{Z}^v-\frac{1}{V-1}\sum_{l\ne v}\mathcal{Z}^l\|_F^2$ |
| 整体目标 | 式(16) | 三项 + $\mathcal{S}=\mathcal{Z}+\mathcal{E}$、行和 1、非负约束 |
| 谱聚类输出 | 式(17)、第 4 节末 | 对平均图做单视图谱聚类 |
| TNN 邻近算子求解 $\mathcal{Z}$ | 式(29)/(33) | 张量 SVD 软阈值 |
| $\mathcal{E}$ 按列软阈值 | 式(35)/(36) | $\|\mathcal{D}_{:,i}\|_2>\lambda_1/\mu$ 收缩，否则置零 |
| 30% 缺失 ACC 提升 | 第 6.2 节观察 1、表 II | 五数据集相对次优提升约 3.8%/49.6%/2.4%/13.2%/8.5% |
| COIL20/NUSwide 显著跃升 | 第 6.2 节观察 2 | COIL20 ACC 平均 +11.8%，NUSwide NMI 平均 +36.71% |
| 图基线忽略偏置误差 | 第 6.2 节观察 3–4 | IMKKM-IK-MKC/UEAF/PIC/TMBSD/IMVTSC-MVI 性能被削弱 |

## 数值保真说明
- 表 I、表 II 数值译自原文表格（译文表格为可编辑版）。笔记主结果表的代表性数值来自表 II 的 30% 缺失列；Scene-15 30% 列 GSRIMC 为最优但未在笔记中逐位抄录具体值，仅按论文"全面第一"结论叙述，避免臆造。
- 基线列表按原文第 6.1 节；实际为八种先进 IMC 方法 + BSV/Concat 两个简单基线。
- 译文中为编译兼容新增了宏 $\X,\V,\D,\F,\M$（分别映射粗体 X/V/D/F/M），属排版修复，不改数学含义；原文式(9) 等符号据此渲染。

## 使用的原始资产
- 译文项目 `images/` 含从源 PDF 提取的 12 张有效图（含图 1 三环示例、图 2 流程图、图可视化曲线等，均通过 check_tex 图像校验）；笔记正文的数值以译文表格文字为准，未插入原表裁图。
