# 翻译审查记录 · RIMVC

## 基本信息

- **生成日期**：2026-12-02
- **版本**：v1.0（完整 S0→S1→S2 流程交付版）
- **审查状态**：通过（check_tex 全绿；XeLaTeX 本地编译 Overfull=0 / Undefined=0 / LaTeX Error=0）
- **原文**：*Robust Representation Learning for Clean Feature Discovery in Incomplete Multi-View Clustering*，Ping Hu, Chenggang Lu, Rui Zhang, Haijun Yan, Yesong Xu，*Advanced Intelligent Systems*, 2026, 8:e70462，DOI 10.1002/aisy.70462（17 页，Wiley 双栏）
- **核实中文题目**：面向不完整多视图聚类中干净特征发现的鲁棒表示学习（文件名与 `\title` 均用此名）
- **作者/venue 核实**：用 scholarly_get（Crossref+OpenAlex）与 PDF 首页交叉核对：作者顺序、单位（¹安徽工程大学计算机与信息学院，²安徽工程大学人工智能学院，芜湖，中国）、通讯作者 yesong_xu@ahpu.edu.cn、收稿 2025-12-12 / 修回 2026-05-11 / 录用 2026-06-15，均一致，无差异。

## 文件来源

- 原始按页文本：`../_s0/raw.txt`（`extract_text.py` 生成；双栏文本交错、行内公式逐字符打乱，仅用于定位）。
- 连贯阅读顺序文本：`../_s0/coltext.txt`（pymupdf `get_text('blocks', sort=True)` 按左右栏重排并过滤页脚水印；正文翻译以此为准）。
- 图片：S0 先 `render_figures.py --auto`，但其图注定位错页/错图号（fig1/4/6/7 fallback 到相邻页），**一律按正文图注坐标用 pymupdf `get_pixmap(clip=Rect)` 手动重裁**（3× 分辨率、纯栅格图，逐图 get_text(clip) 为空验证）：fig1 p2 (54,491,542,707)；fig2 p13 (57,413,538,530)；fig3 p13 (52,586,543,707)；fig4 p14 (52,32,543,139)；fig5 p14 (53,186,542,329)；fig6 p15 (79,32,516,300)；fig7 p16 (52,32,543,154)。放 figure*/table* 用完整页宽裁剪，单栏用窄裁剪。
- 表格：`extract_tables.py` 未直接采用；表 3–7 数值用正则从 raw.txt 解析为 `tables.json`（每表 15 行 = 5 比例 × 3 指标 × 10 方法 × (均值,标准差)），逐格与 PDF 核对后重建为可编辑 LaTeX（`table*` + `resizebox`）。表 1、2、8 手工重建。
- 参考文献：原文 43 条全部保留原序与原文语言，用 `\bibitem{refN}` 一一对应，含未直接引用的条目（如 ref32 在结论"基于锚点的图学习"处补引，使 cited=bibitems=43）。

## 译文规格

- 双栏 `ctexart`：`\documentclass[UTF8,twocolumn]{ctexart}` + 技能模板完整导言区；首行 `% !TEX program = xelatex`。
- 公式：原文编号 (1)–(29) 全部保留，统一 `\label{eq:cN}` + `equation` 自动编号，正文 `\eqref` 引用，无硬编码 `\tag`。宽公式用 `\resizebox{0.94\linewidth}{!}{\(...\)}` 包裹（resizebox 内 aligned 显式数学模式），保证 Overfull=0。
- 图：7 张，均配中文图注与 `\label{fig:fN}`；跨栏图用 `figure*`。
- 表：8 张（表 1、2 单栏 table；表 3–8 跨栏 table*），重建为可编辑 LaTeX，保留数值、表头、精度、比例与均值±标准差结构；跨栏宽表用 `resizebox{\textwidth}` 防溢出。
- 算法：Algorithm 1 用 `algorithm + algpseudocode`，变量名与式号引用与原论文一致。
- 引理/定理：原文未含编号 theorem/lemma 环境（模板已备而不用）；KKT 推导以正文文字保留。

