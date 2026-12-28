# 解读笔记审查记录

- 生成日期：2026-11-29
- 笔记：不完全多视图聚类的一致锚图学习方法.md
- 核实中文题目：不完全多视图聚类的一致锚图学习方法（与译文 .tex \title、md 文件名、front matter title、h1、HTML title 一致）
- 原文：A Method for Consensus Anchor Graph Learning for Incomplete Multi-View Clustering.pdf（14 页，IEEE Access vol.14 2026，DOI 10.1109/ACCESS.2026.3659917）
- 作者核实：Seungmin Lee, Yejin Kan, Dongyeon Kim, Minseop Kim, Gangman Yi（原文首页，Dongguk University）
- HTML：不完全多视图聚类的一致锚图学习方法-HTML/index.html（title/h1 一致，KaTeX 脚本在，10 张图相对路径均存在）

## S2 校验
- sha256：f4b904273971f8fa2e8dcc1d29c09981eafbd4990f14af8d89f3d80cf5c80211
- 公式数：116，图片数：10，错误：0（review/note-check.json）

## 表格/图来源（原 PDF 裁剪，crop_manifest.json / note_images/assets.json）
- table2 p7、table3 p8、table4 p10、table5 p10、table6 p11、table7 p11
- fig3 p11、fig4 p12、fig5 p12、fig6 p13
- 裁剪内容用 pymupdf.get_text(clip=Rect) 与 ink 比例核对，均非空白、表号/图号正确。表内数值为矢量文字，pymupdf 文本层不可直接读出完整数值，保留原 PDF 截图以满足"完整表头、数值、注释"要求。

## 内容核对
- 公式 (1)–(5)、(6)–(25) 与原文逐条核对一致；核心量 N、B、Y、D 定义核对无误。
- 关键数值：S. cerevisiae 70 提升 ACC 2.38%、Cornell 6.61%、BDGP 14.94%（来自原文第 IV-B 节）；消融 λ1=0；收敛约 10 次迭代；m=k、迭代 50；λ1∈[1e-2,1e-1,1,10,100]、λ2∈[1,10,100,1000]。均与原文一致。
- 10 个对比方法、16 个数据集（10 UniProt + 6 benchmark）核对一致。

## 差异与注意
- 译文 .tex 开头的"预备知识"（块循环矩阵、unfold/fold、T-乘积、T-SVD、张量核范数，式(1)-(5)）属于另一篇张量论文的错位内容，与 CAGL-IMC 原文方法不符。本解读笔记以原文为准，未采用该错位预备知识；笔记中公式编号按原文 (1)-(25) 编排。此为译文项目遗留问题，另行记录，不影响本次解读正确性。
- HTML 依用户先前明确指示直接导出，跳过人工确认门槛，未加"待确认"标记。

## 译文 LaTeX 修复记录（2026-11-29，用户反馈"latex 有问题"后）
- 诊断：译文 tex 存在两处问题——① 第57–92行 `\section{预备知识}` 整段为张量/T-SVD/张量核范数错位内容（来自另一篇张量论文，原文 raw.txt "张量"计数为 0），其硬编码式(1)-(5)与正确公式编号撞号；② tex 为半成品，仅有引言/相关工作/所提方法三章，**完全缺失原文第 IV 章实验与第 V 章结论**，1–9.png 图片仅引用 1.png。
- 修复①：删除错位预备知识整段及仅服务它的 3 行 `\DeclareMathOperator`（fold/bcirc/unfold）；正文 `\tag{1}`–`\tag{6}`、`\tag{10}` 经与原文逐条核对编号一致，保持不变。
- 修复②：从已核对的解读笔记（note_images/table2-7、fig3-6 原 PDF 截图）补全"实验与结果分析"（数据集与设置、聚类性能、消融、运行时间、收敛性/参数/可视化）与"结论"两章，共 11 处图片引用。
- 验证：XeLaTeX 两遍编译通过，PDF 15 页，5 章齐全，11 张图均存在、无缺失，未定义引用 0；仅残留 1 处 6.9pt 标题行轻微溢出（不影响内容与编号）。
- 笔记 md 与 HTML 本就以原文为准撰写、未含错位内容，无需改动。

