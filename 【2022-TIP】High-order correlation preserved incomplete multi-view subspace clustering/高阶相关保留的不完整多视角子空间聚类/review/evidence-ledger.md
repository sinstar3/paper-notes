# 证据台账（Evidence Ledger）

- 论文：High-order correlation preserved incomplete multi-view subspace clustering
- 中文题目：高阶相关保留的不完整多视角子空间聚类
- 作者：Zhenglai Li, Chang Tang, Xiao Zheng, Xinwang Liu, Wei Zhang, En Zhu
- 出处：IEEE Transactions on Image Processing, vol. 31, 2022, pp. 2067–2080
- DOI：10.1109/TIP.2022.3147046
- 代码：https://github.com/ChangTang/HCP-IMSC
- 原文 PDF：`E:\Paper\多视图聚类\论文翻译与复现\【2022-TIP】High-order correlation preserved incomplete multi-view subspace clustering\High-order correlation preserved incomplete multi-view subspace clustering.pdf`（IEEE Xplore 授权版本）
- 依据来源：已核实的中文译文 `高阶相关保留的不完整多视角子空间聚类.tex`（题目/摘要与英文原文一致，行 23/31/32）；原 PDF 版面坐标（PyMuPDF）
- 生成日期：2026-12-06

## 段落台账（passage ledger）

| 段落 | 出处（译文章节/式号） | 事实 | 差异/核对 |
| --- | --- | --- | --- |
| 模型构建 | §III-A 式(13)–(16) | 缺失视图补全：`X^(v)=[X_o^(v),X_u^(v)]=X_o^(v)P_o^(v)+X_u^(v)P_u^(v)`，`P_o`/`P_u` 为置换矩阵，把观测/缺失特征投影到完整矩阵 | 与原文一致 |
| 张量管秩目标 | §III-A 式(17) | 用张量管秩 `rank_t(Z)` 约束堆叠亲和张量 `Z=Φ(Z^(1)..Z^(V))` 低秩；含 diag(Z^(v))=0、Z_ij^(v)≥0、对称约束 | 非负/对称约束理由见原文段落 |
| 张量分解替代 t-SVD | §III-A 式(18) | `Z=U*V`，U∈R^{n×ĉ×V}、V∈R^{ĉ×n×V}，避免 t-SVD 的 O(n²V logV+n³V) 代价 | 译文中 β 同时出现在式(17)与式(18)，式(18)以 `||Z−U*V||_F²` 代理管秩 |
| 自加权统一亲和 | §III-A 式(19)(28) | `ω_v=1/(2||Z^(v)−A||_F)`，A 为加权平均 `A=Σω_v Z^(v)/Σω_v` | 与原文一致 |
| 超图超拉普拉斯 | §III-A 式(20)(21) | k-NN 超图（k=15），`min (1/2)Σ_{e∈E}Σ_{(i,j)∈e} w(e)/d(e) ||x_u,i^(v)−x_j^(v)||²`，矩阵形式 `Tr(X^(v)L_h X^(v)ᵀ)` | 高阶相关性保留机制 |
| 最终目标 | §III-A 式(22) | 子空间重构 + 自加权融合 + `αTr(X^(v)L_h X^(v)ᵀ)` + `β||Z−U*V||_F²` | 三过程（亲和学习/张量分解/缺失推断）统一 |
| 优化 Z^(v) | §III-B 式(23)–(26) | 两步法：闭式 `Z^(v)=(I+Q^(v))^{-1}(Q^(v)+B^(v))`，Q^(v)=X^(v)ᵀX^(v)，B=U*V；投影 `Z^(v)=[(Ẑ^(v)+Ẑ^(v)ᵀ)/2]_+` | 译文明示两步逼近 |
| 优化 A / X_u / U / V | §III-B 式(27)–(35) | A 加权平均(28)；`X_u^(v)=−(X_o^(v)P_o^(v)M^(v)P_u^(v)ᵀ)(P_u^(v)M^(v)P_u^(v)ᵀ)^{-1}`，`M^(v)=(Z^(v)−I)(Z^(v)ᵀ−I)+αL_h`(30)；U/V 经 FFT 闭式(33)(35) | 与原文一致 |
| 算法 1 | §III-B Algorithm 1 | 交替更新 Z/A/ω/L_h/X_u/U/V，FFT 共轭对称补全，`obj(t)−obj(t−1))/obj(t−1)<ε=10^{-6}` 收敛，谱聚类得 Y | 初始化 ω_v=1/V |
| 复杂度/收敛/块对角 | §III-C | `O(Vn³+VΣ(n−n_v)³+cnV logV+cn²V)`；每子问题局部最优、整体收敛难证；块对角性质证明（式36+） | 结论按原文表述 |
| 数据集 | §IV-A | 自然不完整：3sources(416/6类/3v)、bbcsport(737/5类/3v)、bbc(2225/5类/3v)；完整模拟：ORL(400/40/3v)、Yale(165/15/3v)、COIL20(1400/20/3v)、handwritten(2000/10/3v)、Hdigit(5000/10/2v) | 与原文一致 |
| 设置 | §IV-C | 配对率 0.1–0.9 步长 0.2，20 组随机不完整矩阵；10 种对比方法；7 指标 ACC/NMI/ARI/F-score/Precision/Recall/Purity；α,β∈[0.001,0.01,0.5,0.1,1,2,3,5,10,50] | 20 次重复取均值±标准差 |
| 自然不完整结果 | §IV-D 表I | 3sources：Ours ACC 0.9135 vs FLSD 0.8870（+2.65pp），NMI 0.7931 vs 0.7432（+4.99pp），Purity 0.9135 vs 0.8870（+2.65pp）；bbc Ours ACC 0.9425；bbcsport Ours ACC 0.9607 | 数值取自译文表I，原始截图见 image 台账 |
| 合成不完整结果 | §IV-E 表II | Hdigit：Ours ACC 0.9562 vs PIC 0.9332；F-score 0.9152，NMI 0.8984，ARI 0.9057 | 数值取自译文表II |
| 填充质量 | §IV-F 图5 | 拼接填充特征做谱聚类，所提方法优于 ZF/MF/UEAF，六个数据集一致 | 定性结论 |
| 消融 HR/TF | §IV-G 表III | 3sources：无 HR 无 TF ACC 0.2954；仅 HR 0.8534；仅 TF 0.6587；HR+TF 0.9135。HR 与 TF 均不可或缺 | 数值取自译文表III |
| 消融约束 | §IV-G 表IV | 3sources：仅非负 0.8550、仅对称 0.8766、仅自加权 0.9055、非负+对称 0.8935、三者全 0.9135 | 数值取自译文表IV |
| 参数/收敛 | §IV-H 图6-7 | α∈[0.001,0.01] 稳定，β∈[5,10,50] 较好；目标函数约 20 次迭代内收敛 | 定性结论 |
| 结论/局限 | §V | 复杂度 O(Vn³) 难用于大规模；未来扩展到可扩展场景与 DNN | 原文表述 |

