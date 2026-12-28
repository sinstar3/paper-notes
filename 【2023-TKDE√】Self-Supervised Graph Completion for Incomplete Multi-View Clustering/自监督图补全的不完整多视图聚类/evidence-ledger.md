# S0 证据台账（Evidence Ledger）

论文：*Self-Supervised Graph Completion for Incomplete Multi-View Clustering*
中文题名：自监督图补全的不完整多视图聚类
来源：`raw.txt`（英文原文抽取，54296 字符，按页标注）与已校验的中文 LaTeX（表格数值逐项核对）；笔记配图原件见 `note/images/original-table-i..viii.png`。
说明：本台账只记录论文原文可核对的事实；无法从原文确认的条目标为【未解决】。

---

## 1. 出版元数据
| 项目 | 值 | 来源 |
|---|---|---|
| 题目 | Self-Supervised Graph Completion for Incomplete Multi-View Clustering | 原文首页 / raw.txt |
| 作者 | Cheng Liu, Si Wu, Rui Li, Dazhi Jiang, Hau-San Wong | 原文首页 |
| 期刊 | IEEE Transactions on Knowledge and Data Engineering, Vol. 35, No. 9, September 2023, pp. 9394–9407 | 原文页眉（9394 IEEETRANSACTIONSONKNOWLEDGEANDDATAENGINEERING,VOL.35,NO.9,SEPTEMBER2023） |
| DOI | 10.1109/TKDE.2023.3238416 | 译文 LaTeX 摘要/来源与 arXiv 版本元数据；原文抽取文本未含 DOI 行【未解决：原文抽取中未见 DOI 字段，待与 IEEE 页面核对】 |
| 关键词 | Incomplete multi-view clustering, similarity graph completion, self-supervised representation, graph filtering | 原文首页 Keywords |

## 2. 问题定位与动机
| 主张 | 来源 | 原文要点 |
|---|---|---|
| 不完整多视图聚类（IMVC）需要在数据不完整时同时利用互补性与一致性信息。 | 第 I 节 Abstract/Introduction | "Incomplete multi-view clustering (IMVC) is challenging… under the incompleteness of data" |
| 现有方法多在实例层面处理缺失（矩阵分解、误差矩阵、GAN 补全）。 | 第 I/II 节 | "Most existing approaches attempt to overcome the incompleteness at instance-level"；[8] GAN 等 |
| 本文把缺失实例问题转成不完整视图的相似图补全问题，并提出自监督多视图图补全推断缺失条目。 | 第 I 节 | "we transfer the issue of missing instances to a similarity graph completion problem for incomplete views" |
| 图补全与受限特征学习联合，学到的图可用于表示学习。 | 第 I 节 | "by incorporating constrained feature learning, the inferred graph can be naturally leveraged in representation learning" |

