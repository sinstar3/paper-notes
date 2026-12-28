"""复现两种作者模型：固定已有缺失掩码，保存来源、适配和置乱对照。"""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import shutil
import sys
from datetime import datetime
import numpy as np
import scipy.io as sio
import torch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.loaders import load_dataset
from src.metrics import all_metrics


def cache_aglsr_distances(text):
    """缓存代数完全相同的距离计算，保留原始标量求和次序。"""
    feature_cache='''cachedFeatureDD=cell(1,viewNum);
    for v=1:viewNum
        cachedFeatureDD{v}=zeros(sampleNum);
        for i=1:sampleNum
            for j=1:sampleNum
                cachedFeatureDD{v}(i,j)=norm(X{v}(:,i)-X{v}(:,j))^2;
            end
        end
    end
    '''
    text=text.replace('%% initialize S: Constructing the SIG matrices',feature_cache+'%% initialize S: Constructing the SIG matrices')
    f_cache='''cachedFDD=zeros(sampleNum);
        for i=1:sampleNum
            for j=1:sampleNum
                cachedFDD(i,j)=norm(F(i,:)-F(j,:))^2;
            end
        end
        '''
    text=text.replace('%% update S_v',f_cache+'%% update S_v')
    text=text.replace('norm(X{v}(:,i) - X{v}(:,j))^2 + lamda(2) / alpha(v) * ( norm(F(i, :) - F(j, :))^2)',
                      'cachedFeatureDD{v}(i,j) + lamda(2) / alpha(v) * cachedFDD(i,j)')
    text=text.replace('cost_function(X, S, F, SumL, R, Y, lamda)',
                      'cost_function(X, S, F, SumL, R, Y, lamda, cachedFeatureDD)')
    text=text.replace('cost_function(X, S, F, sumL, R, Y, lamda)',
                      'cost_function(X, S, F, sumL, R, Y, lamda, cachedFeatureDD)')
    text=text.replace('nor = norm(X{v}(:, i) - X{v}(:, j));', 'norSquared = cachedFeatureDD{v}(i,j);')
    text=text.replace('nor^2 * S{v}(i,j)', 'norSquared * S{v}(i,j)')
    return text


