# 翻译复核记录 — TCC-MVGC：面向多视图图数据的基于张量的共识聚类

## 1. 来源与版本（provenance / version）

| 项目 | 内容 |
| --- | --- |
| 源文献 | *TCC-MVGC: Tensor-based Consensus Clustering for multi-view graph data* |
| 出处 | Knowledge-Based Systems, Vol. 352 (2026), 文章号 116923 |
| 源文件 | `../TCC-MVGC Tensor-based Consensus Clustering for multi-view graph data.pdf`（14 页，双栏） |
| 作者（顺序按标题页核对） | Ning Pang$^{*}$（第一作者/通讯），Shuai Yu |
| 单位 | 太原科技大学应用科学学院，山西省大数据分析并行计算重点实验室，太原 030024，中国 |
| 正文依据版本 | 本地 PDF（已含出版信息，非匿名审稿稿）；未使用 arXiv 或其他版本替换正文 |
| 源/译文页数 | 源 14 页 → 译文 21 页（译文字号/双栏排版导致页数增加，属正常） |
| 主文件 | `TCC-MVGC：面向多视图图数据的基于张量的共识聚类.tex` |
| 首行 | `% !TEX program = xelatex` |
| 生成日期 | 2026-11-30 |
| 修订历史 | S0 抽取（raw.txt / 5 图 / 分栏文本 / 页面表格坐标）→ S1 写主 tex（全文翻译、13 式、6 表、4 算法、5 图、35 条文献）→ S2 静态检查 + 编译 + 10 处 Overfull 修复 + 式 (c7) 拆分 → 终检 Overfull=0 |
| 审阅状态 | 机器校验完成（静态检查全绿、编译无 Overfull/Undefined/Missing character），供人工最终复核 |
| AI 使用说明 | 全文由 AI 依据源 PDF 逐段翻译并生成 LaTeX；表格/公式/文献按源逐项核对重建；图像从源 PDF 裁切提取。人工仍需复核学术措辞的细微之处及下方“原文疑点” |

## 2. 交付物

- 中文主 tex：`TCC-MVGC：面向多视图图数据的基于张量的共识聚类.tex`（UTF-8，ctexart 双栏）
- 本地编译 PDF：`TCC-MVGC：面向多视图图数据的基于张量的共识聚类.pdf`（21 页，2098.1 KB）
- 插图：`images/fig1.png` … `fig5.png`（5 幅，从源 PDF 裁切，图 4/5 已按并排单栏重裁）
- 抽取文本：`raw.txt`（S0 原始抽取，保留供溯源）
- 编译辅助保留：`.aux` / `.log`（保留至复核完成）

## 3. 结构与清单核对

| 清单 | 源文 | 译文 | 一致性 |
| --- | --- | --- | --- |
| 章节 | §1–§7（含 1.1–1.3、2.1–2.3、3.1–3.3、4.1–4.8、5.1–5.6、6.1–6.5）及 CRediT/声明/致谢/数据可用性 | 全部翻译，结构顺序一致 | ✓ |
| 公式 | 13 条编号公式 (1)–(13) | 13 条，标签 `eq:c1`…`eq:c13`，正文用 `\eqref` 引用 | ✓ |
| 表格 | 6 张（表 1 符号、表 2 数据集、表 3 主结果、表 4 消融、表 5 效率、表 6 视图权重） | 6 张可编辑 LaTeX 表 `tab:t1`…`tab:t6`，逐格核对；表 2/3 用跨栏 `table*` | ✓ |
| 算法 | 4 个（Alg.1 张量表示、Alg.2 协同融合、Alg.3 共识学习、Alg.4 训练） | 4 个 `alg:a1`…`alg:a4` | ✓ |
| 插图 | 5 幅（图 1 框架、图 2 消融、图 3 参数、图 4/5 可视化） | 5 幅，中文图注，`fig:fig1`…`fig:fig5` | ✓ |
| 参考文献 | 35 条，编号 [1]–[35] | 35 条 `\bibitem{ref1}`…`ref35`，正文 `\cite` 一一对应、编号与顺序一致 | ✓ |

## 4. 校验结果

