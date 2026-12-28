# 翻译审查记录：基于图正则矩阵分解的不完备多视图聚类

- 生成日期：2026-11-29
- 原文 PDF：`Incomplete Multi-view Clustering via Graph Regularized Matrix Factorization.pdf`（ECCV 2018 Workshop, LNCS 11132, pp. 593–608, 2019; DOI 10.1007/978-3-030-11018-5_47）
- 译文主文件：`基于图正则矩阵分解的不完备多视图聚类.tex`（首行 `% !TEX program = xelatex`）
- 中文题目：`基于图正则矩阵分解的不完备多视图聚类`（与文件名、\title 一致）
- 作者（据原文首页核实）：Jie Wen¹, Zheng Zhang¹,², Yong Xu¹, Zuofeng Zhong¹；¹哈尔滨工业大学（深圳）生物计算研究中心，²昆士兰大学。J. Wen 与 Z. Zhang 同等贡献。

## 版本与来源
- 正文依据所给 PDF（Springer 出版版本，含 2019 年卷页信息）。
- 原始文本提取：`raw.txt`（16 页，pymupdf 提取）。
- 图片：由 `render_figures.py --auto` 从原 PDF 抽取；fig2 自动定位失败（caption-anchored fallback 到 p11），已用 `review/fix_fig2.py` 按 page12 坐标 (55,343,372,595) 重新裁剪。

## 结构对照
- 公式 (1)–(16) 全部保留原编号：PVC 模型 (1)、局部重构 (2)、二值权重 (3)、IMC GRMF 模型 (4)、索引矩阵 (5)、迹重写 (6)、简化目标 (7)、U 子问题 (8)、SVD 解 (9)、P 子问题 (10)–(12)、收缩解 (13)、Pc 闭式解 (14)–(15)、收敛不等式 (16)。
- 表 1–5 重建为可编辑 LaTeX 表格（含表题、表号、全部数值）：数据集描述、手写数字/BUAA/Cornell/Caltech7 的 ACC/NMI。
- 图 1–5 从原 PDF 裁剪，配中文图注，编号一致。
- 算法 1（IMC GRMF 求解步骤）完整翻译，输入/初始化/循环/输出齐全。
- 引理 1、性质 1–5、定理 1 及证明均翻译。
- 参考文献 31 条按原文顺序保留；初稿 Key24 未被引用，补全 4.3 节参数分析（网格搜索引文\cite{Key24}）后正文引用与 bibitem 一一对应。

## 校验
- 静态校验（`check_tex.py`）：OK，无问题；begin/end 各 58 平衡；31 个 bibitem、31 处引用；31 个 label、20 处引用；5 张图片均有效。
- 本地编译（`compile_pdf.py`，XeLaTeX）：通过，输出 PDF 8 页，无未定义引用（?? = 0）。4.3 节参数分析补全（网格搜索范围 $([10^0,10^2],[10^{-5},10^{-1}])$、最近邻数选择准则）后重新校验编译均通过。
- 图 2 裁剪内容经 pymupdf 文本核对：含 (a) Handwritten digit/(b) BUAA/(c) Cornell/(d) Caltech7 四个子图及 Purity 坐标轴、图例，完整。

## 差异说明
- 原文摘要与正文有粘连的单词（PDF 提取造成，如 "exploitsthelocalinformation"），译文按语义正确断开。
- 原文 PVC 模型中 $P^{c(k)}$ 排版混乱，按文献语义还原为分块矩阵形式。
- 无实质内容增删。

## 审查状态
- AI 翻译，已完成静态校验与本地编译；供人工复核。
