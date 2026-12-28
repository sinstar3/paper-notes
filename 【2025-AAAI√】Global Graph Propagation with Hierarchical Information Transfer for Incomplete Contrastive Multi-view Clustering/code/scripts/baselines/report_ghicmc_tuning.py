"""汇总GHICMC五视图标签辅助调参，输出可复跑demo。"""
from pathlib import Path
import json,csv,sys
ROOT=Path(__file__).resolve().parents[2]

def main():
    folder=max((ROOT/'reproduction/ghicmc_msrc_tuning').iterdir(),key=lambda p:p.name)
    rows=json.loads((folder/'trials.json').read_text())
    best=json.loads((folder/'best.json').read_text())
    lines=['# 五视图GHICMC调优','','数据：MSRC 210样本、五视图；50%样本—视图组合遮挡，每样本至少一个可见视图。沿用已保存的三个掩码，网络种子分别36/37/38，参数筛选与选择使用真实标签，不能作为独立测试集泛化成绩。所有成绩为固定最后一轮，未挑选中途最佳epoch。','','## 三个缺失模式的最终平均成绩','','|配置|ACC|NMI|ARI|','|---|---|---|---|','|原五视图GHICMC，L2，200轮|0.5540|0.4887|0.3309|','|原五视图GHICMC，可见min-max，200轮|0.5810|0.4804|0.3623|',f"|本轮选出配置|{best['mean']['ACC']:.4f}|{best['mean']['NMI']:.4f}|{best['mean']['ARI']:.4f}|",'',f"选出配置的ACC标准差：{best['std']['ACC']:.4f}，来自三个掩码—网络种子组合。",'','## 可调参数与本轮配置','','|参数|作用|选出值|','|---|---|---|']
    descriptions=dict(epochs='固定训练轮数',lr='Adam学习率',neighbors='每个视图的图近邻数',cluster_weight='聚类对比损失权重',structure_weight='结构一致性KL损失权重',temperature='聚类对比温度',width='隐藏层宽度',latent_dim='潜在表示维数',normalization='仅可见特征的预处理')
    for key,value in best['options'].items():lines.append(f'|{key}|{descriptions[key]}|{value}|')
    selected=json.loads((Path(best['folder'])/'results.json').read_text())
    lines+=['','## 选出配置的逐模式成绩','','|掩码种子|网络种子|ACC|NMI|ARI|训练及评估秒数|','|---|---|---|---|---|---|']
    for r in selected['results']:
        m=r['metrics']
        lines.append(f"|{r['mask_seed']}|{r['network_seed']}|{m['ACC']:.4f}|{m['NMI']:.4f}|{m['ARI']:.4f}|{r['seconds']:.2f}|")
    lines+=['','## 全部筛选与验证','','|阶段|配置编号|ACC|NMI|ARI|','|---|---|---|---|---|']
    for r in rows:lines.append(f"|{r['phase']}|{r['index']}|{r['mean']['ACC']:.4f}|{r['mean']['NMI']:.4f}|{r['mean']['ARI']:.4f}|")
    lines+=['','先在掩码0上筛选10组配置，再在掩码0/1/2验证前三组，按平均ACC、NMI选出；验证阶段包括筛选掩码，不能视为独立留出测试。改变网络宽度/潜在维数属于架构配置调整；其余保留作者GHICMC算法与损失，无t-SVD。训练轮数从200增加到400，所以指标改善不能单独归因于某一个参数。有限候选搜索不保证全局最优。','','原始作者源码未修改，运行时关闭每epoch导出图片；作者评估仅作日志，选参使用项目统一指标。预测标签、loss轨迹与每个实验manifest在trials.json列出的文件夹。数值退化候选均保留；原生进程异常退出与恢复见failures.json。CUDA计算未强制确定性，同一种子重跑可能有小幅波动。','','连续补全历史未达标配置同掩码ACC=0.6857，当前达标配置=0.6704；SGC-IMVC统一L2=0.7402，供参考。本轮GHICMC经过标签辅助调参，其他两项是此前配置，不能当作公平调参后的算法排行榜。','','复跑：`python demo/baselines/Demo_MSRC_GHICMC_Tuned.py`。']
    (folder/'实验报告.md').write_text('\n'.join(lines),encoding='utf-8')
    with (folder/'trials.csv').open('w',newline='',encoding='utf-8-sig') as handle:
        writer=csv.writer(handle);writer.writerow(['phase','index','ACC','NMI','ARI','folder','options'])
        for r in rows:writer.writerow([r['phase'],r['index'],r['mean']['ACC'],r['mean']['NMI'],r['mean']['ARI'],r['folder'],json.dumps(r['options'])])
    code=['"""本轮标签辅助调优后的五视图GHICMC；不是原六视图论文复现。"""','from pathlib import Path','import sys','import importlib.util',"ROOT=Path(__file__).resolve().parents[2]"]
    for key,value in best['options'].items():code.append(f'{key.upper()} = {value!r}  # {descriptions[key]}。')
    code+=['MASK_SEEDS = [0, 1, 2]  # 已保存缺失模式；对应网络种子36/37/38。',f"PARAMETER_SOURCE = {str((folder/'best.json').relative_to(ROOT))!r}  # 使用标签选出的参数。",'','def main():',"    spec=importlib.util.spec_from_file_location('ghicmc_tuned_base',ROOT/'demo/baselines/Demo_MSRC_GHICMC_Compare.py')",'    base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)',"    sys.argv=[sys.argv[0],'--mask-seeds',*map(str,MASK_SEEDS)]"]
    for key in best['options']:code.append(f"    sys.argv += ['--{key.replace('_','-')}',str({key.upper()})]")
    code+=['    return base.main()','',"if __name__=='__main__':",'    main()']
    (ROOT/'demo/baselines/Demo_MSRC_GHICMC_Tuned.py').write_text('\n'.join(code),encoding='utf-8')
    print(folder)
    print(json.dumps(best,indent=2))

if __name__=='__main__': main()
