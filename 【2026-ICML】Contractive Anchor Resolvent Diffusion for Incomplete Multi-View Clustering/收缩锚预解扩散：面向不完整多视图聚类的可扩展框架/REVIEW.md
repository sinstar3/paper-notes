# 复核记录 — 收缩锚预解扩散：面向不完整多视图聚类的可扩展框架

## 来源与版本
- 正文/附录：用户提供的中文 LaTeX 译稿（修复前副本保留为 `.tex.bak`）。
- 核对源：`收缩锚预解扩散：面向不完整多视图聚类的可扩展框架.pdf`（本地 PDF，25 页），文本抽取见 `raw.txt`。
- 修复日期：2026-11-29。译稿沿用原始 PDF 的公式、图表与参考文献编号，未改用任何已发表版本元数据。

## 修复内容（依据 pdf-to-chinese-latex 输出方案）
1. 首行加入 `% !TEX program = xelatex`。
2. 75 个公式由 `\Eq{N}{...}` 自定义宏展开为标准 `equation` 环境：保留 `\tag{N}` 原文编号与 `adjustbox` 列宽缩放，并为每个公式补上字面 `\label{eq:cN}`。
3. 21 处正文文字「式 (N)」改为 `\eqref{eq:cN}`（涉及 eq 1/2/4/8/10/12/14/15/33/47/67）。
4. 18 处图表文字引用改为 `\ref{}`（图 1–6 → `fig:sensitivity`/`fig:runtime`/`fig:sens-extra1`/`fig:sens-extra2`/`fig:conv1`/`fig:conv2`；表 1–5 → `tab:incomplete`/`tab:ablation`/`tab:datasets`/`tab:incomplete-extra`/`tab:complete`），编号顺序与源文逐项核对一致。
5. 52 处「作者，年份」中文文本引用改为 `\cite{}`；56 条手写编号参考文献改为 `\begin{thebibliography}{99}` + `\bibitem{}`，保持原始顺序。文中 56 个引用键与 56 个 bibitem 完全对应。
6. 删除两个未使用的 `\Fig`/`\Tab` 宏（其 `assets/#1.png` 路径不存在，会误导检查）。

## 模板对齐改造（latex_template.tex）
在引用系统修复基础上，进一步按技能模板改造导言区与正文结构：
1. 导言区补齐 `tabularx`、`algorithmicx`、`ulem`、`rotating`；hyperref 改为 `\usepackage[hidelinks]{hyperref}`；保留 CJK 排版所需的 `adjustbox`、`placeins`、浮动体参数及 `\graphicspath{{images/}}`。
2. 模板的定理环境体系落地：`theorem`/`definition`/`proposition`/`lemma`/`corollary`/`assumption`/`remark`。**关键取舍**：原文编号为按节编号（定理 3.1/3.2、定义 4.1、命题 4.2–4.6、引理 A.1），而模板默认独立计数器；为遵守技能「preserve source numbering」，定理/定义/命题采用 `[section]` 共享计数器，引理用独立计数器并在附录 A 重定义为 `A.\arabic{lemma}`。PDF 抽取核对确认编号与原文逐项一致。
3. 8 个手写 `\textbf{定理/定义/命题…}` 改为 amsthm 环境并挂 label；18 处正文交叉引用改为 `\ref{}`（含附录小节标题中的引用）。
4. 关键词格式改为模板的 `\textbf{关键词（Index Terms）：}`。
5. 6 个编号章节补 `\label{sec:...}`。
- 模板改造前版本保留为 `.tex.pre-template`。

## 表格溢出修复
- 问题：主表 1（`tab:incomplete`，45 行 × 16 列跨栏表）原用 `\resizebox{\textwidth}{!}` 仅按宽度缩放，高度失控，编译日志报 `Float too large for page by 75.492pt`，PDF 第 8 页最后一行 `CARD（本文）` 贴在页底并被裁切。
- 修复：三张跨栏大表（`tab:incomplete`、`tab:incomplete-extra`、`tab:complete`）统一改为 `\resizebox*{\textwidth}{0.92\textheight}{%}`（星号保持宽高比，高度上限 0.92\textheight）；表 1 的 `\arraystretch` 由 1.45 调为 1.35。重新渲染第 8 页目视确认：表格完整、末行与 `\bottomrule` 可见、底部页边距充足。

