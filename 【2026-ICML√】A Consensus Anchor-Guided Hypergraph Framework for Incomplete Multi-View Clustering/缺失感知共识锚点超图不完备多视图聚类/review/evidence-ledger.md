# 证据台账 · 缺失感知共识锚点超图不完备多视图聚类

- 生成日期：2026-12-03
- 方法缩写：MCAHC = Missing-aware Consensus Anchor-guided Hypergraph Clustering（缺失感知共识锚点超图聚类）
- 原文 PDF：`A Consensus Anchor-Guided Hypergraph Framework for Incomplete Multi-View Clustering.pdf`（14 页，ICLR 2026 匿名双盲在投稿）
- 原文 PDF SHA-256：`8787524118ef01f1e57107a5f0e0de4c9ac6d12806d350456e1e22857de26e07`
- 译文 tex：`缺失感知共识锚点超图不完备多视图聚类.tex`（`\label{eq:cN}` 自动编号，15 个编号公式 eq:c1–eq:c15）

## 一、元数据核实（如实）

| 项目 | 核实结果 | 依据 |
| --- | --- | --- |
| 中文题目 | 缺失感知共识锚点超图不完备多视图聚类 | 译文 `\title` / 文件名 / 子目录名 |
| 英文题目 | A Consensus Anchor-Guided Hypergraph Framework for Incomplete Multi-View Clustering | 原文 PDF 首页 |
| 作者 | 匿名作者（Anonymous authors / Paper under double-blind review） | 原文 PDF 首页第 61–62 行 |
| 会议/出处 | **Under review as a conference paper at ICLR 2026**（在投、双盲、匿名） | 原文 PDF 每页页眉共 15 处 |
| DOI | 无（匿名在投稿件） | 全文未见 DOI |

**元数据冲突（照实备案，不混入笔记正文）**：根目录文件夹名带 `【2026-ICML√】` 标签，但本地 PDF 明确为 ICLR 2026 匿名在投稿。学术库中标题相近的 ICML 2026 / PMLR v306 正式版（具名作者胡亦频等，方法名 HA-IMVC）是**另一篇不同的论文**（摘要与方法均对不上）。笔记"来源"部分按本地版本写"ICLR 2026 匿名投稿版"，并注明此差异；不写入 ICML/PMLR/HA-IMVC/具名作者作为本文出处。

## 二、待写章节 → 原文证据映射

| 计划段落 | 原文位置 | 事实 / 数值 | 未决疑点 |
| --- | --- | --- | --- |
| 一 主要研究内容 | 摘要、§1（PDF p1–2） | IMVC 面临大规模/异构/视图缺失；锚点法只编码二元样本—锚关系，缺共识锚点鲁棒学习、缺高阶关系；提出 MCAHC：锚点引导超图 + 缺失感知样本级/视图级重加权 + 交替优化 | — |
| 二 主要贡献 | §1 贡献三条（PDF p2） | ①锚点引导超图拉普拉斯正则（二部图→高阶）②缺失感知样本级+视图级重加权 ③交替优化+详细推导+实验效率 | — |
| 三 主要动机 | §1（PDF p2）、§2（PDF p3） | 缺失非随机/非均衡、分布偏移致偏置；恢复/填补引入噪声；锚点选择固定或启发式；只用成对关系忽略样本组—锚点组高阶关系 | — |
| 四 具体算法 | §3（PDF p3–4）、§4（PDF p4–6）、附录 C（PDF p12–14） | 见下方公式台账 | 式(10)/式(c15) β 指数 −1 vs −2 矛盾 |
| 五 实验 | §5（PDF p6–9） | 6 数据集、3 缺失率(30/50/70%)、8 基线、3 指标(ACC/NMI/PUR)、20 次重复；表1数据集；表2/表3主结果；图2时间；表4消融；图3收敛；图4参数敏感性 | 表2 `66..20` 笔误；图3 "on on"；表2/表4 BDGP NMI 22.36 vs 21.36 不一致 |
| 六 总结 + 来源 | §6（PDF p9） | 锚点引导超图捕捉高阶交互；样本级+视图级重加权；超图拉普拉斯增强跨视图一致性；稳定提升与鲁棒性 | REPRODICIBILITY 拼写（原文声明标题） |

## 三、公式台账（保留原编号，笔记用 \tag{N}）

