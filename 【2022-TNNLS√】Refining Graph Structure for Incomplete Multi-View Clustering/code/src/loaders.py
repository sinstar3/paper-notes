"""加载 MAT 多视图 cell 与稀疏特征，提供明确的精度、归一化和尺度选择。"""
from pathlib import Path
import numpy as np
import scipy.io
import torch


def load_dataset(file_name, device='cpu', *, normalization='sample_l2', dtype='float32', scale=1.0):
    """转为 [d,n]；可选择样本 L2 归一化或原始特征及整体尺度。

    float64 从 MAT 读取，避免先通过 float32 缓存损失精度。
    """
    if normalization not in ('sample_l2', 'author_l2', 'none'):
        raise ValueError("normalization 必须为 sample_l2、author_l2 或 none")
    if dtype not in ('float32', 'float64'):
        raise ValueError("dtype 必须为 float32 或 float64")
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError("scale 必须为有限正数")
    path = Path(file_name)
    cache = path.with_name(path.stem + '_float32')
    files = sorted(cache.glob('view_*.npy'), key=lambda p: int(p.stem.split('_')[-1]))
    if dtype == 'float32' and files and (cache / 'labels.npy').exists():
        views = [np.load(p, mmap_mode='c') for p in files]
        labels = np.load(cache / 'labels.npy').reshape(-1)
    else:
        mat = scipy.io.loadmat(path, variable_names=['XX','X','X_np','fea','Y','Y_np','gt'])
        features = next((mat[k] for k in ['XX','X','X_np','fea'] if k in mat), None)
        target = next((mat[k] for k in ['Y','Y_np','gt'] if k in mat), None)
        if features is None or target is None:
            raise KeyError(f'{path} 缺少 XX/X/X_np/fea 或 Y/Y_np/gt')
        labels = np.asarray(target).reshape(-1)
        views = list(features.flat) if features.dtype == object else [features]
    if not len(labels):
        raise ValueError('真实标签不能为空')
    xs = []
    for i, view in enumerate(views):
        while isinstance(view, np.ndarray) and view.dtype == object and view.size == 1:
            view = view.item()
        if hasattr(view, 'toarray'):
            view = view.toarray()
        array = np.asarray(view, dtype=getattr(np, dtype))
        if array.ndim != 2:
            raise ValueError(f'视图 {i} 必须是二维矩阵')
        if array.shape[1] != len(labels):
            if array.shape[0] == len(labels):
                array = array.T
            else:
                raise ValueError(f'视图 {i} 形状 {array.shape} 与标签数不匹配')
        x = torch.from_numpy(array.copy())
        if not torch.isfinite(x).all():
            raise ValueError(f'视图 {i} 包含非有限值')
        if normalization == 'sample_l2':
            x /= x.norm(dim=0, keepdim=True).clamp_min(1e-8)
        elif normalization == 'author_l2':
            x /= x.norm(dim=0, keepdim=True) + 1e-9
        x *= scale
        xs.append(x.to(device))
        views[i] = None
    return xs, labels
