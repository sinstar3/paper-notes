# 证据台账（Evidence Ledger）

> 本文件集中保存阅读笔记的溯源信息：来源 PDF、页码、裁剪坐标、表格为何以图片呈现、已发表版本核对、事实与差异。读者可见的 Markdown 笔记与 HTML 正文不携带任何溯源标签、页码或裁剪坐标。

## 1. 来源与版本核对

| 项目 | 内容 |
|---|---|
| 来源 PDF | `Incomplete contrastive multi-view clustering with highconfidence guiding.pdf`（论文文件夹根） |
| 来源 PDF SHA-256 | `12fb90ea490c93d61583c26ee5fda1190b52833666d612a9887df63fd8c2bcfd` |
| 版本 | AAAI-24 会议正式论文集版本（Proceedings of the Thirty-Eighth AAAI Conference on Artificial Intelligence, AAAI-24），论文页 pp. 3202–3210；PDF 共 12 页（含附录） |
| 标题（原文） | Incomplete Contrastive Multi-View Clustering with High-Confidence Guiding |
| 作者（核对顺序） | Guoqing Chao, Yi Jiang, Dianhui Chu |
| 单位 | Harbin Institute of Technology, Harbin, China |
| 出版记录核对 | DOI: 10.1609/aaai.v38i10.29000；AAAI 官方论文集（ojs.aaai.org）；另存公开预印本 arXiv:2312.09687v1；代码 https://github.com/liunian-Jay/ICMVC |
| 中文译题（已验证） | 高置信度引导的不完整对比多视图聚类 |
| 版本差异 | 本地 PDF 已带 AAAI 正式出版信息，非匿名/在审版本；译题与笔记统一采用已验证译题，与正式出版版本一致 |

## 2. 已选原图与原表（含页码与裁剪坐标）

所有裁剪图位于 `note/images/`，均为**原 PDF 截图**（故在笔记中以图片呈现以保留表头/数值/脚注的完整版式；LaTeX 译文中对应表格为可编辑 LaTeX）。坐标单位为 PDF 点（72/inch，1-based 页码），`has_caption=false` 表示裁剪不含原图注，图注由笔记正文给出（只含编号与内容，无溯源信息）。

| 文件 | 标签 | PDF 页 | bbox (x0,y0,x1,y1) | 尺寸(px) | has_caption | SHA-256 |
|---|---|---|---|---|---|---|
| original-table-1.png | Table 1 | 5 | [54,54,558,224] | 1512×510 | false | 3274486d361afcad88dd0dddeb5b7c8eff579c535188e4b238c84d3db817460a |
| original-table-2.png | Table 2 | 6 | [54,522,293,576] | 717×162 | false | 74ceec0dd1af76cfee0c699aacd6e7147dd6bf1aa2e82b67918cccb39c9560a2 |
| original-table-4.png | Table 4 | 11 | [54,84,558,484] | 1512×1200 | false | fc83a6b43f93a7cb33f3406df7fb6e3d985d7ac3f03c4a5c0a99e24c8592a2d1 |
| original-figure-2.png | Figure 2 | 2 | [54,400,293,483] | 717×249 | false | 390516104d9dd743b7ab805b7f7b7d87388dbc9558176447dda0fb3cd0dfc991 |
| original-figure-3.png | Figure 3 | 6 | [54,45,558,167] | 1512×366 | false | b7218491f1a5bc2570af5b40567daf6221cc8823f7fcfd0e7ddd2c771465b014 |
| original-figure-4.png | Figure 4 | 7 | [54,45,558,193] | 1512×444 | false | 42e2161afeaaf7d4e5e1882d730ebada18942aa7a628983856b4e7acf1234cdb |
| original-figure-6.png | Figure 6 | 7 | [318,215,558,353] | 720×414 | false | 7daa27312cea6b1161dc4594705c162546549e8e2f7c7b0e58b3d007206d255d |
| original-figure-7.png | Figure 7 | 7 | [318,400,558,541] | 720×423 | false | 2f47ba16748b5834750f28e7a16bc01ae4fb961aac2f1cc059e65aca9e5626dc |

完整机器可读清单见 `note/images/assets.json`（含每图裁剪文本字符数，用于核对表头/数值/脚注未丢失）。

