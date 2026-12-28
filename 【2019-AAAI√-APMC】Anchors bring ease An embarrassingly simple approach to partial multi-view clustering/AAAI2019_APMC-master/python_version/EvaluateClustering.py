import numpy as np
from scipy.optimize import linear_sum_assignment


def EvaluateClustering(cLabel, gLabel):
    """
    评估聚类性能。
    
    参数:
        cLabel (np.ndarray): 聚类得到的标签向量
        gLabel (np.ndarray): 真实标签向量
        
    返回:
        ACC (float): 聚类准确率 ([0,1], 越大越好)
        NMI (float): 归一化互信息 ([0,1], 越大越好)
    """
    cLabel = cLabel.flatten()
    gLabel = gLabel.flatten()
    cLabel = bestMap(gLabel, cLabel)
    ACC = np.sum(cLabel == gLabel) / len(gLabel)
    NMI = nmi(gLabel, cLabel)
    return ACC, NMI


def bestMap(L1, L2):
    """
    对L2的标签进行排列，使其尽可能匹配L1。
    
    参数:
        L1 (np.ndarray): 真实标签
        L2 (np.ndarray): 需要映射的聚类标签
        
    返回:
        newL2 (np.ndarray): 映射后的标签
    """
    L1 = L1.flatten()
    L2 = L2.flatten()
    
    if L1.shape != L2.shape:
        raise ValueError('size(L1) must == size(L2)')
    
    Label1 = np.unique(L1)
    nClass1 = len(Label1)
    Label2 = np.unique(L2)
    nClass2 = len(Label2)
    nClass = max(nClass1, nClass2)
    
    G = np.zeros((nClass, nClass))
    for i in range(nClass1):
        for j in range(nClass2):
            G[i, j] = np.sum((L1 == Label1[i]) & (L2 == Label2[j]))
    
    row_ind, col_ind = linear_sum_assignment(-G)
    
    newL2 = np.zeros_like(L2)
    for i in range(nClass2):
        newL2[L2 == Label2[i]] = Label1[row_ind[col_ind == i]]
    
    return newL2


def nmi(x, y):
    """
    计算两个离散变量的归一化互信息。
    
    参数:
        x (np.ndarray): 第一个整数向量
        y (np.ndarray): 第二个整数向量
        
    返回:
        z (float): 归一化互信息 z=I(x,y)/sqrt(H(x)*H(y))
    """
    assert len(x) == len(y), 'x和y必须长度相同'
    n = len(x)
    
    x = x.flatten()
    y = y.flatten()
    
    l = min(np.min(x), np.min(y))
    x = x - l + 1
    y = y - l + 1
    
    k = max(np.max(x), np.max(y))
    
    Mx = np.zeros((n, k))
    My = np.zeros((n, k))
    Mx[np.arange(n), x.astype(int) - 1] = 1
    My[np.arange(n), y.astype(int) - 1] = 1
    
    Pxy = (Mx.T @ My) / n
    Pxy = Pxy[Pxy > 0]
    Hxy = -np.sum(Pxy * np.log2(Pxy))
    
    Px = np.mean(Mx, axis=0)
    Px = Px[Px > 0]
    Hx = -np.sum(Px * np.log2(Px))
    
    Py = np.mean(My, axis=0)
    Py = Py[Py > 0]
    Hy = -np.sum(Py * np.log2(Py))
    
    MI = Hx + Hy - Hxy
    z = np.sqrt((MI / Hx) * (MI / Hy)) if Hx > 0 and Hy > 0 else 0
    z = min(1.0, max(0.0, z))
    
    return z