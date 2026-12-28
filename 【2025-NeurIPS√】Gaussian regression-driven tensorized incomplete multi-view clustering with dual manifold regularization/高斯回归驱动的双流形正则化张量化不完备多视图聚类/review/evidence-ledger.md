# 证据台账（S0）

- 论文：高斯回归驱动的双流形正则化张量化不完备多视图聚类（GUITAR），NeurIPS 2025
- 原题：Gaussian regression-driven tensorized incomplete multi-view clustering with dual manifold regularization
- 证据来源：已核实中文 LaTeX 译文 `高斯回归驱动的双流形正则化张量化不完备多视图聚类.tex`（22 页，主文+附录）与原 PDF（30 页，同目录上一级）
- 原 PDF SHA-256：8127de27b50ec57917897cdbf5c7848409fc5e7978012c579fcfd15eb536b40e（引自 translation-review.md）

## 官方出版记录（S0 检索）

- 官方 NeurIPS 2025 proceedings PDF：https://proceedings.neurips.cc/paper_files/paper/2025/file/684c59d614fe6ae74a3be8c3ef07e061-Paper-Conference.pdf
- OpenReview forum：https://openreview.net/forum?id=DooE6euxAS
- 检索核对：作者 Zhenhao Zhong, Zhibin Gu, Pengpeng Yang, Yaqian Zhou, Ruiqiang Guo；题目与方法 GUITAR 一致，确认为 NeurIPS 2025 正式发表版本，非匿名/在投稿件。

## 元数据

| 项 | 值 | 来源 |
|---|---|---|
| 中文题目 | 高斯回归驱动的双流形正则化张量化不完备多视图聚类 | 译文 front matter / 用户核实 |
| 原题 | Gaussian regression-driven tensorized incomplete multi-view clustering with dual manifold regularization | 原 PDF 标题 |
| 作者 | 钟振豪、谷志斌*、杨鹏鹏、周雅倩、郭瑞强（河北师范大学、三峡大学） | 用户核实 |
| 出处 | NeurIPS 2025 | 用户核实 / 译文 |
| 方法名 | GUITAR | 译文摘要/方法节 |

## 公式台账（编号保持原文（1）–（47））

- （1）通用张量化框架 min R(Z)+αP(E)+βT(Z)，s.t. X^v=X^v Z^v+E^v，Z=Φ({Z^v})。译文 91–100 行。
- （2）锚点+缺失指示形式，A^v∈R^{d_v×t}，(A^v)^T A^v=I；W^v 对角指示（缺失样本对角为 1）。译文 104–114 行。
- （3）GRN 定义：−∑_v ∑_q ln N(e_q^v | μ^v, Σ^v)。译文 121–126 行。
- （4）DMR：γ∑_v∑_{v'≠v}Tr(Z^v L^{v'}(Z^v)^T) + ∑_v Tr(Z^v L_s (Z^v)^T)。译文 136–143 行。
- （5）高保持 ℓδ 范数 HP-ℓδ = (1/n3)∑_k ∑_i (1+δ)tanh(S_f^k(i,i))/(δ+tanh(S_f^k(i,i)))。译文 154–159 行。
- （6）GUITAR 总目标：‖Z‖_{HPℓδ}+λ1‖E‖_{GRN}+λ2‖E‖_{DMR-1}+λ3‖Z‖_{DMR-2}，含约束。译文 164–177 行。
- （7）ADMM 增广拉格朗日（同附录（12））。译文 183–192 / 403–412 行。
- （8pre）（8）（9）（10）（11）：GRN 由高斯负对数似然导出的构造链。译文 332–367 行。
- （13）A^v 子问题 SVD 解；（14）（15）E^v 闭式；（16）（17）Σ^v 闭式；（18）（19）（20）Z^v 线性方程与闭式；（21）（22）（23）（24）（25）G 子问题、t-SVD 收缩、DC 迭代；（26）乘子/惩罚更新；（27）（28）（29）L^v、L_s、缺失填补。译文 415–561 行。
- （30）–（42）（44）–（47）收敛证明引理与定理推导。译文 586–736 行；其中（43）原 PDF 乱码，译文删除（疑点 4）。
- 定理 1：序列有界、任意聚点为 KKT 稳定点。译文 199–205 行。
- 复杂度：Z 更新含 n×n 求逆，整体 O(n³)。译文 207–209 行、316 行。

