#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
IMVC-CBG 聚类评估指标模块

包含以下评估指标函数：
1. contingency - 构建列联表
2. hungarian - 匈牙利算法
3. best_map - 最佳标签映射
4. mutual_info - 归一化互信息
5. compute_f - F-score、精确率、召回率
6. compute_nmi - NMI和熵
7. rand_index - 调整兰德指数
8. clustering_8_measure - 综合8种聚类指标
"""

import numpy as np
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import adjusted_rand_score


def contingency(Mem1, Mem2):
    """
    构建列联表（混淆矩阵）

    参数:
        Mem1: 第一个聚类标签向量
        Mem2: 第二个聚类标签向量

    返回:
        Cont: 列联表矩阵，形状为(max(Mem1), max(Mem2))
    """
    if len(Mem1) != len(Mem2):
        raise ValueError("两个标签向量长度必须相同")

    max1 = int(np.max(Mem1))
    max2 = int(np.max(Mem2))
    Cont = np.zeros((max1, max2))

    for i in range(len(Mem1)):
        Cont[int(Mem1[i]) - 1, int(Mem2[i]) - 1] += 1

    return Cont


def hungarian(A):
    """
    匈牙利算法求解最优指派问题

    参数:
        A: 成本矩阵 (n x n)

    返回:
        C: 最优分配向量，C[j] = i 表示第j列分配给第i行
        T: 最优成本值
    """
    n = A.shape[0]
    C = np.zeros(n, dtype=int)
    row_ind, col_ind = linear_sum_assignment(A)
    C[col_ind] = row_ind
    T = A[row_ind, col_ind].sum()
    return C, T


def best_map(L1, L2):
    """
    最佳标签映射 - 使用匈牙利算法对齐聚类标签

    将预测标签重新映射，使得与真实标签的匹配最优

    参数:
        L1: 真实标签向量
        L2: 预测标签向量

    返回:
        newL2: 对齐后的预测标签向量
    """
    L1 = L1.flatten()
    L2 = L2.flatten()

    if L1.shape != L2.shape:
        raise ValueError("两个标签向量长度必须相同")

    # 标签从1开始编号
    L1 = L1 - np.min(L1) + 1
    L2 = L2 - np.min(L2) + 1

    # 构建关联矩阵
    n_class = int(max(np.max(L1), np.max(L2)))
    G = np.zeros((n_class, n_class))

    for i in range(n_class):
        for j in range(n_class):
            G[i, j] = np.sum((L1 == i + 1) & (L2 == j + 1))

    # 使用匈牙利算法求解最优分配（最大化匹配）
    C, _ = hungarian(-G)

    # 应用映射
    newL2 = np.zeros_like(L2)
    for i in range(n_class):
        # linear_sum_assignment返回0-based索引，需要加1转换为1-based
        newL2[L2 == i + 1] = C[i] + 1

    return newL2


def mutual_info(L1, L2):
    """
    计算归一化互信息(NMI)

    NMI是衡量两个聚类结果一致性的指标，取值范围[0,1]

    参数:
        L1: 真实标签向量
        L2: 预测标签向量

    返回:
        MIhat: 归一化互信息值
    """
    L1 = L1.flatten()
    L2 = L2.flatten()

    # 确保标签从1开始
    L1 = L1 - np.min(L1) + 1
    L2 = L2 - np.min(L2) + 1

    Label = np.unique(L1)
    nClass = len(Label)
    Label2 = np.unique(L2)
    nClass2 = len(Label2)

    # MATLAB的smoothing逻辑：确保两个标签向量有相同数量的唯一标签
    if nClass2 < nClass:
        # 如果L2的类别数少于L1，用L1的标签填充
        L1 = np.concatenate([L1, Label])
        L2 = np.concatenate([L2, Label])
    elif nClass2 > nClass:
        # 如果L1的类别数少于L2，用L2的标签填充
        L1 = np.concatenate([L1, Label2])
        L2 = np.concatenate([L2, Label2])

    nClass = max(nClass, nClass2)

    # 构建联合分布矩阵
    G = np.zeros((nClass, nClass))

    for i in range(nClass):
        for j in range(nClass):
            G[i, j] = np.sum((L1 == Label[i]) & (L2 == Label[j]))

    sumG = np.sum(G)

    # 计算边缘分布
    P1 = np.sum(G, axis=1) / sumG  # P(c1)
    P2 = np.sum(G, axis=0) / sumG  # P(c2)

    # 计算熵
    H1 = np.sum(-P1 * np.log2(P1))
    H2 = np.sum(-P2 * np.log2(P2))

    # 计算联合分布和互信息
    P12 = G / sumG
    PPP = P12 / (P2[:, np.newaxis]) / (P1[np.newaxis, :])
    PPP[np.abs(PPP) < 1e-12] = 1

    MI = np.sum(P12 * np.log2(PPP))

    # 归一化
    if max(H1, H2) == 0:
        MIhat = 0
    else:
        MIhat = MI / max(H1, H2)

    return MIhat


def compute_f(Y, predY):
    """
    计算F-score（又称F1-score）、精确率和召回率

    基于配对的方式计算：考虑所有样本对是否被正确划分到同一簇或不同簇

    参数:
        Y: 真实标签向量
        predY: 预测标签向量

    返回:
        Fscore: F分数
        Precision: 精确率
        Recall: 召回率
    """
    Y = Y.flatten()
    predY = predY.flatten()

    # 获取唯一类别
    uY = np.unique(Y)
    nclass = len(uY)

    # 重新标记Y（确保从0开始连续）
    Y0 = np.zeros_like(Y)
    for i, u in enumerate(uY):
        Y0[Y == u] = i

    # 重新标记predY
    u_predY = np.unique(predY)
    pred_classnum = len(u_predY)
    predY0 = np.zeros_like(predY)
    for i, u in enumerate(u_predY):
        predY0[predY == u] = i

    # 配对计数
    tp = 0  # 真阳性：同一簇中同一类别
    fp = 0  # 假阳性：同一簇中不同类别
    fn = 0  # 假阴性：不同簇中同一类别

    # 遍历所有簇和类的组合
    for c in range(pred_classnum):
        pred_c = predY0 == c
        for c2 in range(nclass):
            true_c = Y0 == c2
            common = np.sum(pred_c & true_c)
            tp += common * (common - 1) // 2

            # 簇c中不同类c2的样本数
            diff_class_in_c = np.sum(pred_c) - common
            # 类c2中不同簇c的样本数
            diff_cluster_in_class = np.sum(true_c) - common
            # 假阳性：同一簇但不同类的配对数
            fp += common * diff_class_in_c
            # 假阴性：不同簇但同类的配对数
            fn += common * diff_cluster_in_class

    # 计算精确率和召回率
    if tp + fp == 0:
        Precision = 0
    else:
        Precision = tp / (tp + fp)

    if tp + fn == 0:
        Recall = 0
    else:
        Recall = tp / (tp + fn)

    if Precision + Recall == 0:
        Fscore = 0
    else:
        Fscore = 2 * Precision * Recall / (Precision + Recall)

    return Fscore, Precision, Recall


def compute_nmi(Y, predY):
    """
    计算归一化互信息和熵

    使用MATLAB compute_nmi的公式: 2*mi / (clust_ent + class_ent)

    参数:
        Y: 真实标签向量
        predY: 预测标签向量

    返回:
        nmi: 归一化互信息
        Entropy: 聚类熵
    """
    Y = Y.flatten()
    predY = predY.flatten()

    # 标签重新标记
    uY = np.unique(Y)
    nclass = len(uY)
    Y0 = np.zeros_like(Y)
    for i, u in enumerate(uY):
        Y0[Y == u] = i

    u_predY = np.unique(predY)
    ncluster = len(u_predY)
    predY0 = np.zeros_like(predY)
    for i, u in enumerate(u_predY):
        predY0[predY == u] = i

    N = len(Y)

    # 计算每个类和簇的大小
    D = np.zeros(nclass)
    for j in range(nclass):
        D[j] = np.sum(Y0 == j)

    B = np.zeros(ncluster)
    for i in range(ncluster):
        B[i] = np.sum(predY0 == i)

    # 计算互信息
    mi = 0
    A = np.zeros((ncluster, nclass))
    for i in range(ncluster):
        for j in range(nclass):
            A[i, j] = np.sum((predY0 == i) & (Y0 == j))
            if A[i, j] != 0:
                mi += A[i, j] / N * np.log2(N * A[i, j] / (B[i] * D[j]))

    # 计算类熵
    class_ent = 0
    for i in range(nclass):
        if D[i] > 0:
            class_ent += D[i] / N * np.log2(N / D[i])

    # 计算簇熵
    clust_ent = 0
    for i in range(ncluster):
        if B[i] > 0:
            clust_ent += B[i] / N * np.log2(N / B[i])

    # NMI: 2*mi / (clust_ent + class_ent)
    if (clust_ent + class_ent) == 0:
        nmi = 0
    else:
        nmi = 2 * mi / (clust_ent + class_ent)

    return nmi, clust_ent


def rand_index(c1, c2):
    """
    计算调整兰德指数(Adjusted Rand Index)

    调整兰德指数考虑到随机聚类的期望，取值范围[-1,1]，
    值为1表示完美匹配，值为0表示随机聚类

    参数:
        c1: 第一个聚类标签向量
        c2: 第二个聚类标签向量

    返回:
        AR: 调整兰德指数
        RI: 未调整的兰德指数
        MI: Mirkin指数
        HI: Hubert指数
    """
    c1 = c1.flatten()
    c2 = c2.flatten()

    if len(c1) != len(c2):
        raise ValueError("两个标签向量长度必须相同")

    # 构建列联表
    C = contingency(c1, c2)

    n = np.sum(C)
    nis = np.sum(np.sum(C, axis=1) ** 2)  # 行和的平方和
    njs = np.sum(np.sum(C, axis=0) ** 2)  # 列和的平方和

    t1 = n * (n - 1) // 2  # 总样本对数
    t2 = np.sum(C ** 2)     # 列联表元素平方和
    t3 = 0.5 * (nis + njs)

    # 期望指数（用于调整）
    nc = (n * (n ** 2 + 1) - (n + 1) * nis - (n + 1) * njs + 2 * (nis * njs) / n) / (2 * (n - 1))

    A = t1 + t2 - t3  # 一致对数
    D = -t2 + t3      # 不一致对数

    if t1 == nc:
        AR = 0  # 避免除零
    else:
        AR = (A - nc) / (t1 - nc)  # 调整兰德指数 - Hubert & Arabie 1985

    RI = A / t1          # Rand 1971 - 一致概率
    MI = D / t1          # Mirkin 1970 - 不一致概率
    HI = (A - D) / t1    # Hubert 1977 - 一致性度量

    return AR, RI, MI, HI


def clustering_8_measure(Y, predY):
    """
    计算8种聚类评估指标

    返回顺序: [ACC, NMI, Purity, Fscore, Precision, Recall, AR, Entropy]

    参数:
        Y: 真实标签向量
        predY: 预测标签向量

    返回:
        result: 包含8个指标的numpy数组
    """
    Y = Y.flatten()
    predY = predY.flatten()

    n = len(Y)

    # 标签标准化（确保从1开始连续编号）
    uY = np.unique(Y)
    nclass = len(uY)
    Y0 = np.zeros(n)
    for i, u in enumerate(uY):
        Y0[Y == u] = i + 1
    Y = Y0

    uY = np.unique(predY)
    nclass = len(uY)
    predY0 = np.zeros(n)
    for i, u in enumerate(uY):
        predY0[predY == u] = i + 1
    predY = predY0

    # ========== 1. Purity（纯度）==========
    predLidx = np.unique(predY)
    pred_classnum = len(predLidx)
    correnum = 0

    for ci in range(pred_classnum):
        incluster = Y[predY == predLidx[ci]]
        # 统计每个簇中的主要类别数量
        inclunub = np.bincount(incluster.astype(int), minlength=int(np.max(Y)) + 1)
        if len(inclunub) == 0:
            inclunub = np.array([0])
        correnum += np.max(inclunub)

    Purity = correnum / len(predY)

    # ========== 2. ACC（聚类准确率）==========
    # 使用匈牙利算法进行最佳标签映射
    res = best_map(Y, predY)
    ACC = np.sum(Y == res) / len(Y)

    # ========== 3. NMI（归一化互信息）==========
    MIhat = mutual_info(Y, res)

    # ========== 4-6. F-score, Precision, Recall ==========
    Fscore, Precision, Recall = compute_f(Y, predY)

    # ========== 7. NMI（另一种计算方式）和熵 ==========
    nmi, Entropy = compute_nmi(Y, predY)

    # ========== 8. AR（调整兰德指数）==========
    AR, _, _, _ = rand_index(Y, predY)

    result = np.array([ACC, nmi, Purity, Fscore, Precision, Recall, AR, Entropy])

    return result


def my_nmi_acc_with_mean(U, Y, numclass):
    """
    多次运行K-means并取最佳结果

    参数:
        U: 特征矩阵，形状为(n_samples, n_features)
        Y: 真实标签向量
        numclass: 聚类数目

    返回:
        resmax: 各指标的最大值
    """
    maxIter = 50

    # L2归一化
    U_normalized = U / np.sqrt(np.sum(U ** 2, axis=1, keepdims=True) + 1e-10)

    results = []
    for iter_i in range(maxIter):
        # 使用lite_kmeans进行聚类
        indx, _ = lite_kmeans(U_normalized, numclass, maxiter=100, replicates=1)
        indx = indx.reshape(-1)
        result = clustering_8_measure(Y, indx)
        results.append(result)

    results = np.array(results)
    resmax = np.max(results, axis=0)

    return resmax