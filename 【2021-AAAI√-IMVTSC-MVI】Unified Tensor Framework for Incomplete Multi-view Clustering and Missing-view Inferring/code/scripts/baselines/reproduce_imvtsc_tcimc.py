from pathlib import Path
import argparse,json,os,sys,subprocess
from datetime import datetime
import numpy as np, scipy.io as sio, torch
from sklearn.cluster import KMeans
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT));from src.loaders import load_dataset;from src.metrics import all_metrics
parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);parser.add_argument('--mask-root',type=Path);parser.add_argument('--matlab',default=os.environ.get('MATLAB_EXECUTABLE','matlab'));args=parser.parse_args()
mask_roots=sorted((ROOT/'reproduction/msrc_robust_tucker').glob('*'));md=args.mask_root or (mask_roots[-1] if mask_roots else None)
if md is None: raise FileNotFoundError('Pass --mask-root; no local fixed masks were found.')
out=args.output or ROOT/'reproduction/IMVTSC'/datetime.now().strftime('%Y%m%d_%H%M%S');(out/'inputs').mkdir(parents=True,exist_ok=True)
raw,y=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64');cases=[]
for s in range(3):
 a=torch.load(md/f'seed_{s}.pt',weights_only=True)['available'].numpy().astype(bool)
 for ps in [-1,3000+s]:
  o=np.arange(len(y)) if ps<0 else np.random.default_rng(ps).permutation(len(y));cid=len(cases)+1; z=np.empty((len(raw),1),object)
  for i,x in enumerate(raw):z[i,0]=x.numpy()[:,o]
  sio.savemat(out/'inputs'/f'case_{cid}.mat',{'raw_views':z,'available':a[o].astype(np.uint8),'order':o+1,'num_clusters':7});cases.append((cid,s,ps))
subprocess.run([args.matlab,'-batch',f"addpath('{(ROOT/'scripts/baselines').as_posix()}'); run_imvtsc_tcimc('{out.as_posix()}',struct(),[],'IMVTSC')"],check=True)
rows=[]
for p in out.glob('result_*.mat'):
 d=sio.loadmat(p,simplify_cells=True);ci=int(p.stem.split('_')[-1]);method=p.stem.split('_case_')[0][7:];case=next(x for x in cases if x[0]==ci); row={'method':method,'case':ci,'mask_seed':case[1],'perm':case[2],'status':str(d['status']),'seconds':float(d['seconds'])}
 if row['status']=='ok':
  e=np.asarray(d['embedding']);o=np.asarray(d['order']).reshape(-1)-1; sc=[all_metrics(y[o],KMeans(7,n_init=20,random_state=q).fit_predict(e)) for q in range(3)];row['metrics']={k:float(np.mean([x[k] for x in sc])) for k in ('ACC','NMI','ARI')}
 rows.append(row)
summary=[]
for m in ['IMVTSC']:
 for typ in ['原序','同步置乱']:
  rr=[r for r in rows if r['method']==m and ((r['perm']<0)==(typ=='原序')) and r['status']=='ok'];summary.append({'method':m,'order':typ,'n':len(rr),'metrics':{k:float(np.mean([r['metrics'][k] for r in rr])) for k in ('ACC','NMI','ARI')} if rr else {}})
(out/'results.json').write_text(json.dumps({'cases':cases,'rows':rows,'summary':summary},ensure_ascii=False,indent=2),encoding='utf8')
lines=['# IMVTSC-MVI 与 TCIMC：MSRC 50% 同步置乱审计','', '|方法|顺序|成功|ACC|NMI|ARI|','|---|---|---:|---:|---:|---:|']
for x in summary:
 q=x['metrics'];lines.append(f"|{x['method']}|{x['order']}|{x['n']}/3|"+'|'.join(f"{q[k]*100:.2f}%" if k in q else '失败' for k in ('ACC','NMI','ARI'))+'|')
lines+=['','使用作者公开优化器；三张固定 50% 缺失掩码，各自以原序与同步置乱运行。真实标签仅作事后评估。','', '源码轴审计：IMVTSC 虽先组成 `[N,N,V]`，但 `wshrinkObj(...,mode=1)` 随即以 `X2Yi(X,3)` 变换为 `[N,V,N]`，因此 FFT 实际在样本维 N 上执行；TCIMC 的主程序以 `mode=2` 对 `[N,N,V]` 直接 FFT，第三轴为视图维 V。']
(out/'实验报告.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
print(out)

