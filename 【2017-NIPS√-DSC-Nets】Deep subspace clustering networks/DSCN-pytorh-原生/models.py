"""
Deep Subspace Clustering Network (DSC-Net) PyTorch Implementation

Reference:
    Pan Ji, Tong Zhang, Hongdong Li, and Richard Hartley.
    "Deep Subspace Clustering Networks." ICCV 2017.

This module contains:
    1. ConvAE: Convolutional Autoencoder with self-expressive layer for subspace clustering
    2. ConvAEPreTrain: Convolutional Autoencoder for pre-training
    3. Utility functions for post-processing and evaluation
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
from sklearn import cluster
from sklearn.preprocessing import normalize
from scipy.sparse.linalg import svds
from munkres import Munkres


class ConvAE(nn.Module):
    """
    深度子空间聚类网络的卷积自编码器，包含自表达模块
    
    网络结构：
    输入 -> 编码器(多层卷积下采样) -> 潜在特征 -> 自表达层(系数矩阵) -> 
    重构特征 -> 解码器(多层反卷积上采样) -> 重构输出
    
    损失函数：
    L = L_recon + lambda1 * L_reg + lambda2 * L_selfexp
    其中：
        L_recon: 重构损失 (0.5 * ||x_r - x||^2)
        L_reg: 系数矩阵正则化 (||C||^2)
        L_selfexp: 自表达损失 (0.5 * ||z_c - z||^2)
    """

    def __init__(self, n_input, kernel_size, n_hidden, reg_const1=1.0, reg_const2=1.0, batch_size=256, denoise=False):
        """
        初始化卷积自编码器
        
        参数：
            n_input: 输入图像尺寸 [高度, 宽度]，例如 [32, 32]
            kernel_size: 各层卷积核大小列表，例如 [3, 3, 3]
            n_hidden: 各层隐藏通道数列表，例如 [3, 3, 5]
            reg_const1: 系数矩阵正则化权重 (lambda1)
            reg_const2: 自表达损失权重 (lambda2)
            batch_size: 批处理大小，用于定义自表达系数矩阵的尺寸
            denoise: 是否启用去噪模式（在输入中添加高斯噪声）
        """
        super(ConvAE, self).__init__()
        self.n_input = n_input          # 输入图像尺寸
        self.n_hidden = n_hidden        # 各层隐藏通道数
        self.kernel_size = kernel_size  # 各层卷积核大小
        self.batch_size = batch_size    # 批处理大小
        self.reg_const1 = reg_const1    # 正则化系数
        self.reg_const2 = reg_const2    # 自表达损失系数
        self.denoise = denoise          # 去噪模式标志
        self.n_layers = len(n_hidden)   # 网络层数

        # 编码器层：使用ModuleList存储各层卷积
        self.encoder_layers = nn.ModuleList()
        in_channels = 1  # 输入通道数为1（灰度图像）
        for i in range(self.n_layers):
            out_channels = self.n_hidden[i]
            kernel = self.kernel_size[i]
            # 卷积层：stride=2实现下采样，padding保持尺寸
            self.encoder_layers.append(nn.Conv2d(in_channels, out_channels, 
                                                  kernel_size=kernel, stride=2, padding=kernel//2))
            in_channels = out_channels

        # 解码器层：使用ModuleList存储各层反卷积
        self.decoder_layers = nn.ModuleList()
        for i in range(self.n_layers):
            if i < self.n_layers - 1:
                # 非最后一层：输出通道数为前一层的通道数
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

        # 自表达系数矩阵 C，形状为 [batch_size, batch_size]
        # 初始化为很小的值 (1e-4)，避免训练初期数值不稳定
        self.Coef = nn.Parameter(torch.ones(batch_size, batch_size) * 1e-4)

    def forward(self, x):
        """
        前向传播：执行编码、自表达、解码过程
        
        参数：
            x: 输入图像张量，形状为 [batch_size, 1, height, width]
        
        返回：
            x_r: 重构图像张量，形状与输入相同
            z: 编码器输出的潜在特征向量，形状为 [batch_size, feature_dim]
            z_c: 通过自表达系数重构的潜在特征，形状与z相同
        """
        # 去噪模式：在输入中添加高斯噪声
        if self.denoise:
            x_input = x + torch.randn_like(x) * 0.2
        else:
            x_input = x
        
        # 编码器：逐层卷积下采样，同时保存各层形状信息
        shapes = []
        shapes.append(x_input.size())  # 保存输入形状
        layer = x_input
        for i in range(self.n_layers):
            layer = self.encoder_layers[i](layer)
            layer = F.relu(layer)
            shapes.append(layer.size())  # 保存每一层的特征图形状
        
        # 潜在特征：展平为向量
        latent = layer
        z = latent.view(self.batch_size, -1)
        
        # 自表达层：z_c = C * z，通过系数矩阵重构潜在特征
        z_c = torch.matmul(self.Coef, z)
        latent_c = z_c.view(latent.size())  # 恢复为特征图形状
        
        # 解码器：逐层反卷积上采样
        x_r = latent_c
        for i in range(self.n_layers):
            # 计算当前层对应的目标形状（从后往前取）
            idx = self.n_layers - 1 - i
            target_shape = shapes[idx]
            
            # 反卷积上采样
            x_r = self.decoder_layers[i](x_r)
            
            # 处理非对称尺寸：使用双线性插值调整到目标尺寸
            # 这是处理非正方形图像（如EYaleB的48x42）的关键步骤
            if x_r.size(2) != target_shape[2] or x_r.size(3) != target_shape[3]:
                x_r = F.interpolate(x_r, size=(target_shape[2], target_shape[3]), 
                                   mode='bilinear', align_corners=False)
            
            # 激活函数：最后一层也使用ReLU
            if i < self.n_layers - 1:
                x_r = F.relu(x_r)
            else:
                x_r = F.relu(x_r)
        
        return x_r, z, z_c

    def compute_loss(self, x):
        """
        计算总损失函数
        
        参数：
            x: 输入图像张量
        
        返回：
            loss: 总损失
            reconst_cost: 重构损失
            reg_losses: 系数矩阵正则化损失
            selfexpress_losses: 自表达损失
        """
        x_r, z, z_c = self.forward(x)
        
        # 重构损失：L2损失，0.5 * ||x_r - x||^2
        reconst_cost = 0.5 * torch.sum((x_r - x) ** 2)
        
        # 系数矩阵正则化：||C||^2，防止系数矩阵过大
        reg_losses = torch.sum(self.Coef ** 2)
        
        # 自表达损失：0.5 * ||z_c - z||^2，约束重构特征接近原始特征
        selfexpress_losses = 0.5 * torch.sum((z_c - z) ** 2)
        
        # 总损失：加权求和
        loss = reconst_cost + self.reg_const1 * reg_losses + self.reg_const2 * selfexpress_losses
        
        return loss, reconst_cost, reg_losses, selfexpress_losses

    def transform(self, x):
        """
        将输入图像转换为潜在特征表示（仅编码器部分）
        
        参数：
            x: 输入图像张量
        
        返回：
            z: 潜在特征向量，形状为 [batch_size, feature_dim]
        """
        layer = x
        for i in range(self.n_layers):
            layer = self.encoder_layers[i](layer)
            layer = F.relu(layer)
        z = layer.view(self.batch_size, -1)
        return z

    def reconstruct(self, x):
        """
        重构输入图像（完整的编码器+解码器）
        
        参数：
            x: 输入图像张量
        
        返回：
            x_r: 重构图像张量
        """
        x_r, _, _ = self.forward(x)
        return x_r

    def get_coef(self):
        """
        获取当前的自表达系数矩阵
        
        返回：
            C: 系数矩阵，形状为 [batch_size, batch_size]（numpy数组）
        """
        return self.Coef.detach().cpu().numpy()


class ConvAEPreTrain(nn.Module):
    """
    用于预训练的卷积自编码器（不含自表达模块）
    
    该模型用于在子空间聚类任务之前进行预训练，学习数据的低维表示。
    预训练完成后，将权重迁移到ConvAE中进行微调。
    """

    def __init__(self, n_input, kernel_size, n_hidden):
        """
        初始化预训练卷积自编码器
        
        参数：
            n_input: 输入图像尺寸 [高度, 宽度]
            kernel_size: 各层卷积核大小列表
            n_hidden: 各层隐藏通道数列表
        """
        super(ConvAEPreTrain, self).__init__()
        self.n_input = n_input
        self.n_hidden = n_hidden
        self.kernel_size = kernel_size
        self.n_layers = len(n_hidden)

        # 编码器层
        self.encoder_layers = nn.ModuleList()
        in_channels = 1
        for i in range(self.n_layers):
            out_channels = self.n_hidden[i]
            kernel = self.kernel_size[i]
            self.encoder_layers.append(nn.Conv2d(in_channels, out_channels, 
                                                  kernel_size=kernel, stride=2, padding=kernel//2))
            in_channels = out_channels

        # 解码器层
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

    def forward(self, x):
        """
        前向传播：仅执行编码和解码（无自表达层）
        
        参数：
            x: 输入图像张量
        
        返回：
            x_r: 重构图像张量
        """
        # 编码器：保存各层形状用于解码器
        shapes = []
        shapes.append(x.size())
        layer = x
        for i in range(self.n_layers):
            layer = self.encoder_layers[i](layer)
            layer = F.relu(layer)
            shapes.append(layer.size())
        
        # 解码器：逐层反卷积上采样
        x_r = layer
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
        
        return x_r

    def compute_loss(self, x):
        """
        计算预训练损失（仅重构损失）
        
        参数：
            x: 输入图像张量
        
        返回：
            loss: 重构损失
        """
        x_r = self.forward(x)
        return 0.5 * torch.sum((x_r - x) ** 2)

    def transform(self, x):
        """
        将输入图像转换为潜在特征表示
        
        参数：
            x: 输入图像张量
        
        返回：
            z: 潜在特征向量
        """
        layer = x
        for i in range(self.n_layers):
            layer = self.encoder_layers[i](layer)
            layer = F.relu(layer)
        return layer.view(x.size(0), -1)


def best_map(L1, L2):
    """
    最优标签匹配：使用匈牙利算法将聚类结果映射到真实标签
    
    由于聚类结果的标签是任意分配的，需要通过匈牙利算法找到最优的标签映射，
    使得聚类结果与真实标签的匹配度最大化。
    
    参数：
        L1: 真实标签（ground truth），形状为 [n_samples]
        L2: 聚类结果标签，形状为 [n_samples]
    
    返回：
        newL2: 映射后的聚类标签，与L1具有相同的标签空间
    """
    Label1 = np.unique(L1)       # 真实标签的唯一值
    nClass1 = len(Label1)        # 真实类别数
    Label2 = np.unique(L2)       # 聚类标签的唯一值
    nClass2 = len(Label2)        # 聚类类别数
    nClass = max(nClass1, nClass2)  # 取较大的类别数作为匹配矩阵大小
    
    # 构建混淆矩阵 G[i,j] 表示真实类别i与聚类类别j的交集大小
    G = np.zeros((nClass, nClass))
    for i in range(nClass1):
        ind_cla1 = (L1 == Label1[i]).astype(float)  # 真实类别i的样本索引
        for j in range(nClass2):
            ind_cla2 = (L2 == Label2[j]).astype(float)  # 聚类类别j的样本索引
            G[i, j] = np.sum(ind_cla2 * ind_cla1)       # 交集样本数
    
    # 使用匈牙利算法求解最优匹配
    m = Munkres()
    index = m.compute(-G.T)  # 最大化匹配，所以取负值
    index = np.array(index)
    c = index[:, 1]  # 获取匹配结果
    
    # 根据匹配结果重新映射聚类标签
    newL2 = np.zeros(L2.shape)
    for i in range(nClass2):
        newL2[L2 == Label2[i]] = Label1[c[i]]
    
    return newL2


def thrC(C, ro):
    """
    系数矩阵阈值处理：保留每行中重要的系数，其余置零
    
    该函数实现了一种基于L1范数比例的稀疏化方法，保留每行中最大的若干系数，
    使得保留系数的绝对值之和占该行L1范数的比例达到ro。
    
    参数：
        C: 原始系数矩阵，形状为 [n_samples, n_samples]
        ro: 阈值比例，控制保留的系数数量 (0 < ro <= 1)
    
    返回：
        Cp: 阈值处理后的稀疏系数矩阵
    """
    if ro < 1:
        N = C.shape[1]
        Cp = np.zeros((N, N))
        
        # 按绝对值从大到小排序（取负号后从小到大排序）
        S = np.abs(np.sort(-np.abs(C), axis=0))
        Ind = np.argsort(-np.abs(C), axis=0)
        
        # 对每一列（每个样本）进行阈值处理
        for i in range(N):
            cL1 = np.sum(S[:, i]).astype(float)  # 该行的L1范数
            stop = False
            csum = 0  # 累积和
            t = 0
            while not stop:
                csum += S[t, i]  # 累加当前最大的系数
                if csum > ro * cL1:  # 达到阈值比例
                    stop = True
                    # 保留前t+1个最大系数
                    Cp[Ind[:t+1, i], i] = C[Ind[:t+1, i], i]
                t += 1
    else:
        # ro >= 1时，不进行阈值处理
        Cp = C

    return Cp


def post_proC(C, K, d, alpha):
    """
    后处理：从系数矩阵构建亲和矩阵并执行谱聚类
    
    该函数实现了从自表达系数矩阵到聚类结果的完整后处理流程：
    1. 系数矩阵对称化
    2. 截断SVD分解
    3. 特征向量归一化
    4. 构建亲和矩阵
    5. 谱聚类
    
    参数：
        C: 自表达系数矩阵，形状为 [n_samples, n_samples]
        K: 聚类数量（类别数）
        d: 每个子空间的维度（经验参数）
        alpha: 亲和矩阵的幂次参数，控制非线性程度
    
    返回：
        grp: 聚类标签，形状为 [n_samples]，标签从1开始
        L: 构建的亲和矩阵，形状为 [n_samples, n_samples]
    """
    # 1. 系数矩阵对称化：C = 0.5 * (C + C^T)
    C = 0.5 * (C + C.T)
    
    # 2. 截断SVD分解：取前 r = d*K + 1 个奇异值
    r = min(d * K + 1, C.shape[0] - 1)
    U, S, _ = svds(C, r, v0=np.ones(C.shape[0]))
    
    # 3. 奇异值处理：反转顺序并开方
    U = U[:, ::-1]           # 反转特征向量顺序
    S = np.sqrt(S[::-1])     # 奇异值开方
    S = np.diag(S)           # 转换为对角矩阵
    
    # 4. 特征向量归一化：U = U * sqrt(S)，然后L2归一化
    U = U.dot(S)
    U = normalize(U, norm='l2', axis=1)
    
    # 5. 构建亲和矩阵：Z = U * U^T，取正值并取幂
    Z = U.dot(U.T)
    Z = Z * (Z > 0)              # 截断负值（保持非负）
    L = np.abs(Z ** alpha)       # 取幂并取绝对值
    L = L / L.max()              # 归一化到 [0, 1]
    L = 0.5 * (L + L.T)          # 确保对称
    
    # 6. 谱聚类：使用预计算的亲和矩阵
    spectral = cluster.SpectralClustering(n_clusters=K, eigen_solver='arpack', 
                                          affinity='precomputed', assign_labels='discretize')
    spectral.fit(L)
    grp = spectral.fit_predict(L) + 1  # 标签从1开始
    
    return grp, L


def err_rate(gt_s, s):
    """
    计算聚类错误率
    
    参数：
        gt_s: 真实标签（ground truth）
        s: 聚类结果标签
    
    返回：
        missrate: 错误率（误分类样本数 / 总样本数）
    """
    # 使用匈牙利算法进行标签匹配
    c_x = best_map(gt_s, s)
    # 计算误分类样本数
    err_x = np.sum(gt_s[:] != c_x[:])
    # 错误率 = 误分类样本数 / 总样本数
    missrate = err_x.astype(float) / gt_s.shape[0]
    return missrate
