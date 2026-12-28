# Review Record — TCSIMVC 中文 LaTeX 规范化整理

## Source identity
- Paper: *Tensorized and Confidence-Guided Scalable Incomplete Multi-View Clustering With Aligned Anchor Representations*
- Venue: IEEE TMM, 2026. DOI: 10.1109/TMM.2026.3739910.
- Source used: the user-supplied existing Chinese LaTeX translation in this directory (`基于对齐锚表示的张量化置信度引导可扩展不完整多视图聚类.tex`, 808 lines) and its compiled PDF. No new PDF extraction was performed; this task was an **organize/normalize existing translation** task per the skill's "Organize an existing manual translation" route.
- Companion `TCSIMVC/code/` contains an independent Python reproduction (README states it is not author-official code); `TCSIMVC/reference/TCSIMVC.tex` is a copy of the paper translation kept for method reference. These were left unchanged.

## Scope of normalization (2026-11-29)
1. Added the required first line `% !TEX program = xelatex` (governance.md).
2. Converted all 43 bare numeric citations in the body from `~[N]` / `~[N]--[M]` into `\cite{refN}` / `\cite{refN,...}` (3 ranges + 32 singles), matching the existing `\bibitem{ref1}`…`\bibitem{ref43}` order. Numbers are now clickable via `hyperref` with `hidelinks` and `check_tex.py` reports cited=43, bibitems=43.
3. Removed two unused convenience macros `\Fig` and `\Tab` whose definitions contained `\includegraphics{assets/#1.png}` pointing at a non-existent `assets/` directory (3 false-positive image warnings in the baseline check). No invocation existed; all 9 real figures use `\includegraphics{figN}`.
4. Replaced the multi-line inline `$\displaystyle ... $` pair in the unnumbered convergence-residual display (lines 623/628) with `\(...\)` so per-line `$` parity is clean. Display remains unnumbered as in the source.
5. Fixed a missing glyph in bibliography entry `ref26`: Unicode `ℓ` (U+2113, unsupported by the Latin Modern font) → `$\ell_0$`.
6. Backed up the original tex to `_review/original-tex-backup.tex` before editing.

## Deliberately kept as-is
- Equations use the translation's existing `\Eq{N}{...}` macro with `\tag{N}` and source-number prose references (e.g. "式 (3)"), rather than `\label{eq:cN}`/`\eqref`. Renumbering is not needed: the 36 tags run 1–36 in source order, prose references match, and the PDF shows correct numbers. Converting them would risk introducing mismatches in an already correct translation. This is a documented deviation from the skill's preferred `\eqref` convention.
- Editable LaTeX tables (Tables II–V), figure captions, author romanization, empty `\date{}`, section structure, and the original bibliography text/order were preserved.
- Underfull `\hbox` warnings in the compiled log are cosmetic line-breaking artifacts of the two-column layout; no undefined citations, undefined references, or overfull boxes were found.

## Validation
- `check_tex.py`: baseline FAIL (2 issues: cite/bibitem mismatch, 2 bad image targets, odd `$`) → after normalization **OK: no issues detected** (begin/end 37/37, cited=43, bibitems=43, images=9 valid=9).
- `compile_pdf.py`: XeLaTeX two passes, success, **17 pages**, PDF ~1.4 MB. Log contains no undefined citations/references; only cosmetic underfull-box warnings. (The `ℓ` glyph fix was applied after the first successful compile and requires a recompile — see final delivery note.)

