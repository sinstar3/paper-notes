# 笔记解读记录：深度子聚类网络

- 生成日期：2026-11-29
- 笔记：`深度子聚类网络.md`
- HTML：`深度子聚类网络-HTML/index.html`
- 原文 PDF：`Deep subspace clustering networks.pdf`（10 页）
- 译文：`深度子聚类网络.tex`（已存在，内容核对正确，无需重译）
- 核实标题：`深度子聚类网络`（与译题一致）
- 作者（据原 PDF 首页核实）：Pan Ji, Tong Zhang, Hongdong Li, Mathieu Salzmann, Ian Reid；NeurIPS 2017；arXiv:1708.00520

## 产物清单
- 表格截图（原 PDF 裁剪）：note_images/table1.png、table2.png、table3.png、table4.png
- 图片截图（原 PDF 裁剪）：note_images/fig1_cae.png、fig2_arch.png、fig3_affinity.png、fig4_samples.png、fig5_errors.png
- 裁剪脚本：review/do_crop.py；裁剪清单见本记录下方坐标表
- 注：译文文件夹原有的 1.png–6.png 为占位图（字节数与 DEC 论文一致），笔记未采用，全部改用原 PDF 裁剪图。

## 裁剪坐标（PDF points，原 PDF 页号，1-based）
| 文件 | 页 | bbox |
|---|---|---|
| table1.png | 6 | (138,175,470,228) |
| table2.png | 7 | (124,68,478,278) |
| table3.png | 7 | (138,280,470,332) |
| table4.png | 8 | (150,243,458,302) |
| fig1_cae.png | 3 | (150,68,460,120) |
| fig2_arch.png | 4 | (132,68,480,236) |
| fig3_affinity.png | 5 | (152,68,462,190) |
| fig4_samples.png | 6 | (140,73,472,167) |
| fig5_errors.png | 8 | (108,73,504,240) |

## S2 校验
- 报告：review/note-check.json
- sha256：c1c1742f931b0dcadd389bded37cd2a12b11e7d037b2060c0c72a20c6ef3d33b
- 公式：92；图片：9；错误：0

## 内容核对
- 公式编号 (1)–(5) 与原 PDF 一致（已用 pymupdf 从原文逐条提取核对）。
- 表 1–4 数值（网络配置、Extended Yale B 聚类错误率）已用 pymupdf.get_text(clip=Rect) 逐项核对，与截图一致。
- 表 2 全 38 类 Mean：DSC-Net-L2 = 2.67%，EDSC = 11.64%，LRR = 34.87% 等数值与原文一致。
- 关键结论：自表达层作为网络权重端到端学习相似度；预训练+微调避免全零解；自表达层参数 O(N²) 为主要开销。

## 差异说明
- 任务简报中给出的作者"Jiwoong Chang"与原 PDF 不符，已按原文核实为 Pan Ji 等五人。
- 笔记未写复现计划、训练记录或个人判断。

## 2026-12-29 图片修复补记
- 批量扫描发现译文 .tex 引用的图片有 3 张缺失（fig3_affinity_pipeline.png、fig4a_yaleb.png、fig4b_orl.png），且根目录 1.png/2.png 为占位图。
- 修复：1.png→note_images/fig1_cae.png、2.png→fig2_arch.png（原占位图已删除）；fig4a/4b 双子图按原论文实际结构改为单图 fig4_samples.png（四数据集样例条带），并补全残缺 figure 环境的 caption/label/\end{figure}；fig3 用 note_images/fig3_affinity.png 复制为 fig3_affinity_pipeline.png。
- 导言区加 `\tolerance=2000 \emergencystretch=2em \xeCJKsetup{CheckSingle=true}` 消除 2 处中文断行 Overfull（31.1pt/23.4pt）。
- 复检：check_tex images=4 valid=4 OK；compile_pdf 两遍通过，Overfull 0（>10pt），PDF 647 KB 8 页。

## 审批状态
- 用户已明确跳过 HTML 人工确认门槛，S3 直接导出，未加"待确认"标记。
