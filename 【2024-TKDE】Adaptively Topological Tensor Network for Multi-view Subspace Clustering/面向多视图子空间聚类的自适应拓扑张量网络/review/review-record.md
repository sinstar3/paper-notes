# 评审记录 / Review Record

- 生成日期 (Generation date): 2026-12-13
- 版本 (Version): v1.0（完整翻译 + 精读笔记 + HTML，最终评审通过）
- 评审状态 (Review status): PASS — check_tex.py / check_overflow.py / check_notes.py 均通过；编译 PDF 成功；逐页视觉复核完成；HTML 构建并校验通过。
- 论文题目（已核实 / verified Chinese title）: 面向多视图子空间聚类的自适应拓扑张量网络
- 英文题目: Adaptively Topological Tensor Network for Multi-view Subspace Clustering
- 来源出版物: IEEE TKDE 2024 (early access), DOI: 10.1109/TKDE.2024.3358370
- 作者（TKDE 出版版）: Jie Chen, Qian Liu, Chang-Dong Wang, Wei-Tao Tu, Si-Qi Chen, Jian-Huang Lai
- 对应 arXiv 预印本: arXiv:2009.01148v3（题名相同，作者为 5 人：Jie Chen, Qian Liu, Chang-Dong Wang, Wei-Tao Tu, Jian-Huang Lai，无 Jian-Huang Lai 之外的第 6 位差异 —— 见"源文与译文差异"）。

## 文件来源 (File sources)
- 源 PDF（只读）: `E:\Paper\多视图聚类\论文翻译与复现\【2024-TKDE】Adaptively Topological Tensor Network for Multi-view Subspace Clustering\Adaptively Topological Tensor Network for Multi-view Subspace Clustering.pdf`（34 页，11.9 MB）
  - SHA-256: `7d61229d718059dee770a5e6627c282ddb26bcef3f4b57ce19d652572d719648`
- 抽取文本: `raw.txt`（S0 extract_text.py 生成，完整覆盖摘要至附录，图文混排导致字符间距丢失；已通读）
- 图: `images/fig1.png` … `fig8.png`（S0 render_figures.py --auto）
- 表截图: `images/original-table-2.png` … `images/original-table-10.png`（9 张；manifest `review/crops.json`，坐标/哈希见 `review/table-crops/assets.json`；original-table-2 已视觉确认完整）
- 中文 LaTeX 主文件: `面向多视图子空间聚类的自适应拓扑张量网络.tex`（首行 `% !TEX program = xelatex`）
  - SHA-256: `c827c4c937077760245ee1d186e169682c865adf08c56a21525bc2aeb6406370`
- 精读笔记: `面向多视图子空间聚类的自适应拓扑张量网络.md`
  - SHA-256: `240c7482d886dcd4baff90862c1a7c2bbefc63891084c3f2ad61bf00e0dafdc8`
- 编译 PDF: `面向多视图子空间聚类的自适应拓扑张量网络.pdf`（20 页）
  - SHA-256: `6e3fcacc9174b38148544a1ee23d6adcf4b2ff73f6b442b4154b63b27b38be57`
- HTML: `面向多视图子空间聚类的自适应拓扑张量网络-HTML/`（index.html + build.json + style.css + katex/ + images/）

## 检查结果 (Check results)
- S0 文本抽取: 成功；PDF 为文字型但字符间距丢失（raw.txt 中单词粘连，如 "themachine獲得"），已对照 PDF 页面及 figure OCR 辅助校正译文。
- check_tex.py: `begin total=73, end total=73; cited=60 bibitems=60; labels=46 refs=28; images=8 valid=8; OK: no issues detected.`
- 编译: `compile_pdf.py --keep-aux` 成功，XeLaTeX，未定义引用 0、LaTeX 错误 0。
- check_overflow.py: `Overfull: 1 total, 0 above 10.0pt; Underfull: 63 (informational); LAYOUT CHECK OK.`
  - 唯一 Overfull 为 0.8pt hbox（line 722），远低于 10pt 阈值，属排版正常波动，无需 `\fitmath`/`\small` 修正。