## 校验结果

| 项 | 结果 |
|---|---|
| `check_tex.py` | OK: no issues detected（begin/end=72/72，cite/bibitem=43/43，labels=50，refs=32，images=7 valid=7） |
| XeLaTeX 编译 | 成功，17 页，1952.2 KB |
| Overfull hbox / vbox | 0 / 0 |
| LaTeX Error / Missing character | 0 / 0 |
| Undefined citations / references | 0 / 0 |
| 公式数 / 图片数 / 表格数 / 算法数 / 文献数 | 29 / 7 / 8 / 1 / 43 |

## 原文译文差异与疑点（保留原文，未擅自"修正"）

1. **λ 取值**：原文参数节写 $\lambda=1=\sqrt{\max(d_v,n)}$，为 PDF 文本提取噪声，语义应为 $\lambda=1/\sqrt{\max(d_v,n)}$（遵循 RPCA 惯例）；译文按语义写为 `1/\sqrt{\max(d_v,n)}`，此处为提取噪声的正常还原，非实质性改写。
2. **式 (4) 距离项**：原文式 (4) 用 $\|\hat{x}^v_i - x^v_j\|^2$（$\hat{x}$ 与原始 $x$ 混用），译文逐字保留该写法，未统一为 $\hat{x}$–$\hat{x}$。
3. **式 (15)/(16) U 子问题**：原文明确说明"omit this term when updating $U^v$"（省略 $\gamma$ 非线性项以保证闭式解）；译文保留式 (15) 含 $\gamma$ 项、式 (16) 为省略后的版本，并把原文英文短语译为"允许/允许如下替代闭式更新"。
4. **式 (18) 中 $d^v_{ij}$**：原文定义 $f^v_{ij}=\|u^v_i-u^v_j\|^2-2\gamma d^v_{ij}$ 且 $D^v=\zeta^v(U^v,\Omega^v)$，其中 $d^v_{ij}$ 疑为矩阵 $D^v$ 元素的提取/记号不一致；译文按原文字面保留 $d^v_{ij}$ 与 $D^v$ 两处写法，未推断统一。
5. **MSRCV1 样本数**：正文描述 240 幅图 8 类、取 7 类每类 30 样本（即 210），表 2 记 210/7；译文照录两处，正文与表格数值各自保留原文，二者为"全集 vs 实验子集"关系，非矛盾。
6. **式 (22)/(23) 排序分段解**：PDF 文本提取将分段大括号与下标打乱，按 `sort=True` 逐行重读后重建为 KKT 升序分段形式与 $s^{v*}_{i,j}=(f^v_{i,k+1}-f^v_{i,j})/(k f^v_{i,k+1}-\sum_{h=1}^{k}f^v_{i,h})$；语义与原文一致，个别下标以语义还原。
7. **表 3–7 标准差 0.00**：原文说明因波动小于 $10^{-4}$ 四舍五入为 0，译文照录全部 0.00，未改动。
8. **表 3–7 方法"Ours"**：译文中统一写作 `RIMVC`（即原文 Ours 列），对比方法名保留英文缩写（GREATF、NGSP-CGL 等），与原文表格列头一致。
9. **页脚下载水印**：原文每页含 Wiley Online Library 下载水印与版权行，译文按技能规范略去，不影响正文。

## 清理说明

S1 过程中使用的临时脚本/文本（`_s0/_gen_tables.py`、`_s0/_coltext.py`、`_s0/_fix_tex.py`、`_s0/_fix_overfull.py`、`_s0/p1.tex`、`_s0/p2.tex`、`_s0/coltext.txt`、`_s0/tables.json`、`_s0/tables_tex.tex`、`_s0/_crop_figs.py`、`_s0/_figure_includes.tex`、`_s0/_inspection.html` 及 `_inspect_*.png`）已在交付前清理；主译文目录仅保留 `.tex`、编译产物 `.pdf` 及 `images/`、`raw.txt`、`review/`。`code/` 目录、数据集与其他论文文件未触碰。
