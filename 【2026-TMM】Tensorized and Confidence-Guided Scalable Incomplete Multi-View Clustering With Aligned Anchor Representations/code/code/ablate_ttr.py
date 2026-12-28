from pathlib import Path
import json
import numpy as np
from scipy.io import loadmat
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import normalized_mutual_info_score, adjusted_rand_score
from sklearn.metrics.cluster import contingency_matrix
from threadpoolctl import threadpool_limits
from tcsimvc import TCSIMVC

root = Path(__file__).resolve().parent
source = root/'results/NGs_p05_tuning/screen/seed0_m25_l0.001_mu0.1_t0.3/prediction.npz'
data = loadmat(root.parent/'reference/ATTMVC-main/dataset/NGs.mat')
y = data['gt'].ravel()
views = [np.asarray(x.T, float) for x in data['X'].ravel()]
mask = np.load(source)['mask']
for t, x in enumerate(views):
    mean = x[mask[t]].mean(axis=0)
    std = x[mask[t]].std(axis=0, ddof=1)
    views[t] = (x-mean)/np.maximum(std,1e-12)
    views[t][~mask[t]] = 0
out = root/'results/NGs_p05_no_ttr'
out.mkdir(parents=True, exist_ok=True)
results = []
original_labels = None
with threadpool_limits(1):
    for seed in range(6):
        perm = np.arange(len(y)) if seed == 0 else np.random.default_rng(seed).permutation(len(y))
        model = TCSIMVC(5, 25, .001, .1, .3, seed=0, prox='none')
        labels = model.fit_predict([x[perm] for x in views], mask[:,perm])
        restored = np.empty_like(labels)
        restored[perm] = labels
        if seed == 0:
            original_labels = restored.copy()
        c = contingency_matrix(y, restored)
        rows, cols = linear_sum_assignment(-c)
        result = dict(permutation_seed=seed, ACC=100*c[rows,cols].sum()/len(y),
                      NMI=100*normalized_mutual_info_score(y,restored),
                      ARI=100*adjusted_rand_score(y,restored),
                      agreement_ARI=adjusted_rand_score(original_labels,restored),
                      converged=model.converged_,iterations=len(model.history_),last=model.history_[-1])
        results.append(result)
        np.savez_compressed(out/f'permutation_{seed}.npz',permutation=perm,labels_restored=restored,mask=mask)
        (out/'results.json').write_text(json.dumps(results,indent=2))
        print(json.dumps(result),flush=True)
