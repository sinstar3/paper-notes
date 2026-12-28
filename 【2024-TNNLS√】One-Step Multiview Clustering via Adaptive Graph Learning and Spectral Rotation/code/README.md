# AGLSR

作者源码、缺失视图适配与参数工具均位于本目录 `code/`。MATLAB 入口默认仅运行 AGLSR（`method_ids=2`）。

准备：`python run.py prepare`；评价：`python run.py evaluate --output <结果目录>`。

## 模型与求解

AGLSR 通过自适应图学习、类指示矩阵和共识结构交替优化。原法无显式缺失接口，本目录提供 `zero_features` 与 `observed_graph` 两种记录清楚的适配。关键参数是近邻数、三个 lambda 权重、迭代上限与归一化方式。两种适配是实验设计选择，不能声称等同于原作者对不完整数据的官方结果。
