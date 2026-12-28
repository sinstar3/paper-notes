# 翻译复核记录 — 用于不完整多视图聚类与缺失视图推断的统一张量框架

## 元数据核实
- 原文标题：Unified Tensor Framework for Incomplete Multi-view Clustering and Missing-view Inferring
- 作者：Jie Wen, Zheng Zhang, Zhao Zhang, Lei Zhu, Lunke Fei, Bob Zhang, Yong Dong Xu
- 来源：Proceedings of the AAAI Conference on Artificial Intelligence, 2021-05-18；DOI 10.1609/aaai.v35i11.17231（scholarly_get 核实，OpenAlex 被引 201）
- 核实中文题目（tex 文件名 / \\title / 输出目录 / 后续笔记与 HTML 均一致）：用于不完整多视图聚类与缺失视图推断的统一张量框架

## S0 文本与图片
- 原文 PDF 2472943 B，9 页；extract_text.py 输出 raw.txt 9 页 / 49593 字符 / 866 行。
- render_figures.py --auto 仅检出 fig1、fig3 且定位错误：本文图注以 "Figure N:" 开头，而正文含 "Fig. N."，auto 误匹配正文文字。改用 pymupdf 按图注坐标手动重裁 5 张图（zoom=3.0），并用 get_text(clip=Rect) + ink 比例核对：
  - fig1 第3页 clip(110,50,500,205) 1170x465 ink 20.6%（跨双栏）
  - fig2 第6页 clip(54,378,292.5,480) 716x306 ink 13.7%（左单栏）
  - fig3 第6页 clip(319.5,54,558,157) 716x309 ink 53.4%（右单栏）
  - fig4 第6页 clip(319.5,315,558,375) 716x180 ink 57.2%（右单栏）
  - fig5 第6页 clip(319.5,470,558,528) 716x174 ink 9.0%（右单栏）
  - 图注未含在裁图中，中文图注写在 LaTeX figure 环境。

## S1 翻译结构
- 模板：ctexart、twocolumn、a4paper、margin=2.5cm；双栏保持不变（fig1/table2/table3 用 figure*/table*）。
- 20 个编号公式、5 个图、3 个表、Algorithm 1 全部翻译/重建；表格为可编辑 LaTeX 并保留数值；公式保留原编号；引用用 \\cite 且 bibitem 齐全。
- 长公式用 \\resizebox{0.94\\linewidth}{!}{\\begin{math}...\\end{math}} 缩放以避免双栏溢出（check_tex 逐行 $ 奇偶检查故未用 $ 定界）。

## S2 校验与编译
- check_tex.py：OK: no issues detected（begin/end 54/54 平衡；cite 56 / bibitem 61，5 条为源文献中未直接引用的 bibitem 软警告；ref/label 匹配；images=5 valid=5）。
- compile_pdf.py（本地 XeLaTeX，D:\\Interpreter\\texlive\\bin\\windows\\xelatex.EXE，两遍）：成功，输出 PDF 11 页 / 585.2 KB。原文 9 页（双栏排版差异导致页数增至 11）。
- 日志核查：无 undefined citation/reference、无 LaTeX Error、无 Missing character、无 Overfull hbox；余下仅为 Underfull hbox（badness 10000 等，sloppypar 允许拉伸）及 1 处 Overfull vbox 9.07pt（页面级，浮动体放置所致，不影响内容）。
- 表格可编辑性与数值逐项核对 raw.txt：表 2（Handwritten/MNIST/NUSWIDE）、表 3（Caltech7/NHface）含均值±方差，未报告项写 "--"；与原文一致。

## 过程产物与限制
- 未使用 read_image / modlens_read_image（本机无图像输入）；裁图核对全部基于 pymupdf 文本裁剪与 ink 比例。
- 生成的过程临时脚本 `_probe_*.py`、`_crop_figures.py`、`_fix_eq.py`、`_fix_dollar.py` 在收尾时清理。
- code/ 目录未做任何读取/修改/删除。
