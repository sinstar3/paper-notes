from pathlib import Path
import itertools,subprocess,sys,json
root=Path(__file__).resolve().parent
out=root/'results/NGs_p05_no_ttr_tuning'
for m,lam,mu in itertools.product([5,10,20,25],[.0001,.001,.01,.1],[.01,.1,1,10,100]):
 p=out/f'm{m}_l{lam}_mu{mu}'
 if (p/'metrics.json').exists(): continue
 cmd=[sys.executable,'run.py','--missing','.5','--seed','0','--anchors',str(m),'--lam',str(lam),'--mu',str(mu),'--prox','none','--output',str(p)]
 subprocess.run(cmd,cwd=root,check=True,stdout=subprocess.DEVNULL)
 d=json.loads((p/'metrics.json').read_text()); print(m,lam,mu,d['ACC'],d['NMI'],d['ARI'],flush=True)
