# 翻译审查记录 · 缺失感知共识锚点超图不完备多视图聚类

- **生成日期**：2026-12-03 01:09 CST
- **原论文 PDF**：`A Consensus Anchor-Guided Hypergraph Framework for Incomplete Multi-View Clustering.pdf`（14 页）
- **译文主文件**：`缺失感知共识锚点超图不完备多视图聚类.tex`
- **译文 PDF**：`缺失感知共识锚点超图不完备多视图聚类.pdf`（12 页）
- **方法缩写**：MCAHC = Missing-aware Consensus Anchor-guided Hypergraph Clustering（缺失感知共识锚点超图聚类）

## 一、核实元数据

| 项目 | 核实结果 | 依据 |
| --- | --- | --- |
| 中文题目 | 缺失感知共识锚点超图不完备多视图聚类 | 文件夹名 / 主文件名 / `\title` / PDF 名四处一致 |
| 英文题目 | A Consensus Anchor-Guided Hypergraph Framework for Incomplete Multi-View Clustering | 原文 PDF 首页 |
| 作者 | 匿名作者（Anonymous authors / Paper under double-blind review） | 原文 PDF 首页第 6–7 行；双盲评审稿件，无可核实署名 |
| 会议/出处 | **原文首页明确写 "Under review as a conference paper at ICLR 2026"** | 原文 PDF 每页页眉（raw.txt 第 3、85、164 行等共 15 处） |
| DOI | 无（匿名在投稿件，未提供 DOI） | 原文 PDF 全文检索未见 DOI |

### 重要元数据疑点（已在译文与本次交付中审慎处理）

1. **会议出处冲突**：本地 PDF 明确标注 **ICLR 2026**（在投、双盲），但其所在根目录文件夹名带 `【2026-ICML√】` 标签。经 `scholarly_get` 核实，标题相近的正式发表版本为 ICML 2026 / PMLR v306，方法名为 **HA-IMVC**、含具名作者、摘要内容也与本地 PDF 有实质差异——**这是另一篇不同的论文**。
   - **处置决定**：本次译文**严格依据本地匿名 PDF（ICLR 2026 / MCAHC）翻译**，不把 ICML/PMLR/HA-IMVC/具名作者写入译文任何位置；此冲突仅在本审查记录中备案，供人工裁定。
2. **作者/DOI**：本地稿件为双盲匿名件，作者栏填「匿名作者」，不臆造署名；无 DOI，不做虚构。

## 二、翻译范围与合规核对

- 全文翻译：摘要、§1 引言、§2 相关工作、§3 方法（3.1 锚点引导超图、3.2 缺失感知框架、3.3 整体框架）、§4 优化、§5 实验（5.1 基线/数据集、5.2 结果、5.3 时间、5.4 消融、5.5 收敛、5.6 参数敏感性）、§6 结论、伦理声明、可复现性声明、参考文献（30 条）、附录 A（LLM 使用）/B（符号表）/C（详细推导）。
- 公式：全部 `\begin{equation}` + `\label{eq:cN}` 自动编号，正文用 `\eqref` 引用；**无硬编码 `\tag`**。宽公式用 `\resizebox{0.94\linewidth}{!}{\(...\)}` 规避 Overfull。
- 表格：可编辑 LaTeX（`booktabs`/`tabularx`/`resizebox`），跨栏用 `table*`，保留原文全部数值与标准差；未引用文献仍以 `\bibitem{refN}` 全部列出（30/30）。
- 图片：一律用 PyMuPDF 按正文图注坐标手动重裁至 `images/`（fig1 框架图、fig2 运行时间、fig3 收敛曲线、fig4 参数敏感性），并以 `get_text(clip=Rect)` 为空 + ink 比例核对，未使用 `render_figures.py --auto`；单栏图用 `figure`，跨栏图用 `figure*`。
- 根目录 `1.png`–`7.png` 为旧译文遗留图片，按用户要求保留未删，本次译文未引用（不确定归属，故重裁自有图片，不复用它们）。

