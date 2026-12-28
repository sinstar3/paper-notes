# Evidence ledger — 基于张量补全的不完整多视图聚类

原文：Tensor Completion-Based Incomplete Multiview Clustering (Xia, Gao, Wang, Gao), IEEE TCYB vol.52 no.12, Dec 2022, pp.13635–13644, DOI 10.1109/TCYB.2021.3140068.
本地原 PDF SHA-256（crop_pdf_assets.py 记录）：b9f6164363ccd2c2a52013b8cd90978d70deab97683480bcc4c0c63733d791fb。
来源核验：论文首页即标注期刊卷期页码与 DOI；标题/作者/摘要与待译 PDF 完全一致（无需外部全文版本比对，PDF 本身为已发表版）。PDF 为 IEEE Xplore 授权下载版（西南交通大学授权，2026-11-25 下载），无 anonymous/under-review 标记。

## 身份与出处
| 项目 | 值 |
|---|---|
| 题目 | Tensor Completion-Based Incomplete Multiview Clustering |
| 作者 | Wei Xia, Quanxue Gao, Qianqian Wang, Xinbo Gao |
| 期刊 | IEEE Transactions on Cybernetics |
| 卷/期/页/日期 | vol.52 / no.12 / pp.13635–13644 / Dec. 2022 |
| DOI | 10.1109/TCYB.2021.3140068 |
| 方法简称 | 原文未给出统一缩写，笔记沿用描述性称谓“基于张量补全的不完备多视图聚类”（TC-IMC） |

## S0 passage 台账（planned passage / question / 原式表页 / facts / discrepancies）

### 引言与动机
- passage: §I Introduction（PDF p1–2, raw.txt 行 10–128）
- question: 现有 IMC 方法缺陷是什么？本文为何用张量补全？
- facts: 现有方法只考虑视图内（intraview）相似结构，忽视视图间（interview）相似结构；IMSC-AGL [15] 三点不足：①学习图不能刻画含缺失视图的整体数据簇结构；②忽略视图间相似结构；③隐式假设各视图贡献相等（α 均等）。这些事实来自原文正文逐段陈述。
- discrepancies: 无。

### 贡献
- passage: §I 末尾三条贡献（PDF p2, raw.txt 行 100–128）
- question: 三项贡献及机制？
- facts: ①用张量 Schatten p-范数补全构建含缺失视图的整体图，兼顾视图内/视图间相似结构并保留未缺失数据关系；②对相似度矩阵施加连通性约束，使连通分量近似簇；③用自适应加权显式区分不同视图贡献。
- discrepancies: 原文 p2 一句 "guarantee the learned entire graph not only characterizes the similarity structure of interview but also well characterizes the similarity structure of interview" 明显重复笔误（应为 interview / intraview），译注已说明。

### 核心符号与方法
- passage: §III Methodology（PDF p3–6, raw.txt 行 189–560），式(1)–(27)、算法 1
- question: 目标函数、约束与交替求解推导？
- facts: 式(3) 为张量 Schatten p-范数补全 min‖Z‖_{Sp}, s.t. C_Ω(Z)=C_Ω(S̄), 0≤Z^(v), Z^(v)1=1；补全算子式(4) 在非缺失位置保留 Z、在缺失位置置 0；定义 1 给出张量 Schatten p-范数式(5)；引理 1（拉普拉斯零特征值重数=连通分量数）与 Ky Fan 定理把秩约束 rank(L^(v))=n−K 转为式(7) min tr(FᵀL^(v)F)；式(8) 加连通性约束 β tr(FᵀLF)；式(9) 加自适应权重 1/α^(v)；式(10) 引入辅助变量 M、W^(v) 的 ALM 增广拉格朗日；四个子问题式(11)–(22) 给出闭式解（Z 用式(12)、M 用式(16) 的 t-SVD/FFT 收缩、W 用式(20)+式(21) 行和约束、F 用式(22) 取 L_W/α 的 K 个最小特征值对应特征向量、α 用柯西-施瓦茨式(26)）；乘子与惩罚参数式(27)。复杂度 O(N³+2N²V log N)。
- discrepancies: 双栏抽取导致式(6)–(27) 大段字符错行（如 interview/intraview 混排、公式符号错位）；译文据数学与上下文重建，编号与原文一一对应，属可追溯重建而非逐字抽取。

