# PSIMVC-PG

作者 MATLAB 源码位于 `third_party/PSIMVC-PG/`；其对照方法 CAL 的作者源码与数据位于 `third_party/CAL/`（原主工程 `references/cal_author/`，仅作来源留档，当前脚本不读取）。固定复现入口：

`python scripts/pg/reproduce_psimvc_pg.py`

已有记录：`reproduction/psimvc_pg/20261006_122142/实验报告.md`。使用前需要检查其缺失协议、数据预处理和聚类后处理是否能与本项目统一；参数扫描和标签辅助探索不得进入最终测试表。

## 模型与求解

PSIMVC-PG 以部分观测视图的图/相似度为输入，通过投影梯度步迭代完成缺失部分并学习共识表示。关键设置包括图构造、缺失率、正则系数、迭代上限和聚类后处理。运行后保存作者 MATLAB 源码哈希、掩码、参数、迭代状态与统一 ACC/NMI/ARI。
