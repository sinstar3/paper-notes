"""Prepare/evaluate untouched official PSIMVC-PG MATLAB on saved MSRC masks."""
from pathlib import Path
import argparse
import hashlib
import json
import sys
from datetime import datetime
import numpy as np
import scipy.io
import torch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from src.loaders import load_dataset
from src.metrics import all_metrics
from src.clustering import spectral_clustering_from_graph
def digest_tensor(value):
    """Hash a tensor without importing another experiment implementation."""
    return hashlib.sha256(value.detach().cpu().contiguous().numpy().tobytes()).hexdigest()


def prepare():
    output=ROOT/'reproduction/psimvc_pg'/datetime.now().strftime('%Y%m%d_%H%M%S')
    output.mkdir(parents=True)
    source=sorted((ROOT/'reproduction/msrc_robust_tucker').iterdir())[-1]
    upstream=ROOT/'third_party/PSIMVC-PG'
    views,labels=load_dataset(ROOT/'data/MSRC.mat',normalization='author_l2',dtype='float64')
    raw_views,_=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64')
    cases=[]
    specs=[]
    baseline_checks=[]
    for seed in [0,1,2]:
        saved=torch.load(source/f'seed_{seed}.pt',weights_only=True)
        available=saved['available'].numpy()
        safe=saved['observed'].numpy()
        mask=saved['mask'].numpy()
        mean=safe.sum(2)/np.maximum(mask.sum(2),1)
        base=(mean+mean.T)/2
        np.fill_diagonal(base,0)
        for permutation_seed in [-1,0,1,2]:
            order=np.arange(len(labels)) if permutation_seed==-1 else np.random.default_rng(permutation_seed).permutation(len(labels))
            cell=np.empty((len(views),1),dtype=object)
            for v,x in enumerate(views):
                cell[v,0]=np.where(available[:,v][None,:],x.numpy(),0)[:,order]
            item=dict(views=cell,available=available[order].astype(np.uint8),order=order+1,
                      mask_seed=seed,permutation_seed=permutation_seed,normalization='matched_author_l2')
            cases.append(item)
            specs.append({k:v for k,v in item.items() if k not in ('views','available','order')})
            vals=[]
            for cs in [0,1,2]:
                pred=spectral_clustering_from_graph(base[np.ix_(order,order)],7,random_state=cs)
                vals.append({k:float(v) for k,v in all_metrics(labels[order],pred).items() if k in ('ACC','NMI','ARI')})
            baseline_checks.append(dict(mask_seed=seed,permutation_seed=permutation_seed,
                graph_equivariance_error=float(np.max(np.abs(base[np.ix_(order,order)][np.ix_(np.argsort(order),np.argsort(order))]-base))),
                metrics={k:float(np.mean([m[k] for m in vals])) for k in vals[0]}))
        cell=np.empty((len(views),1),dtype=object)
        for v,x in enumerate(raw_views):
            cell[v,0]=np.where(available[:,v][None,:],x.numpy(),0)
        cases.append(dict(views=cell,available=available.astype(np.uint8),order=np.arange(1,len(labels)+1),
                          mask_seed=seed,permutation_seed=-1,normalization='official_l2'))
        specs.append(dict(mask_seed=seed,permutation_seed=-1,normalization='official_l2'))
    casecell=np.empty((len(cases),1),dtype=object)
    for i,item in enumerate(cases):casecell[i,0]=item
    scipy.io.savemat(output/'inputs.mat',dict(cases=casecell,num_clusters=7),do_compression=True)
    upstream_info=json.loads((upstream/'UPSTREAM.json').read_text())
    manifest=dict(upstream=upstream_info,cases=specs,
        data_sha256=hashlib.sha256((ROOT/'data/MSRC.mat').read_bytes()).hexdigest(),
        mask_source=str(source.relative_to(ROOT)),
        mask_hashes={str(s):digest_tensor(torch.load(source/f'seed_{s}.pt',weights_only=True)['available']) for s in [0,1,2]},
        source_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in
            list(upstream.glob('*.m'))+[ROOT/'scripts/run_psimvc_pg_fixed.m',Path(__file__)]},
        cluster_seeds=list(range(20)),kmeans_replicates=20,max_kmeans_iter=1000,
        solver='untouched official MATLAB missingalgo_qp.m',anchors=7,latent_dim=7,
        labels='synthetic dummy labels passed to solver; true labels used only for evaluation',
        baseline_permutation_checks=baseline_checks)
    (output/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print(output)


def evaluate(output):
    manifest=json.loads((output/'manifest.json').read_text(encoding='utf-8'))
    _,labels=load_dataset(ROOT/'data/MSRC.mat',normalization='author_l2',dtype='float64')
    rows=[]
    for i,spec in enumerate(manifest['cases'],1):
        data=scipy.io.loadmat(output/f'case_{i:02d}.mat',simplify_cells=True)
        order=np.asarray(data['item']['order'],dtype=int).reshape(-1)-1
        values=[]
        for pred in data['predictions'].T:
            values.append({k:float(v) for k,v in all_metrics(labels[order],pred).items() if k in ('ACC','NMI','ARI')})
        obj=np.atleast_1d(data['obj'])
        row=dict(spec,metrics={k:float(np.mean([m[k] for m in values])) for k in values[0]},
            std_cluster={k:float(np.std([m[k] for m in values],ddof=1)) for k in values[0]},
            cluster_metrics=values,iterations=int(data['iter']),stopped_relative=bool(data['stopped_relative']),
            relative_objective_change=float(abs((obj[-2]-obj[-1])/obj[-2])),
            objective=obj.tolist(),objective_increases=int(np.sum(np.diff(obj)>1e-9)),
            simplex_error=float(np.max(np.abs(data['Z'].sum(0)-1))),
            min_coefficient=float(data['Z'].min()),view_weights=np.asarray(data['alpha']).tolist(),
            fit_seconds=float(data['fit_seconds']))
        rows.append(row)
    groups=[]
    for norm,pseed in [('matched_author_l2',-1),('official_l2',-1)]+[('matched_author_l2',s) for s in [0,1,2]]:
        group=[r for r in rows if r['normalization']==norm and r['permutation_seed']==pseed]
        groups.append(dict(normalization=norm,permutation_seed=pseed,
            mean={k:float(np.mean([r['metrics'][k] for r in group])) for k in ['ACC','NMI','ARI']},
            std_masks={k:float(np.std([r['metrics'][k] for r in group],ddof=1)) for k in ['ACC','NMI','ARI']},
            stopped=sum(r['stopped_relative'] for r in group)))
    (output/'results.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
    (output/'summary.json').write_text(json.dumps(groups,indent=2),encoding='utf-8')
    report=['# PSIMVC-PG 官方 MATLAB 复现','',
        'MSRC，固定原实验缺失掩码0/1/2；隐藏特征严格零填充。直接运行未修改的官方求解器，无FFT/t-SVD。',
        f"上游版本：`{manifest['upstream']['commit']}`。原型数和潜在维度均为7；未按标签调参。",
        '传给官方求解器的是人工标签，仅提供样本数和类别数；真实标签仅事后评价。',
        '每次拟合后运行20个聚类种子，每个MATLAB kmeans使用20次初始化，与作者20×20重复规模一致。',
        'matched_author_l2使用当前基线归一化；official_l2使用作者NormalizeData。掩码和特征随样本同步重排。','',
        '|设置|排列种子（-1原顺序）|ACC|NMI|ARI|相对目标停止达标|',
        '|---|---:|---:|---:|---:|---:|']
    for g in groups:
        m=g['mean'];report.append(f"|{g['normalization']}|{g['permutation_seed']}|{m['ACC']:.6f}|{m['NMI']:.6f}|{m['ARI']:.6f}|{g['stopped']}/3|")
    report+=['','## 各缺失模式','', '|归一化|掩码|排列|ACC|NMI|ARI|迭代|单纯形误差|','|---|---:|---:|---:|---:|---:|---:|---:|']
    for r in rows:
        m=r['metrics'];report.append(f"|{r['normalization']}|{r['mask_seed']}|{r['permutation_seed']}|{m['ACC']:.6f}|{m['NMI']:.6f}|{m['ARI']:.6f}|{r['iterations']}|{r['simplex_error']:.2e}|")
    report+=['','## 基线排列检查','', '|排列种子|ACC|NMI|ARI|','|---:|---:|---:|---:|']
    for pseed in [-1,0,1,2]:
        group=[r for r in manifest['baseline_permutation_checks'] if r['permutation_seed']==pseed]
        m={k:np.mean([r['metrics'][k] for r in group]) for k in ['ACC','NMI','ARI']}
        report.append(f"|{pseed}|{m['ACC']:.6f}|{m['NMI']:.6f}|{m['ARI']:.6f}|")
    report+=['','## 解释与局限','',
        '官方初始化Z(:,1:7)=eye(7)，前7个样本参与初始化，且A初始为零导致首次SVD退化；排列差异不能自动归因为索引泄露。',
        '停止达标仅指官方目标相对变化阈值1e-3，不代表全局最优；上限条件iter>50实际允许51轮。',
        '基线使用3个sklearn聚类种子，PG使用20个MATLAB聚类种子；保留各自原生聚类流程，非逐随机流一致。',
        '基线排列检查重排固定图，图还原后完全一致；指标微小差异可能来自谱分解与KMeans。未测试连续Tucker重拟合排列稳定性。',
        '此前80.05%是CAL论文的对照数值，此处复现作者代码在我们的掩码上运行，不声称复现CAL的具体掩码或该数值。']
    (output/'实验报告.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
    print(json.dumps(groups,indent=2));print(output/'实验报告.md')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--evaluate',type=Path)
    args=parser.parse_args()
    if args.evaluate:evaluate(args.evaluate)
    else:prepare()