| 编号 | 内容 | 原文位置 | 备注 |
| --- | --- | --- | --- |
| (1) eq:c1 | 基线锚点图模型 min Σ β_p/2‖X_p−W_pAZ‖²+‖Z‖²，约束含 Σβ_p=1 | PDF p3 §2 | 原文该约束文本乱码 "Xβ_p=1"，译文按语义作 Σβ_p=1 |
| (2) eq:c2 | 样本—超边关联 H_{i,j}=z_{j,i} (j∈N_T(i)) else 0 | PDF p3 §3.1 | 锚点行 H_{n+j,j}=1 原文以文字给出 |
| (3) eq:c3 | 归一化超图拉普拉斯 L_H=I−D_v^{-1/2}HD_e^{-1}HᵀD_v^{-1/2} | PDF p3 §3.1 | — |
| (4) eq:c4 | 完整度权重 α_p=Σ_i s_p(i)/Σ_uΣ_i s_u(i) | PDF p4 §3.2 | 原文双重求和排版拆散，译文合并 |
| (5) eq:c5 | 总目标：数据重构 + λ₁Tr(Z_aug L_H Z_augᵀ) + λ₂‖ZQ^{1/2}‖² | PDF p4 §3.3 | 核心模型 |
| (6) eq:c6 | W_p 子问题 max Tr(W_pᵀG_p), G_p=X_pS_pMZᵀAᵀ；解 W_p*=U_pV_pᵀ | PDF p4 §4 | 正交 Procrustes |
| (7) eq:c7 | A 子问题 max Tr(AᵀP), P=Σβ_p²W_pᵀX_pS_pMZᵀ；解 A*=UVᵀ | PDF p5 §4 | 拉普拉斯项对 A 不变（附录 eq:c13） |
| (8) eq:c8 | Tr(Z_aug L_H Z_augᵀ) 分块展开 =Tr(ZL_dd Zᵀ)+2Tr(ZᵀL_ad)+const | PDF p5 §4 | — |
| (9) eq:c9 | Z 子问题 min Tr(ZKZᵀ)−2Tr(ZᵀJ), s.t. Z≥0,Zᵀ1=1；FISTA 求解 | PDF p5 §4 | K=Σβ_p²S_pM+λ₁L_dd+λ₂Q；J=Σβ_p²AᵀW_pᵀX_pS_pM−λ₁L_ad |
| (10) eq:c10 | β 子问题 min Σβ_p²R_p²；正文解 β_p*=R_p^{-1}/Σ_u R_u^{-1} | PDF p5 §4 | **矛盾**：附录 eq:c15 推出 R_p^{-2} 形式 |
| (11) eq:c11 | 重建 L_H=I−D_v^{-1/2}HD_e^{-1}HᵀD_v^{-1/2} | PDF p5 §4 | 与式(3)同形 |
| (12) eq:c12 | 附录重写总目标（合并 1/2 系数） | PDF p12 附录 C | — |
| (13) eq:c13 | 附录：Tr(Z_aug L_H Z_augᵀ) 对 A 的分块展开，论证其对 A 不变 | PDF p13 附录 C.2 | — |
| (14) eq:c14 | 附录：Z 子问题 f(Z)=Tr(ZKZᵀ)−2Tr(ZᵀJ), K=C+λ₁L_dd+λ₂Q, J=AᵀB−λ₁L_ad | PDF p13 附录 C.3 | 单纯形投影按排序计算 |
| (15) eq:c15 | 附录：β_p*=R_p^{-2}/Σ_u R_u^{-2}（拉格朗日乘子法） | PDF p14 附录 C.4 | **矛盾**：与正文式(10) −1 指数冲突；笔记两处照录 |

## 四、符号维度表（来自附录 B，PDF p11–12）

v 视图数；n 样本数；k 簇数；m 锚点数；d_p 视图 p 特征维；l 共识子空间维；X_p∈R^{d_p×n}；W_p∈R^{d_p×l}；A∈R^{l×m}；Z∈R^{m×n}；z_i∈R^{m×1}（Z 第 i 列）；β_p 视图权重（Σβ_p=1）；s_p(i)∈{0,1} 观测指示；S_p∈R^{n×n} 掩码；q_i=1−Σα_p s_p(i) 缺失率；Q=Diag(q_i)∈R^{n×n}；m_i=e^{−γq_i} 样本权重；M=Diag(m_i)∈R^{n×n}；γ 衰减系数；H∈R^{(n+m)×m} 超图关联；D_v,D_e 顶点/超边度；L_H∈R^{(n+m)×(n+m)}；Z_s=AZ∈R^{l×n}；Z_aug=[Z_s A]∈R^{l×(n+m)}；λ₁,λ₂ 正则系数。