## 3. 数学对象与方程（编号沿用原文）
| 编号 | 内容 | 来源 |
|---|---|---|
| (1) | 图学习目标：min Σ_{i,j∈ω^k} ‖U_i^k−U_j^k‖_2^2 Q^k_{i,j} + μ‖Q^k‖_F^2，s.t. Σ_{j∈ω^k,j≠i} Q^k_{i,j}=1，0≤Q^k_{i,j}≤1；Q^k 仅在观测集 ω^k 上有定义。 | 第 II/III 节，raw.txt 约 10200–11800 |
| (2) | 联合目标：min_{A^k,Q^k} Σ_{i,j∈ω^k}‖A^k_{i,j}−Q^k_{i,j}‖_2^2 + ξ‖A^k‖_* + Σ_{i,j∈ω^k}‖[G(X^k)]_i−[G(X^k)]_j‖_2^2 Q^k_{i,j} + μ‖Q^k‖_F^2 − γ tr(V^⊤ A^k V)。 | 第 III 节，raw.txt 约 18000 |
| (3) | 统一相似图 L = (1/m) Σ_k (D^k)^{−1/2}(A^k)^⊤(D^k)^{−1/2}，D^k_{i,i}=Σ_j A^k_{i,j}。 | 第 III 节 |
| (4)–(5) | 给定 Q^k 的特征学习最优解 U^k=(I+αL_{Q^k})^{−1}X^k。 | 第 III 节 |
| (6) | 自回归滤波器 p_ar(L_{Q^k})=(I+αL_{Q^k})^{−1}，频率响应 p_ar(λ_i)=1/(1+αλ_i)，单调下降（低通）。 | 第 III 节、图 3 |
| (7) | 通用低通图滤波器 G(X^k)=(I+αL_{Ω^k})^{−1}X^k，其中 L_{Ω^k} 由补全图导出的拉普拉斯（D_{Q^k}−((Q^k)^⊤+Q^k)/2 形式）。 | 第 III 节 |
| (8) | 将 G(X^k) 代回后的联合目标（只含 A^k、Q^k），约束仍为 Q^k 行和为 1、非负。 | 第 III 节，raw.txt 约 18000–19500 |
| (12)–(14) | Q^k 增广矩阵 Q̂^k（缺失处置 0）与掩码函数 Γ_{ω^k}(X) 的定义：若 i,j∈ω^k 取 X_{i,j}，否则取 0。 | 第 III 节，raw.txt 约 18000–19500 |
| 求解 | 式 (12) 用 Fixed Point Continuation 算法 [24],[25] 求解（Algorithm 1），整体流程见 Algorithm 2。 | 第 III-C 节 |

## 4. 复杂度
- 每个视图的不完整图 Q^k 计算成本 O(n^2)（式 (9)）。
- Algorithm 1 中 A^k 的优化需对 G 做 SVD，时间 O(n^3)。
- V 需对 L 做 SVD，成本 O(n^3)。
- 特征学习（式 (7)）为 O(nd)，d 为特征维数。
- 总成本 O((m+1)n^3 + mn^2 + mnd)；因 m ≪ n，可简化为 **O(n^3)**（第 III-D 节，raw.txt 约 25484–26027）。

## 5. 实验设置
| 项目 | 内容 | 来源 |
|---|---|---|
| 数据集 | 8 个：3Source, BBC, BBCSport, 100Leaves, MSRC, Caltech7, SUNRGBD, Caltech101（原文第 IV 节提到 5 个天然完整数据集 100Leaves/Caltech7/MSRC/SUNRGBD/Caltech101，以及天然不完整 3Source/BBC/BBCSport；Table II 给出统计） | Table II、第 IV 节 |
| 不完整构造 | 随机选一个视图作为完整视图，其余视图各随机移除 p% 样本；100Leaves/MSRC/Caltech7 的 p 取 10%–50%（步长 10%）；SUNRGBD、Caltech101 取 50%。 | 第 IV 节 |
| 重复次数 | 每个设置随机重复 10 次，报告聚类指标平均值。 | 第 IV 节 |
| 指标 | ACC、NMI、ARI。 | 第 IV 节 |
| 对比方法 | PVC, IMG, MIC, DAIMC, PIC, UEAF, IMVTSC, IMSR（使用作者源码和原论文参数）；本文方法简称 SGC。 | 第 IV 节 |
| 表 IV 深度方法列（原文 caption “TEN/TWELVE IMC MODELS”含 COMPLETER、SURE 等深度模型） | 原文表注写明 TEN/TWELVE IMC MODELS 之类文字，笔记未采用其具体数字。 | Table IV caption |

