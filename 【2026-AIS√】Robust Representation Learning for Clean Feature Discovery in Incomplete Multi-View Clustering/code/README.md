# RIMVC

独立公式复现。模型、数据加载、聚类和评价函数均位于本目录 `code/`。

运行：`python run.py`。可附加 `--max-outer`、`--max-inner`、`--variants` 等参数。

## 模型与求解

RIMVC 为每视图学习图表示，交替更新网络、误差项和共识图。实现保留 `published`、`error_sign_fixed` 和 `objective_graph` 三种公式版本，以检查论文公式符号与目标一致性。可配参数为 alpha、beta、gamma、隐层维度、内/外层上限、掩码种子和是否同步置乱样本顺序。

## 评价

每次运行保存图、伪标签、中间图、收敛状态和 ACC/NMI/ARI。迭代到达上限不等于收敛，因此报告必须区分“完成计算”与“满足停止条件”。
