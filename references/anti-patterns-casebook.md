# Anti-Patterns Casebook (Before & After)

This casebook catalogs 12 recurring AI academic writing pathologies that pass basic grammar checks yet make human readers stumble or trigger reviewer objections. Consult it during **Stage G5 (Pre-Delivery Dual Audit)**, and append newly discovered cross-project patterns using the template at the bottom.

---

### Case 1: Dropping an Unintroduced Technical Concept Mid-Results
- **Flawed Draft:** *"Pass rates drop to 0.0% for random non-target documents and 4.0% for top BM25 non-targets."* (when `BM25` was never mentioned anywhere earlier in the paper).
- **Why Readers Stumble:** A cold reader stops and wonders: *"Wait—did their system use BM25? Did I miss a section?"*
- **Rule:** Never introduce a named algorithm or component for a one-off mention in Results if plain functional English conveys the exact meaning.
- **Clean Revision:** *"Pass rates drop to 0.0% for random non-target documents and 4.0% for the closest keyword-matched non-target documents, confirming that the judge distinguishes genuine relevance rather than scoring broadly."*

---

### Case 2: Leaking Lab-Notebook History & Scheduling Trivia into Main Text
- **Flawed Draft:** *"After excluding three warmup pilot items from each pool, we evaluate 90 stratified queries in Pipeline A across four interleaved rounds covering the original input and five perturbations, while on 60 of these queries we also evaluate Pipeline B across two generation rounds holding top-10 passages fixed."*
- **Why Readers Stumble:** Even the paper's own co-authors struggle to parse why 3 items were excluded, why 90 became 60, and what interleaved rounds mean before seeing a single result.
- **Rule:** Delete pilot-item history completely (Tier 3). Move multi-round sampling matrices to the Appendix (Tier 2). State only the conceptual comparison protocol in Main Text (Tier 1).
- **Clean Revision:** *"For each sampled query, we replace the original document with one perturbed version at a time under identical corpus settings across multiple evaluation runs. Comparing each perturbed version against the unmodified document in the same run measures average performance shifts and where changes occur. We report sampling details in Appendix A.4."*

---

### Case 3: Raw Implementation Labels & Opaque Shorthand (`3/3/3`, `cutoff crossings`)
- **Flawed Draft:** *"Restricting comparisons to lossless perturbations with 3/3/3 scores leaves net delta unchanged, while 95.2% of flips stem from localized top-10 cutoff crossings."*
- **Why Readers Stumble:** `3/3/3 scores` and `localized top-10 cutoff crossings` are internal developer shorthand, not prose.
- **Rule:** Translate code-level buckets and geometric metaphors into explicit human actions and plain objects.
- **Clean Revision:** *"This pattern also holds on the subset of high-confidence perturbations that received full scores on every quality dimension in Section 4.2. Inspecting consistent changes shows that 95.2% occur when an edit moves a candidate passage into or out of the top-10 context window."*

---

### Case 4: Overloaded 50-Word Sentence with Ambiguous `compared with`
- **Flawed Draft:** *"Iterative search discovers 92.2% of target items and records scored evidence summaries in 86.0% of sessions, yet 54.1% of all end-to-end misses occur after relevant evidence is already collected, compared with 25.5% from missed retrieval and 20.4% prior to evidence recording."*
- **Why Readers Stumble:** Two different denominators (`all sessions` vs. `missed sessions`) collide in one 44-word sentence, leaving `compared with` grammatically ambiguous.
- **Rule:** Split distinct denominators into separate short sentences (~15-25 words) and state each partition explicitly.
- **Clean Revision:** *"Iterative search finds 92.2% of target items and records scored evidence summaries in 86.0% of all runs. Despite this high upstream coverage, 54.1% of end-to-end misses happen after target evidence is already recorded. By comparison, only 25.5% of misses stem from failed retrieval and 20.4% occur before evidence recording."*

---

