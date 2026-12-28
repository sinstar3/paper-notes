from pathlib import Path
import numpy as np, scipy.io as sio, torch, json, sys
from sklearn.cluster import KMeans
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT));from src.loaders import load_dataset;from src.metrics import all_metrics
base=sorted((ROOT/'reproduction/tcimc').iterdir())[-1];out=sorted((ROOT/'reproduction/tcimc_tuning').iterdir())[-1];raw,y=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64')
rows=[]
for d in sorted(out.glob('candidate_*')):
 if not (d/'result_TCIMC_case_1.mat').exists(): continue
 p=sio.loadmat(d/'parameters.mat',simplify_cells=True)['p'];z=sio.loadmat(d/'result_TCIMC_case_1.mat',simplify_cells=True)
 if str(z['status'])!='ok':continue
 e=np.asarray(z['embedding']);sc=[all_metrics(y,KMeans(7,n_init=20,random_state=q).fit_predict(e)) for q in range(3)];rows.append({'candidate':d.name,'parameters':{k:float(p[k]) for k in ('b','p','r','lambda','k')},'metrics':{k:float(np.mean([s[k] for s in sc])) for k in ('ACC','NMI','ARI')}})
rows.sort(key=lambda x:x['metrics']['ACC'],reverse=True);(out/'development_results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(rows[:5],ensure_ascii=False,indent=2))

