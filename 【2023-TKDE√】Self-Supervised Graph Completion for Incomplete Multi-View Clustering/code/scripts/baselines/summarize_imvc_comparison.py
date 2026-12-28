"""汇总作者MATLAB嵌入，使用统一sklearn KMeans与项目指标。"""
from pathlib import Path
import sys,json,hashlib
import numpy as np
import scipy.io
from sklearn.cluster import KMeans
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from src.metrics import all_metrics
ROOT=Path(__file__).resolve().parents[2]

def resolve_run():
    """定位最近一次作者MATLAB运行输出；目录或记录缺失时提示退出，不自动新建。"""
    runs_dir=ROOT/'reproduction/imvc_author_comparison'
    if not runs_dir.is_dir():
        raise SystemExit(f'缺少作者MATLAB输出目录: {runs_dir}；请先运行 run_imvc_authors 生成 case_*.mat 后再汇总。')
    candidates=[p for p in sorted(runs_dir.iterdir()) if p.is_dir()]
    if not candidates:
        raise SystemExit(f'{runs_dir} 下没有任何运行记录；请先运行 run_imvc_authors。')
    return candidates[-1]

def main():
    OUT=resolve_run()
    cases=json.loads((OUT/'cases.json').read_text())
    records=[]
    for case in cases:
        truth_path=OUT/f"case_{case['case']}.mat"
        if not truth_path.exists():
            raise SystemExit(f'缺少案例输入 {truth_path}；该文件由案例制备步骤生成，当前工程未提供，请补齐后再汇总。')
        truth=scipy.io.loadmat(truth_path)['labels'].reshape(-1)
        for norm in [1,2]:
            for method in [1]:
                path=OUT/f"case_{case['case']}_norm_{norm}_method_{method}.mat"
                if not path.exists(): continue
                mat=scipy.io.loadmat(path,simplify_cells=True)
                row=dict(**case,method=['SGC-IMVC','PIC'][method-1],normalization=['shared_l2','author_sample_std'][norm-1],
                    seconds=float(mat['seconds']),status=str(mat['status']),message=str(mat['message']))
                if row['status']=='ok':
                    embedding=mat['embedding']
                    metrics=[]
                    for seed in [0,1,2]:
                        labels=KMeans(n_clusters=7,n_init=20,random_state=seed).fit_predict(embedding)
                        metrics.append({k:float(v) for k,v in all_metrics(truth,labels).items() if np.isscalar(v)})
                    row['mean_metrics']={k:float(np.mean([m[k] for m in metrics])) for k in metrics[0]}
                    row['cluster_metrics']=metrics
                records.append(row)
    summary=[]
    for norm in ['shared_l2','author_sample_std']:
        for method in ['SGC-IMVC']:
            for ratio in [0.,.1,.3,.5]:
                rows=[r for r in records if r['normalization']==norm and r['method']==method and r['missing_ratio']==ratio]
                good=[r for r in rows if r['status']=='ok']
                item=dict(normalization=norm,method=method,missing_ratio=ratio,successful_cases=len(good),total_cases=len(rows))
                if good:
                    item.update({k:float(np.mean([r['mean_metrics'][k] for r in good])) for k in ['ACC','NMI','ARI','F1_pairwise']})
                    item['ACC_std_across_masks']=float(np.std([r['mean_metrics']['ACC'] for r in good],ddof=1)) if len(good)>1 else 0.
                summary.append(item)
    (OUT/'results.json').write_text(json.dumps(dict(records=records,summary=summary),indent=2),encoding='utf-8')
    mask_runs=sorted((ROOT/'reproduction/msrc_missing_views').glob('*/summary.json'))
    if not mask_runs:
        raise SystemExit(f'缺少缺失掩码汇总: {ROOT}/reproduction/msrc_missing_views/*/summary.json；请先运行缺失视图实验。')
    original=json.loads(mask_runs[-1].read_text())
    lines=['# MSRC 专门缺失多视图聚类对照','','作者代码：SGC-IMVC https://github.com/CLiu272/SGC-IMVC ，PIC https://github.com/cshaowang/pic 。下载的MATLAB源文件保存在references；求解在MATLAB R2020b中运行，没有用近似Python算法替代。','','协议：同一MSRC 210样本5视图7类、相同保存的样本-视图缺失掩码。每缺失率3个缺失模式，每个最终嵌入用sklearn KMeans(n_init=20)和种子0/1/2聚类；因此最后聚类器与作者MATLAB kmeans不同。共享预处理为样本L2归一化；另列作者默认的每样本跨特征标准化。参数来自公开demo，没有使用本次标签进行选参：SGC k=15、alpha=5、lambda=1、5轮；PIC k=15、beta=0.1。不同方法保留各自图学习和嵌入。','','PIC原代码的Active-set在本机要求初始点。依作者源码注释改为interior-point-convex，只修改该QP算法选项与函数名，原始文件保留。SGC按作者固定5轮运行，不等于其收敛已证实；连续补全缺失实验100轮均未达到停止阈值。','','## 统一L2预处理：ACC','','|缺失率|当前连续补全|仅可见视图|SGC-IMVC|PIC|','|---|---|---|---|---|']
    for baseline in original:
        ratio=baseline['missing_ratio']
        vals=[]
        for method in ['SGC-IMVC']:
            row=next(r for r in summary if r['normalization']=='shared_l2' and r['method']==method and r['missing_ratio']==ratio)
            vals.append(f"{row['ACC']:.4f}" if 'ACC' in row else '失败')
        lines.append(f"|{ratio:.0%}|{baseline['ACC']:.4f}|{baseline['observed_only_ACC']:.4f}|{vals[0]}|{vals[1]}|")
    lines+=['','## 作者默认预处理：ACC','','|缺失率|SGC-IMVC|PIC|','|---|---|---|']
    for ratio in [0.,.1,.3,.5]:
        vals=[]
        for method in ['SGC-IMVC']:
            row=next(r for r in summary if r['normalization']=='author_sample_std' and r['method']==method and r['missing_ratio']==ratio)
            vals.append(f"{row['ACC']:.4f}" if 'ACC' in row else '失败')
        lines.append(f"|{ratio:.0%}|{vals[0]}|{vals[1]}|")
    lines+=['','这只是两个公开专门方法的固定参数对照，不是当前最优方法排行榜，也未声称复现论文原表：数据、缺失协议、超参数选择和最终KMeans实现与论文实验可能不同。NMI、ARI、成对F1、缺失模式间标准差、运行失败原因见results.json。MATLAB时间包含作者内部聚类调用，不能与只计表示求解的旧Python秒数直接比较。','','重新运行：`matlab -batch "addpath(\'scripts\'); run_imvc_authors"`，然后`python scripts/baselines/summarize_imvc_comparison.py`。输入MAT包含NaN缺失列与观测索引，求解器不获取隐藏原特征。']
    (OUT/'实验报告.md').write_text('\n'.join(lines),encoding='utf-8')
    print(json.dumps(summary,indent=2))

if __name__=='__main__': main()


