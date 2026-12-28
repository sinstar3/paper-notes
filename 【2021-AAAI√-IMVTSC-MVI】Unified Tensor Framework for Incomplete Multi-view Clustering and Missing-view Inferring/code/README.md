# IMVTSC-MVI

作者 MATLAB 源码、输入构造和评价函数均在本目录 `code/`。入口已限定为 `IMVTSC`，不再同时执行 TCIMC。

运行：`python run.py --matlab <matlab可执行文件>`（需 MATLAB）。也可通过 `MATLAB_EXECUTABLE` 环境变量配置路径；输出和掩码根目录可分别用 `--output` 和 `--mask-root` 覆盖。

## 模型与求解

IMVTSC-MVI 为各视图构建相似图，以加权张量核范数、低秩性和视图一致性补全图张量，迭代更新视图表示与乘子。关键参数包括图近邻数、核范数/误差项权重、增广拉格朗日惩罚及最大迭代次数。本地脚本使用同步置乱检查索引敏感性，并以统一 KMeans 评价。

## 输出

每次运行写入输入 MAT、掩码、顺序映射、MATLAB 状态、嵌入与 ACC/NMI/ARI。应报告 FFT 模态和样本顺序检查，不将原论文不同缺失协议下的数值直接并列。
