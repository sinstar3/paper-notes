# 证据台账 · 基于集成的快速多视图聚类

- 生成日期：2026-12-22
- 源 PDF：`Fast Multi-View Clustering via Ensembles：Towards Scalability, Superiority, and Simplicity.pdf`（SHA-256 `5926fd9aeecadd3672f3b38bd934dbe25a5483917ab5425c3fb07a2af00a1ff6`）
- 中文译稿：`基于集成的快速多视图聚类.tex`（SHA-256 `920325f3cad3d50cb59a507bd7aa4a21fefdb38a04c8e46a3d27b6a3aafd40e6`）
- 编译 PDF：`基于集成的快速多视图聚类.pdf`（20 页，SHA-256 `98dcbf9d7e367135fb2394d5a183dbec6a94bc1561a0e7c03036f2097b150a20`）
- 阅读笔记：`基于集成的快速多视图聚类.md`（SHA-256 `cff978d683cee879b803582f3c8dcb7d09f2b719c016faa60ef68be047ed2695`，见 `review/note-check.json`）
- 所有页码为源 PDF 的一页起算显示页码；bbox 为 PyMuPDF 显示页坐标（72 pt/inch）。笔记正文不出现页码或溯源字样，溯源信息只记在本台账与 review 记录中。

## 图片证据（笔记所用原论文表格）

| 文件 | 源页 | bbox (x0,y0,x1,y1) | 尺寸 | SHA-256 | 说明 |
|---|---|---|---|---|---|
| `assets/card/original-table-2.png` | 8 | [46,44,516,296] | 1410×756 | `52c5ab8c9a93f6c083aecf4417f203c2bbabe8a6ada4171d863689afa6852600` | Table 2：22 个基准数据集的样本/视图/类别数与各视图维度。跨栏表，按整幅文字宽度裁切；含标题、表头、General/Large 分组及脚注。裁切文本校验以 "TABLE 2 Description of the benchmark datasets." 起，覆盖到维度列表；ink 覆盖率 0.1136。 |
| `assets/card/original-table-3.png` | 9 | [48,44,562,295] | 1542×753 | `bfaeb70b718731756f55e5b11be3ce5966c032f447cce5c47d49f66bd83f0b7e` | Table 3：11 种方法 20 次运行的平均 NMI(%) 与平均排名。跨栏表，裁切覆盖 x≈53–559 的全部 11 列；含标题、表头、22 行数据与 Average Rank 行。ink 覆盖率 0.2095。 |
| `assets/card/original-table-7.png` | 12 | [48,44,565,530] | 1551×1458 | `1d2a86ed9a5bc8deda0233baf518a20c40f793e58bc309e110f4bff53271d56b` | Table 7：11 种方法的时间开销（TuneTime/RunTime），含标题、跨栏表头、22 个数据集及 "* Note that N/A..." 脚注。裁切 x≈48–565 全宽，y≈44–530 覆盖全部行与脚注；ink 覆盖率 0.1531。 |

裁切方式：PyMuPDF `page.get_text(clip=Rect(...))` 提取裁切内文字核对内容 + `get_pixmap(matrix=3, clip=...)` 生成 3 倍分辨率 PNG；逐像素统计非白比例确认不是空白条带。三张表均已目视复核：表头、全部数值行、脚注与表号完整。辅助副本另存于 `note/images/`（同哈希）。

## 数据证据（笔记数值主张 → 源位置）

| 主张 | 源位置 |
|---|---|
| 共享锚点 $p=\min\{1000,N\}$、$K=5$；复杂度 $O(NM\sqrt{pV})$ / $O(N(k+K+V+M))$ | 源 PDF 第 5–6 页，3.3–3.6 节；raw.txt 对应行 |
| 表 2：10 个一般规模 + 12 个大规模数据集，样本 165–YTF-400 | 源 PDF 第 8 页 Table 2；raw.txt 行 872–895 |
| 表 3 NMI 平均排名 FastMICE 1.23、次优 BMVC 4.41；NMI 最优 19/22 | 源 PDF 第 9 页 Table 3；raw.txt 行 953–976 |
| 表 4 ARI 平均排名 1.27；表 5 ACC 1.55；表 6 PUR 1.45 | 源 PDF 第 9–10 页 Table 4/5/6；raw.txt 行 981–1004、1025–1048、1053–1076 |
| YTF-200：FastMICE 263.81s、LMVSC 3184.79s、SMVSC 74063.30s、FPMVS-CAG 32974.03s；YTF-400 仅 FastMICE 652.05s | 源 PDF 第 11 页 Fig. 2 及第 12 页 Table 7；raw.txt 行 1447–1518 |
| Citeseer 上 MVEC TuneTime 371,374.01s；Out-Scene 上 M2VEC$_{km}$ TuneTime 1,490,922.44s | 源 PDF 第 12 页 Table 7 |
| Citeseer MVEC TuneTime 原 PDF 抽取文本为 "37,1374.01"（多余逗号），按表格版式校正为 371,374.01 | 源 PDF 第 12 页 Table 7；`review/translation-review.md` 记录该差异 |

## 翻译核验

- 原 PDF 为 early-access / arXiv 版本，首页页码 3202，正文含 arXiv:2202.11572 标识；正式发表版为 IEEE TKDE 35(11):11388–11402, Nov 2023, DOI 10.1109/TKDE.2023.3236698。版本差异详见 `review/translation-review.md`。
- 全部公式 (1)–(14) 以 `\label{eq:cN}` + `\tag(N)` + `\eqref` 保留；7 张表格全部转成可编辑 LaTeX 并逐格核对；6 幅图均已重裁并目视确认完整（原图裁切不完整/仅标题条带的问题已修复）。
- 译稿用 `scripts/check_tex.py` 校验通过（begin/end 配对、cite/bib 44/44、标签/引用、图片 6/6、无问题）；`compile_pdf.py` 编译为 20 页，无 >10pt Overfull，`??` 计数为 0。
