# 证据台账：基于双重相关性引导的锚学习可扩展不完整多视图聚类

原文：He, Zhang, Zhu, *Dual-Correlation-Guided Anchor Learning for Scalable Incomplete Multi-View Clustering*, IEEE TNNLS 36(9):17336–17349, 2025. DOI 10.1109/TNNLS.2025.3562297。
源文件：论文本级 `Dual-Correlation-Guided_Anchor_Learning_for_Scalable_Incomplete_Multi-View_Clustering.pdf`（IEEE 官方版），SHA-256 见 `note_images/assets.json`（若无可由证书脚本补记）。文本 `raw.txt` 页码为 1-based。

## 证据—事实—差异表

| 段落/命题 | 原文位置（raw.txt 行 / PDF 页） | 原文事实 | 差异与处理 |
|---|---|---|---|
| 摘要与贡献 | 11–30 / p1 | A3B 锚作为信息瓶颈压缩冗余；IAC 对齐锚空间统一视图特有/视图不变知识；线性复杂度 | 译文中“双重相关性”对应 intra-view 与 inter-view 两类相关性，按原文表述 |
| 一致性 vs 多样性（定义 1/2） | 约 130–190 / p3–4 | coherence 源自公共 H 的投影，versatility 为无法由 H 投影覆盖的残差；二者互斥 | 按原文“mutually exclusive”直译，未扩展解释 |
| A3B 目标与 IB 下界 | 约 200–280 / p4–5 | R_IB=Σ_p[I(A_p;Z)−αI(A_p;X^p)]；定理 1 给出下界 J；蒙特卡洛近似 + 重参数 → L_enc | 定理 1 证明在补充材料，正文未给，笔记明确标注 |
| 编码损失 eq(16)→(18) | 约 470–490 / p6–7 | L_enc=Σ_p‖(X^p−A_pZ)W^p‖_F²+β‖Z‖_F², A_p^T A_p=I；闭式 Z=(Σ_p(A_p^T X^p)⊙Λ^p)⊙Λ̃ | W^p 为观测指示，缺失位置填 0，按原文 |
| IAC eq(14) | 约 460–470 / p6 | A_p=(1−γ)H^p Ȳ+γR_p H̄ Y^p；γ=0.5 固定；正交约束 | 按原文固定 γ=0.5 的实验设定记录 |
| 全目标 eq(15) | 约 490–500 / p6 | min Σ_p[‖(X^p−A_pZ)W^p‖²+α‖A_p−(1−γ)H^pȲ−γR_pH̄Y^p‖²]+β‖Z‖² | 译 eq:c15，笔记按原文编号 |
| 交替优化 eq(16)–(30) | 约 470–600 / p6–7 | Z、A_p、H^p、Ȳ、H̄、Y^p、R_p 子问题均以 SVD/闭式更新；定理 2 argmax tr(Q^T U)=S V^T | 定理 2 推导为原文给出的已知结果，笔记注明“引理引用” |
| 复杂度 | 约 610–640 / p8 | 时间对 n 线性；空间 O(n(d_p+k)+k(d_p+k̄+k_p)+d_pk_p+dk̄+d_pd) | 与原文一致 |
| 数据集 Table I | p7（位图） | BBCSport/Caltech101-20/Cifar10/MNIST/MSRC/NGs/Wiki | 表格为位图，数值单元格无法抽取；用原表截图 original-table-1.png，笔记只述数据集名称 |
| 主实验 Table II + 图 2–5 | p8–9（位图表格 + 曲线） | 九个缺失率平均；11 对比方法；BBCSport 上 DCGA 较次优 ACC/NMI/Purity/F-score 高 0.0474/0.0797/0.0423/0.0592；NGs ACC 0.9780→0.8740 vs CAMVC 0.9160→0.3900（MR 0.1→0.9） | Table II 数值为位图 → 用 original-table-2.png；正文文字中的两个具体差值来自作者叙述，笔记逐字引用 |
| 对比方法分组 | 约 660–690 / p10 | BSV；平方复杂度 MKKM-IK-MKC/GIMC FLSD/EEIMC/SCSL；锚类 FIMVC-VIA/AIMSC/FastMICE/AWMVC/FDACGF/CAMVC | “EEIMVC”在 p11 出现为笔误，统一为 EEIMC，笔记标注 |
| 运行环境/指标 | 约 690–700 / p10 | Intel i7-10700 @2.90GHz，64GB RAM，MATLAB R2021a；ACC/NMI/Purity/F-score；MR 0.1–0.9 | 按原文 |
| 运行时间 Table III | p10（位图表格） | DCGA 比 BSV 在 Cifar10 快 2.32×、MNIST 快 5.86×；两个最大数据集最快，其余进前三；平均运行时间最短 | 表格位图 → original-table-3.png；倍数来自正文文字 |
| 参数分析 | 约 700–770 / p11–12 | α,β∈[0.001,1]（MSRC）/[0.001,10]（其余）波动小；过大削弱 Z 项；γ 峰值依数据集而异、固定 0.5 即可；k,k̄,k_p∈{c,2c,3c,4c,5c}；小锚集足够（IB） | 按原文 |
| 可视化 fig10 / 收敛 fig11 | 约 770–810 / p12 | BBCSport t-SNE：DCGA 分开红/蓝/绿簇，紫/黄重叠；目标函数十次迭代内骤降趋稳、ACC 骤升 | 用 images/fig10.png、fig11.png；收敛理论在补充材料 |
| 结论 | 约 820–840 / p12–13 | A3B 冗余压缩得到稳定代表锚；IAC 融合视图特有/不变知识平衡一致性/多样性；7 数据集 11 方法验证 | 按原文 |

## 选用素材（note_images/ 与 images/）

- `note_images/original-table-1.png`：Table I 数据集描述（p7）。
- `note_images/original-table-2.png`：Table II 七数据集主结果（p8）。
- `note_images/original-table-3.png`：Table III 运行时间对比（p10）。
- `images/fig1.png`：框架与双相关性示意（p2）。
- `images/fig2.png`–`fig5.png`：ACC/NMI/Purity/F-score 随缺失率变化（p8–9）。
- `images/fig6.png`–`fig9.png`：参数 α、β、γ、k、k̄、k_p 敏感性（p10–12）。
- `images/fig10.png`：BBCSport t-SNE 可视化（p12）。
- `images/fig11.png`：目标函数与 ACC 随迭代变化（p12）。

## 笔记插入点

- 表 I → 五、实验与结果分析 / 数据集段；表 II → 主结果段；表 III → 运行时间段。
- 图 1 → 四、具体算法 / 模型；图 2–5 → 五 / 主结果；图 6–9 → 五 / 参数分析；图 10–11 → 五 / 可视化与收敛。

## 事实核查备注

- 数值单元格为位图无法转录，笔记对 Table II/III 仅引用作者正文明确写出的差值和倍数，不臆测表中具体数值。
- “EEIMVC”为原文 p11 笔误，规范为 EEIMC。
- 定理 1 与收敛的理论证明在补充材料，本 PDF（正文）不完整包含，笔记据此标注而不补写证明。
