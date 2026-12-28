import numpy as np
import scipy.io as sio
import os
import warnings

warnings.filterwarnings('ignore')

from utils import normcols
from data_utils import TwoViewDataAdjust
from APMC import APMC_2views, APMC_3views
from EvaluateClustering import EvaluateClustering


def main():
    print("正在加载数据...")
    
    data_path = os.path.join(os.path.dirname(__file__), '..', 'JunGuo_AAAI_2019_APMC_code', 'Data_3Sources.mat')
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"数据文件未找到: {data_path}")
    
    data = sio.loadmat(data_path)
    
    V1 = data['V1']
    V2 = data['V2']
    V3 = data['V3']
    ind = data['ind']
    label = data['label']
    
    label = label.flatten()
    
    print(f"数据加载成功!")
    print(f"V1形状: {V1.shape}")
    print(f"V2形状: {V2.shape}")
    print(f"V3形状: {V3.shape}")
    print(f"聚类数: {len(np.unique(label))}")
    
    V1 = normcols(V1.T).T
    V2 = normcols(V2.T).T
    V3 = normcols(V3.T).T
    
    para = {
        'c': len(np.unique(label)),
        'k': 12
    }
    
    print("\n----- subset 1: BBC-Guardian -----")
    Xpaired, Ypaired, Xsingle, Ysingle, NEWlabel = TwoViewDataAdjust(V1, V2, ind[:, [0, 1]], label)
    scLabel = APMC_2views(Xpaired, Ypaired, Xsingle, Ysingle, para)
    ACC, NMI = EvaluateClustering(scLabel, NEWlabel)
    print(f"ACC(%) 是 {ACC * 100:.02f}%")
    print(f"NMI(%) 是 {NMI * 100:.02f}%")
    
    print("\n----- subset 2: BBC-Reuters -----")
    Xpaired, Ypaired, Xsingle, Ysingle, NEWlabel = TwoViewDataAdjust(V1, V3, ind[:, [0, 2]], label)
    scLabel = APMC_2views(Xpaired, Ypaired, Xsingle, Ysingle, para)
    ACC, NMI = EvaluateClustering(scLabel, NEWlabel)
    print(f"ACC(%) 是 {ACC * 100:.02f}%")
    print(f"NMI(%) 是 {NMI * 100:.02f}%")
    
    print("\n----- subset 3: Guardian-Reuters -----")
    Xpaired, Ypaired, Xsingle, Ysingle, NEWlabel = TwoViewDataAdjust(V2, V3, ind[:, [1, 2]], label)
    scLabel = APMC_2views(Xpaired, Ypaired, Xsingle, Ysingle, para)
    ACC, NMI = EvaluateClustering(scLabel, NEWlabel)
    print(f"ACC(%) 是 {ACC * 100:.02f}%")
    print(f"NMI(%) 是 {NMI * 100:.02f}%")
    
    print("\n----- 利用所有三个视图 -----")
    scLabel, NEWlabel = APMC_3views(V1, V2, V3, ind, label, para)
    ACC, NMI = EvaluateClustering(scLabel, NEWlabel)
    print(f"ACC(%) 是 {ACC * 100:.02f}%")
    print(f"NMI(%) 是 {NMI * 100:.02f}%")


if __name__ == '__main__':
    main()