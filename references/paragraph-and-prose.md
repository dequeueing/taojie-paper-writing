# Paragraph Logic, Sentence Readability, Numbers, and Displays

Use this guide during **Stage G4 (Plain-Text Drafting)** and **Stage G5 (Pre-Delivery Dual Audit)** to ensure every paragraph reads smoothly on the first pass.

---

## 1. Results & Analysis Paragraph Architecture (4-Part Linear Arc)

Structure empirical or experimental analysis paragraphs in four clean moves:

1. **Move 1 — Direct Takeaway Topic Sentence (Never Cite the Appendix Here).**
   - State the paragraph's central finding or contrast immediately in plain words.
   - Do **not** open with *"As detailed in Appendix A.3 and Table 4..."* or coin undefined compound labels (*"upstream-bottlenecked pipelines versus downstream-bottlenecked agents"*). State directly what happens (*"Failures occur at opposite stages across the evaluated systems, falling primarily before answer generation in Systems A, B, and C, yet primarily after evidence collection in System D."*).
2. **Move 2 — Single-Axis Evidence Expansion (Zero Zig-Zagging & Balanced Camps).**
   - Progress strictly along one axis (`Camp 1 -> Camp 2`, or `Overall -> Extreme High/Low -> Paired Control`). Never write `A -> B -> A`.
   - When contrasting two camps, keep coverage purposeful and balanced: either pick one representative system from Camp 1 to unpack in parallel with Camp 2, or explain both camps at matching conceptual depth so the reader never feels stuck inside a lopsided digression.
3. **Move 3 — Explicit Bridge from Observation to Mechanism.**
   - Signal clearly when shifting from *what the numbers show* to *why it happens*:
     - Verified trace/ablation mechanism: *"To understand why collected evidence still goes unused, we inspect..."* or *"Execution logs show that this reversal stems from..."*
     - Plausible explanation not directly isolated by intervention: *"We hypothesize that this gap reflects..."*
   - Never jump abruptly into a new cross-cutting statistic at the end of a mechanism paragraph if it breaks the topic sentence's promise.
4. **Move 4 — Short Active Appendix Pointer at the Very End.**
   - Close with a standalone active sentence: *"We report confidence intervals and additional breakdowns in Appendix A.2."* or *"We further elaborate stage-transition counts in Appendix B.1."*
   - **Avoid** trailing prepositional clauses (*"..., with full breakdowns and confidence intervals reported in Appendix A.2."*) and **avoid** repetitive passive laundry-list subjects (*"Full confidence intervals, broader single-run comparisons, and domain or scenario breakdowns appear in Appendix A.2."*).

---

## 2. Discussion & Analytical Paragraph Architecture (5-Step Dialectical Chain)

When writing a `Discussion` subsection or addressing a deeper "why / so what" question, avoid listing disconnected bullet-like observations. Instead, build tight sentence-to-sentence momentum using the **5-Step Dialectical Chain**:

1. **Step 1 — Surface the Reader's Natural Intuitive Hypothesis.**
   Proactively voice the most plausible simple belief a smart reader or reviewer holds before seeing your deeper synthesis (*"Because surface text optimization substantially boosts web search exposure (Cite), one might expect..."* or *"Providers with larger market shares contribute more pre-training data, so model preferences might intuitively be expected to mirror market share."*).
2. **Step 2 — Grant Fair Partial Confirmation.**
   Acknowledge objectively where that intuition partially holds in your own results (*"Surface phrasing indeed plays a partial role, as queries that explicitly name a method incur fewer misses than broad decision queries in Section 4.3."*). This builds immediate scholarly credibility.
3. **Step 3 — Break the Intuition with a Hard Empirical Counterexample.**
   Deliver a sharp finding from your study that the simple intuition cannot explain (*"However, author-side wording alone cannot account for most failures. For example, 54% of missed items in System D are already retrieved and scored before final synthesis, and semantics-preserving edits yield near-zero net gains in Section 4.5."*).
4. **Step 4 — Infer the Deeper Structural Root Cause.**
   Explain the underlying architectural or problem-level constraint revealed by that mismatch (*"Unlike web pages tuned for known target queries, scholarly or technical artifacts remain static across unknown future queries while facing rigid context and selection cutoffs."*).
5. **Step 5 — Escalate to Ecosystem / Design Stakes (Bridge to Next Paragraph).**
   Show why this structural root cause matters in practice and tee up the next subsection (*"As practitioners increasingly rely on automated pipelines, persistent misses across systems risk distorting credit and narrowing methodological choices..."*).

---

## 3. Sentence-Level Readability Rules

### A. Prerequisite Discipline (Zero Unintroduced Concepts)
- Check every noun phrase in sentence $k$: has the reader already met this concept in sentences $1 \dots k-1$?
  - If a component (e.g., `BM25`, `Contriever`, `RRF`, `LoRA rank-16`) was introduced in Section 3, remind or align consistently; if it was **never** introduced earlier and is only needed once in passing, use plain functional English (*"closest keyword-matched candidates"* instead of dropping `"BM25"` out of nowhere).
  - Re-expand core metric acronyms on major section entry when helpful (*"measure prevalence via the Failure Rate (FR)"*) so readers who jump directly to Results do not have to flip back.

