"""融合表示矩阵并执行归一化谱聚类。"""
import numpy as np
from scipy.linalg import eigh
from sklearn.cluster import KMeans

def spectral_clustering(Z_list, n_clusters, top_ratio=0.1,
                        return_similarity=False, random_state=0):
    """融合各视图表示，构图后用归一化谱嵌入 + KMeans 聚类。

    参数：
        Z_list           : list of [n, n]，各视图表示矩阵
        n_clusters       : int，聚类数
        top_ratio        : float，每行保留的连接比例
        return_similarity: bool，是否同时返回归一化前的相似度矩阵

    返回：
        labels           : [n]，聚类标签
        similarity       : [n, n]，仅 return_similarity=True 时返回
    """
    if not 0 < top_ratio <= 1:
        raise ValueError("top_ratio 必须在 (0, 1] 内")
    if not Z_list:
        raise ValueError("至少需要一个视图的表示矩阵")

    if not 1 <= n_clusters <= Z_list[0].shape[0]:
        raise ValueError("聚类数必须在 1 到样本数之间")

    # ---- 多视图等权平均（对称化后取绝对值） ----
    Z_avg = np.zeros_like(Z_list[0].cpu().numpy(), dtype=np.float32)
    for Z_v in Z_list:
        Z_cpu = Z_v.detach().cpu().numpy()
        Z_avg += Z_cpu
        Z_avg += Z_cpu.T
    Z_avg /= 2 * len(Z_list)
    np.abs(Z_avg, out=Z_avg)
    np.fill_diagonal(Z_avg, 0)

    # ---- 稀疏化：每行保留 top-k ----
    k = max(1, int(Z_avg.shape[0] * top_ratio))
    for i in range(Z_avg.shape[0]):
        idx = np.argsort(-Z_avg[i])[:k]
        mask = np.zeros_like(Z_avg[i])
        mask[idx] = 1
        Z_avg[i] *= mask
    Z_avg = np.maximum(Z_avg, Z_avg.T)

    similarity = Z_avg.copy() if return_similarity else None

    return spectral_clustering_from_graph(Z_avg, n_clusters, return_similarity=return_similarity,
                                          random_state=random_state)


def spectral_clustering_from_graph(graph, n_clusters, return_similarity=False, random_state=0):
    """直接聚类已学习的图，不重新做 abs、top-k 或去除对角线。"""
    graph = np.asarray(graph)
    if graph.ndim != 2 or graph.shape[0] != graph.shape[1] or graph.shape[0] == 0:
        raise ValueError('相似度图必须为非空方阵')
    if not np.isfinite(graph).all() or np.any(graph < 0):
        raise ValueError('相似度图必须有限且非负')
    if not 1 <= n_clusters <= graph.shape[0]:
        raise ValueError('聚类数必须在 1 到样本数之间')
    # LRTG 的双精度图保持双精度，避免近零特征值在 float32 下改变排序。
    graph_dtype = np.float64 if graph.dtype == np.float64 else np.float32
    Z_avg = np.array((graph + graph.T) * .5, dtype=graph_dtype, copy=True)
    similarity = Z_avg.copy() if return_similarity else None

    # ---- 归一化拉普拉斯 L = I - D^{-1/2} W D^{-1/2} ----
    degrees = Z_avg.sum(axis=1)
    inv_sqrt = 1.0 / np.sqrt(degrees + 1e-8)
    Z_avg *= inv_sqrt[:, None]
    Z_avg *= inv_sqrt[None, :]
    L = -Z_avg
    L.flat[::L.shape[0] + 1] += 1

    # ---- 谱嵌入：取最小 n_clusters 个特征向量 ----
    _, H = eigh(L, subset_by_index=[0, n_clusters - 1])
    H = H / (np.linalg.norm(H, axis=1, keepdims=True) + 1e-8)

    labels = KMeans(n_clusters=n_clusters, n_init=20, random_state=random_state).fit_predict(H)

    if return_similarity:
        return labels, similarity
    return labels


def spectral_clustering_author_graph(graph, n_clusters, return_similarity=False, random_state=0):
    """作者 SpectralClustering.m 的 SVD 嵌入；KMeans 由 sklearn 执行。"""
    graph = np.asarray(graph, dtype=np.float64)
    if graph.ndim != 2 or graph.shape[0] != graph.shape[1] or not np.isfinite(graph).all() or np.any(graph < 0):
        raise ValueError('作者版相似度图必须为有限非负方阵')
    if not 1 <= n_clusters <= graph.shape[0]:
        raise ValueError('聚类数必须在 1 到样本数之间')
    similarity = (graph + graph.T) / 2
    eps = np.finfo(np.float64).eps
    inverse = 1 / np.sqrt(similarity.sum(0) + eps)
    laplacian = np.eye(len(graph)) - inverse[:, None] * similarity * inverse[None, :]
    from scipy.linalg import svd
    _, _, vt = svd(laplacian, full_matrices=False)
    embedding = vt.T[:, -n_clusters:]
    embedding = embedding / np.linalg.norm(embedding + eps, axis=1, keepdims=True)
    labels = KMeans(n_clusters=n_clusters, n_init=20, max_iter=1000,
                    random_state=random_state).fit_predict(embedding)
    if return_similarity:
        return labels, similarity
    return labels
