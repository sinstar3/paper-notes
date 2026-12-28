import numpy as np
from scipy.spatial.distance import cdist


def normcols(matin):
    """
    将矩阵的每一列归一化为单位L2范数。
    
    参数:
        matin (np.ndarray): 输入矩阵
        
    返回:
        np.ndarray: 每列L2范数为1的矩阵
    """
    l2norms = np.sqrt(np.sum(matin ** 2, axis=0))
    l2norms = np.atleast_1d(l2norms)
    l2norms[l2norms == 0] = np.finfo(float).eps
    matout = matin / l2norms[np.newaxis, :]
    return matout


def EuDist2(fea_a, fea_b=None, bSqrt=True):
    """
    高效计算欧几里得距离矩阵。
    
    参数:
        fea_a (np.ndarray): nSample_a * nFeature 矩阵
        fea_b (np.ndarray, 可选): nSample_b * nFeature 矩阵。
            如果为None，则计算fea_a与自身的距离。
        bSqrt (bool): 如果为True，返回欧几里得距离；
            如果为False，返回平方欧几里得距离。默认为True。
    
    返回:
        np.ndarray: nSample_a * nSample_b 距离矩阵
    """
    if fea_b is None:
        aa = np.sum(fea_a ** 2, axis=1, keepdims=True)
        ab = fea_a @ fea_a.T
        D = aa + aa.T - 2 * ab
    else:
        aa = np.sum(fea_a ** 2, axis=1, keepdims=True)
        bb = np.sum(fea_b ** 2, axis=1, keepdims=True)
        ab = fea_a @ fea_b.T
        D = aa + bb.T - 2 * ab
    
    D[D < 0] = 0
    
    if bSqrt:
        D = np.sqrt(D)
    
    return D