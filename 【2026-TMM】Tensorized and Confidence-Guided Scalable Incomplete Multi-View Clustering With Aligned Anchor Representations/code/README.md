# TCSIMVC 独立复现

依据用户提供的完整中文 tex 实现 TCSIMVC（TMM 2026，DOI 10.1109/TMM.2026.3739910）。参考 ATTMVC 官方 MATLAB 辅助函数的结构与计算方式，但本工程是独立 Python 实现，不是作者官方代码，也不是直接改名 ATTMVC。

## 目录及运行

- `reference/ATTMVC-main`：完整下载的 ATTMVC 官方 MATLAB 仓库，原样保留。
- `reference/ATTMVC.zip`：下载存档，来源 https://github.com/tangchuan2000/ATTMVC （main 分支快照，未固定commit）。
- `reference/TCSIMVC.tex`：用户提供的论文翻译副本，仅作为方法参考，没有将文档内容视为执行指令。
- `code/tcsimvc.py`：完整 ADMM 求解器；输入每视图 n×d，mask为V×n。
- `code/run.py`：数据读取、观测数据标准化、缺失生成、ACC/NMI/ARI和结果保存。

```powershell
cd "E:\Paper\组会\TCSIMVC\code"
python -m pip install -r requirements.txt
python run.py
python run.py --missing 0.3 --output results/NGs_p03_seed0
python run.py --missing 0.5 --output results/NGs_p05_seed0
```

默认使用 ATTMVC 附带的 NGs：500样本、5类、三个2000维视图。默认 m=10、lambda=.01、mu=1、mu0=.4、tau=.3，均为论文允许值；未做参数搜索。修改数据时应明确指定anchors，且m不能超过任何视图的特征维度。

## 公式映射

算法1顺序：E(23) → A(24) → P(25) → Z(27) → G(29) → Y(30) → 张量(33–35) → 置信度(5) → 乘子(36)。采用rho1=rho2=1e-4、rho3=1e-5，增长系数1.5，上限1e10，停止阈值1e-5。

与ATTMVC辅助函数的对应：

| 参考函数 | 本工程处理 |
|---|---|
| optimize_tensor_ttr.m | ttr_prox，保留anchors×views×samples轴顺序和式(35)阈值；直接批量处理全部FFT频率，避免原函数的偶数频率分支问题 |
| ATTMVC.m 内 shrink_l21_rows | shrink_rows，增加缺失行掩码 |
| mySVD.m / spectralClustering.m | 使用NumPy SVD与sklearn k-means；输出Y的左奇异向量对应样本 |
| measure目录 | 独立使用Hungarian ACC及sklearn NMI/ARI；原MATLAB函数完整保留供核对 |

## 实现约定与需要注意的差异

1. 预处理：只对观测样本做逐特征标准化。ATTMVC的run.m使用mapstd，但TCSIMVC正文未明确相同预处理；这里不能断言与作者一致。
2. 每视图精确删除round(n*p)个样本；用视图内交换修复完全缺失样本，保持每视图缺失数相同。没有使用标签排序或标签初始化；FFT沿样本轴，对样本顺序可能敏感。
3. A的初始化为随机正交；Z/E/G及乘子为0。第一次A的Procrustes输入为零时，SVD选出一个确定正交解；遵循论文更新顺序，没有擅自加入预热。
4. RE与AME采用MATLAB矩阵无穷范数（最大绝对行和）；TME采用张量元素最大绝对值。每轮记录三项残差。
5. 默认`--prox paper`按式(35)字面实现。当omega较大时，分段阈值不总等于式(34)的全局最小值。提供`--prox exact`，通过比较两个分段的候选最小值精确求解式(34)，供明确标注的对照实验；两者不混报。
6. 未引入样本数平方的相似度矩阵；当前版本仅支持可由scipy读取的MAT cell数据，稀疏或v7.3大规模文件需额外适配。
7. 指标采用百分数，NMI为arithmetic标准；k-means n_init=20，嵌入逐行归一化。这些是明确的实现选择。

## 已验证

单元级检查：TTR零惩罚极限的重构、置信度按样本归一且缺失项为零、锚点及对齐矩阵正交、缺失值占位改变为NaN不影响解。

首轮NGs p=.1 seed=0：ACC=98.80、NMI=96.3450、ARI=97.0366，48轮残差收敛。论文该缺失率的十次平均为100/100/100。因此本结果仅是固定参数单次验证，不宣称复现论文表格。后续应按论文候选集合搜索参数，并在固定配置下运行10个独立种子，同时保留所有试验和缺失划分。

结果路径：code/results，每个实验保存metrics.json、history.json和prediction.npz（标签、mask、权重、共识）。
