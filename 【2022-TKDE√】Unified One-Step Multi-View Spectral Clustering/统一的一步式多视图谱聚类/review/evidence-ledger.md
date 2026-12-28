# 证据台账：统一的一步式多视图谱聚类

原文：Chang Tang, Zhenglai Li, Jun Wang, Xinwang Liu, Wei Zhang, En Zhu, *Unified One-Step Multi-View Spectral Clustering*, IEEE TKDE 35(6):6449–6460, June 2023. DOI 10.1109/TKDE.2022.3172687。
源文件：论文本级 `Unified_One-Step_Multi-View_Spectral_Clustering.pdf`（IEEE 官方版，带“西南交通大学授权使用”水印），SHA-256 见 `note_images/assets.json`。文本 `raw.txt` 页码为 1-based。译文 `统一的一步式多视图谱聚类.tex` 共 736 行、29 个编号公式（eq:c1–eq:c29）、3 张可编辑表格、63 条参考文献。

## 证据—事实—差异表

| 段落/命题 | 原文位置（译文 tex 行 / PDF 页） | 原文事实 | 差异与处理 |
|---|---|---|---|
| 摘要与问题 | 36–40 / p1 | 两步式（谱嵌入 + k 均值）存在信息损失；未联合利用图与嵌入矩阵；提出 UOMvSC 一步式直接得离散标签 | 按原文直译 |
| 图割 → 迹最大化 | 83–127 / p2–3 | Rcut/Ncut（式 1–2）→ 离散 Y 目标（式 3–4）→ 松弛为 $\min_H\mathrm{Tr}(H^\mathrm{T}\tilde LH)$ s.t. $H^\mathrm{T}H=I_k$（式 5）；$\tilde L$ 定义（式 6） | 编号沿用原文 |
| k 均值矩阵形式 | 132–147 / p3 | $\max_Y\mathrm{Tr}((Y^\mathrm{T}Y)^{-1/2}Y^\mathrm{T}HH^\mathrm{T}Y(Y^\mathrm{T}Y)^{-1/2})$（式 8），与式 (10) 同型 | 按原文 |
| 低秩近似依据 | 157–162 / p3 | $A_x$ 对称双随机、$D_x=I$ 时谱聚类写为 $\min_H\|A_x-HH^\mathrm{T}\|_F^2$（式 9）；故 $HH^\mathrm{T}$ 是 $A_x$ 的低秩近似，保留聚类结构、滤除部分噪声 | 按原文 |
| 单视图统一图 | 164–189 / p3 | $A^*=(1-\lambda)A_x+\lambda HH^\mathrm{T}$（式 11），再把 $HH^\mathrm{T}$ 换为自适应邻居图 $A_h$（式 12）；Fig.1 展示 MSRCV1 上相似性矩阵 | 按原文 |
| 等价性定理 | 213–231 / p4 | 定理：在 $H^{*\mathrm{T}}H^*=I_k$、$F=Y(Y^\mathrm{T}Y)^{-1/2}$ 下，最大化 $\mathrm{Tr}(H^{*\mathrm{T}}A^*F)$ 与式 (12) 概念等价；SVD $A^*=U_aS_aU_a^\mathrm{T}$ + Cauchy–Schwarz，上界 $\frac12[\sum_{i=1}^ks_i+\mathrm{Tr}(F^\mathrm{T}A^*F)]$，等号于 $H^*=F$（式 14） | 按原文，笔记标注“概念等价” |
| 多视图统一图 | 238–258 / p4 | $A^*=(1-\lambda)\sum_v a_vA_x^{(v)}+\lambda\sum_v b_vA_h^{(v)}$，$\sum a_v^2=\sum b_v^2=1$（式 15–16）；$a_v,b_v$ 分别加权两类图 | 按原文 |
| Y 更新 | 265–300 / p5 | $G=A^{*\mathrm{T}}H^*$；增量 $d_{ic}$（式 20）；$y_{ic}=\langle\arg\max_c d_{ic}\rangle$（式 21）；每轮只更新 $Y$ 一次 | 按原文 |
| H* / a / b 更新 | 302–342 / p5 | $H^*=U_mV_m^\mathrm{T}$（SVD of $M=A^*Y(Y^\mathrm{T}Y)^{-1/2}$，式 22–24）；$a_v=h_v/\sqrt{\sum h_v^2}$（式 25–26）；$b_v=g_v/\sqrt{\sum g_v^2}$（式 27–28） | 按原文 |
| 初始化与复杂度 | 373–396 / p6 | 拼接特征→自适应邻居图 $S_c$→谱嵌入初始化 $H^*$→k 均值初始化 $Y$；复杂度 $O(nkt+nk^2t+Vn^2+Vn^2k)$；目标以 $A^*$ 前 $k$ 大特征值和为上界 | 严格收敛证明未给出，笔记据实说明 |
| 数据集 | 404–412 / p6 | MSRCV1 210/7/5；LGG 267/3/4；100leaves 1600/100/3；ORL 400/40/3；handwritten 2000/10/6；sence-15 4485/15/3（原文拼作 sence） | 保留原文拼写 |
| 对比方法与设置 | 417–436 / p6 | 12 方法；特征缩放 [0,1]；k=15 邻居；$\lambda\in[0:0.05:1]$；20 次重复；七指标；MATLAB R2020a / Ubuntu 20.04 / i7-7700 3.6GHz / 32GB | 按原文 |
| 表 I 主结果 | 441–555 / p7–8 | Ours ACC：0.9095/0.9625/0.9944/0.8575/0.9805/0.4845；正文称 sence-15 上 ACC/NMI 比次优高约 1.13/0.8 pp | **差异**：表中 sence-15 NMI Ours 0.5254 vs CGD 0.4996 ≈ +2.58 pp，非正文所述 0.8 pp；笔记如实并列正文叙述与表中数值，标注待核 |
| 表 II 运行时间 | 557–583 / p9 | Ours ACC/时间：0.9095/0.3395、0.9625/0.8105、0.9944/10.1792、0.8575/0.8514、0.9805/19.0913、0.4845/100.2653；作者称可观时间代价换最佳性能 | 按原文 |
| 表 III 消融 | 588–636 / p9–10 | wo-O / wo-$A_h$ / wo-$A_x$ / full；例 MSRCV1 ACC 0.7826/0.8714/0.8762/0.9095；LGG wo-$A_h$ 0.7865 vs full 0.9625 | 按原文 |
| 参数敏感性与收敛 | 641–657 / p10 | $\lambda=0,1$ 时 $A^*$ 退化为原始图或嵌入内积，性能下降；Fig.3 目标值数次迭代内收敛 | 按原文 |
| 结论与局限 | 659–664 / p10 | 更优聚类结果但需可观运行时间；$\lambda$ 需调优；仅简单利用预计算图；未来整合自适应图学习 | 按原文 |

