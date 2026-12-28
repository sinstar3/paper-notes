# 证据账本（Evidence Ledger）

论文：面向不完整多视图聚类的增强型张量低秩与稀疏表示恢复（AAAI 2023, 37(9): 11174–11182, DOI 10.1609/aaai.v37i9.26323）。
源 PDF 页码为论文正文印刷页（PDF 全 9 页，页码 1–9）。

## 公式与模型对象

| 源位置 | 对象 | 事实主张 | 用于笔记位置 |
| --- | --- | --- | --- |
| p.2 式(1) | 低秩表示基线 | 对每个视图直接最小化核范数 + 噪声，约束 $\tilde X_v=\tilde X_v\tilde Z_v+E_v$；视图缺失时 $\tilde Z_v$ 不完整 | 三、动机；四、模型 |
| p.3 式(2)(3) | 索引矩阵 $H_v$ 与完整图 $Z_v=H_v\tilde Z_vH_v^\top$ | $H_v\in\mathbb R^{n\times n_v}$ 指示缺失位置；零填充引入污染 | 四、模型 |
| p.3 式(4) | 张量恢复基础模型 | $\mathcal Z=\mathcal L+\mathcal S$；$\ell_{2,1}$ 重构误差、核范数、$\ell_1$ 稀疏 | 四、模型 |
| p.4 式(5)(6) | 广义非凸张量低秩 $\|\mathcal L\|_{\gamma,\circledast}$ | $\psi_\gamma(x)=1-\exp(-x/\gamma)$（拉普拉斯函数）；$\psi_\gamma(x)=x$ 退化为核范数 | 四、模型、求解步骤 |
| p.4 式(7)(8) | ETLSRR 目标与最终图 $Q$ | 增加行纤维稀疏 $\|\mathcal L\|_{F_1F}=\sum_{ik}\|\mathcal L(i,:,k)\|_2$；$Q=\frac1m\sum_v (|L_v|+|L_v|^\top)/2$ 后谱聚类 | 四、模型、输出 |
| p.4–5 式(9)–(20) | ADMM 求解 | 引入 $\mathcal B,\mathcal C$；交替更新 $\tilde Z_v,E_v,\mathcal L,\mathcal B,\mathcal C,\mathcal S$ 与乘子；式(16)广义加权奇异值阈值、式(18)行纤维软阈值 | 四、求解步骤 |
| p.5 式(21) | 收敛条件 | 四项无穷范数残差 ≤ $\epsilon$ | 四、停止准则 |
| p.5 算法1 | ETLSRR 算法 | 输入/初始化（$\rho=10^{-3},\delta=1.3,\rho_{\max}=10^6,\epsilon=10^{-5}$）/循环/输出 | 四、求解步骤 |
| p.6 复杂度段 | 计算复杂度 | $O(\tau(n^3+mn^2\log n+m^2n^2))$；Sylvester $O(n^3)$、FFT $O(mn^2\log n+m^2n^2)$、SVD $O(m^2n^2)$ | 四、复杂度；六、局限 |

## 表格与图片

| 源位置 | 对象 | 事实主张 | 使用方式 |
| --- | --- | --- | --- |
| p.6 表1 | 五个数据集 × 八方法 × 四缺失率 × ACC/NMI/ARI | ETLSRR（Ours）在全部 5 数据集、4 缺失率、3 指标上最佳；ORL $p=0.7$ ACC 95.19；Scene $p=0.7$ ACC 93.81（次优 IMVTSC-MVI 52.71）；UCI $p=0.7$ ACC 99.42；RGB-D $p=0.7$ ACC 58.18（次优 IMVC-CBG 44.81）；BBCSport $p=0.7$ ACC 97.90 | 原表裁图 `note_images/table1.png` 嵌入五、实验 |
| p.6 参数分析 | 图2（参数敏感性，ORL） | 对 $\lambda,\gamma$ 较敏感，$\mu,\theta$ 较不敏感；$\mu,\lambda\in[1,10],\theta\in[0.5,2],\gamma\in[5,50]$ 均良好 | 五、实验（文字） |
| p.7 消融 | 图3（消融，ORL） | ETLSRR 优于 ETLSRR-E（核范数替代）与 ETLSRR-S（去稀疏项）；三种非凸方法 ETLSRR/Lp/Lg 均优于 ETLSRR-E | 五、实验（文字） |
| p.7 可视化 | 图4（UCI 恢复图） | 各缺失率下恢复图呈清晰对角块结构，对角块数=真实簇数 | 五、实验（文字） |
| p.7 收敛性 | 图5（收敛，ORL $p=0.7$） | 误差 $ER_1..ER_4$ 收敛到 0，少数迭代内聚类稳定 | 五、实验（文字） |
| p.2 图1 | 框架图 | ETLSRR 流程：不完整图→堆叠张量→分解为 $\mathcal L+\mathcal S$→谱聚类 | 四、模型（引用说明，译 PDF 图1） |

## 数据集与设置（p.6）
- ORL：400 人脸 / 40 人，三视图 4096/3304/6750。
- BBCSport：544 文档 / 5 主题，二视图 3183/3203。
- RGB-D：1449 室内场景 + 句子，二视图 2048/300。
- UCI：2000 手写数字，二视图 240/76。
- Scene：4485 图像 / 15 自然场景类，三视图 1800/1180/1240。
- 缺失率 $p\in\{0.1,0.3,0.5,0.7\}$；随机保留 $1-p$ 样本的视图、其余丢弃部分视图；指标 ACC/NMI/ARI，越高越好；10 次平均。

## 待核/未解决
- 无。图像查看不可用，已用 PyMuPDF clip 文本 + ink 覆盖程序核验裁图完整性（见 review/审阅记录.md；notes 裁图另见 assets.json）。
