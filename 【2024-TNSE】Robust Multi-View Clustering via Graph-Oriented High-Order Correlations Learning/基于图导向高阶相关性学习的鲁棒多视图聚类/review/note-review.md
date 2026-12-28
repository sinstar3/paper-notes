# 阅读笔记复核记录 · GHCL

- 论文：Robust Multi-View Clustering via Graph-Oriented High-Order Correlations Learning
- 译文工程：`基于图导向高阶相关性学习的鲁棒多视图聚类.tex`
- 笔记：`基于图导向高阶相关性学习的鲁棒多视图聚类.md`
- 源 PDF：12 页；译 PDF：16 页（XeLaTeX 中文排版扩张属正常）
- 复核日期：2026-12-12

## 1. 自动检查结果

| 检查 | 结果 | 关键指标 |
|---|---|---|
| check_tex.py | **OK: no issues detected** | begin=78/end=78；cited=40、bibitems=42；labels=52、refs=39；images=4 全部有效；非致命未引用文献 ref28/ref32 |
| check_overflow.py | **LAYOUT CHECK OK** | Overfull 1 处（3.6pt，低于 10pt 阈值）；Underfull 16 处（仅提示） |
| check_notes.py | **errors=[]** | sha256=`28f908d3ccbf61912c6038aa350a9dfbf1ccc9bb4e7c37e358362f58a7e5d562`；formulas=161；images=5 |
| render_html.py | 构建成功 | build.json + index.html 均存在；标题、4 张表格图、KaTeX 字体与脚本均已复制 |

## 2. 污染排查（关键）

旧 tex 自第 156 行起为 UTLF_IMC 的错贴内容。已整体重写，逐项确认新 tex/笔记中**不存在**以下污染词：`P_Ω`、`‖·‖⊗`、随机缺失率构造、数据集 MSRC/ORL/Hdigit/BBC 组合错配、基线 NCut/IMVDG/DAIMC、算法标题 UTLF_IMC、bibitem[34] Lu et al. TRPCA。方法名统一为 **GHCL**；数据集、基线、公式编号 eq:c1–eq:c34 均能对回 `_raw\raw.txt`。

## 3. 数值交叉核对（逐项对回源）

| 项目 | 笔记值 | 源位置/依据 | 状态 |
|---|---|---|---|
| 期刊卷期页 | IEEE TNSE 12(2):559–570, 2025 | raw.txt 头部 + 源 PDF | ✔ |
| DOI | 10.1109/TNSE.2024.3485646 | raw.txt | ✔ |
| EYaleB 六指标提升 | 30.8/28.4/49.8/44.0/38.0/37.9% | raw.txt:1055–1057（作者报告值） | ✔ 已在笔记注明与表内差值口径不同 |
| COIL20 六指标提升 | 13.4/5.3/18.4/17.4/18.4/18.6% | 同上 | ✔ 同上 |
| EYaleB ACC 次优/最优 | LRTG 0.954 / GHCL 0.980 | Table IV 裁剪图目视 | ✔ |
| COIL20 ACC 次优/最优 | LRTG 0.927 / GHCL 0.994 | Table IV 裁剪图目视 | ✔ |
| 消融均值 GHCL vs GHCL-A | .957/.891/.901/.925/.929/.922 vs .917/.846/.829/.869/.872/.868 | Table VI 裁剪图 + raw.txt | ✔ |
| 秩敏感 (50,50,V)/(100,100,V) | ACC 0.985 / 0.398 | Table IX（part5.tex） | ✔ |
| 复杂度 | O(rm+mN+3m+m²+c)TN² | raw.txt 复杂度段 | ✔ 笔记已标注单项 O(mN³) 与综合式口径未对齐 |
| 反例 CiteSeer Precision / SUNRGBD Recall | SDSNE-sc 0.592 > GHCL 0.489；GMC 0.924 > GHCL 0.129 | Table IV/V 目视 | ✔ 如实保留 |

## 4. 表格还原方式

- Table II/III/IV/VI 结果表无文本层（矢量轮廓），采用 `<child>\images\original-table-{2,3,4,6}.png` 裁剪图目视核对后重建为可编辑 `tabular`，LaTeX 内使用 `\resizebox` + `\small`/`\setlength{\tabcolsep}{3pt}`，保留原编号、精度、粗体最优值。
- 笔记中引用的是这些裁剪图（供人读），LaTeX 中则为可编辑表格，符合技能要求。
- Table I（符号表）、V、VII、VIII、IX 由 raw.txt 文本层 + 裁剪图交叉核对重建。

## 5. 未决 / 需注意项

1. 百分比提升（30.8% 等）为作者报告口径，无法由 Table IV 相邻两列直接复算，笔记已明确标为"作者报告值"。
2. 论文"定理 1"的证明实为停止阈值 1e−7 的陈述，并非数学收敛证明；笔记与总结均如实指出。
3. 式 (24)–(28)、式 (31) 推导中原文对 λ/λ₃、Gᵢ/gᵢⱼ 存在符号混用，复现时需回源逐式核对。
4. 未引用文献 ref28、ref32 保留自源 bibliography 原始编号，非错误。
5. Underfull 16 处为排版提示，不影响交付；Overfull 仅 3.6pt（<10pt 阈值）。
