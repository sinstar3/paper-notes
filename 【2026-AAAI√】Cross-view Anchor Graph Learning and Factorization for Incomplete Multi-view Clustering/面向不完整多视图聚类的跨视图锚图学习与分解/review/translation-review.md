# 翻译审查记录 — 面向不完整多视图聚类的跨视图锚图学习与分解

## 1. 基本信息

- **生成日期**：2026-12-02
- **版本**：v1.0（完整 S0→S1→S2 流程，最终交付版）
- **审查状态**：通过（check_tex.py 全绿；XeLaTeX 编译 Overfull=0、Undefined citations=0、Undefined references=0、LaTeX Error=0）
- **翻译范围**：整篇论文完整翻译，仅翻译，无解读笔记、无 HTML 交付物

## 2. 文件来源与核实

- **原文 PDF**：`..\Cross-view Anchor Graph Learning and Factorization for Incomplete Multi-view.pdf`，共 9 页。
- **英文题目**：Cross-view Anchor Graph Learning and Factorization for Incomplete Multi-view Clustering。
- **中文题目（核实）**：面向不完整多视图聚类的跨视图锚图学习与分解。核实依据：题目中 "Anchor Graph Learning and Factorization" 对应方法名 AGLF，"Incomplete Multi-view Clustering" 为不完整多视图聚类；中文题目已作为输出子文件夹名、tex 文件名及 `\title` 内容。
- **作者（以 PDF 首页为准，罗马化拼写）**：Xinxin Wang^{1,3}、Yongshan Zhang^{2*}（通讯作者）、Xiaochen Yuan^{4}、Yicong Zhou^{5}。
- **单位**：1 深圳大学人工智能学院；2 中国地质大学（武汉）计算机学院；3 广东省智能信息处理重点实验室；4 澳门理工大学应用科学学院；5 澳门大学计算机与信息科学系。
- **发表信息**：The Fortieth AAAI Conference on Artificial Intelligence (AAAI-26)，2026；DOI 10.1609/aaai.v40i31.39865（经 scholarly 元数据核实，与 PDF 首页会议抬头一致）。
- **原始文本**：`raw.txt`，由 `scripts/extract_text.py` 按页抽取（896 行，41,164 字节），保留全部公式、表格数值、算法步骤与参考文献条目。

## 3. 翻译与工程实现说明

- **模板**：双栏 `ctexart`（`\documentclass[UTF8,twocolumn]{ctexart}`），使用技能自带 `latex_template.tex` 的完整导言区（amsmath/amssymb/amsthm/mathtools/graphicx/booktabs/array/multirow/tabularx/algorithm/algorithmicx/algpseudocode/ulem/float/rotating/hyperref 等），XeLaTeX 编译。
- **公式**：23 个编号公式，全部使用 `\label{eq:cN}` + `equation` 自动编号，正文以 `\eqref{eq:cN}` 引用，无硬编码 `\tag`。宽公式用 `\resizebox{0.94\linewidth}{!}{\( ... \)}` 包裹以避免 Overfull，同时保留自动编号。
- **表格**：3 张表格重建为可编辑 LaTeX：表 1（数据集描述，6 行）、表 2（跨双栏 `table*`，6 数据集 × 3 指标 × 11 方法）、表 3（消融实验）。数值与表头逐项按原文转录。
- **图片**：5 张图片（fig1.png–fig5.png）。`render_figures.py --auto` 未自动识别出图注（返回 0 张图），因此全部改用 PyMuPDF 按正文图注坐标手动重裁：`get_text(clip=pymupdf.Rect(...))` 定位图注、`get_pixmap(clip=...)` 裁剪，并核对左右半页墨迹比例，避免错页/错图及跨栏图半栏裁剪。所有图片配中文图注。
- **定理/算法**：定义 1、定理 1 及证明、引理 1、算法 1（AGLF，alg:a1）均完整保留并翻译为中文。
- **参考文献**：43 条 `thebibliography` 条目（`ref1`–`ref43`），与原文全部条目一一对应（含正文未显式 `\cite` 的条目，按任务要求保留）。
- **编译产物**：`面向不完整多视图聚类的跨视图锚图学习与分解.pdf`（11 页，XeLaTeX 两轮编译，781 KB），保留 `.aux`/`.log`/`.out` 便于复核。

## 4. 原文与译文差异 / 注意点

1. **中文题目为核实后拟定**，非原文已有的中文标题；作者姓名保留罗马化拼写（未音译为中文），符合论文翻译惯例。
2. **未引用的参考文献**：`ref1`（Chen 等 2023）、`ref22`（Qin 与 Qian 2025 one-pass）、`ref25`（Rudin 1976）在译文中保留于参考文献表但未在正文以 `\cite` 引用；其中 Rudin 1976 在收敛性分析中以作者—年份文字"（Rudin 1976）"出现。按任务要求"参考文献含未引用条目"保留。
3. **引文呈现方式**：原文 AAAI 风格为作者—年份括号引用，译文正文部分采用中文作者—年份表述并配套 `\cite{refN}` 命令，保证 `\cite`/`bibitem` 一一对应。
4. **作者行折行**：为避免 Overfull hbox，中文译文中作者单位与邮箱按语义分行排版。
5. **跨栏表格与宽公式**：表 2 使用 `table*` + 缩小 `\tabcolsep` + `\resizebox`；表 3 用 `\resizebox{\linewidth}{!}` 包裹；宽公式用 `\resizebox` 包裹。均为排版需要，内容与原数值一致。
6. **原图坐标**：原文图 1 为跨双栏四子图，图 2–5 为单栏；裁图时据此分别使用整页宽或单栏宽区域。
7. **编译告警**：编译日志存在若干 Underfull hbox（断行留白偏大）与 5 处字体缺字告警（`U+0006`，来自公式定界符字体映射），均不影响正文、公式、表格的可见内容；任务要求的 Overfull=0、Undefined=0、LaTeX Error=0 均为 0，判定通过。

## 5. 质量检查结论

| 检查项 | 结果 |
| --- | --- |
| `scripts/check_tex.py` | begin/end 51/51；cite/bibitem 匹配（40 处引用，43 条，3 条按约定未引用）；labels/refs 匹配；5 张图路径有效；OK，无错误 |
| XeLaTeX 编译 | Overfull hbox = 0；Citation undefined = 0；Reference undefined = 0；LaTeX Error = 0 |
| 内容统计（译文 tex） | 5 个 section、12 个 subsection、23 个编号公式、29 处 `\eqref`、5 图、3 表、43 条参考文献、1 定理、1 引理、1 算法 |
| 输出 PDF | 11 页（原文 9 页），781 KB，可读，图表完整 |

**结论**：译文工程满足"完整翻译 + 可编辑 LaTeX + 图表公式编号正确 + 本地编译通过"的质量标准，可交付。
