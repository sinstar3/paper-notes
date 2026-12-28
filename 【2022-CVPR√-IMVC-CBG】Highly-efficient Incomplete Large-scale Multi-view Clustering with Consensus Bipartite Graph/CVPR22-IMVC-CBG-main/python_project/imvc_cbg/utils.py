#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
IMVC-CBG 工具函数模块

包含数据加载、结果保存等辅助功能
"""

import numpy as np
import os
import pickle


def load_mat_data(filepath):
    """
    加载MATLAB格式的.mat数据文件

    参数:
        filepath: .mat文件路径

    返回:
        data: 数据字典，包含所有变量
    """
    try:
        from scipy.io import loadmat
    except ImportError:
        raise ImportError("需要安装scipy来加载.mat文件")

    return loadmat(filepath)


def load_incomplete_multiview_data(data_dict):
    """
    从.mat数据字典中提取不完整多视图数据

    MATLAB .mat文件通常包含以下结构：
    - data: cell数组，shape为(num_view, 1)，每个元素为(特征维度, 样本数)的矩阵
    - index: cell数组，shape为(1, num_view)或(num_view, 1)，每个元素为存在数据的样本索引
    - truelabel: cell数组，shape为(num_view, 1)或(1, num_view)，每个元素为标签向量

    参数:
        data_dict: 从.mat文件加载的数据字典

    返回:
        data: list of numpy数组，各视图数据，形状为(n_features, n_samples)
        index: list of numpy数组，各视图中存在数据的样本索引（从0开始的索引）
        truelabel: 真实标签向量，形状为(n_samples,)
    """
    data = []
    index = []
    truelabel = None

    # 处理data字段
    # MATLAB cell数组通常shape为(num_view, 1)
    if 'data' in data_dict:
        data_cell = data_dict['data']
        num_view = data_cell.shape[0]
        for i in range(num_view):
            inner_data = data_cell[i, 0]
            if hasattr(inner_data, 'shape'):
                data.append(inner_data)
            else:
                data.append(np.array(inner_data))

    # 处理index字段
    # MATLAB index cell数组shape可能为(1, num_view)或(num_view, 1)
    if 'index' in data_dict:
        index_cell = data_dict['index']
        # 根据shape确定遍历方向
        if index_cell.shape[0] > index_cell.shape[1]:
            # 纵向排列: (num_view, 1)
            num_view = index_cell.shape[0]
            for i in range(num_view):
                inner_idx = index_cell[i, 0]
                if hasattr(inner_idx, 'flatten'):
                    # MATLAB索引从1开始，转换为Python的0-based索引
                    idx = inner_idx.flatten() - 1
                    index.append(idx.astype(int))
                else:
                    index.append(np.array([inner_idx - 1], dtype=int))
        else:
            # 横向排列: (1, num_view)
            num_view = index_cell.shape[1]
            for i in range(num_view):
                inner_idx = index_cell[0, i]
                if hasattr(inner_idx, 'flatten'):
                    idx = inner_idx.flatten() - 1
                    index.append(idx.astype(int))
                else:
                    index.append(np.array([inner_idx - 1], dtype=int))

    # 处理truelabel字段
    # MATLAB truelabel cell数组通常shape为(num_view, 1)，每个视图有相同的标签
    if 'truelabel' in data_dict:
        raw_label = data_dict['truelabel']
        # 提取第一个视图的标签（所有视图标签相同）
        if raw_label.shape[0] > raw_label.shape[1]:
            # 纵向排列
            inner_label = raw_label[0, 0]
        else:
            # 横向排列
            inner_label = raw_label[0, 0]

        if hasattr(inner_label, 'flatten'):
            truelabel = inner_label.flatten()
        else:
            truelabel = np.array([inner_label])

        # 确保标签是数值类型
        truelabel = truelabel.astype(int)

    elif 'label' in data_dict:
        raw_label = data_dict['label']
        if raw_label.shape[0] > raw_label.shape[1]:
            inner_label = raw_label[0, 0]
        else:
            inner_label = raw_label[0, 0]

        if hasattr(inner_label, 'flatten'):
            truelabel = inner_label.flatten()
        else:
            truelabel = np.array([inner_label])

        truelabel = truelabel.astype(int)

    return data, index, truelabel


def save_results(results, filepath):
    """
    保存实验结果到文件

    参数:
        results: 结果字典或数组
        filepath: 输出文件路径
    """
    dir_path = os.path.dirname(filepath)
    if dir_path and not os.path.exists(dir_path):
        os.makedirs(dir_path)

    with open(filepath, 'wb') as f:
        pickle.dump(results, f)


def load_results(filepath):
    """
    加载保存的实验结果

    参数:
        filepath: 结果文件路径

    返回:
        results: 结果字典或数组
    """
    with open(filepath, 'rb') as f:
        return pickle.load(f)


def print_results(results, metrics=None):
    """
    格式化打印实验结果

    参数:
        results: 结果数组，形状为(n_runs, n_metrics)或(n_metrics,)
        metrics: 指标名称列表
    """
    if metrics is None:
        metrics = ['ACC', 'NMI', 'Purity', 'F-score', 'Precision', 'Recall', 'AR', 'Entropy']

    if results.ndim == 1:
        results = results.reshape(1, -1)

    mean_results = np.mean(results, axis=0)
    std_results = np.std(results, axis=0)

    print("\n" + "=" * 70)
    print("聚类评估结果")
    print("=" * 70)
    print(f"{'指标':<15} {'平均值':>12} {'标准差':>12}")
    print("-" * 70)

    for i, metric in enumerate(metrics):
        print(f"{metric:<15} {mean_results[i]:>12.4f} {std_results[i]:>12.4f}")

    print("=" * 70)

    return mean_results, std_results


def generate_partial_data(data, missing_ratio=0.5, random_state=None):
    """
    生成部分缺失的多视图数据

    参数:
        data: list of numpy数组，完整的多视图数据
        missing_ratio: 缺失比例，范围[0, 1]
        random_state: 随机种子

    返回:
        partial_data: list of numpy数组，部分缺失的数据
        index: list of numpy数组，各视图中存在数据的样本索引
    """
    if random_state is not None:
        np.random.seed(random_state)

    num_view = len(data)
    _, num_sample = data[0].shape

    partial_data = []
    index = []

    for v in range(num_view):
        # 随机选择保留的样本
        keep_mask = np.random.rand(num_sample) > missing_ratio
        keep_idx = np.where(keep_mask)[0]

        # 创建部分数据（缺失值设为NaN）
        pd = data[v].copy()
        pd[:, ~keep_mask] = np.nan

        partial_data.append(pd)
        index.append(keep_idx)

    return partial_data, index