# 审阅记录：基于自适应图学习与谱旋转的一步式多视图聚类

## 基本信息
- 生成日期：2026-12-13（Asia/Shanghai）
- 版本：v1.0（首次完整翻译，含修订后的参考文献与图表）
- 审阅状态：机器检查通过（check_tex / check_overflow / check_notes），待人工复核
- AI 使用说明：译文由 AI 逐段翻译自源 PDF，所有数字、公式、表格均对照源 PDF 渲染图像核对；companion code 仅作背景参考，未作为权威来源。

## 文件来源
- 源 PDF：`E:\Paper\多视图聚类\论文翻译与复现\【2024-TNNLS√】One-Step Multiview Clustering via Adaptive Graph Learning and Spectral Rotation\One-Step_Multiview_Clustering_via_Adaptive_Graph_Learning_and_Spectral_Rotation.pdf`（12 页）
  - IEEE Trans. Neural Netw. Learn. Syst., Vol.36, No.3, March 2025, pp.5442–5453, DOI: 10.1109/TNNLS.2024.3381223
  - 作者：Chuan Tang（唐川）、Minhui Wang（王敏慧，共同第一作者）、Kun Sun（孙坤，通信作者）
- 源文本：`raw.txt`（extract_text.py 提取，12 页，48337 字符）
- 图：`images/fig1.png`…`fig7.png`（render_figures.py --auto 提取；fig1、fig2 因自带 caption 残片，用 PyMuPDF 直接重裁为 3x 并去除 caption）
- 表格：表 I、表 II、表 III 均据源 PDF 第 8–9 页渲染图手工核对，译为可编辑 LaTeX（tabular/booktabs/multirow），未用截图替代。
- 参考文献：extract_bibliography.py 骨架因双栏交错而失真（把左栏 [1]–[24] 与右栏 [25]–[48] 合并成 26 条错误条目），已据第 12 页渲染图完整重建 48 条并逐条核对。

## 源文与译文差异记录
- 标题：选用准确中文题名“基于自适应图学习与谱旋转的一步式多视图聚类”，与 tex \title{}、md front matter title、HTML h1 一致。
- 公式编号：源文 eq(1)–(52) 与译文 eq:c1–eq:c52 一一对应；附录 52 式均在。
- 表 II 第 8 行（AWP, Caltech101-20）原 PDF 的 NMI 列数值在渲染图中为 56.83，译文按源录入。
- 表 II 中原 PDF 对若干值以粗体标记最优；译文保留 \textbf 加粗；NO-SR 在部分数据集 Recall 上为最优（如 Caltech101-20、3sources），译文忠实保留原表加粗位置，未作改动。
- 引言“在第 6 个指标上超过第二名近 11%、20%、16%、11%、11% 与 21%”——源文文字称“七个指标”却仅列 6 个数字，属原文表述问题，译文如实照录。
- 无跨论文内容粘贴；全部内容源自本 PDF 验证。

## 检查结果
- check_tex.py：`OK: no issues detected`（begin/end=88，cited/bibitems=48，labels=68/refs=43，images=7 valid=7）
- compile_pdf.py：成功，XeLaTeX 编译生成 `基于自适应图学习与谱旋转的一步式多视图聚类.pdf`
- check_overflow.py：`LAYOUT CHECK OK` — Overfull 2 total、0 above 10.0pt（余 4.2pt/2.9pt 为提示级，未超过 10pt 阈值）
- 页数：源 PDF 12 页 → 编译 PDF 15 页
- check_notes.py：`errors: []`，formulas=125，images=3，SHA-256=75dc7841f45aa3750ba438864e436c2b0ceb579485e7f7a1eccffcd53bf7d271（报告见 `review/note-check.json`）
- HTML 渲染：`render_html.py` 成功，生成 `基于自适应图学习与谱旋转的一步式多视图聚类-HTML/index.html` 与 `build.json`（build.json 记录同名 SHA-256、errors=[]）。浏览器核验：h1 与 `<title>` 均为中文题名，KaTeX 公式渲染 125 处、0 错误，3 张原表图片相对路径加载正常。

## 文件 SHA-256
- `基于自适应图学习与谱旋转的一步式多视图聚类.tex`：437f97785010f32f069bad97d7f798ad489f434967164ff07a42f5430305498c
- `基于自适应图学习与谱旋转的一步式多视图聚类.md`：75dc7841f45aa3750ba438864e436c2b0ceb579485e7f7a1eccffcd53bf7d271
- `基于自适应图学习与谱旋转的一步式多视图聚类.pdf`：b64e6971671161dcc949020860c255f0eaeb01eec319b21443e04c456c168ecf

## 未解决事项
- 无阻塞项。人工复核（视觉层面）仍建议由终审完成；机器检查全部通过。
