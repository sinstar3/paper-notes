# 证据台账（S0）

- 论文：Generalized Incomplete Multiview Clustering With Flexible Locality Structure Diffusion（GIMC_FLSD）
- 核实中文题目：基于灵活局部结构扩散的广义不完整多视图聚类
- 源 PDF：`../Generalized_Incomplete_Multiview_Clustering_With_Flexible_Locality_Structure_Diffusion.pdf`，14 页，IEEE TCYB vol.51 no.1, January 2021, pp.101–114；DOI 10.1109/TCYB.2020.2987164。
- 已核对译文：`../基于灵活局部结构扩散的广义不完整多视图聚类.tex`（首行 % !TEX program = xelatex）。
- 建立日期：2026-12-05（Asia/Shanghai）。台账只服务本论文，不改动 tex 与其他论文/代码/数据。

## 发表版本核实

- IEEE Xplore 授权版（页眉含 IEEE TRANSACTIONS ON CYBERNETICS, VOL. 51, NO. 1, JANUARY 2021；DOI 10.1109/TCYB.2020.2987164）。无版本差异；笔记按此版本解读。

## 计划段落 / 问题 / 原始方程·表·页 / 事实 / 未决差异

### P1 动机与局限（引言 p.1–3）
- 问题：IMC 的两处核心困难与现有方法局限？
- 事实：现有多视图学习默认数据完整观测，实际中常出现视图缺失；缺失率高时视图间配对（互补）信息严重不足；不同视图可用实例数与真实簇数可能失衡（判别信息不平衡）。现有方法局限：(1) 未在共识表示学习中充分利用局部几何信息；(2) 同等对待所有视图，忽略不平衡判别信息。PVC/IMG/PMSC/IMC_GRMF 只能处理"部分样本全视图、其余单视图"的特殊情形；MIC/OMVC 高缺失率下性能无保证；DAIMC 需对齐基矩阵；IMG/PMSC 复杂度高。
- 未决差异：无。

### P2 三级模型与统一目标（第 III 章 p.3–6）
- 问题：三个子部分如何建模并整合？
- 事实：
  - 个体表示学习：式(4) `min Σ_k ‖X^(k)−P^(k)U^(k)‖_F² + λ1 Σ_k ‖P^(k)‖_1, s.t. U^(k)U^(k)T=I`；式(5) 把图嵌入进重构项 `Σ_k Σ_j Σ_i ‖x_i^(k)−p_j^(k)U^(k)‖² w_ij^(k) + λ1Σ_k‖P^(k)‖_1`，无额外图正则参数；式(6) 二值最近邻图。
  - 共识表示学习：式(7) `min_{P*} Σ_k ‖P^(k)−G^(k)P*‖_F²`；式(8) 索引矩阵 G^(k) 按完整先验把缺失实例的条目从 P* 中移除。
  - 自适应加权：式(9) `min_{μ^(k)} Σ_k (μ^(k))^r Υ^(k), s.t. 0≤μ^(k)≤1, Σ_k μ^(k)=1`，r 控制权重平滑。
  - 统一目标：式(10) `Σ_k (μ^(k))^r (Σ_ij ‖x_i^(k)−p_j^(k)U^(k)‖² w_ij^(k) + λ1‖P^(k)‖_1 + λ2‖P^(k)−G^(k)P*‖_F²)`。
  - 注 1–4：灵活处理各种不完整情形；图正则与表示学习统一、无额外参数；自适应平衡视图；正交约束使基矩阵可当投影，支持样本外推断 `p_y = Σ_k y^(k)U^(k)T / l`。
- 未决差异：无。

