# 证据台账（Evidence Ledger）

- 论文：面向不完整多视图数据的谱扰动方法（Spectral Perturbation Meets Incomplete Multi-view Data, IJCAI 2019）
- 来源 PDF：`../../Spectral Perturbation Meets Incomplete Multi-view Data.pdf`（7 页，sha256 b36bdbb6c3737ce6f5e24fb98c674dec47d89ee2c63d5978ff7919da26ba4b0d）
- 译文：`../面向不完整多视图数据的谱扰动方法.tex`（同目录 PDF 9 页）
- 发表元数据核实：Crossref / OpenAlex（scholarly_get DOI 10.24963/ijcai.2019/510）确认作者 Hao Wang, Linlin Zong, Bing Liu, Yan Yang, Wei Zhou，2019-08，IJCAI 2019 论文集，被引 197。

## 对象与数据流
- 输入：m 个视图的数据矩阵 $\{X^v\}_{v=1}^m$，部分样本在部分视图缺失（$n_v\le n$）。
- 中间量：$P_M$ 缺失算子 → 相似度矩阵 $\{A^v\}$（含 $\mathrm{NaN}$）→ $P_\Omega$ 用有效视图平均相似度补全 → 归一化拉普拉斯 $\{L^v\}$ → 特征子空间 $\{U^v,\Sigma^v\}$ → 权重 $\omega$ → 一致性 $L^*=\sum_v\omega_v L^v$ → NgSC 聚类。
- 输出：c 个簇的聚类标签。

## 关键主张—证据对照
| 主张 | 原文位置 | 事实 |
|---|---|---|
| 相似度幅值 O(1) 有界 | 引言/第3.1节 | 约束 $0\le a_{ij}^v\le 1$，使补全噪声 $\delta$ 很小 |
| 命题2：相似度扰动界 | 第2节 | 若 $|a_{ij}-\hat a_{ij}|\le\epsilon$ 则 $\|A-\hat A\|\le n\epsilon$（推论10重述） |
| 定理1（Candes2010）矩阵补全稳定 | 第3.2节 | $\|Z-\hat Z\|_F\le 4\frac{\sqrt{r(2+\rho)\min(t_1,t_2)}}{\rho}\delta+2\delta$ |
| 定理2 + 推论1：谱扰动与典范角 | 第3.4节 | $\frac{1}{k}\|\sin\Theta\|_F\le\frac{1}{\gamma}\|L^*U^v-U^v\Sigma^v\|_F$；推论1证明给出 $\le\frac{\sqrt k}{\gamma}n\epsilon$（原文推论陈述处为 $\frac{1}{\gamma}n\epsilon$，证明末行多一个 $\sqrt k$——记录为原文内部不一致，笔记按证明末行与客观表述处理） |
| 式(4) 一致性融合 | 第3.3节 | $L^*=\sum_v\omega_v L^v,\ \sum_v\omega_v=1,\ \omega_v\ge0$ |
| 式(5)-(8) 扰动风险优化 | 第3.4节 | $\min\sum_v\|L^*U^v-U^v\Sigma^v\|_F^2+\beta\omega^TH\omega$ → 标准 QP $\min\omega^T(\sum_v Q^v+\beta I)\omega-2\omega^T\sum_v f^v$ |
| 复杂度 | 第3.5节 | $O(m^3n^2k+m^3)$，$m\ll n,k\ll n$，不增加谱聚类 $O(n^3)$ 的复杂度 |

## 选取的原始资产（笔记用，均为原 PDF 裁图，保留表号与完整表头）
| 资产 | 原页 | 坐标（pt） | 横向跨度判断 | 插入位置与理由 |
|---|---|---|---|---|
| `../images/table1.png` | 5 | (312,55,560,183) | x≈318→554 单栏 | 4.1 数据集介绍段后；证明 7 个数据集的 m/c/n/n_v/d_v 与来源脚注 |
| `../images/table2.png` | 6 | (53,52,560,114) | x≈55→558 跨双栏 | 4.3 真实数据结果段；证明全部 ACC/NMI 数值与对比方法 |
| `../images/fig1.png` | 6 | (54,117,558,291) | x≈54→558 跨双栏 | 4.2 玩具数据结果；PER 0–0.9 曲线 |
| `../images/fig2.png` | 6 | (314,463,559,557) | x≈315→558 单栏 | 4.4 参数研究；$\tilde\beta$ 1e-4→1e3 曲线 |

裁图内容核对方式：pymupdf `get_text(clip=Rect(...))`，逐字转录确认表头/数值/图坐标存在（本会话无图像输入能力，未用视觉看图）。

## 实验设置
- 玩具数据：4 个完整数据集生成不完整，PER 从 0.1 到 0.9（间隔 0.2）+ PER=0；ACC/NMI；20 次平均。
- 真实数据：3Sources / BBC / BBCSport，表 2 报告 ave±std。
- 基线：BSV(Ng2001)、PVC(Li2014)、IMG(Zhao2016)、MIC(Shao2015)、DAIMC(Hu2018)；BSV 仅单视图，PVC/IMG 仅两视图（取所有两视图组合最佳），MIC/DAIMC/PIC 多视图。
- 参数：$\beta=\tilde\beta\times\|\sum_v Q^v\|_F/\|I\|_F$，$\tilde\beta=0.1$。

## 主要对比与差异表述（避免"次优"）
- 3Sources：PIC ACC 88.08±1.22 / NMI 73.50±1.45；对比方法中 DAIMC 的值为 58.68±8.12 / 48.80±7.27。
- BBC：PIC 87.03±0.05 / 70.12±0.02；对比方法中 MIC 的值为 57.07±9.74 / 39.19±6.54，DAIMC 51.34±7.44 / 37.74±7.23。
- BBCSport：PIC 76.02±5.28 / 75.12±2.05；对比方法中 DAIMC 的值为 75.16±8.82 / 57.80±9.53（ACC 差距很小），MIC 58.66±9.39 / 46.26±6.74。

## 未解决差异
- 推论1 陈述与证明末行的 $\sqrt k$ 因子不一致（如实记录，不臆断）。
- 表 1 中 m（视图数）与所列 n_v/d_v 值个数在部分数据集不一致（源文本上标数字为 2–7，实为数据来源脚注编号）；笔记按原图呈现，正文不臆测。
