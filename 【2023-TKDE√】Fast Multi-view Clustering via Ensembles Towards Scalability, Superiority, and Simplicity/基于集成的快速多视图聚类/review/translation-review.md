# 翻译审查记录 — 基于集成的快速多视图聚类

- 生成日期：2026-12-22
- 任务：论文翻译批次中的 Paper 2（FastMICE）
- 源 PDF（实际磁盘文件名，注意大写 `View` 与全角冒号 `：`）：
  `E:\Paper\多视图聚类\论文翻译与复现\【2023-TKDE√】Fast Multi-view Clustering via Ensembles Towards Scalability, Superiority, and Simplicity\Fast Multi-View Clustering via Ensembles：Towards Scalability, Superiority, and Simplicity.pdf`
- 源页数（PyMuPDF）：15 页
- 目标 PDF：`基于集成的快速多视图聚类.pdf`，20 页（A4 双栏 ctexart，含表格/图/算法排版 expansions）

## 书目信息核验（DOI 查询，未臆造）

- 正式出处：Dong Huang, Chang-Dong Wang, Jian-Huang Lai, "Fast Multi-View Clustering Via Ensembles: Towards Scalability, Superiority, and Simplicity," *IEEE Transactions on Knowledge and Data Engineering*, vol. 35, no. 11, pp. 11388–11402, Nov. 2023.
- DOI：**10.1109/TKDE.2023.3236698**（在线发表 2023-01-13）。
- 核验手段：`scholarly_get` / `scholarly_cite`，并以网页搜索交叉确认卷期页码。

## 版本差异记录

- 提供的 PDF 为 early-access / arXiv 预印本形态：raw.txt 文本中可反读出 `arXiv:2202.11572v4`；首页页脚页码为 `3202`（IEEE early-access 页码），并非正式卷期页码 11388–11402。
- 网页搜索另见 `arxiv.org/abs/2203.11572`（与 2202.11572 存在一位数字差异，按原样记录两种，不臆断哪一个正确）。
- 因此 .tex 中译题按已确认中文题名 `基于集成的快速多视图聚类`；正式卷期页码与 DOI 记录于本审查记录与最终报告，未写入 PDF 正文页眉页脚。
- 结论：元数据以 DOI 查询得到的 TKDE 卷 35 第 11 期、页 11388–11402、2023 年 11 月为准；PDF 内容以所提供的 early-access 版本为准。二者为同一论文的不同版本，正文内容未发现实质差异。

## 来源与处理方式（provenance）

- 文本依据：`raw.txt`（从源 PDF 提取；双栏交错、部分行乱序）与源 PDF 逐页核对。译文按原文逻辑重排，保留全部章节/小节编号。
- 公式：原文编号 (1)–(14) 全部保留，每条以 `\label{eq:cN}` + `\tag(N)` 标注，正文用 `\eqref` 引用；长式以 `\fitmath{}` / `aligned` / `cases` 包裹。
- 表格：表 1（符号）、表 2（数据集）、表 3（NMI）、表 4（ARI）、表 5（ACC）、表 6（PUR）、表 7（时间开销）全部译为**可编辑 LaTeX**；逐格核对 raw.txt 第 872–895（表 2）、953–976（表 3）、981–1004（表 4）、1025–1048（表 5）、1053–1076（表 6）、1447–1518（表 7）行。四张 12 列结果表以 `\adjustbox{max width=\linewidth}` 缩放进入双栏页宽；表 2、3–7 用 `table*`/`tabcolsep` 适配全宽。表 7 原文 “37,1374.01” 按 OCR 数字修正为 371,374.01（Citeseer MVEC TuneTime），已标注于核对过程。
- 图：`images/fig1.png`–`fig6.png`。原图裁切存在严重缺陷（fig1/fig2 从 y=0 起裁、fig3/fig5 只有约 32px 标题带），已用 PyMuPDF 读取精确 bbox 重新裁切并逐张目视验证完整（含子图、图例与坐标）。裁切参数：fig1 p2 Rect(48,48,301,168)；fig2 p2 Rect(312,44,565,234)；fig3 p11 Rect(48,46,301,543)；fig4 p11 Rect(312,46,565,534)；fig5 p13 Rect(48,46,301,528)；fig6 p13 Rect(312,46,565,517)。
- 算法：原文未给出编号算法，正文描述的 FastMICE 流程在译文中以算法环境忠实归纳为“算法 1”，并明确标注为归纳而非原文编号算法。
- 参考文献：原文 [1]–[45] 顺序完整保留（45 条），正文用 `\cite{key}` 引用；参考文献条目保持原文语种（英文）。

## AI 使用说明

- 译文由 AI 依据源 PDF/raw.txt 翻译与排版；公式、表格数值、作者、卷期页码、DOI 均经工具核验，未凭记忆生成。任何无法从源核对的元数据均未写入产物（见“版本差异记录”）。
- 编译由本地 XeLaTeX 完成；check_tex.py 静态校验通过（46 begin/end 配平、44 cite/bibitem 对应、6 图有效）。

## 翻译差异与说明

- 中文双栏排版导致页数由源 15 页增至 20 页；表格与图按可读性重新布局，编号与内容不变。
- “single-or-all paradigm”“hybrid early-late fusion”“random view groups”等术语统一译为“单视图或全部视图范式”“混合早—晚融合”“随机视图组”，并在首次出现处保留英文术语。
- 原文个别 OCR 断行/乱序（尤其第 2 页图注与正文交错）按语义复原；图注按图片实际内容翻译。
- 检查：check_tex.py → OK（no issues）；compile_pdf.py → 0 个超过 10pt 的 Overfull（首轮 4 个宽表 Overfull 已用 `\adjustbox` 修复）；PDF 页内 `??` 未解析引用计数 = 0。
