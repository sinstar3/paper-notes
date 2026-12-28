# 翻译审查记录 / Translation Review

## 基本信息

| 项目 | 内容 |
| --- | --- |
| 生成日期 | 2026-11-30 |
| 版本 | v1（最终交付版） |
| 任务类型 | 英文论文 → 中文 LaTeX 全文翻译（仅翻译，不含研读笔记/HTML） |
| 原文题目 | One-step incomplete multi-view clustering via imputed anchor graph discretization |
| 译文中题目 | 基于插补锚图离散化的一步式不完整多视图聚类 |
| 主文件 | 基于插补锚图离散化的一步式不完整多视图聚类.tex |
| PDF | 基于插补锚图离散化的一步式不完整多视图聚类.pdf（20 页，约 3.87 MB） |

## 原文与作者核验

- 通过 scholarly_get 与网络检索交叉核验：题名、作者与出处一致。
- 作者：Jinghan Wu, Rankun Chen, Haoran Wang, Xuetao Zhang, Ben Qiang Yang, Badong Chen（吴静涵、陈 rankun、王浩然、张雪涛、杨本强、陈巴东，正文保留罗马化姓名并给出中文对应）。
- 期刊：Knowledge-Based Systems（KBS），卷 333，文章编号 114935，2026 年（在线发表 2025-11-25，刊期 2026-01-30）。
- DOI：10.1016/j.knosys.2025.114935。
- 核验来源：ScienceDirect（pii/S0950705125019732）、西安交大学者主页、researchr.org/publication/WuCWZYC26。

## 原文—译文差异说明

1. **题目与文件名一致**：中文题目、`.tex` 文件名与 `\title{}` 三者统一为“基于插补锚图离散化的一步式不完整多视图聚类”。
2. **完整全文翻译**：摘要、关键词、引言、相关工作、方法（含 47 个公式）、实验（含表 1、表 2、算法 1）、结论、致谢与全部 56 篇参考文献均译出；公式符号、变量与原文逐一对应，未做删减。
3. **双栏版式保留**：`\documentclass[UTF8,twocolumn]{ctexart}` 保持原文双栏结构。
4. **公式交叉引用**：全部 47 个公式使用 `\label{eq:cN}` + `\eqref{eq:cN}` 自动编号，未使用硬编码 `\tag`。
5. **表格可编辑重建**：表 1（数据集描述）与表 2（全部数据集 × 9 种方法 × ACC/NMI/Purity × 10%/30%/50% 缺失率）均以 LaTeX `tabularx`/`booktabs` 重建，含全部数值、表头与加粗最优结果。为消除溢出，表 2 采用 `\tiny` 字号、`\tabcolsep=0.1pt`、`0.975\linewidth`。
6. **公式排版处理**：18 个过长公式在内层用 `\resizebox{0.94\linewidth}{!}{\( ... \)}` 缩放（外保留 `equation`/`\label`），既保证不出栏又保留可编辑 LaTeX；两处超长正文行用 `\resizebox` 收进栏宽。
7. **文献引用一一对应**：`\cite` 与 `\bibitem`（ref1–ref56）严格 1:1，56 条全部保留，`check_tex.py` 校验 cited=56 / bibitems=56。
8. **图注中文化**：10 幅图的图注均译为中文；图内英文标注无法编辑，属原图固有内容，未做修改。

## 图片裁切记录

原始 PDF 共 15 页，`render_figures.py --auto` 自动裁切的 fig2/3/7/8/9/10 右侧被截断（绘图延伸到 x≈552.9，自动裁切止于 x=515/469/382），fig1/4/5/6 含英文图注。因图像无法直接查看，改用 PyMuPDF 文本边界（`get_text(clip=Rect)` 与 ink 覆盖率）核验后进行手工重裁，全部图注统一改由 LaTeX 中文图注提供：

| 图 | 页 | 裁切矩形 (x0,y0,x1,y1) | 宽高比 | 说明 |
| --- | --- | --- | --- | --- |
| fig1 | 3 | (40,55,558,186) | 3.95 | OIMC-IAGD 框架图 |
| fig2 | 9 | (40,190,558,474) | 1.82 | 各数据集计算时间相对对数 |
| fig3 | 10 | (40,212,558,527) | 1.64 | 收敛曲线（值归一化到 [0,1]） |
| fig4 | 11 | (115,55,481,301) | 1.49 | Mnist4 10% 的 Z̃ᵥᵀZ̃ᵥ 与 ZᵥᵀZᵥ 可视化 |
| fig5 | 11 | (115,328,481,575) | 1.48 | Mnist4 30% 的 Z̃ᵥᵀZ̃ᵥ 可视化 |
| fig6 | 12 | (115,55,481,301) | 1.49 | Mnist4 50% 的 Z̃ᵥᵀZ̃ᵥ 与 ZᵥᵀZᵥ 可视化 |
| fig7 | 12 | (40,330,558,651) | 1.61 | WebKB+Mnist4 上不同锚点数 |
| fig8 | 13 | (40,56,558,374) | 1.63 | 不同 λ |
| fig9 | 13 | (40,401,558,723) | 1.61 | 不同 β |
| fig10 | 14 | (40,52,558,372) | 1.62 | 不同 γ |

核验方式：所有裁切图内均无烘焙英文图注（裁切区文本为空），绘图墨迹水平范围 x≈42.9–552.9 完整覆盖。fig1/4/5/6 为单栏图（figure），fig2/3/7/8/9/10 为双栏宽图（figure*）。

## 校验与编译结果

- `python scripts/check_tex.py <tex>`：begin/end=96/96，cited/bibitems=56/56，labels=66/refs=11，images=10/10 valid，**OK: no issues detected**。
- `python scripts/compile_pdf.py <项目目录> --main "基于插补锚图离散化的一步式不完整多视图聚类.tex" --keep-aux`：XeLaTeX 两遍编译，**20 页**，约 3.87 MB。
- 编译日志 grep：**Overfull \hbox = 0**（>10pt 溢出 = 0），Undefined references = 0，LaTeX Error = 0，Missing $ = 0。早期 486 处 Overfull 已通过缩放公式、缩小表格字号/列宽、缩短正文行等方式全部消除。
- 注：曾出现一次因 brace 写错导致的失败编译（5 页快照），已修复并用显式 `--main` 重编至最终 20 页；上表数据取自最终日志。

## 已知限制

- 图片内嵌英文标注不可编辑，中文翻译仅覆盖图注与正文。
- 表 2 数值极密，采用 `\tiny` 字号保证不出栏；建议最终在 PDF 阅读器中目视复核可读性。
- 本记录由 LaTeX 静态检查与编译日志生成，未经 PDF 逐页目视审阅（当前环境无法查看图像）。
