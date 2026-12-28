#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
IMVC-CBG 主运行脚本

对应原始MATLAB项目中的run.m文件，用于执行完整的多视图聚类实验

CVPR 2022 - Highly-efficient Incomplete Large-scale Multi-view Clustering 
with Consensus Bipartite Graph
"""

import numpy as np
import os
import time
import sys

# 添加项目路径到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from imvc_cbg.core import findindex, missingalgo_qp, lite_kmeans
from imvc_cbg.metrics import clustering_8_measure
from imvc_cbg.utils import load_mat_data, load_incomplete_multiview_data, print_results


def run_single_dataset(datafile):
    """
    运行单个数据集的实验

    参数:
        datafile: 数据集文件路径

    返回:
        mean_results: 各指标的平均值
        std_results: 各指标的标准差
        runtime: 运行时间
    """
    print(f"\n加载数据集: {os.path.basename(datafile)}")

    # 加载数据
    data_dict = load_mat_data(datafile)
    data, index, gt = load_incomplete_multiview_data(data_dict)

    if gt is None:
        print("  警告: 未找到真实标签，跳过此数据集")
        return None, None, None

    # 获取类别数
    cls_num = len(np.unique(gt))
    k = cls_num

    print(f"  类别数: {cls_num}")
    print(f"  视图数: {len(data)}")
    print(f"  样本数: {data[0].shape[1]}")

    # 数据预处理
    start_time = time.time()
    X1, ind = findindex(data, index)
    data_prep_time = time.time() - start_time

    # 运行算法
    print("  运行IMVC-CBG算法...")
    start_time = time.time()

    # 调用主算法
    numanchor = k
    F, V, A, W, Z, iter_num, obj, alpha, ts = missingalgo_qp(
        X1, gt, k, numanchor, ind)

    # L2归一化
    F = F / np.sqrt(np.sum(F ** 2, axis=1, keepdims=True) + 1e-10)

    algo_time = time.time() - start_time

    print(f"  迭代次数: {iter_num}")
    print(f"  目标函数值: {obj[-1]:.6f}")

    # K-means聚类（多次运行取最佳）
    # MATLAB中每次kmeans调用执行replicates=20次内部重复
    # Python中使用sklearn的KMeans，n_init参数控制内部重复次数
    print("  运行K-means聚类...")
    MAXiter = 1000
    REPLIC = 20  # 外层重复次数

    results = []
    start_time = time.time()

    from sklearn.cluster import KMeans

    for rep in range(REPLIC):
        # 使用sklearn的KMeans，n_init=20模拟MATLAB的replicates参数
        # 注意：MATLAB内置kmeans默认使用'randa'随机初始化
        kmeans_model = KMeans(
            n_clusters=cls_num,
            max_iter=MAXiter,
            n_init=20,  # 内部重复次数，模拟MATLAB的replicates=REPlic
            random_state=rep,
            init='random'  # 使用随机初始化，模拟MATLAB的'randa'
        )
        pY = kmeans_model.fit_predict(F)

        # 计算评估指标
        res = clustering_8_measure(gt, pY)
        results.append(res)

    kmeans_time = time.time() - start_time

    results = np.array(results)
    mean_results = np.mean(results, axis=0)
    std_results = np.std(results, axis=0)

    # 总运行时间
    runtime = data_prep_time + algo_time + kmeans_time / REPLIC

    # 打印结果
    print("\n  评估结果:")
    print(f"    ACC: {mean_results[0]:.4f} (+/- {std_results[0]:.4f})")
    print(f"    NMI: {mean_results[1]:.4f} (+/- {std_results[1]:.4f})")
    print(f"    Purity: {mean_results[2]:.4f} (+/- {std_results[2]:.4f})")
    print(f"    运行时间: {runtime:.2f}秒")

    return mean_results, std_results, runtime


def run_experiment(datadir=None, dataname=None):
    """
    运行完整的多视图聚类实验

    参数:
        datadir: 数据集目录路径
        dataname: 数据集名称列表
    """
    print("=" * 70)
    print("IMVC-CBG: 不完整多视图聚类算法")
    print("CVPR 2022 - Python版本")
    print("=" * 70)

    # 默认配置
    if datadir is None:
        datadir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'datasets')

    if dataname is None:
        dataname = ['NGs']

    # 不同缺失率的配置
    numname = ['_Per0.1', '_Per0.2', '_Per0.3', '_Per0.4', '_Per0.5',
               '_Per0.6', '_Per0.7', '_Per0.8', '_Per0.9']

    # 检查数据集目录
    if not os.path.exists(datadir):
        print(f"错误: 数据集目录不存在: {datadir}")
        print("请确保数据集文件位于正确的目录中")
        return

    # 遍历所有数据集
    for dataset_name in dataname:
        print(f"\n{'=' * 70}")
        print(f"处理数据集: {dataset_name}")
        print(f"{'=' * 70}")

        # 遍历所有缺失率
        for missing_suffix in numname:
            datafile = os.path.join(datadir, dataset_name + missing_suffix + '.mat')

            if not os.path.exists(datafile):
                print(f"\n  文件不存在: {os.path.basename(datafile)}")
                continue

            mean_results, std_results, runtime = run_single_dataset(datafile)

            if mean_results is not None:
                # 保存结果
                result_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')
                os.makedirs(result_dir, exist_ok=True)

                result_file = os.path.join(result_dir, f"{dataset_name}{missing_suffix}_result.npy")
                np.save(result_file, {'mean': mean_results, 'std': std_results, 'runtime': runtime})
                print(f"  结果已保存到: {result_file}")

    print("\n" + "=" * 70)
    print("实验完成!")
    print("=" * 70)


def main():
    """
    主函数
    """
    import argparse

    parser = argparse.ArgumentParser(description='IMVC-CBG: 不完整多视图聚类算法')
    parser.add_argument('--datadir', type=str, default=None,
                        help='数据集目录路径')
    parser.add_argument('--dataset', type=str, default=None,
                        help='数据集名称（单个）')
    parser.add_argument('--datasets', type=str, nargs='+', default=None,
                        help='数据集名称列表')

    args = parser.parse_args()

    # 确定数据集列表
    if args.datasets is not None:
        dataname = args.datasets
    elif args.dataset is not None:
        dataname = [args.dataset]
    else:
        dataname = None

    # 运行实验
    run_experiment(datadir=args.datadir, dataname=dataname)


if __name__ == "__main__":
    main()