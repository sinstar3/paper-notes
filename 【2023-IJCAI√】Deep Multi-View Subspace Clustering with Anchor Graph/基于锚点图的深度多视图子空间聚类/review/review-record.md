# 审阅记录 · 基于锚点图的深度多视图子空间聚类

## 基本信息
- 生成日期 (Generation date): 2026-12-14 (Asia/Shanghai)
- 版本 (Version): v1.0（精读笔记 + 离线 HTML 首次生成，机器检查全部通过）
- 审阅状态 (Review status): PASS — `check_notes.py` `errors: []`；`render_html.py` 以匹配 SHA 成功导出并核验标题/资源
- 中文题名（verified，全处一致）: `基于锚点图的深度多视图子空间聚类`
- 英文题名: Deep Multi-view Subspace Clustering with Anchor Graph
- 作者（IJCAI 官方出版版）: Chenhang Cui, Yazhou Ren, Jingyu Pu, Xiaorong Pu, Lifang He
- 出版物: IJCAI 2023 Main Track, pp. 3577–3585, DOI: 10.24963/ijcai.2023/398
- 说明: 本次仅处理本论文，未改动译文 `.tex/.pdf`、原有图片或 `DMCAG-main/` 代码；笔记内容仅来自本论文，无跨论文污染。

## 文件来源 (File sources)
- 英文源 PDF（只读）: `E:\Paper\多视图聚类\论文翻译与复现\【2023-IJCAI√】Deep Multi-View Subspace Clustering with Anchor Graph\Deep Multi-View Subspace Clustering with Anchor.pdf`
  - SHA-256: `016f7bc18018a8aff97a6b8f09c851db3f2e02d6a22a46bafe2605f168f1910a`
  - 页数: 9；表 1 在第 5 页、表 2/3 在第 6 页、图 1 在第 3 页、图 2/3 在第 7 页
- 中文译文（只读，用于理解论文）: `基于锚点图的深度多视图子空间聚类\基于锚点图的深度多视图子空间聚类.tex`
  - SHA-256: `16e19d926735484441155d3604764d007b615973ecb3ce4d92fa989b748ecfa1`
- 精读笔记（本次产出）: `基于锚点图的深度多视图子空间聚类\基于锚点图的深度多视图子空间聚类.md`
  - SHA-256: `cac84d3fe919b182c28ceaa82a71f5cbbce2c53b1a50161b9f45e1297d5a1016`
- 证据台账: `review/evidence-ledger.md`（15 条主张台账 + 图片索引 + 未纳入内容说明）
- 离线 HTML: `基于锚点图的深度多视图子空间聚类-HTML/`（index.html + build.json + style.css + katex/ + images/）
- 原图: 译文字目录 `1.png/2.png/3a.png–3d.png` 复制为 `images/fig1-framework.png`、`fig2-parameter-sensitivity-HW.png`、`fig3a–d`（共 6 张）
- 原表截图: `images/original-table-1.png`、`original-table-2.png`、`original-table-3.png`，由 `crop_pdf_assets.py` 从源 PDF 按 PDF 点坐标 4× 裁出（含页 5/6/6 完整表头、表体、表注）；坐标与源 PDF 哈希见 `review/table-crops-assets.json`

## 检查结果 (Check results)
- S2 `check_notes.py`: `title=基于锚点图的深度多视图子空间聚类, sha256=cac84d3f..., formulas=203, images=9, errors: []`（报告 `review/note-check.json`）
- S3 `render_html.py`: 以 `--expected-sha256 cac84d3f...` 校验通过，成功写出 `index.html`（无人工确认）
- `build.json`: `title` = 中文题名；`sha256` = `cac84d3fe919b182c28ceaa82a71f5cbbce2c53b1a50161b9f45e1297d5a1016`（与 note-check 一致）；`formulas=203, images=9, errors: []`
- HTML 核验: `index.html` 的 `<title>` 与 `<h1>` 均等于 `基于锚点图的深度多视图子空间聚类`；`style.css` / `katex/katex.min.css` / `katex/katex.min.js` / `katex/contrib/auto-render.min.js` 全部存在；9 张图片相对路径 `images/*.png` 全部存在、0 缺失
- 标题一致性: 文件 stem = front matter `title` = MD H1 = HTML `<title>` = HTML `<h1>` = build.json `title`（全处一致）

## 源文与译文差异 (Source-vs-translation differences)
1. **表 1 样本数互换（译文笔误）**: 中文 `.tex` 表 1 将 MNIST-USPS 记为 2500、BDGP 记为 5000；英文源 PDF 表 1（及 arXiv:2305.06939 全文）为 MNIST-USPS **5000**、BDGP **2500**。笔记采用原始 PDF 数值，并在证据台账 EV10 记录该差异。
2. **对比方法命名**: 源文表 2 表头写 CGMSC，§4.1 文字把 CGMSC 描述为 "Multi-view subspace clustering with adaptive locally consistent graph regularization (Liu 2021)"（命名与缩写不完全对应，属原文表述问题）；笔记按表头 CGMSC 呈现，未作二次推断。
3. **`4.png`–`7.png` 为其他论文图片**: 译文字目录的这 4 张图经视觉核对为 Paired Ratio/PDR、3sources/bbc/bbcsport 的 α/β 参数与收敛曲线，与 DMCAG 无关；未复制、未引用，避免跨论文污染。
4. **公式与算法**: 公式 (1)–(14)、定理 1、算法 1 均逐字对照源 PDF/译文核对；笔记中的式 (12) `e^{1/\tau}` 一项按源文保留（未擅自修正）。

## 证据账本 (Evidence ledger)
见 `review/evidence-ledger.md`：15 条主张（EV1–EV15），覆盖题名/作者/出处、动机、式 (1)–(14)、定理 1、算法 1、表 1/2/3、参数敏感性、可视化与未来工作；每条标注 PDF 页/TEX 位置与置信度。

## 未解决事项 (Unresolved items)
- 无实质性未解决项、无失败步骤。机器检查全部通过；所有图表均来自本论文原文，数值均由源 PDF 直接录入，未独立复现实验。
- 人工视觉终审（排版层面）仍建议由总审完成，但本次交付的机器检查与资源核验均已通过。
