"""
深度子空间聚类网络(DSC-Net)的PyTorch Lightning模型定义

本模块包含以下核心组件：
1. MatDataset：从.mat文件加载数据集的PyTorch Dataset类
2. ConvAEPreTrainLightning：用于预训练的卷积自编码器（不含自表达层）
3. ConvAELightning：含自表达层的完整DSC-Net模型
4. 后处理工具函数：thrC、post_proC、err_rate、best_map（用于谱聚类和评估）
"""

import os
import pytorch_lightning as pl
import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
import scipy.io as sio
from torch.utils.data import Dataset, DataLoader, TensorDataset
from sklearn import cluster
from sklearn.preprocessing import normalize
from sklearn.metrics import confusion_matrix
from scipy.sparse.linalg import svds
from munkres import Munkres

from solver.solve import SSC


class MatDataset(Dataset):
    """
    .mat格式数据集加载器
    
    支持的数据集：
    - COIL20 / COIL100：图像数据存储在 'fea' 键中，标签存储在 'gnd' 键中
    - ORL：同上，32x32灰度图像
    - EYaleB：图像数据存储在 'Y' 键中，需要特殊维度变换（48x42非对称图像）
    
    自动处理：
    - 像素值归一化到 [0, 1] 范围
    - 标签格式统一（展平、从1开始编号）
    - 图像形状重塑为 [1, height, width] 的PyTorch张量格式
    """

    def __init__(self, data_path, dataset_name):
        """
        初始化数据集加载器
        
        参数：
            data_path: .mat数据文件路径（相对路径）
            dataset_name: 数据集名称，用于确定加载方式和预处理逻辑
        """
        self.dataset_name = dataset_name
        data = sio.loadmat(data_path)  # 使用scipy加载.mat文件
        
        # 根据数据集名称选择不同的加载和预处理逻辑
        if dataset_name == 'COIL20':
            # COIL20：20个类别，每类72张，1440张32x32图像
            self.Img = data['fea']       # 形状 [1440, 1024]（展平的图像）
            self.Label = data['gnd']      # 形状 [1440, 1]
            self.height, self.width = 32, 32
        elif dataset_name == 'COIL100':
            # COIL100：100个类别，每类72张，7200张32x32图像
            self.Img = data['fea']
            self.Label = data['gnd']
            self.height, self.width = 32, 32
        elif dataset_name == 'OR':
            # ORL人脸数据集：40个类别，每类10张，400张32x32图像
            self.Img = data['fea']
            self.Label = data['gnd']
            self.height, self.width = 32, 32
        elif dataset_name == 'EYaleB':
            # Extended YaleB人脸数据集：38个类别，2432张48x42非对称图像
            # 原始数据格式：Y矩阵形状为 [2016, 64, 38]
            # 2016 = 42*48，64张/类，38个类别
            img = data['Y']
            # 维度变换：从 [42*48, 64, 38] 转为 [2432, 48, 42]
            I_flat = img.transpose(2, 1, 0).reshape(-1, 2016)
            self.Img = I_flat.reshape(-1, 42, 48)    # 先转为 [2432, 42, 48]
            self.Img = np.transpose(self.Img, (0, 2, 1))  # 转置为 [2432, 48, 42]
            # 生成标签：38个类别，每类64张图像
            self.Label = np.repeat(np.arange(38), 64)
            self.height, self.width = 48, 42
        else:
            raise ValueError(f"未知数据集: {dataset_name}")
        
        # 像素值归一化：如果最大值大于1，说明是0-255范围，缩放到0-1
        if self.Img.max() > 1.0:
            self.Img = self.Img / 255.0
        
        # 标签预处理：展平并确保从1开始编号
        self.Label = np.squeeze(self.Label)       # 去除单维度条目
        if self.Label.min() == 0:
            self.Label = self.Label + 1           # 标签从0改为从1开始
        
    def __len__(self):
        """返回数据集中的样本总数"""
        return self.Img.shape[0]
    
    def __getitem__(self, idx):
        """
        获取指定索引的样本
        
        参数：
            idx: 样本索引
        
        返回：
            img_tensor: 形状为 [1, height, width] 的图像张量
            label_tensor: 形状为标量的标签张量
        """
        img = self.Img[idx]
        label = self.Label[idx]
        img = img.reshape(self.height, self.width)  # 恢复图像形状
        # 转换为PyTorch张量，增加通道维度 [1, H, W]
        img_tensor = torch.tensor(img, dtype=torch.float32).unsqueeze(0)
        label_tensor = torch.tensor(label, dtype=torch.long)
        return img_tensor, label_tensor


