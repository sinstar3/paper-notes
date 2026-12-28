import os
from collections import OrderedDict
from typing import Iterable, List, Optional

import numpy as np
import pytorch_lightning as pl
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from scipy.optimize import linear_sum_assignment
from sklearn.cluster import KMeans
from sklearn.metrics import normalized_mutual_info_score, adjusted_rand_score

from torch.utils.data import ConcatDataset, DataLoader, Dataset
from torchvision import transforms
from torchvision.datasets import MNIST
from pytorch_lightning.callbacks import EarlyStopping
from pytorch_lightning.loggers import CSVLogger
from utils import SoftClusterAssignment


class FeatureDataset(Dataset):
    """特征数据集，用于逐层预训练时存储编码器提取的特征"""
    
    def __init__(self, features, labels):
        self.features = features
        self.labels = labels
    
    def __len__(self):
        return len(self.features)
    
    def __getitem__(self, idx):
        return self.features[idx], self.labels[idx]


class IndexedDataset(Dataset):
    """带全局索引的数据集包装类，用于DEC训练时获取样本的全局索引
    
    当DataLoader启用shuffle时，需要通过全局索引来匹配预计算的目标分布P。
    """
    
    def __init__(self, dataset):
        self.dataset = dataset
    
    def __len__(self):
        return len(self.dataset)
    
    def __getitem__(self, idx):
        data, label = self.dataset[idx]
        return idx, data, label


            
def cluster_acc(y_true, y_pred):
    """计算聚类准确率，代码来自原始仓库。
    
    算法原理：
    1. 构建混淆矩阵 w，其中 w[i,j] 表示预测为类别 i、真实为类别 j 的样本数
    2. 使用匈牙利算法（linear_sum_assignment）找到最优的类别匹配
    3. 计算匹配后的正确样本数占总样本数的比例
    
    参数:
        y_true: 真实标签，形状为(n_samples,)的numpy数组
        y_pred: 预测标签，形状为(n_samples,)的numpy数组
        
    返回:
        准确率，范围在[0,1]之间
    """
    y_true = y_true.astype(np.int64)
    assert y_pred.size == y_true.size
    
    # 构建混淆矩阵，行数和列数为最大类别索引+1
    D = max(y_pred.max(), y_true.max()) + 1
    w = np.zeros((D, D), dtype=np.int64)
    
    # 统计每个预测类别与真实类别的对应关系
    for i in range(y_pred.size):
        w[y_pred[i], y_true[i]] += 1

    # 使用匈牙利算法找到最优匹配（最小化 w.max() - w，即最大化匹配值）
    ind = linear_sum_assignment(w.max() - w)

    # 计算匹配后的准确率
    accuracy = 0
    for i, j in zip(ind[0], ind[1]):
        accuracy += w[i, j]
    accuracy = accuracy * 1.0 / y_pred.size
    return accuracy

class AutoEncoder(pl.LightningModule):
    """单个自编码器，用于逐层预训练
    
    结构：输入 → 隐藏层 → 重建输入
    
    参数:
        input_dim: 输入维度
        hidden_dim: 隐藏层维度
        activation: 激活函数类
        dropout: Dropout率
        batch_size: 批量大小
        lr: 学习率
        lr_decay: 学习率衰减系数
        lr_decay_step: 学习率衰减频率
        drop_last: 是否丢弃最后一个不完整的batch
        custom_dset: 自定义数据集（用于逐层预训练时传入特征数据集）
    """
    
    def __init__(
        self,
        input_dim: int,
        hidden_dim: int,
        activation: Optional[nn.Module] = nn.ReLU(),
        dropout: Optional[float] = 0.2,
        batch_size: int = 256,
        lr: float = 0.1,
        lr_decay: float = 0.1,
        lr_decay_step: int = 20000,
        drop_last: bool = False,
        opt: str = 'SGD',
        custom_dset: Optional[torch.utils.data.Dataset] = None,
    ):
        super(AutoEncoder, self).__init__()
        
        self.criterion = nn.MSELoss()
        self.opt = opt
        # 编码器：输入 → 隐藏层
        encoder_layers = []
        encoder_layers.append(nn.Linear(input_dim, hidden_dim))
        if activation is not None:
            encoder_layers.append(activation)
        if dropout is not None:
            encoder_layers.append(nn.Dropout(dropout))
        self.encoder = nn.Sequential(*encoder_layers)
        
        # 解码器：隐藏层 → 重建输入
        self.decoder = nn.Sequential(
            nn.Linear(hidden_dim, input_dim),
        )
        if input_dim == 784:
            self.decoder.append(nn.Sigmoid())
        # 初始化参数
        self.encoder.apply(self._init_weight)
        self.decoder.apply(self._init_weight)
        
        self.save_hyperparameters(ignore=['activation', 'custom_dset','opt'])
        
        # 使用自定义数据集（如果提供）
        self.custom_dset = custom_dset
        
        print(f"AutoEncoder 初始化: input_dim={input_dim}, hidden_dim={hidden_dim}")
        print(f"  编码器第一层: Linear({input_dim}, {hidden_dim})")
        print(f"  解码器第一层: Linear({hidden_dim}, {input_dim})")
    
    def forward(self, x):
        encoded = self.encoder(x)
        return self.decoder(encoded)
    
    def _init_weight(self, layer):
        if isinstance(layer, nn.Linear):
            nn.init.kaiming_uniform_(layer.weight, mode="fan_in", nonlinearity='relu')
            nn.init.constant_(layer.bias, 0)
    
    def prepare_data(self) -> None:
        """准备数据：如果提供了自定义数据集则使用它，否则加载MNIST
        
        数据预处理与Keras原始实现一致：
        - ToTensor: 将PIL图像转换为张量，像素值归一化到[0,1]
        这与Keras的 np.divide(x, 255.) 等价
        """
        if self.custom_dset is not None:
            # 使用自定义数据集（用于逐层预训练时传入特征数据集）
            self.dset = self.custom_dset
        else:
            # 加载MNIST数据集
            transform = transforms.Compose([transforms.ToTensor()])
            train_dset = MNIST(os.getcwd(), train=True, transform=transform, download=True)
            test_dset = MNIST(os.getcwd(), train=False, transform=transform, download=True)
            self.dset = ConcatDataset([train_dset, test_dset])
    
    def train_dataloader(self) -> DataLoader:
        return DataLoader(
            self.dset,
            batch_size=self.hparams.batch_size,
            shuffle=True,
            drop_last=self.hparams.drop_last,
            num_workers=4,
            pin_memory=True,
            persistent_workers=True,
        )
    
    def configure_optimizers(self):
        """配置优化器"""
        if self.opt == 'SGD':
            optimizer = optim.SGD(self.parameters(), lr=self.hparams.lr, momentum=0.9)
        elif self.opt == 'Adam':
            if self.hparams.lr > 0.001:
                self.hparams.lr = 0.001
            optimizer = optim.Adam(self.parameters(), lr=self.hparams.lr, weight_decay=1e-5)            
        # 当损失在 5 个 epoch 内没有改善时，学习率减半
        scheduler = optim.lr_scheduler.ReduceLROnPlateau(
            optimizer, 
            mode='min',          # 监控指标越小越好
            factor=0.5,          # 每次减小 50%（0.5）
            patience=10,          # 10 个 epoch 不改善则触发
            min_lr=1e-5,         # 最小学习率
        )
        
        # Lightning 要求返回字典，指定监控指标
        return {
            "optimizer": optimizer,
            "lr_scheduler": {
                "scheduler": scheduler,
                "monitor": "train_loss",   # 监控训练损失
            }
        }
    
    def training_step(self, batch, batch_idx) -> dict:
        data, _ = batch
        flatten = data.reshape(data.size(0), -1)
        reconstruction = self(flatten)
        loss = self.criterion(reconstruction, flatten)
        self.log("train_loss", loss)
        Vlr = self.optimizers().param_groups[0]['lr']
        self.log("lr", Vlr, on_step=True, on_epoch=False)
        return {"loss": loss}
    
    def on_train_epoch_end(self) -> None:
        pass