### P3 ADMM/交替优化求解（第 III-E 节 p.6–7）
- 问题：四变量如何更新？
- 事实：式(11) 引入 Θ^(k) 对角矩阵（θ_ii=Σ_j w_ij）。U 步：式(12) 最大化 Tr(X^(k)T W^(k) P^(k) U^(k))，式(13) `U^(k)=A^(k)B^(k)T`（SVD 左右奇异矩阵）。P 步：式(14)–(17) 转化为逐行收缩，`p_i^(k)=S_{λ1/(2e_ii^(k))}(f_i^(k))`（式18），`F^(k)=W^(k)T X^(k) U^(k)T + λ2 G^(k) P*`，`E^(k)=Θ^(k)+λ2 I=H^(k)H^(k)`。P* 步：式(19)–(21) `P* = (Σ_k (μ^(k))^r G^(k)T G^(k))^{-1} Σ_k (μ^(k))^r G^(k)T P^(k)`。μ 步：式(22)–(23) `μ^(k) = (Υ^(k))^{1/(1−r)} / Σ_j (Υ^(j))^{1/(1−r)}`。算法 1 依次更新 U^(k)、P^(k)、P*、μ。
- 未决差异：无。

### P4 理论分析（第 IV 章 p.7–8）
- 问题：复杂度、收敛性、与基线关系？
- 事实：复杂度 U 步 O(Σ_k m_k d²)，其余可忽略，总 O(τ Σ_k m_k d²)。定理 1：交替更新使目标函数单调下降（式24 不等式链），结合目标有下界得收敛。与 PVC/GPMVC/MIC/DAIMC 的关系：我们是唯一同时考虑视图不平衡与局部几何信息、且图无额外参数的方法；样本外推断能力是相对常规不完整方法的优势。
- 未决差异：无。

### P5 实验设计（第 V-A 节 p.8–9，表 I 在 p.8）
- 问题：数据、对比、指标、不完整构造？
- 事实：9 个对比方法：PVC、GPMVC、IMG、MIC、DAIMC、OMVC、BSV、Concat、IMC_GRMF。7 数据集：Handwritten（2000 样本，取 2 视图：240 像素平均特征 + 76 维傅里叶系数）、Cornell（195 文档/5 类：内容 1703 词 + 引文 195 维）、Washington（230 文档/5 类：内容 1703 词 + 引文 230 维）、Cora（2708 文档/7 类：内容 2708 词 + 引文 1433 维）、BBCSport（116 文档/5 类/4 视图）、3Sources（169 文章/6 主题/3 视图）、Caltech7（1474 样本/7 类/6 视图：Gabor、wavelet moments、Cenhist、Hog、Gist、LBP）。特殊不完整构造：Handwritten/Cornell/Washington/Cora 取 p% 配对样本（p∈{30,50,70,90}），其余单视图；任意不完整构造：BBCSport/3Sources/Caltech7 每视图随机移除 p% 实例（p∈{10,30,50}）。指标 ACC/NMI/purity，15 次随机不完整分组取均值。
- 未决差异：无。

### P6 主结果（表 II p.9、表 III p.10）
- 问题：所提方法相对基线差异与反例？
- 事实：所提方法始终最佳。BBCSport 上相对次优 DAIMC 提升约 15% ACC、16% NMI、15% purity。Handwritten 上 GPMVC/DAIMC/GIMC_FLSD 显著优于 PVC/MIC/OMVC；Washington 上 IMG/IMC_GRMF/所提方法显著更优。Cornell/Cora 70% 配对率下所提方法 ACC 比 IMC_GRMF 高约 3%（两视图特征维数悬殊 → 自适应加权有效）。90% 配对率远好于 30%；50% 缺失率远差于 10%（互补信息减少 → 性能下降）。MIC/OMVC/DAIMC 标准差较大（BBCSport/3Sources 上 DAIMC ACC 标准差 >8%），所提方法标准差相对较低、对不同不完整情形更鲁棒。
- 图 2（p.9）：Caltech7 上不同缺失率的视图权重 μ^(k)，特征维数最多的第四视图权重最小，避免单视图主导训练。
- 未决差异：表格数值为矢量图形、无提取文本 → 只嵌原表截图，不抄数值；文字结论（作者段落）保留。

