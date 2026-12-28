import argparse,json,time
from pathlib import Path
import numpy as np
from scipy.io import loadmat
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import normalized_mutual_info_score,adjusted_rand_score
from sklearn.metrics.cluster import contingency_matrix
from threadpoolctl import threadpool_limits
from tcsimvc import TCSIMVC

def main():
    root=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser()
    parser.add_argument('--data',default=str(root.parent/'reference/ATTMVC-main/dataset/NGs.mat'))
    parser.add_argument('--missing',type=float,default=.1)
    parser.add_argument('--seed',type=int,default=0)
    parser.add_argument('--anchors',type=int,default=10)
    parser.add_argument('--lam',type=float,default=.01)
    parser.add_argument('--mu',type=float,default=1.)
    parser.add_argument('--tau',type=float,default=.3)
    parser.add_argument('--max-iter',type=int,default=200)
    parser.add_argument('--prox',choices=['paper','exact','none'],default='paper')
    parser.add_argument('--output',default=str(root/'results/NGs'))
    args=parser.parse_args()
    if not 0<=args.missing<1: parser.error('missing must be in [0,1)')
    d=loadmat(args.data); y=np.asarray(d.get('gt',d.get('Y',d.get('y')))).ravel()
    xs=[np.asarray(x,float) for x in d['X'].ravel()]
    xs=[x.T if x.shape[1]==len(y) else x for x in xs]
    rng=np.random.default_rng(args.seed)
    mask=np.ones((len(xs),len(y)),bool)
    for row in mask: row[rng.choice(len(y),round(len(y)*args.missing),replace=False)]=False
    for i in np.flatnonzero(~mask.any(0)):
        t=rng.integers(len(xs)); donor=rng.choice(np.flatnonzero(mask[t]&(mask.sum(0)>1)))
        mask[t,i],mask[t,donor]=True,False
    # Observed-only feature standardization; this is an explicit implementation choice.
    for t,x in enumerate(xs):
        mean=x[mask[t]].mean(0); std=x[mask[t]].std(0,ddof=1)
        xs[t]=(x-mean)/np.maximum(std,1e-12); xs[t][~mask[t]]=0
    with threadpool_limits(1):
        start=time.time()
        model=TCSIMVC(len(np.unique(y)),args.anchors,args.lam,args.mu,args.tau,args.max_iter,seed=args.seed,prox=args.prox)
        labels=model.fit_predict(xs,mask)
    c=contingency_matrix(y,labels); r,col=linear_sum_assignment(-c)
    report=dict(ACC=100*c[r,col].sum()/len(y),NMI=100*normalized_mutual_info_score(y,labels),
        ARI=100*adjusted_rand_score(y,labels),converged=model.converged_,iterations=len(model.history_),
        seconds=time.time()-start,last=model.history_[-1],arguments=vars(args))
    out=Path(args.output); out.mkdir(parents=True,exist_ok=True)
    (out/'metrics.json').write_text(json.dumps(report,indent=2))
    (out/'history.json').write_text(json.dumps(model.history_,indent=2))
    np.savez_compressed(out/'prediction.npz',labels=labels,mask=mask,weights=model.weights_,consensus=model.consensus_)
    print(json.dumps(report,indent=2))

if __name__=='__main__': main()
