# 翻译复核记录

- 生成日期：2026-12-22
- 论文：Cheng Liu, Si Wu, Rui Li, Dazhi Jiang, Hau-San Wong, "Self-Supervised Graph Completion for Incomplete Multi-View Clustering", IEEE Transactions on Knowledge and Data Engineering, vol. 35, no. 9, Sept. 2023, pp. 9394–9407.
- 版本/DOI：`10.1109/TKDE.2023.3238416`；IEEE Xplore 当前版本日期 2023-08-08；方法名 SGC-IMVC；代码 `https://github.com/CLiu272/SGC-IMVC`。
- 确认中文标题：自监督图补全的不完整多视图聚类。

## 文件来源
- 源文件：`../Self-Supervised Graph Completion for Incomplete Multi-View Clustering.pdf`（13 页，IEEE 双栏版式，含页眉页脚与授权声明）。
- 文本抽取：`raw.txt`（由 pdf-to-chinese-latex 的 `extract_text.py` 预先生成，963 行；数学符号处含 PyMuPDF 抽取乱码，已对照原 PDF 高倍渲染逐式核对）。
- 图：`images/fig1.png`–`images/fig10.png`，由 `render_figures.py` 生成；图窗代码见 `_figure_includes.tex`。
- 表：8 个表格均重建为可编辑 LaTeX。表 I、II 为矢量文本表，按 PDF 逐格转录；表 III–VIII 在原 PDF 中为嵌入位图，先以 PyMuPDF 渲染 `_table_previews/table1.png`–`table8.png` 后逐格人工核对转录。
- 参考文献：`extract_bibliography.py` 骨架 + `raw.txt` 第 840–962 行 + 第 12 页 7× 渲染 `_eq_previews/bib_p12.png` 核对，共 45 条，保持原顺序。

## 校验与编译
- `python scripts/check_tex.py`：begin/end 60/60 平衡；`\cite{ref1}`–`\cite{ref45}` 与 45 个 `\bibitem` 一一对应；labels=44、refs=39 全部解析；10 张图片全部存在且为有效 PNG；OK: no issues detected。
- `python scripts/compile_pdf.py "<working>" --main "自监督图补全的不完整多视图聚类.tex" --keep-aux`：XeLaTeX 编译两遍成功；Overfull 15 项均 ≤ 10pt（0 项超标）；Underfull 18 项（仅提示）。
- 输出 PDF：`自监督图补全的不完整多视图聚类.pdf`，15 页，3197.4 KB。译文字数增加导致相对原 PDF 13 页多 2 页（中文双栏行距与 8 个可编辑表格所致）。
- PDF 文本检查：无 `??`、无 `TODO`、无残留英文草稿词；式 (1)–(17) 编号均出现；45 条参考文献完整。

## 原文与译文差异记录
1. 原 PDF 的数学抽取存在字符错位（如式 (10) 被抽为 `Q^k_i = (1+ΣΔ̂_{i,j}/N 1−Δ_i)_+`），译文按 10× 渲染核对为 $\mathbf{Q}_i^k=\big(\frac{1+\sum_{j=1}^{N}\hat{\Delta}_{i,j}}{N}\mathbf{1}-\mathbf{\Delta}_i\big)_+$。
2. 原文式 (1) 与式 (2) 的约束均单独编号，且式 (1) 的 `(1)` 亦为独立行；译文保留源式编号 (1)–(17)，仅在原 PDF 未编号的辅助式（频率响应、增广矩阵、掩码函数）使用 (a)/(b) 后缀以保持 `\tag` 编号清晰，并在 `\tag` 与 `\label{eq:cN}` 上确保 `\eqref` 指向主式。差异：原 PDF 式 (10) 后的 $\Delta_{i,j}$ 定义与式 (13)(14) 分段定义均为行内未编号公式，译文分别以 (6a)、(12a)、(12b) 标注；此为排版辅助编号，不影响主式编号对应。
3. 原文算法 2 步骤 1 中写“$\mathbf{Q}^k(t)$ can be estimated by (8)”，但式 (8) 为整体目标函数、式 (10) 才是 $\mathbf{Q}^k$ 的近似闭式解；译文按式 (10) 表述，并在本记录中保留该处原文编号差异。
4. 原文表 III 中 BBC 的 ACC 行加粗的是 IMSR（90.06±0.0），而 SGC 为 92.90±0.0 未加粗；译文严格照录原文加粗位置，未擅自改动。
5. 原文表 V 标题写 “COMPARISON OF THE PROPOSED APPROACH WITH TWO DEEP IMVC METHODS”，正文实际比较三种方法（CASEN、COMPLETER、SURE）；译文标题按实际内容译为“三种深度 IMVC 方法”，保留该差异说明。
6. 原文表 VI 脚注 9（MSRC 为所有缺失率平均结果）标于正文 MSRC9 处；译文将其明确写入表注，正文保留上标 9。
7. 原文中 “we further develop a general...” 的排版断词与个别语法/OCR 异常（如 “moreover，”）已按语义译出；原文作者与机构、基金信息、页码与版权声明按译文模板处理（保留作者姓名，未纳入基金脚注及授权声明）。

## AI 使用说明
本译文由 AI 辅助逐段翻译与 LaTeX 生成，所有公式、表格数值、图题与参考文献均对照原 PDF 核验；表格数值逐格复核，数学符号以高分辨率渲染核对。未使用外部翻译或自动机器翻译服务；译文仅供研究阅读，引用请以 IEEE 原文为准。
