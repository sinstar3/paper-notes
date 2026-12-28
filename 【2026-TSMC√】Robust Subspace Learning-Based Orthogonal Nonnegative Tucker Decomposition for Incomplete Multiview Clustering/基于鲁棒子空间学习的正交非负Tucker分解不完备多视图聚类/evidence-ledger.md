# S0 证据台账（Evidence Ledger）

论文：*Robust Subspace Learning-Based Orthogonal Nonnegative Tucker Decomposition for Incomplete Multiview Clustering*
中文题名：基于鲁棒子空间学习的正交非负Tucker分解不完备多视图聚类
来源：`raw.txt`（英文原文抽取，14 页）与已校验的中文 LaTeX；实验表格为原 PDF 截图 `note_images/table1..7.png`（数值单元格为矢量图形，正文文本层无数字，笔记数值经 OCR 双重核对）。

---

## 1. 出版元数据
| 项目 | 值 | 来源 |
|---|---|---|
| 题目 | Robust Subspace Learning-Based Orthogonal Nonnegative Tucker Decomposition for Incomplete Multiview Clustering | 原文首页 |
| 作者 | Jingfeng Su, Hangjun Che, You Zhao, Deqiang Ouyang, Xing He, Man-Fai Leung, Shiping Wen | 译文 LaTeX `\author` / 原文首页 |
| 期刊 | IEEE Transactions on Systems, Man, and Cybernetics: Systems, 2026 | 译文来源段 |
| DOI | 10.1109/TSMC.2026.3717430 | 译文来源段 |
| 代码 | https://github.com/suxiao1824308603/SONTDML | 译文来源段；根目录 `SONTDML-main/` 为用户克隆的代码 |
| 篇幅 | 正文 14 页（补充材料附录 A/B、补充表 II/III、补充图 1–3 不在正文内） | 笔记来源段 / raw.txt 14 页 |

【未解决】原文首次提交/录用/出版日期、卷期页码：抽取文本未见，待与 IEEE 页面核对。

## 2. 问题定位与动机
| 主张 | 来源 | 原文要点 |
|---|---|---|
| IMVC 目标是对存在数据缺失的样本进行补全与划分。 | 摘要 / 第 I 节 | "incomplete multiview clustering (IMVC) … completion and partitioning" |
| 多数 IMVC 用矩阵分解获得低维表示，忽略跨视图高阶关系且表示缺乏判别性。 | 摘要 / 第 I 节 | 引出张量化建模与正交约束 |
| 现有 IMVC 的视图对齐多用两两 Frobenius 差，只能刻画低阶关系。 | 第 I、III-B 节 | 改用张量堆叠 + Tucker 分解 + 张量核范数 |
| Frobenius 范数对异常值敏感。 | 第 I、III-A 节 | 误差 `E^(h)` 用 ℓ2,1 范数按列抑制离群样本 |
| 低维表示判别性不足。 | 第 I、III-C 节 | 对 Kronecker 积施加正交约束，并用图拉普拉斯 `Tr(F^T L F)` 保持局部几何 |