## 五、实验图表定位（原 PDF 页码 + bbox，裁图已存 note_images/）

| 资产 | PDF 页 | bbox (pt) | 裁图文件 | 用途 |
| --- | --- | --- | --- | --- |
| 表1 数据集统计 | p6 | (108,363,505,479) | table1.png | 实验设置（6 数据集） |
| 表2 主结果(NGs/Caltech/BDGP) | p7 | (108,78,505,392) | table2.png | 主性能对比 |
| 表3 主结果(CCV/Animal/MNIST) | p8 | (108,309,505,623) | table3.png | 主性能对比 |
| 表4 超图消融 | p9 | (108,78,505,180) | table4.png | 组件消融 |
| 图2 运行时间 | p8 | 图像 xref280 (108,81.9,504.8,269.5) | images/fig2.png（译文重裁） | 效率 |
| 图3 收敛曲线 | p9 | 图像 xref283-286 y188.9-260.2 | images/fig3.png（译文重裁） | 收敛性 |
| 图4 参数敏感性 | p9 | 图像 xref295-298 y458.1-529.3 | images/fig4.png（译文重裁） | 参数敏感性 |
| 图1 框架总览 | p2 | 图像 xref88 (121.7,81.9,490.2,243.1) | images/fig1.png（译文重裁） | 方法概述（可选） |

裁图核对方式：`page.get_text(clip=Rect)` 确认表题/表头/末行齐全，灰度图墨迹比例（table1 0.0819、table2 0.1434、table3 0.1290、table4 0.1392）。未使用 `render_figures.py --auto`，未使用 read_image/modlens。

## 六、可写入笔记的关键数值（带方法+场景，避免笼统"次优"）

- 主结果 MCAHC（Ours）在 NGs 与 BDGP 全部缺失率下 ACC/NMI/PUR 最佳：NGs 70% 缺失 ACC 87.42（次优 HCP-IMSC 85.10）；BDGP 70% 缺失 ACC 46.80（次优 FDAGF 43.04）。
- Caltech101-20：30% 缺失 ACC 55.23（第 2，MVSC-HFD 51.09 之上为 55.23；次优 MVSC-HFD 51.09）→ 本文为最佳；70% 缺失 ACC 51.53（最佳 MVSC-HFD 41.94？按表为 Ours 最高）★按表2实际数值：Caltech101-20 30% Ours 55.23 为最高；50% Ours 55.34 最高；70% Ours 51.53 最高。
- Animal：30% 缺失 ACC 17.30（MVSC-HFD 17.60 略高，Ours 为次优）；50% Ours 16.79 最高；70% Ours 16.46 最高。
- MNIST：70% 缺失 Ours ACC 98.36（FDAGF 98.05、FastMICE 97.24），PUR 98.32 最高。
- 大规模可运行性：MNIST 上 HCP-IMSC、SCSL、UOMVSC 因内存不足记 N/A；MCAHC 全程可运行。
- 消融（表4）：NGs 70% 缺失 w/o HG→w/ HG ACC 83.60→87.42、NMI 62.93→69.37；Caltech101-20 70% NMI 50.12→53.91；BDGP 70% NMI 18.77→21.36；MNIST 30% ACC 98.33→98.60。
- 原文疑点处：表2 Caltech101-20 70% FDAGF PUR 写作 `66..20±2.84`（照录）；表2 BDGP 70% Ours NMI 22.36±0.01 vs 表4 w/HG 21.36（不一致照录）。

## 七、未写入内容（合规）

- 不写复现计划、训练记录、个人判断（governance.md / s1.md）。
- 不写 HA-IMVC / 胡亦频 / ICML 2026 / PMLR v306 作为本文出处。
- 复杂度：原文仅定性声称"降低计算复杂度/可扩展"，未给显式大 O 公式；笔记只给定性说明 + 运行时间实验，不杜撰复杂度式。
