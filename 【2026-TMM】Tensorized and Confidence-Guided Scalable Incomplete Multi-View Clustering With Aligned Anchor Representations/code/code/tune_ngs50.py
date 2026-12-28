from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import csv, json, subprocess, sys

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'results' / 'NGs_p05_tuning'
BASELINE = (10, .01, 1, .3)

def run(job):
    phase, seed, config = job
    anchors, lam, mu, tau = config
    out = OUT / phase / f'seed{seed}_m{anchors}_l{lam}_mu{mu}_t{tau}'
    command = [sys.executable, str(ROOT/'run.py'), '--missing', '.5',
               '--seed', str(seed), '--anchors', str(anchors), '--lam', str(lam),
               '--mu', str(mu), '--tau', str(tau), '--output', str(out)]
    subprocess.run(command, cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    row = json.loads((out/'metrics.json').read_text())
    return dict(phase=phase, seed=seed, config=config, **{k: row[k] for k in
                ('ACC', 'NMI', 'ARI', 'converged', 'iterations')})

def score(rows):
    return tuple(sum(x[k] for x in rows)/len(rows) for k in ('ACC','NMI','ARI'))

def main():
    configs = list(dict.fromkeys([BASELINE, *product([5,10,20,25], [.001,.01], [.1,10], [.3])]))
    rows = []
    with ThreadPoolExecutor(max_workers=1) as pool:
        rows.extend(pool.map(run, [('screen',0,c) for c in configs]))
        ranked = sorted(rows, key=lambda row: score([row]), reverse=True)
        top = [r['config'] for r in ranked[:3]]
        print('Screen leaders:', ranked[:3], flush=True)
        rows.extend(pool.map(run, [('confirm',s,c) for c in top for s in (1,2)]))
        best = max(top, key=lambda c: score([r for r in rows if r['config']==c]))
        print('Selected:', best, flush=True)
        rows.extend(pool.map(run, [(phase,s,c) for s in range(3,13)
                                   for phase,c in [('tuned',best),('baseline',BASELINE)]]))
    with (OUT/'runs.csv').open('w',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    import statistics
    result = {'selected':best, 'paper':[99.80,99.30,99.50]}
    for phase in ('tuned','baseline'):
        group = [r for r in rows if r['phase']==phase]
        result[phase] = dict(mean=score(group), std=[statistics.stdev(r[k] for r in group)
                            for k in ('ACC','NMI','ARI')], converged=sum(r['converged'] for r in group))
    (OUT/'summary.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))

if __name__ == '__main__':
    main()

