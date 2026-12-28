# Evidence Ledger — 面向不完整多视图聚类的跨视图锚图学习与分解

本笔记内容唯一来源为本论文原文 PDF 与已核验中文译文（`.tex` / `.pdf` / `raw.txt`）。所有数值、公式、结论均可追溯至下表。

## E0 元信息

| 项目 | 取值 | 来源 |
|:--|:--|:--|
| 英文题目 | Cross-view Anchor Graph Learning and Factorization for Incomplete Multi-view Clustering | 原文 PDF P1 |
| 中文题目 | 面向不完整多视图聚类的跨视图锚图学习与分解 | 中文译文 .tex / 译文 PDF（已核验） |
| 作者 | Xinxin Wang, Yongshan Zhang, Xiaochen Yuan, Yicong Zhou | 原文 PDF P1；Crossref DOI 记录 |
| 出处 | Proceedings of the AAAI Conference on Artificial Intelligence (AAAI-26) | 原文页眉 / Crossref |
| DOI | 10.1609/aaai.v40i31.39865 | 原文 PDF P1；Crossref |
| 发布日期 | 2026-03-14 | Crossref DOI 元数据 |
| 方法名 | AGLF（Anchor Graph Learning and Factorization） | 原文 PDF P1 摘要 |
| 代码 | https://github.com/W-Xinxin/AGLF | 原文 PDF P1 脚注 |

## E1 方法（原文 PDF P2–P5；译文 .tex）

| 项 | 证据 |
|:--|:--|
| 基线模型(2) | AGC 基础模型：min Σ_v a_v²‖E^(v)+M^(v)P^(v)−G^(v)Fᵀ‖_F² + λ1‖F‖^{⊙p}_p；约束 Mᵀ1=1, M≥0, GᵀG=I, F≥0, aᵀ1=1, a≥0（译文式 eq:c2，原文 P3 式(2)） |
| 最终模型(3) | 追加补偿子图项 λ2‖W^(v)X^(v)−A^(v)M^(v)‖_F²（译文 eq:c3，原文 P3 式(3)） |
| 张量 Schatten p-范数 | Definition 1：‖F‖^{⊙p}_p=(Σ_i Σ_j σ_j(F̄^(i))^p)^{1/p}, F̄=fft(F,[],3), 0<p≤1（译文 eq:c1，原文 P2 定义1） |
| 求解 | ALM 引入 J=F（eq:c4）；六个子问题的闭式解：G 用定理1 SVD 截断（eq:c7-c9）、F 非负截断（eq:c12）、M 单纯形投影（eq:c14）、J 用 GST 软阈值（eq:c16-c17）、A/W 用定理1（eq:c19/c21）、a 用 Cauchy-Schwarz（eq:c23）（原文 P3–P5 Algorithm 1） |
| 复杂度 | 主项 O(Vnmk+Σ_v h_v m n_v d_v)，总 O(Vnmd+Σ_v h_v m n_v d_v)（原文 P5 复杂度段） |

## E2 实验设置（原文 PDF P5）

- 6 个数据集规模见 **Table 1**（原文截图 `original-table-1.png`）；MSRCv1 210/7/5，Caltech101-7 1474/7/6，BDGP 2500/5/3，CCV 6773/20/3，Animal 11673/20/4，FMNIST 60000/10/3（样本/簇/视图）。
- 缺失率 ω∈[0.1:0.1:0.9]，为含不完整视图的样本比例；10 次 K-means 重复取均值；指标 ACC/NMI/Purity。
- λ1∈[1e-2,1e2]（10 倍步长），λ2∈[1e-5,1e5]（10 倍步长）。
- 9 个对比方法：UEAF(AAAI'19), IMVC-CBG(CVPR'22), FIMVC-VIA(TNNLS'22), PIMVC(TNNLS'23), CPSCAN(CVPR'23), PSIMVC-PG(TNNLS'24), DIVIDE(AAAI'24), PMIMC(TIP'25), RISE(AAAI'25)。

## E3 实验结果（原文 PDF P6–P7）

| 编号 | 证据 | 原文位置 |
|:--|:--|:--|
| Table 2 | 六个数据集、全缺失率平均的 ACC/NMI/Purity；AGLF 均为最优（含粗体/下划线标记）；OM=内存溢出。关键值：MSRCv1 ACC 91.21 vs PIMVC 79.56；Caltech101-7 ACC 88.76 vs RISE 70.72；BDGP ACC 86.46 vs PMIMC 50.85；CCV ACC 35.18 vs PIMVC 20.81；Animal ACC 44.89 vs PIMVC 19.73；FMNIST ACC 59.66 vs RISE 51.24 | 原文 P6 顶部跨栏表（`original-table-2.png`） |
| 平均提升 | 相对于当时最优方法，六个数据集 ACC 平均提升 11.65%/18.04%/35.61%/14.37%/25.16%/8.42% | 原文 P5 右栏 observation 1 |
| Figure 1 | 四种方法在 MSRCv1/Caltech101-7/BDGP/CCV 的 ACC/NMI/Purity 随缺失率曲线；AGLF 下降更缓，在 Caltech101-7/BDGP 上随缺失率略升 | 原文 P6 跨栏图（复用译文 `fig1.png`） |
| 参数分析 | Fig2 λ1/λ2 宽范围稳定；Fig3 p∈{0.1:0.1:1} 波动小；Fig4 锚点数取 3k–20k 即够用 | 原文 P7（复用译文 `fig2.png`–`fig4.png`） |
| Table 3 | 消融（MSRCv1，ω=0.3/0.5/0.7，ACC）：w/o CSL 61.43(↓33.33)/53.33(↓39.53)/50.00(↓37.62)；w/o TS 90.47(↓4.29)/84.28(↓8.58)/80.95(↓6.67)；AGLF 94.76/92.86/87.62 | 原文 P7 右栏（`original-table-3.png`） |
| Figure 5 | 收敛：Caltech101-7/MSRCv1 上残差 ‖J−F‖ <20 次迭代降至约 0，指标同步稳定 | 原文 P7（复用译文 `fig5.png`） |

## 原文疑点（不写入笔记结论）

1. M 的归一化约束在式(2)为 Mᵀ1=1，在 M 子问题推导式(14)变为 Mᵀ1=(1/m)1；按原文保留，笔记中如实标注。
2. Algorithm 1 输入：原文列 anchors m 与 clusters k，译文 tex 另列 λ1、λ2；笔记以原文输入为准，并在括号内注明译文差异。
3. 原文 Figure 1 说明段出现 "BGDP" 拼写（应为 BDGP）；笔记统一使用 BDGP。
4. 原文对比段落存在 "the best and second best results marked in Table 2"，但表述有时笼统；笔记中对"次优"表述一律给出具体方法与数值及场景。
