"""通用聚类评估；ACC/F1/混淆矩阵先统一做匈牙利标签匹配。"""
import numpy as np
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import (normalized_mutual_info_score, adjusted_rand_score,
                             f1_score, precision_score, recall_score, confusion_matrix)


def all_metrics(y_true, y_pred):
    """输入不被修改；F1 为宏平均，支持非连续编号和类别数不相等。"""
    truth = np.asarray(y_true).reshape(-1)
    pred = np.asarray(y_pred).reshape(-1)
    if not len(truth) or truth.shape != pred.shape:
        raise ValueError("标签必须非空且样本数相同")
    classes, true_ids = np.unique(truth, return_inverse=True)
    pred_classes, pred_ids = np.unique(pred, return_inverse=True)
    size = max(len(classes), len(pred_classes))
    counts = np.zeros((size, size), dtype=np.int64)
    np.add.at(counts, (pred_ids, true_ids), 1)
    rows, cols = linear_sum_assignment(-counts)
    mapping = np.empty(size, dtype=np.int64)
    mapping[rows] = cols
    matched = mapping[pred_ids]
    ids = np.arange(size)
    # 多出的预测簇保留为独立未匹配类别，避免丢弃错误样本。
    axes = classes if size == len(classes) else np.array(
        list(classes.astype(str)) + [f"unmatched_{i}" for i in range(len(classes), size)])
    # 配对聚类指标：同簇样本对的 TP/预测对数/真实对数，不依赖标签匹配。
    pair_count = lambda values: int(np.sum(values * (values - 1) // 2))
    true_pairs = pair_count(counts.sum(axis=0))
    predicted_pairs = pair_count(counts.sum(axis=1))
    shared_pairs = pair_count(counts)
    pair_precision = shared_pairs / predicted_pairs if predicted_pairs else 1.0
    pair_recall = shared_pairs / true_pairs if true_pairs else 1.0
    pair_f1 = (2 * pair_precision * pair_recall / (pair_precision + pair_recall)
               if pair_precision + pair_recall else 0.0)
    return {
        'F1_pairwise': pair_f1, 'precision_pairwise': pair_precision,
        'recall_pairwise': pair_recall,
        'ACC': float(np.mean(true_ids == matched)),
        'NMI': normalized_mutual_info_score(true_ids, pred_ids, average_method='arithmetic'),
        'ARI': adjusted_rand_score(true_ids, pred_ids),
        'F1': f1_score(true_ids, matched, labels=ids, average='macro', zero_division=0),
        'precision': precision_score(true_ids, matched, labels=ids, average='macro', zero_division=0),
        'recall': recall_score(true_ids, matched, labels=ids, average='macro', zero_division=0),
        'confusion_matrix': confusion_matrix(true_ids, matched, labels=ids),
        'confusion_classes': axes,
        'matched_labels': axes[matched],
    }


def acc_score(y_true, y_pred):
    """聚类准确率（最优标签匹配后）。"""
    return all_metrics(y_true, y_pred)['ACC']