### 数据集与设置
- passage: §IV-A Experimental Setup（PDF p6–7, raw.txt 行 566–648）
- question: 用了哪些数据集/缺失设置/对比算法/指标/参数？
- facts: HW(2000,10类,2视图:76维 Fourier+216维 profile)、BDGP(2500,5类,2视图:1750维 visual+79维 textual)、ORL(40人×10图,4视图:LBP1024/GIST512/PHOG1024/灰度)、3Sources(984篇/选169 gallery,6主题,3视图)、BBCSport(737篇/选116四视图文档,5类)。两类不完备：①部分样本有完整视图（HW/BDGP，随机选 10/30/50/70% 配对，其余按比例删第1/第2视图）；②无样本有完整视图（ORL/3Sources/BBCSport，每视图随机删 55% 数据）。对比：SC、ConSC、AMGL、RMSC、GPVC、IMG、BSV、Concat、IMSC-AGL。指标 Purity/NMI/ACC，5 次均值。参数 p∈[0.1,1.0] 步长 0.1；β∈{0.0001,0.001,0.005,0.01,0.05,0.1,0.5,1,1.1,1.5,5}。
- discrepancies: 无。

### 实验结果（原表截图）
- passage: §IV-B–D（PDF p7–9, raw.txt 行 648–777），表 I/II/III、图 2/3
- question: 主要提升、消融、收敛？
- facts: ①表 I（第一类缺失）所提方法整体最优，多数情形优于次优 IMSC-AGL；②表 II（第二类缺失）3Sources 上较 IMSC-AGL ACC/NMI/Purity 提升约 23.56%/20.38%/14.81%，BBCSport 约 8.45%/11.08%/7.24%；ORL 上较次优单视图 Concat 的 Purity/NMI 提升 19.29%/20.96%；③表 III 自适应加权不可缺（去掉后 α^(v)=1/V，性能下降）；④图 2 p 敏感：p≠1 整体优于 p=1（p=1 退化为张量核范数），BBCSport p=0.5、3Sources p=0.3 最佳；⑤图 3 收敛：几步迭代内变量误差下降、聚类趋稳；作者声明多块 ALM 收敛性理论未解决、仅实验验证。
- discrepancies: 表 I/II/III 在原 PDF 为矢量/图片，文本抽取无逐格数值，笔记嵌原表截图并引用作者文字结论，不转录逐格数据。p 与 β 的数值、提升百分比均取自原文文字。

## 选用图像台账（design / insertion / rationale）
| 图像 | 来源页 | 检验的设计 | 插入位置 | 选取理由 |
|---|---|---|---|---|
| images/fig1.png | PDF p4 图 1 | 张量补全示意（Z 的前切片描述多样本跨视图相似性） | §四 模型 | 支撑视图间相似结构/张量多秩的直觉 |
| images/fig2.png | PDF p8 图 2 | Schatten p-范数中 p 的影响 | §五 消融 | p 敏感度证据 |
| images/fig3.png | PDF p9 图 3 | 收敛性 | §五 收敛 | 支撑“快速收敛”结论 |
| note_images/original-table-1.png | PDF p7 表 I | 第一类缺失下各方法对比 | §五 结果 | 主结果表（含完整表头与数值） |
| note_images/original-table-2.png | PDF p7 表 II | 第二类缺失下各方法对比 | §五 结果 | 关键提升来源表 |
| note_images/original-table-3.png | PDF p8 表 III | 自适应加权消融 | §五 消融 | 组件证据 |

## 缺失/未核验项
- 无视觉输入，图像截图只经坐标核验（bbox 对齐文字块），未做像素级可读性确认。
- 表内逐格数值未转录（原 PDF 文本层不含表格数值），依赖原表截图保留。
