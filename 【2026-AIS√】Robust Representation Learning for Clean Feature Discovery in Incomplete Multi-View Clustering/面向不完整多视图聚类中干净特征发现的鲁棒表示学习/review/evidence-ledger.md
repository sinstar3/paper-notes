# 证据台账 · RIMVC（面向不完整多视图聚类中干净特征发现的鲁棒表示学习）

## S0 范围与来源

- 目标论文：*Robust Representation Learning for Clean Feature Discovery in Incomplete Multi-View Clustering*，Ping Hu, Chenggang Lu, Rui Zhang, Haijun Yan, Yesong Xu，*Advanced Intelligent Systems*, 2026, 8:e70462，DOI 10.1002/aisy.70462，原文 17 页（Wiley 双栏）。
- 核实中文题目：面向不完整多视图聚类中干净特征发现的鲁棒表示学习（笔记文件名、front matter title、Markdown h1、HTML title/h1 统一使用）。
- 方法名：RIMVC（robust feature discovery in incomplete multi-view clustering），RPCA 恢复干净低秩特征 + 神经网络精炼的相似图学习，统一交替优化。
- 内容来源：中文译文 `.tex`（已验证、XeLaTeX 编译通过）与同目录编译 PDF；数值以**原文 PDF**为准，译文图片复用 `images/fig1-7.png`。原文疑点照录 `review/translation-review.md`，不自行“修正”。
- 作者元数据交叉核对：译者已用 Crossref/OpenAlex + PDF 首页核对作者顺序、单位、通讯作者与收稿/修回/录用日期；本笔记直接沿用，不重复联网核验。

## 事实清单（claim → 原文位置 → 取值）

| ID | 事实/取值 | 原文位置 | 用途 |
|---|---|---|---|
| E1 | 两条 IMVC 路线：先补全再建图 / 直接从不完整数据建统一图；本文指出原始构图 + 线性成对关系难捕捉非线性、易受噪声影响 | §1 引言，原文 p2–3；译文 tex L44–54 | 动机 |
| E2 | RPCA 分解 $X^v=\hat X^vG^v+E^v$，核范数低秩 + $L_1$ 稀疏；$G^v\in\mathbb R^{n\times n_v}$ 是指示矩阵 | 式(2)(3)，原文 p4；译文 tex L132–150 | 模型 |
| E3 | 三层编码器 $\zeta^v(\hat X^v,\Omega^v)=g(W_3^v g(W_2^v\hat X^v))$，$W_2^v\in\mathbb R^{h\times d_v}$、$W_3^v\in\mathbb R^{n\times h}$，ReLU | 式(5)，原文 p5；译文 tex L167–174；图 1（p2） | 模型 |
| E4 | 完整目标：低秩 + 稀疏 + 自适应邻域 + $S$ 的 $F$ 正则 + 图结构重构 $\gamma$ 项 | 式(6)，原文 p5；译文 tex L176–187 | 模型 |
| E5 | 辅助变量 $U^v$ 与增广拉格朗日；$U$ 子问题省略 $\gamma$ 项取闭式解 | 式(7)(8)(15)(16)(17)，原文 p5–6；译文 tex L189–289 | 推导 |
| E6 | $S$ 子问题按行可分离、KKT 得 $k$ 近邻闭式解；$Q_1,Q_2,\mu$ 更新 | 式(18)–(26)，原文 p6–7；译文 tex L291–367 | 推导 |
| E7 | 总复杂度 $O(lt_2((1+t_1)n^3+dn^2+kn))$，因 $l,t_2\ll n$ 降为 $O(n^3)$ | §3.3，原文 p7；译文 tex L397–399 | 复杂度 |
| E8 | 五个数据集统计（表 2）：BDGP 2500/3/5；ProteinFold 694/27/12；ORL 400/3/40；BBCSport 544/2/5；MSRCV1 210/5/7 | 表 2，原文 p8；译表 tex L418–434；裁剪 `note_images/table2.png` | 实验设置 |
| E9 | 两种缺失构造：成对保留 $p\in\{0.1,\dots,0.9\}$（BDGP/ProteinFold/ORL）；随机缺失 $r\in\{0.1,\dots,0.5\}$（BBCSport/MSRCV1，样本至少保留一视图） | §4.1，原文 p7–8；译文 tex L436 | 实验设置 |
| E10 | 9 个对比方法；十次运行均值±标准差；ACC/NMI/Purity；i5-12600K + 64 GB | §4.2，原文 p9–11；译文 tex L438–458 | 实验设置 |
| E11 | BDGP $p=0.9$：RIMVC Purity 62.48，对比方法中 SWCGL 53.69、GREATF 53.14；差 +8.79%（作者口径） | 表 3，原文 p8；`note_images/table3.png` | 结果核对 |
| E12 | BDGP $p=0.1$：RIMVC ACC 48.08，对比方法中 GREATF 43.00、SIMVC 41.86、OIMVC 40.08；作者称较“亚军”+5.08% | 表 3，原文 p8；`note_images/table3.png` | 结果核对（见疑点 D10） |
| E13 | BBCSport $r=0.5$：RIMVC ACC 57.90，对比方法中 HCLS-CGL 54.96、SIMVC 53.86；作者称较次优 +2.94% | 表 6，原文 p11；`note_images/table6.png` | 结果核对（见疑点 D11） |
| E14 | ORL：SCSL ACC 在 $p=0.9$ 与 $p=0.1$ 间变化 >16%；MSRCV1：SIMVC NMI $r=0.1$ 比 $r=0.5$ 高约 17% | §4.3，原文 p11–12；译文 tex L464 | 结果分析 |
| E15 | 参数：$\lambda=1/\sqrt{\max(d_v,n)}$（见 D1）；$\alpha\in[10^{-5},10^0]$、$\gamma\in[10^0,10^2]$ 表现好；$\beta$ 敏感，建议 $[10^0,10^4]$；$k\in[10,12]$；三层编码器默认 | §4.4–4.5，原文 p13–14；图 2–5（`images/fig2.png`–`fig5.png`） | 结果分析 |
| E16 | 图可视化：RIMVC 共识图块对角更清晰；对比方法更稀疏、类别较难区分 | §4.6，原文 p15；图 6（`images/fig6.png`） | 结果分析 |
| E17 | 消融（表 8，10% 配对或 10% 缺失），ACC：BDGP 33.77/35.84/48.08；ProteinFold 26.48/29.47/32.99；ORL 69.90/71.30/73.55；BBCSport 57.90/88.05/90.44；MSRCV1 75.24/87.62/90.48（依次 d1/d2/完整） | 表 8，原文 p15；`note_images/table8.png` | 消融核对 |
| E18 | 收敛：总误差式(29)，ACC 初期快速上升、误差骤降，约 15 次迭代后稳定 | §4.8，原文 p16；图 7（`images/fig7.png`） | 收敛性 |
| E19 | 结论：优于 SOTA；局限是复杂度高，未来用基于锚点的图学习[32] | §5，原文 p16；译文 tex L745–748 | 总结 |

