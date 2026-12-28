"""冻结 PIMVC 参数对全新 MSRC 50% 缺失掩码的配对验证。"""
from __future__ import annotations
import argparse, json, hashlib, sys
from pathlib import Path
import numpy as np
import scipy.io as sio
from scipy.stats import t as student_t
import torch
from sklearn.cluster import KMeans

ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT))
from src.loaders import load_dataset
from src.clustering import spectral_clustering_from_graph
from src.metrics import all_metrics

SEEDS=list(range(11000,11010)); FROZEN={'lambda':1,'beta':.1,'k':11,'max_iter':100}

def metric_mean(labels,predictions):
    rows=[{k:float(v) for k,v in all_metrics(labels,p).items() if k in ('ACC','NMI','ARI')} for p in predictions]
    return {k:float(np.mean([x[k] for x in rows])) for k in rows[0]}

def visible_adaptive_graph(x: np.ndarray, visible: np.ndarray, neighbors: int=10) -> np.ndarray:
    """与历史 0.7556 输入图相同的、只在可见样本上构建的自适应近邻图。"""
    ids=np.flatnonzero(visible); values=x[:,ids]; count=len(ids); local=np.zeros((count,count))
    if count>1:
        distance=np.maximum((values*values).sum(0)[:,None]+(values*values).sum(0)[None,:]-2*values.T@values,0)
        np.fill_diagonal(distance,np.inf); k=min(neighbors,count-1); order=np.argsort(distance,axis=1); selected=np.take_along_axis(distance,order[:,:k],axis=1)
        reference=np.take_along_axis(distance,order[:,k:k+1],axis=1) if k<count-1 else selected.max(1,keepdims=True)
        weights=np.maximum(reference-selected,0); totals=weights.sum(1,keepdims=True)
        weights=np.divide(weights,totals,out=np.full_like(weights,1/k),where=totals>np.finfo(float).eps)
        local[np.arange(count)[:,None],order[:,:k]]=weights
    full=np.zeros((len(visible),len(visible))); full[np.ix_(ids,ids)]=local
    return full

def prepare(out:Path):
    out.mkdir(parents=True); (out/'inputs').mkdir()
    raw,labels=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64')
    normalized,_=load_dataset(ROOT/'data/MSRC.mat',normalization='author_l2',dtype='float64')
    rows=[]
    for case_id,seed in enumerate(SEEDS,1):
        gen=np.random.default_rng(seed); available=gen.random((len(labels),len(raw)))<.5
        for i in np.flatnonzero(~available.any(1)): available[i,gen.integers(len(raw))]=True
        # 历史强基线：各可见子集用距离自适应 10-NN，之后跨视图平均并对称化。
        graphs=[visible_adaptive_graph(x.numpy(),available[:,v],10) for v,x in enumerate(normalized)]
        counts=sum(available[:,v,None]&available[None,:,v] for v in range(len(raw)))
        graph=np.sum(graphs,axis=0)/np.maximum(counts,1); graph=(graph+graph.T)/2; np.fill_diagonal(graph,0)
        direct=metric_mean(labels,[spectral_clustering_from_graph(graph,7,random_state=s) for s in (0,1,2)])
        cells=np.empty((len(raw),1),dtype=object)
        for v,x in enumerate(raw): cells[v,0]=x.numpy()
        sio.savemat(out/'inputs'/f'case_{case_id}.mat',{'raw_views':cells,'available':available.astype(np.uint8),'order':np.arange(len(labels))+1,'num_clusters':7},do_compression=True)
        rows.append({'case_id':case_id,'mask_seed':seed,'available_sha256':hashlib.sha256(available.tobytes()).hexdigest(),'direct_input':direct})
    manifest={'purpose':'独立保留掩码：生成后未用于任何参数选择。','mask_generator':'numpy.default_rng(seed).random()<0.5；全缺失样本随机补一个可见视图。','seeds':SEEDS,'pimvc_frozen_parameters':FROZEN,'direct_input':'author_l2 特征；各可见子集距离自适应 10-NN，再跨视图平均、对称化、去对角；谱聚类 seeds=0,1,2。','cases':rows}
    (out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')

def evaluate(out:Path):
    manifest=json.loads((out/'manifest.json').read_text(encoding='utf8')); _,labels=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64')
    rows=[]
    for case in manifest['cases']:
        d=sio.loadmat(out/f"result_PIMVC_case_{case['case_id']}.mat",simplify_cells=True)
        if str(d['status'])!='ok': raise RuntimeError(str(d['message']))
        emb=np.asarray(d['embedding'],float)
        pimvc=metric_mean(labels,[KMeans(n_clusters=7,n_init=20,random_state=s).fit_predict(emb) for s in (0,1,2)])
        rows.append({'case_id':case['case_id'],'seed':case['mask_seed'],'direct_input':case['direct_input'],'PIMVC':pimvc,'delta_acc':pimvc['ACC']-case['direct_input']['ACC']})
    summary={method:{k:float(np.mean([r[method][k] for r in rows])) for k in ('ACC','NMI','ARI')} for method in ('direct_input','PIMVC')}
    delta=np.asarray([r['delta_acc'] for r in rows]); summary['delta_acc']=float(delta.mean()); summary['delta_acc_std']=float(delta.std(ddof=1)); summary['pimvc_wins']=int(sum(delta>0))
    margin=student_t.ppf(.975,len(delta)-1)*delta.std(ddof=1)/np.sqrt(len(delta)); summary['delta_acc_95ci']=[float(delta.mean()-margin),float(delta.mean()+margin)]
    (out/'results.json').write_text(json.dumps({'manifest':manifest,'rows':rows,'summary':summary},ensure_ascii=False,indent=2),encoding='utf8')
    report=['# PIMVC 冻结参数：独立 MSRC 50% 缺失掩码验证','',manifest['purpose'],'', '|方法|ACC|NMI|ARI|','|---|---:|---:|---:|']
    for method in ('direct_input','PIMVC'):
        m=summary[method]; report.append(f"|{method}|{m['ACC']:.4f}|{m['NMI']:.4f}|{m['ARI']:.4f}|")
    report += ['',f"配对平均 ACC 差（PIMVC − 输入图）：{summary['delta_acc']:.4f}（标准差 {summary['delta_acc_std']:.4f}，均值 95% t 区间 [{summary['delta_acc_95ci'][0]:.4f}, {summary['delta_acc_95ci'][1]:.4f}]）；PIMVC 胜出 {summary['pimvc_wins']}/10 张掩码。",'', 'PIMVC 参数已在旧 case-1 上冻结；本批掩码未参与搜索。']
    (out/'实验报告.md').write_text('\n'.join(report)+'\n',encoding='utf8'); print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=('prepare','evaluate'));p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    prepare(a.output) if a.action=='prepare' else evaluate(a.output)
