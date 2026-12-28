# 证据台账（Evidence Ledger）

> 本文件是唯一允许记录溯源标签的位置；读者可见的笔记正文、图片 alt、图注与 HTML 均不含这些标签。

## 来源与身份核实

| 项目 | 内容 |
|---|---|
| 来源 PDF | `Deep variational incomplete multi-view clustering.pdf`（论文文件夹根部） |
| 来源 PDF SHA-256 | `5efd6fccb296bdc50d048cf0a1da6adaed2e090591b46990b1309d7c2a94de2a` |
| 英文原题 | Deep Variational Incomplete Multi-View Clustering with Information-Theoretic Guidance |
| 核实中文题目 | 信息论引导的深度变分不完整多视图聚类 |
| 作者 | Wenlan Chen, Lu Gao, Cheng Liang, Fei Guo |
| 发表 | Proceedings of the 33rd ACM International Conference on Multimedia (MM '25), 2025-10-27–31, Dublin, Ireland |
| DOI | 10.1145/3746027.3755970（官方页 https://doi.org/10.1145/3746027.3755970 ） |
| 官方录用页 | https://acmmm2025.org/accepted-regular-papers/ （检索到条目 "Deep Variational Incomplete Multi-View Clustering with Information-Theoretic Guidance"） |
| 重要版本差异 | 论文文件夹名标注"【2024-AAAI√】"，但 **PDF 正文实为 ACM MM 2025**：页眉为 "MM '25, October 27–31, 2025, Dublin, Ireland"，ACM Reference Format 与 DOI 均为 2025 MM。被引文献 [30] 才是 AAAI-24 的 *Deep Variational Incomplete Multi-View Clustering: Exploring Shared Clustering Structures*（AAAI 38(14), 16147–16155）。中文题目据本地 PDF 原题核实，文件夹名差异记入 translation-review.md。 |

## 实验数值溯源（表 1，PDF 第 7 页，跨双栏）

| 主张 | 数据集 / 缺失率 | 数值（ACC / ARI） | 同表对照 | 溯源 |
|---|---|---|---|---|
| 领先 MVP 约 5 个百分点 | Handwritten / 0.3 | DVIMC-ITG 93.65 / 86.48 | MVP 88.69 / 81.59 | 表 1，PDF 第 7 页 |
| 领先次优约 6–7 个百分点 | CUB / 0.7 | DVIMC-ITG 73.30 / 56.89 | MVP 66.53 / 50.59 | 表 1，PDF 第 7 页 |
| 与 MVP 相当 | Reuters / 0.3 | DVIMC-ITG 56.10 / 32.04 | MVP 55.70 / 31.35 | 表 1，PDF 第 7 页 |
| 高缺失下更平稳 | Caltech7-5V / 0.1→0.7 | DVIMC-ITG ACC 90.28→86.66 | MVP 79.59→76.71 | 表 1，PDF 第 7 页 |

## 消融数值溯源（表 2，PDF 第 8 页，跨双栏）

| 主张 | 数据集 / 缺失率 | 数值（ACC） | 溯源 |
|---|---|---|---|
| 完整模型最优 | Caltech7-5V / 0.7 | ELBO 74.14；ELBO+MWB 78.64；ELBO+IT 14.29；完整 86.66 | 表 2，PDF 第 8 页 |
| 完整模型最优 | Reuters / 0.7 | 52.99；53.86；27.20；56.16 | 表 2，PDF 第 8 页 |

## 原始素材截图台账（溯源标签只在此处）

| 素材 | 插入位置 | PDF 页 | bbox（显示页 pt） | 跨栏跨度 | 验证 | 文件 / SHA-256 |
|---|---|---|---|---|---|---|
| 表 1 · 六数据集聚类性能 | 5.2 节 | 7 | [50, 82, 524, 668] | full（跨双栏，x≈53→521） | clip 文本含表题、Missing Rates、Metrics、六数据集名、DVIMC-ITG、四种缺失率；墨迹覆盖左右两半均非零 | note-assets/original-table1.png / `3c49c70df41ba69d92694b65d71175f97c4a6d77daaeecd3a99a30bc04c39763` |
| 图 2 · t-SNE 可视化 | 5.3 节 | 8 | [88, 118, 472, 262] | full（跨双栏，含 8 个子图） | clip 文本含图题与八种方法名 | note-assets/original-fig2.png / `8c64ddf6542b2e8decfe30ca3c2cabae0c7872d1bc2303f7b2f35498e2c4cc62` |
| 表 2 · 模块消融 | 5.4 节 | 8 | [50, 268, 520, 370] | full（跨双栏，x≈53→515） | clip 文本含表题、Datasets、三数据集、MWB、79.50/90.28/56.16 | note-assets/original-table2.png / `562b81c20e4f76fb0946178aab3e577a456cf965225bdde94406d4cf6e304903` |

## 公式与章节溯源

- 公式 (1)–(23)：均来自 PDF 第 3–5 页（Methodology），编号沿用原文印刷编号。核心推导链：ELBO (1) → 生成/推断 (2)–(9) → MWB 双层优化 (10)–(12) → ELBO 展开 (13) → 信息论正则 (14)–(18) → 引理 1 (19) → 两项损失 (20)–(22) → 总目标 (23)。
- 引理 1 的证明在原文附录；本笔记只引用其结论，未做超出原文的推导。
- 符号维度来自 PDF 第 3.1 节与第 4.2 节；$d=10$、编码器 512-512、批量 256、学习率与 epoch 数均来自第 4.2 节。
- 参数分析范围 $\{10^{-2},10^{-1},1,10,10^2\}$ 与"当 $\alpha$ 不大于 $\beta$ 时更稳健"来自 PDF 第 8 页第 4.5 节。

## 口径与缺失证据

- 表 1 的标准差在原文附录，正文未给出，故笔记只写"五次独立运行的平均"，不虚构标准差。
- 数据集详细统计（样本数/类别数/每视图维度）在原文附录，正文未给出，故笔记未列出具体数值。
- 训练时间与 CPU/GPU 资源占用详细结果在原文附录，正文未给出，故笔记仅说明作者报告存在该分析。
- 上述缺失项均标记为"未核实（原文附录未提供于本地 PDF 正文）"，未纳入笔记正文。
