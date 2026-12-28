"""Independent implementation of supplied TCSIMVC equations (23)--(36)."""
import numpy as np
from sklearn.cluster import KMeans


def polar(x):
    u, _, vh = np.linalg.svd(x, full_matrices=False)
    return u @ vh


def shrink_rows(x, threshold):
    return x*np.maximum(0, 1-threshold/np.maximum(np.linalg.norm(x,axis=1),1e-30))[:,None]


def ttr_prox(x, rho, tau, mode='paper'):
    if mode == 'none':
        return x.copy()
    # x: views x samples x anchors; Phi(x): anchors x views x samples.
    f = np.fft.fft(x.transpose(2,0,1),axis=2).transpose(2,0,1)
    u,s,vh = np.linalg.svd(f,full_matrices=False)
    omega = 1/(rho*tau)
    if mode == 'paper':
        # Literal Eq.(35), same threshold pattern as ATTMVC helper.
        shrunk = np.where(s<=omega,0,np.where(s<=tau+omega/2,s-omega,s))
    elif mode == 'exact':
        # Global minimizer of Eq.(34): compare both piecewise minima.
        low = np.clip(s-omega,0,tau)
        high = np.maximum(s,tau)
        cost_low = .5*(low-s)**2 + np.minimum(low/tau,1)/rho
        cost_high = .5*(high-s)**2 + np.minimum(high/tau,1)/rho
        shrunk = np.where(cost_low<=cost_high,low,high)
    else:
        raise ValueError('Unknown proximal mode')
    out = (u*shrunk[:,None,:])@vh
    return np.fft.ifft(out.transpose(1,2,0),axis=2).real.transpose(1,2,0)


class TCSIMVC:
    def __init__(self, clusters, anchors=None, lam=.01, mu=1., tau=.3,
                 max_iter=200, tol=1e-5, seed=0, prox='paper'):
        self.k, self.m = clusters, anchors or 2*clusters
        self.lam,self.mu,self.tau = lam,mu,tau
        self.max_iter,self.tol,self.seed,self.prox = max_iter,tol,seed,prox

    def fit_predict(self, views, mask):
        xs=[np.asarray(x,float).copy() for x in views] # samples x features
        v,n,m=len(xs),xs[0].shape[0],self.m
        mask=np.asarray(mask,bool)
        if mask.shape!=(v,n) or not mask.any(0).all() or not mask.any(1).all():
            raise ValueError('mask must be views x samples, each sample/view observed')
        if not 1<=self.k<=m<=min(n,*(x.shape[1] for x in xs)):
            raise ValueError('Require clusters <= anchors <= all feature dimensions and n')
        if min(self.lam,self.mu,self.tau,self.tol)<=0 or self.max_iter<1:
            raise ValueError('Positive parameters required')
        rng=np.random.default_rng(self.seed)
        a=[]; e=[]; l1=[]
        for t,x in enumerate(xs):
            if x.ndim!=2 or x.shape[0]!=n: raise ValueError('Inconsistent samples')
            x[~mask[t]]=0
            if not np.isfinite(x).all(): raise ValueError('Nonfinite observed data')
            a.append(np.linalg.qr(rng.normal(size=(x.shape[1],m)))[0])
            e.append(np.zeros_like(x)); l1.append(np.zeros_like(x))
        z=np.zeros((v,n,m)); g=z.copy(); tensor=z.copy(); l2=z.copy(); l3=z.copy()
        p=np.tile(np.eye(m),(v,1,1)); consensus=np.zeros((n,m))
        weights=mask/mask.sum(0)
        r1,r2,r3=1e-4,1e-4,1e-5
        self.history_=[]
        for iteration in range(self.max_iter):
            alpha=self.mu*mask*weights+.4*self.mu*(~mask)
            for t,x in enumerate(xs):
                q=mask[t,:,None]
                # E,A,P,Z order follows Algorithm 1, including degenerate first A step.
                e[t]=shrink_rows(q*(x-z[t]@a[t].T+l1[t]/r1),self.lam/r1)
                u=x-e[t]+l1[t]/r1
                a[t]=polar((u*q).T@z[t])
                c=g[t]+l2[t]/r2
                p[t]=polar(z[t].T@c)
                z[t]=(r1*(u*q)@a[t]+r2*c@p[t].T)/(r1*q+r2)
                b=z[t]@p[t]-l2[t]/r2
                target=tensor[t]+l3[t]/r3
                g[t]=(alpha[t,:,None]*consensus+r2/2*b+r3/2*target)/(alpha[t,:,None]+r2/2+r3/2)
            consensus=(alpha[:,:,None]*g).sum(0)/alpha.sum(0)[:,None]
            tensor=ttr_prox(g-l3/r3,r3,self.tau,self.prox)
            reliability=np.stack([mask[t]/(np.linalg.norm(e[t],axis=1)+1e-5) for t in range(v)])
            weights=reliability/reliability.sum(0)
            residuals=[]
            for t,x in enumerate(xs):
                residual=mask[t,:,None]*(x-z[t]@a[t].T-e[t])
                l1[t]+=r1*residual
                residuals.append(np.max(np.sum(abs(residual),axis=1))) # MATLAB matrix infinity norm
            align=g-z@p; match=tensor-g
            l2+=r2*align; l3+=r3*match
            re=float(max(residuals))
            ame=float(np.max(np.sum(abs(align),axis=2)))
            tme=float(np.max(abs(match)))
            self.history_.append(dict(iteration=iteration+1,RE=re,AME=ame,TME=tme))
            if max(re,ame,tme)<self.tol: break
            r1,r2,r3=[min(r*1.5,1e10) for r in (r1,r2,r3)]
        self.converged_=max(re,ame,tme)<self.tol
        u,_,_=np.linalg.svd(consensus,full_matrices=False)
        embedding=u[:,:self.k]
        embedding=embedding/np.maximum(np.linalg.norm(embedding,axis=1,keepdims=True),1e-12)
        self.labels_=KMeans(self.k,n_init=20,random_state=self.seed).fit_predict(embedding)
        self.consensus_,self.weights_,self.anchors_,self.alignments_=consensus,weights,a,p
        return self.labels_