def best_map(L1, L2):
    """
    最优标签匹配：使用匈牙利算法将聚类结果映射到真实标签
    
    由于聚类结果的标签是任意分配的（例如类别A可能被标为3），
    需要通过匈牙利算法找到最优的标签映射，使聚类结果与真实标签的匹配度最大化。
    
    参数：
        L1: 真实标签（ground truth），形状为 [n_samples]
        L2: 聚类结果标签，形状为 [n_samples]
    
    返回：
        newL2: 映射后的聚类标签，与L1具有相同的标签空间
    """
    Label1 = np.unique(L1)        # 真实标签的唯一值
    nClass1 = len(Label1)         # 真实类别数
    Label2 = np.unique(L2)        # 聚类标签的唯一值
    nClass2 = len(Label2)         # 聚类类别数
    nClass = max(nClass1, nClass2)  # 取较大值作为混淆矩阵大小
    G = np.zeros((nClass, nClass))
    for i in range(nClass1):
        ind_cla1 = (L1 == Label1[i]).astype(float)  # 真实类别i的样本索引
        for j in range(nClass2):
            ind_cla2 = (L2 == Label2[j]).astype(float)  # 聚类类别j的样本索引
            G[i, j] = np.sum(ind_cla2 * ind_cla1)
    # 使用匈牙利算法求解最优匹配（最大化总匹配数，所以取负值）
    m = Munkres()
    index = m.compute(-G.T)  # 转置后取负，求解最小化问题等价于最大化原问题
    index = np.array(index)
    c = index[:, 1]          # 获取匹配结果：聚类标签 -> 真实标签的映射
    
    # 根据匹配结果重新映射聚类标签
    newL2 = np.zeros(L2.shape)
    for i in range(nClass2):
        newL2[L2 == Label2[i]] = Label1[c[i]]
    
    return newL2


def thrC(C, ro):
    """
    系数矩阵阈值处理：保留每列中重要的系数，其余置零
    
    实现基于L1范数比例的稀疏化方法：
    对每一列，按绝对值从大到小排序，累加直到达到总L1范数的ro比例，
    保留这些最大系数，其余置零。
    
    参数：
        C: 原始系数矩阵，形状为 [n_samples, n_samples]
        ro: 阈值比例 (0 < ro <= 1)，控制保留系数的数量
            - ro越小，保留的系数越少，矩阵越稀疏
            - ro=1时，保留所有系数（不进行阈值处理）
    
    返回：
        Cp: 阈值处理后的稀疏系数矩阵
    """
    if ro < 1:
        N = C.shape[1]
        Cp = np.zeros((N, N))
        
        # 对每一列按绝对值从大到小排序
        S = np.abs(np.sort(-np.abs(C), axis=0))  # 排序后的绝对值
        Ind = np.argsort(-np.abs(C), axis=0)       # 排序后的索引
        
        # 对每一列进行阈值处理
        for i in range(N):
            cL1 = np.sum(S[:, i]).astype(float)  # 该列的L1范数
            stop = False
            csum = 0            # 累积和
            t = 0
            while not stop:
                csum += S[t, i]  # 从大到小累加系数
                if csum > ro * cL1:  # 累加和超过阈值比例时停止
                    stop = True
                    # 保留前t+1个最大系数
                    Cp[Ind[:t+1, i], i] = C[Ind[:t+1, i], i]
                t += 1
    else:
        # ro >= 1 时，不进行阈值处理，保留所有系数
        Cp = C
    return Cp


