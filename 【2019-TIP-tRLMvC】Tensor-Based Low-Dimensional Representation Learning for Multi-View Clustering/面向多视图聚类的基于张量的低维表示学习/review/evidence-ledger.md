# Evidence ledger — tRLMvC (IEEE TIP 2019)

## 来源与范围
- 原文 PDF：论文文件夹根部 `Tensor-Based Low-Dimensional Representation Learning for Multi-View Clustering.pdf`（16 页，US Letter 612×792 pt，页面 rot=0，显示页坐标即 PDF 点坐标）。
- 中文译文：`面向多视图聚类的基于张量的低维表示学习/面向多视图聚类的基于张量的低维表示学习.tex`（XeLaTeX 双栏，356 行）+ `assets/` + `references.tex` + `source_map.json`（186KB，逐块 bbox 映射，page_count=16）。
- 中文题目（核实，全文统一）：面向多视图聚类的基于张量的低维表示学习；作者 Miaomiao Cheng, Liping Jing, Michael K. Ng；IEEE TIP 2019；DOI 10.1109/TIP.2018.2877937（PDF 第 1 页 S012）。
- 本笔记不重译，仅解读；公式沿用译文 tex 的式号 (1)–(22)。

## S0 页/资产定位（页码为 PDF 一基页码）
| 资产 | PDF 页 | bbox / 说明 | 栏型 |
| --- | --- | --- | --- |
| Fig.1（张量表示框架） | p2 | caption x49–219 y191–199；插图约 y210–330 | 单栏 figure |
| Fig.2（tRLMvC 流程图） | p2 | caption x312–563 y222–230 | 单栏 figure（右栏） |
| Table I（符号表） | p4 | caption x159–190 y58–66；标题 y70–78 | 单栏 table（x≈36→277） |
| Table II（数据集描述） | p7 | caption x421–454 y58–66 | 单栏 table |
| Fig.3（BDGP 参数影响） | p9 | caption x78–531 y181–190 | 跨双栏 figure* |
| Fig.4（MSRC-v1 参数影响） | p9 | caption x75–535 y330–339 | 跨双栏 figure* |
| Table III（BDGP 13 方法） | p9 | caption x288–324 y354–362；标题 y366–374 | 跨双栏 table* |
| Fig.5（双视图 NMI 提升） | p10 | caption x49–300 y399–416 | 单栏 figure |
| Fig.6（Z 可视化） | p10 | caption x312–563 y341–367 | 单栏 figure |
| Table IV（NUS-WIDE-C5 13 方法） | p10 | caption x288–324 y58–66 | 跨双栏 table* |
| Table V（MSRC-v1 12 方法） | p11 | caption x289–323 y58–66 | 跨双栏 table* |
| Table VI（Scene 12 方法） | p11 | caption x288–324 y246–254 | 跨双栏 table* |
| Table VII（Yale 12 方法） | p11 | caption x287–325 y433–441 | 跨双栏 table* |
| Table VIII（Ext YaleB 12 方法） | p12 | caption x285–327 y58–66 | 跨双栏 table* |
| Table IX（COIL 12 方法） | p12 | caption x288–324 y246–254 | 跨双栏 table* |
| Table X（Caltech101-7 12 方法） | p12 | caption x64–548 y459–479 | 跨双栏 table* |
| Fig.7（六数据集 NMI 提升） | p13 | caption x49–300 y215–232 | 单栏 figure |
| Fig.8（H 的 t-SNE） | p13 | caption y315–341 | 单栏 figure |
| Fig.9（λ 敏感性） | p13 | caption y434–460 | 单栏 figure |
| Fig.10（Z 迭代可视化） | p14 | caption x49–438 y435–445 | 单栏 figure（宽约 389pt，按 tex \Fig 单栏） |
| Table XI（视图权重） | p14 | caption x288–324 y479–487 | 单栏 table（中栏跨度 w≈320pt，按 tex \Tab 单栏） |
| Fig.11（收敛性） | p15 | caption x49–300 y298–315 | 单栏 figure |
| Table XII（CPU 时间） | p15 | caption x287–325 y58–66 | 单栏 table |

