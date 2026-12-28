# 新建一个脚本，例如 evaluate_reconstruction.py
import torch
import numpy as np
import scipy.io as sio
from models import ConvAEPreTrain
from Pre_Train_Conv_AE import ConvAEPreTrain, test_face
# 加载数据（与训练时同样的预处理）
data = sio.loadmat('Data/COIL20.mat')
img = data['Y']
I_flat = img.transpose(2, 1, 0).reshape(-1, 2016)
Img = I_flat.reshape(-1, 42, 48)
Img = np.transpose(Img, (0, 2, 1))
Img = Img / 255.0

# 设置参数
n_input = [48, 42]
kernel_size = [5, 3, 3]
n_hidden = [10, 20, 30]
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# 初始化模型
CAE = ConvAEPreTrain(n_input=n_input, n_hidden=n_hidden, kernel_size=kernel_size).to(device)

# 加载训练好的权重
model_path = 'pretrain-model-EYaleB/model-102030-48x42-yaleb.pth'
CAE.load_state_dict(torch.load(model_path, map_location=device))
print("模型加载成功！")

# 进行评估（显示重建图）
test_face(Img, CAE, n_input, device)