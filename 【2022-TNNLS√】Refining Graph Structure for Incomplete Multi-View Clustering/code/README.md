# GSRIMC

作者源码与适配函数均位于本目录 `code/`。MATLAB 入口默认仅运行 GSRIMC（`method_ids=1`）。

准备：`python run.py prepare`；评价：`python run.py evaluate --output <结果目录>`。

## 模型与求解

GSRIMC 在图张量上学习低秩补全项和稀疏误差，以增广拉格朗日/迭代阈值化更新。本地适配将未发布 Tensor Toolbox 依赖替换为等价数组表达，并保存原公式的参数组和残差曲线。关键风险是 t-SVD FFT 实际作用于样本轴，因此需单独报告索引置乱诊断。
