# 翻译核实记录 —— 具有周期激活函数的隐式神经表示

## 论文身份核实
- 原文题目：Implicit Neural Representations with Periodic Activation Functions
- 作者：Vincent Sitzmann, Julien N. P. Martel, Alexander W. Bergman, David B. Lindell, Gordon Wetzstein（Stanford University；Sitzmann 与 Martel 同等贡献）
- 发表：NeurIPS 2020；arXiv:2006.09661；DOI 10.48550/arxiv.2006.09661
- 核实来源：scholarly_get（OpenAlex/Crossref/arXiv）；原文 PDF 首页。原文首页标注 “Preprint. Under review.”（arXiv v1 版本），发表信息以 NeurIPS 2020 proceedings 为准。
- 核实中文题目：具有周期激活函数的隐式神经表示（用于 tex / md / front matter / h1 / HTML title 全链路一致）

## 输入与产物
- 原文 PDF：Implicit Neural Representations with Periodic Activation Functions.pdf（7,047,671 字节，35 页 = 正文 1–11 页 + 补充材料 12–35 页）
- 文本抽取：raw.txt（97,148 字符，2110 行，每页一个 `========== PAGE N ==========` 分隔）
- 图片目录：images/（fig1–fig10.png）

## 图片核查（不依赖图像查看，改用 pymupdf 文本 + 墨迹比例）
- 自动抽取（render_figures.py --auto）的 fig1–fig10 全部来自补充材料页，且存在图号重复（fig1=p16, fig2=p17, fig3/fig4=p20…），并非正文图。逐图用 `get_text(clip=Rect)` 验证，均含补充材料图注/正文（如 fig1 含 “y = sin π/2 x …”，fig2 含 Theorem 1.8，fig3 含 Poisson 补充表）。
- 决策：用 pymupdf 按正文图注位置对正文 Figure 1–6 精确重裁（脚本 _recrop_main.py，3× 缩放，只含图内容、不含英文图注；中文图注在 LaTeX 中撰写）：
  - fig1: p3 clip=(106,66,506,228), 1200×486, ink=0.598
  - fig2: p4 clip=(264,299,506,417), 726×354, ink=0.842（右栏单栏宽）
  - fig3: p5 clip=(105,68,505,184), 1200×348, ink=0.725
  - fig4: p6 clip=(106,70,505,148), 1197×234, ink=0.686
  - fig5: p7 clip=(118,72,505,153), 1161×243, ink=0.371
  - fig6: p8 clip=(106,69,505,167), 1197×294, ink=0.546
- 正文图 fig1/3/4/5/6 跨双栏文本宽（x≈106–505）→ LaTeX 用 `figure*`；fig2 仅右栏（x≈264–506）→ 普通 `figure`。
- fig8/9/10 保留为补充材料裁图（fig8 用于补充材料“激活分布”图）。

## 翻译规范落实
- 模板双栏保持：`\documentclass[UTF8,twocolumn]{ctexart}`；未改单栏。
- 公式：正文式 (1)–(10) 逐式对应 `\label{eq:c1}`…`\label{eq:c10}`，补充材料公式（初始化、引理 1.1–1.6、定理、L_a、L 等）用 `\label{eq:cN}` 保留原文编号；编号与源文一致。长式用 `aligned` 断行，未丢项。
- 表格：CelebA inpainting（tab:t1）与补充材料表 tab:s1（Poisson 重建）、tab:s2（纹理 PSNR）、tab:s3（音频 MSE）、tab:s4（CelebA 完整比较）全部重建为可编辑 LaTeX 表格，数值逐项保留；用 `\small` + `\setlength{\tabcolsep}{3pt}` + `adjustbox{max width=\linewidth}` 控制宽度。
- 图注：正文中文化；`figure*`/`figure` 依栏宽正确选用。
- 引用：53 处 `\cite{bib1}`…`\cite{bib53}` 与 53 个 `\bibitem` 一一对应（check_tex.py：cited=53 bibitems=53）。
- 章节：摘要、引言、相关工作、公式化（含周期激活、分布与初始化）、实验（Poisson、SDF、Helmholtz/波、隐式函数空间）、讨论与结论、致谢、Broader Impact、参考文献；补充材料 1–9 节全部翻译。

## S2 校验与编译
- self_check.py：6 passed / 0 failed（含 xelatex 编译检查）。
- check_tex.py 最终：OK, no issues detected；begin=end=62，cited=53 / bibitems=53，labels=38 / refs=25，images=9 valid=9。
- 中间问题与修复：
  1. 首次 check_tex.py 报 `MISMATCH \begin{figure*}=5 \end{figure*}=0`（5 个 figure* 误用普通 `\end{figure}`）→ 改为 `\end{figure*}` 后通过。
  2. 用 `adjustbox` 直接包裹 `equation` 环境导致 XeLaTeX `! Missing $ inserted`（l.99 \begin{equation}）→ 移除这类包裹（adjustbox 仅保留用于表格），恢复编译。
- compile_pdf.py（xelatex，两遍）：成功，输出 15 页 / 3048.2 KB。
- 日志：Overfull \hbox 6 处（2.15pt 标题行；40.04pt 与 117.07pt、8.63pt、12.12pt、47.74pt 均为长公式/行内公式所在段落），均为双栏下宽公式的轻微溢出，不属于内容缺失；0 undefined citations / references。溢出处理采用 align 断行、缩小 tabcolsep、adjustbox 缩放表格；未改单栏模板。

## 环境说明
- Python 3.12.7；PyMuPDF 1.28.2；xelatex 可用：D:\Interpreter\texlive\bin\windows\xelatex.EXE。danger-full-access，写入正常；未出现 PermissionError。
- 全程未用 read_image / modlens_read_image（本机模型无图像输入）；裁图核查全部基于 pymupdf 文本 clip 提取与墨迹比例。

## 产物清单
- 中文 LaTeX：具有周期激活函数的隐式神经表示.tex
- 编译 PDF：具有周期激活函数的隐式神经表示.pdf（15 页）
- 抽取文本：raw.txt；图片：images/；本记录：review/translation-review.md


## 公式溢出修复记录（2026-11-30）

- 用户反馈译文公式溢出。诊断：双栏下有 6 处 Overfull \hbox（40–117pt），均为 aligned 公式过宽与作者行超宽。
- 修复（保持模板双栏，未改单栏）：5 处宽公式用 `\resizebox{0.94\linewidth}{!}{\( \begin{aligned}...\end{aligned} \)}` 自适应缩放，保留 equation 自动编号；作者行折为两行；导言区加 `\emergencystretch{3em}` 与 `\allowdisplaybreaks`。
- 验证：`check_tex.py` 全绿（begin/end 62/62、cited/bibitem 53/53、images 9/9 valid）；XeLaTeX 两遍编译通过，15 页，**Overfull = 0**。
- 未改动任何公式内容、编号或数值，仅排版缩放。
