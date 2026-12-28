"""
求解器模块

包含两个主要功能：
1. SSC (Sparse Subspace Clustering) - 稀疏子空间聚类
"""

import warnings
from typing import Optional, Tuple

import numpy as np
import torch
from sklearn.exceptions import ConvergenceWarning

from solver.homotopy_solver import solve_homotopy

# 忽略收敛警告
warnings.filterwarnings("ignore", category=ConvergenceWarning)
# ==============================================================================
# SSC (Sparse Subspace Clustering) 模块
# ==============================================================================
def _nonzero_ratio(matrix: np.ndarray) -> float:
    """
    计算矩阵的非零比例
    
    Args:
        matrix: 输入矩阵
    
    Returns:
        非零元素比例
    """
    # 使用相对阈值，基于矩阵的最大值
    threshold = np.max(np.abs(matrix)) * 1e-6 if np.max(np.abs(matrix)) > 0 else 1e-6
    total_elements = matrix.size  # 总元素数
    non_zero_elements = np.sum(np.abs(matrix) > threshold)
    return non_zero_elements / total_elements

def SSC(
    data: torch.Tensor,
    gamma: float = 1e-1,
    tol: float = 2e-5,
    non_negative: bool = False,
    
) -> torch.Tensor:
    """
    基本的稀疏子空间聚类 (SSC) 实现。
    
    对每个数据点，使用其他数据点作为字典，计算稀疏编码，并对结果进行归一化。
    如果提供了锚点索引，则使用锚点作为字典，返回锚点表达矩阵。
    
    Args:
        data: 数据矩阵，形状 (N, d) torch tensor
        gamma: 正则化参数
        tol: 收敛 tolerance
        non_negative: 是否使用非负约束
    
    Returns:
        C: 归一化后的系数矩阵
            - 如果提供了锚点索引，形状 (m, N) torch tensor
            - 否则，形状 (N, N) torch tensor
    """
    # 准备数据
    
    device = data.device
    N, d = data.shape
    # 转置数据
    data_np = data.detach().cpu().numpy().T  # (d, N)
    # 确保使用双精度浮点数
    data_np = data_np.astype(np.float64)
        
    # 传统SSC，使用所有样本作为字典
    # 初始化系数矩阵
    C = np.zeros((N, N), dtype=np.float64)
            
    # 对每个数据点计算稀疏编码
    for i in range(N):
        # 构建字典（排除当前数据点）
        if i == 0:
            # 第一个样本，字典是剩余所有样本
            X = data_np[:, 1:].copy()  # (d, N-1)
        else:
            # 其他样本，字典是前后所有样本
            X = np.hstack([data_np[:, :i], data_np[:, i+1:]])  # (d, N-1)
                
        y = data_np[:, i].flatten()  # (d,)
                
        # 求解 L1 问题
        try:
            coef = solve_homotopy(X, y, gamma, max_iter=600, tol=tol, non_negative=non_negative)
        except Exception as e:
            # 静默处理错误，直接设置为零向量
            coef = np.zeros(X.shape[1], dtype=np.float64)
                
        if np.sum(np.abs(coef) < 1e-10) == len(coef):
            coef = np.zeros(len(coef), dtype=np.float64)
                
        # 填充系数矩阵（对角线为0）
        if i == 0:
            C[i, 1:] = coef
        else:
            C[i, :i] = coef[:i]
            C[i, i+1:] = coef[i:]
            
    # 对系数矩阵进行归一化
    col_norms = np.sqrt(np.sum(C ** 2, axis=0, keepdims=True))
    # 避免除以零
    col_norms[col_norms == 0] = 1
    C_normalized = C / col_norms
            
    # 确保矩阵对称
    C_normalized = (C_normalized + C_normalized.T) / 2
            
    # 计算非零比例
    non_zero_ratio = _nonzero_ratio(C_normalized)
    print(f"[SSC] 完成稀疏编码，非零比例={non_zero_ratio:.4f}")
        
    # 转换回float32输出
    return torch.tensor(C_normalized, dtype=torch.float32, device=device)