# TCIMC

作者 MATLAB 源码、输入构造、调参和评价函数均在本目录 `code/`。入口已限定为 `TCIMC`，不再同时执行 IMVTSC-MVI。

运行：`python run.py --matlab <matlab可执行文件>`（需 MATLAB）。也可通过 `MATLAB_EXECUTABLE` 环境变量配置路径；输出和掩码根目录可分别用 `--output` 和 `--mask-root` 覆盖。

## 模型与求解

TCIMC 对每视图的局部图引入样本—视图映射，在张量空间以 t-SVD 核范数、图重构误差和正则项交替求解完整亲和矩阵。参数 b、p、r、lambda、k 和迭代上限保存在输入/结果中；调参脚本只用于开发掩码。

## 复现要求

需统一记录张量轴顺序、FFT 模态、图构造、掩码和聚类后处理。本地最终指标使用统一 KMeans、三个聚类种子和 ACC/NMI/ARI；不应用标签选参结果报告为独立测试成绩。
