# Project Writing Profile Template

Copy this template into your research repository (e.g., `docs/project-profile.md` or merge relevant items into `AGENTS.md`) to configure project-specific rules while inheriting universal `taojie-paper-writing` workflows.

```markdown
# Project Writing Profile: <Project Short Name>

## 1. Paper Identity & Positioning
- **Paper Type:** <Empirical Study | Method / System Paper | Benchmark / Dataset Paper>
- **Target Venue & Deadline:** <e.g., ACL 2027 ARR / NeurIPS 2026 / ICSE 2027, Main-text page limit: 8 pages>
- **Working Title:** <Exact locked title>
- **Framing Choice:** <e.g., Use "evaluation dataset" rather than "benchmark"; emphasize system-level pipeline diagnosis>
- **Locked Research Questions / Core Claims:**
  1. <RQ1 exact wording>
  2. <RQ2 exact wording>
  3. <RQ3 exact wording>

## 2. Canonical Terminology & Forbidden Synonyms
- **Core Phenomenon / Method Name:** <Exact term + abbreviation>
- **Mandatory Term Mapping:**
  - Use `<canonical term>` -> NEVER use `<synonym A>`, `<synonym B>`
  - Pipeline stage names: `<stage 1>`, `<stage 2>`, `<stage 3>`

## 3. Prose, Punctuation, and Statistical Preferences
- **Sentence Length Warning Threshold:** <Default: warn > 35 words, hard split > 45 words>
- **Punctuation Rules:** <e.g., Standard academic punctuation | No colons or semicolons in English prose, titles, or captions>
- **Percentage & Difference Units:** <e.g., Always use `%` for both rates and rate differences with explicit direction `A - B (%)`; avoid `pp` / `percentage points`>
- **Confidence Intervals & Counts:** <e.g., Keep 95% CIs out of narrative prose and report in Appendix master tables; report percentages rather than raw case counts in prose>
- **Figure / Table Callout Style:** <e.g., Integrate into sentences ("as shown in Figure 2"); avoid sentence-final "(Figure 2)">

## 4. Visual & Table Conventions
- **Column Widths & Fonts:** <e.g., Single-column 7.7 cm, double-column 16.0 cm, 11 pt Times Roman>
- **Semantic Color Palette:** <e.g., Baseline `#666666`, Primary/Modified `#0072B2`, Third series `#D55E00`; no hatching on color figures>
- **Table Highlighting Rule:** <e.g., Bold key summary/extreme numbers and explain bolding explicitly in every table caption>

## 5. Approved Reference Exemplars
- **Overall / Prevalence Style:** <Paper Title (Venue Year) + local path or URL>
- **Diagnostic / Mechanism Style:** <Paper Title (Venue Year) + local path or URL>
- **Intervention / Discussion Style:** <Paper Title (Venue Year) + local path or URL>

## 6. Collaboration & Execution Permissions
- **Drafting Workflow:** <Default: Plain-text preview in chat -> Author approval -> Write to LaTeX>
- **Compilation Rule:** <Default: Do NOT auto-compile PDF unless explicitly requested by author>
- **Remote Sync Rule:** <Default: Push to Overleaf / GitHub only when explicitly requested>
```
