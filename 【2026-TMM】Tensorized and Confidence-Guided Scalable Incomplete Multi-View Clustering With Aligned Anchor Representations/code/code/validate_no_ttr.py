import subprocess,sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
for seed in range(1,11):
 out=root/'results/NGs_p05_no_ttr_validation'/f'seed{seed}'
 subprocess.run([sys.executable,'run.py','--missing','.5','--seed',str(seed),'--anchors','10','--lam','.01','--mu','100','--prox','none','--output',str(out)],cwd=root,check=True,stdout=subprocess.DEVNULL)
 d=json.loads((out/'metrics.json').read_text()); print(seed,d['ACC'],d['NMI'],d['ARI'],flush=True)
