"""RIMVC 论文公式的独立实现；并非作者代码。

published 使用印刷公式 (12/14/23)。error_sign_fixed 只修正 (14) 的符号。
objective_graph 同时用 (18) 的精确单纯形解替代 (23)，属于诊断变体。
隐藏维数、初始化、迭代上限与退化邻居的处理均为显式实现假设。
"""
from dataclasses import dataclass, asdict
import math
import torch


@dataclass
class RIMVCConfig:
    alpha: float = .01
    beta: float = 10.
    gamma: float = 1.
    k: int = 10
    hidden: int = 64
    learning_rate: float = 1e-4
    max_outer: int = 100
    max_inner: int = 200
    tolerance: float = 1e-4
    variant: str = 'published'
    seed: int = 0


def soft_threshold(x, threshold):
    return x.sign() * (x.abs() - threshold).clamp_min(0)


def simplex_rows(z):
    ordered = z.sort(dim=1, descending=True).values
    cumulative = ordered.cumsum(1) - 1
    ranks = torch.arange(1, z.shape[1] + 1, dtype=z.dtype, device=z.device)
    count = (ordered - cumulative / ranks > 0).sum(1).clamp_min(1)
    theta = cumulative.gather(1, (count - 1)[:, None]) / count[:, None]
    return (z - theta).clamp_min(0)


def graph_update(u, predicted, cfg):
    squared = (u * u).sum(0)
    distance = (squared[:, None] + squared[None, :] - 2 * u.T @ u).clamp_min(0)
    if cfg.variant == 'objective_graph':
        # (18) 的行单纯形精确解；不强行约束 k 个邻居。
        return simplex_rows((2 * cfg.gamma * predicted - cfg.alpha * distance)
                            / (2 * (cfg.beta + cfg.gamma)))
    f = distance - 2 * cfg.gamma * predicted  # 印刷公式中的 f
    values, indices = f.sort(dim=1, stable=True)
    k = min(cfg.k, len(f) - 1)
    weights = (values[:, k:k + 1] - values[:, :k]).clamp_min(0)
    denominator = weights.sum(1, keepdim=True)
    # (23) 在相同距离时为 0/0；明确采用均匀 k 邻居补救。
    weights = torch.where(denominator > 1e-14,
                          weights / denominator.clamp_min(1e-14),
                          torch.full_like(weights, 1 / k))
    s = torch.zeros_like(f)
    s.scatter_(1, indices[:, :k], weights)
    return s


def fit_rimvc(views, available, cfg=None, progress=None):
    """只读取可见特征；不接受标签。返回网络图、中间 S 图与收敛记录。"""
    cfg = cfg or RIMVCConfig()
    if cfg.variant not in ('published', 'error_sign_fixed', 'objective_graph'):
        raise ValueError('未知公式版本')
    if min(cfg.alpha, cfg.beta, cfg.gamma, cfg.learning_rate) <= 0:
        raise ValueError('参数必须为正')
    available = torch.as_tensor(available, dtype=torch.bool)
    n = views[0].shape[1]
    if available.shape != (n, len(views)) or n < 2 or cfg.k < 1:
        raise ValueError('可见掩码或邻居数不合法')
    graphs, learned_graphs, records = [], [], []
    for v, full in enumerate(views):
        torch.manual_seed(cfg.seed + 1009 * v)
        ids = available[:, v].nonzero().flatten()
        x = full[:, ids].detach().to(dtype=torch.float64, device='cpu').clone()
        d = x.shape[0]
        if not len(ids) or not torch.isfinite(x).all():
            raise ValueError('每个视图至少需要一个有限的可见样本')
        u = torch.zeros(d, n, dtype=x.dtype)
        u[:, ids] = x
        e, q1, q2 = torch.zeros_like(x), torch.zeros_like(x), torch.zeros_like(u)
        s = torch.zeros(n, n, dtype=x.dtype)
        net = torch.nn.Sequential(torch.nn.Linear(d, cfg.hidden, bias=False),
                                  torch.nn.ReLU(),
                                  torch.nn.Linear(cfg.hidden, n, bias=False),
                                  torch.nn.ReLU()).double()
        optimizer = torch.optim.SGD(net.parameters(), lr=cfg.learning_rate)
        mu, lam = 10., 1 / math.sqrt(max(d, n))
        diagonal = torch.ones(n, dtype=x.dtype)
        diagonal[ids] = 2
        history, stopped = [], 'outer_limit'
        for iteration in range(cfg.max_outer):
            with torch.no_grad():
                h = u - q2 / mu
                h[:, ids] += x - e - q1 / mu
                h = h / diagonal[None, :]
                left, singular, right = torch.linalg.svd(h, full_matrices=False)
                clean = (left * (singular - 1 / mu).clamp_min(0)) @ right
                residual_before = clean[:, ids] - x + q1 / mu
                e = soft_threshold(residual_before if cfg.variant == 'published'
                                   else -residual_before, lam / mu)
                s = graph_update(u, net(u.T).T, cfg)
                symmetric = (s + s.T) / 2
                laplacian = torch.diag(symmetric.sum(1)) - symmetric
                system = mu * torch.eye(n, dtype=x.dtype) + 4 * cfg.alpha * laplacian
                u = torch.linalg.solve(system, (mu * clean + q2).T).T
                r1, r2 = clean[:, ids] + e - x, clean - u
                q1 += mu * r1
                q2 += mu * r2
                mu = min(1.1 * mu, 1e10)
            for inner in range(cfg.max_inner):
                optimizer.zero_grad()
                loss = ((net(clean.T).T - s) ** 2).sum()
                if loss.item() < cfg.tolerance or not torch.isfinite(loss):
                    break
                loss.backward()
                optimizer.step()
            with torch.no_grad():
                neural_loss = float(((net(clean.T).T - s) ** 2).sum())
                record = dict(iteration=iteration + 1, reconstruction=float(r1.abs().max()),
                              copy=float(r2.abs().max()), neural_loss=neural_loss,
                              inner_steps=inner + 1, mu=mu)
                history.append(record)
                if not all(math.isfinite(record[key]) for key in ('reconstruction', 'copy', 'neural_loss')):
                    stopped = 'nonfinite'
                    break
                if record['reconstruction'] > 1e8:
                    stopped = 'diverged'
                    break
                if max(record['reconstruction'], record['copy']) < cfg.tolerance and neural_loss < cfg.tolerance:
                    stopped = 'converged'
                    break
        with torch.no_grad():
            graph = net(u.T).T.numpy().copy()
        graphs.append(graph)
        learned_graphs.append(s.numpy().copy())
        records.append(dict(view=v, status=stopped, history=history,
                            inner_cap_hits=sum(h['neural_loss'] >= cfg.tolerance for h in history),
                            lambda_value=lam))
        if progress is not None:
            progress(records[-1])
    import numpy as np
    return dict(graph=np.mean(graphs, axis=0), intermediate_graph=np.mean(learned_graphs, axis=0),
                views=records, config=asdict(cfg))
