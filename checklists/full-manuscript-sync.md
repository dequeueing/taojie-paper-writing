# Full-Manuscript Integration & Sync Checklist (`Stage G6`)

Run this checklist when synchronizing approved prose into LaTeX/Markdown across sections or preparing a full-paper review pass.

---

## 1. Cross-Section Promise & Number Alignment

- [ ] **Abstract $\leftrightarrow$ Intro $\leftrightarrow$ Results $\leftrightarrow$ Conclusion:** Every headline metric, sample count, system count, and directional takeaway matches identically across all four locations with zero drift.
- [ ] **RQ / Section Headings:** Every Research Question wording, order, and subsection heading matches the exact formulation locked in the Introduction or Study Overview.
- [ ] **Sequential Handoffs:** Each subsection's closing takeaway or `Finding` box naturally motivates the question asked by the next subsection.

## 2. Main Text $\leftrightarrow$ Appendix Bidirectional Hygiene

- [ ] **No Broken Pointers:** Every `"We report further details in Appendix A.X"` in the main text points to the exact Appendix label containing those tables/examples.
- [ ] **Concrete Audit/Error Examples Present:** Where main text summarizes human/LLM validation or qualitative failure modes, the Appendix includes concrete real examples (e.g., Pass vs. Fail pairs) rather than abstract prose alone.
- [ ] **Stale Deletions Purged Everywhere:** Any pilot-item detail, deprecated table, or exploratory micro-test removed from the main text has also been removed from the Appendix and cross-references (`\ref{...}`).

## 3. Terminology, Displays, and Citations

- [ ] **Canonical Term Consistency:** Core phenomena, pipeline stages, and metric names use identical terminology across main text, figure axis labels, legends, table headers, and captions (no synonym swapping for stylistic variety).
- [ ] **Self-Contained Displays:** Every Figure and Table is referenced in prose (`As shown in Figure X...`), key numbers in tables are highlighted consistently, and every caption explains highlights, metrics, and abbreviations standalone.
- [ ] **Citation Hygiene:** External papers, datasets, and tools use proper bibliographic citations (`\cite` / `\citet` / `\citep`) with zero undefined keys or bare footnote URLs (unless required by venue policy), and zero unresolved `??` cross-references remain.

## 4. Whole-Paper Visual Layout Audit (When Compilation Is Authorized)

- [ ] **Page Budget:** Main text (excluding Limitations, Ethics, References, and Appendix per venue rules) fits cleanly within the target page limit.
- [ ] **Zero Layout Defects:** Zero `Overfull \hbox` table/equation collisions, zero stalled two-column float queues pushing Appendix tables pages away, no split `Finding` boxes across column breaks (`nobreak=true`), and harmonious typography/color palette across all figures at 100% A4/Letter print scale.
