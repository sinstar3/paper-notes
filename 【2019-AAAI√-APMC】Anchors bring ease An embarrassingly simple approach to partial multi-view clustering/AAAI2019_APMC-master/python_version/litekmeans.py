import numpy as np
from scipy import sparse


def litekmeans(X, k, **kwargs):
    """
    K-means聚类，使用numpy矩阵运算加速。
    
    参数:
        X (np.ndarray): N-by-P数据矩阵，每行对应一个点
        k (int): 聚类数
        **kwargs: 可选参数:
            'distance' - 'sqeuclidean'（默认）或 'cosine'
            'start' - 'sample'（默认）, 'cluster', 或初始中心矩阵
            'maxiter' - 最大迭代次数，默认为100
            'replicates' - 重复次数，默认为1
            
    返回:
        label (np.ndarray): N-by-1聚类标签向量（1-based）
        center (np.ndarray): K-by-P聚类中心
        bCon (bool): 是否收敛
        sumD (np.ndarray): 1-by-K类内距离
        D (np.ndarray): N-by-K距离矩阵
    """
    n, p = X.shape
    
    distance = kwargs.get('distance', 'sqeuclidean')
    start = kwargs.get('start', 'sample')
    maxit = kwargs.get('maxiter', 100)
    reps = kwargs.get('replicates', 1)
    clustermaxit = kwargs.get('clustermaxiter', 10)
    
    distance = distance.lower()
    if distance not in ['sqeuclidean', 'cosine']:
        raise ValueError(f"未知距离类型: {distance}")
    
    center = None
    start_type = 'sample'
    
    if isinstance(start, str):
        start = start.lower()
        if start not in ['sample', 'cluster']:
            raise ValueError(f"未知初始化方法: {start}")
        start_type = start
    elif isinstance(start, np.ndarray):
        if start.shape[1] == p:
            center = start.copy()
        elif start.ndim == 1:
            center = X[start, :].copy()
        else:
            raise ValueError("初始中心矩阵必须与X有相同的列数")
        if k != center.shape[0]:
            raise ValueError("初始中心矩阵必须有K行")
        start_type = 'numeric'
        reps = 1
    else:
        raise ValueError("start必须是字符串或数值矩阵")
    
    if reps is None or center is not None:
        reps = 1
    
    bestlabel = None
    bestcenter = None
    bestsumD = np.inf
    bestD = None
    bCon = False
    
    for rep in range(reps):
        if start_type == 'sample':
            idx = np.random.permutation(n)[:k]
            center = X[idx, :].copy()
        elif start_type == 'cluster':
            if int(0.1 * n) >= 5 * k:
                subset_idx = np.random.permutation(n)[:int(0.1 * n)]
                Xsubset = X[subset_idx, :]
                _, center, _, _, _ = litekmeans(Xsubset, k, distance=distance, start='sample', 
                                                maxiter=clustermaxit, replicates=1)
            else:
                idx = np.random.permutation(n)[:k]
                center = X[idx, :].copy()
        
        last = np.zeros(n, dtype=int)
        label = np.ones(n, dtype=int)
        it = 0
        D = None
        
        if distance == 'sqeuclidean':
            while np.any(label != last) and it < maxit:
                last = label.copy()
                
                bb = np.sum(center ** 2, axis=1).reshape(1, -1)
                ab = X @ center.T
                D = bb - 2 * ab
                
                label = D.argmin(axis=1) + 1
                
                ll = np.unique(label)
                if len(ll) < k:
                    missCluster = np.setdiff1d(np.arange(1, k + 1), ll)
                    missNum = len(missCluster)
                    
                    aa = np.sum(X ** 2, axis=1)
                    val = D.min(axis=1)
                    val_full = aa + val
                    idx_sorted = np.argsort(val_full)[::-1]
                    label[idx_sorted[:missNum]] = missCluster
                
                E = sparse.csr_matrix((np.ones(n), (np.arange(n), label - 1)), shape=(n, k))
                E_sum = np.asarray(E.sum(axis=0)).ravel()
                E_sum[E_sum == 0] = 1
                center = np.asarray(E.T @ X) / E_sum[:, np.newaxis]
                
                it += 1
            
            if it < maxit:
                bCon = True
            
            aa = np.sum(X ** 2, axis=1).reshape(-1, 1)
            D_full = aa + D
            D_full[D_full < 0] = 0
            D_full = np.sqrt(D_full)
            
            sumD = np.zeros(k)
            for j in range(k):
                sumD[j] = np.sum(D_full[label == j + 1, j])
            
            if np.sum(sumD) < bestsumD:
                bestlabel = label.copy()
                bestcenter = center.copy()
                bestsumD = np.sum(sumD)
                bestD = D_full.copy()
        
        elif distance == 'cosine':
            while np.any(label != last) and it < maxit:
                last = label.copy()
                
                W = X @ center.T
                label = W.argmax(axis=1) + 1
                
                ll = np.unique(label)
                if len(ll) < k:
                    missCluster = np.setdiff1d(np.arange(1, k + 1), ll)
                    missNum = len(missCluster)
                    val = W.max(axis=1)
                    idx_sorted = np.argsort(val)
                    label[idx_sorted[:missNum]] = missCluster
                
                E = sparse.csr_matrix((np.ones(n), (np.arange(n), label - 1)), shape=(n, k))
                E_sum = np.asarray(E.sum(axis=0)).ravel()
                E_sum[E_sum == 0] = 1
                center = np.asarray(E.T @ X) / E_sum[:, np.newaxis]
                
                centernorm = np.sqrt(np.sum(center ** 2, axis=1))
                centernorm[centernorm == 0] = 1
                center = center / centernorm[:, np.newaxis]
                
                it += 1
            
            if it < maxit:
                bCon = True
            
            W = X @ center.T
            D_full = 1 - W
            
            sumD = np.zeros(k)
            for j in range(k):
                sumD[j] = np.sum(D_full[label == j + 1, j])
            
            if np.sum(sumD) < bestsumD:
                bestlabel = label.copy()
                bestcenter = center.copy()
                bestsumD = np.sum(sumD)
                bestD = D_full.copy()
    
    label = bestlabel
    center = bestcenter
    D = bestD
    sumD = np.zeros(k)
    for j in range(k):
        sumD[j] = np.sum(D[label == j + 1, j])
    
    return label, center, bCon, sumD, D