## 图像台账（image ledger）

| 文件 | 页 | 版面框（PDF 点, 1-based） | 说明 |
| --- | --- | --- | --- |
| note_images/original-table-1.png | 8 | [48,55,562,399] | 表 I 三个自然不完整数据集聚类性能（含表头与全部方法） |
| note_images/original-table-2.png | 9 | [48,55,562,437] | 表 II Hdigit 聚类性能 |
| note_images/original-table-3.png | 10 | [48,55,562,465] | 表 III HR/TF 消融 |
| note_images/original-table-4.png | 11 | [48,55,562,584] | 表 IV 约束消融 |
| 1.png | — | 译文已有 | 方法框架图 |
| 2.png | — | 译文已有 | 配对率-ACC 曲线 |
| 3.png | — | 译文已有 | 配对率-F-score 曲线 |
| 4.png | — | 译文已有 | 配对率-Precision 曲线 |
| 5.png | — | 译文已有 | 填充特征质量对比 |
| 6.png | — | 译文已有 | 参数敏感性 |
| 7.png | — | 译文已有 | 收敛曲线 |

## 缺失项（missing items）

- 表 I–IV 单元格数值未做 OCR 转录：保留原 PDF 截图，笔记中引用的关键数字来自已核实的中文译文表格，读者可对照截图复核。
- 本会话无视觉输入通道，图 1–7 未做逐像素人工复核；图注与结论依据原 PDF 文本段落与译文明细。
- 表 II 中 UEAF（原文手写为 UEFA/UEAF 混用）一行为 "---"（原文报告为不可得），笔记沿用译文表述。
