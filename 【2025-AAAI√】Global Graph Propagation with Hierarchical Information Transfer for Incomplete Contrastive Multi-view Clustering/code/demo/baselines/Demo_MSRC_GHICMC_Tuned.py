"""本轮标签辅助调优后的五视图GHICMC；不是原六视图论文复现。"""
from pathlib import Path
import sys
import importlib.util
ROOT=Path(__file__).resolve().parents[2]
EPOCHS = 400  # 固定训练轮数。
LR = 0.0003  # Adam学习率。
NEIGHBORS = 5  # 每个视图的图近邻数。
CLUSTER_WEIGHT = 10  # 聚类对比损失权重。
STRUCTURE_WEIGHT = 10  # 结构一致性KL损失权重。
TEMPERATURE = 0.5  # 聚类对比温度。
WIDTH = 256  # 隐藏层宽度。
LATENT_DIM = 64  # 潜在表示维数。
NORMALIZATION = 'visible_minmax'  # 仅可见特征的预处理。
MASK_SEEDS = [0, 1, 2]  # 已保存缺失模式；对应网络种子36/37/38。
PARAMETER_SOURCE = None  # 在 main 中自动使用本模型最新的调参记录。

def main():
    spec=importlib.util.spec_from_file_location('ghicmc_tuned_base',ROOT/'demo/baselines/Demo_MSRC_GHICMC_Compare.py')
    base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
    sys.argv=[sys.argv[0],'--mask-seeds',*map(str,MASK_SEEDS)]
    sys.argv += ['--epochs',str(EPOCHS)]
    sys.argv += ['--lr',str(LR)]
    sys.argv += ['--neighbors',str(NEIGHBORS)]
    sys.argv += ['--cluster-weight',str(CLUSTER_WEIGHT)]
    sys.argv += ['--structure-weight',str(STRUCTURE_WEIGHT)]
    sys.argv += ['--temperature',str(TEMPERATURE)]
    sys.argv += ['--width',str(WIDTH)]
    sys.argv += ['--latent-dim',str(LATENT_DIM)]
    sys.argv += ['--normalization',str(NORMALIZATION)]
    return base.main()

if __name__=='__main__':
    main()