### P7 复杂度/参数/收敛（第 V-C–E 节 p.10–12，表 IV p.11，图 3–6）
- 问题：时间、参数选择、收敛？
- 事实：运行时间平台 Win10/MATLAB 2015a/i7-7700/32GB；IMG 复杂度最高约 O(n³)，不适合大规模；所提方法快于 IMG 与 MIC（Caltech7 上远快于 MIC）。参数 λ1∈{0.001,0.01,0.1,1,10,100}，λ2∈{1,10,100,1000,10000}；最佳组合：Handwritten 约 (10,1000)、Washington (1,10)、BBCSport (0.1,100)、3Sources (1,10)，较大 λ2 有利。r：Handwritten 不敏感，Washington/BBCSport [2,9]、3Sources [2,5]，候选 [2,9]。最近邻数：Handwritten [17,25]、Washington [9,15]、BBCSport/3Sources [5,9]；每类样本多的数据集适合较大最近邻数。收敛：约 90、40、40、10 次迭代在四个数据集上达稳定，ACC 同步上升至稳定。
- 未决差异：无。

## 选定图表、所测设计、插入点、理由

| 资产 | 类型/来源页 | 所测设计 | 插入点 | 理由 |
|---|---|---|---|---|
| `images/fig1.png` | 图 1 / p.4 | GIMC_FLSD 总体框架 | 一、主要研究内容 | 一张图概括三级结构 |
| `images/original-table-1.png` | 表 I / p.8 | 七个基准数据集描述 | 五、实验设置 | 数据集信息完整表头 |
| `images/original-table-2.png` | 表 II / p.9 | Handwritten/Cornell/Washington/Cora 不同配对率六指标（实为 ACC/NMI/purity 均值±std） | 五、主结果 | 主实验之一 |
| `images/original-table-3.png` | 表 III / p.10 | BBCSport/3Sources/Caltech7 不同缺失率 | 五、主结果 | 主实验之二 |
| `images/original-table-4.png` | 表 IV / p.11 | 各方法运行时间 | 五、复杂度 | 效率证据 |
| `images/fig2.png` | 图 2 / p.9 | Caltech7 视图权重 μ^(k) | 五、主结果 | 自适应加权可视化证据 |
| `images/fig3.png` | 图 3 / p.11 | λ1/λ2 敏感性 | 五、参数分析 | 参数选择依据 |
| `images/fig4.png` | 图 4 / p.11 | 尺度 r 敏感性 | 五、参数分析 | 同上 |
| `images/fig5.png` | 图 5 / p.12 | 最近邻数敏感性 | 五、参数分析 | 同上 |
| `images/fig6.png` | 图 6 / p.12 | 目标值与 ACC 随迭代 | 五、收敛 | 数值收敛证据 |

## 裁剪与核验说明

- 工具：`render_figures.py --auto`（6 图）+ 自写 PyMuPDF 脚本按文本坐标裁剪 4 张表（`images/assets.json` 记录源哈希、bbox、尺寸、哈希，表题文字命中均 True）。
- 表 bbox（PDF 点，1-based 页）：表 I p.8 `(312,50,563,178)`；表 II p.9 `(49,50,563,400)`；表 III p.10 `(49,50,563,308)`；表 IV p.11 `(49,50,563,429)`。表题与完整表头均落在矩形内。
- 未做像素级视觉核验：本环境 `describe_image`/`modlens` 不可用（无视觉输入），表格与插图仅经坐标与尺寸核验。此限制在审阅记录中再次说明，不写「待确认」占位符。
- 表格数值为矢量图形、无提取文本 → 只嵌原表截图，不凭空编造；正文只引用作者文字结论与表中可见的整体趋势。

## 开放问题 / 未决事项

- 表 II/III 的逐格数值无提取文本，笔记只嵌截图并引用作者文字结论，不逐格抄录；人工审阅时可核对截图清晰度。
- 图 2–图 6 的英文子图标签 (a)(b)(c)(d) 保留原样。
- 视觉未核验（见上）。
