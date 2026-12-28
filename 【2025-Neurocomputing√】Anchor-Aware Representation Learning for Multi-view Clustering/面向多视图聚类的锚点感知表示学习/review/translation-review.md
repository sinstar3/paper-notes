# AARLMC 论文翻译复核记录

## 一、任务与产物清单

- **任务性质**：仅做英文→中文 LaTeX 翻译（`pdf-to-chinese-latex`），不做解读笔记、不生成 HTML、不生成 md（本复核记录按技能规范要求的例外）。
- **原论文**：Anchor-Aware Representation Learning for Multi-view Clustering（Haotian Zhang, Wei Guo, Ruiyin Liu, Qiang Yang, Xuefei Xiao, Jilin Li, Gang Lei, Gang Chen），Neurocomputing 656 (2025) 131441，DOI 10.1016/j.neucom.2025.131441，Published 2025-09-02。
- **中文题目**：面向多视图聚类的锚点感知表示学习。

### 交付产物

| 产物 | 路径 | 说明 |
| --- | --- | --- |
| 主 tex | `../面向多视图聚类的锚点感知表示学习.tex` | ctexart 双栏，首行 `% !TEX program = xelatex`，空日期；自包含（无 `\input` 依赖） |
| 编译 PDF | `../面向多视图聚类的锚点感知表示学习.pdf` | 24 页，约 3669.8 KB |
| 插图 | `../images/fig1.png` … `fig14.png` | 14 张裁图，全部有效被引用 |
| 本复核记录 | `translation-review.md` | 本文件 |

主 tex 内容覆盖：摘要、引言、相关工作、方法（式 (1)–(58) 全部转写，含约束、两个性质及证明）、实验（16 个结果表 + 参数表 + 复杂度表 + 消融表，共 18 个可编辑 LaTeX 表格）、结论、CRediT 作者贡献声明、利益冲突、致谢、数据可用性，以及 70 条参考文献。

## 二、公式与表格

- **编号公式**：原文式 (1)–(58)，共 58 个编号；转写时式 (7)、(8) 因“目标函数 + 约束”共用同一编号，各拆成两个 equation 环境并复用同一 `\tag{}`，故 `\tag{}` 出现 60 次（编号 1–58 唯一，7/8 各两次）。
- **表格**：18 个可编辑 LaTeX 表格（含 Table 1–12 及参数/复杂度/消融等）。表格数字、±、模型名、指标（ACC/NMI/Purity/Fscore/Precision/ARI）直接由 PDF 文本层 `pymupdf get_text()` 读出照录，未读图。
- **转写方式**：方法页公式因 PDF 文本层乱码，用 pymupdf 将方法页渲染为 PNG（`page.get_pixmap(matrix=pymupdf.Matrix(2.2,2.2))`），再用 `read_image` 逐页读取并逐字转写；表格用 `get_text(clip=Rect)` 核对。

## 三、check_tex 指标（全绿）

```
begin total=139, end total=139
cited=70 bibitems=70
labels=102 refs=61
images=14 valid=14  (search_dirs: ['面向多视图聚类的锚点感知表示学习', '.'])
OK: no issues detected.
```

## 四、XeLaTeX 编译指标（两遍编译成功）

- 编译命令：`python compile_pdf.py . --main "面向多视图聚类的锚点感知表示学习.tex" --keep-aux`
- 结果：PDF 生成，24 页。
- 日志统计：

| 检查项 | 数量 |
| --- | --- |
| Overfull hbox/vbox | 0 |
| LaTeX Error | 0 |
| Emergency | 0 |
| Missing character | 0 |
| Citation undefined | 0 |
| Reference undefined | 0 |
| Undefined control sequence | 0 |
| Underfull（信息性，非错误） | 25 |

超宽公式统一用 `\adjustbox{max width=\linewidth}{$\displaystyle ...$}`（宏 `\fitmath`）包裹；超宽表格用 `table*` + `\footnotesize` + `\setlength{\tabcolsep}` + adjustbox；长段落用 `sloppypar`。

## 五、原文疑点照录（如实保留，未擅自篡改）

1. **Algorithm 1 输入符号**：原文算法 1 输入写为 `α, β`，但全文 β 从未被使用/定义（疑为原文笔误）。译文中照录为 `α, β`，未改写。
2. **参考文献 53 格式残缺**：原文该条著录本身即残缺（“Multi-View Clustering via Late Fusion Alignment Maximization., IJCAI, in, 2019, pp. 3778–3784.”，含多余标点与 `in,` 占位）。译文按原文照录。
3. **PDF 文本层公式乱码**：方法页文本层约含 821 个 U+FFFD 替换字符与 232 个私有区字符（0xE000–0xF8FF），无法直接转录；公式全部改由页面渲染图 `read_image` 逐字转写，并已与原文逐式核对。
4. **Cifar100 参数 α=0.1**：参数表中 Cifar100 的 α 取值 0.1 与其他数据集（20–90）量级差异明显，疑为原文数据异常，但按原文照录。
5. **参考文献断词**：原文 ref 中 `an-chor`、`learn-ing` 等换行断词，译文已按语义修复为 `anchor`、`learning`（属排版断词，非内容改动）。
6. **加粗/下划线强调不可恢复**：PDF 文本层损坏导致部分正文的加粗/下划线强调无法从文本层还原，译文按语义与上下文处理，可能与原文排版偶有出入。

## 六、元数据来源

- 中文题目、原题目、作者列表、出处（Neurocomputing 656 (2025) 131441）、DOI、Published 日期：由 lead 在委托任务中给出并明确“已核实，直接采用”，未再另行核验。
- 官方代码仓库：https://github.com/guowei1314/AARLMC （仅有 MATLAB 代码，无 LaTeX 源码；无 arXiv 源码），由前序会话核实。
- 公式与表格内容来源：原 PDF（`Anchor-Aware Representation Learning for Multi-view Clustering.pdf`，19 页）逐页渲染与文本层读取。

## 七、清理情况

- 已清理本会话自产的全部 `_` 前缀临时文件（反汇编脚本 `_fix*.py`、`_assemble.py`、`_build_*.py`、`_dump_*.txt`、`_part*.tex`、`_refs*`、`_tables.tex`、`_minilat*` 系列、渲染中间 PNG `_pf*.png`/`_formula_p*.png`/`_inspect_p*.png`/`_probe*.py` 等）。
- 保留：`\input` 依赖文件（主 tex 自包含，实际无依赖）、`images/fig1–fig14.png`、原始资产 raw.txt/raw_ft.txt/raw_ord.txt、主 tex 与 PDF 及 aux/log/out。
- 未触碰 `code/`、数据集及其他论文目录。

（本记录由子代理 aarlmc-translate3 生成，所有指标取自实际运行的 check_tex 与两遍 XeLaTeX 编译日志，未夸大。）
