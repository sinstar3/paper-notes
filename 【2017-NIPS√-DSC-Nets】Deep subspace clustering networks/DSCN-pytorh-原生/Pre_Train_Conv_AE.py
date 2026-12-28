"""
卷积自编码器(ConvAE)预训练脚本

预训练目的：
    在执行子空间聚类之前，先训练一个卷积自编码器来学习数据的低维表示。
    预训练好的编码器和解码器权重可以迁移到DSC-Net中，作为初始权重，
    这样可以加速微调过程并提高聚类性能。

数据集：
    Extended YaleB数据集（YaleBCrop025.mat格式）
    - 38个类别（38个人），每个类别约64张图像
    - 图像尺寸：48x42灰度图像（非对称尺寸）
    - 总样本数：2414

网络结构：
    编码器：3层卷积（stride=2下采样），ReLU激活
        Input: 48x42x1
        Conv1: 5x5, 10 channels, stride=2 -> 24x21x10
        Conv2: 3x3, 20 channels, stride=2 -> 12x11x20
        Conv3: 3x3, 30 channels, stride=2 -> 6x6x30
    
    解码器：3层反卷积（stride=2上采样），ReLU激活，最后Sigmoid
        ConvTranspose1: 3x3, 20 channels, stride=2 -> 12x12x20
        ConvTranspose2: 3x3, 10 channels, stride=2 -> 24x24x10
        ConvTranspose3: 5x5, 1 channel, stride=2 -> 48x48x1
        F.interpolate: 调整到48x42（处理非对称尺寸）

训练方式：
    最小化重建损失（MSE），使用Adam优化器
"""

import torch
import torch.nn as nn
import numpy as np
import scipy.io as sio
from models import ConvAEPreTrain


def next_batch(data, _index_in_epoch, batch_size, _epochs_completed):
    """
    生成下一个批次的数据
    
    参数：
        data: 完整数据集，形状为 [num_samples, ...]
        _index_in_epoch: 当前epoch中的数据索引
        batch_size: 批次大小
        _epochs_completed: 已完成的epoch数
    
    返回：
        batch_data: 当前批次的数据，形状为 [batch_size, ...]
        _index_in_epoch: 更新后的索引
        _epochs_completed: 更新后的epoch数
    
    说明：
        当索引超过数据集大小后，会自动打乱数据并开始新的epoch
    """
    _num_examples = data.shape[0]
    start = _index_in_epoch
    _index_in_epoch += batch_size
    
    # 如果当前索引超过数据集大小，开始新的epoch
    if _index_in_epoch > _num_examples:
        _epochs_completed += 1
        
        # 打乱数据顺序
        perm = np.arange(_num_examples)
        np.random.shuffle(perm)
        data = data[perm]
        
        # 重置索引
        start = 0
        _index_in_epoch = batch_size
        
        # 确保批次大小不超过数据集大小
        assert batch_size <= _num_examples
    
    end = _index_in_epoch
    return data[start:end], _index_in_epoch, _epochs_completed


def train_face(Img, CAE, n_input, batch_size, device, model_path):
    """
    训练卷积自编码器
    
    参数：
        Img: 训练图像数据，形状为 [num_samples, height, width]
        CAE: ConvAEPreTrain模型实例
        n_input: 输入图像尺寸 [height, width]
        batch_size: 批次大小
        device: 计算设备（CPU或GPU）
        model_path: 模型保存路径
    
    说明：
        使用Adam优化器，最小化重建损失（MSE）
        每300次迭代显示一次损失
        每900次迭代保存一次模型
    """
    it = 0                 # 迭代计数器
    display_step = 300     # 显示间隔（迭代次数）
    save_step = 900        # 保存间隔（迭代次数）
    _index_in_epoch = 0    # 当前epoch中的索引
    _epochs = 0            # 已完成的epoch数
    
    # 初始化Adam优化器，学习率为1e-3
    optimizer = torch.optim.Adam(CAE.parameters(), lr=1e-3)
    
    # 无限循环训练（按Ctrl+C停止）
    while True:
        # 获取下一个批次的数据
        batch_x, _index_in_epoch, _epochs = next_batch(Img, _index_in_epoch, batch_size, _epochs)
        
        # 将数据重塑为PyTorch张量格式：[batch_size, channels, height, width]
        batch_x = np.reshape(batch_x, [batch_size, 1, n_input[0], n_input[1]]).astype(np.float32)
        batch_x = torch.from_numpy(batch_x).to(device)
        
        # 设置模型为训练模式
        CAE.train()
        
        # 清空梯度
        optimizer.zero_grad()
        
        # 计算重建损失（MSE）
        loss = CAE.compute_loss(batch_x)
        
        # 反向传播
        loss.backward()
        
        # 更新参数
        optimizer.step()
        
        # 更新迭代计数器
        it += 1
        
        # 计算平均损失（除以批次大小）
        avg_cost = loss.item() / batch_size
        
        # 在指定间隔显示训练进度
        if it % display_step == 0:
            print("轮次: %.1d" % _epochs)
            print("损失: %.8f" % avg_cost)
        
        # 在指定间隔保存模型
        if it % save_step == 0:
            torch.save(CAE.state_dict(), model_path)
            print("模型已保存到文件:", model_path)


