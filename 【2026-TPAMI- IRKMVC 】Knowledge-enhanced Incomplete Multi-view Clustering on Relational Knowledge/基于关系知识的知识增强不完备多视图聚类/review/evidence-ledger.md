# 解读证据账本（IRKMVC）

- 生成日期：2026-11-29
- 原文：Knowledge-enhanced Incomplete Multi-view Clustering on Relational Knowledge.pdf（15 页，IEEE TPAMI 2026，DOI 10.1109/TPAMI.2026.3754812）
- 作者：Ke Liang, Mengjiao Zhang, Hao Li, Xinhang Wan, Weixuan Liang, Tianrui Liu, Miaomiao Li†, Xinwang Liu†（后两位通讯，Xinwang Liu 为 IEEE Senior Member）——由委托方给定，未再检索
- 核实中文题目：基于关系知识的知识增强不完备多视图聚类

## 元数据核实
- 标题/作者/摘要/索引词：原文 p1。作者已按委托方给定值采用，未改。
- 机构：国防科技大学计算机学院（Ke Liang 等）、国防科技大学系统工程学院信息系统工程重点实验室（Xinhang Wan）、长沙理工大学（Miaomiao Li）。
- 基金：国家自然科学基金 62325604、62441618、62506371、62276271（原文 p12 致谢）。

## 方法链路（对象 → 目标 → 输入/输出）
| 步骤 | 对象 | 目标 | 输入 | 输出 | 原文位置 |
|---|---|---|---|---|---|
| 问题定义 | T^vi 指示矩阵 | 刻画样本在视图中的观测状态 | X^vi, G | T^vi∈{0,1}^{N×n_p} | p4, 式(1) |
| 总体目标 | 一致锚图 Z | 在缺失下融合关系知识 | H^vi, H_G, T^vi | Z, α | p5, 式(2) |
| 知识精炼 | 关系特征 H_G | 补全缺失的关系特征 | H_G, t^G | H_G' | p5, 式(3)(4)(5) |
| 关系知识锚点/锚图 | A_G, Z_G | 从补全关系特征学得锚点与锚图 | H_G' | A_G, Z_G | p5, 式(6) |
| 视图专属锚点 | A^vi | 各视图初始锚点 | H^vi | A^vi, Z^vi | p6, 算法1步5, 式(7) |
| 锚点增强 | Ã^vi | 融入关系知识 | A^vi, A_G | Ã^vi | p5, 式(8) |
| 锚图增强 | Ẑ^vi | 以 Z_G 为对齐目标 | Z^vi, Z_G | Ẑ^vi | p5-6, 式(9) |
| 一致锚图融合 | Z, α | 自适应加权融合 | Ẑ^vi | Z | p6, 3.5.2 |
| 聚类 | Z 上谱聚类 | 得到划分 | Z | 标签 | p6, 算法1步9 |