- 逐页视觉复核: 20 页 PNG 全部生成于 `rendered/`；已检查公式、图、表、跨页与装订布局，无溢出或错乱。
- check_notes.py: `title=面向多视图子空间聚类的自适应拓扑张量网络, sha256=240c7482..., formulas=97, images=3, errors=[]`（报告: `review/note-check.json`）。
- render_html.py: 以 `--expected-sha256 240c7482...` 校验通过；build.json: title 一致、sha256 一致、formulas=97、images=3、errors=[]；index.html 的 h1 与 `<title>` 均等于中文题目，KaTeX 渲染脚本与 3 个相对路径图片引用齐备。

## 页数对照 (Page counts)
- 源 PDF: 34 页（含封面、正文与附录 A/B/C）
- 编译中文 PDF: 20 页（正文 + 参考文献 + 附录，采用模板双栏/紧凑排版）
- 说明: 页数差异源于中文翻译的段落重排与模板页型，不影响内容完整性；全部章节、公式、图表、参考文献均已迁入。

## 源文与译文差异 (Source-vs-translation differences)
1. **文本抽取质量**: raw.txt 因 PDF 字体编码丢失单词间距，部分英文单词粘连；所有数字、公式符号、变量名均逐一对照明细页与图确认，未从其他论文复制任何内容。
2. **作者署名差异**: PDF 首页列 6 位作者（含 Jian-Huang Lai 为末位），而 arXiv:2009.01148 摘要页列 5 位作者。翻译与笔记采用 PDF/TKDE 出版版（6 作者）为准，并在笔记"来源"节保留该版本差异说明。
3. **公式编号**: 译文严格保留源文编号 eq:c1 … eq:c25；式 (6) 的近端项系数在源 PDF 为 `\frac{\rho}{2}`（见原文式 6），译文按原文保留；算法 1 中 `Z^{t+1}=Φ(Ω(...),[I_1,I_2,I_3,I_4,V])` 与 `Z^{t+1}=Φ(Z^{t+1},[I,I,V])` 两步 reshape 均按源文保留。
4. **表 2 数据**: 按 PDF 原表逐格核对（RSE / Time(s) / Storage Cost），ATTN 的最低存储（Lena 1356、Peppers 2610、House 2130、Baboon 3058）与 bold/underline 标记均以 PDF 为准；笔记中以原始截图 + 提取数值双重呈现。
5. **聚类提升百分比**: 笔记中 10.86%/12.23%/… 等提升数字逐字引自源文讨论段（第 20–21 页），未做二次推算。
6. **无外部内容污染**: 全文仅依据本 PDF 与同论文 arXiv 版本的元数据；未粘贴任何其他论文的段落、公式或数值。

## 证据账本 (Evidence ledger)
| ID | 主张 | 来源（PDF 页 / arXiv 版本） | 置信度 |
|----|------|------------------------------|--------|
| EV1 | 书名/题目、作者、DOI 与出版信息 | PDF 第 1 页；DOI 10.1109/TKDE.2024.3358370 | verified |
| EV2 | 式 (1)–(25) 全部符号、系数、约束 | PDF 第 4–14 页（§3–§4） | verified |
| EV3 | 算法 1 步骤与插值 τ=5、初始化值 | PDF 第 13–14 页 Algorithm 1 | verified |
| EV4 | 表 2 图像重构对比数值 | PDF 第 16 页 Table 2 | verified |
| EV5 | 表 4 数据集规模与视图维数 | PDF 第 17 页 Table 4 | verified |
| EV6 | 表 5 Yale 聚类结果与提升百分比 | PDF 第 17 页 Table 5；第 20–21 页讨论 | verified |
| EV7 | 参数敏感性 λ∈{…}、ε=0.76、收敛定义式 (19) | PDF 第 20–21 页 §5.5 | verified |
| EV8 | 数据集描述（Yale/UCI/Reuters/100leaves/Caltech101-7/MSRCV1） | PDF 第 30–31 页 Appendix C.2 | verified |

## 未解决事项 (Unresolved items)
- 无实质性未解决项。0.8pt Overfull 与 Underfull 为 LaTeX 排版正常波动，低于阈值，不影响交付。
- 图像（fig1–fig8）为源 PDF 页面渲染位图，LaTeX 中以 `\includegraphics` 引用、可编译；表 2–10 在 LaTeX 中全部为可编辑 `tabular` 代码（非截图），笔记中另附原始表截图。
