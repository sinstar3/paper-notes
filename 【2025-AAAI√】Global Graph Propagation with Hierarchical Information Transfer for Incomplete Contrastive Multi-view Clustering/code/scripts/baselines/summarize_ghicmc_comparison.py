"""把同掩码迁移实测与论文报告分开汇总。"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'reproduction/msrc_ghicmc_compare'

def main():
    runs={}
    for folder in sorted(OUT.iterdir()):
        file=folder/'results.json'
        if folder.is_dir() and file.exists():
            result=json.loads(file.read_text(encoding='utf-8'))
            if len(result['results'])==3:
                runs[result['manifest']['normalization']]=(folder,result)
    if set(runs)!={'shared_l2','visible_minmax'}:
        raise RuntimeError('Both three-seed runs must finish before reporting')
    mask_runs=sorted((ROOT/'reproduction/msrc_missing_views').glob('*/summary.json'))
    if not mask_runs:
        raise SystemExit(f'缺少缺失掩码汇总: {ROOT}/reproduction/msrc_missing_views/*/summary.json；请先运行缺失视图实验。')
    original=json.loads(mask_runs[-1].read_text())
    ours=next(x for x in original if x['missing_ratio']==.5)
    author_runs=sorted((ROOT/'reproduction/imvc_author_comparison').glob('*/results.json'))
    if not author_runs:
        raise SystemExit(f'缺少 SGC-IMVC/PIC 汇总: {ROOT}/reproduction/imvc_author_comparison/*/results.json；请先运行该对照实验。')
    comparison=json.loads(author_runs[-1].read_text())['summary']
    lines=['# 非t-SVD强基线：MSRC报告与实测对照','','## 论文报告（不能直接与本地实测排名）','','|方法|论文标注50%缺失ACC|MSRC视图数|','|---|---|---|','|ADIMC-BAG|91.43±4.76%|5|','|GHICMC|91.14%|6|','','这两项是各自论文对照表中的最高MSRC ACC，不是全领域全协议最优结论。ADIMC-BAG使用注意力与原型对齐，GHICMC使用图神经网络、全局图传播与对比聚类；均不使用t-SVD。CAL的Fourier域切片SVD路线已排除。具体原文、缺失率定义及代码可用性核验见 [文献结果核验.md](文献结果核验.md)。','','## 当前五视图、相同50%条目缺失掩码的实测','','|方法与预处理|ACC|NMI|ARI|','|---|---|---|---|',f"|当前连续补全，L2|{ours['ACC']:.4f}|{ours['NMI']:.4f}|{ours['ARI']:.4f}|"]
    for method in ['SGC-IMVC','PIC']:
        row=next(r for r in comparison if r['method']==method and r['normalization']=='shared_l2' and r['missing_ratio']==.5)
        lines.append(f"|{method}，L2|{row['ACC']:.4f}|{row['NMI']:.4f}|{row['ARI']:.4f}|")
    for key,(folder,result) in runs.items():
        means=result['mean']
        lines.append(f"|GHICMC，{key}|{means['ACC']:.4f}|{means['NMI']:.4f}|{means['ARI']:.4f}|")
    lines+=['','GHICMC每个掩码配对一个网络种子36/37/38，共3组，训练完整200轮，只评估最终epoch；它是端到端伪分类器输出，因此没有额外做3次谱聚类。当前连续补全及SGC/PIC沿用之前每个掩码3次最终聚类评估。这些是固定公开参数下的迁移结果，未做标签辅助选参；不可声称复现GHICMC原六视图论文结果，也不可据此断定其调参后的上限。','','我们的50%是删除约一半样本—视图组合，实际有约97.6%样本不完整。GHICMC论文50%表示一半样本不完整，并保留另一半样本全部视图；原代码与论文一致。数据视图版本与缺失协议双重不同，不能把91.14%与68.57%之差解释成同条件算法差距。','','visible_minmax保持作者min-max预处理思路，但缩放参数只从可见样本估计；与作者先用完整数据拟合缩放再遮挡不同。只可见预处理隐藏值不变性测试通过。原始作者源码保持不变，运行时关闭每epoch图片导出。作者每轮标签评估仅供日志、不参与优化；最终指标由项目指标函数重新计算，没有使用日志中的最好epoch。','','本地最好的已有L2实测依然应按表格判断，论文强结果作为研究目标参考。当前连续补全缺失实验仍未达到100轮停止阈值。GHICMC按固定200epoch运行，也不宣称已达到梯度收敛。']
    for key,(folder,result) in runs.items():
        lines+=['',f"{key} 原始记录：[{folder.name}/results.json]({folder.name}/results.json)；ACC标准差={result['std']['ACC']:.4f}（3个掩码—网络种子组合）。"]
    lines+=['','运行入口：`python demo/baselines/Demo_MSRC_GHICMC_Compare.py`；另一预处理：`python demo/baselines/Demo_MSRC_GHICMC_Compare.py --normalization visible_minmax`。需要已下载的third_party/ghicmc_author以及当前项目torch、scipy、sklearn、matplotlib、munkres。']
    (OUT/'实验报告.md').write_text('\n'.join(lines),encoding='utf-8')
    (OUT/'comparison.json').write_text(json.dumps({key:dict(folder=folder.name,mean=result['mean'],std=result['std']) for key,(folder,result) in runs.items()},indent=2),encoding='utf-8')
    print((OUT/'实验报告.md').read_text(encoding='utf-8'))

if __name__=='__main__':
    import sys
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    main()