## 选用素材（note_images/ 与 images/）

- `note_images/table1-part1.png`：表 I 第 1 部分（p7，bbox 22,42–542,740），含 MSRCV1/LGG/100leaves/ORL/handwritten 五组 13 行 × 7 指标与表头。
- `note_images/table1-part2.png`：表 I 续（p8，bbox 22,44–542,277），含 sence-15 组与加粗/下划线说明。
- `note_images/table2.png`：表 II（p9，bbox 22,42–545,234），六数据集 ACC 与平均 CPU 时间。
- `note_images/table3.png`：表 III（p9，bbox 22,397–542,742），六数据集消融结果。
- `images/fig1.png`：Fig.1 MSRCV1 相似性矩阵对比（p4）。
- `images/fig2.png`：Fig.2 六数据集参数敏感性 ACC/NMI/Purity（p10）。
- `images/fig3.png`：Fig.3 六数据集收敛曲线（p10，caption-anchored 回退裁剪，未做视觉复核）。

裁剪坐标依据：对原 PDF 页用 PyMuPDF `get_text('dict')` 读取各文本块 bbox，确认表头、全部数据行与脚注均落在选定矩形内；缩放 scale=3 导出 PNG。资产哈希与源 PDF 哈希见 `note_images/assets.json`。

## 笔记插入点

- 表 I 两部分 → 五、2 主聚类结果；表 II → 五、3 运行时间；表 III → 五、4 消融。
- 图 1 → 四、1.2 从图割到统一图；图 2 → 五、5 参数敏感性；图 3 → 五、5 收敛性。

## 事实核查备注

- 表 I–III 数值单元格来自原 PDF 文本层（非位图），已逐格转录进译文的可编辑 LaTeX 表格；笔记只引用与原文表格一致的关键值，未臆测。
- 正文与表格在 sence-15 NMI 增益上存在不一致（0.8 pp vs 约 2.58 pp），按“不篡改原文”原则并列记录，未替作者修正。
- 图 3 的裁剪采用 caption 锚定回退矩形，未经视觉复核（本机无可用视觉模型）；如发现画面不完整，可按 `images/_inspection.html` 中的坐标重裁。
- 笔记只覆盖论文方法、可追溯推导与作者报告的实验，不含复现计划、训练日志或个人评价。
