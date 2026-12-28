# 证据台账 · 基于分层信息传递的全局图传播不完整对比多视图聚类

## 文献身份
- 标题：Global Graph Propagation with Hierarchical Information Transfer for Incomplete Contrastive Multi-view Clustering
- 作者：Guoqing Chao, Kaixin Xu, Xijiong Xie, Yongyong Chen
- 出处：Proceedings of the AAAI Conference on Artificial Intelligence, 39(15), 15713–15721, 2025-04-11
- DOI：https://doi.org/10.1609/aaai.v39i15.33725
- arXiv 预印本：2502.19291（2025-02-26）
- 代码：https://github.com/KelvinXuu/GHICMC
- 原始 PDF：`../Global Graph Propagation with Hierarchical Information Transfer for Incomplete.pdf`（全文抽取 `../_raw/raw.txt`，759 行）

## 主张—证据对照
| 主张 | 证据位置 | 核验方式 | 状态 |
|---|---|---|---|
| 缺失信息难利用、两阶段次优为研究动机 | 原文摘要、§1 Introduction（raw.txt 前 80 行） | 原文文本 | 已核验 |
| 方法名 GHICMC，含视图特定 GCN + 全局图传播 + 分层信息传递 + 对比聚类 | §3 Method（raw.txt 中段，eq (1)–(18)） | 原文文本 + 公式 | 已核验 |
| 分层信息传递 = 共识 GCN 每层输出注入视图 GCN 同层卷积 | eq (9)–(10)，raw.txt"Hierarchical information transfer"段 | 原文公式 | 已核验 |
| 一致性约束 $\mathcal{L}_{sc}=\sum_v KL(Q\|P^v)$ | eq (11)–(13) | 原文公式 | 已核验 |
| 总体目标 $\mathcal{L}=\mathcal{L}_{rec}+\alpha\mathcal{L}_{sc}+\beta\mathcal{L}_{ccl}$ | eq (18) | 原文公式 | 已核验 |
| 表 1 数据集统计（五个数据集） | 原文表 1（PDF p5）→ images/original-table-1.png | 裁剪图 get_text 197 字符完整 | 已核验 |
| 表 2 主结果：η=0.5 MSRC-V1 Ours 91.14/82.70/80.61；PIMVC 79.14/69.88/60.68；LSIMVC 86.38/77.12/68.83；100leaves Ours ACC 70.46 vs PIMVC 61.60 | 原文表 2（PDF p6）→ images/original-table-2.png | 裁剪图 get_text 2039 字符完整；raw.txt 472–481 行 | 已核验 |
| 表 3 消融：完整 91.14；−Lsc 87.81；仅 Lccl 86.00；−Lccl 67.62 | 原文表 3（PDF p6）→ images/original-table-3.png | 裁剪图 get_text 207 字符完整；raw.txt 495–497 行 | 已核验 |
| 缺失率鲁棒性（η=0.1…0.9）、参数敏感性、t-SNE、收敛曲线 | §4 Experiments（fig2–fig6，PDF p7–8） | 原文正文/图注 | 已核验（数值未逐点转录） |
| 收敛性 | 原文 fig6 经验曲线 | 原文图表 | 未决：无严格收敛性证明 |
| 图 2 "MSRC-V1"（图注）与"HandWritten"（正文）矛盾 | 原文 §4 参数敏感性段与 fig2 图注 | 原文自相矛盾 | 未决：笔记按正文措辞表述，未强行断定 |

## 未决与边界
- 论文未给出严格收敛性证明，仅经验收敛曲线；笔记已如实注明。
- 缺失率/参数敏感性结论为作者在所列数据集与设置下的实验报告，本次未独立复现。
- 图 2 数据集名称存在原文内部不一致，未推断修正。
- `code/` 目录为用户既有代码，本次翻译与笔记未改动。
