# Multi-VAE 解读证据台账（S0）

- **原文**：Xu et al. *Multi-VAE: Learning Disentangled View-common and View-peculiar Visual Representations for Multi-view Clustering*. ICCV 2021.
- **英文 PDF SHA-256**：见 note_images/assets.json 的 source_sha256。
- **已核实发表版本**：ICCV 2021, pp. 9234–9243, DOI 10.1109/ICCV48922.2021.00910, arXiv:2106.11232；本地 PDF 为 CVF 开放获取版本，与 IEEE 出版版本一致（除水印）。

## 证据条目（原文位置 → 事实 → 差异/待核）
| 位置 | 问题 | 原文依据（式/图/表/页） | 事实 | 差异/待核 |
|---|---|---|---|---|
| 摘要/引言 | 解决什么问题、难点 | p.1–2 | 多视图聚类需同时提取跨视图共有信息（聚类用）与视图特有信息；现有深度方法表示纠缠、可解释性弱 | 无 |
| 式(2)–(3) | 生成/推断结构 | p.3 | p(x^v,z^v,c)=p(x^v|z^v,c)p(z^v)p(c)；q_phi(c|{x^v})=∏_k q_phi(c_k\|{x^v}) | 无 |
| 式(4) | 离散先验如何可微 | p.3 | Gumbel-Max 松弛 τ=0.67，s={s_k} 由所有视图拼接编码得到 | PDF 抽取字符错乱，按标准 Gumbel-Softmax 重建 |
| 式(8)–(12) | 目标函数 | p.3–4 | ELBO 分解 + 容量控制 −β|KL−C|；C_c=log K | 式(8) 抽取错乱，按 Jensen 重建 |
| 式(13)–(15) | 容量上界/视图权重 | p.4 | C_c≤log K；β_v=β·E_v/max_v E；按视图复杂度自适应加权 | 无 |
| 式(16) | 聚类判据 | p.5 | Multi-VAE-C: y_i=argmax c_j；Multi-VAE-CZ: [c;{z^v}] → K-means | 无 |
| 算法1 | 训练流程 | p.5 | 变分推断 → 重参数 → 解码 → 按式(15)更新；输出 c,{z^v} | 无 |
| 4.1 数据集 | 数据配置 | p.5–6 | 6 数据集：Multi-COIL-10/20、Object-Digit-Product、Multi-MNIST、Multi-Fashion、Digit-Product | 跨数据集视图，一一对应聚类 |
| 4.3 实现 | 超参 | p.6 | Conv32⁴-Conv64⁴-Fc256, z^v=10维, τ=0.67, Adam lr0.0005, 500ep, β=30, C_z max=5 | 无 |
| 表1 | 小规模对比 | p.6 | Multi-VAE-CZ 在三数据集全面最优（ACC .993/.980/.977） | 颜色标注→加粗；完整表头/单位见截图 |
| 表2 | 大规模对比 | p.6 | Multi-MNIST .999；Multi-Fashion .907（NMI 次优，DEMVC .903 最优）；Digit-Product .925 | "–" 表示基线复杂度过高未报告 |
| 表3 | 消融 | p.8 | vanilla .872 / β-VAE .683 / 仅 C_z .704 / 仅 C_c .902 / C_c+C_z .993 | 证明单纯增大 KL 权重无效，容量控制关键 |
| 图2/3 | 解耦语义 | p.7 | c 控制类别语义、z^v 控制类内视图变化；不同数据集特有因子（粗细/角度/灰度/朝向） | 无视觉模型，依据正文与图注 |
| 图4/5 | 学习过程 | p.7 | c 的聚类能力逐步增强，z^v 降低；t-SNE 展示全局表示分离 | 无 |
| 图6 | 参数/收敛 | p.8 | β、C_z 不敏感；损失收敛 | 无 |

## 选定原始素材（原文截图）
| 文件 | 页 | bbox | 设计检验 | 插入点 |
|---|---|---|---|---|
| note_images/original-table-1.png | 6 | [50,70,545,268] | 小规模 SOTA 对比 | 五、实验与结果分析 → 小规模数据集 |
| note_images/original-table-2.png | 6 | [50,276,545,472] | 大规模 SOTA 对比 | 五、实验与结果分析 → 大规模数据集 |
| note_images/original-table-3.png | 8 | [60,70,275,166] | 组件消融 | 五、实验与结果分析 → 消融研究 |

## 缺失/未验证
- 图片内容因当前模型无视觉输入未逐张肉眼核对；依据自动抽取几何、图注与正文对照。
- Table 1/2 中红色/蓝色标注的具体数值（最优/次优）以数值比较复核，统一以加粗表示最优。
