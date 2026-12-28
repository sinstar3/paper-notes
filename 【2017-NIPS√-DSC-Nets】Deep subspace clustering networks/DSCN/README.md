# 深度子空间聚类网络 (DSC-Net) — PyTorch Lightning 实现

Pan Ji*, Tong Zhang*, Hongdong Li, Mathieu Salzmann, Ian Reid. Deep Subspace Clustering Networks. in NIPS'17.

本项目是 DSC-Net 的 **PyTorch Lightning** 重新实现版本，支持多种数据集和完整的训练/评估流程。

## 功能特性

- ✅ **PyTorch Lightning 框架**：基于 Lightning 实现，支持 GPU/CPU 自动切换
- ✅ **多数据集支持**：COIL20、COIL100、ORL、Extended YaleB
- ✅ **完整训练流程**：预训练 → 微调 → 评估
- ✅ **断点续训**：支持从检查点恢复训练状态
- ✅ **定期保存检查点**：按轮数命名保存模型权重
- ✅ **重构质量评估**：可视化原始图像与重构图像对比
- ✅ **C 矩阵分析**：热力图绘制、谱聚类准确率计算
- ✅ **YAML 配置管理**：统一配置文件，命令行参数可覆盖
- ✅ **非对称图像支持**：动态插值处理（如 EYaleB 的 48×42）

## 目录结构

```
DSCN/
├── main.py                  # 主入口脚本
├── config.py                # ConfigManager 配置管理器
├── models_lightning.py      # PyTorch Lightning 模型定义
├── eval_recon.py            # 重构评估模块
├── eval_cmatrix.py          # C 矩阵评估模块
├── configs/
│   └── default.yaml         # 默认配置文件
├── Data/                    # 数据集目录
│   ├── COIL20.mat
│   ├── COIL100.mat
│   ├── ORL_32x32.mat
│   └── YaleBCrop025.mat
├── weight/                  # 模型权重目录
│   ├── pretrain-model-*/    # 预训练权重
│   └── finetune-model-*/    # 微调权重
├── logs/                    # 训练日志目录
└── README.md
```

## 环境依赖

- Python >= 3.8
- PyTorch >= 2.0
- PyTorch Lightning >= 2.0
- NumPy, SciPy, scikit-learn
- Matplotlib
- munkres
- PyYAML

```bash
pip install torch pytorch-lightning numpy scipy scikit-learn matplotlib munkres pyyaml
```

## 快速开始

### 1. 预训练

```bash
# COIL20 预训练
python main.py --dataset COIL20 --mode pretrain

# 使用自定义配置
python main.py --config configs/my_config.yaml
```

### 2. 微调

```bash
# COIL20 微调（加载预训练权重）
python main.py --dataset COIL20 --mode finetune

# 完整流程（预训练 + 微调）
python main.py --dataset COIL20 --mode full
```

### 3. 评估

```bash
# 评估预训练模型的重构质量
python main.py --dataset COIL20 --mode evaluate --evaluate_model pretrain

# 评估微调模型的重构质量 + C 矩阵分析
python main.py --dataset COIL20 --mode evaluate --evaluate_model finetune --evaluate_c

# 保存重构对比图
python main.py --dataset COIL20 --mode evaluate --evaluate_save_path recon.png
```

## 命令行参数

### 基础配置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--config` | `configs/default.yaml` | 配置文件路径 |
| `--seed` | `42` | 随机种子 |
| `--mode` | `finetune` | 执行模式：`pretrain` / `finetune` / `full` / `evaluate` |
| `--dataset` | `COIL20` | 数据集：`COIL20` / `COIL100` / `OR` / `EYaleB` |

### 评估参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--evaluate_model` | `finetune` | 评估的模型类型 |
| `--evaluate_samples` | `10` | 显示的样本数量 |
| `--evaluate_save_path` | `None` | 对比图保存路径 |
| `--evaluate_c` | `False` | 是否评估 C 矩阵 |

### 训练配置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--epoch_pretrain` | `-1` | 预训练最大轮数（-1=无限制） |
| `--epoch_finetune` | `-1` | 微调最大轮数（-1=无限制） |
| `--patience` | `200` | 早停耐心值 |
| `--save_interval_pretrain` | `100` | 预训练保存间隔 |
| `--save_interval_finetune` | `5` | 微调保存间隔 |
| `--lr_pretrain` | `0.001` | 预训练学习率 |
| `--lr_finetune` | `0.001` | 微调学习率 |
| `--reg1` | `1000.0` | 系数矩阵正则化权重 |
| `--reg2` | `1.0` | 自表达损失权重 |

## 数据集说明

| 数据集 | 类别数 | 每类样本 | 图像尺寸 | 总样本 |
|--------|--------|----------|----------|--------|
| COIL20 | 20 | 72 | 32×32 | 1440 |
| COIL100 | 100 | 72 | 32×32 | 7200 |
| ORL | 40 | 10 | 32×32 | 400 |
| EYaleB | 38 | ~64 | 48×42 | 2432 |

## 模型架构

### ConvAEPreTrain（预训练）
```
输入 → 编码器(多层Conv下采样) → 潜在特征 → 解码器(多层ConvTranspose上采样) → 重构输出
```

### ConvAE（微调）
```
输入 → 编码器 → 潜在特征 → 自表达层(C矩阵) → 重构特征 → 解码器 → 重构输出
```

### 损失函数
```
L = L_recon + λ1 * L_reg + λ2 * L_selfexp

其中：
  L_recon = 0.5 * ||x_r - x||²        # 重构损失
  L_reg   = ||C||²                     # 系数矩阵正则化
  L_selfexp = 0.5 * ||z_c - z||²      # 自表达损失
```

## 后处理流程

1. **系数矩阵阈值处理** (`thrC`)：保留每行重要系数
2. **对称化**：C = 0.5 * (C + C^T)
3. **截断SVD**：取前 d×K+1 个奇异值
4. **特征向量归一化**
5. **构建亲和矩阵**
6. **谱聚类**：使用预计算的亲和矩阵

## 配置文件

默认配置文件位于 `configs/default.yaml`，包含所有超参数设置：

```yaml
seed: 42
mode: finetune
dataset: COIL20
lr_pretrain: 0.001
lr_finetune: 0.001
reg1: 1000.0
reg2: 1.0
# ... 更多配置
```

## 注意事项

1. **PyTorch Lightning 速度**：相比原生 PyTorch，Lightning 因抽象层开销在小数据集上可能较慢，但带来了更好的可维护性和功能支持
2. **非对称图像**：EYaleB 数据集使用动态插值处理，确保输入输出尺寸一致
3. **权重文件**：检查点使用 epoch 编号命名（如 `model_epoch=050.pth`），便于追溯
4. **数据路径**：数据集需放置在 `Data/` 目录下

## C 的对角约束

对于 L-2 正则化版本（DSC-Net-L2），对角约束 `diag(C)=0` 不是必要的。如果需要实现，可在自表达层使用：
```python
z_c = torch.matmul(C - torch.diag(torch.diag(C)), z)
```

## 许可证

学术用途采用宽松的 BSD 许可证。商业用途请联系作者。

## 参考文献

Pan Ji, Tong Zhang, Hongdong Li, Mathieu Salzmann, Ian Reid. Deep Subspace Clustering Networks. NeurIPS, 2017.
