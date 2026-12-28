# 阅读笔记复核记录 — 收缩锚预解扩散：面向不完整多视图聚类的可扩展框架

## 来源与对齐
- 笔记来源：`card.md`（旧版，历史描述性标题 `CARD｜从观测关系构造超图，再做预解扩散`）。
- 对齐依据：`paper-reading-notes` 技能的 governance、S0/S1/S2、模板 `templates/note.md` 与 CARD 样例笔记。
- 对齐日期：2026-11-29。
- 对照源：已核验的中文 LaTeX 译稿（同目录 `.tex`）与原始 PDF（`raw.txt` 为逐页文本抽取）。

## 本次对齐修正
1. 标题：front matter title 由历史描述性标题改为核验过的完整中文译题；笔记按技能规范更名为 `收缩锚预解扩散：面向不完整多视图聚类的可扩展框架.md`（原 `card.md` 内容已完整并入，文件名与 title 一致）。
2. 输入与符号表：补充「精确求解时取 $r=\operatorname{rank}(Q)$」。
3. 谱预计算：$\Omega_r$ 分解由 Cholesky 改为特征分解 $R\operatorname{diag}(\gamma)R^\top$（$\Omega_r$ 仅半正定，Cholesky 可能失败），并补充精确谱/截断谱的说明。
4. 图片路径：`../assets/card/...`（父目录无此路径，为坏链）改为实际存在的 `card/...`，共 6 张图、12 处引用。
5. 来源：改为一条标准参考文献（作者全列、年份、标题、会议名），代码仓库链接不再作为来源正文。

## 图表页码（原文 PDF，1-based）
- 表 3 · 数据集、视图数、样本数和簇数 · 原文页码 19
- 表 1 · 五个缺失率下的主实验 · 原文页码 8
- 附录表 4 · Yale、100Leaves 和 NUSWIDE 的补充主实验 · 原文页码 21
- 表 2 · 在完整数据上依次引入预解扩散与聚类反馈 · 原文页码 9
- 图 2 · SUNRGBD 单次运行时间对比 · 原文页码 23
- 图 1 · NUSWIDEOBJ 上锚数与扩散强度的参数曲面 · 原文页码 9

## 事实核对
- 数值：80.31%、73.56%、87.63%、63.94%、71.52%、71.51%、54.42%、68.72%、47.50%，消融 84.25/93.30/96.70 与 17.33/18.90/29.84 均逐项对照 LaTeX 表与 `raw.txt`，一致。
- 运行时间 69.9 / 4,022 / 11,862 秒与图 2 图注一致。
- 图注编号（图 1、图 2、表 1、表 2、表 3、附录表 4）与 LaTeX 及原文编号一致。
- 六张原图均取自技能既有资产 `card/` 子目录，未重新裁切。

## 技能规范再对齐（2026-11-29，paper-reading-notes follow-up）
- 依用户「继续完成 card 这边的」，把笔记图片结构对齐到技能 CARD 样例与刚完成的 TCSIMVC 笔记一致的布局：6 张原图复制进笔记本地 `assets\card\`（逐字节 SHA-256 校验一致），笔记内 6 处图片引用（12 个 `src`/`href`）由 `card/original-*.png` 改为 `assets/card/original-*.png`。
- 说明：历史第 4 项曾把坏链 `../assets/card/` 改为 `card/`；本次进一步把图片收进笔记本地 `assets/card/`，路径仍在笔记目录内，符合 governance「本地图片必须在笔记目录内」的要求。
- 6 张原图 SHA-256：figure-1 `B019DADD…C736`、figure-2 `799987AD…CE8B`、table-1 `DAD895EB…B208`、table-2 `D85A81A0…75B0`、table-3 `27468472…6A9A`、table-4 `AA3BF10A…EF4D`。

## S2 结构检查（再对齐后复审）
- 命令：`python scripts/check_notes.py <笔记> --report _note_check.json`
- 结果：`errors: []`，标题与文件名一致，公式 196、图片 6，本地图片路径全部有效。
- 输入字节 SHA-256：`e615a99ff8a26033713ebc70a58b0f7cefafe3a2cdb84ccc08b51d47a35bbf03`（再对齐后；上一版为 `3f0217b4…ec2d24`）
- 复核状态：待人工审核（内容编辑会使此哈希失效）。

## S3 HTML 重渲染
- 命令：`python scripts/render_html.py <笔记> --out "E:\Paper\多视图聚类\组会\web\收缩锚预解扩散：面向不完整多视图聚类的可扩展框架" --expected-sha256 "e615a99ff8a26033713ebc70a58b0f7cefafe3a2cdb84ccc08b51d47a35bbf03"`（旧输出目录已确认含 index.html 后删除，使用全新目录）。
- `build.json`：title=中文译题、sha256 与上式一致、formulas=196、images=6、`errors: []`。
- 校验：`<title>`/`<h1>` 均为中文译题、nav 7 锚点、katex.min.js 引入、6 张 `<img>` 路径均为 `assets/card/original-*.png` 且资源已复制。

## S3 论文目录内 HTML 导出（2026-12-03）
- 任务要求 HTML 落在论文中文子目录内，故按仓库统一约定重渲染到 `收缩锚预解扩散：面向不完整多视图聚类的可扩展框架-HTML/index.html`（与本笔记同目录），使用 standalone 模板与离线 katex/style.css。
- 命令：`python scripts/render_html.py <笔记> --out "<论文目录>/收缩锚预解扩散：面向不完整多视图聚类的可扩展框架-HTML" --expected-sha256 "e615a99ff8a26033713ebc70a58b0f7cefafe3a2cdb84ccc08b51d47a35bbf03"`。
- 校验：build.json title/sha256/formulas=196/images=6/errors=[]；`<title>` 与 `<h1>` 均为中文译题且仅 1 个 h1；6 张 `<img>` 相对路径全部存在；katex.min.js×2、katex.min.css×1、style.css 已复制；无「待确认」标记。笔记内容未改动，哈希保持有效。
