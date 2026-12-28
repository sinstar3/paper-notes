"""
深度子空间聚类网络(DSC-Net) - COIL100数据集实验脚本

COIL100数据集：
    - 100个类别，每个类别72张图像
    - 图像尺寸：32x32灰度图像
    - 总样本数：7200

实验流程：
    1. 加载数据集并预处理
    2. 初始化ConvAE模型（含自表达模块）
    3. 尝试加载预训练模型权重
    4. 微调阶段：联合优化重构损失、正则化损失和自表达损失
    5. 后处理：阈值处理系数矩阵，执行谱聚类
    6. 计算聚类准确率

注意：与COIL20相比，COIL100有更多类别，因此需要调整超参数：
    - 正则化系数更小（30 vs 150）
    - 微调迭代次数更多（120 vs 30）
"""

import torch
import numpy as np
import scipy.io as sio
from models import ConvAE, thrC, post_proC, err_rate


def main():
    """主函数：执行COIL100数据集的子空间聚类实验"""
    
    # ========== 1. 加载数据集 ==========
    # 从MAT文件加载数据，包含特征矩阵'fea'和标签矩阵'gnd'
    data = sio.loadmat('Data/COIL100.mat')
    Img = data['fea']       # 图像特征，形状为 [7200, 1024]（32*32=1024）
    Label = data['gnd']     # 真实标签，形状为 [7200, 1]
    
    # 将图像数据重塑为PyTorch张量格式：[batch_size, channels, height, width]
    Img = np.reshape(Img, (Img.shape[0], 1, 32, 32)).astype(np.float32)
    
    # ========== 2. 设置网络参数 ==========
    n_input = [32, 32]      # 输入图像尺寸 [高度, 宽度]
    kernel_size = [5]       # 卷积核大小（单层网络，使用5x5卷积核）
    n_hidden = [50]         # 隐藏通道数（单层网络，更多通道以适应更复杂的数据）
    
    # ========== 3. 设置实验参数 ==========
    num_class = 100         # 类别数量（COIL100有100个类别）
    num_sa = 72             # 每个类别的样本数
    batch_size_test = num_sa * num_class  # 批处理大小（使用全部7200个样本）
    
    ft_times = 120          # 微调迭代次数（比COIL20更多，需要更长训练）
    display_step = ft_times # 显示间隔（仅在最后一次迭代显示结果）
    alpha = 0.04            # 阈值比例（后处理阶段）
    learning_rate = 1e-3    # 学习率
    reg1 = 1.0              # 系数矩阵正则化权重
    reg2 = 30.0             # 自表达损失权重（比COIL20小，因为类别更多）
    
    # ========== 4. 设置计算设备 ==========
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"使用设备: {device}")
    
    # ========== 5. 初始化模型 ==========
    # 注意：batch_size=7200，系数矩阵C的形状为 [7200, 7200]
    # 这会占用较大内存，建议使用GPU运行
    CAE = ConvAE(n_input=n_input,          # 输入尺寸
                 n_hidden=n_hidden,        # 隐藏通道数
                 reg_const1=reg1,          # 正则化系数
                 reg_const2=reg2,          # 自表达损失系数
                 kernel_size=kernel_size,  # 卷积核大小
                 batch_size=batch_size_test).to(device)  # 批处理大小并移动到设备
    
    # ========== 6. 初始化优化器 ==========
    optimizer = torch.optim.Adam(CAE.parameters(), lr=learning_rate)
    
    # ========== 7. 尝试加载预训练模型 ==========
    try:
        CAE.load_state_dict(torch.load('pretrain-model-COIL100/model50.pth', map_location=device), strict=False)
        print("预训练模型已加载")
    except:
        print("未找到预训练模型，使用随机初始化")
    
    # ========== 8. 准备数据 ==========
    coil100_all_subjs = torch.from_numpy(Img).to(device)
    
    label_all_subjs = np.squeeze(Label)
    label_all_subjs = label_all_subjs - label_all_subjs.min() + 1
    
    # ========== 9. 微调阶段 ==========
    acc_ = []  # 存储每次评估的准确率
    
    for iter_ft in range(ft_times):
        CAE.train()
        optimizer.zero_grad()
        
        # 计算损失
        loss, _, l1_cost, l2_cost = CAE.compute_loss(coil100_all_subjs)
        
        # 反向传播和参数更新
        loss.backward()
        optimizer.step()
        
        # 在指定间隔显示结果（仅最后一次迭代，且迭代次数>=50）
        # 早期迭代结果不稳定，从第50次开始评估
        if (iter_ft + 1) % display_step == 0 and (iter_ft + 1) >= 50:
            print("轮次: %.1d" % (iter_ft + 1), "损失: %.8f" % (l1_cost.item() / float(batch_size_test)))
            
            # ========== 10. 后处理与评估 ==========
            CAE.eval()
            
            # 获取系数矩阵
            C = CAE.get_coef()
            
            # 阈值处理
            C = thrC(C, alpha)
            
            # 谱聚类后处理
            # 参数：K=100类别, d=子空间维度=12, alpha=亲和矩阵幂次=8
            y_x, _ = post_proC(C, num_class, 12, 8)
            
            # 计算准确率
            missrate_x = err_rate(label_all_subjs, y_x)
            acc = 1 - missrate_x
            
            print("实验: %d" % 0, "准确率: %.4f" % acc)
            acc_.append(acc)
    
    # ========== 11. 统计结果 ==========
    acc_ = np.array(acc_)
    m = np.mean(acc_)
    me = np.median(acc_)
    
    print("平均值:", m)
    print("中位数:", me)
    print("所有准确率:", acc_)


if __name__ == '__main__':
    """程序入口"""
    main()