## Reference-copy normalization (2026-11-29, follow-up)
- Target: `TCSIMVC/reference/TCSIMVC.tex`, which was byte-identical (SHA256 `281B4DD8…ED916C`) to `_review/original-tex-backup.tex` — the untouched original translation. Per user's "这个也一样，先对齐pdf to latex", the same normalization was applied to this copy.
- Original backed up to `_review/TCSIMVC-reference-original.tex` before editing.
- Applied the same six fixes as the main tex: added `% !TEX program = xelatex` first line; removed dead `\Fig`/`\Tab` macros; converted all 43 bare citations to `\cite{refN}` (3 ranges + 32 singles); converted the multiline inline `$\displaystyle…$` to `\(…\)`; fixed `ℓ0` → `$\ell_0$` in `ref26`; backed up original.
- Extra fix specific to this copy: added `\graphicspath{{../}{../../}}` after the `graphicx` package, because `\includegraphics{fig1}`…`{fig9}` could not resolve from `TCSIMVC/reference/` (the PNGs live in the parent and grandparent directories). `check_tex.py` reports images=9 valid=9 with search_dirs `['reference', '.', '.']`.
- Deliberately kept `\Eq{N}\tag{N}` + source-number prose references for consistency with the main tex (same reasoning as above).
- Validation: `check_tex.py` → **OK: no issues detected** (begin/end 37/37, cited=43, bibitems=43, labels=9 refs=0, images=9 valid=9). `compile_pdf.py` → XeLaTeX two passes, success, **17 pages**, `TCSIMVC/reference/TCSIMVC.pdf` ~1.4 MB; log shows no missing glyphs, undefined citations/references, overfull boxes, or emergency stretch.
- Resulting tex SHA256: `3693C11F4AE1F99030CBE2E8C115F59678972E5F56A569A87D7CADBC7FF774AF`.

## Figure layout reorganization (2026-11-29, follow-up)
- Per user note "这个没有放在images", the 9 figures were moved into the skill's canonical `images/` subfolder: copied `fig1.png`…`fig9.png` from the project root into `images/` (byte-identical), then removed the root-level duplicates.
- Main tex: added `\graphicspath{{images/}}` after the `graphicx` package line.
- Reference tex: changed its `\graphicspath` from `{{../}{../../}}` to `{{../../images/}}` so it resolves the same canonical folder.
- Both `check_tex.py` runs report images=9 valid=9; both PDFs recompiled successfully (17 pages each), confirming all figures render from `images/`.
- Note: the historical backups (`_review/original-tex-backup.tex`, `_review/TCSIMVC-reference-original.tex`) still contain plain `\includegraphics{figN}` with no `\graphicspath` and are kept as unmodified snapshots — they are not build targets.

## Reading-note update to skill spec (2026-11-29, paper-reading-notes)
- Source note: `tcsimvc.md` (263 lines), requested via "使用paper to note skill，按照技能规范更新". Content (research overview, contributions, motivations, algorithm, experiments, source) was already complete and matches the skill's canonical TCSIMVC example body — only three structural gaps needed fixing.
- Fix 1 — title/filename consistency (governance.md): front-matter `title` was a descriptive alias "TCSIMVC｜先对齐锚空间，再约束张量秩"; changed to the verified Chinese translation title "基于对齐锚表示的张量化置信度引导可扩展不完整多视图聚类" and renamed the file from `tcsimvc.md` to `基于对齐锚表示的张量化置信度引导可扩展不完整多视图聚类.md` so filename = title. (`check_notes.py` had flagged "Filename and title differ".)
- Fix 2 — local assets (S2 + scripts.md): all 9 images used `../assets/tcsimvc/original-*.png`, which escapes the note folder and failed `check_notes.py`. Copied the 9 original crops (byte-identical, hashes verified) from `TCSIMVC/original-*.png` into the note-local `assets/tcsimvc/` and rewrote paths to `assets/tcsimvc/...` (links + markdown images). These crops are the skill's canonical TCSIMVC assets (identical to `references/examples/assets/tcsimvc/`).
- Fix 3 — source reference (governance.md): replaced the abbreviated "Tang 等 … 2026" entry with one standard reference with full author order, venue, volume, pages, and DOI — identical to the verified example.
- Original figure/table pages (from skill example review record): 图2 p.17080, 图3 p.17082, 表II p.17085, 表III p.17086, 表IV p.17087, 图5 p.17087, 表V p.17088, 图4 p.17086, 图9 p.17088.
- S2 validation: `check_notes.py` → **errors: []**, images=9 valid, formulas=247, title/filename/h1 consistent. Report saved to `_review/note-check.json` with source SHA-256 `2d6ece1a778e43160402ba62ff866f1d73f175eb3cc414753fd728d2e0a9b961`.
- Review status: **待人工审核**（交付 Markdown 供人工复核；内容未改，仅结构规范化；S2 后如需渲染 HTML 需人工批准并记录批准时哈希）。

## AI use
Normalization and validation were performed with AI assistance following the `pdf-to-chinese-latex` and `paper-reading-notes` skills. The human should review the final PDF and reading note for layout and any remaining translation fidelity issues, especially the \Eq-tag equation convention and the ref26 glyph fix.
