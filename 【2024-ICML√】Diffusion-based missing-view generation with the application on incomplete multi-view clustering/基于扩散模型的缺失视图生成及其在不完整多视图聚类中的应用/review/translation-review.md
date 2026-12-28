# 翻译审查记录（Phase A）

- 生成日期：2026-12-15（Asia/Shanghai）
- 版本/轮次：XeLaTeX 双遍编译完成版（第 1 遍写 aux，第 2 遍解析 `\eqref`），21 页
- 审查状态：**通过**（`check_tex.py` 0 issues；编译 Overfull>10pt = 0；章节齐全；无跨论文污染）

## 文件来源

- 源文件：`../Diffusion-based missing-view generation with the application on incomplete multi-view clustering.pdf`（17 页，PMLR 235 已发表版）
- 抽取文本：`raw.txt`（由 `pdf-to-chinese-latex/scripts/extract_text.py` 生成，17 页 / 57734 字符）
- LaTeX 主文件：`基于扩散模型的缺失视图生成及其在不完整多视图聚类中的应用.tex`（首行 `% !TEX program = xelatex`，UTF-8 ctexart 双栏 A4）
- 模板基准：`pdf-to-chinese-latex/references/latex_template.tex`
- 图片：`images/` 下 fig1–fig10（原始 PDF 裁切），表格全部重建为可编辑 LaTeX（`table*` / `tabular*`）；`images/card/` 为阅读笔记专用截图（见 `evidence-ledger.md`）

## 标题 / 作者 / 会议核验

- 英文原题：Diffusion-based Missing-view Generation With the Application on Incomplete Multi-view Clustering
- 作者顺序：Jie Wen¹, Shijie Deng¹, Waikeung Wong*²³, Guoqing Chao⁴, Chao Huang⁵, Lunke Fei⁶, Yong Xu¹（通讯 Waikeung Wong）
- 会议/出版：41st ICML, Vienna, Austria, PMLR 235, 2024（论文首页页脚）
- 网络交叉核验：[PMLR v235 官方页](https://proceedings.mlr.press/v235/wen24c.html)（Published 2024-07-08）与 [ICML 2024 Poster 页](https://icml.cc/virtual/2024/poster/34172)；本地 PDF 即已发表版本，**无版本差异**
- 核验后中文译题：**基于扩散模型的缺失视图生成及其在不完整多视图聚类中的应用**（子文件夹、.tex/.pdf 文件名同此）

## 完整性检查

- 源文顶层章节全部译出：摘要 / 1 引言 / 2 预备知识 / 3 基于扩散模型的缺失视图生成 / 4 实验 / 5 结论 / 致谢 / 影响声明 / 参考文献 / 附录 A / 附录 B。
- 公式 (1)–(18) 全部译出并带 `\tag{N}` 复原原文编号，交叉引用 `\eqref` 双遍后解析。
- 图 1–10 全部收录并配中文图题；表 1–11 全部重建为可编辑 LaTeX（含跨栏表 2/3/4/9/10/11）。
- 参考文献完整。
- 跨论文污染检查：译文中未出现 CARD 论文术语（CARD、收缩锚、预解扩散、锚诱导超图、谱隙、吸引域等命中数均为 0）。

## 差异清单（源文 vs 译文）

1. 语言由英文译为简体中文；公式编号、图/表编号与来源保持一致。
2. 表格由 PDF 排版重建为可编辑 LaTeX 双栏/跨栏表，数值逐项按源 PDF 核对（其中源文表 3 标题写 DA-DMVG1000 而正文消融段解释为 DA-DMVG500，译文忠实保留标题原文写法，并在阅读笔记证据台账中注明该源文不一致）。
3. 作者行在译文中折为两行并使用 `\small`，以消除窄栏下的 64.6pt Overfull（原文为单行英文作者行，属于排版适配，不改变内容与顺序）。
4. 图题、表题翻译为中文；图内原有英文标注保留（图像为原图裁切）。
5. 编译修出一个未定义宏 `\Baralpha` → 在导言区新增 `\newcommand{\Baralpha}{\bar\alpha}`，仅影响渲染，不改变公式语义。
6. 添加少量 `\small` / `\tabcolsep` 用于消除表格 Overfull，均未切换单栏。

## 编译与布局

- `check_tex.py`：`OK: no issues detected.`（begin/end 配对 58/58；图片 10/10 有效；label 57 / ref 31）。
- `compile_pdf.py` 双遍：成功生成 21 页 PDF；`[LAYOUT] Overfull: 0 total, 0 above 10.0pt; Underfull: 34`。
- 渲染抽查第 1、4、9、21 页：标题、摘要、公式、跨栏表格、附录均完整无截断。