## 公式清单（原文编号）
- (1) T^vi 二值指示矩阵定义；α 的约束 Σ(α^vi)²=1、α^vi≥0 见 p5 式(2)下方文字。
- (2) 总体目标：min Σ(α^vi)²(‖H^vi T^vi − Ã^vi(Z^vi)^T‖_F² + ‖Ẑ^vi − Z‖_F²)。
- (3)(4)(5) 均值补全：h̄_G、h_i^{G'}、H_G'。
- (6) min_{W_G,A_G,Z_G}‖H_G' − A_G Z_G‖_F²。
- (7) **原文缺失**：算法1步5引用 "Update A^vi, Z^vi via Eq.(7)"，正文式(6)直接跳到式(8)，全文无式(7)显式表达。以原文为准，不虚构。
- (8) Ã^vi = A^vi ⊕ A_G（拼接）。
- (9) min_{Z^vi} Σ(α^vi)²‖Z_G − Z^vi‖_F²（对齐正则）。
- (10)(11) 时间/空间复杂度，p6 3.6 节。

## 表格与关键图（页码 + bbox + 内容）
- TABLE 1（符号说明）p3，bbox (55,68,292,278)。译文中已重建为可编辑 LaTeX；笔记中逐项改为符号维度表（文字）。
- TABLE 2（数据集统计）p7，bbox (54,44,300,139)。note_images/table2-datasets.png —— 保留表号与完整表头（Dataset / Number of Samples / Views / Category / Features）。
- TABLE 3（主结果）p9，bbox (50,44,560,292)（已加宽以容纳最左 "MV-"字样）。note_images/table3-results.png —— 保留表号、完整表头（10 列：IRKMVC + 9 对比方法）与全部数值。
- Fig.2（框架）p4，bbox (44,63,560,350)。note_images/fig2-framework.png。
- Fig.3（缺失率敏感性曲线）p7-8 —— 数值为图形，文本层不可读出；笔记以文字转述作者结论，不单独截图。
- Fig.4（消融）p10，bbox (44,43,524,192)。note_images/fig4-ablation.png。
- Fig.5（运行时间）p10，bbox (44,194,524,320)。note_images/fig5-runtime.png。
- Fig.6（填充策略）p10，bbox (46,330,340,470)。note_images/fig6-imputation.png。
- Fig.7（t-SNE 方法对比）p11，bbox (49,43,561,438)。note_images/fig7-tsne-compare.png。
- Fig.8（t-SNE 不同缺失率）p11，bbox (49,445,561,647)。note_images/fig8-tsne-rates.png。
- 所有裁剪均用 pymupdf.get_text(clip=Rect) 核对内容、ink 比例判断非空白；TABLE 3 首版左边界 x=70 截断了 "MV-"，已重裁为 x=50 并更新 assets.json。

## 关键数值（逐项来自原文）
- 45 个不完备数据集 = 5 数据集 × 9 种缺失率（10%–90%）；每样本至少在一个视图可观测（p7 4.1.1）。
- 数据集规模（Tab.2）：MV-Nation-I 1992/3/55；MV-WordNet-I 3249/3/11；MV-UMLS-I 6529/3/46；MV-Conceptnet-I 10102/3/30；MV-Nell-I 16302/3/199。特征 768/768/600。
- 主结果（Tab.3）ACC：IRKMVC 在五数据集 0.8443 / 0.7445 / 0.7128 / 0.7327 / 0.8755（顺序 MV-ConceptNet-I, MV-Nation-I, MV-Nell-I, MV-UMLS-I, MV-WordNet-I）。
- 作者报告的提升：ACC 0.0751/0.0317/0.0521/0.0456/0.1128；NMI 0.0196/0.0359/0.0105/0.0350/0.1431（同上数据集顺序，p7 4.2.1）。
- 稳定性：缺失率 ≤60% 强且稳定；>60% 时 MV-ConceptNet-I 与 MV-WordNet-I 明显下降；90% 时 MV-UMLS-I 显著退化（p7）。
- 运行时间（Fig.5，每次迭代秒）：MV-Nation-I IRKMVC 1.56；MV-ConceptNet-I 12.35；MV-WordNet-I 1.27；MV-Nell-I 75.60。
- 可视化（p12）：MV-ConceptNet-I 缺失率 90% 时 ACC 由 0.7824 骤降至 0.3897。
- 复杂度：时间 O(d_G N + d_G m N + Σ(d_vi m N) + V m N)，空间 O(Σ d_i N + d_G N + Σ d_vi m + d_G m + V m N + m N)；d_G = d_vi。

## 未解决 / 注意事项（标记为未核实）
- 式(7) 原文缺失 —— 按原文保留引用，不补公式。
- Fig.3 缺失率曲线各点数值无法从文本层读取 —— 仅转述作者结论，不编造逐点数值。
- Fig.4 消融各柱精确数值部分可从文本层读到，按原文报告 IRKMVC 在 4 数据集上均最优、各消融变体均下降；不逐柱臆测。
- 笔记只写论文方法/可追溯推导/作者报告实验；不写复现计划、训练记录、个人判断。
