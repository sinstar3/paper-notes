# 翻译审查记录：基于关系知识的知识增强不完备多视图聚类

## 基本信息
- 生成日期：2026-11-29
- 版本：v1.0（完整翻译 + XeLaTeX 编译通过）
- 审查状态：通过（静态校验 0 问题；XeLaTeX 编译 0 错误、0 未定义引用）
- 原文：Knowledge-enhanced Incomplete Multi-view Clustering on Relational Knowledge.pdf（IEEE TPAMI 2026，15 页）
- 译文：`基于关系知识的知识增强不完备多视图聚类.tex`（首行 `% !TEX program = xelatex`）
- 核实中文题目：基于关系知识的知识增强不完备多视图聚类（与 \title、文件名、笔记 md、HTML 标题一致）

## 文件来源与处理链路
- 文本来源：`scripts/extract_text.py` 提取得到 `raw.txt`（15 页、按页分隔）。原文双栏排在 raw.txt 中存在跨栏串行，翻译时以 pymupdf 逐页 `get_text()` 的阅读顺序为准进行校正。
- 图片来源：`scripts/render_figures.py --auto` 初始抽图 8 张，但自动 caption 定位存在错位（第 10、11 页多图逐图错位，且漏抽 Fig.8）。已用 `get_text(clip=pymupdf.Rect(...))` 逐图核对 bbox 并用 ink 比例验证，手动重裁 fig1.png–fig8.png，重写 `_figure_includes.tex`（中文图注 + 合适宽度）。所有裁剪图 ink 比例 0.22–0.64，图注文本匹配无误。
- 表格：原文 TABLE 1（符号说明）、TABLE 2（数据集统计）、TABLE 3（主结果）均重建为可编辑 LaTeX（`tabularx`/`multirow`/`booktabs`），保留原始数值与表头。
- 公式：保留原文编号 (1)–(11)，其中 (2) 为总体目标函数、(3)–(5) 为知识精炼、(6) 为知识引导锚点、(8) 为锚点拼接增强、(9) 为锚图对齐、(10)–(11) 为复杂度。
- 参考文献：按原文 [1]–[89] 顺序以 `\bibitem{Rn}` 列出，条目内容取自原文 PDF references 段（按引用编号对应），译文以 `\cite{Rn}` 按顺序引用。

## 原文—译文差异与注意事项
1. **公式 (7) 在原文中缺失**：原文 Algorithm 1 第 5 步引用 "Update Avi, Zvi via Eq.(7)"，但正文公式序列从 (6) 直接跳到 (8)，全文未给出 (7) 的显式表达。译文忠实保留该引用（算法中写为"依据式~(7) 更新"），并在方法中说明其更新含义，未虚构公式。
2. **指示向量维度记号**：原文在知识精炼处用 $t^G\in\{0,1\}^{1\times n}$，而样本总数记为 $N$，$n$ 与 $N$ 在原文中混用。译文保留原文记号并在相应位置说明（按列存储样本，$t^G$ 决定可用样本列）。
3. **双栏文本串行**：raw.txt 中部分段落因 PDF 双栏提取而顺序错乱（如第 5 页方法段、第 9–11 页实验段），译文依据逐页 `get_text()` 的人工核对恢复正确叙述顺序。
4. **TABLE 3 对比方法**：原文表 3 列有 DVSAI、FIMVC-VIA、AWP、BSV、DAIMC、EEIMVC、FLSD、MKKM-IK、UEAF 共 9 个对比方法（原文正文另提及 V3H，但表 3 未列其数值列），译文与原文表格保持一致。
5. **复杂度公式**：原文复杂度式 (10)(11) 中的符号（$d_i$、$d_{v_i}$、$d_G$）按原文保留，$d_G=d_{v_i}$ 的假设在正文明确说明。
6. **参考文献条目**：为保持可追溯性，bibitem 使用原文 [1]–[89] 的真实条目；引用键 R1–R89 与编号一一对应（译文共引用 60 条，其余 29 条为原文完整文献列表保留）。

## 校验结果
- `check_tex.py`：begin/end 配对 33/33，labels=51、refs=16 全部匹配，images 7/7 有效，OK 无问题。
- `compile_pdf.py --main <中文题目>.tex`：XeLaTeX 两遍编译通过，输出 PDF 15 页（3244.2 KB）；日志 0 个 `!` 错误、0 个 undefined 引用。
- 图片裁剪核对：8 张图均用 `get_text(clip)` 验证图注/内容文本，ink 比例健康。

## 排版修复记录（2026-11-29，最终版：保留模板双栏）
- 用户反馈公式排版溢出，且明确要求保留技能模板的双栏排版（latex_template.tex: \documentclass[UTF8,twocolumn]{ctexart}），不改单栏。
- 修复方式（内容/公式编号/表格数值一律未改）：
  1) 长公式用 adjustbox 的 \adjustbox{max width=\linewidth}{$\displaystyle ...$} 自适应缩放——仅在公式超宽时按栏宽等比缩小，短公式不缩放；导言区加 \usepackage{adjustbox}。
  2) 作者名折行、长表格改 \small/\footnotesize/\scriptsize 并收紧 \tabcolsep。
  3) 导言区加 \setlength\emergencystretch 作为断行兜底；个别超长变量序列拆成两段行内公式。
- 重新 XeLaTeX 两遍编译通过：Overfull hbox = 0，undefined 引用 = 0。保留 twocolumn 模板排版。