栏型判定依据：PDF 矢量横线/图块横向跨度（页宽 576pt 内容区 x≈36→538）；跨栏资产横线 w≈439–477pt，单栏 w≈250pt。译文 tex 宏也一致：`\Fig` 单栏、`\WideFig` figure*、`\Tab` 单栏 table（table2/11/12）、跨栏表用 table*。

## 可复用图片（译文 assets/，原论文截图，无需重裁）
- `fig1.png`(1545×?) / `fig3.png` / `fig4.png` / `fig10.png` 为宽图；`fig2.png`,`fig5.png`–`fig9.png`,`fig11.png` 约 756px 宽。
- 表图 `table2.png`(759×276，单栏)，`table3.png`–`table10.png`,`table12.png` 约 1329–1446px 宽（跨双栏完整页宽），`table11.png` 较窄。全部可直接用于笔记（保留表号与完整表头）。

## 关键数值（仅引用 PDF 文本层可证实者；表格为位图，单元格数值不可文本提取，不臆造）
- 8 个数据集：BDGP、NUS-WIDE-C5、MSRC-v1、Scene-15、Yale、Extend YaleB、COIL、Caltech101-7（摘要与 p7）。
- 参数搜索：α,β ∈ {0.001,0.01,0.1,1,10,100,1000}；k=3…15；BDGP/MSRC-v1 最优 α=1，k 分别 7、12（p9）。各数据集最优参数见译文表 3–10 标题。
- 内迭代 τ_I≤30、外迭代 τ_O≤20 收敛；γ=1.9, ρ0=0.1, ρ_max=1e5, ε=1e-5；复杂度 O(τ_O(2τ_I m n² + 2(k+1) m n²))（p7、译文式 16/193 行）。
- 相对提升定义式 (22)：(NMI₁−NMI₂)/NMI₂（p10）。
- Fig.10 自表达张量迭代（MSRC-v1）ACC：τ=1 时 0.7810 → τ=5 时 0.8810 → τ=15 时 0.9381 → 最终 0.9630（p14）。
- 视图权重（MSRC-v1 六视图）：0.8938, 0.1008, 0.2721, 0.2702, 0.1067, 0.1805（p14）。
- 加权平均亲和力谱聚类 ACC：0.5952 → 0.7184（p14）；对比 k-means/平均亲和力 0.7810（p13–14）。
- 对比方法策略：SSC_best/LRR_best（最富信息单视图）；LT-MSC/t-SVD-MSC/SCMV-3DT/tRLMvC_sep（两阶段）；MVSC/ECMSC/MLAN（一步独立视图）；DCCAE/DSemi-NMF（低维表示）。tRLMvC_K（k-means）/tRLMvC_S（谱聚类）。
- 排名表述规则：只写“对比方法中 X 的值为…”“tRLMvC_S 在…上高于所有对比方法”，不用“次优”等不严谨词。

## 已知环境约束
- 当前模型无图像输入：禁止 read_image/modlens_read_image；裁剪核对一律用 `python -c "import pymupdf; d=pymupdf.open(pdf); print(d[p-1].get_text(clip=pymupdf.Rect(...)))"`。
- 表格为位图，pymupdf 文本层仅有 caption，单元格数值不可提取；tesseract/pytesseract 未安装。
- 失败尝试：`_scan_blocks.py` 对 source_map 非块条目抛 KeyError 'bbox'（结果已获取，不影响）；截面数值读取放弃 OCR，改引文本层数值。
- 自建临时脚本（收尾删除）：_scan_captions.py, _scan_assets.py, _scan_blocks.py, _scan_drawings.py, _extract_pdf.py；文本转储 _pdf_fulltext.txt, _pdf_tables.txt（证据用，按“不动译文 tex/assets/code”约束可保留或删，收尾时删 _ 前缀脚本）。
