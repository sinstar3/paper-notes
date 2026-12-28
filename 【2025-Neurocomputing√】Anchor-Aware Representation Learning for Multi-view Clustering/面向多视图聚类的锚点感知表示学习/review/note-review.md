# AARLMC 解读笔记 · S2 / S3 记录

## S2 — 检查与 hash 锁定

- 检查对象：`面向多视图聚类的锚点感知表示学习.md`（CRLF 行尾）
- 命令：`python C:/Users/xin shen/.dsh/skills/paper-reading-notes/scripts/check_notes.py 面向多视图聚类的锚点感知表示学习.md --report review/note-check.json`
- 结果：**0 错误**；formulas=171（公式定界符计数，含 58 个编号独立公式 + 行内符号）；images=22（10 张原 PDF 表裁图 + 12 张译文图 fig1–5/7–8/10–14）。
- 标题一致性：source stem / front matter `title` / 唯一 h1 均为「面向多视图聚类的锚点感知表示学习」，三处一致。
- 引用合规：`\cite{` / `\ref{` 残留扫描均为 0；笔记引用统一用 `[1]`；无 `TODO`、无未替换 `%%EQ` 占位符、无模板占位符。
- **SHA-256（S2 锁）**：`a460d5e47fc9caaaf47c553b9eb7a4f3c308ba391435beb3168907bf746a58b5`
- 该 hash 作为 S3 `render_html.py --expected-sha256` 输入；S2 之后未再修改笔记 md，hash 有效。

## S3 — HTML 渲染与核对

- 命令：`python C:/Users/xin shen/.dsh/skills/paper-reading-notes/scripts/render_html.py 面向多视图聚类的锚点感知表示学习.md --out 面向多视图聚类的锚点感知表示学习-HTML --expected-sha256 a460d5e47fc9caaaf47c553b9eb7a4f3c308ba391435beb3168907bf746a58b5`
- 模板：`references/templates/html`（含 katex.min.css / katex.min.js / contrib/auto-render.min.js / 字体，共 66 文件）。
- 核对项：
  - HTML `<title>` 与 `<h1>` 均为「面向多视图聚类的锚点感知表示学习」，与 md 四处一致。
  - KaTeX CSS + JS + auto-render 齐全，`renderMathInElement` 配 `$$`/`\(…\)` 定界符，离线可用。
  - 所有 `<img>` 相对路径存在（build.json 中 22 个 assets 已复制进 HTML 目录，逐项存在性校验通过）。
  - 表格被渲染器包裹 `.table-scroll`，无溢出风险。
  - 用户已明确跳过 HTML 人工批准门槛，未加「待确认」标记。
- 结果：HTML 落盘于 `面向多视图聚类的锚点感知表示学习-HTML/index.html`。

## 清理记录

- 删除临时文件：`_gen_eq.py`、`_assemble.py`、`_note_body.md`、`review/_eqbank.json`、`images/_orig-table-*.png`（10 张临时裁图已复制为无 `_` 前缀的正式版后再删）。
- 未修改：译文 `.tex`、code/、数据集、其他论文目录；`raw*.txt`、`.aux/.log/.out/.pdf` 等译文构建产物保持原样。
- `review/evidence-ledger.md` 与 `review/note-review.md` 为本次新产出台账，保留。

## 原文疑点（6 条，均在笔记对应处照录，详见 evidence-ledger.md）

1. 算法 1 输入 β 未定义/未使用。
2. 参考文献 53 著录残缺。
3. PDF 文本层公式乱码（约 821 U+FFFD + 232 私有区字符），公式以译文 tex 为准。
4. Cifar100 α=0.1 量级异常。
5. 参考文献断词 `an-chor`/`learn-ing` 已复原。
6. 强调格式因文本层损坏不可完全恢复。

## 交付清单

- 笔记 md：`面向多视图聚类的锚点感知表示学习.md`
- HTML：`面向多视图聚类的锚点感知表示学习-HTML/index.html`
- 台账：`review/evidence-ledger.md`、`review/note-review.md`、`review/note-check.json`