class SAE(pl.LightningModule):
    """堆叠自编码器(Stacked AutoEncoder)，支持逐层预训练和端到端微调
    
    模型结构：
    编码器：输入 → 隐藏层1 → 隐藏层2 → ... → 编码层(低维特征)
    解码器：编码层 → 隐藏层2 → 隐藏层1 → ... → 输出(重建输入)

    逐层预训练流程：
    1. 训练AE1: 输入(784) → 隐藏层1(500) → 重建(784)
    2. 训练AE2: 隐藏层1输出(500) → 隐藏层2(500) → 重建(500)
    3. 训练AE3: 隐藏层2输出(500) → 隐藏层3(2000) → 重建(500)
    4. 训练AE4: 隐藏层3输出(2000) → 编码层(10) → 重建(2000)
    5. 将所有层堆叠起来形成完整的SAE
    6. 端到端微调整个网络
    
    参数:
        dimensions: 网络维度列表，格式为[输入维度, 隐藏层维度1, ..., 隐藏层维度N]
        activation: 编码器和解码器中使用的非线性激活函数
        final_activation: 最后一层的非线性激活函数
        dropout: 每层的Dropout率

        batch_size: 小批量大小
        lr: 学习率
        lr_decay: 学习率衰减系数
        lr_decay_step: 学习率衰减频率（迭代次数）
        weight_decay: 权重衰减系数
    """

    def __init__(
        self,
        dimensions: Iterable[int],
        activation: Optional[nn.Module] = nn.ReLU(),
        final_activation: Optional[nn.Module] = nn.Sigmoid(),
        dropout: Optional[float] = 0.0,
        batch_size: int = 256,
        lr: float = 0.1,
        lr_decay: float = 0.1,
        lr_decay_step: int = 20000,
        drop_last: bool = False,
        opt: str = 'SGD',
        weight_decay: float = 0.0,
    ):
        super(SAE, self).__init__()
        
        # 定义损失函数：均方误差(MSE)
        self.criterion = nn.MSELoss()
        self.opt = opt
        # 构建编码器层：从输入到隐藏层，最后一层不加激活函数和Dropout
        # dimensions[:-1] 表示从输入维度到倒数第二层
        encoder_layers = self._add_linear_layer_stack(
            dimensions[:-1], activation, dropout
        )
        # 添加最后一层：从倒数第二层到编码层，无激活函数和Dropout
        encoder_layers.extend(
            self._add_linear_layer_stack(
                [dimensions[-2], dimensions[-1]], None, dropout=None
            )
        )
        self.encoder = nn.Sequential(*encoder_layers)

        # 构建解码器层：维度顺序与编码器相反
        # list(reversed(dimensions[1:])) 反转除输入外的所有维度
        decoder_layers = self._add_linear_layer_stack(
            list(reversed(dimensions[1:])), activation, dropout=None
        )
        # 添加最后一层：从第一层隐藏层到输出层，无激活函数和Dropout
        decoder_layers.extend(
            self._add_linear_layer_stack(
                [dimensions[1], dimensions[0]], final_activation, dropout=None
            )
        )
        self.decoder = nn.Sequential(*decoder_layers)

        # 初始化网络参数：权重使用正态分布，偏置初始化为0
        self.encoder.apply(self._init_weight)
        self.decoder.apply(self._init_weight)

        # 保存超参数，忽略 nn.Module 类型的激活函数（避免序列化问题）
        self.save_hyperparameters(ignore=['activation', 'final_activation','opt'])

    def forward(self, batch: torch.Tensor) -> torch.Tensor:
        """前向传播：编码再解码，返回重建结果"""
        encoded = self.encoder(batch)  # 编码得到低维特征
        return self.decoder(encoded)   # 解码重建原始输入

    def prepare_data(self) -> None:
        """准备数据：加载MNIST数据集并进行预处理
        
        数据预处理与Keras原始实现一致：
        - ToTensor: 将PIL图像转换为张量，像素值归一化到[0,1]
        这与Keras的 np.divide(x, 255.) 等价
        
        在无监督聚类中，无法通过验证集进行交叉验证调参，因此合并训练集和测试集。
        """
        transform = transforms.Compose([transforms.ToTensor()])
        # 加载训练集和测试集
        train_dset = MNIST(os.getcwd(), train=True, transform=transform, download=True)
        test_dset = MNIST(os.getcwd(), train=False, transform=transform, download=True)

        # 合并训练集和测试集（无监督学习不需要验证集）
        self.dset = ConcatDataset([train_dset, test_dset])

    def _add_linear_layer_stack(
        self,
        dims: Iterable[int],
        activation: Optional[nn.Module],
        dropout: Optional[float],
    ) -> List[nn.Module]:
        """构建线性层堆叠，每个单元包含线性层、可选的激活函数和Dropout
        
        参数:
            dims: 维度列表，如[784, 500, 500]
            activation: 激活函数，如ReLU()
            dropout: Dropout率，如果为None则不添加Dropout层
            
        返回:
            线性层堆叠列表，每个元素是一个包含线性层、激活函数和Dropout的Sequential模块
        """
        def single_unit(in_dim: int, out_dim: int) -> List[nn.Module]:
            """构建单个线性层单元"""
            unit = [nn.Linear(in_dim, out_dim)]  # 线性层
            if activation is not None:
                unit.append(activation)           # 添加激活函数
            if dropout is not None:
                unit.append(nn.Dropout(dropout))     # 添加Dropout层
            return nn.Sequential(*unit)

        # 遍历维度列表，构建相邻维度之间的线性层单元
        return [single_unit(dims[idx], dims[idx + 1]) for idx in range(len(dims) - 1)]

    def _init_weight(self, layer):
        """初始化权重
        
        均匀分布范围: [-sqrt(1./fan_in), sqrt(1./fan_in)]
        """
        if isinstance(layer, nn.Linear):
            nn.init.kaiming_uniform_(layer.weight, mode="fan_in", nonlinearity='relu')
            nn.init.constant_(layer.bias, 0)
            
    def train_dataloader(self) -> DataLoader:
        """创建训练数据加载器
        
        参数设置说明：
            - batch_size: 批量大小，默认256
            - shuffle: 打乱数据顺序，增加训练随机性
            - drop_last: 丢弃最后一个不完整的batch
            - num_workers: 数据加载线程数，设置为4以加速数据加载
            - pin_memory: 锁定内存，加速数据传输到GPU
            - persistent_workers: 保持worker线程存活，减少每个epoch的初始化开销
        """
        return DataLoader(
            self.dset,
            batch_size=self.hparams.batch_size,
            shuffle=True,
            drop_last=self.hparams.drop_last,    
            num_workers=4,
            pin_memory=True,
            persistent_workers=True,
        )

    def configure_optimizers(self):
        """配置优化器"""
        if self.opt == 'SGD':
            optimizer = optim.SGD(self.parameters(), lr=self.hparams.lr, momentum=0.9)
        elif self.opt == 'Adam':
            if self.hparams.lr > 0.001:
                self.hparams.lr = 0.001
            optimizer = optim.Adam(self.parameters(), lr=self.hparams.lr, weight_decay=1e-5)           
        # 当损失在 5 个 epoch 内没有改善时，学习率减半
        scheduler = optim.lr_scheduler.ReduceLROnPlateau(
            optimizer, 
            mode='min',          # 监控指标越小越好
            factor=0.5,          # 每次减小 50%（0.5）
            patience=10,          # 10 个 epoch 不改善则触发
            min_lr=1e-5,         # 最小学习率
        )
        
        # Lightning 要求返回字典，指定监控指标
        return {
            "optimizer": optimizer,
            "lr_scheduler": {
                "scheduler": scheduler,
                "monitor": "train_loss",   # 监控训练损失
            }
        }

    def training_step(self, batch, batch_idx) -> dict:
        """训练步骤：前向传播计算重建损失
        
        流程：
        1. 从batch中提取数据（忽略标签）
        2. 将图像展平为一维向量
        3. 前向传播得到重建结果
        4. 计算MSE损失
        5. 记录损失到日志
        """
        data, _ = batch                    # 提取数据，忽略标签
        flatten = data.reshape(data.size(0), -1)  # 动态获取当前 batch 的实际数量，展平为一维向量
        reconstruction = self(flatten)     # 前向传播得到重建结果
        loss = self.criterion(reconstruction, flatten)  # 计算重建损失
        
        self.log("train_loss", loss)       # 记录损失
        Vlr = self.optimizers().param_groups[0]['lr']
        self.log("lr", Vlr, on_step=True, on_epoch=False)
        return {"loss": loss}

    def on_train_epoch_end(self) -> None:
        """训练轮次结束：计算平均训练损失
        
        在PyTorch Lightning 2.x中，训练损失会自动聚合，此方法保持为空即可。
        """
        pass
    
    def set_dropout(self, rate: float):
        """修改模型中所有 Dropout 层的丢弃概率"""
        for module in self.modules():
            if isinstance(module, nn.Dropout):
                module.p = rate
                
    def save(self, path: str) -> None:
        """保存SAE模型权重到指定路径
        
        参数:
            path: 保存路径，可以是.ckpt文件或目录
        """
        os.makedirs(os.path.dirname(path), exist_ok=True)
        torch.save({
            'state_dict': self.state_dict(),
            'hparams': self.hparams,
        }, path)
        print(f"SAE模型已保存到: {path}")

    def visualize_reconstruction(self, num_samples=16, device=None):
        """
        可视化自编码器的重建效果
        Args:
            num_samples: 显示样本数（建议 8~16）
            device: 若为 None，自动推断
        """
        # 确保数据集已加载
        if not hasattr(self, 'dset') or self.dset is None:
            self.prepare_data()  # 这会加载 MNIST 并创建 self.dset
        
        if device is None:
            device = next(self.parameters()).device
        
        loader = DataLoader(self.dset, batch_size=num_samples, shuffle=True)
        data, _ = next(iter(loader))
        data = data.to(device).view(num_samples, -1)
        
        # 保存当前模式，并切换到 eval
        was_training = self.training
        self.eval()
        with torch.no_grad():
            recon = self(data)

        if was_training:
            self.train()
            
        # 绘图（需 matplotlib）
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(2, num_samples, figsize=(num_samples * 1.5, 3))
        for i in range(num_samples):
            # 原图（第一行）
            axes[0, i].imshow(data[i].cpu().numpy().reshape(28, 28), cmap='gray')
            axes[0, i].axis('off')
            # 重建（第二行）
            axes[1, i].imshow(recon[i].cpu().numpy().reshape(28, 28), cmap='gray')
            axes[1, i].axis('off')
        plt.tight_layout()
        plt.show()
        
    @classmethod
    def load_from_checkpoint(cls, path: str, **kwargs) -> 'SAE':
        """从保存的权重文件加载SAE模型
        
        参数:
            path: 权重文件路径（.ckpt文件）
            **kwargs: 额外的初始化参数，会覆盖保存的hparams
            
        返回:
            SAE实例，权重已加载
        """
        checkpoint = torch.load(path, map_location='cpu')
        hparams = checkpoint['hparams'].copy()
        strict = kwargs.pop('strict', True)
        hparams.update(kwargs)
        
        model = cls(**hparams)
        state_dict = checkpoint['state_dict']
        
        # ----- 键名重映射：扁平 → 嵌套 -----
        new_state_dict = {}
        for key, value in state_dict.items():
            # 处理编码器键
            if key.startswith('encoder.'):
                parts = key.split('.')
                if len(parts) == 2:  # 扁平键如 'encoder.0.weight'
                    idx = int(parts[1])
                    # 扁平结构中 Linear 层位于索引 0, 3, 6, 9
                    if idx in [0, 3, 6, 9]:
                        new_idx = idx // 3  # 映射到嵌套索引 0,1,2,3
                        name = parts[0]  # 'weight' 或 'bias'
                        new_key = f'encoder.{new_idx}.0.{name}'
                        new_state_dict[new_key] = value
                    else:
                        # 忽略 ReLU / Dropout 层（无参数）
                        continue
                else:
                    # 已经是嵌套键，直接保留（理论上不会出现）
                    new_state_dict[key] = value
            # 处理解码器键（结构相同）
            elif key.startswith('decoder.'):
                parts = key.split('.')
                if len(parts) == 2:
                    idx = int(parts[1])
                    if idx in [0, 3, 6, 9]:
                        new_idx = idx // 3
                        name = parts[0]
                        new_key = f'decoder.{new_idx}.0.{name}'
                        new_state_dict[new_key] = value
                    else:
                        continue
                else:
                    new_state_dict[key] = value
            else:
                # 其他键（如 hparams 不会出现在 state_dict 中）
                new_state_dict[key] = value
        
        # 使用重映射后的 state_dict 加载
        missing, unexpected = model.load_state_dict(new_state_dict, strict=strict)
        if missing:
            print(f"Missing keys: {missing}")
        if unexpected:
            print(f"Unexpected keys: {unexpected}")
        
        print(f"SAE模型已从: {path} 加载")
        return model

    @classmethod
    def build_from_layerwise_pretraining(
        cls,
        dimensions: List[int],
        activation: nn.Module = nn.ReLU(),
        final_activation: nn.Module = nn.Sigmoid(),
        dropout: float = 0.2,
        batch_size: int = 256,
        lr: float = 0.1,
        lr_decay: float = 0.1,
        lr_decay_step: int = 20000,
        opt: str = 'SGD',
        drop_last: bool = False,
        epoch_pretrain: int = 300,
        patience: int = 20,
        trainer_kwargs: dict = None,
    ):
        """通过逐层预训练构建堆叠自编码器
        
        逐层预训练流程：
        1. 训练AE1: 输入(784) → 隐藏层1(500) → 重建(784)
        2. 训练AE2: AE1编码器输出(500) → 隐藏层2(500) → 重建(500)
        3. 训练AE3: AE1+AE2编码器输出(500) → 隐藏层3(2000) → 重建(500)
        4. 训练AE4: AE1+AE2+AE3编码器输出(2000) → 编码层(10) → 重建(2000)
        5. 将所有层堆叠起来形成完整的SAE
        
        参数:
            dimensions: 网络维度列表，如[784, 500, 500, 2000, 10]
            activation: 激活函数
            dropout: Dropout率
            batch_size: 批量大小
            lr: 学习率
            lr_decay: 学习率衰减系数
            lr_decay_step: 学习率衰减频率
            drop_last: 是否丢弃最后一个不完整的batch
            trainer_kwargs: Trainer额外参数
            
        返回:
            SAE: 经过逐层预训练的堆叠自编码器
        """
        if trainer_kwargs is None:
            trainer_kwargs = {}
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

        import warnings
        warnings.filterwarnings("ignore")
        
        encoder_layers = []
        decoder_layers = []
        
        # 加载原始数据
        transform = transforms.Compose([transforms.ToTensor()])
        train_dset = MNIST(os.getcwd(), train=True, transform=transform, download=True)
        test_dset = MNIST(os.getcwd(), train=False, transform=transform, download=True)
        full_dset = ConcatDataset([train_dset, test_dset])
        
        # 当前特征提取器（逐层累加）
        current_encoder = None
        
        # 逐层预训练
        for i in range(len(dimensions) - 1):
            input_dim = dimensions[i]
            hidden_dim = dimensions[i + 1]
            
            print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            print(f"#     逐层预训练第{i+1}层: {input_dim} → {hidden_dim}     #")
            print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            
            # 创建数据加载器
            dloader = DataLoader(
                full_dset,
                batch_size=batch_size,
                shuffle=True,
                drop_last=drop_last,
                num_workers=4,
                pin_memory=True,
                persistent_workers=True,
            )
            
            # 如果不是第一层，使用前一层编码器提取特征
            if current_encoder is not None:
                print(f"  使用前{i}层编码器提取特征...")
                current_encoder.eval()
                current_encoder = current_encoder.to(device)
                
                # 提取所有样本的特征
                features = []
                labels = []
                with torch.no_grad():
                    for batch in dloader:
                        data, target =batch
                        data = data.to(device)
                        flatten = data.reshape(data.size(0), -1)
                        feat = current_encoder(flatten)
                        features.append(feat.cpu())
                        labels.append(target)
                
                features = torch.cat(features)
                labels = torch.cat(labels)
                
                lr = 0.1
                # 创建特征数据集（使用顶层定义的FeatureDataset类）
                feat_dset = FeatureDataset(features, labels)
                print(f"  特征提取完成，共 {len(feat_dset)} 个样本")
            else:
                # 第一层使用原始数据
                feat_dset = full_dset
            
            # 创建单个自编码器（传入自定义数据集）
            ae = AutoEncoder(
                input_dim=input_dim,
                hidden_dim=hidden_dim,
                activation=activation,
                dropout=dropout,
                batch_size=batch_size,
                lr=lr,
                lr_decay=lr_decay,
                lr_decay_step=lr_decay_step,
                opt = opt,
                drop_last=drop_last,
                custom_dset=feat_dset,
            )
            
            # 训练自编码器
            trainer = pl.Trainer(
                max_epochs=epoch_pretrain,
                callbacks=[EarlyStopping(monitor="train_loss", mode="min",patience=patience)],
                deterministic=True,
                logger=CSVLogger("logs", name=f"layerwise_ae{i+1}"),
                enable_checkpointing=False,
                **trainer_kwargs,
            )
            trainer.fit(ae)
            
            # 提取编码器层（只取Linear层）
            encoder_layer = nn.Linear(input_dim, hidden_dim)
            encoder_layer.load_state_dict(list(ae.encoder.children())[0].state_dict())
            
            # 添加到编码器列表
            encoder_layers.append(encoder_layer)
            
            # 如果有激活函数，也添加（除了最后一层）
            if i < len(dimensions) - 2:
                encoder_layers.append(type(activation)())
                if dropout is not None:
                    encoder_layers.append(nn.Dropout(dropout))
            
                
            # 提取解码器层
            decoder_layer = nn.Linear(hidden_dim, input_dim)
            decoder_layer.load_state_dict(list(ae.decoder.children())[0].state_dict())
            
            # 添加到解码器列表
            decoder_layers.append(decoder_layer)
            
            # 更新当前编码器
            current_encoder = nn.Sequential(*encoder_layers)
        
        # 构建完整的解码器（反转顺序并添加激活函数）
        full_decoder_layers = []
        # 从 decoder_layers 的最后一个开始取，即逆序
        for j, dim in enumerate(reversed(dimensions[1:])):
            layer = decoder_layers[len(decoder_layers) - 1 - j]   # 从后向前取
            full_decoder_layers.append(layer)
            if j < len(dimensions) - 2:
                full_decoder_layers.append(activation)
                if dropout is not None:
                    full_decoder_layers.append(nn.Dropout(dropout))
        full_decoder_layers.append(final_activation)
        # 构建完整的编码、编码器
        encoder = nn.Sequential(*encoder_layers)
        decoder = nn.Sequential(*full_decoder_layers)
        
        lr=1.0
        # 创建完整的SAE模型
        sae = cls(
            dimensions=dimensions,
            activation=activation,
            dropout=dropout,
            batch_size=batch_size,
            lr=lr,
            lr_decay=lr_decay,
            lr_decay_step=lr_decay_step,
            drop_last=drop_last,
        )
        for name, param in sae.named_parameters():
            if torch.isnan(param).any():
                print(f"参数 {name} 包含 NaN，请重新预训练！")
                raise RuntimeError("预训练权重已损坏")
        # ----- 关键：将扁平权重映射到嵌套结构并加载 -----
        flat_state_dict = {}
        flat_state_dict.update(encoder.state_dict())   # 键如 '0.weight', '3.weight'...
        flat_state_dict.update(decoder.state_dict())   # 键如 '0.weight', '3.weight'...

        # 映射为嵌套键
        mapped_state_dict = {}
        for key, value in flat_state_dict.items():
            # 处理 encoder 或 decoder
            parts = key.split('.')
            if len(parts) == 2 and parts[1].isdigit():
                idx = int(parts[1])
                # 扁平结构中 Linear 层位于索引 0, 3, 6, 9 ...
                if idx % 3 == 0:
                    new_idx = idx // 3
                    new_key = f"{parts[0]}.{new_idx}.0.weight" if 'weight' in key else f"{parts[0]}.{new_idx}.0.bias"
                    mapped_state_dict[new_key] = value
                # 其他层（ReLU、Dropout）无参数，跳过
            else:
                # 如果有其他键（如 bn 等），直接保留
                mapped_state_dict[key] = value

        # 加载到 sae（strict=True 确保所有参数都被加载）
        sae.load_state_dict(mapped_state_dict, strict=True)
        
        print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"#     逐层预训练完成，开始端到端微调     #")
        print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        
        return sae

