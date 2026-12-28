# OIMC-IAGD 解读笔记审查记录

- 生成日期：2026-12-01
- 论文：One-step incomplete multi-view clustering via imputed anchor graph discretization
- 中文题目：基于插补锚图离散化的一步式不完整多视图聚类
- 作者：Jinghan Wu, Rankun Chen, Haoran Wang, Xuetao Zhang, Ben Yang, Badong Chen
- 来源：Knowledge-Based Systems, 2026, 333: 114935，DOI 10.1016/j.knosys.2025.114935
- 内容来源：同目录中文译文 `基于插补锚图离散化的一步式不完整多视图聚类.tex` + 原文 PDF `../One-step incomplete multi-view clustering via imputed anchor graph discretization-main.pdf`

## 产物清单

| 类型 | 路径 |
| --- | --- |
| 解读笔记 | `基于插补锚图离散化的一步式不完整多视图聚类.md` |
| HTML | `基于插补锚图离散化的一步式不完整多视图聚类-HTML/index.html` |
| 校验报告 | `review/note-check.json` |
| 表格截图 | `note_images/original-table-1.png`、`note_images/original-table-2.png` |

## S2 校验结果

- SHA-256：`23fabad29dfa5f9efc56ecb02429cc559fe1d6a259ae7183db8b7273225a4e2a`
- 公式数：249（定界符计数）
- 图片数：12（表 1、表 2 原文裁剪 2 张 + 译文 fig1–fig10 十幅）
- 错误数：0

## 图表来源与核对

| 资产 | 来源页 | 裁剪区域（pt） | 核对方式 |
| --- | --- | --- | --- |
| original-table-1.png | 原文 p7 | (120, 45, 475, 165) | `pymupdf.get_text(clip)` 确认含表题、8 数据集 × 样本数/各视图特征维数/类别数全部行 |
| original-table-2.png | 原文 p8 | (52, 48, 548, 690) | `get_text(clip)` 确认含表题、Metrics 表头（ACC/NMI/Purity × 10%/30%/50%）、BBCSport 至 SUNRGBD 全部数据行，底部参数段落未纳入 |
| images/fig1–fig10.png | 译文 images/ | — | 文件存在性 + HTML 渲染路径校验 |

主结果数值逐项与译文表 2 对照：Yale 83.64/75.96/59.39、MSRC 82.86/79.52/70.32、ORL 76.67/70.58/60.67、Mnist4 91.22/90.79/86.33、WebKB 88.36/82.30/80.08、STL-10 89.21/72.75/53.85、SUNRGBD 19.42/19.08/17.72（均为 ACC），以及被反超的格子（Mnist4 50% PIC 91.00、WebKB 10% NMI OIMVC-BGL 42.06、WebKB 50% NMI MIMB 12.01、SUNRGBD 50% OIMVC-BGL 20.05）。

## 原文与译文的差异（已在笔记中如实记录）

1. 译文图 5 图注只写 $\tilde{\mathbf Z}_v^\top\tilde{\mathbf Z}_v$，未提插补图 $\mathbf Z_v^\top\mathbf Z_v$，与图 4、图 6 体例不一致；原图注亦如此，属原文表述不一致。
2. 译文正文定性研究处引用「算法 2」，但全文只提供算法 1（式 (20) 的增广拉格朗日求解器）。笔记未替原文补写算法 2。
3. 译文列出 8 个对比方法的机制说明，正文称「9 个方法」系含本方法计数。

## 审批状态

用户已明确跳过 HTML 人工确认环节，S3 直接导出；未在笔记或 HTML 中加「待确认」标记。

## HTML 校验

- `<title>` 与 `<h1>` 均为「基于插补锚图离散化的一步式不完整多视图聚类」
- KaTeX 本地资源存在
- 14 个 `src` 图片引用全部可解析，零缺失
- `build.json` 记录的 sourceSha256 与 S2 哈希一致

## 清理

- 论文根目录临时文件 `_blocks_probe.txt`、`_blocks_probe2.txt`、`_img_info.txt`、`_orig_pdf_text.txt` 已删除
- 未改动译文 tex、未触碰 `OIMC-IAGD-master-main.zip`