def prepare(aglsr_cap=20, cache_distances=False):
    out = ROOT / 'reproduction/gsr_aglsr' / datetime.now().strftime('%Y%m%d_%H%M%S')
    out.mkdir(parents=True)
    adapters = out / 'adapters'
    adapters.mkdir()
    upstream = {}
    for name in ['GSRIMC', 'AGLSR']:
        folder = ROOT / 'third_party' / name
        upstream[name] = dict(commit=(subprocess.check_output(
            ['git', '-C', str(folder), 'rev-parse', 'HEAD'], text=True).strip()
            if (folder / '.git').exists() else None),
            source_sha256={str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
                           for p in folder.rglob('*.m')})
    # 仅以代数等价表达去除未随作者仓库发布的 Tensor Toolbox 依赖。
    text = (ROOT/'third_party/GSRIMC/EMLIMC.m').read_text(encoding='utf-8',errors='replace')
    text = text.replace('EMLIMC(', 'GSRIMC_compat(')
    text = text.replace('ttemp = tenmat(D_tensor,3);\n    D_norm = ttemp.data;\n    D_norm = sqrt(sum(D_norm.^2));',
                        'D_norm = sqrt(sum(D_tensor.^2,3));')
    assert 'tenmat(' not in text
    (adapters/'GSRIMC_compat.m').write_text(text, encoding='utf-8')
    # 保留优化代码；增加结果输出，并把 parfor 改为串行 for，便于确定性执行。
    text = (ROOT/'third_party/AGLSR/AGLSR.m').read_text(encoding='utf-8')
    text = text.replace('function result = AGLSR(X, bNorm, knn, gnd, maxIter, lamda)',
        'function [result,prediction,objective,S,F] = AGLSR_compat(X, bNorm, knn, gnd, maxIter, lamda, available, graphOnly)')
    text = text.replace('parfor ', 'for ')
    text = text.replace('[S{v}, ~] = InitializeSIGs(X{v}, knn, 0);',
        "if graphOnly\n            ids=find(available(:,v));\n            S{v}=zeros(sampleNum);\n            S{v}(ids,ids)=InitializeSIGs(X{v}(:,ids),knn,0);\n        else\n            [S{v}, ~] = InitializeSIGs(X{v}, knn, 0);\n        end")
    text = text.replace('[~, idx] = sort(DD, 2);',
        "if graphOnly\n                ids=find(available(:,v));\n                DD=DD(ids,ids);\n            else\n                ids=1:sampleNum;\n            end\n            [~, idx] = sort(DD, 2);")
    text = text.replace('for i = 1:sampleNum\n                id = idx(i, 2 : knn + 2);',
                         'for i = 1:length(ids)\n                id = idx(i, 2 : knn + 2);')
    text = text.replace('S{v}(i,id) = (di(knn + 1)', 'S{v}(ids(i),ids(id)) = (di(knn + 1)')
    text = text.replace('clear F Y S R;', 'prediction=I; objective=error(1:iter);')
    assert 'prediction=I' in text and 'S{v}(ids(i),ids(id))' in text
    if cache_distances:
        text=cache_aglsr_distances(text)
    (adapters/'AGLSR_compat.m').write_text(text, encoding='utf-8')
    raw, labels = load_dataset(ROOT/'data/MSRC.mat', normalization='none', dtype='float64')
    cells=np.empty((len(raw),1),dtype=object)
    for v,x in enumerate(raw): cells[v,0]=x.numpy()
    source=sorted((ROOT/'reproduction/msrc_robust_tucker').iterdir())[-1]
    cases=[]
    mask_hashes={}
    for seed in [0,1,2]:
        a=torch.load(source/f'seed_{seed}.pt',weights_only=True)['available'].numpy()
        mask_hashes[str(seed)]=hashlib.sha256(a.tobytes()).hexdigest()
        for perm in [-1,0]:
            order=np.arange(len(labels)) if perm==-1 else np.random.default_rng(1000+seed).permutation(len(labels))
            cases.append(dict(mask_seed=seed,permutation_seed=perm,available=a[order].astype(np.uint8),order=order+1))
    cc=np.empty((len(cases),1),dtype=object)
    for i,c in enumerate(cases): cc[i,0]=c
    sio.savemat(out/'inputs.mat',dict(raw_views=cells,cases=cc,num_clusters=7),do_compression=True)
    manifest=dict(upstream=upstream,data_sha256=hashlib.sha256((ROOT/'data/MSRC.mat').read_bytes()).hexdigest(),
        mask_source=str(source.relative_to(ROOT)),mask_hashes=mask_hashes,
        cases=[{k:v for k,v in c.items() if k not in ['available','order']} for c in cases],
        gsr_parameters=[[.01,.1,1],[.01,1,.001],[.01,1000,.001]],
        parameter_note='GSR 作者入口没有 MSRC 配置；三组预先固定的作者示例参数，不按当前标签择优。AGLSR 用作者默认 [1,10000,100]。',
        aglsr_policies=['zero_features','observed_graph'],normalizations=['matched_l2','author'],
        aglsr_iteration_cap=aglsr_cap,cached_distances=cache_distances,
        timing_scope='完整模型求解与聚类耗时，使用独立计时句柄',
        labels='优化只传合成七类标签；真实标签仅在 Python 评价中使用',
        gsr_tsvd='[N,N,V] 经 shiftdim 变为 [N,V,N]，沿第三维样本轴 FFT',
        adapter_changes=['GSR tenmat 模三展开求列范数改成 sqrt(sum(D.^2,3))，代数等价',
            'AGLSR 串行化 parfor，输出预测、目标序列和图',
            'AGLSR zero_features：缺失特征置零；observed_graph：初始化和每次更新只构造可见样本子图，其余位置为零'],
        kmeans_seeds=list(range(20)),kmeans_replicates=50)
    if cache_distances:
        manifest['adapter_changes'].append('缓存与原始逐对 norm 平方完全相同的特征及嵌入距离，保留原始标量求和次序')
    (out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    print(out)


def evaluate(out):
    manifest=json.loads((out/'manifest.json').read_text(encoding='utf-8'))
    snapshots=out/'source_snapshots'
    snapshots.mkdir(exist_ok=True)
    for p in [Path(__file__),ROOT/'scripts/baselines/run_gsr_aglsr_impl.m',ROOT/'scripts/baselines/verify_gsr_aglsr_impl.m']:
        if p.suffix=='.py' or not (snapshots/p.name).exists():
            shutil.copyfile(p,snapshots/p.name)
    manifest['runner_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in snapshots.iterdir()}
    manifest['adapter_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (out/'adapters').glob('*.m')}
    _, labels=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64')
    label_runs=int(1+np.sum(np.asarray(labels)[1:]!=np.asarray(labels)[:-1]))
    rows=[]
    for path in sorted(out.glob('result_*.mat')):
        d=sio.loadmat(path,simplify_cells=True)
        row={k:d[k] for k in ['method','normalization','policy','case_id','parameter_id','status','message','seconds']}
        if isinstance(row['message'],np.ndarray) and row['message'].size==0:
            row['message']=''
        row.update(manifest['cases'][int(d['case_id'])-1])
        row['timing_scope']=manifest.get('timing_scope','AGLSR 的 seconds 是末轮耗时（原作者嵌套 tic 重置计时）；GSR 是求解及聚类耗时')
        if row['status']=='ok':
            order=np.asarray(d['order'],dtype=int).reshape(-1)-1
            predictions=np.asarray(d['predictions'])
            if predictions.ndim==1: predictions=predictions[:,None]
            vals=[{k:float(v) for k,v in all_metrics(labels[order],p).items() if k in ['ACC','NMI','ARI']}
                  for p in predictions.T]
            row['metrics']={k:float(np.mean([x[k] for x in vals])) for k in vals[0]}
            row['cluster_std']={k:float(np.std([x[k] for x in vals])) for k in vals[0]}
            curve=np.asarray(d['curve']).reshape(-1)
            row.update(iterations=len(curve),last_curve=float(curve[-1]),curve=curve.tolist())
            row['stopped_before_cap']=len(curve)<int(d['iteration_cap'])
            row['iteration_cap']=int(d['iteration_cap'])
            row['final_relative_change']=float(abs(curve[-1]-curve[-2])/max(abs(curve[-1]),1e-30)) if len(curve)>1 else None
            row['converged']=bool(curve[-1]<1e-6) if row['method']=='GSRIMC' else bool(len(curve)>2 and row['final_relative_change']<1e-4)
        rows.append(row)
    groups=[]
    keys=['method','normalization','policy','parameter_id','permutation_seed']
    for key in sorted(set(tuple(r[k] for k in keys) for r in rows)):
        selected=[r for r in rows if tuple(r[k] for k in keys)==key]
        good=[r for r in selected if r['status']=='ok']
        group=dict(zip(keys,key)); group['successful_cases']=len(good)
        if good:
            group['metrics']={k:float(np.mean([r['metrics'][k] for r in good])) for k in ['ACC','NMI','ARI']}
            group['mask_std']={k:float(np.std([r['metrics'][k] for r in good])) for k in ['ACC','NMI','ARI']}
            group['iterations']=[r['iterations'] for r in good]
            group['reached_cap']=sum(not r['stopped_before_cap'] for r in good)
            group['converged_cases']=sum(r['converged'] for r in good)
        groups.append(group)
    verification={}
    if (out/'verification.mat').exists():
        verification={k:np.asarray(v).tolist() for k,v in sio.loadmat(out/'verification.mat',simplify_cells=True).items() if not k.startswith('__')}
    if out.name=='aglsr_convergence_cached':
        checks=[]
        for ref in sorted((out.parent/'aglsr_convergence_check').glob('result_*.mat')):
            if not (out/ref.name).exists(): continue
            a=sio.loadmat(ref,simplify_cells=True);b=sio.loadmat(out/ref.name,simplify_cells=True)
            if a['status']!='ok' or b['status']!='ok': continue
            curve_error=float(np.max(np.abs(np.asarray(a['curve'])-np.asarray(b['curve']))))
            identical=bool(np.array_equal(a['predictions'],b['predictions']))
            checks.append(dict(file=ref.name,curve_error=curve_error,identical_predictions=identical))
            assert identical and curve_error<1e-10, '缓存版未通过原始200轮结果的一致性核验'
        verification['cached_vs_native_200']=checks
    result=dict(manifest=manifest,rows=rows,groups=groups,verification=verification,label_contiguous_runs=label_runs)
    (out/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=lambda x:x.item()),encoding='utf-8')
    lines=['# GSRIMC 与 AGLSR：MSRC 50% 缺失复现','',
        '固定此前三张缺失掩码；置乱同步作用于全部视图和掩码。表中指标先平均每张掩码的聚类重复，再平均三张掩码。',
        '', '**GSRIMC 使用样本轴 FFT/t-SVD，按本项目要求仅作为索引敏感性诊断对照。AGLSR 官方模型不含缺失接口，以下是明确记录的适配实验，不能声称复现了 OAGL 表中的 92.38%。**',
        '',manifest['parameter_note'],'',
        '| 模型 | 归一化 | 缺失适配 | 参数组 | 置乱 | 成功数 | ACC | NMI | ARI |',
        '|---|---|---|---|---|---|---|---|---|']
    policy_names={'native':'原生掩码','zero_features':'缺失特征置零','observed_graph':'可见子图补零'}
    for g in groups:
        m=g.get('metrics',{})
        lines.append('| '+ ' | '.join([g['method'],{'author':'作者归一化','matched_l2':'匹配 L2'}[g['normalization']],policy_names[g['policy']],
            str(g['parameter_id']),'原序' if g['permutation_seed']==-1 else '随机置乱',str(g['successful_cases'])]+[f"{m[k]*100:.2f}%" if k in m else '失败' for k in ['ACC','NMI','ARI']])+' |')
    lines+=['','## 来源和适配','']
    for name, info in manifest['upstream'].items(): lines.append(f"- {name}：固定提交 `{info['commit']}`，完整 MATLAB 文件哈希见 manifest.json。")
    lines += ['- '+x for x in manifest['adapter_changes']]
    lines+=['','## 运行状态','',f'共 {len(rows)} 个配置结果，失败 {sum(r["status"]!="ok" for r in rows)} 个。',
        f"GSR 曲线为原作者停止残差；AGLSR 曲线为原作者目标函数，二者不能直接比较。AGLSR 最大 {manifest.get('aglsr_iteration_cap',20)} 轮，GSR 最大 120 轮。",
        '真实标签不参与优化；合成标签仅指定七类及满足作者评价接口。没有使用真实标签选择参数。',
        'GSR 的三组参数编号 1/2/3 分别为 [0.01,0.1,1]、[0.01,1,0.001]、[0.01,1000,0.001]。',
        'AGLSR 原序和置乱结果允许谱分解符号、退化子空间和逐行离散更新引起差异；差异本身不能直接归因于 FFT。']
    for r in rows:
        if r['status']!='ok': lines.append(f"- 失败：{r['method']}，案例 {r['case_id']}：{r['message']}")
    if verification:
        lines+=['','## 数值核验','', '```json',json.dumps(verification,ensure_ascii=False,indent=2),'```']
    lines+=['',f'原始数据标签包含 {label_runs} 个连续同类段（共七类）。该统计仅用于事后解释索引敏感性，没有传给优化器。']
    lines+=['','## 停止条件','', '| 模型 | 归一化 | 缺失适配 | 参数组 | 置乱 | 迭代轮数 | 到达上限数量 |', '|---|---|---|---|---|---|---|']
    for g in groups:
        lines.append('| '+' | '.join([g['method'],{'author':'作者归一化','matched_l2':'匹配 L2'}[g['normalization']],policy_names[g['policy']],str(g['parameter_id']),
            '原序' if g['permutation_seed']==-1 else '随机置乱',str(g.get('iterations',[])),str(g.get('reached_cap',0))])+' |')
    (out/'实验报告.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps(groups,ensure_ascii=False,indent=2,default=lambda x:x.item()))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['prepare','evaluate'])
    parser.add_argument('--output',type=Path)
    parser.add_argument('--aglsr-cap',type=int,default=20)
    parser.add_argument('--cache-distances',action='store_true')
    args=parser.parse_args()
    if args.action=='prepare':
        if args.aglsr_cap<3: parser.error('--aglsr-cap 必须至少为3')
        prepare(args.aglsr_cap,args.cache_distances)
    else: evaluate(args.output)