- `check_tex.py`：`begin=54 / end=54`（环境配平）；`cited=35 / bibitems=35`（引用与文献完全匹配）；`labels=31 / refs=21`；`images=5 valid=5`；结论 `OK: no issues detected.`
- `compile_pdf.py`：xelatex 两遍通过，PDF 21 页。
- 编译日志 grep（`Overfull|Undefined|Missing character|Citation|Reference|LaTeX Error|Emergency`）：**0 条命中** → **Overfull=0**，无未定义引用/交叉引用、无缺字、无文献/引用告警。
- 逐页程序化检查：21 页均有正文；图 7、15、16 页含嵌入图像（对应图 1、图 2–3、图 4–5）；无越界文本块（overflow_blocks=0）。
- 版面修复记录（共 10 处 + 1 处复查）：标题页作者单位换行；式 (c4)/(c13) 局部 `\small`；式 (c6) 去 `\cdot`/`\left\right`；式 (c7) 拆为两行 `aligned`（首次修复后仍超宽，二次改为 `A_{QK}` 中间量 + `\small`）；Alg.2 KL 行拆分；Alg.3 helper 名缩短；Alg.4 自适应权重行拆分；表 5 首列 `X` 伸缩；表 6 `\footnotesize` + `lXX` 列型。

## 5. 翻译处理说明

- 术语统一：共识聚类（consensus clustering）、张量表示（tensor representation）、Tucker 分解、角色专门化（role specialization）、跨视图知识交换（cross-view knowledge exchange）、局部敏感哈希（LSH）、Nyström 近似、标志节点（landmark nodes）、原型对齐（prototype alignment）。
- 作者—年份引用改为数字引用（`\cite`）；句内保留作者名的情形按“作者等\cite{...}”处理。
- 保留 URL（`https://github.com/pn529/TCC-MVGC`）与 `https` 等原文链接。
- 标题页日期置空（符合治理规则），保留已核实作者与单位。
- 原文中的数学符号（$n,V,C,d,r_i,L,m,\lambda,\eta,\alpha,\beta,\gamma$ 等）逐一沿用，未改符号含义。

## 6. 原文疑点（逐字保留源文表述，未擅自“纠错”，供人工判断）

1. **平均排名数字前后不一致**：摘要与 §1.2 称“取得 1.3 的最佳平均排名，次优方法 MGCC 平均排名 2.8”；而表 3 及 §5.2 正文为 TCC-MVGC 平均排名 **1.9**、次优 **CausalMVC 3.4**。译文在摘要（第 38 行）、§1.2（第 68 行）保留源文 1.3/2.8，在表 3/§5.2（第 628 行）保留 1.9/3.4，并在本节登记该矛盾。
2. **表 6 视图数与正文不符**：§5.5 案例研究（译文第 778 行）提到 DBLP 的“研究词视图权重 0.17”，但表 6 仅列出“视图 1 / 视图 2”两列（DBLP 为 Co-author 0.48 / Co-conference 0.35）。译文按源文照译，未补造第三列。
3. **重复文献条目**：`[11]` 与 `[12]` 均为 P. Drineas, M.W. Mahoney, *On the Nyström method for approximating a gram matrix…*, JMLR 6 (2005) 2153–2175（源文参考文献页逐字重复）。译文保留两条独立 `\bibitem`（ref11/ref12）与源文两处引用，以维持 35 条总数与编号一致。
4. **符号 $L$ 双义**：§4.7.2 收敛性讨论以 $L$ 表示 Lipschitz 常数并给出 $0<\eta<1/L$；文中其他地方 $L$ 表示哈希函数个数（如 LSH 复杂度 $O(Lnd)$）。译文沿用源文符号未作改写，读者需依上下文区分。

## 7. 复核范围与限制

- 视觉复核：当前环境无可用视觉模型（codex/modlens 均不可用），故以“编译日志 Overfull=0 + 逐页文本/图像块程序化检查 + 全部页面已渲染至 `qa/`”替代人工逐页目视；建议人工打开 `qa/sheet1.png`…`sheet4.png`（全部 21 页缩略图）或直接查看 PDF 做最终目视确认，重点看长公式、算法 1–4 输入行、表 2/3 跨栏表与图 1–5 的裁切完整性。
- 本记录只覆盖翻译与排版忠实度，不对论文方法的学术正确性作背书。
