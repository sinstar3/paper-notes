import numpy as np


def TwoViewDataAdjust(View1Fea, View2Fea, ind, label):
    """
    从原始的三视图表征中调整部分两视图数据。
    移除缺少两个视图的实例（即只存在于View3中的实例）。
    
    参数:
        View1Fea (np.ndarray): 每行是View1中的一个实例
        View2Fea (np.ndarray): 每行是View2中的一个实例
        ind (np.ndarray): 指示矩阵，1表示存在，0表示缺失 (n x 2)
        label (np.ndarray): 真实聚类标签向量
        
    返回:
        Xpaired (np.ndarray): View1中同时拥有View2的实例
        Ypaired (np.ndarray): View2中同时拥有View1的实例
        Xsingle (np.ndarray): View1中不拥有View2的实例
        Ysingle (np.ndarray): View2中不拥有View1的实例
        NEWlabel (np.ndarray): 调整后的聚类标签向量（真实标签）
    """
    paired_mask = np.sum(ind, axis=1) == 2
    x_single_mask = (ind[:, 1] == 0) & (ind[:, 0] != 0)
    y_single_mask = (ind[:, 0] == 0) & (ind[:, 1] != 0)
    
    Xpaired = View1Fea[paired_mask, :]
    Ypaired = View2Fea[paired_mask, :]
    Xsingle = View1Fea[x_single_mask, :]
    Ysingle = View2Fea[y_single_mask, :]
    
    NEWlabel = label[np.concatenate([
        np.where(paired_mask)[0],
        np.where(x_single_mask)[0],
        np.where(y_single_mask)[0]
    ])]
    
    return Xpaired, Ypaired, Xsingle, Ysingle, NEWlabel


def gePartialData(View1Fea, View2Fea, pairPortion):
    """
    生成部分视图数据。
    
    参数:
        View1Fea (np.ndarray): 每行是View1中的一个样本
        View2Fea (np.ndarray): 每行是View2中的一个样本
        pairPortion (float): (0,1)区间内的标量 = 1-POR，成对样本的比例
        
    返回:
        Xpaired (np.ndarray): View1中拥有View2的样本
        Ypaired (np.ndarray): View2中拥有View1的样本
        Xsingle (np.ndarray): View1中不拥有View2的样本
        Ysingle (np.ndarray): View2中不拥有View1的样本
        assign (np.ndarray): nSmp x 2 指示矩阵（1=存在，0=缺失）
    """
    nSmp = View1Fea.shape[0]
    nPaired = int(np.floor(nSmp * pairPortion))
    nSingleView1 = int(np.ceil(0.5 * (nSmp - nPaired)))
    
    RANDnSmp = np.random.permutation(nSmp)
    paired = np.sort(RANDnSmp[:nPaired])
    singleView1 = np.sort(RANDnSmp[nPaired:nPaired + nSingleView1])
    singleView2 = np.sort(RANDnSmp[nPaired + nSingleView1:])
    
    Xpaired = View1Fea[paired, :]
    Ypaired = View2Fea[paired, :]
    Xsingle = View1Fea[singleView1, :]
    Ysingle = View2Fea[singleView2, :]
    
    assign = np.zeros((nSmp, 2))
    assign[paired, :] = 1
    assign[singleView1, 0] = 1
    assign[singleView2, 1] = 1
    
    return Xpaired, Ypaired, Xsingle, Ysingle, assign