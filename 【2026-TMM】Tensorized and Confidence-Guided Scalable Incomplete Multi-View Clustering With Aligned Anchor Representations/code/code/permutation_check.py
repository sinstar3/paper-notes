from pathlib import Path
import json
import numpy as np
from scipy.io import loadmat
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import normalized_mutual_info_score, adjusted_rand_score
from sklearn.metrics.cluster import contingency_matrix
from threadpoolctl import threadpool_limits
from tcsimvc import TCSIMVC
root=Path(__file__).resolve().parent
original=root/'results/NGs_p05_tuning/screen/seed0_m25_l0.001_mu0.1_t0.3'
d=loadmat(root.parent/'reference/ATTMVC-main/dataset/NGs.mat')
y=d['gt'].ravel(); xs=[np.asarray(x.T,float) for x in d['X'].ravel()]
old=np.load(original/'prediction.npz'); mask=old['mask']; old_labels=old['labels']
for t,x in enumerate(xs):
 mean=x[mask[t]].mean(0); std=x[mask[t]].std(0,ddof=1)
 xs[t]=(x-mean)/np.maximum(std,1e-12); xs[t][~mask[t]]=0
out=root/'results/NGs_p05_permutation'; out.mkdir(parents=True,exist_ok=True)
results=[]
with threadpool_limits(1):
 for seed in [1,2,3,4,5]:
  perm=np.random.default_rng(seed).permutation(len(y))
  model=TCSIMVC(5,25,.001,.1,.3,seed=0)
  labels=model.fit_predict([x[perm] for x in xs],mask[:,perm])
  restored=np.empty_like(labels); restored[perm]=labels
  c=contingency_matrix(y,restored); r,col=linear_sum_assignment(-c)
  row=dict(permutation_seed=seed,ACC=100*c[r,col].sum()/len(y),NMI=100*normalized_mutual_info_score(y,restored),ARI=100*adjusted_rand_score(y,restored),agreement_ARI=adjusted_rand_score(old_labels,restored),converged=model.converged_,iterations=len(model.history_),last=model.history_[-1])
  results.append(row); np.savez_compressed(out/f'permutation_{seed}.npz',permutation=perm,labels_restored=restored,mask=mask)
  print(json.dumps(row),flush=True)
(out/'results.json').write_text(json.dumps(results,indent=2))
