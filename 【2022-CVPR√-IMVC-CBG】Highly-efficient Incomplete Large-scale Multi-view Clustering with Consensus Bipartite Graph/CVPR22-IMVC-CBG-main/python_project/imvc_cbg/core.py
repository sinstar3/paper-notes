#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
IMVC-CBG 核心算法模块

包含以下核心算法函数：
1. eproj_simplex_new - 欧几里得投影到k-单纯形
2. construct_A - 构建缺失指示矩阵
3. normalize_data - L2归一化
4. findindex - 数据预处理
5. lite_kmeans - 轻量级K-means聚类
6. missingalgo_qp - 主算法：不完整多视图聚类
"""

import numpy as np
from scipy.linalg import svd
from scipy.sparse import csr_matrix


def eproj_simplex_new(v, k=1):
    """
    将向量v投影到k-单纯形上

    求解优化问题:
        min 1/2 ||x - v||^2
        s.t. x >= 0, sum(x) = k

    参数:
        v: 输入向量，形状为(n,)
        k: 单纯形参数，默认值为1

    返回:
        x: 投影后的向量，形状为(n,)
        ft: 迭代次数
    """
    n = len(v)
    ft = 1

    # 中心化处理：将向量平移使得均值为k/n
    v0 = v - np.mean(v) + k / n
    vmin = np.min(v0)

    if vmin < 0:
        # 需要进行迭代优化来找到最优的拉格朗日乘子
        f = 1
        lambda_m = 0
        while abs(f) > 1e-10:
            v1 = v0 - lambda_m
            posidx = v1 > 0
            npos = np.sum(posidx)

            if npos == 0:
                break

            # 梯度和函数值
            g = -npos
            f = np.sum(v1[posidx]) - k
            lambda_m = lambda_m - f / g
            ft = ft + 1

            # 防止迭代次数过多
            if ft > 100:
                x = np.maximum(v1, 0)
                return x, ft

        x = np.maximum(v1, 0)
    else:
        # 如果所有分量都非负，直接返回
        x = v0

    return x, ft


def construct_A(ind):
    """
    根据缺失索引构建视图缺失指示矩阵

    参数:
        ind: numpy数组，形状为(n_samples, n_views)
             ind[i,j] = 1 表示第i个样本在第j个视图有数据
             ind[i,j] = 0 表示第i个样本在第j个视图缺失

    返回:
        A: list of numpy数组，每个元素为一个视图的缺失指示向量
           形状为(n_samples,)
    """
    n, m = ind.shape
    A = []

    for i in range(m):
        # 找到该视图中存在数据的样本索引
        existsamples = np.where(ind[:, i] == 1)[0]
        Ai = np.zeros(n)
        Ai[existsamples] = 1
        A.append(Ai)

    return A


def normalize_data(X):
    """
    L2归一化数据（按列）

    对每个样本（列向量）进行L2归一化，使得||x||_2 = 1

    参数:
        X: 数据矩阵，形状为(n_features, n_samples)

    返回:
        ProcessData: 归一化后的数据矩阵，形状相同
    """
    n_features, n_samples = X.shape
    ProcessData = np.zeros_like(X)

    for i in range(n_samples):
        col_norm = np.linalg.norm(X[:, i])
        if col_norm < 1e-12:
            col_norm = 1e-12
        ProcessData[:, i] = X[:, i] / col_norm

    return ProcessData


def findindex(data, index):
    """
    数据预处理：处理缺失值并归一化

    该函数对多视图数据进行预处理，包括：
    1. 构建缺失指示矩阵
    2. 将缺失值填充为0
    3. 对每个视图的数据进行L2归一化

    参数:
        data: list of numpy数组，每个元素为一个视图的数据
              形状为(n_features_i, n_samples)
        index: list of numpy数组，每个元素为一个视图中存在数据的样本索引

    返回:
        X1: list of numpy数组，处理后的各视图数据
        ind: numpy数组，形状为(n_samples, n_views)，缺失指示矩阵
    """
    numofview = len(data)
    _, numofsample = data[0].shape

    X1 = [None] * numofview
    ind = np.zeros((numofsample, numofview))

    for i in range(numofview):
        d = data[i].shape[0]
        # 标记有数据的样本
        ind[index[i], i] = 1

        # 处理缺失值（设为0）
        origin = data[i].copy()
        origin[np.isnan(origin)] = 0

        # 归一化
        X1[i] = normalize_data(origin)

    return X1, ind


def lite_kmeans(X, k, maxiter=100, replicates=1, distance='sqeuclidean', random_state=None):
    """
    轻量级K-means聚类实现

    支持欧氏距离和余弦距离两种度量方式，支持多次重复运行以选择最优结果。

    参数:
        X: 数据矩阵，形状为(n_samples, n_features)
        k: 聚类数目
        maxiter: 最大迭代次数，默认100
        replicates: 重复运行次数，默认1
        distance: 距离度量，'sqeuclidean'（平方欧氏距离）或'cosine'（余弦距离）
        random_state: 随机种子，用于可重复性

    返回:
        label: 聚类标签，形状为(n_samples,)
        center: 聚类中心，形状为(k, n_features)
    """
    if random_state is not None:
        np.random.seed(random_state)

    n, p = X.shape
    best_label = None
    best_center = None
    best_sumd = np.inf

    for t in range(replicates):
        # 随机初始化中心点
        idx = np.random.choice(n, k, replace=False)
        center = X[idx, :].copy()

        last = np.zeros(n)
        label = np.ones(n)
        it = 0

        if distance == 'sqeuclidean':
            while np.any(label != last) and it < maxiter:
                last = label.copy()

                # 计算距离平方
                bb = np.sum(center ** 2, axis=1)
                ab = X @ center.T
                D = bb[np.newaxis, :] - 2 * ab

                # 分配样本到最近中心
                label = np.argmin(D, axis=1)

                # 处理空簇：将距离最远的样本分配到空簇
                ll = np.unique(label)
                if len(ll) < k:
                    missCluster = np.setdiff1d(np.arange(k), ll)
                    missNum = len(missCluster)

                    aa = np.sum(X ** 2, axis=1)
                    val = aa + np.min(D, axis=1)
                    idx = np.argsort(val, axis=0)[::-1]
                    label[idx[:missNum]] = missCluster

                # 更新聚类中心
                E = csr_matrix((np.ones(n), (np.arange(n), label)), shape=(n, k))
                center = (E.T @ X)
                if hasattr(center, 'toarray'):
                    center = center.toarray()
                sumE = np.array(E.sum(axis=0)).flatten()
                sumE[sumE == 0] = 1
                center = center / sumE[:, np.newaxis]

                it = it + 1

            # 计算最终距离用于选择最优结果
            if it >= maxiter:
                aa = np.sum(X ** 2, axis=1)
                bb = np.sum(center ** 2, axis=1)
                ab = X @ center.T
                D = aa[:, np.newaxis] + bb[np.newaxis, :] - 2 * ab
                D[D < 0] = 0
            else:
                aa = np.sum(X ** 2, axis=1)
                D = aa[:, np.newaxis] + D
                D[D < 0] = 0

            D = np.sqrt(D)
            sumD = np.sum([np.sum(D[label == j, j]) for j in range(k)])

            if best_label is None or sumD < best_sumd:
                best_label = label.copy()
                best_center = center.copy()
                best_sumd = sumD

        elif distance == 'cosine':
            while np.any(label != last) and it < maxiter:
                last = label.copy()

                # 计算余弦相似度
                W = X @ center.T
                label = np.argmax(W, axis=1)

                # 处理空簇
                ll = np.unique(label)
                if len(ll) < k:
                    missCluster = np.setdiff1d(np.arange(k), ll)
                    missNum = len(missCluster)
                    idx = np.argsort(np.max(W, axis=1))[:missNum]
                    label[idx] = missCluster

                # 更新聚类中心
                E = csr_matrix((np.ones(n), (np.arange(n), label)), shape=(n, k))
                center = (E.T @ X)
                if hasattr(center, 'toarray'):
                    center = center.toarray()
                sumE = np.array(E.sum(axis=0)).flatten()
                sumE[sumE == 0] = 1
                center = center / sumE[:, np.newaxis]

                # 归一化中心
                centernorm = np.sqrt(np.sum(center ** 2, axis=1))
                centernorm[centernorm < 1e-12] = 1
                center = center / centernorm[:, np.newaxis]

                it = it + 1

            # 计算余弦距离
            W = X @ center.T
            D = 1 - W
            sumD = np.sum([np.sum(D[label == j, j]) for j in range(k)])

            if best_label is None or sumD < best_sumd:
                best_label = label.copy()
                best_center = center.copy()
                best_sumd = sumD

    return best_label, best_center


def missingalgo_qp(X, Y, d, numanchor, ind):
    """
    不完整多视图聚类算法 - 交替优化主函数

    该算法通过交替优化以下变量来解决不完整多视图聚类问题：
    1. W_i: 各视图的投影矩阵
    2. A: 锚点权重矩阵
    3. Z: 锚点-样本关联矩阵（通过投影到单纯形约束）
    4. alpha: 各视图的权重

    参数:
        X: list of numpy数组，各视图数据，形状为(n_features_i, n_samples)
        Y: 真实标签向量，形状为(n_samples,)
        d: 锚点维度（即聚类数）
        numanchor: 锚点数量
        ind: 缺失指示矩阵，形状为(n_samples, n_views)

    返回:
        UU: 聚类指示矩阵，形状为(n_samples, numclass)
        V: 右奇异向量
        A: 锚点权重矩阵，形状为(d, numanchor)
        W: list of numpy数组，各视图投影矩阵
        Z: 锚点-样本关联矩阵，形状为(numanchor, n_samples)
        iter_num: 迭代次数
        obj: 目标函数值列表
        alpha: 各视图权重，形状为(numview,)
        ts: 迭代过程中每轮的聚类指示矩阵
    """
    maxIter = 50

    m = numanchor
    numclass = len(np.unique(Y))
    numview = len(X)
    numsample = len(Y)

    # 初始化变量
    W = [np.zeros((X[i].shape[0], d)) for i in range(numview)]
    A = np.zeros((d, m))
    Z = np.zeros((m, numsample))

    # 构建缺失索引指示矩阵
    missingindex = construct_A(ind)

    # 初始化Z：前m个样本作为锚点，初始化为单位矩阵
    # MATLAB: Z(:,1:m) = eye(m); 表示所有行，前m列
    Z[:, :m] = np.eye(m)

    # 初始化视角权重（均匀分布）
    alpha = np.ones(numview) / numview

    flag = 1
    iter_num = 0
    obj = []
    ts = []

    while flag:
        iter_num = iter_num + 1

        # Step 1: 优化W_i（各视图的投影矩阵）
        # 使用SVD分解求解正交Procrustes问题
        for iv in range(numview):
            C = X[iv] @ Z.T @ A.T
            U, _, V = svd(C, full_matrices=False)
            W[iv] = U @ V.T

        # Step 2: 优化A（锚点权重矩阵）
        # 同样使用SVD分解
        sumAlpha = 0
        part1 = np.zeros((d, m))
        for ia in range(numview):
            al2 = alpha[ia] ** 2
            sumAlpha = sumAlpha + al2
            part1 = part1 + al2 * (W[ia].T @ X[ia] @ Z.T)

        Unew, _, Vnew = svd(part1, full_matrices=False)
        A = Unew @ Vnew.T

        # Step 3: 优化Z（锚点-样本关联矩阵）
        # 通过投影到单纯形来求解
        # 注意：MATLAB中使用的是原始的ind矩阵，而非missingindex
        C1 = np.zeros(numsample)
        C2 = np.zeros((m, numsample))
        for a in range(numview):
            # MATLAB: C1 = C1 + alpha(a)^2*ind(:,a)'
            C1 = C1 + alpha[a] ** 2 * ind[:, a]
            C2 = C2 + alpha[a] ** 2 * (A.T @ W[a].T @ X[a])

        for ii in range(numsample):
            idx = np.arange(numanchor)
            # MATLAB: ut = C2(idx,ii)./C1(ii);
            # 注意：C1(ii)不应该为0，因为每个样本至少在一个视图中有数据
            ut = C2[idx, ii] / C1[ii]
            # MATLAB中ut是列向量，转置后传入: Z(idx,ii) = EProjSimplex_new(ut')
            # Python中一维数组无需转置
            Z[idx, ii], _ = eproj_simplex_new(ut, k=1)

        # SVD获取聚类指示
        UU, _, V = svd(Z.T, full_matrices=False)
        ts.append(UU[:, :numclass])

        # Step 4: 优化alpha（视角权重）
        # 根据各视图的重建误差自适应调整权重
        # MATLAB: Mfra = M.^-1; Q = 1/sum(Mfra); alpha = Q*Mfra;
        M = np.zeros(numview)
        for iv in range(numview):
            missing_mask = np.tile(missingindex[iv], (m, 1))
            diff = X[iv] - W[iv] @ A @ (Z * missing_mask)
            M[iv] = np.linalg.norm(diff, 'fro')

        # MATLAB风格的元素级倒数，无额外保护
        Mfra = 1.0 / M
        Q = 1.0 / np.sum(Mfra)
        alpha = Q * Mfra

        # 计算目标函数值
        term1 = 0
        for iv in range(numview):
            missing_mask = np.tile(missingindex[iv], (m, 1))
            diff = X[iv] - W[iv] @ A @ (Z * missing_mask)
            term1 = term1 + alpha[iv] ** 2 * np.linalg.norm(diff, 'fro') ** 2

        obj.append(term1)

        # 收敛判断
        if (iter_num > 1 and abs((obj[iter_num - 2] - obj[iter_num - 1]) / (obj[iter_num - 2] + 1e-10)) < 1e-3) or \
           iter_num > maxIter or \
           obj[iter_num - 1] < 1e-10:
            UU, _, V = svd(Z.T, full_matrices=False)
            UU = UU[:, :numclass]
            flag = 0

    return UU, V, A, W, Z, iter_num, obj, alpha, ts