### 裁剪完整性核对
- Table 1：跨双栏（x 54–558）。裁剪文本 1095 字符，含 17 列完整表头（Dataset / Method / BSV / Concat / PVC / MIC / DAIMC / Completer / DSIMVC / DIMVC / Ours，各含 ACC/NMI/ARI）与 η=0、η=0.3 两个块全部 9 行数值及脚注（"-" 表示不可用）。通过 `get_text(clip=Rect)` 与 3× 渲染目检确认表头/数值/脚注齐全（表注 "The best and runner-up…" 位于裁剪框下方 y≈234–266，按规则不放进图片，由笔记正文说明）。
- Table 2：单栏（x 54–293）。裁剪文本 303 字符，含表头（Missing Rate / L_ins / L_chg / L_clu / ACC / NMI / ARI）与 4 行完整数值。通过文本提取与目检确认完整。
- Table 4：跨双栏（x 54–558，附录页 11）。裁剪文本 4593 字符。源表实际为 8 列/6 数值列（数据集、方法、完整 ACC/NMI/ARI、不完整 30% ACC/NMI/ARI），含全部 45 行方法与 ±标准差。通过 `get_text(clip=Rect)` 与逐行目检确认完整，纠正了此前误以为 12 数值列的读图误差（已在翻译阶段重建为 8 列可编辑表）。
- Figure 2：单栏。含缺失样本邻接迁移示意与两视图完整示意，不含图注（图注在正文段落给出）。
- Figure 3：跨双栏。三幅误差带子图（Accuracy/NMI/ARI）及图例齐全。
- Figure 4：跨双栏。三幅相似度矩阵（View one / View two / Fused view）及 colorbar 齐全。
- Figure 6：单栏（右栏）。K 敏感性曲线与图例齐全。
- Figure 7：单栏（右栏）。收敛曲线（Loss/ACC/NMI/ARI 图例）齐全。

## 3. 选定对象的证据映射（问题 → 证据 → 笔记插入点）

| 问题 / 论点 | 原方程 / 表 / 图（源页） | 事实（作者报告） | 笔记插入点 | 选择理由 |
|---|---|---|---|---|
| 缺失视图如何处理 | 式(1)(2)、Figure 2（PDF p.2） | 一致性邻接行迁移 A¹_i=A²_i；GCN 消息传递补全；零行不参与卷积 | 三、1.1 符号表 + 1.2 (1) | 方法第一步核心机制，图展示迁移示意 |
| 互补信息如何融合 | 式(3)(4)（PDF p.2–3） | 实例级注意力 softmax(sigmoid(G)/τ) 动态加权 H=ΣΛᵛ⊙Hᵛ | 三、1.2 (2) | 对应论文第二贡献 |
| 一致信息如何对齐 | 式(5)(6)（PDF p.3） | 实例级对比 L_ins，同实例跨视图为正 | 三、1.2 (2) | 对应论文第三贡献 |
| 如何直接输出聚类 | 式(7)–(13)（PDF p.3–4） | 簇级对比 L_clu + 高置信度目标 L_hg；三者等权和；无需后处理 k-means | 三、1.2 (3)、2 求解步骤 | 方法第二步核心 |
| 主结果是否领先 | Table 1（PDF p.5）、Table 4（附录 p.11，±std） | η=0.3：MSRC-V1 87.72/76.97/74.03；NoisyMNIST 96.82/91.96/93.13；HandWritten 82.34/80.24/73.22；完整数据同为表内最高 | 四、1 表1；四、2 表4 | 主对比实验，含完整与 30% 缺失两种设置 |
| 各损失是否有效 | Table 2（PDF p.6） | 去 L_ins ACC 87.72→80.38；去 L_hg 87.72→85.62；去 L_hg+L_clu 做 k-means→70.67 | 四、4 消融 | 组件级证据 |
| 缺失率影响 | Figure 3（PDF p.6） | 缺失率 0→0.9，>0.5 下降加快 | 四、3 | 鲁棒性分析 |
| 可视化与调参 | Figure 4、6、7（PDF p.7） | 融合视图块结构更清晰；K 合理范围 "≤ 每簇样本数的一半"；500 轮收敛 | 四、5 | 辅助证据（可视化、参数、收敛） |

## 4. 未验证 / 差异记录

- 原文式(1) 径向基相似度印刷为 $S^v_{ij}=e^{-\|x_i^v-x_i^v\|^2}$（下标均为 i，疑为排版笔误，按语义应为 $x_i^v-x_j^v$）。翻译与笔记采用语义正确的 $x_i^v-x_j^v$，差异记入 `review/translation-review.md`；笔记正文未展开该式细节，避免引入未验证写法。
- 论文代码仓库与预印本已核对，但笔记仅采用作者报告的实验数值，未运行复现实验，未引入任何复现计划/训练日志/个人判断。
- 各数据集的视图特征维度、部分基线在 HandWritten 上的"不可用"原因，以原表为准；Table 1 中 PVC/MIC/DAIMC 在 HandWritten 标记"-"解释为"非负约束违反"，来自原表上下文与作者文字，未额外推测。
- 主表中同一数据集完整数据（η=0）与 30% 缺失数据分别列出；笔记对性能数字均标注数据集与缺失率，未做跨表笼统排名。

## 5. 笔记标题一致性核对

| 位置 | 值 | 一致 |
|---|---|---|
| 文件名 stem | 高置信度引导的不完整对比多视图聚类 | ✓ |
| YAML front matter `title` | 高置信度引导的不完整对比多视图聚类 | ✓ |
| Markdown h1 | 高置信度引导的不完整对比多视图聚类 | ✓ |
| LaTeX 译文标题 | 高置信度引导的不完整对比多视图聚类 | ✓ |
| HTML h1 / `<title>`（Phase C 生成后核对） | 高置信度引导的不完整对比多视图聚类 | 待生成 |