## 三、原文疑点（逐条照录，均为原文自身问题，译文如实转写并在此备案）

1. **式(10) 权重解析解前后矛盾**：正文（raw.txt 第 260 行）称由 Cauchy–Schwarz 不等式得 β⋆ = R_p^{-1} / Σ_u R_u^{-1}；而附录 C.4（raw.txt 第 731–744 行）由拉格朗日乘子法 2β_p R_p² − λ = 0 推出 β⋆ = R_p^{-2} / Σ_u R_u^{-2}。两处指数（−1 与 −2）互相矛盾。译文两处均按各自原文照译，未擅自统一。
2. **式(1) 文本乱码**：约束写作 "Xβ_p=1"，结合上下文（且正文后续明确 Σβ_p=1）应为 Σ_{p=1}^v β_p = 1。译文按正确语义译作 Σβ_p=1，此处备案。
3. **式(2) 锚点行定义**：超图 H 的锚点行 H_{n+j,j}=1 在原文中以文字描述给出，译文按文字补全为公式形式。
4. **式(4) 分母**：α_p = Σ_i s_p(i) / Σ_u Σ_i s_u(i)，原文排版将双重求和拆散，译文按语义合并。
5. **表 2 数值笔误**：Caltech101-20、70% 缺失下 FDAGF 的 PUR 原文写作 `66..20±2.84`（raw.txt 第 567 行），含双小数点。译文原样照录该数值并在此备案。
6. **图 3 图注笔误**："The objective value on on different datasets"（raw.txt 第 728 行，重复 "on"）。译文照译并备案。
7. **文案标题拼写笔误**："REPRODICIBILITY STATEMENT"（raw.txt 第 782 行，应为 REPRODUCIBILITY）。译文按中文「可复现性声明」正常译出并备案。
8. **引言语法**："we propose a anchor-guided hypergraph framework"（raw.txt 第 147 行，应为 "an"）。译文按中文正常表达，未体现该语法错误，此处备案。
9. **表 2 与表 4 数值不一致**：BDGP、70% 缺失下 Ours 的 NMI，表 2 为 `22.36±0.01`（raw.txt 第 584 行），表 4 消融实验 w/HG 为 `21.36`（raw.txt 第 717 行）。两表同条件同指标数值不符。译文两表均按各自原文照录并在此备案。
10. **附录 B 符号表**：β_p 在符号表中以向量/标量混用表述，译文按上下文译为视图权重并备案。

## 四、审查状态

| 检查项 | 结果 |
| --- | --- |
| `check_tex.py` | begin=59 / end=59；cited=30 / bibitems=30；labels=44 / refs=21；images=4 valid=4；`OK: no issues detected.` |
| XeLaTeX 编译 | 成功，2 遍，PDF 12 页 / 522.8 KB |
| Overfull \hbox | 0 |
| Overfull \vbox | 0 |
| Citation undefined | 0 |
| Reference undefined | 0 |
| LaTeX Error | 0 |

- **结论**：译文结构与编译全部通过，可交付。原文自身疑点共 **10 条**（已逐条照录于第三节），均未擅自改写原文事实，仅按语义修正明显排版乱码（第 2、4 条已备案）。元数据冲突（ICLR vs ICML，见第一节）待人工裁定。

## 五、旧假完成文件处置

- 子文件夹内原有的 `基于锚点图的深度多视图子空间聚类.tex/.pdf/.aux/.log/.out/.synctex.gz`（标题为另一篇论文、全文「超图」0 次）**已全部移入** `obsolete/` 子文件夹留档，避免与新译文混淆；2026-12-28 清理时该目录连同旧译文一并删除（旧译文另见【2023-IJCAI√】Deep Multi-View Subspace Clustering with Anchor Graph 正本）。
- 用户要求保留的 `1.png`–`7.png` 原位保留（清理时曾误删，已从 IJCAI 正本按字节还原并校验哈希一致）。
- 新译文文件与旧文件互不覆盖，中文题目四处一致。
