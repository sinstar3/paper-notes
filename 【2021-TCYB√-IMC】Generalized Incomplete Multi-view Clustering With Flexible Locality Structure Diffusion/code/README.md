# GIMC-FLSD

作者 MATLAB 实现、复现脚本和评价函数均已放入本目录 `code/`。入口已限定为 `GIMC_FLSD`，不会从根目录调用公共函数。

准备输入：`python run.py prepare`；MATLAB 求解与评价流程见 `code/scripts/baselines/`。

## 模型与求解

GIMC-FLSD 以不完整多视图特征学习图、低秩表示与共识聚类嵌入，用交替优化更新各变量。统一流程固定已保存掩码，可配 lambda1/lambda2、秩/聚类维度、图近邻数和最大迭代次数。MATLAB 结果再以统一 KMeans 和 ACC/NMI/ARI 评估。

## 边界

参数搜索仅用于开发集；正式结果应使用固定参数重跑全部掩码，并保存作者源码哈希、停止状态和未观测特征隔离检验。
