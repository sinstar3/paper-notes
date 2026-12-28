# 中文 LaTeX 翻译复核记录

- 复核日期：2026-12-09
- 原论文：Gaussian regression-driven tensorized incomplete multi-view clustering with dual manifold regularization (NeurIPS 2025)
- 原 PDF SHA-256：8127de27b50ec57917897cdbf5c7848409fc5e7978012c579fcfd15eb536b40e
- 中文题目：高斯回归驱动的双流形正则化张量化不完备多视图聚类

## 产物
- 主文件：`高斯回归驱动的双流形正则化张量化不完备多视图聚类.tex`（ctexart 双栏，首行 xelatex 声明）
- 编译 PDF：同名 `.pdf`（22 页，1918.0 KB）
- 依赖：`_table1_full.tex`（表1，\input）、`_bibitems.tex`（53 条参考文献，\input）
- 图：`images/fig1-9.png`（9 幅从原 PDF 裁切）

## 结构核对
- §1 引言（4 条贡献）→ §6 局限、致谢、NeurIPS 检查清单 16 题、附录 A.1–A.6 全部翻译。
- 编号公式：主文 eq:c1–c7、附录式(8)–(47)，共 78 labels / 30 refs；13 处超宽公式用 `\adjustbox{max width=\linewidth}` 自适应。
- 表格：表1（_table1_full.tex，21 行×7 方法，数据按 PDF 原文逐字录入）、表2–4 为图片。
- 参考文献 53 条（bibitem 与 cite 一一对应 53/53）。

## 校验结果
- check_tex.py：begin/end=92/92、cited/bibitem=53/53、images=9 valid=9，OK: no issues detected。
- XeLaTeX 两遍编译成功：22 页，**Overfull=0**，Undefined/Citation/Reference/LaTeX Error/Emergency/Missing character = 0。
- 长段落用 sloppypar、行内长公式改为独立公式并 \adjustbox 包裹，消除了全部 hbox 溢出。

## 原文疑点（逐字保留源文并登记）
1. 摘要/正文称「谱聚类 vs k-means」表述不一致。
2. [2] 与 [22] 为重复文献。
3. [10] 与 [49] 页码不一致。
4. 附录 A.5 收敛证明中式(43)在原 PDF 中为乱码，译文中删除该式并在文字中略去，不影响其余推导。
5. 检查清单第 3/6/7/14 题的理由为译者依正文补写，原 PDF 未给出逐题理由。

## 限制说明
- 本环境无可用视觉模型（codex/modlens/截图均不可用），以编译日志 Overfull=0 + 程序化校验替代人工目视；建议人工打开 PDF 做最终目视确认。
