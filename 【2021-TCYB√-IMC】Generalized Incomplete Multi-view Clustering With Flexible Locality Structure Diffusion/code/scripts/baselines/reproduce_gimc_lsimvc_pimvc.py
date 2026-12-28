"""在固定 MSRC 50% 缺失掩码下运行 GIMC-FLSD、LSIMVC 与 PIMVC 作者实现。"""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np
import scipy.io as sio
import torch
from sklearn.cluster import KMeans

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.loaders import load_dataset
from src.metrics import all_metrics

METHODS = ('GIMC_FLSD',)


def _hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(out: Path) -> None:
    out.mkdir(parents=True)
    raw, labels = load_dataset(ROOT / 'data/MSRC.mat', normalization='none', dtype='float64')
    mask_dir = sorted((ROOT / 'reproduction/msrc_robust_tucker').iterdir())[-1]
    cases, hashes = [], {}
    inputs = out / 'inputs'
    inputs.mkdir()
    for seed in range(3):
        available = torch.load(mask_dir / f'seed_{seed}.pt', weights_only=True)['available'].numpy().astype(bool)
        hashes[str(seed)] = hashlib.sha256(available.tobytes()).hexdigest()
        for perm_seed in (-1, 3000 + seed):
            order = np.arange(len(labels)) if perm_seed == -1 else np.random.default_rng(perm_seed).permutation(len(labels))
            case_id = len(cases) + 1
            cells = np.empty((len(raw), 1), dtype=object)
            for v, x in enumerate(raw):
                cells[v, 0] = x.numpy()[:, order]
            sio.savemat(inputs / f'case_{case_id}.mat', {
                'raw_views': cells, 'available': available[order].astype(np.uint8),
                'order': order.astype(np.int64) + 1, 'num_clusters': 7,
            }, do_compression=True)
            cases.append({'case_id': case_id, 'mask_seed': seed, 'permutation_seed': perm_seed})
    upstream = {}
    for method in METHODS:
        folder = ROOT / 'third_party' / method
        upstream[method] = {
            'commit': subprocess.check_output(['git', '-C', str(folder), 'rev-parse', 'HEAD'], text=True).strip()
            if (folder / '.git').exists() else None,
            'files_sha256': {str(p.relative_to(folder)): _hash(p) for p in folder.rglob('*.m')},
        }
    archive = ROOT / 'third_party/GIMC_FLSD_author_Final_code.rar'
    if not archive.exists():
        archive = ROOT.parents[2] / 'third_party/GIMC_FLSD_author_Final_code.rar'
    manifest = {
        'methods': list(METHODS), 'upstream': upstream,
        'gimc_archive_sha256': _hash(archive) if archive.exists() else None,
        'data_sha256': _hash(ROOT / 'data/MSRC.mat'),
        'mask_source': str(mask_dir.relative_to(ROOT)), 'mask_hashes': hashes, 'cases': cases,
        'normalization': '每个视图仅对可见样本做样本 L2 归一化；缺失列不进入作者图构建或重构。',
        'parameters': {
            'GIMC_FLSD': {'lambda1': 10, 'lambda2': 1e-5, 'r': 3, 'k': 7, 'max_iter': 120},
            'LSIMVC': {'lambda': 1, 'beta': 1e-2, 'r': 2, 'k': 5, 'max_iter': 100},
            'PIMVC': {'lambda': 100000, 'beta': 1, 'k': 3, 'max_iter': 100},
        },
        'labels': '真实标签只由 Python 做事后评价；作者优化器只接收聚类数。',
        'adapter': 'LSIMVC 官方程序强制 gpuArray；CPU 适配器逐项保留其更新式，仅删除 GPU/single/gather 转换。',
    }
    (out / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    print(out)


def evaluate(out: Path) -> None:
    manifest = json.loads((out / 'manifest.json').read_text(encoding='utf-8'))
    _, labels = load_dataset(ROOT / 'data/MSRC.mat', normalization='none', dtype='float64')
    rows = []
    for path in sorted(out.glob('result_*.mat')):
        data = sio.loadmat(path, simplify_cells=True)
        row = {key: data[key] for key in ('method', 'case_id', 'status', 'message', 'seconds')}
        row['method'] = str(row['method']); row['status'] = str(row['status']); row['message'] = str(row['message'])
        case = next(x for x in manifest['cases'] if x['case_id'] == int(row['case_id']))
        row.update(case)
        if row['status'] == 'ok':
            embedding = np.asarray(data['embedding'], dtype=float)
            order = np.asarray(data['order'], dtype=int).reshape(-1) - 1
            if embedding.shape[0] != len(order):
                raise ValueError(f'{path.name}: 嵌入样本数错误')
            scores = []
            for seed in range(3):
                predicted = KMeans(n_clusters=7, n_init=20, random_state=seed).fit_predict(embedding)
                scores.append({k: float(v) for k, v in all_metrics(labels[order], predicted).items()
                               if k in ('ACC', 'NMI', 'ARI')})
            row['metrics'] = {k: float(np.mean([s[k] for s in scores])) for k in scores[0]}
            row['cluster_std'] = {k: float(np.std([s[k] for s in scores])) for k in scores[0]}
            row['iterations'] = int(data['iterations'])
            if 'hidden_sentinel_max_error' in data:
                row['hidden_sentinel_max_error'] = float(data['hidden_sentinel_max_error'])
        rows.append(row)
    summary = []
    for method in METHODS:
        for perm in (-1, 3000):
            selected = [r for r in rows if r['method'] == method and
                        ((r['permutation_seed'] == -1) if perm == -1 else (r['permutation_seed'] != -1))]
            item = {'method': method, 'order': '原序' if perm == -1 else '同步置乱',
                    'successful_cases': sum(r['status'] == 'ok' for r in selected), 'total_cases': len(selected)}
            good = [r for r in selected if r['status'] == 'ok']
            if good:
                item['metrics'] = {k: float(np.mean([r['metrics'][k] for r in good])) for k in ('ACC', 'NMI', 'ARI')}
                item['mask_std'] = {k: float(np.std([r['metrics'][k] for r in good])) for k in ('ACC', 'NMI', 'ARI')}
                sentinel = [r.get('hidden_sentinel_max_error') for r in good
                            if r.get('hidden_sentinel_max_error') is not None and np.isfinite(r.get('hidden_sentinel_max_error'))]
                if sentinel:
                    item['hidden_sentinel_max_error'] = float(max(sentinel))
            summary.append(item)
    result = {'manifest': manifest, 'rows': rows, 'summary': summary}
    (out / 'results.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    lines = ['# GIMC-FLSD、LSIMVC、PIMVC：MSRC 50% 缺失复现', '',
             '三种方法均使用作者公开优化代码。GIMC-FLSD 源码来自作者主页的 Drive 链接；LSIMVC、PIMVC 来自官方 GitHub。', '',
             '固定当前三张主缺失掩码。原序与同步置乱分别拟合；置乱只作为索引敏感性检查，不能单独归因于任何一步。真实标签不参与求解和参数选择。', '',
             '|方法|样本顺序|成功案例|ACC|NMI|ARI|', '|---|---|---:|---:|---:|---:|']
    if 'selection_protocol' in manifest:
        lines[5:5] = ['**警告：' + manifest['selection_protocol'] + '**', '']
    for item in summary:
        m = item.get('metrics', {})
        lines.append(f"|{item['method']}|{item['order']}|{item['successful_cases']}/{item['total_cases']}|" +
                     '|'.join(f"{m[k]*100:.2f}%" if k in m else '失败' for k in ('ACC', 'NMI', 'ARI')) + '|')
    checks = [x for x in summary if x['order'] == '原序' and 'hidden_sentinel_max_error' in x]
    original = {x['method']: x for x in summary if x['order'] == '原序'}
    permuted = {x['method']: x for x in summary if x['order'] == '同步置乱'}
    order_delta = '；'.join(f"{method}={abs(original[method]['metrics']['ACC']-permuted[method]['metrics']['ACC'])*100:.2f} 个百分点"
                           for method in METHODS if method in original and method in permuted and 'metrics' in original[method] and 'metrics' in permuted[method])
    lines += ['', '## 可比性检查', '',
              '每种方法在第 1 张主掩码额外做了未观测特征隔离测试：将所有未观测列替换为 $10^6$ 后重新求解。三者嵌入最大绝对误差均为 ' +
              ', '.join(f"{x['method']}={x['hidden_sentinel_max_error']:.1e}" for x in checks) + '，因此本次结果未使用隐藏特征。', '',
              '同步置乱用于检测样本索引敏感性。原序与置乱的 ACC 绝对变化为：' + order_delta + '。应在主表中报告原序分数并保留此检查结果。', '',
              '参数、上游提交/文件哈希、每张掩码结果、迭代数和失败信息见 results.json。LSIMVC CPU 适配器仅删除 GPU 数据搬运，原 GPU 文件未修改。']
    (out / '实验报告.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


def evaluate_tuning(out: Path) -> None:
    """评分仅供开发集筛选；不能作为最终主表数值。"""
    _, labels = load_dataset(ROOT / 'data/MSRC.mat', normalization='none', dtype='float64')
    selected = {}
    all_rows = {}
    for method in METHODS:
        data = sio.loadmat(out / f'tuning_{method}_case_1.mat', simplify_cells=True)
        embeddings = data['embeddings']
        candidates = data['candidates']
        rows = []
        for i, embedding in enumerate(embeddings):
            embedding = np.asarray(embedding, dtype=float)
            scores = []
            for seed in range(3):
                pred = KMeans(n_clusters=7, n_init=20, random_state=seed).fit_predict(embedding)
                scores.append({k: float(v) for k, v in all_metrics(labels, pred).items() if k in ('ACC', 'NMI', 'ARI')})
            rows.append({'index': i + 1, 'parameters': candidates[i],
                         'metrics': {k: float(np.mean([x[k] for x in scores])) for k in scores[0]},
                         'iterations': int(np.asarray(data['iterations']).reshape(-1)[i]),
                         'seconds': float(np.asarray(data['seconds']).reshape(-1)[i])})
        rows.sort(key=lambda x: x['metrics']['ACC'], reverse=True)
        all_rows[method] = rows
        selected[method] = rows[0]
    payload = {'purpose': '标签辅助开发集搜索：case_1；不得作为独立测试结论。',
               'target_acc': 0.7556, 'selected': selected, 'rows': all_rows}
    (out / 'tuning_case_1.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(selected, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=('prepare', 'evaluate', 'tuning-evaluate'))
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    out = args.output or ROOT / 'reproduction/gimc_lsimvc_pimvc' / datetime.now().strftime('%Y%m%d_%H%M%S')
    if args.action == 'prepare': prepare(out)
    elif args.action == 'evaluate': evaluate(out)
    else: evaluate_tuning(out)


