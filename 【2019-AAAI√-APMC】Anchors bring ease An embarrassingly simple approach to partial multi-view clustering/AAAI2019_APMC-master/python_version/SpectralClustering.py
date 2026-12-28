import numpy as np
from scipy.sparse.linalg import eigs
from utils import normcols
from litekmeans import litekmeans


def SpectralClustering(Z, S, para):
    """
    谱聚类。
    
    参数:
        Z (np.ndarray): 实例到锚点的相似度矩阵（可选）
        S (np.ndarray): 实例到实例的相似度矩阵
        para (dict): 参数，包含:
            'type' - 谱聚类类型:
                'regular': 常规谱聚类（默认）
                'fastSVD': 通过SVD加速，A=Z*Lambda^(-1/2)
                'fastEIG': 通过特征分解加速，R=A'*A
            'c' - 聚类数
            'k' - 计算相似度的最近锚点数
            
    返回:
        Label (np.ndarray): 谱聚类得到的聚类标签
    """
    n_clusters = para['c']
    method = para.get('type', 'regular')
    
    if method == 'fastSVD':
        col_sums = np.sum(Z, axis=0)
        col_sums[col_sums == 0] = np.finfo(float).eps
        A = Z @ np.diag(1.0 / np.sqrt(col_sums))
        U, _, _ = np.linalg.svd(A)
        F = U[:, :n_clusters]
    elif method == 'fastEIG':
        col_sums = np.sum(Z, axis=0)
        col_sums[col_sums == 0] = np.finfo(float).eps
        A = Z @ np.diag(1.0 / np.sqrt(col_sums))
        Theta, B = eigs(A.T @ A, k=n_clusters, which='LM')
        B = np.real(B)
        Theta = np.real(Theta)
        Theta[Theta < 1e-10] = 1e-10
        F = A @ B @ np.diag(1.0 / np.sqrt(Theta))
    else:
        S = 0.5 * (S + S.T)
        S = np.maximum(S, S.T)
        D = np.diag(np.sum(S, axis=1))
        L = D - S
        L = np.maximum(L, L.T)
        if L.shape[0] <= 1000:
            eigenvalues, eigenvectors = np.linalg.eig(L)
            eigenvalues = np.real(eigenvalues)
            eigenvectors = np.real(eigenvectors)
            idx = np.argsort(eigenvalues)[:n_clusters]
            F = eigenvectors[:, idx]
        else:
            F, _ = eigs(L, k=n_clusters, which='SM')
            F = np.real(F)
    
    if len(F.shape) == 1:
        F = F[:, np.newaxis]
    F = normcols(F.T).T
    
    label, _, _, _, _ = litekmeans(F, n_clusters, start='sample', maxiter=1000, replicates=20)
    
    return label