# 阅读笔记复核记录 · 基于鲁棒子空间学习的正交非负Tucker分解不完备多视图聚类

## S2 状态
- 结果：通过（`errors: []`）
- SHA-256：`acbde88ae6ea9ab787dfc0787bc4a2e053cb0de4da574880a62733ffa8d8f3e6`
- 公式：171；图片：7 张原表截图（`note_images/table1..7.png`）
- LaTeX 残留命令扫描：`\cite{` / `\ref{` 均为 0

## 标题一致性
- 译文 LaTeX 标题 = Markdown front matter `title` = 文件名 = 目标 HTML `<title>` = HTML `<h1>`：`基于鲁棒子空间学习的正交非负Tucker分解不完备多视图聚类`
- 目标 HTML：`基于鲁棒子空间学习的正交非负Tucker分解不完备多视图聚类-HTML/index.html`；`build.json` title 一致，`errors: []`

## 原始图像溯源（裁剪自原始 PDF）
| 资产 | 原文编号 | 说明 |
|---|---|---|
| table1.png | 表 I | 七个基准数据集统计 |
| table2.png | 表 II | 不同 IMVC 方法的能力比较 |
| table3.png | 表 III | MSRC-v6 不同缺失率下各方法聚类性能 |
| table4.png | 表 IV | YaleA 数据集各方法聚类结果 |
| table5.png | 表 V | MSRC-v1 数据集各方法聚类结果 |
| table6.png | 表 VI | COIL20 数据集不同缺失率下各方法聚类结果 |
| table7.png | 表 VII | 100Leaves 数据集不同缺失率下各方法聚类结果 |
- 资产哈希与坐标见 `note_images/assets.json`；数值经 OCR 双重核对（表格单元格为矢量图形，文本层无数字）。

## 数值与原文核对
- 表 III–VII 数值见 `evidence-ledger.md` 第 6 节；与笔记正文数值一致（ACC 序列逐项比对）。
- 复杂度 O(HN²log N+HN³)、参数默认值、11 个对比方法、7 个指标与原文第 V 节一致。
- 收敛性：原文证明序列有界、Cauchy 性质并收敛到驻点，证明位于补充材料附录 A/B；笔记已注明"证明见补充材料附录 A、B"。

## 来源核验
- 期刊：IEEE Transactions on Systems, Man, and Cybernetics: Systems, 2026；DOI 10.1109/TSMC.2026.3717430（译文来源段）。
- 卷期页码与首次提交/录用日期未在抽取文本中确认，标为未解决。

## 边界与未决
- 补充材料（附录 A/B 收敛证明、补充表 II/III、补充图 1–3）不在正文 14 页内，笔记仅转述正文对其的引用说明。
- 表 II 笔记嵌入截图但正文未逐项描述，属原表用途限制。
- 代码目录 `SONTDML-main/` 为用户仓库，本次未改动。
