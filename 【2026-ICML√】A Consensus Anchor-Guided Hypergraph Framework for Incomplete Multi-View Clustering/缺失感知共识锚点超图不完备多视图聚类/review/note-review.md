# S2 笔记检查记录

- 检查脚本：`scripts/check_notes.py`（paper-reading-notes 技能，PYTHONIOENCODING=utf-8 python）
- 笔记：`缺失感知共识锚点超图不完备多视图聚类.md`
- 校验报告：本目录 `note-check.json`

## 检查结果（S2）

| 项目 | 值 |
| --- | --- |
| title | 缺失感知共识锚点超图不完备多视图聚类 |
| sha256 | d017faad38706bebcaf4aab95ac8483ad0cddb1b555fb356b6f82883591aa7d6 |
| 公式数（formulas） | 216 |
| 图片数（images） | 7 |
| 错误数（errors） | 0 |

结论：检查通过（0 错误）。公式计数含行内 \(…\) 与 $$…$$ 全部定界符；图片为 4 张原 PDF 裁表（note_images/table1.png、table2.png、table3.png、table4.png）+ 3 张译文图（images/fig2.png、fig3.png、fig4.png），均位于笔记目录内。

## 元数据与疑点处理（据实）

- 原文 PDF 为 ICLR 2026 匿名双盲在投稿版（"Under review as a conference paper at ICLR 2026"/"Anonymous authors"/"Paper under double-blind review"），无 DOI；文件夹名 `【2026-ICML√】` 仅作目录标签，笔记"来源"部分写 ICLR 2026 匿名投稿版，并注明与 ICML 2026/PMLR 胡亦频等（HA-IMVC）为不同论文，不混用其作者/方法/结论。
- 原文 10 条疑点（见 translation-review.md）在笔记对应处照录、未擅自修正：式(10) β 权重指数 −1 vs 式(15) −2 矛盾、式(1) 乱码 `Xβ_p=1`→Σβ_p=1、式(2) 锚点行文字描述、式(4) 双求和拆分、表2 `66..20±2.84` 笔误、图3 "on on"、可复现性标题拼写、表2 与表4 BDGP NMI 22.36 vs 21.36 不一致等。
- 笔记只写论文方法、可追溯推导与作者报告的实验，未写复现计划或个人判断；引用统一用 [N]，无 \cite{}/\ref{} 残留；公式保留原编号并用 `\tag{N}`。

## S3 导出

- 使用上述 sha256 作为 `--expected-sha256` 导出 HTML（用户已跳过 HTML 人工确认，直接导出）。
