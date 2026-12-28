"""
预训练模型重构质量评估模块

提供可导入的评估函数，用于可视化预训练卷积自编码器的图像重构效果。
支持从 main.py 调用（--evaluate 参数），也可作为独立函数被其他脚本导入使用。

功能：
1. evaluate(): 对给定模型和数据集进行重构评估
2. eval_checkpoint(): 从检查点文件加载模型后直接评估
"""

import torch
import numpy as np
import random
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

# 配置matplotlib中文字体，解决Windows下中文不显示的问题
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示异常


def evaluate(model, dataset, device=None,
             num_samples=10, save_path=None):
    """
    评估预训练模型的重构质量，显示原始图像与重构图像的对比图
    
    从数据集中随机采样 num_samples 个样本，分别显示原始图像和模型重构图像，
    并计算平均重构损失（MSE）。图像大小会根据数据集实际尺寸自动适配。
    
    参数：
        model: 训练好的 ConvAE 模型（评估模式下）
        dataset: MatDataset 数据集对象（或任何支持 __getitem__ 返回
                 (image, label) 元组的数据集）
        device: torch 设备（自动检测 GPU/CPU，None 则自动选择）
        num_samples: 显示的样本数量（默认 10）
        save_path: 对比图保存路径（如 "reconstruction.png"），
                   None 则只显示不保存
    
    返回：
        avg_loss: 所有采样样本的平均重构损失（标量）
    """
    if device is None:
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    
    model = model.to(device)
    model.eval()  # 切换到评估模式（关闭 Dropout / BatchNorm 训练行为）
    
    # 从数据集获取图像尺寸，自动适配 figsize（解决不同数据集比例不当问题）
    sample_img, _ = dataset[0]
    img_h, img_w = sample_img.shape[1], sample_img.shape[2]  # [1, H, W]
    aspect = img_h / img_w  # 图像高宽比（如 32/32=1.0, 48/42≈1.14）
    
    n_total = len(dataset)
    # 使用 SystemRandom（基于 os.urandom）生成随机索引，不受 pl.seed_everything
    # 设置的固定种子影响，确保每次运行都随机展示不同样本
    sysrandom = random.SystemRandom()
    indices = sysrandom.sample(range(n_total), min(num_samples, n_total))
    total_loss = 0.0
    
    # 根据图像比例动态计算 figsize，确保每个子图的形状与原始图像一致
    width_per_subplot = 2.5
    fig_width = len(indices) * width_per_subplot
    fig_height = 2 * width_per_subplot * aspect  # 2行，每行高度=宽度×高宽比
    
    # 创建一个宽图，上排为原始图像，下排为重构图像
    fig, axes = plt.subplots(2, len(indices), figsize=(fig_width, fig_height))
    if len(indices) == 1:
        axes = axes.reshape(2, 1)  # 确保 axes 始终是 2D 数组
    
    with torch.no_grad():  # 推理时不计算梯度，节省显存和加速
        for col, idx in enumerate(indices):
            # 获取原始图像和标签
            img_tensor, label = dataset[idx]
            # img_tensor 形状: [1, height, width]
            x = img_tensor.unsqueeze(0).to(device)  # 添加 batch 维度: [1, 1, H, W]
            
            # 模型重构
            # 兼容两种模型输出格式：
            #   ConvAEPreTrain → 返回单个张量 x_r
            #   ConvAE         → 返回元组 (x_r, z, z_c)
            output = model(x)
            if isinstance(output, (tuple, list)):
                x_r = output[0]  # ConvAE 输出 (x_r, z, z_c)
            else:
                x_r = output     # ConvAEPreTrain 输出 x_r
            
            # 计算该样本的重构损失
            loss = 0.5 * torch.sum((x_r - x) ** 2).item()
            total_loss += loss
            
            # 转回 numpy 用于显示（去除 batch 和 channel 维度）
            original = img_tensor.squeeze().cpu().numpy()
            reconstructed = x_r.squeeze().cpu().numpy()
            
            # 上排：原始图像
            axes[0, col].imshow(original, cmap='gray')
            axes[0, col].set_title(f'原始 (标签={label})', fontsize=10)
            axes[0, col].axis('off')
            
            # 下排：重构图像
            axes[1, col].imshow(reconstructed, cmap='gray')
            axes[1, col].set_title(f'重构 (loss={loss:.2f})', fontsize=10)
            axes[1, col].axis('off')
    
    avg_loss = total_loss / len(indices)
    fig.suptitle(f'模型重构评估 — 平均重构损失: {avg_loss:.2f}',
                 fontsize=14)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"重构对比图已保存到: {save_path}")
    else:
        plt.show()
    
    plt.close(fig)
    return avg_loss


