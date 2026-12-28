# 证据台账（Evidence Ledger）

论文：*Diffusion-based Missing-view Generation With the Application on Incomplete Multi-view Clustering*（ICML 2024, PMLR 235）。
中文译题/笔记题名：基于扩散模型的缺失视图生成及其在不完整多视图聚类中的应用。

## 1. 来源与版本核验

- 源文件：`Diffusion-based missing-view generation with the application on incomplete multi-view clustering.pdf`（17 页，PMLR 版式，页脚标注 "Proceedings of the 41st International Conference on Machine Learning, Vienna, Austria. PMLR 235, 2024"）。
- 标题页核验：标题 "Diffusion-based Missing-view Generation With the Application on Incomplete Multi-view Clustering"；作者顺序 Jie Wen¹, Shijie Deng¹, Waikeung Wong*²³, Guoqing Chao⁴, Chao Huang⁵, Lunke Fei⁶, Yong Xu¹；通讯 Waikeung Wong <calvin.wong@polyu.edu.hk>。
- 网络核验：以原英文标题检索，[PMLR v235 官方页](https://proceedings.mlr.press/v235/wen24c.html)（Published 2024-07-08）与 [ICML 2024 Poster 页](https://icml.cc/virtual/2024/poster/34172) 的作者顺序、题名一致；本地 PDF 即已发表版本，与公开版本无实质差异。
- 代码仓库（论文正文给出，仅作来源核验，未改动）：https://github.com/ckghostwj/DMVG/tree/main 。

## 2. 原始图像资源（用于阅读笔记）

所有截图取自源 PDF；裁切坐标单位为 PDF 点（72 dpi），页号从 1 起。裁切后均以 `get_text(clip=Rect)` 核验包含表号/完整表头/数值/注释。

| 文件 | 源页 | 裁切 bbox (x0,y0,x1,y1) | 内容 | 选择理由 / 插入位置 |
|---|---|---|---|---|
| `images/card/figure-1.png` | 4 | (22,38,545,420) | 图 1：DMVG 与数据增强框架 | 总览模型结构、训练/生成/增强三阶段；插入"模型结构"段 |
| `images/card/figure-2.png` | 7 | (48,58,297,340) | 图 2：由素描生成 RGB 缺失图像 | 直观展示生成质量与 VIGAN 坍缩对比；插入"训练损失与算法"后 |
| `images/card/original-table-1.png` | 7 | (305,300,544,420) | 表 1：CelebA-HQ 上 DCP/VIGAN/DMVG 的 RMSE/NMSE/PSNR（10% 缺失） | VIGAN 对比的定量证据；插入生成实验对比段 |
| `images/card/original-table-2.png` | 8 | (95,74,501,230) | 表 2：Carl 上 DCP/CRA/DMVG 的 RMSE/NMSE/PSNR（10/30/50% 缺失） | CRA 对比的定量证据；插入 CRA 对比段 |
| `images/card/original-table-3.png` | 8 | (53,231,544,447) | 表 3：NH-face 上 5 个变体的 RMSE/NMSE/PSNR（10/30/50% 缺失） | 数据增强消融证据；插入消融段 |
| `images/card/original-table-4.png` | 9 | (87,74,510,300) | 表 4：Caltech7 上各方法 ACC/NMI/PUR（10/30/50% 缺失） | IMVC 下游增益证据；插入 IMVC 段 |

核验记录：上述 4 张表裁切均含表号与完整表头（`Table N.` 文本命中，表头 `VIEW/METHOD/RMSE/NMSE/PSNR` 或 `ACC/NMI/PUR` 命中），横向覆盖完整正文宽度（表 2、3、4 为跨栏表，采用全宽 bbox，未截断右半部分）。

## 3. 关键事实与证据映射

| 笔记位置 | 事实 | 来源（原文位置） | 状态 |
|---|---|---|---|
| 一、研究内容 | 把 IMVC 拆成缺失视图生成 + MVL 两个独立子任务 | 第 1 节 Introduction | 原文陈述 |
| 一、研究内容 | VIGAN 双视图、易坍缩；CRA 训练复杂不稳定 | 第 1 节 | 原文陈述 |
| 二、贡献 | DMVG 为首个扩散式缺失视图生成方法 | 第 1 节贡献 (1)、第 5 节结论 | 原文陈述 |
| 二、贡献 | 若有 m 个可用视图，可额外构造 2^{m-1}-2 条训练样本 | 第 3.4 节 | 原文公式 |
| 三、算法 | 式 (1)–(18) 的前向/反向/条件扩散与 CFG 采样 | 第 2.1、2.2、3.2、3.3 节 | 逐式核对 |
| 三、算法 | Full/No/Partial Condition 三场景；以概率 p 置空条件 | 第 3.2 节 | 原文陈述 |
| 四、实验 | 表 1 RGB 上 DMVG 0.24/0.70/12.34 vs VIGAN 0.25/0.74/12.10 | 表 1（源 PDF 第 7 页） | 数值核对 |
| 四、实验 | 表 2 热成像 DMVG PSNR 21.48/20.65/18.95 | 表 2（第 8 页） | 数值核对 |
| 四、实验 | 表 3 灰度 DA-DMVG500 10% 下 PSNR 26.02 vs DMVG1000 24.51 | 表 3（第 8 页） | 数值核对 |
| 四、实验 | 表 4 Caltech7 PIMVC ACC 66.40→66.81（50% 缺失） | 表 4（第 9 页） | 数值核对 |
| 五、展望 | 生成数据引入噪声，可能损害聚类；未来需低噪声生成与鲁棒聚类 | 第 5 节 Conclusion、附录 B(5) | 原文陈述 |

## 4. 未解决 / 需注意

- 表 3 标题原文写作 "DA-DMVG1000"，正文消融段解释为 DA-DMVG500（训练 500 轮）；笔记沿用正文口径并标注表中行名为 DA-DMVG500。属于原文不一致，按正文描述记录。
- 附录表 5–11 未在笔记中全部截图，仅取正文表 1–4 及附录结论性文字；如需逐表数值可回到源 PDF 第 14–17 页。
- 笔记中的性能表述均带数据集/缺失率/对比方法口径，未做跨表泛化排名。
