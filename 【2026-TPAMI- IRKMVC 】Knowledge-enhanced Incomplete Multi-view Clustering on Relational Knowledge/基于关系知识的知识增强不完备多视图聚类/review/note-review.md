# 解读笔记审查记录

- 生成日期：2026-11-29
- 笔记：基于关系知识的知识增强不完备多视图聚类.md
- 核实中文题目：基于关系知识的知识增强不完备多视图聚类（与译文 .tex \title、md 文件名、front matter title、h1、HTML title/h1 一致）
- 原文：Knowledge-enhanced Incomplete Multi-view Clustering on Relational Knowledge.pdf（15 页，IEEE TPAMI 2026，DOI 10.1109/TPAMI.2026.3754812）
- 作者核实：Ke Liang, Mengjiao Zhang, Hao Li, Xinhang Wan, Weixuan Liang, Tianrui Liu, Miaomiao Li, Xinwang Liu（后两位通讯，Xinwang Liu IEEE Senior Member）——委托方给定，未再检索

## S2 校验
- sha256：fc6934c3340d5911dd44049be6d5f73c737be33a7e0299de4318f5ae20321ae5（2026-12-25 重跑 check_notes.py 刷新；与此前记录 443e9b05… 不同，因笔记/HTML 导出后哈希已更新，与 build.json 一致）
- 公式数：113，图片数：8，错误：0（review/note-check.json）

## 证据账本
- review/evidence-ledger.md：方法数据流（对象/目标/输入/输出）、公式清单 (1)–(11)、表格与关键图页码 bbox、关键数值逐项记录。

## 表格/图来源（原 PDF 裁剪，note_images/assets.json + review/evidence-ledger.md）
- table2-datasets p7 (bbox 54,44,300,139)、table3-results p9 (bbox 50,44,560,292，已加宽容纳最左 MV- 字样)
- fig2-framework p4、fig4-ablation p10、fig5-runtime p10、fig6-imputation p10、fig7-tsne-compare p11、fig8-tsne-rates p11
- 所有裁剪均用 pymupdf.get_text(clip=Rect) 核对内容、ink 比例判断非空白。表格图保留表号与完整表头（TABLE 3 十列全部保留）。TABLE 3 首版左边界 x=70 截断 MV- 字样，重裁为 x=50 并更新 assets.json。

## 内容核对
- 公式 (1)–(6)、(8)–(11) 与原文逐条核对一致；式 (7) 原文缺失（算法1步5引用但正文从(6)跳到(8)），按原文保留引用未虚构公式。
- 关键数值逐项核对原文：ACC（五个数据集顺序 MV-ConceptNet-I/MV-Nation-I/MV-Nell-I/MV-UMLS-I/MV-WordNet-I）= 0.8443/0.7445/0.7128/0.7327/0.8755；作者报告 ACC 提升 0.0751/0.0317/0.0521/0.0456/0.1128，NMI 提升 0.0196/0.0359/0.0105/0.0350/0.1431；运行时间 MV-Nation-I 1.56s、MV-ConceptNet-I 12.35s；90% 缺失率下 MV-ConceptNet-I ACC 由 0.7824 降至 0.3897。均与原文一致。
- 对比方法表述采用"对比方法中 X 的 ACC 为…"，未使用"次优方法 X"这类随缺失率名次变化的表述。
- 笔记只写论文方法、可追溯推导与作者报告实验；未写复现计划、训练记录、个人判断。

## 差异与注意
- 原文式 (7) 缺失，按原文保留；笔记与译文一致。
- Fig.3 缺失率曲线各点数值文本层不可读，仅转述作者稳定性结论，不编造逐点数值。
- HTML 依委托方明确指示直接导出，跳过人工确认门槛，未加"待确认"标记。

## 审批状态
- 笔记与 HTML 均已生成；依用户先前指示无需人工确认。
