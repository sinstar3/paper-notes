# AARLMC 解读笔记 · 证据台账

> 记录 S0（元数据/公式/页码 bbox/数值）核验结果。笔记为独立解读任务，译文 tex 未修改；所有台账项均来自已核实译文与原 PDF。

## 1. 元数据（S0，直接采用已核实值）

| 项 | 值 |
| --- | --- |
| 中文题目 | 面向多视图聚类的锚点感知表示学习（文件名 / front matter title / h1 / HTML title / HTML h1 一致） |
| 原题 | Anchor-Aware Representation Learning for Multi-view Clustering |
| 作者 | Haotian Zhang, Wei Guo, Ruiyin Liu, Qiang Yang, Xuefei Xiao, Jilin Li, Gang Lei, Gang Chen |
| 出处 | Neurocomputing 656 (2025) 131441，2025-09-02 在线发表 |
| DOI | 10.1016/j.neucom.2025.131441 |
| 方法名 | AARLMC（Anchor-Aware Representation Learning for Multi-view Clustering） |
| 原 PDF | 19 页，SHA-256 `dc918e1bd0c4d35abb3aa4ac707f37101aff02b2bf049326fbee53a72561132a` |
| 中文译文 tex | 24 页 PDF，58 个编号公式，18 个可编辑表格，70 条参考文献；check_tex 全绿 |

## 2. 公式台账（以译文 tex 为准）

- 译文 tex 中公式以 `\begin{equation}\label{eq:cN}\tag{N}\fitmath{...}\end{equation}` 形式登记；本次用正则提取至 `_eqbank.json`，剥离 `\fitmath{}` 外壳后按原编号写入笔记。
- 式(7) 与式(8) 各由 2 个 equation 环境共享同一 `\tag`（译文中分段排版），笔记中合并为单个 `$$…\tag{N}$$` 块；合并符为 `\\quad`。
- 编号覆盖：1–58，共 58 个独立编号（60 个 equation 环境），笔记中 58 个 `\tag{N}` 全部齐全、无缺号、无重复。
- 行内符号用 \(…\)，独立公式用 $$…$$ + `\tag{N}`，未使用 `\cite{}` / `\ref{}`（S2 扫描为 0 处残留）。

## 3. 原 PDF 表格裁图台账（页码 + bbox）

裁图清单 `images/orig-crops-manifest.json`（SHA-256 16 位前缀校验）；均为跨栏表，bbox 取完整页宽（30–570），先查横跨度再裁，裁后用 `get_text(clip)` 核对表头/数值/表注齐全、ink 比例正常。

| 表 | 原 PDF 页 | bbox (pt) | 尺寸 (px) | sha256 前16 | 内容 |
| --- | --- | --- | --- | --- | --- |
| Table 3 | 8 | [30,52,290,175] | 780×369 | 5b2e21062ca988d5 | 各子问题时间/空间复杂度 |
| Table 4 | 8 | [305,52,565,612] | 780×1680 | fd7ad26e97495f9b | 数据集汇总 |
| Table 5 | 9 | [55,52,265,198] | 630×438 | 7a91d41855b1c52f | 各数据集参数设置（α/γ/m） |
| Table 6 | 9 | [30,448,570,745] | 1620×891 | f52e4069993d4d30 | YaleA / Yale 结果 |
| Table 7 | 10 | [30,52,570,345] | 1620×879 | bb3a702d904c8129 | Dermatology / NGs 结果 |
| Table 8 | 10 | [30,348,570,642] | 1620×882 | 1a7b583613d4df99 | Prokaryotic / Wikipedia 结果 |
| Table 9 | 11 | [30,52,570,345] | 1620×879 | 06fc9c060634cda0 | Pascal / COIL20 结果 |
| Table 10 | 11 | [30,348,570,642] | 1620×882 | cb858ee000b22950 | 100leaves / ALOI 结果 |
| Table 11 | 12 | [30,52,570,345] | 1620×879 | 596ee15b9de1fbde | Cifar10 / Cifar100 结果 |
| Table 12 | 15 | [30,52,570,249] | 1620×591 | 94bf7cd75f5c33d6 | 消融实验结果 |

说明：原始裁图以 `images/_orig-table-*.png` 命名（临时 `_` 前缀），写入笔记前统一复制为 `images/orig-table-*.png`（去掉 `_`），S3 后清理临时文件。所有裁图均经 `read_image` 逐张目检，表头、数值、表注、编号齐全。

## 4. 关键数值台账（原 PDF 表格 + 译文核对）

均来自原 PDF 表格（文本层可读），与译文表格交叉一致。格式：方法 · 数据集 · 指标=均值±标准差（%）。

### 4.1 主实验 ACC（及关键 NMI/ARI）