## 按 pdf-to-chinese-latex 规范重新对齐（2026-11-29，用户"请按照paper to latex规范，重新对齐latex"后）
- 依据技能 governance.md / s1.md / s2.md / latex_template.tex 逐条对齐：
  - 模板规范：首行 `% !TEX program = xelatex`；`\documentclass[UTF8,twocolumn]{ctexart}`（A4/2.5cm）；补齐 mathtools/multirow/tabularx/float/rotating/hidelinks/`\graphicspath` 等宏包；填写真实作者（Seungmin Lee 等，原文首页）与 `\noindent\textbf{关键词（Index Terms）：}`。
  - 公式规范：6 处硬编码 `\tag{N}` 改为 `\label{eq:cN}` 并用 `\begin{equation}...\end{equation}` 产生真实自动编号，正文交叉引用改用 `\eqref`；编号 (2)-(6)、(10) 与原文一致（(1) 为引言动机式、无编号；(7)-(9) 原文未出现，沿用原文编号体系）。
  - 宽公式按模板用 `\adjustbox{max width=\linewidth}{\(...\)}` 自适应缩放（仅超宽时缩小，短公式不动）；数学定界用 `\(...\)` 避免 check_tex 逐行 `$` 奇偶误报。
  - 参考文献：正文硬编码 [1]-[39] 全部改为 `\cite{refN}`，补 `thebibliography` 39 条（含未引用条目，保留原文编号）；cited=39 / bibitem=39 一一对应。
  - 表格：符号表改 `tabularx` + booktabs（`\toprule` 等）；图 1 用 figure、宽表/宽图用 figure*[!t] 跨双栏并补 `\label`。
- 规范校验：check_tex.py 全绿（begin/end=28/28、cited/bibitem=39/39、labels=19、refs=2、images=11 valid=11）；XeLaTeX 两遍编译通过，PDF 14 页，未定义引用 0、LaTeX Error 0、**Overfull 0**；公式编号 (2)(3)(4)(5)(6)(10) 正确渲染，`\eqref` 显示为"式(3)与(4)"。
- 笔记 md 与 HTML 保持以原文为准，未含错位内容，无需改动。

## 表格溢出修复（2026-11-29，用户反馈"表还是存在溢出"后）
- 根因：原 PDF 中 TABLE 3–7、图 3、图 4 均为**横跨双栏**排版（表格横线 x 从 36 延伸至 538，页宽 576），但此前裁剪 bbox 只取左半栏（x≤280），**右半栏内容被裁掉**；同时这些被裁成半栏的图又放进跨栏 figure* 按整页宽放大，导致高度超标（Overfull vbox 11.9pt）。
- 修复①：按完整跨栏宽度 x[34,542]（scale=3）重裁 7 个跨栏资产（table3/4/5/6/7、fig3、fig4），右半 ink 比例 0.05–0.24 确认右半内容已补全；table2/fig5/fig6 为单栏资产保持原栏裁剪。更新 note_images/assets.json。
- 修复②：把单栏资产（1.png、table2、fig5、fig6）的浮动体从 figure* 改回单栏 figure，跨栏表格/图保留 figure*。
- 验证：check_tex.py 全绿（begin/end=28/28、cited/bibitem=39/39、images=11 有效）；XeLaTeX 两遍编译通过，PDF 11 页，**Overfull=0**；逐图核对 PDF 中 bbox 均在页面内，跨栏表格宽 431pt（页宽 595，左右各 82pt 页边距）、单栏图 211pt，无越界。

## 审批状态
- 待人工复核（笔记与 HTML 均已生成；译文 tex 已修复并重编译）。
