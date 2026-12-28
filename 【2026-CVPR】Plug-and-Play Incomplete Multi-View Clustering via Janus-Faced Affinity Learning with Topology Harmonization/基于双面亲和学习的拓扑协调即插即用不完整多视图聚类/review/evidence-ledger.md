# 证据账本 / Evidence Ledger — PJFTH

## 元数据（已核实）

| 项目 | 内容 |
|---|---|
| 原文题目 | Plug-and-Play Incomplete Multi-View Clustering via Janus-Faced Affinity Learning with Topology Harmonization |
| 中文题目（四处一致） | 基于双面亲和学习的拓扑协调即插即用不完整多视图聚类 |
| 作者 | Shengju Yu¹, Suyuan Liu¹, Wenhao Shao², Siwei Wang³*, Ke Liang¹, Xihong Yang¹, Tiejun Li¹*, Xinwang Liu¹*（* 通讯作者） |
| 单位 | ¹ 国防科技大学（NUDT）；² 广西大学；³ 智能博弈与决策实验室 |
| 会议 / Venue | CVPR 2026（CVPR 2026 Open Access 主会论文，10 页正文） |
| 发表日期 | 2026-06-01 |
| DOI | 无。各学术索引（OpenAlex / Crossref / Semantic Scholar）未检索到 DOI；以 CVPR 2026 官方开放获取页面为准 |
| 官方来源 | https://openaccess.thecvf.com/content/CVPR2026/html/Yu_Plug-and-Play_Incomplete_Multi-View_Clustering_via_Janus-Faced_Affinity_Learning_with_Topology_CVPR_2026_paper.html |
| OA PDF | https://openaccess.thecvf.com/content/CVPR2026/papers/Yu_Plug-and-Play_Incomplete_Multi-View_Clustering_via_Janus-Faced_Affinity_Learning_with_Topology_CVPR_2026_paper.pdf |
| Canonical ID | OpenAlex W7241859626 |
| 方法简称 | PJFTH（Plug-and-play Janus-Faced affinity learning with Topology Harmonization） |
| 本地原文 PDF | `../Plug-and-Play Incomplete Multi-View Clustering via Janus-Faced Affinity Learning with Topology Harmonization.pdf`（10 页，SHA-256 见 `note_images/assets.json`） |
| 译文 tex | `基于双面亲和学习的拓扑协调即插即用不完整多视图聚类.tex`（48KB，全人工复审译稿，公式 \label{eq:cN}） |

来源核实：`scholarly_get`（OpenAlex 工作条目 W7241859626）返回标题、作者顺序、2026-06-01、CVPR 会议、OA 链接均与本地原文 PDF 首页一致。无 DOI，与 `review/translation-review.md` 记录一致。

## 数据流追溯（对象 / 目标 / 步骤输入输出）

- 数据：`{D_v ∈ R^{d_v×n}}_{v=1}^V`，n 个样本、V 个视图；索引向量 `m_v`，指示矩阵 `E_v ∈ R^{n×n_v}`；`D_v E_v` 为视图 v 的可用样本。
- 式(1) 经典 IMVC：自表示 `W_v`、`W`，融合 `ψ`，谱划分得标签；三次方开销。
- 式(2) 锚点共识：锚 `C_v (d_v×m)`、共识亲和 `H (m×n)`；二部图降开销。
- 式(3) 视图独有伪影：每视图伪影矩阵 `H_v (m×n)` 与平衡因子 `θ_v ∈ [0,1]`；"独有—共识"交互即 `θ_v C_v Q_v H E_v + (θ_v−1) C_v H_v E_v`。
- 式(4) 拓扑协调：置换矩阵 `Q_v (m×m)`，单次编码约束（每行每列恰一个 1）同步跨视图锚点顺序且保持锚值。
- 式(5) 整体目标：每项乘以 `β_v²`，`β≥0, βᵀ1=1`，正交约束 `C_vᵀC_v=I_m`。
- 六步交替更新（Alg.1）：C_v→Q_v→H→H_v→θ_v→β_v→收敛→对 H 谱聚类。
- 复杂度降低核心恒等式：`E_vE_vᵀ` 为对角；`D_vE_vE_vᵀ = D_v⊙B_v`，`H_vE_vE_vᵀ = H_v⊙G_v`，`HE_vE_vᵀ = H⊙G_v`，把近 O(n²) 项降为 O(n)。

## 公式清单（保留原编号，笔记用 \tag{N}）

| 公式 | 主题 | 作用 |
|---|---|---|
| (1) | 经典自表示 IMVC | 引出三次方开销与融合扭曲 |
| (2) | 锚点共识学习 | 二部亲和，降开销 |
| (3) | 视图独有伪影学习 | 引入 H_v、θ_v |
| (4) | 拓扑协调 | 引入 Q_v 单次编码置换 |
| (5) | 统一目标 | β_v 加权、正交约束 |
| (6)(7) | C_v 子问题 | SVD 闭式解 C_v=UVᵀ |
| (8)–(11) | Q_v 子问题 | 向量化二进制规划，降为 O(n) |
| (12)–(19) | H 子问题 | 列和约束，闭式投影 (18) 或线性规划 (19) |
| (20)–(22) | H_v 子问题 | 同理闭式 (22) 或线性规划 |
| (23)–(26) | θ_v 子问题 | 二次剪裁到 [0,1] (26) |
| (27)(28) | β_v 子问题 | 柯西不等式闭式 |