def post_proC(C, K, d, alpha):
    """
    后处理：从系数矩阵构建亲和矩阵并执行谱聚类
    
    完整的后处理流程：
    1. 系数矩阵对称化：C = 0.5 * (C + C^T)
    2. 截断SVD分解：取前 r = d*K + 1 个奇异值
    3. 特征向量归一化：L2归一化
    4. 构建亲和矩阵：Z = U * U^T，取正值并取幂
    5. 谱聚类：使用预计算亲和矩阵的谱聚类
    
    参数：
        C: 自表达系数矩阵，形状为 [n_samples, n_samples]
        K: 聚类数量（类别数）
        d: 每个子空间的维度（经验参数）
        alpha: 亲和矩阵的幂次参数，控制非线性程度
    
    返回：
        grp: 聚类标签，形状为 [n_samples]，标签从1开始
        L: 构建的亲和矩阵，形状为 [n_samples, n_samples]
    """
    # 1. 系数矩阵对称化：确保无向图的一致性
    C = 0.5 * (C + C.T)
    
    # 2. 截断SVD分解：取前 r = d*K + 1 个奇异值/向量
    r = min(d * K + 1, C.shape[0] - 1)
    U, S, _ = svds(C, r, v0=np.ones(C.shape[0]))
    
    # 3. 奇异值处理：反转顺序，开方，构建归一化后的特征向量
    U = U[:, ::-1]           # 反转特征向量顺序（svds返回的奇异值从小到大）
    S = np.sqrt(S[::-1])     # 奇异值反转并开方
    S = np.diag(S)           # 转换为对角矩阵
    
    # 4. 特征向量归一化：U = U * sqrt(S)，然后L2行归一化
    U = U.dot(S)
    U = normalize(U, norm='l2', axis=1)  # 每行L2归一化
    
    # 5. 构建亲和矩阵
    Z = U.dot(U.T)           # 内积作为相似度
    Z = Z * (Z > 0)          # 截断负值，保持非负
    L = np.abs(Z ** alpha)   # 取幂并取绝对值
    L = L / L.max()          # 归一化到 [0, 1]
    L = 0.5 * (L + L.T)      # 确保对称
    
    # 6. 谱聚类：使用预计算亲和矩阵
    spectral = cluster.SpectralClustering(n_clusters=K, eigen_solver='arpack',
                                          affinity='precomputed', assign_labels='discretize')
    spectral.fit(L)
    grp = spectral.fit_predict(L) + 1  # 标签从1开始，与真实标签格式一致
    
    return grp, L


def err_rate(gt_s, s):
    """
    计算聚类错误率
    
    通过匈牙利算法匹配聚类结果和真实标签后，计算误分类样本的比例。
    
    参数：
        gt_s: 真实标签（ground truth）
        s: 聚类结果标签
    
    返回：
        missrate: 错误率（0~1），值越小表示聚类效果越好
    """
    c_x = best_map(gt_s, s)       # 通过匈牙利算法进行标签匹配
    err_x = np.sum(gt_s[:] != c_x[:])  # 统计误分类样本数
    missrate = err_x.astype(float) / gt_s.shape[0]  # 错误率 = 误分类数 / 总样本数
    return missrate


