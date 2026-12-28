# 复核记录（S2 Review）——面向多视图张量子空间聚类的O-Minus分解

- 审核对象：`面向多视图张量子空间聚类的O-Minus分解.md`
- 机器检查：`check_notes.py` → `review/note-check.json`，`errors: []`
- 笔记 SHA-256：`32fc11406bae0857b11d874305aa5e79c4315cdd6d67d49238aa212854e2dec1`
- 公式计数（check_notes）：139；图片计数：9
- 标题一致性：文件名 stem = front matter `title` = Markdown h1 = `面向多视图张量子空间聚类的O-Minus分解` ✓
- 引用格式：Markdown `[N]` 标记 57 处；`\cite{}` / `\ref{}` 出现 0 次 ✓
- 保留原文方程号：式 (4)、(5)、(11) 以 `\tag{}` 标注；式 (1)(2)(3)(9)(10)(12)(13)–(23) 在正文叙述中按原文编号引用 ✓
- 完整性：9 张嵌入图片路径全部存在（见下），图像裁切图均来自原始 PDF、通栏 x 覆盖全文本宽，裁切后以 `get_text(clip)` 检出表标题、以矢量路径数与墨迹覆盖率（9%–15%）确认表体存在 ✓

## 图片清单与原始页码

- 表 II · 六个数据集的统计与 OMD 输入尺寸 · 原文页码 1207（PDF idx7，journal page 8）· `images/tableII.png` · 80726 B
- 表 III · Yale 数据集聚类结果（K=10, μ=1）· 原文页码 1207（PDF idx7）· `images/tableIII.png` · 215244 B
- 表 V · ExtendYaleB 数据集聚类结果（K=6, μ=5）· 原文页码 1207（PDF idx7）· `images/tableV.png` · 214277 B
- 表 IX · 不同秩下 OMD-MVC 在 Yale 与 ExtendYaleB 的聚类结果 · 原文页码 1208（PDF idx9）· `images/tableIX.png` · 165481 B
- 图 2 · 3TR/4TR/OMD 的聚类结果与运行时间 · 原文页码 1206（PDF idx6）· `images/fig2.png` · 82280 B
- 图 3 · ORL 亲和矩阵可视化 · 原文页码 1209（PDF idx9）· `images/fig3.png` · 373718 B
- 图 4 · Yale 与 MSRCV1 混淆矩阵 · 原文页码 1209 · `images/fig4.png` · 91207 B
- 图 5 · MSRCV1/Reuters/ORL 收敛曲线 · 原文页码 1210（PDF idx10）· `images/fig5.png` · 50732 B
- 图 6 · MSRCV1 上 μ 与 K 的参数敏感性 · 原文页码 1210（PDF idx10）· `images/fig6.png` · 287693 B

## 数值核对（以证据账本为准）

- 表 III Yale：OMD-MVC 0.938/0.937/0.939/0.962/0.934/0.970；t-SVD-MSC F-score 0.902、ACC 0.934；UGLTL ACC 0.912 ✓
- 表 V ExtendYaleB：OMD-MVC 0.872/0.860/0.885/0.898/0.858/0.933；t-SVD-MSC F-score 0.575、ACC 0.676 ✓
- 表 VII Reuters：OMD-MVC 0.984/0.983/0.984/0.981/0.980/0.992；UGLTL ACC 0.966 ✓
- 表 II 数据集统计、表 IX 秩调优值、作者报告的 3.59%/1.13%/8.72%/30%/53.10%/48.37%/6.80%/0.96%/8.61% 均按"六指标平均"口径记为作者报告 ✓
- MSRCV1/ORL/Handwritten 上多方法并列 1.000 已明确写出，未写 OMD 独占总优 ✓

## 需标记项（不臆断）

1. 原始 PDF 表 II–IX 数值主体为矢量图形、无文本层；数值取自已验证中文译稿转写，并用原表裁切图对照（裁切已验证标题与矢量表体存在）。
2. 正文把 $(5,5,5,5,5,5)$ 说成 MSRCV1 的最优秩，但表 IX 标题与数据为 Yale 与 ExtendYaleB；笔记按表 IX 记为 ExtendYaleB 最优并标注原文疑点。
3. 式 (17) 的译稿含 $\mathbf t+\mathbf t$ 占位项，疑为排版遗留；笔记提示按可用闭式重写，未臆造精确形式。
4. 图 2/5/6 为曲线图，无数值文本层；只引用作者在正文给出的百分比结论与定性描述，不从图上臆读数值。
5. ADMM 三块及以上变量收敛性尚不明确，论文仅给经验收敛曲线（图 5）。

## 结论

S2 复核通过：无机器错误，标题/引用/公式/图片/数值/口径均按证据账本核对，疑点已标记。笔记可进入 S3 HTML 渲染。