### Case 5: Reporting Statistical Mechanics Instead of Plain Interpretation
- **Flawed Draft:** *"Across all five perturbation types, every simultaneous 95% cluster-bootstrap confidence interval spans zero."*
- **Why Readers Stumble:** Readers with weaker statistical backgrounds have to pause and translate *"confidence interval spans zero"* into domain meaning.
- **Rule:** State the substantive scientific interpretation directly in main prose and let the Appendix/table hold interval bounds.
- **Clean Revision:** *"None of the five evaluated perturbations achieves a statistically significant gain in either system."*

---

### Case 6: Inline Confidence-Interval Clutter Drowning Out the Trend
- **Flawed Draft:** *"Across systems, System A achieves the lowest error rate at 30.6% (95% CI [27.0%, 34.1%]), followed by System B at 35.5% ([31.5%, 39.6%]) and System C at 41.7% ([37.7%, 45.8%]), whereas System D reaches 85.1% ([82.2%, 87.9%])."*
- **Why Readers Stumble:** Sixteen bracketed numbers in one sentence bury the 30.6% $\rightarrow$ 85.1% threefold contrast.
- **Rule:** Keep narrative prose clean with point estimates; report full 95% CIs systematically in Appendix or master tables (unless inline CIs are explicitly required by the venue).
- **Clean Revision:** *"In particular, System A achieves the lowest error rate at 30.6%, followed by System B at 35.5% and System C at 41.7%, whereas System D reaches 85.1%."*

---

### Case 7: Mid-Paragraph Zig-Zagging (`A -> B -> A`) and Unexplained Jargon (`selection`)
- **Flawed Draft:** *"Comparing the same items under Task 3 and Task 5 confirms this gap is not driven by item selection. On paired items, Task 3 error exceeds Task 5 by 12% to 15%. Across all five tasks, 64% of items flip outcomes across tasks. We hypothesize that Task 5 specifies mechanisms directly whereas Task 3 asks indirect trade-off questions."*
- **Why Readers Stumble:** `"item selection"` sounds like a pipeline stage rather than confounded sampling; the paragraph talks about `Task 3 vs. Task 5`, jumps out to `all five tasks`, then jumps back to `Task 3 vs. Task 5`.
- **Rule:** Group broad phenomena before narrow paired zoom-ins (`Overall tasks -> Flip across all 5 tasks -> Paired Task 3 vs. Task 5 magnitude -> Hypothesis for Task 3 vs. Task 5`), with zero back-tracking.
- **Clean Revision:** *"Notably, the exact same target item often flips outcomes across tasks. Among items evaluated across all five tasks, 59% to 68% succeed in some tasks yet fail in others. Comparing the same items directly between Task 3 and Task 5, Task 3 incurs a statistically significant 12% to 15% higher failure rate in every system. We hypothesize that this gap reflects how directly a query names an item's core method..."*

---

### Case 8: Robotic Copy-Paste Parallelism Across Adjacent Sentences
- **Flawed Draft:** *"In Pipeline A, editing leaves initial retrieval (85.9% vs. 85.3%) and evidence selection (75.2% vs. 75.8%) virtually unchanged. Similarly, in Pipeline B, editing leaves initial retrieval (62.0% vs. 61.7%) and top-10 selection (55.3% vs. 55.0%) virtually unchanged."*
- **Why Readers Stumble:** Repeating the identical sentence frame and `virtually unchanged` back-to-back feels mechanical and disengaging.
- **Rule:** Vary verb choice and clause rhythm when presenting parallel evidence for a second system.
- **Clean Revision:** *"In Pipeline A, editing barely alters overall retrieval (85.9% vs. 85.3%) or evidence collection (75.2% vs. 75.8%), as single-run gains and losses offset each other. Pipeline B exhibits matching stability across both candidate retrieval (62.0% vs. 61.7%) and top-10 reranking (55.3% vs. 55.0%)."*

---