class ConvAEPreTrain(pl.LightningModule):
    """
    用于预训练的卷积自编码器（不含自表达模块）
    
    在子空间聚类之前，先训练卷积自编码器学习数据的低维表示。
    预训练完成后，将编码器和解码器的权重迁移到ConvAELightning中。
    
    网络结构：
        编码器：多层卷积(stride=2下采样) + ReLU激活
        解码器：多层反卷积(stride=2上采样) + ReLU激活
    
    损失函数：
        L = 0.5 * ||x_r - x||^2（所有样本的总重构损失）
    """

    def __init__(self, n_input, kernel_size, n_hidden, lr=1e-3, batch_size=256):
        """
        初始化预训练卷积自编码器
        
        参数：
            n_input: 输入图像尺寸 [高度, 宽度]，例如 [32, 32]
            kernel_size: 各层卷积核大小列表，例如 [3] 或 [5, 3, 3]
            n_hidden: 各层隐藏通道数列表，例如 [15] 或 [10, 20, 30]
            lr: 学习率，默认1e-3
            batch_size: 批次大小，默认256
            full_batch: 是否使用完整批次，默认True
        """
        super().__init__()
        self.save_hyperparameters()  # 保存超参数供Lightning使用
        
        self.n_input = n_input
        self.n_hidden = n_hidden
        self.kernel_size = kernel_size
        self.n_layers = len(n_hidden)  # 网络层数
        self.lr = lr
        
        # ========== 编码器：ModuleList存储各层卷积 ==========
        self.encoder_layers = nn.ModuleList()
        in_channels = 1  # 输入通道数为1（灰度图像）
        for i in range(self.n_layers):
            out_channels = self.n_hidden[i]
            kernel = self.kernel_size[i]
            # 卷积层：stride=2实现下采样，padding=kernel//2保持尺寸
            self.encoder_layers.append(nn.Conv2d(in_channels, out_channels,
                                                  kernel_size=kernel, stride=2, padding=kernel//2))
            in_channels = out_channels
        
        # ========== 解码器：ModuleList存储各层反卷积 ==========
        self.decoder_layers = nn.ModuleList()
        for i in range(self.n_layers):
            if i < self.n_layers - 1:
                # 非最后一层：输入通道=当前层对应编码器的输出通道
                in_channels = self.n_hidden[self.n_layers - 1 - i]
                out_channels = self.n_hidden[self.n_layers - 2 - i]
            else:
                # 最后一层：输出通道数为1（灰度图像）
                in_channels = self.n_hidden[0]
                out_channels = 1
            kernel = self.kernel_size[self.n_layers - 1 - i]
            # 反卷积层：stride=2实现上采样
            self.decoder_layers.append(nn.ConvTranspose2d(in_channels, out_channels,
                                                           kernel_size=kernel, stride=2, padding=kernel//2))
        
        self.dataset = None  # 数据集引用，由set_dataset设置

    def forward(self, x):
        """
        前向传播：编码 -> 解码
        
        编码器逐层下采样并保存各层形状，解码器逐层上采样并恢复原始尺寸。
        对于非对称图像（如48x42），使用双线性插值处理尺寸不匹配问题。
        
        参数：
            x: 输入图像张量，形状为 [batch_size, 1, height, width]
        
        返回：
            x_r: 重构图像张量，形状与输入相同
        """
        # 保存各层特征图形状，供解码器上采样时参考
        shapes = []
        shapes.append(x.size())
        layer = x
        
        # 编码器：逐层卷积下采样
        for i in range(self.n_layers):
            layer = self.encoder_layers[i](layer)
            layer = F.relu(layer)
            shapes.append(layer.size())
        
        # 解码器：逐层反卷积上采样
        x_r = layer
        for i in range(self.n_layers):
            idx = self.n_layers - 1 - i
            target_shape = shapes[idx]  # 目标形状（对应编码器对应层的输出）
            
            x_r = self.decoder_layers[i](x_r)
            
            # 处理非对称尺寸：卷积/反卷积可能导致尺寸偏差，使用插值校正
            if x_r.size(2) != target_shape[2] or x_r.size(3) != target_shape[3]:
                x_r = F.interpolate(x_r, size=(target_shape[2], target_shape[3]),
                                   mode='bilinear', align_corners=False)
            
            if i < self.n_layers - 1:
                x_r = F.relu(x_r)
            else:
                x_r = F.relu(x_r)
        
        return x_r

    def prepare_data(self):
        """数据准备（Lightning钩子，此处由外部set_dataset管理）"""
        pass

    def setup(self, stage=None):
        """
        设置阶段（Lightning钩子）
        
        在训练开始前，将外部设置的数据集引用赋值给self.dataset。
        """
        if stage == 'fit' or stage is None:
            if not hasattr(self, '_dataset'):
                raise ValueError("未设置数据集，请在训练前调用 set_dataset()")
            self.dataset = self._dataset

    def set_dataset(self, dataset):
        """
        设置训练数据集
        
        参数：
            dataset: PyTorch Dataset对象，用于DataLoader加载数据
        """
        self._dataset = dataset

    def train_dataloader(self):
        """
        创建训练数据加载器
        
        返回随机打乱的数据批次，使用多进程加载加速。
        """
        return DataLoader(
            self.dataset,  # 数据集实例
            batch_size=self.hparams.get('batch_size', 256),  # 从超参中获取批次大小，默认 256
            shuffle=True,   # 每个 Epoch 打乱样本顺序，增强模型泛化性，防止过拟合
            drop_last=False, # 丢弃最后不足一个批次的数据
            num_workers=min(4, os.cpu_count() or 1),  # 多进程加速数据加载
            persistent_workers=True,        # 复用worker进程，避免每个epoch重新创建
            pin_memory=True, # 将数据固定在内存的锁页区域，加速 CPU 到 GPU 的数据拷贝
        )

    def configure_optimizers(self):
        """配置优化器：使用Adam优化器"""
        return torch.optim.Adam(self.parameters(), lr=self.lr)

    def training_step(self, batch, batch_idx):
        """
        训练步骤：计算重构损失
        
        损失函数：L = 0.5 * ||x_r - x||^2（与原始 models.py compute_loss 一致）
        
        参数：
            batch: (data, label) 元组，仅使用data
            batch_idx: 批次索引
        
        返回：
            loss: 标量损失张量
        """
        data, _ = batch
        x_r = self(data)  # 前向传播：重构图像
        # 计算所有样本的总重构损失
        loss = 0.5 * torch.sum((x_r - data) ** 2)
        
        self.log("train_loss", loss/self.hparams.get('batch_size'))  # 记录训练损失
        # 记录当前学习率（每个step记录一次）
        lr = self.optimizers().param_groups[0]['lr']
        self.log("lr", lr, on_step=True, on_epoch=False)
        
        return {"loss": loss}

    def evaluate(self, dataset=None, num_samples=10,
                  save_path=None, device=None):
        """
        评估预训练模型的重构质量
        
        如果模型已设置数据集且未传入 dataset 参数，则自动使用模型的数据集。
        该方法是 eval_recon.py 中 evaluate() 的封装，方便在 main.py 中调用。
        
        参数：
            dataset: 数据集对象（默认 None，使用 self._dataset）
            num_samples: 显示的样本数量（默认 10）
            save_path: 对比图保存路径，None 则只显示不保存
            device: torch 设备（默认 None，自动检测）
        
        返回：
            avg_loss: 平均重构损失
        """
        from eval_recon import evaluate as _evaluate
        
        if dataset is None:
            if hasattr(self, '_dataset') and self._dataset is not None:
                dataset = self._dataset
            else:
                raise ValueError(
                    "未提供数据集且模型未设置数据集。"
                    "请传入 dataset 参数或先调用 set_dataset()"
                )
        
        return _evaluate(
            self, dataset, device=device,
            num_samples=num_samples, save_path=save_path,
        )


class ConvAE(pl.LightningModule):
    """
    深度子空间聚类网络(DSC-Net)模型（含自表达模块）
    
    在预训练卷积自编码器的基础上，加入自表达系数矩阵C，
    实现子空间聚类的联合优化。
    
    网络结构：
        输入 -> 编码器 -> 潜在特征z -> 自表达层(z_c = C*z) -> 解码器 -> 重构输出
    
    损失函数：
        L = L_recon + lambda1 * L_reg + lambda2 * L_selfexp
        其中（使用 torch.sum 计算总损失，与原始 models.py compute_loss 一致）：
            L_recon = 0.5 * ||x_r - x||^2（重构总损失）
            L_reg = ||C||^2（系数矩阵正则化总损失）
            L_selfexp = 0.5 * ||z_c - z||^2（自表达总损失）
    
    评估方式：
        每轮训练结束后，从系数矩阵C构建亲和矩阵，执行谱聚类，计算聚类准确率。
    """

    def __init__(self, n_input, kernel_size, n_hidden, reg_const1=1.0, reg_const2=1.0, lr=1e-3, denoise=False, eval_interval=10):
        """
        初始化DSC-Net模型

        参数：
            n_input: 输入图像尺寸 [高度, 宽度]
            kernel_size: 各层卷积核大小列表
            n_hidden: 各层隐藏通道数列表
            reg_const1: 系数矩阵正则化权重(lambda1)
            reg_const2: 自表达损失权重(lambda2)
            lr: 学习率
            denoise: 是否启用去噪模式（输入中添加高斯噪声）
            eval_interval: 谱聚类评估间隔（每隔多少epoch评估一次）
        """
        super().__init__()
        self.save_hyperparameters()

        self.n_input = n_input
        self.n_hidden = n_hidden
        self.kernel_size = kernel_size
        self.reg_const1 = reg_const1
        self.reg_const2 = reg_const2
        self.lr = lr
        self.n_layers = len(n_hidden)
        self.batch_size = None  # 将由数据集大小决定
        self.Coef = None        # 自表达系数矩阵，在set_dataset中创建
        self.denoise = denoise
        self.eval_interval = eval_interval
        
        # ========== 编码器层 ==========
        self.encoder_layers = nn.ModuleList()
        in_channels = 1
        for i in range(self.n_layers):
            out_channels = self.n_hidden[i]
            kernel = self.kernel_size[i]
            self.encoder_layers.append(nn.Conv2d(in_channels, out_channels,
                                                  kernel_size=kernel, stride=2, padding=kernel//2))
            in_channels = out_channels
        
        # ========== 解码器层 ==========
        self.decoder_layers = nn.ModuleList()
        for i in range(self.n_layers):
            if i < self.n_layers - 1:
                in_channels = self.n_hidden[self.n_layers - 1 - i]
                out_channels = self.n_hidden[self.n_layers - 2 - i]
            else:
                in_channels = self.n_hidden[0]
                out_channels = 1
            kernel = self.kernel_size[self.n_layers - 1 - i]
            self.decoder_layers.append(nn.ConvTranspose2d(in_channels, out_channels,
                                                           kernel_size=kernel, stride=2, padding=kernel//2))
        
        self.dataset = None
        self.y_true = None          # 真实标签，用于评估
        self.num_class = None       # 类别数，用于谱聚类
        self.alpha = None           # 阈值比例，用于系数矩阵稀疏化
        self.subspace_dim = None    # 子空间维度d
        self.affinity_alpha = None  # 亲和矩阵幂次

    def set_dataset(self, dataset, num_class, alpha=0.04, subspace_dim=12, affinity_alpha=8):
        """
        设置数据集和后处理参数
        
        注意：自表达系数矩阵Coef的尺寸为 [N, N]，其中N为数据集大小。
        每次改变数据集时，Coef必须重新初始化。
        
        参数：
            dataset: 数据集对象
            num_class: 类别数量，用于谱聚类
            alpha: 系数矩阵阈值比例，控制稀疏化程度
            subspace_dim: 子空间维度d
            affinity_alpha: 亲和矩阵幂次
        """
        self._dataset = dataset
        self.num_class = num_class
        self.alpha = alpha
        self.subspace_dim = subspace_dim
        self.affinity_alpha = affinity_alpha
        
        self.batch_size = len(dataset)  # 全批量训练，batch_size = 数据集大小
        self.y_true = dataset.Label     # 获取真实标签
        
        # 初始化自表达系数矩阵：很小的值 (1e-4)，避免训练初期数值不稳定
        self.Coef = nn.Parameter(torch.ones(self.batch_size, self.batch_size) * 1e-4)

    def forward(self, x):
        """
        前向传播：编码 -> 自表达 -> 解码
        
        参数：
            x: 输入图像张量，形状为 [batch_size, 1, height, width]
        
        返回：
            x_r: 重构图像张量
            z: 编码器输出的潜在特征向量，形状为 [batch_size, feature_dim]
            z_c: 通过自表达系数重构的潜在特征，形状与z相同
        """
        # 去噪模式：在输入中添加高斯噪声，增强鲁棒性
        if self.denoise:
            x_input = x + torch.randn_like(x) * 0.2
        else:
            x_input = x
        
        # 编码器：保存各层形状
        shapes = []
        shapes.append(x_input.size())
        layer = x_input
        for i in range(self.n_layers):
            layer = self.encoder_layers[i](layer)
            layer = F.relu(layer)
            shapes.append(layer.size())
        
        # 潜在特征：展平为向量
        latent = layer
        batch_size = x.size(0)
        z = latent.view(batch_size, -1)  # [batch_size, feature_dim]
        
        # 自表达层：z_c = C * z，通过系数矩阵重构潜在特征
        # 只有在全批量训练时（batch_size == 数据集大小）才应用自表达
        if self.Coef is not None and batch_size == self.batch_size:
            z_c = torch.matmul(self.Coef, z)  # [N, N] @ [N, d] -> [N, d]
        else:
            z_c = z  # 跳过自表达层（用于部分批次的评估）
        
        latent_c = z_c.view(latent.size())  # 恢复为特征图形状
        
        # 解码器：逐层反卷积上采样
        x_r = latent_c
        for i in range(self.n_layers):
            idx = self.n_layers - 1 - i
            target_shape = shapes[idx]
            
            x_r = self.decoder_layers[i](x_r)
            
            # 处理非对称尺寸
            if x_r.size(2) != target_shape[2] or x_r.size(3) != target_shape[3]:
                x_r = F.interpolate(x_r, size=(target_shape[2], target_shape[3]),
                                   mode='bilinear', align_corners=False)
            
            if i < self.n_layers - 1:
                x_r = F.relu(x_r)
            else:
                x_r = F.relu(x_r)
        
        return x_r, z, z_c

    def prepare_data(self):
        """数据准备（Lightning钩子，此处由外部set_dataset管理）"""
        pass

    def setup(self, stage=None):
        """设置阶段（Lightning钩子）"""
        if stage == 'fit' or stage is None:
            if not hasattr(self, '_dataset'):
                raise ValueError("未设置数据集，请在训练前调用 set_dataset()")
            self.dataset = self._dataset

    def train_dataloader(self):
        """
        创建训练数据加载器（全批量训练）
        
        由于自表达系数矩阵Coef的尺寸与数据集大小绑定，
        DSC-Net需要全批量训练，即每次迭代使用所有样本。
        """
        # 将所有数据加载到内存中
        all_data = []
        all_labels = []
        for i in range(len(self.dataset)):
            img, label = self.dataset[i]
            all_data.append(img)
            all_labels.append(label)
        
        # 堆叠为完整张量
        all_data_tensor = torch.stack(all_data, dim=0)
        all_labels_tensor = torch.stack(all_labels)
        
        full_dset = TensorDataset(all_data_tensor, all_labels_tensor)
        
        return DataLoader(
            full_dset,
            batch_size=self.batch_size,  # 使用完整数据集大小
            shuffle=False,               # 全批量训练不需要打乱
            drop_last=False,
            num_workers=min(4, os.cpu_count() or 1),  # 多进程加速数据加载
            persistent_workers=True,     # 复用worker进程
        )

    def configure_optimizers(self):
        """配置优化器：使用Adam优化器"""
        return torch.optim.Adam(self.parameters(), lr=self.lr)

    def training_step(self, batch, batch_idx):
        """
        训练步骤：计算联合损失
        
        损失函数：
        L = L_recon + lambda1 * L_reg + lambda2 * L_selfexp
          = 0.5 * ||x_r - x||^2 + lambda1 * ||C||^2 + lambda2 * 0.5 * ||z_c - z||^2
        （使用 torch.sum 计算总损失，与原始 models.py compute_loss 一致）
        
        参数：
            batch: (data, label) 元组
            batch_idx: 批次索引
        
        返回：
            loss: 标量损失张量
        """
        data, _ = batch
        
        # 前向传播
        x_r, z, z_c = self(data)
        
        # 计算各项总损失
        reconst_cost = 0.5 * torch.sum((x_r - data) ** 2)           # 重构总损失
        reg_losses = self.reg_const1 * torch.sum(self.Coef ** 2)                      # 系数矩阵正则化总损失
        selfexpress_losses = self.reg_const2 * 0.5 * torch.sum((z_c - z) ** 2)        # 自表达总损失
        loss = reconst_cost +  reg_losses + selfexpress_losses
        
        # 记录各项损失（用于训练日志和可视化）
        self.log("train_loss", loss)
        self.log("reconst_loss", reconst_cost)
        self.log("reg_loss", reg_losses)
        self.log("selfexpress_loss", selfexpress_losses)
        
        # 记录当前学习率
        lr = self.optimizers().param_groups[0]['lr']
        self.log("lr", lr, on_step=True, on_epoch=False)
        
        return {"loss": loss}

    def optimizer_step(self, epoch, batch_idx, optimizer, optimizer_closure):
        # 1. 执行 Lightning 默认的优化步骤（前向 + 反向 + 参数更新）
        optimizer.step(closure=optimizer_closure)

        # 2. 更新完成后，强制将自表达系数矩阵 C 的对角线置零
        if hasattr(self, 'Coef') and self.Coef is not None:
            with torch.no_grad():
                # 直接修改 data，跳过梯度跟踪，防止 in-place 操作报错
                self.Coef.data.fill_diagonal_(0)
            
    def on_train_epoch_end(self):
        """
        每轮训练结束后的回调：执行谱聚类评估
        
        从当前的自表达系数矩阵C出发，执行完整的后处理流程：
        1. 阈值处理（thrC）：稀疏化系数矩阵
        2. 谱聚类（post_proC）：构建亲和矩阵并执行谱聚类
        3. 计算聚类准确率（err_rate）
        
        准确率通过prog_bar=True显示在训练进度条中。
        """
        if (self.current_epoch + 1) % self.eval_interval != 0 and (self.current_epoch + 1) != self.trainer.max_epochs:
            return  # 跳过本次评估
        self.eval()
        with torch.no_grad():
            C = self.Coef.detach().cpu().numpy()  # 获取系数矩阵
        
        # 阈值处理：稀疏化系数矩阵
        C = thrC(C, self.alpha)
        
        # 谱聚类后处理
        y_x, _ = post_proC(C, self.num_class, self.subspace_dim, self.affinity_alpha)
        
        # 计算聚类错误率和准确率（与 DSC-Net-L2-OR.py 的评估形式一致）
        missrate_x = err_rate(self.y_true, y_x)
        acc = 1 - missrate_x
        
        self.log("accuracy", acc, prog_bar=True)  # 在进度条中显示准确率
        
        # 打印当轮训练的详细指标（包含错误率和准确率）
        print(f"\n第 {self.current_epoch + 1} 轮训练结果:")
        print(f"  重构损失: {self.trainer.logged_metrics.get('reconst_loss', 0):.8f}")
        print(f"  正则化损失: {self.trainer.logged_metrics.get('reg_loss', 0):.8f}")
        print(f"  自表达损失: {self.trainer.logged_metrics.get('selfexpress_loss', 0):.8f}")
        print(f"  总损失: {self.trainer.logged_metrics.get('train_loss', 0):.8f}")
        print(f"  错误率: {missrate_x:.4f}  准确率: {acc:.4f}")
        
        self.train()

    def load_pretrained_weights(self, pretrained_path):
        """
        加载预训练模型的编码器和解码器权重
        
        预训练模型（ConvAEPreTrainLightning）仅包含编码器和解码器的参数，
        不包含自表达系数矩阵。此方法加载对应层的权重，用于微调的初始化。
        
        参数：
            pretrained_path: 预训练模型检查点路径
        """
        pretrained_model = ConvAEPreTrain.load_from_checkpoint(pretrained_path, weights_only=False)
        
        # 逐层复制权重（编码器和解码器结构相同）
        for i in range(self.n_layers):
            self.encoder_layers[i].load_state_dict(pretrained_model.encoder_layers[i].state_dict())
            self.decoder_layers[i].load_state_dict(pretrained_model.decoder_layers[i].state_dict())
        
        print(f"预训练权重已加载: {pretrained_path}")