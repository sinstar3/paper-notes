# 译文与原文差异审查记录（translation-review）

## 审查对象

- 原文：`Deep variational incomplete multi-view clustering.pdf`（论文文件夹根部；PDF SHA-256 `5efd6fccb296bdc50d048cf0a1da6adaed2e090591b46990b1309d7c2a94de2a`）
- 译文：`信息论引导的深度变分不完整多视图聚类.tex`（XeLaTeX，ctexart 双栏 A4；13 页；SHA 见下）
- 审查日期：2026-12-19 (Asia/Shanghai)
- 审查状态：PASS（check_tex.py 通过；两遍编译无 `(??)`、无致命错误；溢出 0 pt >10）

## 一、题目与身份核实

- 原文英文题名（PDF 标题区与 ACM Reference Format）：**Deep Variational Incomplete Multi-View Clustering with Information-Theoretic Guidance**。
- 核实中文题目：**信息论引导的深度变分不完整多视图聚类**，与 parent 指示一致，忠于原题（含"信息论引导""深度变分""不完整多视图聚类"三要素，未漏译 Information-Theoretic Guidance）。
- 重要差异（已记录，不改动文件夹名）：论文文件夹名标注 **【2024-AAAI√】**，但 PDF 正文的页眉为 "MM '25, October 27–31, 2025, Dublin, Ireland"，ACM Reference Format 写 "Proceedings of the 33rd ACM International Conference on Multimedia (MM '25)"、页码 1–10、DOI `10.1145/3746027.3755970`。官方 DOI 页与 ACM MM 2025 accepted-papers 页均核实到该题名。即该 PDF 实为 **ACM MM 2025** 论文，而非 AAAI-24；AAAI-24 的 *Deep Variational Incomplete Multi-View Clustering: Exploring Shared Clustering Structures*（AAAI 38(14):16147–16155）在本 PDF 参考文献中列为 [30]，是被引而非本文。按"忠于原文"原则，译文题目与元信息以 PDF 正文为准；文件夹名差异仅在此记录，未修改任何其他论文或目录。

## 二、章节完整性对照

| 原文顶级章节（PDF） | 译文中对应章节 | 状态 |
|---|---|---|
| 1 Introduction | 一、引言 | 有 |
| 2 Related Work | 二、相关工作 | 有 |
| 3 Methodology | 三、方法 | 有（含 3.1–3.5 全部小节） |
| 4 Experiments | 四、实验 | 有（含 4.1–4.5 全部小节） |
| 5 Conclusion | 五、结论 | 有 |
| Acknowledgements / References / Appendix 引述 | 致谢 / 参考文献 / 附录引用 | 有（附录未译出，正文以"见附录"引用，与原文处理方式一致） |

顶级章节齐备，无缺章。术语交叉核查：译文中出现的专有术语（如 Wasserstein 重心、证据下界、变分自编码器、信息瓶颈、互信息、专家乘积 PoE、t-SNE 等）在原文 `_columns.txt` 中均可找到对应英文词或其缩写；未发现"译文有而原文零次出现"的跨论文粘贴迹象。

## 三、公式与编号

- 原文印刷编号 (1)–(23) 全部保留；译文公式 `\label{eq:cN}` 共 23 个，按译序重编号为 (1)–(23)，与原文印刷编号一一对应；因译文公式顺序与原文一致，未额外使用 `\tag{N}`。
- 两遍 xelatex 编译后 `(??)` 计数为 0，交叉引用全部解析；log 中 `! `、`Fatal`、`Emergency`、`LaTeX Error` 计数为 0。
- 排版修正记录（不改变内容）：
  - 原 eq:(15)（MWB 的闭式解，单行过长）在初版编译产生 131.7 pt 的 Overfull；已用模板 `\fitmath{...}` 包裹该行，编译后 Overfull >10 pt 项为 0。
  - 参考文献 [1] 中的裸 URL 在初版编译产生 13.7 pt Overfull；已改为 `\url{...}`（内容不变）。
  - 参考文献 DOI 中的裸下划线 `_` 导致 `! Missing $ inserted.`；已在 thebibliography 环境内转义为 `\_`（仅排版转义，DOI 文本语义不变）。
- 多行公式一律用 `\( ... \)` 或 equation 环境分隔，未出现 check_tex.py 判定的 ODD 多行 `$...$`。

## 四、图表差异核实

- 图片：原文 Fig.1（模型框架）、Fig.2（t-SNE）、Fig.3（参数分析）均从原 PDF 裁切（跨双栏 bbox 全宽裁切，figures 用 `figure*` 跨栏）；译文中图注已译为中文并保留原图号。渲染后检查：Fig.1/Fig.2 跨页双栏，左右半墨迹覆盖均非零；Fig.3 单栏位于右栏；页边距 x<30pt 与 x>580pt 墨迹为 0，未越界。
- 表格：原文 Table 1（六数据集四缺失率性能）与 Table 2（消融）均为跨双栏全宽表格（x≈53→521/515），裁切清单标 `span=full`，译文中以 `table*` 跨栏重建为可编辑 LaTeX（Table 1 另存 `_table1.tex` 生成脚本），保留原表号、完整表头、数值与表注。PyMuPDF `get_text(clip)` 校验确认裁剪区含完整表头、数值与表注，未发生"全宽 bbox 放单栏导致右半丢失"的问题。
- 表注中的统计学标记（原文对最佳结果加粗、次优加下划线）在可编辑 LaTeX 中以 `\textbf{}` 与 `\underline{}` 复现；数值逐格核对无出入。

## 五、疑似笔误 / 不一致清单

| 项 | 原文情况 | 处理 |
|---|---|---|
| 文件夹标注 AAAI-24 vs PDF 正文 ACM MM 2025 | 见第一节身份核实 | 以 PDF 正文为准，不改文件夹名，仅记录 |
| 原文 Table 1 中个别数据集名在正文/表注写法不完全统一（如 Caltech7-5V 等） | 按表题原文拼写 | 译文沿用原表写法，未擅自统一 |
| 原文公式 (2) 的符号 $\hat{z}$ / $z$ 在不同位置复用 | 属原文常见记号重载 | 译文保留原记号，未做"修正" |
| 原文附录（标准差、数据集统计、资源占用）未在本地 PDF 正文给出 | 正文仅引用"见附录" | 译文与笔记均不虚构具体数值，笔记的 evidence-ledger.md 已标为未核实 |

除上表所列（均为版本标注差异或原文固有的记号复用，非译文错误）外，未发现译文与原文的内容性差异、漏译或错译。

## 六、版本与哈希

- 译文 TEX：`信息论引导的深度变分不完整多视图聚类.tex`（48,612 bytes）
- 译文 PDF：`信息论引导的深度变分不完整多视图聚类.pdf`（760,151 bytes，13 页）
- 本记录对应编译为 2026-12-19 00:44 的第三遍（最终）编译；之后未再修改 TEX。

## 结论

译文忠实覆盖原文全部章节、公式 (1)–(23)、三图两表与参考文献；题目核实无误（唯一需上报的差异是文件夹 AAAI-24 标注与 PDF 实际 ACM MM 2025 不符，已按忠于原文原则处理并记录）。Stage A 审查 PASS。
