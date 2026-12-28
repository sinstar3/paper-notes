"""AGLSR 官方参数网格：完整数据校验、两种缺失协议、标签择优与独立验证分开。"""
from pathlib import Path
import argparse
import json
import hashlib
import shutil
import sys
from datetime import datetime
import numpy as np
import scipy.io as sio
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from src.metrics import all_metrics


def prepare():
    source=sorted((ROOT/'reproduction/gsr_aglsr').glob('*/aglsr_convergence_cached'))[-1]
    out=ROOT/'reproduction/aglsr_parameter_search'/datetime.now().strftime('%Y%m%d_%H%M%S')
    out.mkdir(parents=True)
    shutil.copyfile(source/'inputs.mat',out/'inputs.mat')
    shutil.copytree(source/'adapters',out/'adapters')
    grid=[dict(knn=k,normalization=norm,lambda2=l2,lambda3=l3)
          for norm in ['author','matched_l2'] for k in [15,20]
          for l2 in [100000,10000,1000,100,10,1,.1,.01]
          for l3 in [.01,.1,1,10,100,1000,10000,100000] if l2>l3]
    grid += [dict(knn=k,normalization=norm,lambda2=l2,lambda3=l3)
             for norm in ['author','matched_l2'] for k in [5,10,25]
             for l2 in [100000,10000,1000,100,10,1,.1,.01]
             for l3 in [.01,.1,1,10,100,1000,10000,100000] if l2>l3]
    cc=np.empty((len(grid),1),dtype=object)
    for i,g in enumerate(grid):cc[i,0]=g
    sio.savemat(out/'grid.mat',dict(configs=cc))
    sio.savemat(out/'extended_ids.mat',dict(config_ids=np.arange(113,len(grid)+1)))
    manifest=dict(grid=grid,max_iterations=200,source_inputs=str(source/'inputs.mat'),
        labels='真实标签只在评价中用于模拟文献最优参数选择；这种结果是标签择优成绩，不是独立泛化成绩。',
        oagl_commit='b21d2507a4dd592b17a9bb0e6a5c2d998b5ebfd2',
        data_audit='OAGL 公开 MSRC 数据的五视图与全部标签逐元素匹配本项目数据',
        oagl_mask='rand(state,1); 每视图 randperm(n)，保留前 floor(n*0.5)；不修复全缺失样本',
        missing_adaptations=['zero_features','observed_graph'],
        protocol_recovered=False,reason='OAGL公开文件树不包含AGLSR对比代码或参数；当前只能恢复数据和OAGL掩码生成协议',
        data_sha256=hashlib.sha256((ROOT/'data/MSRC.mat').read_bytes()).hexdigest(),
        adapter_sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (out/'adapters').glob('*.m')})
    (out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    print(out)


def evaluate(out,stage):
    from src.loaders import load_dataset
    _,labels=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64')
    manifest=json.loads((out/'manifest.json').read_text(encoding='utf-8'))
    manifest['adapter_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (out/'adapters').glob('*.m')}
    snapshots=out/'source_snapshots';snapshots.mkdir(exist_ok=True)
    for source in [Path(__file__),ROOT/'scripts/baselines/run_aglsr_search_impl.m']:
        shutil.copyfile(source,snapshots/source.name)
    manifest['runner_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in snapshots.iterdir()}
    rows=[]
    for p in sorted(out.glob(f'{stage}_*.mat')):
        d=sio.loadmat(p,simplify_cells=True)
        if 'config_id' not in d:continue
        row=dict(config_id=int(d['config_id']),case_id=int(d['case_id']),policy=str(d['policy']),status=str(d['status']),seconds=float(d['seconds']))
        case=row['case_id']
        row['protocol']=('complete' if case==0 else 'project_selection' if case in [1,3,5] else 'oagl_selection' if case==7 else
                         'project_permuted' if 8<=case<=10 else 'oagl_permuted' if case==11 else 'fresh_masks' if 12<=case<=21 else 'complete_permuted')
        row.update(manifest['grid'][row['config_id']-1])
        row['iteration_cap']=int(d.get('iteration_cap',200))
        if row['status']=='ok':
            order=np.asarray(d['order'],dtype=int).ravel()-1
            row['metrics']={k:float(v) for k,v in all_metrics(labels[order],d['prediction']).items() if k in ['ACC','NMI','ARI']}
            curve=np.asarray(d['curve']).ravel()
            row['iterations']=len(curve)
            row['relative_change']=float(abs(curve[-1]-curve[-2])/max(abs(curve[-1]),1e-30))
            row['converged']=len(curve)>2 and row['relative_change']<1e-4
        else:row['message']=str(d['message'])
        rows.append(row)
    groups=[]
    for policy,protocol in sorted(set((r['policy'],r['protocol']) for r in rows)):
        for cid in sorted(set(r['config_id'] for r in rows if r['policy']==policy and r['protocol']==protocol)):
            rr=[r for r in rows if r['policy']==policy and r['protocol']==protocol and r['config_id']==cid and r['status']=='ok']
            if not rr:continue
            g=dict(config_id=cid,policy=policy,protocol=protocol,cases=len(rr),converged=sum(r['converged'] for r in rr),**manifest['grid'][cid-1])
            g['metrics']={k:float(np.mean([r['metrics'][k] for r in rr])) for k in ['ACC','NMI','ARI']}
            groups.append(g)
    selected=[]
    for policy,protocol in sorted(set((g['policy'],g['protocol']) for g in groups)):
        for norm in ['author','matched_l2']:
            ranked=sorted([g for g in groups if g['policy']==policy and g['protocol']==protocol and g['normalization']==norm],key=lambda g:(-g['metrics']['ACC'],g['config_id']))
            selected+=ranked[:3]
    if stage=='validation':selected=groups
    verification={}
    if (out/'verification.mat').exists():
        verification={k:np.asarray(v).tolist() for k,v in sio.loadmat(out/'verification.mat',simplify_cells=True).items() if not k.startswith('__')}
    (out/f'{stage}_results.json').write_text(json.dumps(dict(manifest=manifest,rows=rows,groups=groups,selected=selected,verification=verification),ensure_ascii=False,indent=2),encoding='utf-8')
    lines=[f'# AGLSR 参数搜索：{stage}','',manifest['labels'],'',
        '| 协议 | 缺失适配 | 归一化 | 邻居数 | λ₂ | λ₃ | 案例数 | 收敛数 | ACC | NMI | ARI |','|---|---|---|---|---|---|---|---|---|---|---|']
    for g in selected:
        lines.append('| '+' | '.join([g['protocol'],g['policy'],g['normalization'],str(g['knn']),str(g['lambda2']),str(g['lambda3']),str(g['cases']),str(g['converged'])]+[f"{100*g['metrics'][k]:.2f}%" for k in ['ACC','NMI','ARI']])+' |')
    lines+=['',f'总配置结果 {len(rows)}，失败 {sum(r["status"]!="ok" for r in rows)}。',
        '缺失协议：项目既有三张掩码保证每个样本至少一视图；OAGL作者掩码不修复全缺失样本。完整数据阶段无缺失。',
        'OAGL对比所用AGLSR适配和参数尚未公开恢复；这些结果不能声称精确复现论文表。']
    lines+=['','全部配置、停止条件、运行代码与适配文件哈希见同名结构化结果 JSON。缺失网格使用作者入口的 10 轮筛选，冻结参数复查上限为 200 轮。']
    report_name={'complete':'完整数据参数搜索报告','missing':'两百轮先导缺失搜索报告','missing_grid':'缺失数据参数搜索报告','validation':'冻结参数收敛与独立验证报告'}[stage]
    (out/f'{report_name}.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    if stage in ['complete','missing','missing_grid']:
        ids=np.unique([g['config_id'] for g in selected])
        sio.savemat(out/f'{stage}_selected.mat',dict(config_ids=ids))
        winners=[]
        for g in selected:
            key=(g['policy'],g['protocol'],g['normalization'])
            if not any((w['policy'],w['protocol'],w['normalization'])==key for w in winners):winners.append(g)
        sio.savemat(out/f'{stage}_best.mat',dict(config_ids=np.unique([g['config_id'] for g in winners])))
        pairs=sorted(set((g['config_id'],g['policy']) for g in winners))
        paircell=np.empty((len(pairs),1),dtype=object)
        for i,(cid,policy) in enumerate(pairs):paircell[i,0]=dict(config_id=cid,policy=policy)
        sio.savemat(out/f'{stage}_best_pairs.mat',dict(pairs=paircell))
        (out/f'{stage}_frozen_best.json').write_text(json.dumps(winners,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(dict(count=len(rows),selected=selected),ensure_ascii=False,indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['prepare','evaluate']);p.add_argument('--output',type=Path)
    p.add_argument('--stage',default='complete');a=p.parse_args()
    if a.action=='prepare':prepare()
    else:evaluate(a.output,a.stage)

