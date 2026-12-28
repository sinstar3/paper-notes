"""无t-SVD的GHICMC作者模型，迁移到本项目五视图MSRC与保存的50%缺失掩码。
这不是六视图论文表格复现。默认使用本轮三掩码平均ACC最高的配置，完整400轮。
参数由标签辅助搜索选出；最终epoch评估，不按标签选epoch。
"""
from pathlib import Path
import sys,json,time,copy,hashlib,random, argparse, warnings
from sklearn.exceptions import UndefinedMetricWarning
from datetime import datetime
import numpy as np
import torch
ROOT=Path(__file__).resolve().parents[2]
AUTHOR=ROOT/'third_party/ghicmc_author'
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(AUTHOR))
from models.GHICMC import GHICMC
from config.config import get_config
from utils.graph_adjacency import get_adjacency
from src.loaders import load_dataset
from src.metrics import all_metrics

MASK_SOURCE=sorted((ROOT/'reproduction/msrc_missing_views').iterdir())[-1]
MASK_SEEDS=[0,1,2]  # 沿用已有50%缺失掩码，不重新抽样。
NETWORK_SEEDS=[36,37,38]  # 与掩码逐一配对；未做种子笛卡尔积。
EPOCHS=400  # 本轮选出配置的固定训练轮数；不选中途最好指标。
LR=0.0003  # Adam学习率。
NEIGHBORS=5  # 每个视图的图近邻数。
CLUSTER_WEIGHT=10.  # 聚类对比损失权重。
STRUCTURE_WEIGHT=10.  # 结构一致性KL损失权重。
TEMPERATURE=0.5  # 聚类对比温度。
WIDTH=256  # 隐藏层宽度。
LATENT_DIM=64  # 潜在表示维数。
NORMALIZATION='visible_minmax'  # 只用观测值拟合min-max；shared_l2可切换回L2对照。
PARAMETER_SOURCE=sorted((ROOT/'reproduction/ghicmc_msrc_tuning').glob('*/best.json'))[-1]  # 最新的标签辅助调参记录。
DEVICE='cuda' if torch.cuda.is_available() else 'cpu'

class Logger:
    def info(self,message): print(message,flush=True)