## 图表定位（原 PDF 页码为 1-based，bbox 为显示页 PDF 点，scale=3 裁图）

| 资产 | 原页码 | bbox | 设计检验 / 用途 | 插入点 |
|---|---|---|---|---|
| Table 1 聚类结果对比 | 7 | (55,70,556,490) 跨栏完整页宽 | 六数据集×三缺失率×ACC/PUR/FSC，含 NH 与 `--` 缺报项 | §5.2 性能对比 |
| Table 2 数据集详情 | 7 | (313,502,556,600) | 数据集样本/视图/维度/簇数 | §5.1 实验设置 |
| Table 3 消融研究 | 8 | (58,341,295,456) | OVAL/OTH/Ours 组件贡献 | §5.4 消融 |
| Figure 1 方法总览 | 2 | 复用译文 images/fig1.png (2032×988) | 双面学习+拓扑协调+共识+聚类流水线 | §4.1 模型 |
| Figure 2 运行时间 | 8 | 复用译文 images/fig2.png (1992×432) | 各数据集运行时间对比 | §5.3 资源开销 |
| Figure 3 内存开销 | 8 | 复用译文 images/fig3.png (960×432) | (a) NUSCENE/(b) NUJECTEN 内存对比 | §5.3 资源开销 |
| Figure 4 损失演化 | 8 | 复用译文 images/fig4.png (960×432) | (a) NUSCENE/(b) NUJECTEN 目标值下降 | §5.5 收敛性 |

裁图核对：pymupdf `get_text(clip=Rect)` 确认各表 caption、表头、全部行（至 Ours 行）均在框内；ink 比例 T1=0.1147、T2=0.1098、T3=0.1485；Table 1 的 `--` 缺报项在原文即为 `--`，照录。

## 关键数值事实（引自原表，供笔记核对）

- 缺失率：30%、60%、80%；指标 ACC / PUR / FSC；NH=比较方法超参数个数，PJFTH 为 0。
- ORLR 30%：Ours ACC 57.13，次优 IVCBG 51.79（差 5.34）；ORLR 60%：Ours 52.31，次优 LRIVC 35.83。
- YOUBESEL 30%：Ours ACC 18.16，次优 IVCBG 16.89；YOUBESEL 60%：Ours 18.67，次优 OSIMC 13.34；YOUBESEL 80%：Ours 17.38，次优 OSIMC 15.24。
- WASHING 30%：Ours ACC 53.91 略高于 OSIMC 53.48；但 PUR 59.52 低于 OSIMC 61.61，FSC 49.81 高于 OSIMC 44.83。
- NUSCENE 30%：Ours ACC 14.02 / FSC 11.66 为最优，PUR 30.12 低于 AGIMC 31.43、LSIVC 33.90。
- NUSWDBJ 与 YOUBESEL：HCMSC、LSIVC、LRIVC、AGIMC、GRIMC、UIMC、USETL、HCLGL 为 `--`（不可运行），PJFTH 全部给出结果。
- 消融（60% 设置对应主表）：WASHING ACC OVAL 50.35 / OTH 50.43 / Ours 52.91；ORLR 51.45 / 51.59 / 52.31；NUSCENE 13.51 / 13.12 / 13.87；NUJECTEN 23.22 / 23.68 / 24.33；NUSWDBJ 11.60 / 11.15 / 12.53；YOUBESEL 17.96 / 18.21 / 18.67。
- 次优情形作者自述原因：先形成谱嵌入再划分，而非直接输出离散标签（原文 §4.2，补充材料第 5 节不在源文件）。

## 原文疑点（照录 translation-review.md，笔记涉及处照录，不擅自修正）

1. 双栏 PDF 按页抽取造成左右栏与公式行交错（尤其第 3 页式(4) 约束行错序）；以分栏文本为准。
2. Table 1 中 `--` 为原文缺报项，照录为 `--`。
3. 正文引用"补充材料第 5 节"等，但源文件仅 10 页主文，补充材料不在源文件内。
4. Fig.3/Fig.4 子图 (a)/(b) 与刻度为矢量文本层，`get_text(clip)` 读不全，裁图以 ink 比例与位置核对。
5. 无 DOI，以 CVPR 2026 OA 页面与原文首页核实。
6. 式(4) 约束 `Q_vᵀ1_m=1_m`、`Q_v1_m=1_m`、`Q_v∈{0,1}` 系据分栏重抽文本按语义还原，raw.txt 顺序错乱。

## 未核实 / 边界

- 补充材料不在源文件内，相关论述仅照录作者原文指向，不展开。
- 数值细节以原图/原表为准；矢量文本层读不全处按 ink 比例与位置核对，不臆测具体刻度值。
- 复现计划、训练记录、个人判断不写入笔记（governance.md）。
