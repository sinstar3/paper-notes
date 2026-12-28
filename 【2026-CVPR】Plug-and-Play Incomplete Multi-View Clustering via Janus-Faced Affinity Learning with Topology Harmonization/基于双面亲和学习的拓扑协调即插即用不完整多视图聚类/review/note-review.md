# 笔记复核记录（S2 / S3）

## 核对元数据

- 中文题目（四处一致）：基于双面亲和学习的拓扑协调即插即用不完整多视图聚类
  - md 文件名：一致
  - front matter `title`：一致
  - h1：一致（HTML 的 `<title>`/`<h1>` 由 S3 校验，见下）
- 方法：PJFTH；作者 Shengju Yu 等；CVPR 2026；无 DOI（来源为 CVPR 开放获取官方页面）。

## S2 check_notes.py 结果

- 命令：`python scripts/check_notes.py "<笔记md>" --report "review/note-check.json"`
- **错误数：0**（`errors: []`）
- **SHA-256（笔记源文件原始字节）**：`e9ab9411787f01c066b90172c8d5d5850bf361a873737c03f38ce84a8fa05a4e`
- **公式数（formulas）**：172
- **图片数（images）**：7
- 报告文件：`review/note-check.json`

## 内容核对（对照 evidence-ledger.md 与 TOMD）

- 六章结构完整：①主要研究内容 ②主要贡献 ③主要动机 ④具体算法 ⑤实验与结果分析 ⑥总结 + 来源。
- 前三节构成完整 problem→method 链：问题（伪影污染 + 锚点顺序失配 + 超参/开销）→设计（双面亲和 + 置换对齐 + 无参线性更新）→贡献（含机制与证据）。
- 核心求解链核对：\(E_vE_v^\top\) 对角 → \(D_v\odot B_v\)、\(H_v\odot G_v\)、\(H\odot G_v\)；六步顺序 \(C_v\to Q_v\to H\to H_v\to\theta_v\to\beta_v\)；各变量来源、维度、约束与下游用途齐全，公式编号 (1)–(28) 与原 PDF 一致且用 `\tag{N}` 保留。
- 实验表为原 PDF 截图并置于依赖它们的叙述旁：表 1/表 2（第 7 页）、表 3（第 8 页）；关键图复用译文 images/fig1–fig4.png。排名表述均含具体方法与数值及场景；消融、资源开销、收敛结论均有对应实验/图支撑。
- 数学定界符成对、相对图片路径全部存在、无 `__TITLE__/__TOC__/__ARTICLE__/TODO` 占位符。
- 来源节仅一条标准参考（CVPR 2026 官方 OA 链接）；引用为 [N]，无 `\cite{}`/`\ref{}` 残留。

## 原文疑点体现方式

六项疑点以「原文疑点照录」引用块写入笔记对应处，一律照录、不擅自修正：
1. 双栏抽取错行（式(4) 约束行按语义重排）——笔记式(4) 处注明。
2. 表 1 `--` 为原文缺报项——笔记表 1 说明处注明，单元一律保留 `--`。
3. 正文引用「补充材料第 5 节」但仅 10 页主文在源文件——笔记求解步骤后照录说明。
4. 图 3/图 4 矢量文本层读不全——笔记图 3 处注明裁图以 ink 比例与位置核对。
5. 无 DOI——来源节注明「该论文无 DOI」。
6. 式(4) 约束还原——第 1 条内一并列明 \(Q_v^\top\mathbf 1_m=\mathbf 1_m\)、\(Q_v\mathbf 1_m=\mathbf 1_m\)、\(Q_v\in\{0,1\}\)。

## S3 HTML 导出核对

- 命令：`python scripts/render_html.py "<笔记md>" --out "<根目录>/基于双面亲和学习的拓扑协调即插即用不完整多视图聚类-HTML" --expected-sha256 "<S2哈希>"`
- 导出成功。`build.json` 记录 sha256 与 S2 一致：`e9ab9411787f01c066b90172c8d5d5850bf361a873737c03f38ce84a8fa05a4e`，formulas=172，images=7，errors=[]。
- HTML `<title>`：等于中文题目「基于双面亲和学习的拓扑协调即插即用不完整多视图聚类」——通过。
- HTML `<h1>`：等于中文题目——通过。
- KaTeX：模板引入 `katex/katex.min.css` 与 `katex/katex.min.js`，assets 目录含 katex.min.css/katex.min.js/fonts/contrib/LICENSE——通过。
- 图片：HTML 中 7 个 `src="note_images/…"` 相对路径逐一核对，全部在 HTML 输出目录的 `note_images/` 中存在（fig1/2/3/4.png、original-table-1/2/3.png）——通过。

## 临时文件清理

- 已删除工作目录（论文翻译与复现）根层全部 36 个 `_` 前缀临时文件（探针、裁图脚本、状态草稿等）。未触碰 code/、数据集、其他论文目录内部文件。
