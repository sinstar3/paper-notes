# CARD 笔记复核记录 — TCC-MVGC：面向多视图图数据的基于张量的共识聚类

## 1. S2 检查结果

`check_notes.py` 报告（report: `review/note-check.json`）：

| 项目 | 值 |
|---|---|
| 笔记文件 | `TCC-MVGC：面向多视图图数据的基于张量的共识聚类.md` |
| 标题（front matter / h1 / 文件名） | TCC-MVGC：面向多视图图数据的基于张量的共识聚类 |
| SHA-256 | `19fb712e8133638a33dec70d99a5cc167c0d1e7b8cb96b4c74b5e77c7ae59f0f` |
| 公式数（定界符计数） | 204 |
| 图片数 | 10（5 张原文表裁剪 + 5 幅译文已有图） |
| 错误数 | 0 |

S3 使用上述 SHA-256 作为 `--expected-sha256`，输出目录 `TCC-MVGC：面向多视图图数据的基于张量的共识聚类-HTML`。若笔记内容改动，必须重新运行 S2 取得新哈希后再导出。

## 2. 来源与版本

- 来源：Ning Pang, Shuai Yu. *TCC-MVGC: Tensor-based Consensus Clustering for multi-view graph data*. Knowledge-Based Systems 352 (2026) 116923. DOI `10.1016/j.knosys.2026.116923`（Crossref / OpenAlex 经 scholarly_get 核实，作者、期刊、卷号、文章号与 PDF 首页一致）。
- 中文译题：TCC-MVGC：面向多视图图数据的基于张量的共识聚类（与译文 tex 第 28 行一致）。
- 笔记依据：译文 tex（13 编号公式 eq:c1..c13、6 表、4 算法、5 图、35 文献）+ 原文 PDF 逐表逐值核对。

## 3. 原文表格与图所在页（PDF 14 页，pymupdf 坐标，单位 pt）

| 对象 | 原文页 | 裁剪 bbox (x0,y0,x1,y1) | 备注 |
|---|---|---|---|
| 表 1（主要符号与记号） | 3 | (37.6,49.4,287.5,207.3) 图像块 | 笔记用自绘核心符号维度表替代 |
| 图 1（系统架构） | 6 | 文本块 (112.5,336.1,482.8,350.2) 为图注；图像位于图注上方 | 使用译文 `images/fig1.png` |
| 表 2（数据集统计） | 10 | (85,45,510,152)，图像块 (89.6,49.4,504.5,147.2) | 裁剪 `images/note/original-table-2.png` |
| 表 3（ACC 与主排名） | 10 | (35,153,296,484)，文本块 (37.6,157.8,287.5,450.9) + 注释块 (37.6,449.6,292,480.8) | 裁剪 `images/note/original-table-3.png`，含完整表头、两栏、底部注释 |
| 图 2（收敛） | 10 | 图注文本块 (306.6,321.6,561,383.5) | 使用译文 `images/fig2.png` |
| 表 4（消融） | 11 | (119,46,475,146)，图像块 (123.4,49.4,470.7,142) | 裁剪 `images/note/original-table-4.png` |
| 表 5（效率） | 11 | (55,149,274,272)，文本块 (59.1,152.6,270.5,268.6) | 裁剪 `images/note/original-table-5.png`，含脚注 |
| 表 6（视图权重） | 11 | (324,149,539,229)，文本块 (328.1,152.6,534.9,224.9) | 裁剪 `images/note/original-table-6.png` |
| 图 3（参数敏感性） | 11 | 图注文本块 (370.5,404,493.8,418.1) | 使用译文 `images/fig3.png` |
| 图 4/5（ACM/DBLP t-SNE） | 12 | ACM 子图 (42,135)-(281,278)；DBLP 子图 (306,136)-(552,280)；图注 (38,293,50,300)/(307,295,319,302) | 使用译文 `images/fig4.png` / `fig5.png` |

裁剪用技能脚本 `scripts/crop_pdf_assets.py`，scale=3，记录见 `images/note/assets.json`（含源 PDF SHA-256）。裁剪内容用 `pymupdf.get_text(clip=Rect(...))` 逐表核对，未使用图像查看工具。

## 4. 数值核对要点

- 表 3：TCC-MVGC ACC 93.1/93.7/77.9/48.1/86.1/73.6/65.2；平均排名 1.9；CausalMVC 87.0（A.Comp.）、49.2（A.Photo）、3.4（平均排名）；MGCC 79.1（IMDB）、48.6（A.Photo）、5.0（平均排名）。已逐格用 pymupdf 对原文 PDF 核对。
- 表 4：完整模型 ACM 93.1/88.5/90.2；w/o Tensor 87.2/81.1/82.5；w/o Fusion 90.9/85.2/87.1；w/o Adaptive Fusion 90.2/84.8/86.5；w/o Role Spec 91.8/86.7/88.3；w/o LSH&Nyström 92.8/88.0/89.7。§5.3 平均下降 5.7/3.0/2.8/1.6/0.6 个百分点。
- 表 5：TCC-MVGC 285/892（秒）；MGCC 1025/N/A；MAGCN 1541/N/A；O2MAC 1237/N/A；CMGEC 1028/N/A；DeepWalk 845/2856；node2vec 932/3124。
- 表 6：ACM 0.52/0.48；DBLP 0.48/0.35；IMDB 0.52/0.48；Amazon Photo 0.58/0.42。
- 公式编号：笔记使用 \tag{1}..\tag{13} 对应原文 eq:c1..c13；符号与维度与译文 tex 一致。
- 引用格式：全文使用 `[1]` 指向唯一的已核实来源；无 `\cite{}` / `\ref{}` 残留（已 grep 确认 0 命中）。

## 5. 原文自相矛盾（笔记如实保留，位置见笔记第五节第 7 小节）

1. 摘要/§1.2 平均排名 1.3、次优 MGCC 2.8；表 3/§5.2 为 1.9、CausalMVC 3.4。
2. §5.5 称 DBLP 研究词视图权重 0.17；表 6 只有两列（Co-author 0.48 / Co-conference 0.35）。
3. [11]/[12] 逐字重复 Drineas & Mahoney 2005（Nyström，JMLR 6 (2005) 2153–2175）。
4. 符号 L 双义：复杂度 O(Lnd) 中 L 为哈希函数数；收敛条件 0<η<1/L 中 L 为 Lipschitz 常数。
