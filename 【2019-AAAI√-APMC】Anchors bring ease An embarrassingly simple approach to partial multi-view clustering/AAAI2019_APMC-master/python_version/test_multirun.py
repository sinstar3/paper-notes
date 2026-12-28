import numpy as np
import scipy.io as sio
import os

from utils import normcols
from data_utils import TwoViewDataAdjust
from APMC import APMC_2views
from EvaluateClustering import EvaluateClustering

data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'JunGuo_AAAI_2019_APMC_code', 'Data_3Sources.mat')
data = sio.loadmat(data_path)

V1 = data['V1']
V2 = data['V2']
ind = data['ind']
label = data['label'].flatten()

V1 = normcols(V1.T).T
V2 = normcols(V2.T).T

para = {'c': len(np.unique(label)), 'k': 12}

Xpaired, Ypaired, Xsingle, Ysingle, NEWlabel = TwoViewDataAdjust(V1, V2, ind[:, [0, 1]], label)

acc_list = []
nmi_list = []
for i in range(20):
    scLabel = APMC_2views(Xpaired, Ypaired, Xsingle, Ysingle, para)
    ACC, NMI = EvaluateClustering(scLabel, NEWlabel)
    acc_list.append(ACC)
    nmi_list.append(NMI)
    print(f'Run {i+1}: ACC={ACC*100:.2f}%, NMI={NMI*100:.2f}%')

print(f'\nMean ACC: {np.mean(acc_list)*100:.2f}%, Mean NMI: {np.mean(nmi_list)*100:.2f}%')
print(f'Max ACC: {np.max(acc_list)*100:.2f}%, Min ACC: {np.min(acc_list)*100:.2f}%')