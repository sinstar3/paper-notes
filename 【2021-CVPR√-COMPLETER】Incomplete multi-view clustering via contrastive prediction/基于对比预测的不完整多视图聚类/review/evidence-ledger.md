# S0 证据台账（COMPLETER）

- 论文：COMPLETER: Incomplete Multi-view Clustering via Contrastive Prediction（CVPR 2021）
- 官方出版记录：CVPR 2021, DOI 10.1109/CVPR46437.2021.01102, pp. 11178–11187；CVF 开放获取页 https://openaccess.thecvf.com/content/CVPR2021/html/Lin_COMPLETER_Incomplete_Multi-View_Clustering_via_Contrastive_Prediction_CVPR_2021_paper.html
- 作者核对：Yijie Lin, Yuanbiao Gou, Zitao Liu, Boyun Li, Jiancheng Lv, Xi Peng（通信），与本地英文 PDF 一致。
- 说明：本地 PDF 为 CVPR 2021 正式版（含页码 11178–11187），非匿名/在审版本；笔记据此撰写，无版本差异需单列。

## 出处定位（原 PDF 页码为 1-based）
| 段落/问题 | 原始公式/表/页 | 事实 | 差异/待核 |
|---|---|---|---|
| 互信息与条件熵动机 | 式(1)(2)，p.2–3 | 一致性用互信息 I(Z1;Z2)，缺失视图恢复用条件熵 H(Zi|Zj) | — |
| 对比损失目标 | 式(3)(4)，p.3 | L_cl = -Σ_t I(Z1^t;Z2^t) + α[H(Z1^t)+H(Z2^t)]，α=9 | 原文 "over-cluster" 语义已译「逆聚类」 |
| 离散化 | 式(5)(6)，p.3–4 | P=(1/m)Σ_t Z1^t(Z2^t)^T；式(6) 分母 P_d^{α+1}P_{d'}^{α+1} | 文本层乱序，已按字形几何重建并记入译文审阅记录 |
| 双预测定理 | 式(7)(8)(9)(10)，p.4 | E[log P(Zi|Zj)]=E[log Q]+D_KL(P‖Q)；最小二乘→式(9)；Z̄^i=G^(j)(Z̄^j) | — |
| 总目标与训练 | 式(11)（译文记作总损失），p.4 | L = L_cl + λ1 L_pre + λ2 L_rec，λ1=λ2=0.1；先 100 轮预训练 AE，再 400 轮全网络 | 公式编号以译文 tex 内部编号为准 |
| 数据集与设置 | 表 1 前置段，p.5 | Caltech101-20/Scene-15/LandUse-21/Noisy MNIST；η=(n-m)/n；5 次随机初始化取平均 | 原文 wrote "LandUse-15" 于训练时间处，实为 LandUse-21，笔记统一为 21 并按原文记录 |
| 主实验 | 表 1，p.5 | 4 数据集 × {Incomplete η=0.5, Complete η=0} × ACC/NMI/ARI；COMPLETER 全面最优 | 原 PDF 红/蓝标最优次优，截图保留 |
| 消融 | 表 2，p.7 | 7 行三种损失组合；三者齐全 68.44/67.39/75.44 | 截图保留 ✓ 标记 |
| 缺失率/参数 | 图 3、图 4，p.6 | η 从 0 到 0.9；λ1 鲁棒、λ2 敏感 | 用原图对象说明，不编造数值 |
| 熵与可视化 | 图 5、图 6，p.7 | α 增大→熵升→性能先升后降；缺失视图可恢复 | — |

## 选取的原始图/表（插图点与设计）
- 表 1 → 第 5.2 节性能对比处：支撑“四数据集全面最优”主张，保留完整表头/数值/注释。
- 表 2 → 第 5.4 节消融处：支撑“三项损失均不可缺”的组件主张。
- 图 3/4 → 第 5.5 节参数分析：缺失率鲁棒性与 λ 敏感性。
- 图 6 → 第 5.5 节可视化：缺失视图恢复证据。
- 裁剪：note_images/original-table-1.png、original-table-2.png（crop_pdf_assets.py，scale 3，manifest 见 note_images/assets.json）。
