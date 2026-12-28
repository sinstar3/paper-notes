"""
深度子空间聚类网络(DSC-Net) - COIL20数据集实验脚本

COIL20数据集：
    - 20个类别，每个类别72张图像
    - 图像尺寸：32x32灰度图像
    - 总样本数：1440

实验流程：
    1. 加载数据集并预处理
    2. 初始化ConvAE模型（含自表达模块）
    3. 尝试加载预训练模型权重
    4. 微调阶段：联合优化重构损失、正则化损失和自表达损失
    5. 后处理：阈值处理系数矩阵，执行谱聚类
    6. 计算聚类准确率
"""

import torch
import torch.nn as nn
import numpy as np
import scipy.io as sio
from models import ConvAE, thrC, post_proC, err_rate


def main():
    """主函数：执行COIL20数据集的子空间聚类实验"""
    
    # ========== 1. 加载数据集 ==========
    # 从MAT文件加载数据，包含特征矩阵'fea'和标签矩阵'gnd'
    data = sio.loadmat('Data/COIL20.mat')
    Img = data['fea']       # 图像特征，形状为 [1440, 1024]（32*32=1024）
    Label = data['gnd']     # 真实标签，形状为 [1440, 1]
    
    # 将图像数据重塑为PyTorch张量格式：[batch_size, channels, height, width]
    # 注意：原始数据是展平的，需要恢复为32x32的图像
    Img = np.reshape(Img, (Img.shape[0], 1, 32, 32)).astype(np.float32)
    
    # ========== 2. 设置网络参数 ==========
    n_input = [32, 32]      # 输入图像尺寸 [高度, 宽度]
    kernel_size = [3]       # 卷积核大小（单层网络）
    n_hidden = [15]         # 隐藏通道数（单层网络）
    
    # ========== 3. 设置实验参数 ==========
    num_class = 20          # 类别数量
    num_sa = 72             # 每个类别的样本数
    batch_size_test = num_sa * num_class  # 批处理大小（使用全部样本）
    
    ft_times = 15           # 微调迭代次数
    display_step = ft_times # 显示间隔（仅在最后一次迭代显示结果）
    alpha = 0.04            # 阈值比例（后处理阶段）
    learning_rate = 1e-3    # 学习率
    reg1 = 1.0              # 系数矩阵正则化权重
    reg2 = 150.0            # 自表达损失权重
    
    # ========== 4. 设置计算设备 ==========
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"使用设备: {device}")
    
    # ========== 5. 初始化模型 ==========
    CAE = ConvAE(n_input=n_input,          # 输入尺寸
                 n_hidden=n_hidden,        # 隐藏通道数
                 reg_const1=reg1,          # 正则化系数
                 reg_const2=reg2,          # 自表达损失系数
                 kernel_size=kernel_size,  # 卷积核大小
                 batch_size=batch_size_test).to(device)  # 批处理大小并移动到设备
    
    # ========== 6. 初始化优化器 ==========
    # 使用Adam优化器，学习率为1e-3
    optimizer = torch.optim.Adam(CAE.parameters(), lr=learning_rate)
    
    # ========== 7. 尝试加载预训练模型 ==========
    # 预训练模型仅包含编码器和解码器的权重，不包含系数矩阵
    try:
        CAE.load_state_dict(torch.load('pretrain-model-COIL20/model.pth', map_location=device), strict=False)
        print("预训练模型已加载")
    except:
        # 如果找不到预训练模型，使用随机初始化
        print("未找到预训练模型，使用随机初始化")
    
    # ========== 8. 准备数据 ==========
    # 将图像数据转换为PyTorch张量并移动到设备
    coil20_all_subjs = torch.from_numpy(Img).to(device)
    
    # 处理标签：展平并归一化到1~num_class
    label_all_subjs = np.squeeze(Label)
    label_all_subjs = label_all_subjs - label_all_subjs.min() + 1
    
    # ========== 9. 微调阶段 ==========
    acc_ = []  # 存储每次评估的准确率
    
    for iter_ft in range(ft_times):
        # 设置模型为训练模式
        CAE.train()
        
        # 清空梯度
        optimizer.zero_grad()
        
        # 计算损失：总损失、重构损失、正则化损失、自表达损失
        loss, _, l1_cost, l2_cost = CAE.compute_loss(coil20_all_subjs)
        
        # 反向传播
        loss.backward()
        
        # 更新参数
        optimizer.step()
        
        # 在指定间隔显示结果（仅最后一次迭代）
        if (iter_ft + 1) % display_step == 0:
            # 打印当前迭代信息
            print("轮次: %.1d" % (iter_ft + 1), "损失: %.8f" % (l1_cost.item() / float(batch_size_test)))
            
            # ========== 10. 后处理与评估 ==========
            # 设置模型为评估模式
            CAE.eval()
            
            # 获取当前的自表达系数矩阵
            C = CAE.get_coef()
            
            # 阈值处理：保留重要的系数，稀疏化系数矩阵
            C = thrC(C, alpha)
            
            # 谱聚类后处理：从系数矩阵构建亲和矩阵并执行谱聚类
            # 参数：K=类别数, d=子空间维度=12, alpha=亲和矩阵幂次=8
            y_x, _ = post_proC(C, num_class, 12, 8)
            
            # 计算错误率并转换为准确率
            missrate_x = err_rate(label_all_subjs, y_x)
            acc = 1 - missrate_x
            
            # 打印结果
            print("实验: %d" % 0, "准确率: %.4f" % acc)
            acc_.append(acc)
    
    # ========== 11. 统计结果 ==========
    acc_ = np.array(acc_)
    m = np.mean(acc_)       # 平均准确率
    me = np.median(acc_)    # 中位数准确率
    
    print("平均值:", m)
    print("中位数:", me)
    print("所有准确率:", acc_)


if __name__ == '__main__':
    """程序入口"""
    main()