### B. Translate Implementation Labels into Human Meaning
- Replace internal shorthand with self-explanatory prose:
  - Bad: *"Restricting comparisons to lossless variants with 3/3/3 scores..."*
  - Good: *"Even on the subset of variants receiving full scores on every quality dimension in Section 4.2..."*
  - Bad: *"95.2% of flips stem from localized top-10 cutoff crossings under single-target replacement."*
  - Good: *"95.2% of consistent changes occur when an edit moves a candidate passage into or out of the top-10 context window."*

### C. Breathable Sentence Length & Unambiguous Comparisons
- Aim for **15-25 words per sentence** on average; split any sentence over **35 words** that packs multiple clauses, participial tails, or nested parentheses.
- Every `compared with`, `versus`, or `exceeding` must make the two compared objects grammatically parallel and unmistakable. Never tack `compared with 25% from X and 20% prior to Y` onto an already crowded 40-word sentence.

### D. Plain English Over Literary Clichés (`文绉绉`), Metaphors, and Noun Piles
- Cut ornate or melodramatic wording:
  - `losses intensify` $\rightarrow$ `failure rates rise` / `with higher miss rates on...`
  - `is a promising avenue for future research` $\rightarrow$ `is an important direction for future work` / `remains open for future study`
  - `workflow traces` (when pipeline was used earlier) $\rightarrow$ `pipeline traces`
- Cut opaque metaphors that force decoding:
  - `partial complementarity alongside shared blind spots` $\rightarrow$ `an item missed by one system is sometimes recovered by another, yet many items fail across all systems`
- Unpack dense abstract noun piles into concrete clauses:
  - Bad: *"While differing temporal spans may influence aggregate cross-domain averages, our within-system ranking comparisons, paired cross-task contrasts, and perturbation experiments hold each item and its timestamp fixed."*
  - Good: *"Although different publication windows could affect raw cross-domain averages, our main comparisons examine rankings within each system or hold the target item fixed across tasks and edits."*

### E. Vary Adjacent Cadence (No Copy-Paste Parallelism)
- Never repeat the exact same sentence skeleton and verb phrase across adjacent sentences:
  - Bad: *"In System A, editing leaves retrieval (85.9% vs. 85.3%) and selection (75.2% vs. 75.8%) virtually unchanged. Similarly, in System B, editing leaves retrieval (62.0% vs. 61.7%) and selection (55.3% vs. 55.0%) virtually unchanged."*
  - Good: State System A cleanly, then vary the verb and focus for System B (*"System B shows the same stability at both its initial retrieval stage (62.0% vs. 61.7%) and top-10 selection stage (55.3% vs. 55.0%)."*).

### F. Give Interpretations (Not Raw Statistics) & Complete Recommendations
- **Statistics:** Never write *"Every simultaneous 95% confidence interval spans zero"* as the takeaway—readers without strong statistical instincts should not have to translate interval math. Write *"No intervention achieves a statistically significant gain in either system"* (and put the intervals in the table/Appendix).
- **Sanity Checks:** Always close a negative-control or ablation sentence with its explicit conclusion (*"..., confirming that the judge distinguishes relevant evidence rather than scoring broadly."*).
- **Actionable Advice:** Every `should` sentence must state **Who** acts, **What** they do, and **To what end** (*"Users searching for methodological guidance should supplement broad design questions with specific method queries to avoid missing relevant work."*).

---

## 4. Numbers and Text-Display Division of Labor

1. **Do Not Recite the Chart.** When a Figure or Table already displays all values, report only the overall anchor and the key contrast (e.g., highest vs. lowest, or the reversal). Delete redundant arithmetic differences that any reader can see directly from two adjacent bars.
2. **Keep Inline Confidence Intervals Out of Narrative Prose (Default).** Strings of `30.6% (95% CI [27.0%, 34.1%]), followed by 35.5% ([31.5%, 39.6%]) and 41.7% ([37.7%, 45.8%])` destroy reading rhythm. Unless a specific venue mandates inline CIs, report point estimates in body prose and consolidate all 95% CIs in the Appendix or master table.
3. **Integrate Figure/Table References into the Sentence.** Prefer *"As shown in Figure 2, ..."* or *"Table 3 summarizes..."* rather than dangling parentheticals `...(Figure 2).` at sentence ends (unless local venue style specifies otherwise).
4. **Every Qualitative Case Figure Must Add New Mechanistic Insight.** Never use a two-panel case figure merely to repeat *"Panel (a) goes down and Panel (b) goes up."* Use the concrete text/trace in the figure to show *why* (e.g., how removing or adding a term helps under one query phrasing while hurting under an unknown future query phrasing).
5. **Highlight Key Table Numbers & Explain in Captions.** Top-venue tables visually guide the eye (bolding best/overall rows, directional arrows, or shaded summary rows). Every visual highlight in a table **must** be explicitly explained in the table caption so the display is 100% self-contained.
