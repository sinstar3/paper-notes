"""
DSC-Net 自表达系数矩阵 (C) 评估模块

功能：
1. 绘制 C 矩阵的热力图
2. 使用 C 进行谱聚类并输出准确率
3. 打印 C 矩阵的值

用法：
    # 在 main.py 中通过 --evaluate_c 开关调用
    python main.py --dataset COIL20 --mode evaluate --evaluate_model finetune --evaluate_c
    
    # 或直接使用 eval_cmatrix 函数
    from eval_cmatrix import evaluate_c_matrix
    evaluate_c_matrix(model, dataset, config)
"""
import os
import numpy as np
import scipy.io as sio
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from models_lightning import thrC, post_proC, err_rate


def _get_labels(dataset):
    """
    从数据集中提取真实标签，并归一化为从 1 开始的连续整数
    
    参数：
        dataset: MatDataset 数据集对象（包含 .Label 属性）
    
    返回：
        labels: 归一化后的标签数组，形状 [n_samples]，从 1 开始
    """
    labels = np.squeeze(dataset.Label)
    labels = labels - labels.min() + 1
    return labels


def evaluate_c_matrix(model, dataset, config, save_prefix=None):
    """
    评估自表达系数矩阵 C
    
    流程：
    1. 从模型提取 C 矩阵
    2. 保存为 .mat 文件（如果指定 save_prefix）
    3. 绘制热力图
    4. 阈值处理 → 谱聚类 → 计算准确率
    5. 打印 C 矩阵
    
    参数：
        model: ConvAE 模型（已训练，包含 Coef 参数）
        dataset: MatDataset 数据集对象（包含 .Label 属性）
        config: 数据集配置字典，必须包含以下键：
                - alpha: 系数矩阵阈值比例
                - num_class: 类别数量
                - subspace_dim: 子空间维度 d
                - affinity_alpha: 亲和矩阵幂次
        save_prefix: 保存路径前缀（可选），用于保存 .mat 和 .png 文件
    
    返回：
        acc: 聚类准确率
    """
    # ========== 1. 提取 C 矩阵 ==========
    C = model.Coef.detach().cpu().numpy()  # [N, N]
    N = C.shape[0]
    print(f"\n{'='*60}")
    print(f"C 矩阵评估 — 大小: {N}×{N}")
    print(f"{'='*60}")

    # ========== 2. 保存为 .mat ==========
    if save_prefix:
        os.makedirs(os.path.dirname(save_prefix) if os.path.dirname(save_prefix) else '.', exist_ok=True)
        mat_path = f"{save_prefix}_C.mat"
        sio.savemat(mat_path, {'C': C, 'C_raw': C})
        print(f"C 矩阵已保存: {mat_path}")

    # ========== 3. 绘制热力图 ==========
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))

    # 原始 C 矩阵热力图
    im1 = axes[0].imshow(C, cmap='viridis', aspect='auto', interpolation='none')
    axes[0].set_title(f'C 矩阵热力图 (原始, {N}×{N})', fontsize=12)
    axes[0].set_xlabel('样本索引')
    axes[0].set_ylabel('样本索引')
    plt.colorbar(im1, ax=axes[0], fraction=0.046, pad=0.04)

    # 绝对值 C 矩阵热力图（更易观察结构）
    im2 = axes[1].imshow(np.abs(C), cmap='hot', aspect='auto', interpolation='none')
    axes[1].set_title(f'C 矩阵热力图 (绝对值, {N}×{N})', fontsize=12)
    axes[1].set_xlabel('样本索引')
    axes[1].set_ylabel('样本索引')
    plt.colorbar(im2, ax=axes[1], fraction=0.046, pad=0.04)

    plt.tight_layout()
    if save_prefix:
        heatmap_path = f"{save_prefix}_heatmap.png"
        plt.savefig(heatmap_path, dpi=150, bbox_inches='tight')
        print(f"C 矩阵热力图已保存: {heatmap_path}")
    plt.show()

    # ========== 4. 谱聚类 ==========
    labels = _get_labels(dataset)

    # 阈值处理
    C_thr = thrC(C, config['alpha'])
    if save_prefix:
        sio.savemat(f"{save_prefix}_C_thr.mat", {'C': C_thr})

    # 执行谱聚类后处理
    pred, L = post_proC(
        C_thr,
        config['num_class'],
        config['subspace_dim'],
        config['affinity_alpha'],
    )

    # 计算准确率
    missrate = err_rate(labels, pred)
    acc = 1 - missrate

    print(f"\n谱聚类结果:")
    print(f"  阈值比例 (alpha):       {config['alpha']}")
    print(f"  类别数:                 {config['num_class']}")
    print(f"  子空间维度 (d):         {config['subspace_dim']}")
    print(f"  亲和矩阵幂次 (alpha_a): {config['affinity_alpha']}")
    print(f"  错误率:                 {missrate:.6f}")
    print(f"  准确率:                 {acc:.6f}")

    # ========== 5. 打印 C 矩阵 ==========
    print(f"\nC 矩阵 ({N}×{N}):")
    print(f"  最小值: {C.min():.6e}")
    print(f"  最大值: {C.max():.6e}")
    print(f"  均值:   {C.mean():.6e}")
    print(f"  标准差: {C.std():.6e}")
    print(f"  非零元素数 (原始):  {np.count_nonzero(C):,} / {N*N:,}")
    print(f"  非零元素数 (阈值后): {np.count_nonzero(C_thr):,} / {N*N:,}")
    print(f"  稀疏度 (阈值后):     {1 - np.count_nonzero(C_thr) / (N*N):.4%}")
    print(f"\n完整 C 矩阵 (原始):")
    np.set_printoptions(precision=4, suppress=True, linewidth=160)
    print(C)
    np.set_printoptions(precision=8, suppress=False, linewidth=75)

    return acc