## 原文/译文疑点（照录，不修正；笔记中按原文表述呈现）

- D1：原文参数节将 $\lambda$ 写成 `=1=√max(d_v,n)`（PDF 提取噪声），语义为 $1/\sqrt{\max(d_v,n)}$；译文按 RPCA 惯例还原，属提取噪声正常还原。
- D2：式(4) 距离项写作 $\|\hat x_i^v-x_j^v\|^2$（$\hat x$ 与 $x$ 混用），译文字面保留，未统一为 $\hat x$–$\hat x$。
- D3：式(15) 含 $\gamma$ 项，原文说明“omit this term when updating $U^v$”，式(16) 为其省略版本；译文字面保留两式。
- D4：式(18) 定义 $f_{ij}^v=\|u_i^v-u_j^v\|^2-2\gamma d_{ij}^v$、$D^v=\zeta^v(U^v,\Omega^v)$；$d_{ij}^v$ 与 $D^v$ 记号疑不一致，译文字面保留。
- D5：MSRCV1 正文 240 幅/8 类、取 7 类×30=210，表 2 记 210/7；为全集 vs 实验子集，非矛盾。
- D6：式(22)(23) KKT 分段解按原文 `sort=True` 重读重建，个别下标按语义还原。
- D7：表 3–7 部分标准差 0.00，原文说明波动 <$10^{-4}$ 四舍五入。
- D8：原表列头 “Ours” 在译文中写作 RIMVC。
- D9：原文每页含 Wiley 下载水印，按技能规范略去。
- D10（本轮核对新增）：E12 的“+5.08%”与表 3 数值不自洽——48.08−43.00=5.08 个百分点，但相对于 43.00 的相对提升是 11.81%；作者原文即写 “5.08%”，笔记照录作者表述并写明“百分点”口径，不自行改为相对百分比。
- D11（本轮核对新增）：E13 的“+2.94%”同样为百分点口径（57.90−54.96=2.94；相对提升 5.35%），作者原文写 “2.94%”，笔记照录。
- D12（本轮核对新增）：**表 8 数值差异**——译文 tex/编译 PDF 的 RIMVC 行：ORL Purity = 84.75±2.86、BBCSport Purity = 91.51±0.00；原文 PDF 表 8 对应为 ORL Purity = 77.85±1.33、BBCSport Purity = 90.48±0.27。其余消融数值一致。笔记实验表使用**原文 PDF 截图**（保留原文数值），正文引用以原文为准，并在笔记/审查记录中标注译文差异。

## 裁剪记录（原文 PDF → note_images/）

按技能 `crop_pdf_assets.py` 用显示页坐标（pt，1-based 页码）裁剪，3× 分辨率；跨栏表用整页宽 x≈42–545，单栏表 2 用 x≈42–292。每图以 `pymupdf.get_text(clip=Rect)` 命中表号 + 墨迹比例 0.10–0.13 验证；裁剪图文字层为空是纯栅格化预期。

| 文件 | 原文页 | bbox (x0,y0,x1,y1) | 标签 |
|---|---|---|---|
| table2.png | 8 | 42,30,292,165 | 表 2（单栏） |
| table3.png | 8 | 42,294,545,736 | 表 3（跨栏） |
| table4.png | 9 | 42,294,545,736 | 表 4（跨栏） |
| table5.png | 10 | 42,294,545,736 | 表 5（跨栏） |
| table6.png | 11 | 42,294,545,736 | 表 6（跨栏） |
| table7.png | 12 | 42,30,545,472 | 表 7（跨栏） |
| table8.png | 15 | 42,565,545,735 | 表 8（跨栏） |

复用译文图片：`images/fig1.png`（结构图，原文 p2）、`fig2.png`/`fig3.png`（参数敏感性，p13）、`fig4.png`（k 敏感性，p14）、`fig5.png`（层数，p14）、`fig6.png`（图可视化，p15）、`fig7.png`（收敛，p16）。