class DEC(pl.LightningModule):
    """深度嵌入聚类(Deep Embedded Clustering)

    DEC 是一种无监督聚类方法，它利用深度学习学习数据的低维嵌入表示，同时优化聚类目标。
    
    核心思想：
    1. 使用预训练好的自编码器编码器作为特征提取器
    2. 使用 K-Means 初始化聚类中心
    3. 通过迭代优化 KL 散度损失，同时更新网络参数和聚类中心
    
    损失函数：KL(q || p)，其中
    - q: 基于 t 分布计算的软聚类分配（学生t分布作为核函数）
    - p: 目标分布，通过抬高 q 的高置信度分配得到
    
    参数:
        encoder: 经过微调的堆叠自编码器编码器
        num_cluster: 聚类数量
        hidden_dim: 编码器最后一层输出向量的维度
        alpha: t分布的自由度参数，控制分布的尖锐程度
        batch_size: 批量大小
        lr_dec: DEC训练的学习率
        tol: 停止训练的阈值（本实现中未使用）
        drop_last: 是否丢弃最后一个不完整的batch
    """

    def __init__(
        self,
        encoder: nn.Module,
        num_cluster: int = 10,
        hidden_dim: int = 10,
        alpha: float = 1.0,
        batch_size: int = 256,
        lr_dec: float = 0.01,
        tol: float = 1e-3,
        drop_last: bool = False,
        update_interval: int = 140,
        maxiter: int = 20000,
    ):
        super(DEC, self).__init__()
        
        # 保存超参数，忽略 encoder（避免序列化 nn.Module 导致的问题）
        self.save_hyperparameters(ignore=['encoder'])
        
        # 使用预训练好的编码器作为特征提取器
        self.encoder = encoder
        
        # 软聚类分配层：基于 t 分布计算样本到各聚类中心的相似度
        self.assignment = SoftClusterAssignment(num_cluster, hidden_dim, alpha)
        
        # K-Means 用于初始化聚类中心，n_init=20 表示运行20次取最优结果
        self.kmeans = KMeans(self.hparams.num_cluster, n_init=20)
        
        # 标记是否需要初始化聚类中心（首次训练时为True）
        self.init = True
        
        # 用于收敛判断：保存上一次epoch的预测标签
        self.y_pred_last = None
        
        # 全局目标分布 P，基于全量数据计算，每隔 update_interval 次迭代更新一次
        self.global_p = None
        
        # 全局软分配 Q，用于计算目标分布和收敛判断
        self.global_q = None

    def forward(self, batch):
        """前向传播：编码输入并计算软聚类分配
        
        流程：
        1. 使用编码器将输入转换为低维特征向量
        2. 使用软聚类分配层计算样本到各聚类中心的相似度（基于t分布）
        
        返回:
            q: 软分配矩阵，形状为(batch_size, num_cluster)，每行表示一个样本的聚类概率分布
        """
        encoded = self.encoder(batch)           # 编码得到低维特征
        return self.assignment(encoded)         # 计算软聚类分配

    def prepare_data(self) -> None:
        """准备数据：加载MNIST数据集并进行预处理
        
        数据预处理与Keras原始实现一致：
        - ToTensor: 将PIL图像转换为张量，像素值归一化到[0,1]
        这与Keras的 np.divide(x, 255.) 等价
        
        在无监督聚类中，无法通过验证集进行交叉验证调参，因此合并训练集和测试集。
        """
        transform = transforms.Compose([transforms.ToTensor()])

        # 在无监督聚类中，无法通过验证集进行交叉验证调参，因此合并训练集和测试集
        train_dset = MNIST(os.getcwd(), train=True, transform=transform, download=True)
        test_dset = MNIST(os.getcwd(), train=False, transform=transform, download=True)
        self.dset = ConcatDataset([train_dset, test_dset])
        
        # 存储真实标签用于评估
        y_train = train_dset.targets.numpy()
        y_test = test_dset.targets.numpy()
        self.y_true = np.concatenate([y_train, y_test])
        
        # 包装为带全局索引的数据集，用于匹配预计算的目标分布P
        self.indexed_dset = IndexedDataset(self.dset)

    def train_dataloader(self) -> DataLoader:
        """创建训练数据加载器"""
        return DataLoader(
            self.indexed_dset,
            batch_size=self.hparams.batch_size,
            shuffle=True,
            drop_last=self.hparams.drop_last,
            num_workers=4,
            pin_memory=True,
            persistent_workers=True,
        )

    def val_dataloader(self) -> DataLoader:
        """创建验证数据加载器（不打乱顺序）
        
        验证阶段用于计算聚类准确率，不需要打乱数据顺序。
        """
        return DataLoader(
            self.dset,
            batch_size=self.hparams.batch_size,
            shuffle=False,
            drop_last=False,
            num_workers=4,
            pin_memory=True,
            persistent_workers=True,
        )

    def configure_optimizers(self) -> torch.optim:
        """配置优化器（使用SGD，学习率较小）
        
        DEC训练使用较小的学习率(0.01)，因为需要微调预训练好的编码器，避免破坏已学习的特征表示。
        """
        return optim.SGD(self.parameters(), lr=self.hparams.lr_dec, momentum=0.9)

    def training_step(self, batch, batch_idx) -> dict:
        """训练步骤：
        1. 首次迭代时使用KMeans初始化聚类中心
        2. 每隔update_interval次迭代，重新计算全局目标分布P（基于全量数据），并判断收敛
        3. 使用全局P计算KL散度损失，最小化聚类目标
        
        软分配 q 的计算公式（基于t分布）：
        q_ij = (1 + ||z_i - c_j||^2 / alpha)^(-(alpha+1)/2) / sum_j(...)
        
        目标分布 p 的计算公式（基于全量数据）：
        p_ij = q_ij^2 / n_j / sum_i(q_ij^2 / n_j)
        其中 n_j = sum_i(q_ij) 表示聚类j的全局权重（所有样本）
        
        损失函数：KL(q || p) = sum_i sum_j q_ij * log(q_ij / p_ij)
        这会使软分配 q 向目标分布 p 靠近，从而实现聚类。
        
        与Keras原始实现一致的流程：
        - 目标分布P基于全量数据计算，而非当前batch
        - P每隔update_interval次迭代更新一次，中间batch使用固定的P
        - 使用样本全局索引匹配预计算的P，支持shuffle=True
        - 收敛判断在update_interval时进行（与Keras一致）
        """
        # 检查是否达到最大迭代次数
        if self.global_step >= self.hparams.maxiter:
            self.trainer.should_stop = True
            return {"loss": torch.tensor(0.0)}
        
        # 首次迭代时初始化聚类中心
        if self.init:
            init_info = self._initialize_centroid()  # 使用KMeans初始化
            # 使用初始化的聚类中心创建新的软聚类分配层
            self.assignment = SoftClusterAssignment(
                self.hparams.num_cluster,
                self.hparams.hidden_dim,
                self.hparams.alpha,
                init_info["centroid"],
            )
            
            print(f"初始准确率: {init_info['accuracy']}")  # 打印初始聚类准确率
            self.init = False  # 标记初始化完成
        
        # 每隔update_interval次迭代，重新计算全局目标分布P并判断收敛
        # global_step是全局迭代次数，从0开始，与Keras的ite对应
        if self.global_step % self.hparams.update_interval == 0:
            self._compute_global_q_and_p()

        # batch包含：indices, data, target
        indices, data, target = batch
        
        # 将图像展平为一维向量，然后前向传播得到当前batch的软分配矩阵q
        q = self(data.reshape(data.size(0), -1))
        
        # 使用全局索引从预计算的全局P中取出当前batch对应的P
        # P不需要梯度回传，因为它是基于历史Q计算的目标分布
        # 注意：global_p存储在CPU上，需要将indices转换为CPU索引
        p = self.global_p[indices.cpu()].to(self.device).detach()

        # 计算KL散度损失：KL(q || p)
        # 使用reduction='batchmean'确保损失值在不同batch大小下具有可比性
        loss = F.kl_div(q.log(), p, reduction='batchmean')
        self.log("train_loss", loss)  # 记录损失
        return {"loss": loss}

    def on_train_epoch_end(self) -> None:
        """训练轮次结束
        
        收敛判断已移至 _compute_global_q_and_p 方法中，
        在每隔update_interval次迭代时进行（与Keras原始实现一致）。
        """
        pass

    def validation_step(self, batch, batch_idx) -> dict:
        """验证步骤：计算聚类准确率
        
        流程：
        1. 将图像展平并前向传播得到软分配矩阵
        2. 取每个样本概率最大的聚类作为预测标签
        3. 使用匈牙利算法计算聚类准确率（考虑类别标签的最优匹配）
        """
        data, target = batch
        # 前向传播得到软分配矩阵
        embedded = self(data.reshape(data.size(0), -1))
        # 取概率最大的聚类作为预测标签
        pred = embedded.max(1)[1]

        # 计算聚类准确率（使用匈牙利算法进行类别匹配）
        accuracy = cluster_acc(target.cpu().numpy(), pred.cpu().numpy())
        self.log("accuracy", accuracy)  # 记录准确率
        return {"accuracy": accuracy}

    def on_validation_epoch_end(self) -> None:
        """验证轮次结束：计算平均准确率
        
        在PyTorch Lightning 2.x中，验证指标会自动聚合，此方法保持为空即可。
        """
        pass

    def _initialize_centroid(self) -> dict:
        """使用KMeans初始化聚类中心
        
        流程：
        1. 遍历所有数据，使用编码器提取特征
        2. 使用KMeans对特征进行聚类（n_init=20，取最优结果）
        3. 计算初始聚类准确率（使用匈牙利算法进行类别匹配）
        4. 返回聚类中心和初始准确率
        
        返回:
            dict: 包含"accuracy"（初始准确率）和"centroid"（聚类中心张量）
        """
        print("正在初始化聚类中心...")
        for name, param in self.encoder.named_parameters():
            if torch.isnan(param).any():
                print(f"编码器参数 {name} 包含 NaN！")
        # 创建数据加载器遍历所有数据
        dloader = DataLoader(
            self.dset, batch_size=self.hparams.batch_size, shuffle=True, drop_last=False
        )
        label, feature = [], []  # 存储标签和特征

        # 遍历所有数据，提取特征
        for batch in dloader:
            data, target = batch
            data, target = data.to(self.device), target.to(self.device)
            label.append(target)  # 保存真实标签
            # 使用编码器提取特征，并转换到CPU（避免显存占用）
            feature.append(
                self.encoder(data.reshape(data.size(0), -1)).detach().cpu()
            )
        
        # 合并所有标签和特征
        label = torch.cat(label)
        # 使用KMeans对特征进行聚类
        pred = self.kmeans.fit_predict(torch.cat(feature).numpy())
        # 计算初始聚类准确率
        accuracy = cluster_acc(label.cpu().numpy(), pred)

        return {
            "accuracy": accuracy,
            # 将聚类中心转换为张量，并设置requires_grad=True使其可训练
            "centroid": torch.tensor(
                self.kmeans.cluster_centers_, 
                requires_grad=True,
                device=self.device          # 自动适配当前设备
            ),
        }

    def _get_target_distribution(self, q):
        """计算目标分布p
        
        目标分布的计算公式：
        p_ij = q_ij^2 / n_j / sum_i(q_ij^2 / n_j)
        
        其中：
        - q_ij: 软分配矩阵中样本i分配到聚类j的概率
        - n_j = sum_i(q_ij): 聚类j的权重（所有样本分配到聚类j的概率之和）
        
        设计原理：
        通过将q_ij平方，抬高高置信度的分配（使其更明确），降低低置信度的分配（使其更模糊）。
        这会使目标分布p更加"尖锐"，从而引导模型学习更清晰的聚类边界。
        
        参数:
            q: 软分配矩阵，形状为(batch_size, num_cluster)
            
        返回:
            p: 目标分布矩阵，形状与q相同
        """
        # 计算分子：q_ij^2 / n_j
        numerator = (q ** 2) / torch.sum(q, 0)
        # 归一化：p_ij = (q_ij^2 / n_j) / sum_i(q_ij^2 / n_j)
        p = (numerator.t() / torch.sum(numerator, 1)).t()
        return p

    def _compute_global_q_and_p(self):
        """基于全量数据计算全局软分配Q和目标分布P，并判断收敛
        
        DEC论文的核心流程：
        1. 对全量数据进行前向传播，得到每个样本的软分配Q
        2. 基于全局Q计算目标分布P（使用完整的聚类权重n_j）
        3. 将P存储为全局变量，供后续多个batch的训练使用
        4. 计算delta_label判断收敛，若delta_label < tol则停止训练
        
        目标分布P只在每隔update_interval次迭代时重新计算一次，
        中间所有batch使用同一个固定的P，为网络提供稳定的优化目标。
        
        收敛判断逻辑：
        delta_label = sum(y_pred != y_pred_last) / n_samples
        如果delta_label < tol，说明聚类分配趋于稳定，停止训练。
        """
        # 获取或创建评估用 DataLoader（缓存）
        if not hasattr(self, '_eval_loader'):
            self._eval_loader = DataLoader(
                self.dset,
                batch_size=self.hparams.batch_size * 4,   # 调大 batch
                shuffle=False,
                drop_last=False,
                num_workers=4,
                pin_memory=True
            )
        
        q_list = []
        self.encoder.eval()
        self.assignment.eval()
        with torch.no_grad():
            for batch in self._eval_loader:
                data, _ = batch
                data = data.to(self.device)
                q = self(data.reshape(data.size(0), -1)).cpu()
                q_list.append(q)
        
        self.global_q = torch.cat(q_list)
        self.global_p = self._get_target_distribution(self.global_q)
        
        y_pred = self.global_q.max(1)[1].numpy()
        
        if self.y_pred_last is not None:
            delta_label = np.sum(y_pred != self.y_pred_last).astype(np.float32) / y_pred.shape[0]
            print(f"Iter {self.global_step}: delta_label = {delta_label:.6f}, tol = {self.hparams.tol}")
            if delta_label < self.hparams.tol:
                print(f"Iter {self.global_step}: 达到收敛阈值，停止训练")
                self.trainer.should_stop = True
        
        self.y_pred_last = y_pred
        self.encoder.train()
        self.assignment.train()

    def save(self, path: str) -> None:
        """保存DEC模型权重到指定路径
        
        保存内容：
        - 编码器权重（来自SAE）
        - 聚类分配层权重（聚类中心）
        - 超参数
        
        参数:
            path: 保存路径，可以是.ckpt文件或目录
        """
        os.makedirs(os.path.dirname(path), exist_ok=True)
        torch.save({
            'encoder_state_dict': self.encoder.state_dict(),
            'assignment_state_dict': self.assignment.state_dict(),
            'hparams': self.hparams,
        }, path)
        print(f"DEC模型已保存到: {path}")
        
    def evaluate(self, dataloader=None, y_true=None):
        """
        评估聚类性能，返回 ACC、NMI、ARI。
        Args:
            dataloader: 可选，如果不提供，则使用 self.val_dataloader()（假设已经准备好）
            y_true: 可选，外部传入真实标签。如果为None，尝试使用 self.y_true，否则从 dataloader 收集。
        """
        from sklearn.metrics import normalized_mutual_info_score, adjusted_rand_score
        
        if dataloader is None:
            dataloader = self.val_dataloader()  # 使用已有的验证集加载器
        
        self.eval()
        all_pred = []
        all_labels = []

        with torch.no_grad():
            for batch in dataloader:
                # 兼容 (data, label) 和 (idx, data, label)
                if len(batch) == 2:
                    data, target = batch
                elif len(batch) == 3:
                    _, data, target = batch
                else:
                    raise ValueError("Unexpected batch format")
                data = data.view(data.size(0), -1).to(self.device)
                q = self(data)
                pred = q.argmax(dim=1).cpu().numpy()
                all_pred.extend(pred)
                all_labels.extend(target.numpy())

        y_pred = np.array(all_pred)
        
        # 确定真实标签
        if y_true is not None:
            y_true = np.array(y_true)
        elif hasattr(self, 'y_true') and self.y_true is not None:
            y_true = self.y_true
        else:
            y_true = np.array(all_labels)
        
        assert len(y_true) == len(y_pred), "Length mismatch"
        
        acc = cluster_acc(y_true, y_pred)
        nmi = normalized_mutual_info_score(y_true, y_pred)
        ari = adjusted_rand_score(y_true, y_pred)
        
        return {'ACC': acc, 'NMI': nmi, 'ARI': ari}
