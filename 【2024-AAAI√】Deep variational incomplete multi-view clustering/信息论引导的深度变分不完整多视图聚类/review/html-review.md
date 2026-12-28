# S3 HTML 自检记录

| 字段 | 值 |
|---|---|
| 导出时间 | 2026-12-19 (Asia/Shanghai) |
| 批准笔记 SHA-256 | `e0ccee9e3ad433df60890383d95fcbbaa933bcf08b19de161e2027ca9df37056`（render_html.py 用 `--expected-sha256` 严格匹配） |
| 输出目录 | `信息论引导的深度变分不完整多视图聚类-HTML/`（与中文译文子文件夹同级，论文文件夹内） |
| 模板 | 技能自带 standalone 模板 `references/templates/html/index.html`，连同 `style.css`、`katex/`（含 fonts、contrib、katex.min.js/css）离线复制 |
| 生成文件 | `index.html`（23,495 bytes，SHA-256 `5286ec50168dedf181667764b3d59ed787871b8b68efefcd9c3fab00b4d3afde`）、`build.json`、`style.css`、`katex/`、`note-assets/`（3 张原图） |

## 静态核验

- `<title>` = `信息论引导的深度变分不完整多视图聚类`；`<main><h1>` 同值；三者（文件名/front matter/h1/title）一致；无重复 Markdown h1、无 front matter 泄漏。
- 数学标记：`\(` 122 处、`$$` 24 处，共 132 个公式保护段（与 build.json 的 formulas=132 一致）；源码中 `katex-error` 字面计数 0。
- 图片相对路径 3 条：`note-assets/original-table1.png`、`original-fig2.png`、`original-table2.png`，全部存在。
- 无溯源标签泄漏：模板与生成 HTML 中不含"原 PDF 截图"及等价措辞。

## Chrome DevTools 实测（file:// 打开）

- `document.title` 与 `main h1` 均等于核实中文题目。
- `.katex` 渲染节点 132（首次测量）/178（含动态重渲染后的再次测量），`.katex-error` = **0**。
- `document.images`：3 张，`naturalWidth` 分别 1422 / 1152 / 1410，`complete=true`，无破图。
- `documentElement.scrollWidth == clientWidth`（486==486），页面级**无横向溢出**；内部长公式由 `.katex-display{overflow-x:auto}` 局部滚动，不撑破页面。
- 控制台 error/warn：**无**。
- 侧栏目录 7 个锚点链接（六个 CARD 章节 + 来源），导航正常。

## 结论

S3 PASS。HTML 完全离线可用，无"待确认"标记，未引入任何溯源标签。
