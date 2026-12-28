# 译文审查记录（Translation Review Record）

- 生成日期：2026-11-30
- 版本：v1（最终交付版）
- 审查状态：**通过（PASS）**
- 主文件：`面向不完整多视图数据的谱扰动方法.tex`
- 编译产物：`面向不完整多视图数据的谱扰动方法.pdf`
- 原文：`../Spectral Perturbation Meets Incomplete Multi-view Data.pdf`（IJCAI 2019, 7 页, 612×792pt）

## 文件来源
- 全文中文翻译依据原文 PDF 逐页提取文本（`raw.txt`，pymupdf 按页抽取，36034 字符）人工忠实翻译。
- 图片 `images/fig1.png`（全文跨栏图 1）、`images/fig2.png`（单栏图 2）从原 PDF 第 6 页按坐标裁剪，未经内容改写。
- 表 1、表 2 重建为**可编辑 LaTeX 表格**；数值逐项按原 PDF 文本层坐标核对（见"原文与译文差异"）。
- 原文作者：Hao Wang, Linlin Zong, Bing Liu, Yan Yang, Wei Zhou；核实题目中文译名："面向不完整多视图数据的谱扰动方法"；DOI 10.24963/ijcai.2019/510。

## 静态校验（check_tex.py，最终版）
- begin/end 平衡：41/41 ✓
- cite ↔ bibitem：cited=28, bibitems=29；唯一未引用条目 `Mohar1991` 在原文参考文献中亦未被正文引用（保留以保持文献完整性）✓
- labels=28, refs=13；所有 \eqref 目标均存在 ✓
- includegraphics：2 个引用，2 个图片文件存在且头部合法 ✓
- 结论：`OK: no issues detected.`

## 本地编译（XeLaTeX）
- 使用 `scripts/compile_pdf.py <中文子文件夹> --main 面向不完整多视图数据的谱扰动方法.tex --keep-aux`，XeLaTeX 两遍编译成功。
- 输出 PDF：**9 页**（545.2 KB），双栏 `ctexart[UTF8,twocolumn]` 模板保持不变。
- 最终日志：Overfull \hbox > 10pt 的条目 **0 个**（仅余字号/中文断行引起的 <10pt 微小 box）；Undefined citations/references：0；无缺字或浮动体溢出。
- 曾出现并已修复的问题：① `\usepackage{enumerate}` 不支持 `label=`，编译报 `Missing number, treated as zero`，改用 `enumitem`；② 式(1)附近长公式过宽，改为 multline 分行；③ 表 2 数值列在 tabularx 下粘连，改用 `resizebox` + 定宽 `tabular`；④ 表 1 三个自然不完整数据集实例数漏抄（详见下）。

## 原文与译文差异（忠实性核对）
1. **公式编号对齐原文**：原文仅式 (1)–(8) 有编号，译文以 `\label{eq:c1}`…`\label{eq:c8}` + `\eqref` 自动编号与之对应；命题 2、定理 1/2、推论 1 的推导展示与 P_M/P_Ω 定义按原文为不编号展示公式（用 `\[...\]`），未硬编码 `\tag`。
2. **表 1 数据修正**：原 PDF 中 3Sources/BBC/BBCSport 的实例数 n 分别为 **416 / 2225 / 737**（原文 PDF 文本层坐标核实：y=117/126/135, x≈394），初稿误写为簇数 6/5/5，已修正；数据集来源脚注 a–f（UCI/flowers/NYU/FaceData/3sources/segment URL）按原文脚注补齐。
3. **表 2 数值**：全部 36 个 ACC/NMI 均值±标准差逐项核对原文（如 PIC 在 3Sources 上 88.08±1.22 / 73.50±1.45、BBC 87.03±0.05 / 70.12±0.02、BBCSport 76.02±5.28 / 75.12±2.05），与原文一致；跨双栏表格用 `table*`，保留全部表头与数值。
4. **图片布局**：图 1 为跨双栏（`figure*`，原图横向 x≈54→558）、图 2 为单栏（`figure`，x≈315→558），裁剪范围与原文一致，配中文图注。
5. **正文**：引言、预备知识、所提方法（相似度生成/补全/一致性学习/扰动风险/优化）、实验（数据集/基线/设置/玩具数据/真实数据/参数研究）、结论、致谢、29 条参考文献齐全；无删节、无新增超出原文的主张。
6. 译文按中文表达习惯重排语序，未改变任何数学含义、实验数值或结论强度；"次优"等表述均已避免，采用"对比方法中 X 的值为…"式客观描述。