## 3. 数学对象与方程（编号沿用原文）
| 编号 | 内容 | 来源 |
|---|---|---|
| (1) | 完备情形自表达模型：min Σ_h Ψ(Z^(h)) + ω Ω(E^(h))，s.t. X̄^(h)=X̄^(h)Z^(h)+E^(h)。 | 第 III 节 |
| (2) | 不完备情形：min Σ_h Ψ(Z^(h)) + ω Ω(E^(h))，s.t. X^(h)+A^(h)P^(h)=(X^(h)+A^(h)P^(h))Z^(h)+E^(h)；P^(h)_{i,j}=1 表示第 h 视图第 i 个缺失样本对应全局第 j 个样本。 | 第 III 节 |
| (3) | 对 Z∈R^{N×N×H} 的 Tucker 分解：min ‖Z−G×₁U×₂V×₃W‖_F²，s.t. G,U,V,W≥0。 | 第 III 节 |
| (4) | 模式 2 展开：min ‖Z_(2)−V G_(2)(W⊗U)^T‖_F²。 | 第 III 节 |
| (5) | 借鉴单侧正交 NMF [24]：min ‖X−F G^T‖_F²，s.t. G^T G=I。 | 第 III 节 |
| (6) | 对 NTD 因子 Kronecker 积施加正交约束：min ‖Z_(2)−V G_(2)(W⊗U)^T‖_F²，s.t. (W⊗U)^T(W⊗U)=I，G_(2),U,V,W≥0。 | 第 III 节 |
| (7) | 对称 KNN 相似图 S^(h)，平均相似矩阵 S*=(1/H)Σ_h S^(h)。 | 第 III 节 |
| (8) | 图正则 Tr(F^T L F)，L=D_S−S*，F=V G_(2)。 | 第 III 节 |
| (9) | 统一目标：min_Π ‖Z−G×₁U×₂V×₃W‖_F² + λ₁Σ_h‖E^(h)‖_{2,1} + λ₂Tr(F^T L F) + λ₃Σ_h‖A^(h)‖_F² + λ₄‖Z‖_⊛；约束含式 (2)、(W⊗U)^T(W⊗U)=I、非负、diag(Z^(h))=0、Z^(h)1=1；Π={Z^(h),A^(h),E^(h),G,U,V,W}；张量核范数 ‖Z‖_⊛=Σ_iΣ_j σ_j(Z^(i))（对第三维切片求和，定义 3）。 | 第 III 节 |
| (10) | 引入 D=Z、C=Z 的增广拉格朗日函数（ADMM），乘子 Q₁^(h),Q₂^(h),Q₃^(h)，惩罚 μ，含 λ₂Tr(F^T L F)。 | 第 III 节 |
| (11)–(15) | Z^(h) 闭式更新（含 μY^(h)T Y^(h)+2μI_N 求逆）后投影到行随机约束：Z^(h)_{ij}=0（i=j），(Ž^(h)_{ij}+ϑ)_+（i≠j），ϑ=1/(n−1)−(1/(n−1))Σ_{j≠i}Ž^(h)_{ij}。 | 第 III 节 |
| (16)–(18) | E^(h) 按列 ℓ2,1 收缩（引理 1）：‖E₁(:,i)‖₂>λ/2 时保留并减去 λ/2 倍单位方向，否则置 0。 | 第 III 节 |
| (19)–(20) | A^(h)=−μY₁^(h)Y₂^(h)T[2λ₃I_{N_h}+μY₂^(h)Y₂^(h)T]^{−1}。 | 第 III 节 |
| (21)–(25) | U 的乘法规则更新（含 βU Tr(W^T W) 未定义符号见原文）。 | 第 III 节 |
| (26) | V 更新：含 λ₂S*V G_(2)G_(2)^T 与 λ₂D_S V G_(2)G_(2)^T 项。 | 第 III 节 |
| (27) | W 更新：含 βW Tr(U^T U)。 | 第 III 节 |
| (28)–(31) | G 更新：含 λ₂G×₂V^T S* V 与 λ₂G×₂V^T D_S V 项。 | 第 III 节 |
| (32)–(33) | D 更新：vec(D*)=(2vec(K)+μvec(Z)+vec(Q₃))/(2+μ)，K=G×₁U×₂V×₃W，reshape 为 N×N×H。 | 第 III 节 |
| (34) | C 由 tubal-收缩算子 B_{n₃η}(M)=U*B_{n₃η}(S)*V^T 求解（引理 2），频域对角元素 [1−n₃η/S^(j)(i,i)]_+。 | 第 III 节 |
| (35) | 乘子与惩罚更新：Q₁^+=μ(Y−YZ−E)、Q₂^+=μ(Z−C)、Q₃^+=μ(Z−D)、μ=min(μ_max,ρμ)。 | 第 III 节 |
| (36) | 收敛条件：三个残差（式 (2) 等式残差、Z−C、Z−D）的 ∞-范数均小于 ε 时停止。 | 第 III 节 / 图 6 |
| 初始化 | Z^(h) 由 X^(h) 的二值 KNN 图初始化（缺失样本对应元素置 0）；因子矩阵与核心张量随机生成。 | 算法 1 |
| 参数默认 | μ=10⁻²、μ_max=10⁸、ρ=1.2、ε=10⁻⁸、m₁=m₂=30、m₃∈{2,3}。 | 第 IV 节 / 笔记 4.1 |

## 4. 复杂度与收敛性
- 分析：Z^(h) 求逆 O(HN³)；E^(h) O(HN²d_h)；A^(h) O(Hd_hN²+Hd_hNN_h)；U O(Nm₁+2m₂N²H)；V O(Nm₂+2N²Hm₁)；W O(Hm₃+2N²Hm₁)；G O(m₁m₂m₃+2N²m₁H)；C 的 FFT 与 t-SVD O(HN²log N+H²N²)；D O(HN²)。
- 总复杂度（N_h,d_h,m_i,H≤N）：**O(HN²log N+HN³)**（第 IV 节）。
- 收敛性：非凸多块 ADMM 的理论分析具挑战 [28],[29]；作者证明算法 1 序列 {P^k} 有界、各变量序列满足 Cauchy 性质从而收敛，极限点 P* 是驻点（证明在补充材料附录 A、B）。

