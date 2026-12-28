# 笔记解读记录：基于图正则矩阵分解的不完备多视图聚类

- 生成日期：2026-11-29
- 笔记：`基于图正则矩阵分解的不完备多视图聚类.md`
- HTML：`基于图正则矩阵分解的不完备多视图聚类-HTML/index.html`
- 原文 PDF：`Incomplete Multi-view Clustering via Graph Regularized Matrix Factorization.pdf`（16 页）
- 译文：`基于图正则矩阵分解的不完备多视图聚类.tex`（本次新建，已通过静态校验与 XeLaTeX 编译）
- 核实标题：`基于图正则矩阵分解的不完备多视图聚类`（与译题、笔记文件名、front matter、h1、HTML title 一致）
- 作者（据原 PDF 首页核实）：Jie Wen, Zheng Zhang, Yong Xu, Zuofeng Zhong（J. Wen 与 Z. Zhang 同等贡献）；ECCV 2018 Workshop, LNCS 11132, pp. 593–608, 2019；DOI 10.1007/978-3-030-11018-5_47

## 产物清单
- 表格截图（原 PDF 裁剪）：note_images/table1.png（p10）、table2.png（p11）、table3.png（p11）、table4.png（p12）、table5.png（p12）
- 图片截图（原 PDF 抽取/裁剪）：images/fig1.png（p4）、fig2.png（p12，修正裁剪）、fig3.png（p13）、fig4.png（p14）、fig5.png（p14）
- 裁剪脚本：review/crop_tables.py、review/fix_fig2.py

## 裁剪核对
- 五个表格的 bbox 经 pymupdf.get_text(clip=Rect) 核对，均含完整表题、表头与数值行。
- fig2 自动抽取定位到 p11（错误），按 bbox (55,343,372,595) 在 p12 重裁；核对文本含 (a)–(d) 四个子图标题与 Purity 坐标轴、图例，完整。

## S2 校验
- 报告：review/note-check.json
- sha256：00d7f86edc6a831b5915000c65b6da4002fb6d168ffdea2b92bf2bd9b68fe72e
- 公式：119；图片：10；错误：0

## 内容核对
- 公式编号 (1)–(16) 与原文/译文一致：PVC 模型 (1)、局部重构 (2)、二值权重 (3)、IMC GRMF 模型 (4)、索引矩阵 (5)、迹重写 (6)、简化目标 (7)、U 子问题 (8)、SVD 解 (9)、P 子问题 (10)–(12)、收缩解 (13)、Pc 闭式解 (14)–(15)、收敛不等式 (16)。
- 表 2–5 的 ACC/NMI 数值逐项与原文核对：手写数字 Ours 72.70/66.48→90.77/83.55；BUAA Ours 63.82/64.64→92.62/91.20；Cornell Ours 46.99/17.23→49.20/25.02；Caltech7 Ours 50.88/41.01→51.88/48.28。
- 参数分析细节（$\lambda_1\in[10^0,10^2]$、$\lambda_2\in[10^{-5},10^{-1}]$ 网格搜索、近邻数准则 $m=n/c$）取自原文 p13。
- 笔记中的文献引用已统一转为方括号编号 [13][16][28][30]，与文末来源链接对应。

## 差异说明
- 任务简报中作者"Zhang, Zhao et al."与原文不符，已按原文核实为 Wen, Zhang, Xu, Zhong。
- 笔记未写复现计划、训练记录或个人判断；所有结论均来自原文报告的实验。

## 审批状态
- 用户已明确跳过 HTML 人工确认门槛，S3 直接导出，未加"待确认"标记。
