import numpy as np
from getSim import getSim
from SpectralClustering import SpectralClustering


def APMC_2views(Xpaired, Ypaired, Xsingle, Ysingle, para):
    """
    实现论文中的算法1，用于两视图部分多视图聚类。
    
    参数:
        Xpaired (np.ndarray): View1中同时拥有View2的实例 (nPaired x d1)
        Ypaired (np.ndarray): View2中同时拥有View1的实例 (nPaired x d2)
        Xsingle (np.ndarray): View1中不拥有View2的实例 (nSingle1 x d1)
        Ysingle (np.ndarray): View2中不拥有View1的实例 (nSingle2 x d2)
        para (dict): 参数，包含:
            'c' - 聚类数
            'k' - 计算相似度的最近锚点数
            
    返回:
        scLabel (np.ndarray): 谱聚类得到的聚类标签向量
    """
    Z, S = getSim(Xpaired, Ypaired, Xsingle, Ysingle, para)
    
    para['type'] = 'fastEIG'
    scLabel = SpectralClustering(Z, S, para)
    
    return scLabel


def APMC_3views(V1, V2, V3, ind, label, para):
    """
    实现部分三视图数据的聚类。
    
    参数:
        V1 (np.ndarray): View1的实例（全零行表示缺失）
        V2 (np.ndarray): View2的实例（全零行表示缺失）
        V3 (np.ndarray): View3的实例（全零行表示缺失）
        ind (np.ndarray): 指示矩阵，1表示存在，0表示缺失 (n x 3)
        label (np.ndarray): 真实聚类标签向量
        para (dict): 参数，包含:
            'c' - 聚类数
            'k' - 计算相似度的最近锚点数
            
    返回:
        scLabel (np.ndarray): 谱聚类得到的聚类标签向量
        NEWlabel (np.ndarray): 调整后的聚类标签向量（真实标签）
    """
    n = ind.shape[0]
    
    idx = np.zeros((n, 7))
    idx[np.sum(ind, axis=1) == 3, 0] = 1
    idx[(np.sum(ind[:, :2], axis=1) == 2) & (np.sum(ind, axis=1) == 2), 1] = 1
    idx[(np.sum(ind[:, [0, 2]], axis=1) == 2) & (np.sum(ind, axis=1) == 2), 2] = 1
    idx[(np.sum(ind[:, 1:3], axis=1) == 2) & (np.sum(ind, axis=1) == 2), 3] = 1
    idx[(ind[:, 0] == 1) & (np.sum(ind, axis=1) == 1), 4] = 1
    idx[(ind[:, 1] == 1) & (np.sum(ind, axis=1) == 1), 5] = 1
    idx[(ind[:, 2] == 1) & (np.sum(ind, axis=1) == 1), 6] = 1
    
    dlen = np.zeros(7)
    for i in range(7):
        dlen[i] = np.sum(idx[:, i] == 1)
    
    idx1 = np.where(idx[:, 0] == 1)[0]
    idx2 = np.where(idx[:, 1] == 1)[0]
    idx3 = np.where(idx[:, 2] == 1)[0]
    idx4 = np.where(idx[:, 3] == 1)[0]
    idx5 = np.where(idx[:, 4] == 1)[0]
    idx6 = np.where(idx[:, 5] == 1)[0]
    idx7 = np.where(idx[:, 6] == 1)[0]
    
    m = int(np.sum(dlen))
    NEWlabel = label[np.concatenate([idx1, idx2, idx3, idx4, idx5, idx6, idx7])]
    
    Xpaired = V1[np.concatenate([idx1, idx2]), :]
    Ypaired = V2[np.concatenate([idx1, idx2]), :]
    Xsingle = V1[np.concatenate([idx3, idx5]), :]
    Ysingle = V2[np.concatenate([idx4, idx6]), :]
    _, S1 = getSim(Xpaired, Ypaired, Xsingle, Ysingle, para)
    
    m1 = S1.shape[0]
    dord1 = np.zeros((m1, 7))
    pnt = 0
    for j in [0, 1, 2, 4, 3, 5]:
        end = int(pnt + dlen[j])
        dord1[pnt:end, j] = 1
        pnt = end
    
    Xpaired = V1[np.concatenate([idx1, idx3]), :]
    Ypaired = V3[np.concatenate([idx1, idx3]), :]
    Xsingle = V1[np.concatenate([idx2, idx5]), :]
    Ysingle = V3[np.concatenate([idx4, idx7]), :]
    _, S2 = getSim(Xpaired, Ypaired, Xsingle, Ysingle, para)
    
    m2 = S2.shape[0]
    dord2 = np.zeros((m2, 7))
    pnt = 0
    for j in [0, 2, 1, 4, 3, 6]:
        end = int(pnt + dlen[j])
        dord2[pnt:end, j] = 1
        pnt = end
    
    Xpaired = V2[np.concatenate([idx1, idx4]), :]
    Ypaired = V3[np.concatenate([idx1, idx4]), :]
    Xsingle = V2[np.concatenate([idx2, idx6]), :]
    Ysingle = V3[np.concatenate([idx3, idx7]), :]
    _, S3 = getSim(Xpaired, Ypaired, Xsingle, Ysingle, para)
    
    m3 = S3.shape[0]
    dord3 = np.zeros((m3, 7))
    pnt = 0
    for j in [0, 3, 1, 5, 2, 6]:
        end = int(pnt + dlen[j])
        dord3[pnt:end, j] = 1
        pnt = end
    
    Stotal = np.zeros((m, m))
    t = np.zeros((m, m))
    pnt_x = 0
    
    for i in range(7):
        pnt_y = 0
        for j in range(7):
            len_i = int(dlen[i])
            len_j = int(dlen[j])
            
            if len_i == 0 or len_j == 0:
                pnt_y += len_j
                continue
            
            if i < 4:
                if j < 4:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S1[np.where(dord1[:, i] == 1)[0]][:, np.where(dord1[:, j] == 1)[0]] + \
                        S2[np.where(dord2[:, i] == 1)[0]][:, np.where(dord2[:, j] == 1)[0]] + \
                        S3[np.where(dord3[:, i] == 1)[0]][:, np.where(dord3[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 3
                elif j == 4:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S1[np.where(dord1[:, i] == 1)[0]][:, np.where(dord1[:, j] == 1)[0]] + \
                        S2[np.where(dord2[:, i] == 1)[0]][:, np.where(dord2[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 2
                elif j == 5:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S1[np.where(dord1[:, i] == 1)[0]][:, np.where(dord1[:, j] == 1)[0]] + \
                        S3[np.where(dord3[:, i] == 1)[0]][:, np.where(dord3[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 2
                elif j == 6:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S2[np.where(dord2[:, i] == 1)[0]][:, np.where(dord2[:, j] == 1)[0]] + \
                        S3[np.where(dord3[:, i] == 1)[0]][:, np.where(dord3[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 2
            elif i == 4:
                if j < 5:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S1[np.where(dord1[:, i] == 1)[0]][:, np.where(dord1[:, j] == 1)[0]] + \
                        S2[np.where(dord2[:, i] == 1)[0]][:, np.where(dord2[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 2
                elif j == 5:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S1[np.where(dord1[:, i] == 1)[0]][:, np.where(dord1[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 1
                elif j == 6:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S2[np.where(dord2[:, i] == 1)[0]][:, np.where(dord2[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 1
            elif i == 5:
                if j != 4 and j != 6:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S1[np.where(dord1[:, i] == 1)[0]][:, np.where(dord1[:, j] == 1)[0]] + \
                        S3[np.where(dord3[:, i] == 1)[0]][:, np.where(dord3[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 2
                elif j == 4:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S1[np.where(dord1[:, i] == 1)[0]][:, np.where(dord1[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 1
                elif j == 6:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S3[np.where(dord3[:, i] == 1)[0]][:, np.where(dord3[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 1
            elif i == 6:
                if j != 4 and j != 5:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S2[np.where(dord2[:, i] == 1)[0]][:, np.where(dord2[:, j] == 1)[0]] + \
                        S3[np.where(dord3[:, i] == 1)[0]][:, np.where(dord3[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 2
                elif j == 4:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S2[np.where(dord2[:, i] == 1)[0]][:, np.where(dord2[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 1
                elif j == 5:
                    Stotal[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = \
                        S3[np.where(dord3[:, i] == 1)[0]][:, np.where(dord3[:, j] == 1)[0]]
                    t[pnt_x:pnt_x+len_i, pnt_y:pnt_y+len_j] = 1
            
            pnt_y += len_j
        pnt_x += len_i
    
    t[t == 0] = 1
    Stotal = Stotal / t
    
    para['type'] = 'regular'
    scLabel = SpectralClustering(None, Stotal, para)
    
    return scLabel, NEWlabel