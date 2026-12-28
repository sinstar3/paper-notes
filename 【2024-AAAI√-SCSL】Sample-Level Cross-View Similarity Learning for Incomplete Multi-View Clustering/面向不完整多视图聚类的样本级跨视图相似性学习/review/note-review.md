# CARD 笔记复核记录

## 交付物信息

- 笔记文件：`面向不完整多视图聚类的样本级跨视图相似性学习.md`（位于中文译文子文件夹内）
- 核实中文题目：`面向不完整多视图聚类的样本级跨视图相似性学习`（= 文件名 = front matter title = h1 = HTML title）
- SHA-256（笔记最终字节）：`42be96ae5265f3f4233a4cff9c2023bd7b69e40bc6cd37af15c2f085bf175fd8`
- 公式数（check_notes.py）：178
- 图片数（check_notes.py）：5
- 生成日期/时间：2026-12-19 00:50 (+0800)
- 版本：paper-reading-notes 技能 CARD v1（S0→S1→S2 完成）
- 审查状态：PASS（errors=[]）
- 检查工具：`C:\Users\xin shen\.dsh\skills\paper-reading-notes\scripts\check_notes.py`，脚本 SHA-256 `85278ab7202be1c3d7a496b0a069c1aa556f9138d28e623bea0cd5a03ff36b6d`
- 检查报告：`review/note-check.json`

## 文件来源（溯源标签仅在此与 evidence-ledger.md 出现）

- 来源 PDF：原英文 AAAI-24 PDF（论文文件夹根部），SHA-256 `e3a5d914c6c82162d0ba2c88f54f34fc2f60ecbf955e3ebc092f9f475b0c21e0`（见 evidence-ledger.md `PDF-SHA256`）
- 实验表格/图截图：由 `crop_pdf_assets.py` 从原 PDF 裁出，scale=3，5 个 PNG（original-table-2/3/4、original-figure-2/3），页码与 bbox 见 evidence-ledger.md「图表裁剪溯源」。
- 跨栏校验：表 3 与表 4 为全宽（span=full）元素，裁全宽 bbox；`page.get_text(clip=...)` 已确认含完整表头/数值/表注；译 PDF 第 7 页右半墨迹覆盖比约 0.90，跨栏右半真实渲染。
- 数值、公式、设置、复杂度来源见 evidence-ledger.md 各 `*SOURCE` 标签。

## 复核维度

- CARD 六章节：一 主要研究内容 / 二 主要贡献 / 三 主要动机 / 四 具体算法 / 五 实验与结果分析 / 六 总结 / 来源 —— 完整。
- 问题→方法链：单视图共现限制与列和放大误差 → 样本级跨视图相似度（覆盖 n² 样本对）→ 共识表示 + 正交投影 → 图拉普拉斯正则 → 交替更新 + 谱聚类。链条完整。
- 核心求解器：S 的单纯形约束二次型（式 8–10，闭式解 + 牛顿法求 η）、W^(p) 的正交约束（式 12，GPI）、G 的闭式解（式 15，线性方程组）；每个变量有来源、维度、公式与下游用途。
- 数值口径：SCSL ACC 79.21/71.55/32.62/48.19/17.70/17.61 对应六个数据集（MSRCV/ORL/ProteinFold/Wiki/CCV/SUNRGBD），缺失率 0.1–0.9（步长 0.1），提升 6.01/4.61/4.79/0.92/3.63/3.41 个百分点；消融由表 4 支撑；参数敏感性/收敛由图 3 支撑。
- 引用规范：全文 `[N]`（[1][2][3]），无 `\cite{` / `\ref{`（grep 计数 0）。
- 溯源标签未泄漏：笔记正文/图注/alt/来源段无「原 PDF 截图/原文截图/页码/bbox/evidence」等词（check_notes.py 未报错）。
- 参考文献：[1] 经 DOI 10.1609/aaai.v38i12.29310 与 AAAI 官方 citation 页核实作者顺序、年份、卷期页 38(12):14017–14025（见 evidence-ledger.md `REF-VERIFY`）。
- 标题一致性：文件名、front matter title、h1 三者完全一致。

## 差异与处理

- 译文中一处 $D^{(p)}$ 定义原缺负号（$-2\sum$），已按原文式 (12) 定义补正。
- 其余与原文无实质差异；疑似笔误/图表编号不一致见 `review/translation-review.md`。
