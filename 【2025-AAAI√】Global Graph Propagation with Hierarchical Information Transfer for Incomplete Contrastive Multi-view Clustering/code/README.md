# GHICMC

作者代码位于 `third_party/ghicmc_author/`。迁移入口：

`python demo/baselines/Demo_MSRC_GHICMC_Compare.py`

已有迁移报告：`reproduction/msrc_ghicmc_compare/实验报告.md`。原论文使用六视图和“部分样本不完整”的缺失协议；项目 MSRC 使用五视图和样本—视图随机遮挡，两者不能把论文原文数字与本地结果直接排名。

调参、调参报告和比较汇总脚本已迁入 `code/scripts/baselines/`，调参后 demo 位于 `code/demo/baselines/`。

## 模型与设置

GHICMC 以每视图图卷积编码器学习嵌入，结合局部图结构一致性、聚类对比项和伪标签分配。当前迁移版在五视图 MSRC 上使用可见值 min-max 或 L2 预处理；训练轮数、学习率、近邻数、温度、聚类/结构权重、隐层宽度均录入结果。调参使用标签的结果只能作开发纪录。

## 比较边界

原论文的六视图、部分样本不完整协议与本地五视图条目遮挡协议不可交换。结果应报告预处理、掩码、训练种子、最终 epoch 和评价器，不选取中途最佳 epoch。
