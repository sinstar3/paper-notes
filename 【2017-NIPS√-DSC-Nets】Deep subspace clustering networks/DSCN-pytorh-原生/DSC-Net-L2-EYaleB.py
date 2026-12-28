"""
深度子空间聚类网络(DSC-Net) - Extended YaleB数据集实验脚本

Extended YaleB数据集：
    - 38个类别（38个人），每个类别约64张图像
    - 图像尺寸：48x42灰度图像（非对称尺寸）
    - 总样本数：2414
    
    注意：这是一个非对称图像尺寸的数据集（48行，42列），
    编码器下采样后特征图会变成对称，解码器需要特殊处理
    才能精确还原原始尺寸（使用F.interpolate进行插值）。

实验流程：
    1. 加载数据集并预处理
    2. 初始化ConvAE模型（含自表达模块）
    3. 尝试加载预训练模型权重
    4. 微调阶段：联合优化重构损失、正则化损失和自表达损失
    5. 后处理：阈值处理系数矩阵，执行谱聚类
    6. 计算聚类准确率
"""

import torch
import numpy as np
import scipy.io as sio
from models import ConvAE, thrC, post_proC, err_rate


def main():
    """主函数：执行Extended YaleB数据集的子空间聚类实验"""
    
    # ========== 1. 加载数据集 ==========
    # 从MAT文件加载数据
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
    kernel_size = [3]       # 卷积核大小
    n_hidden = [30]         # 隐藏通道数
    
    # ========== 3. 设置实验参数 ==========
    num_class = 38          # 类别数量（38个人）
    num_sa = 64            # 每个类别的样本数
    batch_size_test = 2414  # 批处理大小（使用全部样本）
    
    ft_times = 30           # 微调迭代次数
    display_step = ft_times # 显示间隔（仅在最后一次迭代显示结果）
    alpha = 0.04            # 阈值比例（后处理阶段）
    learning_rate = 1e-3    # 学习率
    reg1 = 1.0              # 系数矩阵正则化权重
    reg2 = 100.0            # 自表达损失权重
    
    # ========== 4. 设置计算设备 ==========
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"使用设备: {device}")
    
    # ========== 5. 初始化模型 ==========
    # 注意：输入尺寸是非对称的[48, 42]，模型内部会自动处理尺寸问题
    CAE = ConvAE(n_input=n_input,          # 输入尺寸（非对称）
                 n_hidden=n_hidden,        # 隐藏通道数
                 reg_const1=reg1,          # 正则化系数
                 reg_const2=reg2,          # 自表达损失系数
                 kernel_size=kernel_size,  # 卷积核大小
                 batch_size=batch_size_test).to(device)  # 批处理大小并移动到设备
    
    # ========== 6. 初始化优化器 ==========
    optimizer = torch.optim.Adam(CAE.parameters(), lr=learning_rate)
    
    # ========== 7. 尝试加载预训练模型 ==========
    # 预训练模型使用了非对称尺寸处理的ConvAEPreTrain
    try:
        CAE.load_state_dict(torch.load('pretrain-model-EYaleB/model30.pth', map_location=device), strict=False)
        print("预训练模型已加载")
    except:
        print("未找到预训练模型，使用随机初始化")
    
    # ========== 8. 准备数据 ==========
    eyaleb_all_subjs = torch.from_numpy(Img).to(device)
    
    label_all_subjs = np.squeeze(Label)
    label_all_subjs = label_all_subjs - label_all_subjs.min() + 1
    
    # ========== 9. 微调阶段 ==========
    acc_ = []  # 存储每次评估的准确率
    
    for iter_ft in range(ft_times):
        CAE.train()
        optimizer.zero_grad()
        
        # 计算损失
        # 注意：对于非对称尺寸，重构损失计算会自动处理尺寸匹配
        loss, _, l1_cost, l2_cost = CAE.compute_loss(eyaleb_all_subjs)
        
        # 反向传播和参数更新
        loss.backward()
        optimizer.step()
        
        # 在指定间隔显示结果（仅最后一次迭代）
        if (iter_ft + 1) % display_step == 0:
            print("轮次: %.1d" % (iter_ft + 1), "损失: %.8f" % (l1_cost.item() / float(batch_size_test)))
            
            # ========== 10. 后处理与评估 ==========
            CAE.eval()
            
            # 获取系数矩阵
            C = CAE.get_coef()
            
            # 阈值处理
            C = thrC(C, alpha)
            
            # 谱聚类后处理
            # 参数：K=38类别, d=子空间维度=12, alpha=亲和矩阵幂次=8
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