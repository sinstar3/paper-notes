import numpy as np
from utils import EuDist2


def getSim(Xpaired, Ypaired, Xsingle, Ysingle, para):
    """
    以无监督方式构建锚点图，并计算融合相似度矩阵。
    
    参数:
        Xpaired (np.ndarray): View1中同时拥有View2的实例 (nPaired x d1)
        Ypaired (np.ndarray): View2中同时拥有View1的实例 (nPaired x d2)
        Xsingle (np.ndarray): View1中不拥有View2的实例 (nSingle1 x d1)
        Ysingle (np.ndarray): View2中不拥有View1的实例 (nSingle2 x d2)
        para (dict): 参数，包含 'k' - 构建邻接图的近邻数
        
    返回:
        Z (np.ndarray): 实例到锚点的相似度矩阵 (nSmp x nPaired)
        S (np.ndarray): 实例到实例的相似度矩阵 (nSmp x nSmp)
    """
    nPaired = Xpaired.shape[0]
    nSingle1 = Xsingle.shape[0]
    nSingle2 = Ysingle.shape[0]
    nSmp = nPaired + nSingle1 + nSingle2
    
    k = para.get('k', nSmp)
    
    if k < 1 or k > nSmp:
        raise ValueError('参数k错误!')
    
    Z1 = withinSim(np.vstack([Xpaired, Xsingle]), Xpaired, k)
    Z2 = withinSim(np.vstack([Ypaired, Ysingle]), Ypaired, k)
    
    Z = np.vstack([
        0.5 * (Z1[:nPaired, :] + Z2[:nPaired, :]),
        Z1[nPaired:, :],
        Z2[nPaired:, :]
    ])
    
    col_sums = np.sum(Z, axis=0)
    col_sums[col_sums == 0] = np.finfo(float).eps
    S = Z @ np.diag(1.0 / col_sums) @ Z.T
    S = np.maximum(S, S.T)
    
    return Z, S


def withinSim(allSmp, anchor, k):
    """
    计算视图内相似度。
    
    参数:
        allSmp (np.ndarray): 每行是一个样本 (n x d)
        anchor (np.ndarray): 从allSmp中选择的锚点 (m x d)
        k (int): 近邻数
        
    返回:
        Z (np.ndarray): 实例到锚点的相似度矩阵 (n x m)
    """
    n = allSmp.shape[0]
    m = anchor.shape[0]
    
    Dist = EuDist2(allSmp, anchor, bSqrt=False)
    sigma = 1.0
    
    idx = np.argsort(Dist, axis=1)[:, :k]
    
    G = np.zeros((n, m))
    rows = np.repeat(np.arange(n), k)
    cols = idx.flatten()
    G[rows, cols] = 1.0
    
    Z = np.exp(-Dist / sigma) * G
    
    row_sums = np.sum(Z, axis=1, keepdims=True)
    row_sums[row_sums == 0] = np.finfo(float).eps
    Z = Z / row_sums
    
    Z[Z < 1e-10] = 0.0
    
    return Z