## 5. 实验设置
| 项目 | 内容 | 来源 |
|---|---|---|
| 数据集 | 7 个基准：MSRC-v6、YaleA、MSRC-v1、COIL20、100Leaves、Hdigit、Cifar（统计见表 I；Hdigit/Cifar 结果在补充表 II/III） | 第 V 节、表 I |
| 对比方法 | HCLS_CGL [30]、SLESC [17]、IMSC_AGL [31]、FIMVC-VIA [32]、SIMVC-SA [33]、SIMC_ADC [34]、MIMB [35]、PIMVC [18]、TAA-IMC [36]、ASRC [37]、PBDAL [38]（共 11 种） | 第 V 节 |
| 指标 | ACC、NMI、Purity、F-score、Precision、Recall、ARI（均越高越好） | 第 V 节 |
| 缺失率 | 0.1–0.5（表 III–VII 各数据集按 5 个缺失率报告） | 表 III–VII |

## 6. 主要数值（与原文表格截图核对，见 `note_images/table3..7.png`）
- **表 III（MSRC-v6）**：SONTDML 在全部 7 指标 × 5 缺失率下均为第二佳；ACC 0.1→0.5：94.67±0.00、93.16±0.50、92.83±1.45、92.73±0.16、91.83±0.92；缺失率 0.1 时相对第三佳，ACC +4%、NMI +6%、Purity +4%，F-score/Precision/Recall 各 +9%，ARI +10%。ASRC 在该数据集各缺失率下最佳。
- **表 IV（YaleA）**：ACC 0.1/0.3/0.5 = 91.88 / 82.67 / 79.56；NMI(0.1)=90.99、Purity(0.1)=92.06。
- **表 V（MSRC-v1）**：ACC 0.1/0.3/0.5 = 86.49 / 90.33 / 92.24。
- **表 VI（COIL20）**：ACC 0.1→0.5 = 82.73±2.74、81.09±3.05、80.61±2.99、80.95±2.88、80.14±3.20；NMI 全程约 90%。
- **表 VII（100Leaves）**：ACC 0.1→0.5 = 71.32±1.41、70.78±1.61、69.49±1.74、68.91±1.49、68.34±1.77。
- **补充表 II/III（Hdigit、Cifar）**：不在正文 14 页内；正文仅转述"补充表 II 中 HCLS_CGL 取得较好效果、所提模型结果可比；补充表 III 中 ASRC 效果更好、SONTDML 亦有良好表现"【未解决：数值见补充材料】。
- **表 II（不同 IMVC 方法的能力比较）**：笔记嵌入其截图但正文未逐项描述。

## 7. 可视化与消融
- 图 3/4 雷达图：MSRC-v6 上 SONTDML 多数指标包围面积更大；所有数据集多数指标占优且缺失率上升时优势明显。
- 图 5 YaleA 热力图（165 样本 15 簇）：SONTDML 的 15 个黄色方块比对比方法更完整；MIMB、PIMVC 大亮块缺乏清晰块对角结构。
- 图 6 收敛性：式 (36) 三个残差在七个数据集上均在第 80 次迭代内稳定。
- 图 7 消融：YaleA 上四个退化模型 SONTDML-d1～d4 对应 λ₁～λ₄ 四个正则项，完整模型在噪声处理、流形学习、拟合度与低秩特性方面均优于退化模型。
- 参数分析（MSRC-v1 缺失率 0.2）：λ₁=10⁻¹、λ₂=10⁻³ 时多数指标最优（Recall 例外为 λ₁=10²、λ₂=10⁻³）；λ₄=10 时取值较高、λ₄=10² 时最低；λ₃∈{10⁻³,10⁻²,10⁻¹} 时各指标最大；β=10 时各指标最大，β≥100 时明显下降。

## 8. 边界与未决
- 数值来源：表格数值单元格为矢量图形，正文文本层读不出，笔记数值经 OCR 双重核对（笔记来源段）；表 I–VII 截图 `note_images/table1..7.png` 为原 PDF 裁剪。
- 补充材料（附录 A/B 收敛证明、补充表 II/III、补充图 1–3）不在正文 14 页内，未在笔记中展开【未解决】。
- 首次提交/录用/出版日期与卷期页码未在抽取文本中确认【未解决】。
- 代码目录 `SONTDML-main/` 为用户克隆仓库，本次未改动。
