# 翻译审查记录 / Translation Review

## 基本信息

- **生成日期**：2026-12-03（Asia/Shanghai）
- **版本**：v1.0（S0→S1→S2 全流程完成稿）
- **技能规范**：`pdf-to-chinese-latex`（S0 提取 / S1 翻译 / S2 校验编译）
- **任务性质**：仅翻译，不做解读，不生成 HTML。

## 核实元数据

| 项目 | 内容 |
|---|---|
| 原文题目 | Plug-and-Play Incomplete Multi-View Clustering via Janus-Faced Affinity Learning with Topology Harmonization |
| 核实中文题目 | 基于双面亲和学习的拓扑协调即插即用不完整多视图聚类 |
| 作者 | Shengju Yu¹, Suyuan Liu¹, Wenhao Shao², Siwei Wang³*, Ke Liang¹, Xihong Yang¹, Tiejun Li¹*, Xinwang Liu¹*（* 通讯作者） |
| 单位 | 1 国防科技大学（NUDT）；2 广西大学；3 智能博弈与决策实验室 |
| 会议 / Venue | CVPR 2026（CVPR 2026 Open Access 主会论文，10 页正文） |
| 发表日期 | 2026-06-01（OpenAlex 记录） |
| DOI | 各学术索引（OpenAlex / Crossref / Semantic Scholar）未检索到该论文 DOI；以 CVPR 2026 官方开放获取页面为准 |
| 核实来源 | scholarly_get（OpenAlex 工作条目 W7241859626）；CVPR 2026 官方 OA 页面；原文 PDF 首页 |
| 方法简称 | PJFTH（Plug-and-play Janus-Faced affinity learning with Topology Harmonization） |

## 文件来源与出处

| 交付文件 | 来源 / 说明 |
|---|---|
| `基于双面亲和学习的拓扑协调即插即用不完整多视图聚类.tex` | S1 全人工翻译主文件；首行 `% !TEX program = xelatex`；`\documentclass[UTF8,twocolumn]{ctexart}`；公式 `\label{eq:cN}` + `\begin{equation}` 自动编号，`\eqref` 交叉引用，无硬编码 `\tag` |
| `基于双面亲和学习的拓扑协调即插即用不完整多视图聚类.pdf` | 本地 XeLaTeX 两遍编译产物（D:\Interpreter\texlive\bin\windows\xelatex.EXE），12 页 |
| `images/fig1.png` | 原文第 2 页 Fig.1（方法总览图，含 Incomplete View / Anchors / Topology Harmonization / View-exclusive Artifact Learning / Consensus Learning / Spectrum Generation / Clustering Results），跨栏图，figure* |
| `images/fig2.png` | 原文第 8 页 Fig.2（Running Time 对比图），跨栏图，figure* |
| `images/fig3.png` | 原文第 8 页 Fig.3（Memory Overhead Comparison，含 (a) NUSCENE / (b) NUJECTEN），单栏图 |
| `images/fig4.png` | 原文第 8 页 Fig.4（Loss Value Evolution，含 (a) NUSCENE / (b) NUJECTEN），单栏图 |
| `raw.txt` | S0 `extract_text.py` 按页提取的原始文本（1073 行，双栏交错），交付时从 `_work/` 复制至本目录 |
| 表格 | Table 1（聚类结果对比，table* 可编辑）、Table 2（数据集详情，tabularx）、Table 3（消融实验，可编辑）——全部数值与表头保留自原文 |

- 所有插图均以 pymupdf 按正文图注坐标手动重裁，使用 `get_text(clip=Rect)` + ink 比例核对（不使用 `read_image` / `modlens_read_image`；`render_figures.py --auto` 未采用）。图注位于裁图框之外，由 LaTeX 中文 `\caption` 替代。
- 跨栏图（fig1/fig2）取完整页宽使用 `figure*`；单栏图（fig3/fig4）使用 `figure`。

## 校验与编译结果

- `check_tex.py`：begin/end 69/69；cited=46，bibitems=55（9 条未引用文献按原文全部保留要求保留：ref6/8/21/23/24/28/36/42/55）；labels=40，refs=29；images=4/4 全部有效；结论 `OK: no issues detected`。
- `compile_pdf.py --keep-aux`：两遍 XeLaTeX 编译成功，PDF 427.6 KB / 12 页。
- 最终日志：Overfull hbox = 0，Overfull vbox = 0，Citation undefined = 0，Reference undefined = 0，LaTeX Error = 0，Undefined control sequence = 0。
- 修复记录：初稿曾有 4 处 Overfull hbox（作者行、式 (6)/(7)、Table 2 维度列），已通过作者行拆行 + `\small`、宽公式 `\resizebox{0.94\linewidth}{!}{\(...\)}` 包裹、Table 2 改为 `>{\centering\arraybackslash}X` 列并 `\footnotesize` 全部消除。

## 原文疑点（逐条照录）

1. 原文 PDF 为双栏排版，`extract_text.py` 直接按页抽取会造成左右栏文本与公式行交错、部分数学符号错行（尤其第 3 页式 (4) 的约束行在 raw.txt 中错序）。处理：以 pymupdf 按栏重新抽取 `_work/col_text.txt` 核对，译文以分栏文本为准。
2. Table 1 中部分方法×数据集×缺失比例单元在原文中为 `--`（原文缺失项，非翻译遗漏），译文一律照录为 `--`。
3. 正文多处引用“补充材料第 5 节”等补充内容，但本次交付仅含主文 PDF（10 页），补充材料不在原文文件内，未翻译。
4. Fig.3 / Fig.4 的子图标注 (a)/(b) 与坐标刻度为矢量图文本层，pymupdf `get_text(clip=Rect)` 未能完全读出；裁图以 ink 比例和位置核对为准，数值细节以图中为准。
5. 各学术索引未检索到该论文 DOI（详见“核实元数据”）；已以 CVPR 2026 OA 页面与原文首页为准核实作者、单位与会议信息。
6. 原文式 (4) 中约束 `Q_v^\top 1_m = 1_m`、`Q_v 1_m = 1_m`、`Q_v \in \{0,1\}` 为根据分栏重抽文本还原，raw.txt 顺序错乱，已在译文中按语义顺序还原。

## 审查状态

- **状态**：通过（translation complete, statically checked, locally compiled, all reported metrics green）。
- **审查范围**：S0 全文通读与元数据核实、S1 全章节翻译、S2 静态检查与 XeLaTeX 编译校验；表格数值、公式编号与引用、图片裁剪均已对照原文核验。
- **局限**：未做逐页人工目视渲染复核（环境无图像输入能力，依 `get_text(clip)` + ink 比例核对裁图）；补充材料不在源文件内，未纳入翻译；未引用文献按用户要求保留。
- **临时文件**：`_work/` 目录（S0 中间产物）于交付前清理。