## 页码与裁剪 bbox 台账

原 PDF 为 30 页；译文 PDF 22 页。原 PDF 页面宽度 612pt（US Letter），全宽表格横跨 x≈[109,505]，必须取全宽（非半栏）。裁剪使用 crop_pdf_assets.py，scale=3.5，输出到 `assets/`：

| 资产 | 内容 | 原 PDF 页 | bbox (pt) | 用途 |
|---|---|---|---|---|
| assets/note-tab1.png | 表1：六数据集×七方法×缺失率 0.1/0.3/0.5 的 ACC/NMI/PUR | 8 | [106,74,507,365] | 五节·性能对比（主表） |
| assets/note-tab2.png | 表2：消融（Yale3/MSRC_v1/EYaleB10，GRN/DMR-1/DMR-2 组合） | 10 | [108,378,505,488] | 五节·消融 |
| assets/note-tab3.png | 表3（附录）：HP-ℓδ 与 LogDet/Laplace/ℓδ 对比（ACC±std，六数据集） | 15 | [123,630,489,711] | 五节·秩正则对比 |
| assets/note-tab4.png | 表4（附录）：其余数据集消融（COIL20MV/Mfeat/Scene） | 21 | [109,518,505,706] | 五节·消融（补充） |

裁剪完整性：四图均已用 get_text(clip) 核对表头/数值/表注编号齐全，并用 read_image 目视确认全宽、无截断。

复用的译文图（images/）：fig1.png（框架图）、fig2.png（参数敏感性）、fig3.png（锚点数）、fig4.png（δ 敏感性）、fig5.png（收敛曲线），相对路径 `images/figN.png` 引用。但 render_html.py 限制本地资源必须在笔记目录内；笔记将放在译项目录根，`images/` 与 `assets/` 均为其下子目录，满足约束。

## 数值与结论台账

- 实验设置：六数据集 Yale3(165,3)、MSRC_v1(210,5)、EYaleB10(640,3)、COIL20MV(1440,4)、Mfeat(2000,6)、Scene(2688,4)；缺失率 r∈{0.1,0.3,0.5}，默认 r=0.5；指标 ACC/NMI/PUR；每法运行 5 次。译文 217–225 行。
- 主结果（作者报告，译文 229–235 行）：r=0.5 时 GUITAR 的 ACC 相对次优方法的领先幅度：Yale3 +16.89%、MSRC_v1 +12.86%、EYaleB10 +5.35%、COIL20MV +33.51%、Mfeat +24.12%、Scene +15.98%。
- 消融（表2，页10）：Yale3 全组件 ACC 57.58；GRN+DMR-1 52.12；MSRC_v1 全组件 79.05；EYaleB10 全组件 39.22。
- 秩正则对比（表3，页15）：HP-ℓδ 在 Yale3 57.33±2.66、MSRC_v1 80.00±0.00、EYaleB10 38.16±2.05、COIL20MV 74.51±5.95、Mfeat 82.31±0.00 最优；Scene 上 Laplace 58.35±0.17 略高于 HP-ℓδ 58.09±0.00（反例）。
- 参数：λ1,2,3 ∈ {1e-3,1e-2,1e-1,1,10}；δ∈{1e-3,1e-2,1e-1,1}，δ=1e-2 整体最佳；锚点 t∈[c,7c]，2c/3c 通常最佳；收敛 RE/ME 40 次内趋零（fig5）。

## 原文疑点（照录 translation-review.md，笔记对应处标注）

1. 摘要/正文「谱聚类 vs k-means」表述不一致（正文 line178 谱聚类；算法1 line582 k-means）。
2. [2] 与 [22] 为重复文献。
3. [10] 与 [49] 页码不一致。
4. 附录 A.5 收敛证明中式（43）在原 PDF 中为乱码，译文删除该式。
5. NeurIPS checklist 第 3/6/7/14 题理由为译者依正文补写，原 PDF 未给出逐题理由。

## 未解决/边界

- 图表数值写入笔记时以作者文字报告与裁剪表内可辨识数值为准；精确值若图像模糊，优先引用作者的百分点差值表述并注明来源，不臆造。