### Case 9: Case Study Prose That Repeats "One Goes Up, One Goes Down" Without New Insight
- **Flawed Draft:** *"Because edits are made without knowing future queries, rankings shift in either direction. As shown in Figure 5(a), Perturbation X drops an item from rank 2 to 20, losing visibility. Conversely, in Figure 5(b), Perturbation Y lifts another item from rank 12 to 9, gaining visibility."*
- **Why Readers Stumble:** The examples only show that one edit hurt and another helped—they never show **what unknown future queries actually did**, leaving the preceding claim unsupported!
- **Rule:** Every case study must demonstrate the specific causal mechanism claimed in its setup sentence.
- **Clean Revision:** *"This two-way cancellation arises because static documents must serve diverse, unknown future queries. In Figure 5(a), expanding an abstract adds background terms that dilute lexical match for a specific method query, dropping the item from rank 2 to 20. Conversely, in Figure 5(b), shortening a title removes secondary qualifiers and sharpens focus on the core problem phrase queried by the user, lifting the item from rank 12 into the top-10 window at rank 9."*

---

### Case 10: Literary Clichés (`文绉绉`), Opaque Metaphors, and Abstract Noun Piles
- **Flawed Draft:** *"Workflow traces reveal that losses intensify on complex tasks, exposing persistent blind spots. Exploring multi-turn interaction is a promising avenue for future research."*
- **Why Readers Stumble:** Ornate verbs (`intensify`), vague metaphors (`blind spots`), inconsistent terminology (`workflow` vs. `pipeline`), and boilerplate filler (`promising avenue for future research`) weaken scientific precision.
- **Rule:** Use canonical terms consistently and prefer plain, direct verbs.
- **Clean Revision:** *"Pipeline traces show that failure stages differ across systems, with higher miss rates on decision-support tasks. Extending this evaluation to multi-turn interactions remains an important direction for future work."*

---

### Case 11: Trailing `with ... reported in Appendix` & Passive Appendix Subjects
- **Flawed Draft:** *"We evaluate four systems across three domains to measure failure rates, with supplementary breakdowns and confidence intervals reported in Appendix A.2."* / *"Full confidence intervals, broader single-run comparisons, and domain breakdowns appear in Appendix A.4."*
- **Why Readers Stumble:** Tacking Appendix logistics onto a substantive sentence dilutes focus, and repeatedly making Appendix tables the grammatical subject causes reader fatigue.
- **Rule:** End the paragraph with a short, standalone, active-voice sentence (`We report ... in Appendix X.` / `We further report ... in Appendix X.`).
- **Clean Revision:** *"We evaluate four systems across three domains to measure failure rates. We further report confidence intervals and domain breakdowns in Appendix A.2."*

---

### Case 12: Unforced Reviewer Landmines & Cross-Section Self-Sabotage
- **Flawed Draft (in Discussion or RQ4):** *"Evaluating systems without repeated unmodified baseline reruns can mistake 20% single-run stochastic noise for genuine differences."* (written in a paper whose own RQ2 and RQ3 rely on single-run measurements!).
- **Why Reviewers Pounce:** You just handed Reviewer #2 a weapon to invalidate your own earlier sections—even though aggregate RQ2 rates over $N=1,270$ queries average out zero-mean variance while per-item RQ4 pairing needed multi-run controls.
- **Rule:** Audit every methodological critique or limitation across the *entire* manuscript. Never phrase a late-section insight in a way that falsely impugns earlier sections, and delete unprompted spotlights on minor sub-component noise that do not affect main conclusions.

---

## Template for Appending New Patterns

When an author review uncovers a new generalizable writing flaw, record a genericized entry using this format:

```markdown
### Case N: <Short Diagnostic Title>
- **Flawed Draft:** *"<Genericized example sentence>"*
- **Why Readers/Reviewers Stumble:** <1-sentence cognitive or reviewer failure mode>
- **Rule:** <1-sentence actionable rule>
- **Clean Revision:** *"<Genericized improved sentence>"*
```
