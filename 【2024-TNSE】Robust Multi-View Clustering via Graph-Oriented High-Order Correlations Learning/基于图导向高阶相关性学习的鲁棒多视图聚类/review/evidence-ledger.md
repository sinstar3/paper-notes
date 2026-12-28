# 证据账本 · GHCL 阅读笔记

> 每项数值/公式/声称均标注来源。源 PDF 文本层位于 `_raw\raw.txt`（1425 行）；结果表为矢量轮廓无文本层，采用 `images/original-table-{2,3,4,6}.png` 裁剪图目视核对，并在 LaTeX 中重建为可编辑表格。

| ID | 声称 / 数值 | 类型 | 来源 | 核对方式 | 置信度 |
|---|---|---|---|---|---|
| E01 | 题名、作者 Wenzhe Liu / Jiongcheng Zhu / Huibing Wang / Yong Zhang、IEEE TNSE 12(2):559–570、DOI 10.1109/TNSE.2024.3485646 | 书目 | `_raw\raw.txt` 头部；源 PDF 首页 | 文本逐字核对 | 已核实 |
| E02 | 方法名 GHCL（Graph-oriented High-order Correlations Learning） | 术语 | `_raw\raw.txt` 全文 | 全文检索；排除旧 tex 的 UTLF_IMC 污染 | 已核实 |
| E03 | 谱聚类目标 min Tr(FᵀLF)、W 构造、TRPCA/LRTC 讨论 | 公式 eq:c1–eq:c4 | `_raw\raw.txt` II-A | 源文公式段逐式转写 | 已核实 |
| E04 | 自适应置信度 γv = 1/(2‖G−Sᵛ‖_F) | 公式 eq:c9 | `_raw\raw.txt` II-B | 源式(9)逐项核对 | 已核实 |
| E05 | 总体目标：ℓ2,1 误差 + γv‖G−Sᵛ‖_F² + λ3Tr(FᵀL_G F) + Tucker 约束 + 图约束 | 公式 eq:c14 | `_raw\raw.txt` II-C | 源式(14)逐项核对 | 已核实 |
| E06 | ADMM 子问题 eq:c15–eq:c33，Algorithm 1 "The Optimization Procedure for GHCL" | 算法 | `_raw\raw.txt` II-D（约 561–985 行） | 逐式转写；变量更新顺序核对 | 已核实 |
| E07 | 收敛准则 ‖X−XD−E‖∞ ≤ 1e−7（算法停止 max{‖Xᵛ−XᵛDᵛ−Eᵛ‖∞,‖Y−D‖∞}≤σ） | 公式 eq:c34 | `_raw\raw.txt` 定理1/收敛段 | 源式(34)核对 | 已核实 |
| E08 | 复杂度 O(rm+mN+3m+m²+c)TN² | 公式 | `_raw\raw.txt` II-E | 源文复杂度段核对；笔记已注单项 O(mN³) 口径差异 | 已核实 |
| E09 | 11 个数据集名称、MATLAB R2020a、i7-13700K、6 指标 | 实验设置 | `_raw\raw.txt` III-A；Table III 裁剪 | 文本 + 目视交叉 | 已核实 |
| E10 | 13 方法基线列表（DiMSC/GMC/LMSC/LT-MSC/SDSNE-km/SDSNE-sc/LiAGL-MC/PLCMF/UDBGL/LICAG/AGLSR/LRTG 等） | 基线 | Table IV/V 表头裁剪 + raw.txt | 目视逐列核对 | 已核实 |
| E11 | GHCL 在 EYaleB/ORL/COIL20/UCI-Digit/3Sources/SUNRGBD 最优，BBC/ALOI_100 次优 | 结论 | `_raw\raw.txt` III-B；Table IV/V | 文本 + 裁剪图交叉 | 已核实 |
| E12 | EYaleB 六指标提升 30.8/28.4/49.8/44.0/38.0/37.9%；COIL20 13.4/5.3/18.4/17.4/18.4/18.6% | 数值（作者报告） | `_raw\raw.txt`:1055–1057 | 逐字核对；笔记注明与表内差值口径不同 | 已核实（口径注意） |
| E13 | EYaleB ACC：GHCL 0.980 vs LRTG 0.954；COIL20 ACC：GHCL 0.994 vs LRTG 0.927 | 数值 | Table IV 裁剪图 `images/original-table-4.png` | 目视核对 | 已核实（目视） |
| E14 | 消融均值 GHCL .957/.891/.901/.925/.929/.922 vs GHCL-A .917/.846/.829/.869/.872/.868 | 数值 | Table VI 裁剪图 `images/original-table-6.png` + raw.txt | 目视 + 文本交叉 | 已核实 |
| E15 | 秩敏感 (50,50,V) ACC .985 / (100,100,V) ACC .398；λ1 网格、k 网格 | 数值 | Table IX（源表）+ raw.txt III-B | 源表核对 | 已核实 |
| E16 | 反例：CiteSeer Precision SDSNE-sc .592 > GHCL .489；SUNRGBD Recall GMC .924 > GHCL .129；ALOI_100 LiAGL-MC ACC .825 > GHCL .774 | 数值 | Table IV/V 裁剪图 | 目视核对 | 已核实（目视） |
| E17 | 运行时间：EYaleB 2.690s、ORL 1.550s、Prokaryotic 1.212s、COIL20 16.905s、UCI-Digit 25.952s | 数值 | Table VII + raw.txt | 源表核对 | 已核实 |
| E18 | 结论自述局限：高复杂度为主要挑战，future work 张量化二部图 | 声称 | `_raw\raw.txt` IV 结论 | 文本逐字核对 | 已核实 |
| E19 | 定理 1 "证明"实为停止阈值陈述，非数学收敛证明 | 判断 | `_raw\raw.txt` 定理1段 | 文本核对；笔记如实标注 | 已核实 |
| E20 | 式(24)–(28)/式(31) 原文 λ/λ₃、Gᵢ/gᵢⱼ 符号混用 | 判断 | `_raw\raw.txt` II-D | 逐式核对 | 已核实（复现需回源） |

## 覆盖缺口说明

- 结果表（II/III/IV/VI 等）源 PDF 无文本层，全部依赖裁剪图目视核对；E13/E16 等为目视读取，存在低概率转录偏差，已在 note-review.md 列为需注意项。
- 未引用文献 ref28、ref32 保留源编号，不影响证据链。
- 未对任何数值做推断或补全；所有值可回溯到上表所列来源。
