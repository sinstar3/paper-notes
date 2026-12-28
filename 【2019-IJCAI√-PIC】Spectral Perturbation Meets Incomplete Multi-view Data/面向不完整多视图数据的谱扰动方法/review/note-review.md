# 解读笔记审查记录（note-review）

- 生成日期：2026-11-30
- 版本：v1
- 笔记文件：`面向不完整多视图数据的谱扰动方法.md`
- 校验脚本：`C:\Users\xin shen\.dsh\skills\paper-reading-notes\scripts\check_notes.py`
- 校验报告：`review/note-check.json`

## 校验结果

| 项目 | 结果 |
|---|---|
| 错误数 | 0 |
| sha256 | `5d8d5b407c4ae6f2b2a8aa35366368e1df903a8bbc2262823db2b5a6e31174b7` |
| 公式数（定界符计数） | 165 |
| 图片数（本地引用） | 4 |

## 校验要点

- front matter `title`、Markdown h1、文件名三者一致：`面向不完整多视图数据的谱扰动方法`。
- 公式统一用 `$$…$$` 与 `\(…\)` 定界，原文编号以 `\tag{N}` 保留（编号 (1)–(8)）。
- 正文引用一律用 `[N]`，未使用 `\cite{}`；来源列出 30 条文献，与译文参考文献对应。
- 4 张图片均为同一笔记文件夹内 `images/` 下原文裁图：table1.png（单栏）、table2.png（跨栏）、fig1.png（跨栏）、fig2.png（单栏）；裁切内容已用 pymupdf 文本层核对，未使用图像浏览器。
- 数值：表 1、表 2 全部数值逐项按原文核对；排名表述均写成"对比方法中 X 的值为…"并给出具体数值，避免"次优"等非严谨表述。
- 诚实记录：推论 1 陈述与证明末行存在 `√k` 因子不一致，已在笔记中如实说明。

## 元数据核实

- 通过 scholarly_get(DOI 10.24963/ijcai.2019/510) 核实：IJCAI 2019，作者 Hao Wang、Linlin Zong、Bing Liu、Yan Yang、Wei Zhou。
- 证据账本见 `review/evidence-ledger.md`。

## HTML 导出

- 用户已跳过人工确认，直接导出：`scripts/render_html.py <笔记md> --out <论文文件夹>/面向不完整多视图数据的谱扰动方法-HTML --expected-sha256 5d8d5b407c4ae6f2b2a8aa35366368e1df903a8bbc2262823db2b5a6e31174b7`。
- 导出后核对 `index.html` 的 `<title>` 与 `<h1>` 等于核实中文题目。
