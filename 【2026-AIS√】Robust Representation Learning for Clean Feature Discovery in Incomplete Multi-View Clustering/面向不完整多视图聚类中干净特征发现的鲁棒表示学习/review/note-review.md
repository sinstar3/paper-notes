# 解读笔记审核记录

- project · 面向不完整多视图聚类中干净特征发现的鲁棒表示学习 · 待审核 · SHA-256: f8faa603638f43085d290a5e597d975c7848ad32bac5b54401ad68847c6ea5c1
- 检查脚本: scripts/check_notes.py（paper-reading-notes 技能）；报告: review/note-check.json
- S2 结果: 错误数 0；公式数 192（含行内公式与按 \tag{} 编号的式(2)–(29)）；图片数 14（译文 images/fig1–fig7 共 7，note_images/table2–table8 共 7）
- 题目一致性: front matter title、Markdown h1、文件名三者均为「面向不完整多视图聚类中干净特征发现的鲁棒表示学习」；S3 HTML 的 <title> 与 <h1> 将再次核对。
- 来源截取说明: 表2–表8 用原文 PDF 按图注坐标裁剪（整页宽 x≈42–545，单栏表2 x≈42–292），保留原表号/表头/数值/注释；图1–图7 复用译文 images/。
- 数值核对要点: BDGP p=0.9 RIMVC Purity 62.48 vs SWCGL 53.69；BDGP p=0.1 ACC 48.08 vs GREATF 43.00；BBCSport r=0.5 ACC 57.90 vs HCLS-CGL 54.96。消融 ACC 表8(d1/d2/完整): BDGP 33.77/35.84/48.08、ProteinFold 26.48/29.47/32.99、ORL 69.90/71.30/73.55、BBCSport 57.90/88.05/90.44、MSRCV1 75.24/87.62/90.48。
- 原文疑点照录: 译文审查记录的 10 条原文表述/记号问题已在笔记第五节末尾「原文疑点照录」逐条列出，不自行修正。
- 原表与译文不一致（照录，以原文为准）: 原文表8 中 RIMVC 行 ORL Purity=77.85±1.33、BBCSport Purity=90.48±0.27；译文 tex 编译 PDF 对应格为 84.75±2.86 与 91.51±0.00。本笔记表格用原文截图、正文引原文数值。
- 待办: 执行 S3 render_html.py（用户已明确跳过人工确认），核对 HTML 标题/KaTeX/图片相对路径；清理所有 "_" 前缀临时文件。
