# PIMVC

作者 MATLAB 实现、独立留出验证和评价函数均位于本目录 `code/`。入口已限定为 `PIMVC`。

准备输入：`python run.py prepare`；MATLAB 求解与评价流程见 `code/scripts/baselines/`。

独立留出验证脚本已迁入 `code/scripts/baselines/pimvc_independent_holdout.py`。

## 模型与求解

PIMVC 在观测视图上构建局部图，同时学习完整共识图与补全表示，经交替优化输出聚类嵌入。关键参数包括图近邻数 k、补全/一致性权重 lambda、beta、迭代次数和聚类数。`pimvc_independent_holdout.py` 在新掩码上以冻结参数做配对验证，以区分选参成绩与独立性能。
