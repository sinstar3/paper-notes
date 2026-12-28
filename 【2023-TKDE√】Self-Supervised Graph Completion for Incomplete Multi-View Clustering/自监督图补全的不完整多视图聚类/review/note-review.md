# 阅读笔记复核记录 · 自监督图补全的不完整多视图聚类

## S2 状态
- 结果：通过（`errors: []`）
- SHA-256：`8c90f596c1f038deffa98c2f5d2da68dbba46292d82fef2367e5ad845af698fd`
- 公式：129；图片：7 张原表截图（`note/images/original-table-ii..viii.png`）
- LaTeX 残留命令扫描：`\cite{` / `\ref{` 均为 0

## 标题一致性
- 译文 LaTeX 标题 = Markdown front matter `title` = 文件名 = 目标 HTML `<title>`：`自监督图补全的不完整多视图聚类`

## 原始图像溯源（裁剪自原始 PDF）
| 资产 | 原文编号 | 说明 |
|---|---|---|
| original-table-i.png | 表 1 | 竞争 IMVC 方法汇总；笔记正文未嵌入 |
| original-table-ii.png | 表 2 | 多视图数据集统计 |
| original-table-iii.png | 表 3 | 天然不完整数据集比较（ACC/NMI/ARI） |
| original-table-iv.png | 表 4 | SUNRGBD/Caltech101 等与深度方法比较 |
| original-table-v.png | 表 5 | 与深度 IMVC 方法比较（BBC/Caltech20/LandUse-21） |
| original-table-vi.png | 表 6 | 消融（woGFL/woSC/woSR） |
| original-table-vii.png | 表 7 | TCGA 五个癌症数据集样本/特征数 |
| original-table-viii.png | 表 8 | TCGA log-rank −ln P 均值 |
- 资产哈希与坐标见 `note/images/assets.json`；裁剪自原 PDF，image magic/bbox 经 `_verify_crops.py` 校验。

## 数值与原文核对
- Table III/IV/V/VI/VII/VIII 数值已与译文表格图像逐项比对（见 `evidence-ledger.md` 第 6 节），与 `raw.txt` 关键行一致。
- 复杂度 O((m+1)n^3+mn^2+mnd)≈O(n^3) 与原文第 III-D 节一致；η 缺失率定义、10 次重复、ACC/NMI/ARI 指标与原文第 IV 节一致。
- 原文 Table IV 题注含 "TEN/TWELVE IMC MODELS" 的不一致；笔记未引用其具体数值，保留原表图像，已在边界说明中注明。

## 来源核验
- 期刊/卷期/页码来自原文首页页眉：IEEE TKDE 35(9), Sept. 2023, 9394–9407。
- DOI 10.1109/TKDE.2023.3238416 记于译文与 arXiv 版本元数据；`raw.txt` 未抽取到 DOI 行，标为未解决。

## 边界与未决
- 严格收敛性证明原文未给出，标为未解决。
- 差异点：BBC 行 IMSR ACC 90.06 原表加粗而 SGC 92.90 未加粗，原表如此，未改动。
- `code/` 目录为用户已有复现代码，本次翻译与笔记未改动。