## 6. 主要数值（与译文表格图像核对）
- **Table III（天然不完整数据集，ACC/NMI/ARI）**：3Source SGC 89.66 / 76.06 / 77.48；BBC SGC 92.90 / 79.90 / 83.41（注：BBC 行中 IMSR ACC 90.06 加粗而 SGC 92.90 未加粗，原表如此）；BBCSport SGC 94.17 / 84.75 / 84.34。
- **Table IV（SUNRGBD / Caltech101，50% 缺失）**：SUNRGBD SGC 18.44 / 25.83 / 9.01；Caltech101 SGC 24.95 / 46.98 / 17.94。
- **Table V（与深度 IMVC 比较）**：BBC 10% 缺失 SGC 91.81 / 76.18 vs CASEN 75.48 / 63.54；Caltech20 10% SGC ACC 58.23、NMI 62.31，CASEN 64.66 / 65.05；LandUse-21 上 SURE ACC 24.42 最高、SGC 24.24，SGC NMI 30.09 最高。
- **Table VI（消融）**：3Source full 89.66/76.06/77.48，woGFL 68.27/58.80/53.19，woSC 75.00/72.81/65.58，woSR 66.35/53.49/49.55；BBCSport full 94.17/84.75/84.34，woGFL 93.22/81.32/82.82，woSC 57.53/59.24/35.39，woSR 76.66/78.26/62.45；MSRC full 89.68/80.36/77.65，woGFL 81.32/71.18/66.57，woSC 84.31/73.76/66.40，woSR 72.53/62.17/53.93。
- **Table VII/VIII（TCGA 癌症亚型）**：样本数 Leukemia 148、Glioblastoma 215、Breast 105、Lung 106、Skin 439；log-rank −ln P 的 SGC 值 5.83 / 6.99 / 6.84 / 5.75 / 5.57（均加粗为最佳）；SNF 与 Subspace Merging 仅在完整数据上运行（Subspace Merging 在 Leukemia 加粗 7.72）。
- **Table II（数据集统计）**：3Source 3 视图/6 簇（观测 352, 302, 294），BBC 4/5，BBCSport 2/5，100Leaves 3/100（1600 全部），MSRC 5/7（210），Caltech7 6/7（1476），SUNRGBD 2/45（10335），Caltech101 5/101（9144）。
- **图 10（Kaplan-Meier）**：上排（SGC）p 值 Leukemia 0.00736 / Glioblastoma 9.05e-09 / Breast 7.11e-05 / Lung 0.000842 / Skin 0.00126；下排（IMVTSC）p 值 0.124 / 0.0056 / 0.000532 / 0.0132 / 0.468。

## 7. 模型分析（第 IV 节）
- 图 8 参数分析：α 取 0,1,3,5,10,20,50（最佳约 5），γ 取 0,0.1,0.5,1,1.5,5,10（最佳 1）。
- 图 9 极端缺失率 70/80/90% + 均值：100Leaves 与 Caltech 上 SGC 均优于 IMVTSC、IMSR、DAIMC。
- 图 5/6 展示学到的相似图与补全效果；图 7 展示 t-SNE（实心方块为全视图可见样本，圆圈为视图特有样本）。
- 图 3 频率响应与 t-SNE（BBCSport，α=3/10）；图 4 不同缺失率 0.1–0.5 的 ACC/NMI/ARI 曲线（Ours 在 100Leaves/Caltech7 多数占优；MSRC 上 IMVTSC/PIC 部分更优）。

## 8. 边界与未决
- 收敛性：原文未给出严格收敛性证明【未解决】，仅提供算法流程与实验。
- 原文 Table IV 标题写"TEN/TWELVE IMC MODELS"且含 COMPLETER/SURE 等深度方法；笔记未逐项复述其数值，保留为原表图像。
- 图像来源：Table I–VIII 用原 PDF 页截图（`note/images/original-table-i..viii.png`），正文另使用 PDF 抽取图 fig1–fig10（`images/`）；配图哈希见 `note/images/assets.json` 与译文 `review/translation-review.md`。
- DOI 行未在原文抽取文本中直接出现【未解决：需与 IEEE 页面核对】；题名/作者/卷期/页码在原文首页可核对。