def eval_checkpoint(checkpoint_path, config, dataset, device=None,
                    num_samples=10, save_path=None, model_type='pretrain',
                    evaluate_c=False):
    """
    从检查点加载模型并评估重构质量
    
    便利函数：加载保存的检查点，然后调用 evaluate() 进行评估。
    支持预训练模型 (ConvAEPreTrain) 和微调模型 (ConvAE) 两种检查点。
    
    参数：
        checkpoint_path: Lightning 检查点文件路径（.pth 文件）
        config: 数据集配置字典，必须包含以下键：
                - n_input: 输入图像尺寸 [H, W]
                - kernel_size: 各层卷积核大小列表
                - n_hidden: 各层隐藏通道数列表
        dataset: MatDataset 数据集对象
        device: torch 设备（自动检测如果为 None）
        num_samples: 显示的样本数量
        save_path: 对比图保存路径
        model_type: 模型类型，'pretrain' 加载 ConvAEPreTrain，'finetune' 加载 ConvAE
        evaluate_c: 是否评估 C 矩阵（仅 model_type='finetune' 时生效）
                   会绘制热力图、谱聚类输出准确率、打印矩阵
    
    返回：
        avg_loss: 平均重构损失
    
    使用示例：
        >>> from evaluate_reconstruction import eval_checkpoint
        >>> config = get_dataset_config('EYaleB')
        >>> dataset = MatDataset(config['data_path'], 'EYaleB')
        >>> # 评估预训练模型
        >>> eval_checkpoint(
        ...     'pretrain-model-EYaleB/model_epoch=100.pth',
        ...     config, dataset, num_samples=8,
        ...     save_path='recon_pretrain.png'
        ... )
        >>> # 评估微调模型 + C 矩阵
        >>> eval_checkpoint(
        ...     'finetune-model-EYaleB/model.pth',
        ...     config, dataset, num_samples=8,
        ...     save_path='recon_finetune.png', model_type='finetune',
        ...     evaluate_c=True,
        ... )
    """
    if device is None:
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    
    if model_type == 'finetune':
        # 从检查点加载 ConvAE 模型（含自表达层）
        # 注意：检查点中的 Coef 参数在新模型初始化时尚不存在（需要在
        # set_dataset() 之后才创建），因此使用 strict=False 忽略不匹配的键。
        # 评估重构质量只需要编码器+解码器，Coef 不影响重构结果。
        from models_lightning import ConvAE
        model = ConvAE.load_from_checkpoint(
            checkpoint_path,
            n_input=config['n_input'],
            kernel_size=config['kernel_size'],
            n_hidden=config['n_hidden'],
            map_location=device,
            strict=False,
            weights_only=False,
        )
    else:
        # 默认：从检查点加载 ConvAEPreTrain 模型
        from models_lightning import ConvAEPreTrain
        model = ConvAEPreTrain.load_from_checkpoint(
            checkpoint_path,
            n_input=config['n_input'],
            kernel_size=config['kernel_size'],
            n_hidden=config['n_hidden'],
            map_location=device,
            strict=False,
            weights_only=False,
        )
    print(f"模型已加载: {checkpoint_path}")
    
    # 执行重构评估
    avg_loss = evaluate(
        model, dataset, device=device,
        num_samples=num_samples, save_path=save_path,
    )
    
    # ========== C 矩阵评估（仅微调模型） ==========
    if evaluate_c and model_type == 'finetune':
        from eval_cmatrix import evaluate_c_matrix
        
        print(f"\n{'#'*60}")
        print(f"#   C 矩阵评估")
        print(f"{'#'*60}")
        
        # 加载完整 ConvAE 模型（含 Coef 权重）
        # 重新加载 state_dict，先 set_dataset 创建 Coef 参数再加载权重
        ft_model = ConvAE.load_from_checkpoint(
            checkpoint_path,
            n_input=config['n_input'],
            kernel_size=config['kernel_size'],
            n_hidden=config['n_hidden'],
            map_location='cpu',
            strict=False,
            weights_only=False,
        )
        ft_model.set_dataset(
            dataset,
            num_class=config['num_class'],
            alpha=config['alpha'],
            subspace_dim=config['subspace_dim'],
            affinity_alpha=config['affinity_alpha'],
        )
        state = torch.load(checkpoint_path, map_location='cpu', weights_only=False)
        ft_model.load_state_dict(state['state_dict'], strict=False)
        
        # 保存前缀与检查点相同
        ckpt_base = checkpoint_path.rsplit('.', 1)[0]
        
        # 执行 C 矩阵评估
        evaluate_c_matrix(
            ft_model,
            dataset,
            config,
            save_prefix=ckpt_base,
        )
    
    return avg_loss