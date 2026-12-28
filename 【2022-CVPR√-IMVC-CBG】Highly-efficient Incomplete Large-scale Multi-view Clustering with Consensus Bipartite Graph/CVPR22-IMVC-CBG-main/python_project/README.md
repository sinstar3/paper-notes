# IMVC-CBG Python版本

## 简介

这是 CVPR 2022 论文 **Highly-efficient Incomplete Large-scale Multi-view Clustering with Consensus Bipartite Graph** 的 Python 实现。

原MATLAB项目地址: https://github.com/wangsiwei2010/CVPR22-IMVC-CBG

## 算法原理

IMVC-CBG (Incomplete Multi-View Clustering with Consensus Bipartite Graph) 是一种高效的不完整多视图聚类算法，通过引入锚点学习来处理大规模任务。

### 核心步骤

1. **数据预处理**: 处理缺失值并进行L2归一化
2. **交替优化**:
   - 优化投影矩阵 W_i
   - 优化锚点权重矩阵 A
   - 优化锚点-样本关联矩阵 Z（投影到单纯形）
   - 优化视角权重 alpha
3. **K-means聚类**: 在学习到的特征空间上进行聚类
4. **评估指标**: 计算ACC、NMI、Purity等8种指标

## 项目结构

```
python_project/
├── imvc_cbg/
│   ├── __init__.py          # 包初始化
│   ├── core.py              # 核心算法
│   ├── metrics.py           # 评估指标
│   └── utils.py             # 工具函数
├── datasets/                # 数据集目录
├── results/                 # 结果保存目录
├── run.py                   # 主运行脚本
├── requirements.txt         # 依赖列表
├── setup.py                 # 安装配置
└── README.md                # 说明文档
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 1. 运行默认实验

```bash
python run.py
```

### 2. 指定数据集

```bash
python run.py --dataset NGs
```

### 3. 指定多个数据集

```bash
python run.py --datasets NGs Caltech101-7 Caltech101-20
```

### 4. 指定数据集目录

```bash
python run.py --datadir /path/to/datasets
```

### 5. 在Python代码中使用

```python
from imvc_cbg.core import missingalgo_qp, findindex
from imvc_cbg.metrics import clustering_8_measure

# 数据预处理
X1, ind = findindex(data, index)

# 运行算法
F, V, A, W, Z, iter_num, obj, alpha, ts = missingalgo_qp(X1, gt, k, numanchor, ind)

# 计算评估指标
result = clustering_8_measure(gt, pred_labels)
```

## 数据集格式

数据集应为 `.mat` 文件，包含以下字段：
- `data`: 多视图数据，cell数组，每个元素为一个视图的特征矩阵
- `index`: 每个视图中存在数据的样本索引
- `truelabel`: 真实标签

## 评估指标

| 指标 | 说明 |
|------|------|
| ACC | 聚类准确率 |
| NMI | 归一化互信息 |
| Purity | 纯度 |
| F-score | F分数 |
| Precision | 精确率 |
| Recall | 召回率 |
| AR | 调整兰德指数 |
| Entropy | 熵 |

## 注意事项

1. 确保数据集文件位于 `datasets/` 目录下
2. 首次运行可能需要较长时间，建议使用较小的数据集进行测试
3. 结果将自动保存到 `results/` 目录

## 参考文献

```
@inproceedings{wang2022highly,
  title={Highly-efficient Incomplete Large-scale Multi-view Clustering with Consensus Bipartite Graph},
  author={Wang, Siwei and Liu, Zitao and Liu, Xinwang and Peng, Xi and Zhou, Joey Tianyi},
  booktitle={Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition},
  pages={13279--13288},
  year={2022}
}
```

## 联系作者

Siwei Wang: wangsiwei13@nudt.edu.cn