def test_face(Img, CAE, n_input, device):
    """
    测试卷积自编码器的重建效果
    """
    # 选取第200到300张图像作为测试集
    batch_x_test = Img[200:300, :]   # 数据已在 [0,1] 范围
    
    batch_x_test = np.reshape(batch_x_test, [100, 1, n_input[0], n_input[1]]).astype(np.float32)
    batch_x_test = torch.from_numpy(batch_x_test).to(device)
    
    CAE.eval()
    with torch.no_grad():
        x_re = CAE(batch_x_test)
    
    import matplotlib.pyplot as plt
    # ========== 🆕 修复中文显示 ==========
    # 设置中文字体（Windows 系统推荐 SimHei 或 Microsoft YaHei）
    plt.rcParams['font.sans-serif'] = ['SimHei']  # 指定默认字体为黑体
    plt.rcParams['axes.unicode_minus'] = False    # 解决保存图像时负号 '-' 显示为方块的问题
    # ===================================
    plt.figure(figsize=(8, 12))
    for i in range(5):
        # 原图
        plt.subplot(5, 2, 2 * i + 1)
        # 数据范围改为 [0,1] 
        plt.imshow(batch_x_test[i, 0, :, :].cpu().numpy(), vmin=0, vmax=1, cmap="gray")
        plt.title("测试输入")
        plt.colorbar()
        
        # 重建图
        plt.subplot(5, 2, 2 * i + 2)
        plt.imshow(x_re[i, 0, :, :].cpu().numpy(), vmin=0, vmax=1, cmap="gray")
        plt.title("重建结果")
        plt.colorbar()
    
    plt.tight_layout()
    plt.show()


def main():
    """主函数：加载数据并开始预训练"""
    
    # ========== 1. 加载数据集 ==========
    # 加载YaleBCrop025.mat文件，这是Extended YaleB数据集的特殊格式
    data = sio.loadmat('Data/YaleBCrop025.mat')   # 请确认路径是否正确
    img = data['Y']  # 原始形状 [2016, 64, 38]  (2016 = 42*48)

    # 高效重排为 [2432, 2016] 然后再 reshape 为 [2432, 48, 42]
    # 注意顺序：先转置为 [38, 64, 2016]，再展平前两维
    I_flat = img.transpose(2, 1, 0).reshape(-1, 2016)   # shape: [2432, 2016]

    # 重塑为 48x42 图像（注意转置，使得宽48高42，以匹配模型）
    # 原数据是 42x48，我们想要 48x42，所以 reshape 后转置
    Img = I_flat.reshape(-1, 42, 48)           # 先得到 [2432, 42, 48]
    Img = np.transpose(Img, (0, 2, 1))         # 转为 [2432, 48, 42]

    # 生成标签：每个类别（38人）各有64张图像
    Label = np.repeat(np.arange(38), 64)       # shape: [2432]

    # 归一化到 [0,1]（如果原始像素范围是 0~255）
    if Img.max() > 1.0:
        Img = Img / 255.0

    # 打印验证信息（可选）
    print(f"图像数据形状: {Img.shape}")    # 应为 (2432, 48, 42)
    print(f"标签形状: {Label.shape}")      # 应为 (2432,)
    print(f"标签类别数: {len(np.unique(Label))}")  # 应为 38
    print(f"像素范围: [{Img.min():.3f}, {Img.max():.3f}]")  # 应为 [0, 1]
    
    # ========== 2. 设置网络参数 ==========
    n_input = [48, 42]      # 输入图像尺寸 [高度=48, 宽度=42]（非对称）
    kernel_size = [5, 3, 3] # 各层卷积核大小：第1层5x5，第2-3层3x3
    n_hidden = [10, 20, 30] # 各层隐藏通道数：第1层10，第2层20，第3层30
    
    # 批次大小设置为全部样本数（2414），即全批量训练
    batch_size = Img.shape[0]
    
    # ========== 3. 设置模型保存路径 ==========
    model_path = 'pretrain-model-EYaleB/model-102030-48x42-yaleb.pth'
    
    # ========== 4. 设置计算设备 ==========
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"使用设备: {device}")
    
    # ========== 5. 初始化模型 ==========
    CAE = ConvAEPreTrain(n_input=n_input,    # 输入尺寸
                         n_hidden=n_hidden,  # 隐藏通道数列表
                         kernel_size=kernel_size).to(device)  # 卷积核大小列表
    
    # ==========  5.5 检查并加载已有模型参数（继续训练） ==========
    import os
    if os.path.exists(model_path):
        print(f"发现已有模型文件: {model_path}")
        print("正在加载模型参数...")
        CAE.load_state_dict(torch.load(model_path, map_location=device))
        print("✅ 模型参数加载成功，将从当前权重继续训练。")
    else:
        print("未发现已有模型，开始从头训练。")
        
    # ========== 6. 开始训练 ==========
    # 调用训练函数，开始无限循环训练
    # 按Ctrl+C停止训练
    train_face(Img, CAE, n_input, batch_size, device, model_path)


if __name__ == '__main__':
    """程序入口"""
    main()