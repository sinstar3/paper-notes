"""标签辅助五视图GHICMC调参；不是独立泛化评估。"""
from pathlib import Path
import sys,json,subprocess,argparse
from datetime import datetime
ROOT=Path(__file__).resolve().parents[2]
BASE=dict(epochs=400,lr=.0003,neighbors=10,cluster_weight=10,structure_weight=10,temperature=.5,width=256,latent_dim=64,normalization='visible_minmax')
CANDIDATES=[BASE,
 {**BASE,'lr':.001}, {**BASE,'lr':.0001},
 {**BASE,'neighbors':5}, {**BASE,'neighbors':20},
 {**BASE,'cluster_weight':1}, {**BASE,'cluster_weight':50},
 {**BASE,'structure_weight':1}, {**BASE,'temperature':1},
 {**BASE,'normalization':'shared_l2','lr':.001}]

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--resume',type=Path)
    args=parser.parse_args()
    output=args.resume if args.resume else ROOT/'reproduction/ghicmc_msrc_tuning'/datetime.now().strftime('%Y%m%d_%H%M%S')
    output.mkdir(parents=True,exist_ok=True)
    (output/'manifest.json').write_text(json.dumps(dict(candidates=CANDIDATES,selection_uses_labels=True,
        protocol='screen on mask 0; validate top three on masks 0/1/2, network seeds36/37/38; final epoch only',
        missing_rate=.5,baseline_ACC=.553968253968254),indent=2))
    rows=json.loads((output/'trials.json').read_text()) if (output/'trials.json').exists() else []
    def run(index,options,seeds,phase):
        cached=next((r for r in rows if r['index']==index and r['phase']==phase),None)
        if cached: return cached
        command=[sys.executable,str(ROOT/'demo/baselines/Demo_MSRC_GHICMC_Compare.py'),'--no-save-model','--mask-seeds',*map(str,seeds)]
        for key,value in options.items():command += ['--'+key.replace('_','-'),str(value)]
        known=set((ROOT/'reproduction/msrc_ghicmc_compare').iterdir())
        log_path=output/f'{phase}_{index}.log'
        if log_path.exists():
            log_path.rename(output/f'{phase}_{index}_{datetime.now().strftime("%H%M%S")}.previous.log')
        with log_path.open('w',encoding='utf-8') as log:
            process=subprocess.run(command,cwd=ROOT,stdout=log,stderr=log)
        if process.returncode:
            failure_path=output/'failures.json'
            failures=json.loads(failure_path.read_text()) if failure_path.exists() else []
            failures.append(dict(index=index,phase=phase,exit_code=process.returncode,log=str(log_path),time=datetime.now().isoformat()))
            failure_path.write_text(json.dumps(failures,indent=2))
            raise subprocess.CalledProcessError(process.returncode,command)
        fresh=set((ROOT/'reproduction/msrc_ghicmc_compare').iterdir())-known
        folder=next(p for p in fresh if (p/'results.json').exists())
        result=json.loads((folder/'results.json').read_text())
        row=dict(index=index,phase=phase,options=options,folder=str(folder),mean=result['mean'],std=result['std'])
        rows.append(row);(output/'trials.json').write_text(json.dumps(rows,indent=2))
        print(f"{phase} {index}: ACC={row['mean']['ACC']:.4f} NMI={row['mean']['NMI']:.4f} ARI={row['mean']['ARI']:.4f}",flush=True)
        return row
    screened=[run(i,c,[0],'screen') for i,c in enumerate(CANDIDATES)]
    ranked=sorted(screened,key=lambda r:(r['mean']['ACC'],r['mean']['NMI']),reverse=True)[:3]
    validated=[run(r['index'],r['options'],[0,1,2],'validate') for r in ranked]
    best=max(validated,key=lambda r:(r['mean']['ACC'],r['mean']['NMI']))
    (output/'best.json').write_text(json.dumps(best,indent=2))
    print('BEST',json.dumps(best),flush=True)
    print(output,flush=True)

if __name__=='__main__': main()