| 数据集 | AARLMC ACC | 最强对比 | 备注 |
| --- | --- | --- | --- |
| YaleA | 85.22±0.79 | LMVC-MFCG 72.12±0.00（次优） | NMI=88.61±0.44，ARI=78.85±0.83 |
| Yale | 65.38±1.01 | MVCF 56.00±4.04（次优） | 全指标最优 |
| Dermatology | 92.73±0.01 | EOMSC-CA 89.94±0.00（次优） | NMI=88.01±0.02，Purity=92.73±0.01 |
| NGs | 85.47±0.02 | SEM 91.90±0.10（更优） | SEM NMI=78.68、ARI=81.02 亦更优；AARLMC 非最优 |
| Prokaryotic | 67.33±0.00 | MVSC-HFD 61.16±0.00（次优） | NMI=35.18±0.00，ARI=34.18±0.00 |
| Wikipedia | 59.23±0.27 | MVCC 59.74±0.42（ACC 更优） | AARLMC NMI=54.54±0.20、ARI=45.99±0.64 最优 |
| Pascal | 80.68±0.17 | DDMvC 77.89±0.00（次优） | NMI=76.78±0.16 |
| COIL20 | 72.68±0.47 | MVSC-HFD 62.71±0.00（次优） | NMI=80.15±0.29 最优 |
| 100leaves | 66.34±0.28 | SEM 68.50±0.61（ACC 更优） | AARLMC NMI=84.61±0.09 更优 |
| ALOI | 42.49±0.68 | 3AMVC 63.57±1.10（更优） | AARLMC 非最优 |
| Cifar10 | 96.68±0.00 | SEM 99.25±0.01（更优） | AARLMC 非最优 |
| Cifar100 | 95.80±0.46 | SEM 99.97±0.01（更优） | AARLMC NMI=98.99±0.16 |

### 4.2 消融（Table 12）

| 数据集 | Variant-1 ACC/NMI | Variant-2 ACC/NMI | AARLMC ACC/NMI |
| --- | --- | --- | --- |
| YaleA | 80.97 / 85.25 | 77.27 / 82.26 | 85.22 / 88.61 |
| Dermatology | 90.92 / 83.71 | 90.87 / 83.66 | 92.73 / 88.01 |
| 100leaves | 39.98 / 65.91 | 39.83 / 65.70 | 66.34 / 84.61 |

Variant-1：去除锚点自表示重构约束（γ=0）；Variant-2：Q^v=I（去增强锚点表示）。

### 4.3 参数（Table 5）

YaleA α80/γ17/m=3c；Yale α20/γ5/m=7c；Dermatology α40/γ1/m=4c；NGs α60/γ13/m=5c；Prokaryotic α90/γ13/m=4c；Wikipedia α50/γ3/m=4c；Pascal α20/γ13/m=6c；COIL20 α30/γ10/m=6c；100leaves α55/γ20/m=4c；ALOI α70/γ10/m=3c；Cifar10 α75/γ20/m=3c；Cifar100 α0.1/γ30/m=4c（量级异常，见疑点）。

### 4.4 数据集规模

YaleA/Yale 165/3 视图、Dermatology 358/2、NGs 500/3、Prokaryotic 551/3、Wikipedia 693/2、Pascal 900/2、COIL20 1440/3、100leaves 1600/4、ALOI 10800/3、Cifar10/100 各 50000/3。

### 4.5 其他实验

- 13 个基线：EMKMC/LKMSC/LMVC-MFCG/MVSC-HFD/LICGA/RAMCSF/UDBGL/3AMVC/EOMSC-CA/MVCC/MVCF/SEM/DDMvC，6 指标，10 次均值±std，“–”= 无效/超时。
- 雷达图 fig2、SRD 平均排名 fig3（AARLMC 第一）、t-SNE fig4（Dermatology）。
- 鲁棒性：10% 不耦合 Yale（fig5，有竞争力但非最优）；旋转（fig6/7，较优）。
- LUSC 应用（fig8）：337 样本，3 组学（基因表达 20531、甲基化 5000、miRNA 705），生存曲线 log-rank p<0.05 [70]。
- 噪声（fig9/10）：密度 [0.02,0.7]，完整模型各水平优于去噪变体。
- 参数敏感性（fig11/12）：30<α<100、10<γ<50、m=4c；运行时间 fig13 中等；收敛 fig14 约 30 次迭代稳定。
- 复杂度：总体 O(VN logN + Vd²m + Vm²N + V²dmN)，大 N 时近似 O(N)（Table 3）。

## 5. 原文疑点（6 条，照录不修正）

1. **算法 1 输入 β 未使用**：输入写 \(\{X^{(v)}\},\alpha,\beta,m\)，但 β 全文算法与定理中从未出现或定义；公式以 α,γ 为准。
2. **参考文献 53 著录残缺**：`Multi-View Clustering via Late Fusion Alignment Maximization., IJCAI, in, 2019, pp. 3778–3784.`（缺作者等字段）；译文式(21)–(22) 的 Procrustes 结果标注 [53]，照录。
3. **PDF 文本层公式乱码**：约 821 个 U+FFFD + 232 个私有区字符；58 个编号公式均由前序任务用 read_image 逐字转写，笔记公式以译文 tex 为准。
4. **Cifar100 α=0.1**：与其余数据集 20–90 差两个数量级；译文与 Table 5 一致，照录不改。
5. **参考文献连字符修复**：`an-chor`/`learn-ing` → `anchor`/`learning`（断词复原）。
6. **强调格式不可完全恢复**：加粗/下划线因文本层损坏无法完全复原；译文以可读文本为准。

## 6. 图/图注台账（译文 images/fig1–14）

fig1 框架；fig2 雷达图；fig3 SRD；fig4 t-SNE(Dermatology)；fig5 10% 不耦合 Yale；fig6/7 旋转 Yale；fig8 LUSC 生存曲线；fig9/10 离群噪声；fig11 α,γ 敏感性；fig12 m 敏感性；fig13 执行时间；fig14 收敛。笔记引用 fig1–5、fig7–8、fig10–14（共 12 张译文图 + 10 张原 PDF 表裁图 = 22 张）。
