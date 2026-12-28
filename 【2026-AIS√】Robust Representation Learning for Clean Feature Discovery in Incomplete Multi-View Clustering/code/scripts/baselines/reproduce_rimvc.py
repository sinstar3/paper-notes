"""MSRC 50% 缺失下的 RIMVC 独立公式复现与诊断。"""
import argparse
from dataclasses import replace
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
import time

import numpy as np
import torch
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.rimvc import RIMVCConfig, fit_rimvc, soft_threshold, graph_update
from src.loaders import load_dataset
from src.clustering import spectral_clustering_from_graph
from src.metrics import all_metrics


def audit():
    torch.manual_seed(42)
    residual = torch.randn(3, 4, dtype=torch.float64)
    threshold = .07
    wrong = soft_threshold(residual, threshold)
    right = soft_threshold(-residual, threshold)
    objective = lambda e: float(threshold * e.abs().sum() + .5 * ((e + residual) ** 2).sum())
    u = torch.randn(3, 12, dtype=torch.float64)
    predicted = torch.rand(12, 12, dtype=torch.float64)
    cfg = RIMVCConfig(k=3)
    a = graph_update(u, predicted, cfg)
    b = graph_update(u, predicted, replace(cfg, beta=10000))
    tiny = [torch.randn(3, 12, dtype=torch.float64)]
    visible = torch.ones(12, 1, dtype=torch.bool)
    visible[::2] = False
    altered = [tiny[0].clone()]
    altered[0][:, ~visible[:, 0]] = 1e6
    tiny_cfg = replace(cfg, max_outer=2, max_inner=3, hidden=8)
    one, two = fit_rimvc(tiny, visible, tiny_cfg), fit_rimvc(altered, visible, tiny_cfg)
    return dict(error_objective_published=objective(wrong), error_objective_corrected=objective(right),
                scalar_observed_prox_published=0.9, scalar_observed_prox_exact=0.95,
                scalar_prox_example='X=U=1, mu=10, G=1：min |z|+10(z-1)^2',
                published_graph_beta_change_max_error=float((a - b).abs().max()),
                graph_row_sum_max_error=float((a.sum(1) - 1).abs().max()),
                hidden_feature_sentinel_graph_max_error=float(np.max(np.abs(one['graph'] - two['graph']))))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    parser.add_argument('--max-outer', type=int, default=100)
    parser.add_argument('--max-inner', type=int, default=200)
    parser.add_argument('--variants', nargs='+', default=['published', 'error_sign_fixed', 'objective_graph'])
    parser.add_argument('--permuted', action='store_true')
    parser.add_argument('--alpha', type=float, default=.01)
    parser.add_argument('--gamma', type=float, default=1.)
    parser.add_argument('--beta', type=float, default=10.)
    parser.add_argument('--hidden', type=int, default=64)
    parser.add_argument('--seeds', nargs='+', type=int, default=[0, 1, 2])
    parser.add_argument('--resume', action='store_true')
    args = parser.parse_args()
    out = args.output or ROOT / 'reproduction' / 'rimvc' / datetime.now().strftime('%Y%m%d_%H%M%S')
    out.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(1)
    views, labels = load_dataset(ROOT / 'data/MSRC.mat', normalization='sample_l2', dtype='float64')
    mask_root = sorted((ROOT / 'reproduction/msrc_robust_tucker').iterdir())[-1]
    manifest = dict(source='https://advanced.onlinelibrary.wiley.com/doi/10.1002/aisy.70462',
                    implementation='独立公式实现，非作者代码，迭代上限可能中断内层训练',
                    normalization='sample_l2', audit=audit(), runs=[],
                    model_sha256=hashlib.sha256((ROOT / 'src/rimvc.py').read_bytes()).hexdigest())
    if args.resume and (out / 'results.json').exists():
        manifest = json.loads((out / 'results.json').read_text(encoding='utf-8'))
    for variant in args.variants:
        for seed in args.seeds:
            path = mask_root / f'seed_{seed}.pt'
            available = torch.load(path, weights_only=True)['available']
            permutation = np.arange(len(labels))
            if args.permuted:
                permutation = np.random.default_rng(2000 + seed).permutation(len(labels))
            xs = [x[:, permutation] for x in views]
            visible = available[permutation]
            cfg = RIMVCConfig(alpha=args.alpha, beta=args.beta, gamma=args.gamma,
                              hidden=args.hidden, variant=variant, seed=seed,
                              max_outer=args.max_outer, max_inner=args.max_inner)
            if any(r['variant'] == variant and r['seed'] == seed
                   and r['permuted'] == args.permuted and r['config'] == vars(cfg)
                   for r in manifest['runs']):
                continue
            started = time.perf_counter()
            result = fit_rimvc(xs, visible, cfg, progress=lambda r: print(
                variant, seed, 'view', r['view'], r['status'], r['history'][-1], flush=True))
            metrics = {}
            for name in ('graph', 'intermediate_graph'):
                graph = result[name]
                if np.isfinite(graph).all():
                    predicted = spectral_clustering_from_graph(graph, len(np.unique(labels)), random_state=seed)
                    measured = all_metrics(labels[permutation], predicted)
                    metrics[name] = {key: float(measured[key]) for key in ('ACC', 'NMI', 'ARI')}
                    np.savez_compressed(out / f'{variant}_seed{seed}_{name}.npz',
                                        graph=graph, predicted=predicted, permutation=permutation,
                                        available=visible.numpy())
            run = dict(variant=variant, seed=seed, permuted=args.permuted,
                       mask_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                       metrics=metrics, views=result['views'], config=result['config'],
                       seconds=time.perf_counter() - started)
            manifest['runs'].append(run)
            (out / 'results.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
            print(variant, seed, metrics.get('graph'), [v['status'] for v in result['views']], flush=True)
    rows = ['# RIMVC 独立公式复现实验', '', '这不是作者代码复现。神经网络内层与外层均设运行上限；未满足全部停止条件的结果不得称为收敛。', '',
            '|版本|ACC 平均|NMI 平均|ARI 平均|全部条件收敛的视图数|', '|---|---:|---:|---:|---:|']
    for variant in args.variants:
        runs = [r for r in manifest['runs'] if r['variant'] == variant]
        means = [np.mean([r['metrics']['graph'][key] for r in runs]) * 100 for key in ('ACC', 'NMI', 'ARI')]
        converged = sum(v['status'] == 'converged' for r in runs for v in r['views'])
        display = {'published': '按印刷公式', 'error_sign_fixed': '修正误差符号',
                   'objective_graph': '修正误差符号并按目标更新图'}[variant]
        rows.append(f'|{display}|{means[0]:.2f}%|{means[1]:.2f}%|{means[2]:.2f}%|{converged}/{5 * len(runs)}|')
    rows += ['', '中间邻接图仅用于诊断；论文最终输出是神经网络图。原始记录、收敛残差和每张图均保存在同目录。']
    (out / '实验报告.md').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(str(out), flush=True)


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()