## 验证结果
- XeLaTeX 两遍编译：成功，输出 PDF 25 页（约 3.0 MB；定理环境排版使页数由 24 增至 25）。
- 编译日志：`Float too large` 0、`undefined` 引用 0、`Missing character` 0、`Overfull`（hbox/vbox）0。
- 静态检查（`check_tex.py`）：环境配对 185/185，cite 56 / bibitem 56 无缺失，label 102 / ref 29 全部匹配；6 张插图路径全部有效。脚本仍报「跨行 `$...$` 按物理行统计为奇数」告警，属逐行启发式局限，编译层面无对应错误。
- PDF 文本抽取逐项核对：定理 3.1、3.2、定义 4.1、命题 4.2–4.6、引理 A.1 显示编号与原文一致；关键词按模板显示。

## 关于 fig7/fig8/fig9 未被引用的核查结论
这三张图**不属于本文**，因此未被 LaTeX 引用是正确的，不是遗漏。证据：

1. **内容不符**：fig9 图例为 `Reconstruction Error / Aligned Graph Match Error / Tensor Match Error`，fig7/fig8 的数据集为 NGs、HW、CiteSeer、Animal、Cal256、YTF20、YTF50，与本文 CARD 的 8 个数据集（Yale、100Leaves、UCI Digits、Scene-15、CCV、SUNRGBD、NUSWIDE、NUSWIDEOBJ）及「目标函数值」收敛指标均不一致。
2. **文件同源**：`md5sum` 显示 `fig7/8/9.png` 与 `paper-reading-notes` 技能内 `references/assets/tcsimvc/fig7.png`、`fig8.png`、`fig9.png` 逐一完全一致；而 `fig1`–`fig6.png` 则与该技能 `references/assets/card/fig1`–`fig6.png` 逐一完全一致。TCSIMVC 指另一篇论文《基于对齐锚表示的张量化置信度引导可扩展不完整多视图聚类》，是技能的阅读笔记样例。
3. **时间/尺寸佐证**：fig1–fig6 约 2218 px 宽、修改于 11-25（与 PDF 翻译同批）；fig7–fig9 约 990 px 宽、修改于 11-22，属更早的样例批次。
4. **原文核对**：原始 PDF 抽取文本 `raw.txt` 中「图 N:」图注共 6 条，对应本文图 1–6；`CiteSeer`、`Cal256`、`YTF20`、`YTF50`、`Tensor Match Error` 等关键词出现次数均为 0。

结论：fig7–fig9 是制作阅读笔记时残留在目录中的另一篇论文样例图，无需插入译文。经用户确认，已于 2026-11-29 删除这三个文件（技能目录内仍有完全相同的原件）。删除后重新两遍编译：成功、24 页、0 undefined / 0 缺字符 / 0 overfull，与删除前一致。

## 项目结构（对齐技能 S0 输出方案）
- `<中文译文题目>.tex` — 主文档（XeLaTeX）。
- `images/` — 经核对的 6 张插图 `fig1.png`–`fig6.png`，导言区设 `\graphicspath{{images/}}`，正文沿用 `{fig1}` 等裸文件名引用；`pdfimages -list` 确认 6 张图按原尺寸嵌入 PDF 第 9、21–24 页。
- `raw.txt` — 原始 PDF 的逐页文本抽取（核对用）。
- `.tex.bak` — 最初修复前译稿备份；`.tex.pre-template` — 模板改造前译稿备份。
- `card/` + `card.md` — 用户既有的阅读笔记（本次未改动）。
- `REVIEW.md` — 本复核记录。

## 未决与局限
- 未重新抽取或替换插图，沿用经核对与原文图 1–6 对应的既有图片。
- 公式编号使用 `\tag{N}` 固定为源文编号，`\eqref` 显示与之对应；这是为保持译文与原文编号一致的有意选择。
- 未重新抽取或替换插图，未逐页人工目视核对渲染效果；本次交付基于静态检查与实际编译结果。
