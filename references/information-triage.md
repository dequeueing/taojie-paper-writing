# 3-Tier Information Triage: Main Text vs. Appendix vs. Delete

AI-generated drafts routinely overwhelm readers because the writer dumps its entire working context—sampling logistics, discarded warmup trials, low-level implementation hooks, secondary subgroup slices, and inline confidence intervals—into main-text paragraphs.

Before writing or revising any section, run every candidate fact through **3-Tier Information Triage**.

---

## The Two Triage Tests

1. **Test A (Main-Text Entry Test):**
   > *"If I remove this fact from the main text, will a first-time reader misunderstand the research question, misjudge the fairness of the comparison, miss the primary empirical/methodological takeaway, or lose the causal mechanism?"*
   - If **Yes** $\rightarrow$ Keep in **Tier 1 (Main Text)**.
   - If **No** $\rightarrow$ Demote out of Main Text and apply Test B.

2. **Test B (Appendix vs. Trash Test):**
   > *"Does an independent researcher or skeptical reviewer need this exact detail to reproduce the experiment, verify statistical bounds, or inspect concrete boundary examples—without getting confused or handed an uncontextualized tangential flaw?"*
   - If **Yes** $\rightarrow$ Place in **Tier 2 (Figures/Tables or Appendix)** with a clean standalone pointer at the end of the main-text paragraph.
   - If **No** (it is merely chronological lab history, discarded pilot runs, internal engineering workarounds, or exploratory dead ends) $\rightarrow$ **Tier 3 (Delete from the Paper Completely)**—do not put it in the Appendix either.

---

## Tier Mapping Reference Table

| Information Category | Tier 1: Main Text | Tier 2: Displays & Appendix | Tier 3: Delete Completely (Lab Notebook Only) |
|---|---|---|---|
| **Experimental Setup & Sampling** | Core task definition, evaluation scale, why specific systems/datasets qualify, and what is held fixed in comparisons. | Stratification quotas, exact prompts, hyperparameter tables, hardware specs, runtime budgets, and multi-round scheduling mechanics. | `"After excluding three pilot items..."`, `"We first ran a 20-sample sanity check..."`, batch retry scripts, or historical subset mismatches during debugging. |
| **Human / Judge Validation** | Why bias is controlled (e.g., cross-model judge + blind human annotation), sample size, strict composite pass rate, negative-control sanity check + explicit conclusion. | Full scoring rubrics, dimension-by-dimension distributions, agreement matrices, and concrete Pass/Fail pair examples. | Exploratory prompt tweaks on tiny subsets, annotator calibration warmups, or uncontextualized micro-flaws that do not affect main conclusions. |
| **Quantitative Results** | Overall direction, 2-4 anchor numbers capturing extremes or key contrasts, and plain-English statistical significance conclusions. | Complete System $\times$ Domain $\times$ Scenario master tables, 95% confidence intervals, and secondary subgroup exceptions. | Reciting every bar already printed on a chart; repeating both `Rate` and `100% - Rate` everywhere; raw bootstrap iteration counts in prose. |
| **Pipeline / System Mechanisms** | High-level functional stages already introduced earlier (`initial retrieval`, `reranking`, `answer synthesis`) and the primary bottleneck contrast. | Exact internal cutoffs (`top-70 passages`, `500-second timeout split`), stage-transition matrices, and full trace breakdowns. | Raw internal variable names, log file formats, or unexplained architectural jargon dropped once and never used again. |
| **Sensitivity & Ablations** | Only sensitivity checks that directly resolve a natural reader doubt about the main claim, introduced with a clear bridging question. | Additional subset checks (e.g., restricting to highest-scoring audit items) when they merely confirm the main table stays unchanged. | Defensive tangents that answer a question no reader asked while raising three new doubts the paper cannot answer. |

---

## Common Triage Traps to Avoid

1. **The "We Suffered Through This Setup, So We Must Explain Every Knob" Trap.**
   If an experiment used four interleaved evaluation rounds on 90 queries for Pipeline A and two fixed-context rounds on 60 queries for Pipeline B to control API variance, **do not** force the main-text reader to parse that scheduling matrix before seeing a single result. State the conceptual protocol in two plain sentences (*"For each sampled query, we replace the original input with one variant at a time under identical settings across multiple runs and compare against the unmodified input in the same run. We report sampling details in Appendix A.4."*) and put the round matrix in the Appendix.
2. **The "Dump Everything into Appendix Without Cleaning" Trap.**
   The Appendix is part of the reviewed submission, not a trash bin. If a pilot detail or exploratory micro-test was removed from the main text because it confuses readers or creates a false impression of unreliability, remove it from the Appendix too.
3. **The "Sudden Mid-Paragraph Detail Ambush" Trap.**
   Never interrupt a clean causal explanation with an unintroduced engineering detail (*"Even in runs finishing before the 500-second timeout budget..."* when no timeout budget was ever mentioned). Keep the main-text causal chain pure and move runtime breakdowns to the Appendix.
