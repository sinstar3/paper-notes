from pathlib import Path
import argparse,numpy as np,scipy.io as sio,sys,json
from sklearn.cluster import KMeans
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT));from src.loaders import load_dataset;from src.metrics import all_metrics
parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True,help='Directory containing result_DAIMC*.mat');args=parser.parse_args()
out=args.output;_,y=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64');rows=[]
for p in sorted(out.glob('result_DAIMC*.mat')):
 d=sio.loadmat(p,simplify_cells=True);o=np.asarray(d['order']).ravel().astype(int)-1;e=np.asarray(d['embedding']);sc=[all_metrics(y[o],KMeans(7,n_init=20,random_state=i).fit_predict(e)) for i in range(3)];rows.append({'case':p.stem[-1],'metrics':{k:float(np.mean([x[k] for x in sc])) for k in ('ACC','NMI','ARI')}})
g={'原序':[x for x in rows if x['case'] in ('1','3','5')],'同步置乱':[x for x in rows if x['case'] in ('2','4','6')]};summary={a:{k:float(np.mean([x['metrics'][k] for x in b])) for k in ('ACC','NMI','ARI')} for a,b in g.items()};(out/'results.json').write_text(json.dumps({'rows':rows,'summary':summary},ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(summary,ensure_ascii=False,indent=2))