def inputs(views,available,normalization):
    if not views or available.dtype != torch.bool or available.shape != (views[0].shape[1],len(views)):
        raise ValueError('available must be boolean [n,views]')
    if not available.any(dim=1).all() or not available.any(dim=0).all():
        raise ValueError('each sample and view needs observations')
    result=[]
    for i,x in enumerate(views):
        visible=available[:,i]
        # 不读取隐藏列；缺失列只构造为0占位，模型通过mask排除。
        values=x[:,visible].T.float()
        if not torch.isfinite(values).all(): raise ValueError('visible features must be finite')
        if normalization=='shared_l2':
            values=values/(values.norm(dim=1,keepdim=True)+1e-9)
        elif normalization=='visible_minmax':
            lower=values.min(dim=0).values
            width=values.max(dim=0).values-lower
            values=(values-lower)/torch.where(width>0,width,torch.ones_like(width))
        else: raise ValueError('unknown normalization')
        filled=torch.zeros(len(available),x.shape[0]);filled[visible]=values
        result.append(filled)
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--normalization',choices=['shared_l2','visible_minmax'],default=NORMALIZATION)
    parser.add_argument('--mask-seeds',type=int,nargs='+',default=MASK_SEEDS)
    parser.add_argument('--epochs',type=int,default=EPOCHS)
    parser.add_argument('--lr',type=float,default=LR)
    parser.add_argument('--neighbors',type=int,default=NEIGHBORS)
    parser.add_argument('--cluster-weight',type=float,default=CLUSTER_WEIGHT)
    parser.add_argument('--structure-weight',type=float,default=STRUCTURE_WEIGHT)
    parser.add_argument('--temperature',type=float,default=TEMPERATURE)
    parser.add_argument('--width',type=int,default=WIDTH)
    parser.add_argument('--latent-dim',type=int,default=LATENT_DIM)
    parser.add_argument('--no-save-model',action='store_true')
    args=parser.parse_args()
    if min(args.epochs,args.lr,args.neighbors,args.temperature,args.width,args.latent_dim)<=0 or min(args.cluster_weight,args.structure_weight)<0:
        parser.error('dimensions, steps, lr and temperature must be positive; weights nonnegative')
    normalization=args.normalization
    seeds=args.mask_seeds
    warnings.filterwarnings('ignore',category=UndefinedMetricWarning)
    torch.set_num_threads(1)
    views,truth=load_dataset(ROOT/'data/MSRC.mat',normalization='none',dtype='float64')
    output=ROOT/'reproduction/msrc_ghicmc_compare'/datetime.now().strftime('%Y%m%d_%H%M%S')
    output.mkdir(parents=True)
    config=get_config(2);config['v_num']=len(views);config['device']=torch.device(DEVICE)
    config['training'].update(epoch=args.epochs,lr=args.lr)
    config['topk']=args.neighbors
    for i,x in enumerate(views):
        config['Autoencoder'][f'gcnEncoder{i+1}']=[x.shape[0],args.width,args.width,args.width,args.latent_dim]
        config['Autoencoder'][f'graphEncoder{i+1}']=[args.latent_dim,args.width,args.width,args.width,args.latent_dim]
    config['Autoencoder']['graphEncoderf']=[args.latent_dim,args.width,args.width,args.width,args.latent_dim]
    # 关闭每轮图片导出；不改变损失或参数更新，原始作者代码文件保持不变。
    import importlib
    module=importlib.import_module('models.GHICMC');module.loss_plot=lambda *args,**kwargs:None
    manifest=dict(model='GHICMC author implementation transferred to five-view MSRC',no_t_svd=True,
        paper_msrv_views=6,current_view_dimensions=[x.shape[0] for x in views],normalization=normalization,
        mask_source=str(MASK_SOURCE),mask_seeds=seeds,network_seeds=[36+s for s in seeds],
        epochs=args.epochs,cluster_weight=args.cluster_weight,structure_weight=args.structure_weight,temperature=args.temperature,device=DEVICE,epoch_selection='final',config={**config,'device':DEVICE},
        runtime_change='disable per-epoch plot export only',
        sources={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in AUTHOR.rglob('*.py')})
    (output/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    rows=[]
    for mask_seed in seeds:
        network_seed=36+mask_seed
        available=torch.load(MASK_SOURCE/f'ratio_0.5_seed_{mask_seed}.pt',weights_only=False)['available']
        data=inputs(views,available,normalization)
        adj=[];adj_add=[]
        for i in range(len(views)):
            local,_=get_adjacency(data[i][available[:,i]],int(available[:,i].sum()),config['topk'])
            adj.append(local)
            full=torch.zeros(len(truth),len(truth))
            pair=available[:,i][:,None]&available[:,i][None,:]
            full[pair]=local.to_dense().reshape(-1)
            adj_add.append(full.to_sparse())
        random.seed(network_seed);np.random.seed(network_seed);torch.manual_seed(network_seed)
        if torch.cuda.is_available():torch.cuda.manual_seed_all(network_seed)
        model=GHICMC(copy.deepcopy(config)).to(DEVICE)
        model.lambda_clu=args.cluster_weight
        model.lambda_hc=args.structure_weight
        model.criterion_cluster.temperature=args.temperature
        start=time.perf_counter()
        from collections import defaultdict
        model.run_train(data,torch.tensor(truth),adj,adj_add,available.long(),defaultdict(list),Logger())
        model.eval()
        with torch.no_grad():
            features=[x[available[:,i]].to(DEVICE) for i,x in enumerate(data)]
            model.adj_f,_=model.fusion_adj(model.adj_add)
            _,_,_,_,assignments=model(features,model.adj)
            pred=sum(assignments).argmax(dim=1).cpu().numpy()
        elapsed=time.perf_counter()-start
        scores={k:float(v) for k,v in all_metrics(truth,pred).items() if np.isscalar(v)}
        row=dict(mask_seed=mask_seed,network_seed=network_seed,metrics=scores,seconds=elapsed,
                 final_loss=model.loss_list['loss'][-1], loss_history=model.loss_list['loss'])
        rows.append(row)
        np.save(output/f'labels_mask_{mask_seed}.npy',pred)
        if not args.no_save_model:
            torch.save(dict(state_dict=model.state_dict(),config=config,available=available),output/f'model_mask_{mask_seed}.pt')
        result=dict(manifest=manifest,results=rows,mean={k:float(np.mean([r['metrics'][k] for r in rows])) for k in scores},
            std={k:float(np.std([r['metrics'][k] for r in rows],ddof=1)) if len(rows)>1 else 0 for k in scores})
        (output/'results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
        print(f"RESULT mask={mask_seed}, seed={network_seed}, ACC={scores['ACC']:.4f}, NMI={scores['NMI']:.4f}, ARI={scores['ARI']:.4f}, seconds={elapsed:.2f}",flush=True)
        del model
        if torch.cuda.is_available():torch.cuda.empty_cache()
    print(output)

if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    main()

