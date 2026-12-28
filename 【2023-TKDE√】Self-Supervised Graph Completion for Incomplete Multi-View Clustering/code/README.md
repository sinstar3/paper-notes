# SGC-IMVC

本模型的 MATLAB 源码全部位于当前目录的 `code/`，运行时只添加 `code/` 和 `code/function/` 到 MATLAB 路径，不调用项目公共函数。

目录级入口（默认 BBCSport）：`run`。也可运行 `run("3sources")` 或 `run("caltech7")`。

MSRC 统一缺失协议的 MATLAB 辅助入口和 Python 汇总工具位于 `code/scripts/baselines/`，已限定仅处理 SGC-IMVC。

正式对比应保存 MATLAB 版本、作者默认参数、缺失掩码和最终聚类器。当前本地流程为了统一评价，使用项目端 KMeans，而非作者 MATLAB kmeans；该差异必须在论文中披露。

## 模型与参数

SGC-IMVC 先从可见数据初始化各视图相似图、聚类表示与共享子空间，再交替完成相似图并进行图过滤/融合。作者 demo 的关键参数是近邻数 k、聚类数、迭代次数、alpha 和 lambda；MSRC 辅助流程记录了每个视图的可见样本和最终嵌入。

## 复现要求

运行前应确认 MATLAB 版本、数据集及原作者参数。本地统一协议的最后聚类使用 Python KMeans，因此应同时报告原作者聚类器和本地聚类器的区别。
