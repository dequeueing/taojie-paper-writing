# Section-by-Section Playbooks

Each section of a research paper answers a distinct reader question. Before drafting a section, verify its paper type (**Empirical Study**, **Method / System Paper**, or **Benchmark / Dataset Paper**) and execute the matching playbook.

---

## 1. Abstract (6-7 Sentences, ~150-200 Words)

**Reader Question:** *What problem did you study or solve, how did you do it, what did you find, and why should I care—without reading the paper first?*

- **Sentence 1 (Context & Shift):** Establish the practical domain or workflow shift in one concrete sentence.
- **Sentence 2 (Gap / Core Risk):** Name the specific unresolved failure, bottleneck, or blind spot.
- **Sentence 3 (Our Framework / Approach & Scale):** State what you build, propose, or evaluate (naming key dimensions/scale cleanly without internal code labels).
- **Sentence 4 (Primary Quantitative Finding):** Report the headline result with 1-2 memorable anchor numbers.
- **Sentence 5 (Mechanism / Diagnostic Finding):** State *where* or *why* the phenomenon/gain happens across pipeline stages or components.
- **Sentence 6 (Intervention / Ablation / Generalization Finding):** State the key perturbation, ablation, or transfer result in plain everyday words (never compress two unfamiliar mechanisms into one dense clause).
- **Sentence 7 (Take-Home Implication):** Close with what system builders, practitioners, or researchers must do differently.

*Common Pitfalls:* Introducing acronyms never used again; using stiff protocol labels (*"controlled document-replacement experiments"*); squeezing overly abstract causal mechanics into Sentence 6.

---

## 2. Introduction (4-5 Paragraphs)

**Reader Question:** *Why is this problem urgent, why don't existing papers or naive intuitions already settle it, how is your approach grounded, and what concrete contributions do you deliver?*

- **P1 — Concrete High-Stakes Scenario + Motivating Figure:** Open with how practitioners/researchers actually use the technology today, immediately pivot to the concrete risk or failure illustrated by `Figure 1`, and walk through `Figure 1` plainly so the stakes are visceral.
- **P2 — Why Existing Literature / Naive Intuition Falls Short:** Contrast prior evaluation lenses or methods with the gap you address. Be precise and fair—show why existing query-centric/aggregate metrics or prior systems leave your core question unanswered.
- **P3 — Our Approach / Study Design (Choose Positioning Terms Carefully):**
  - Introduce your framework, method, or evaluation pipeline, motivating its core components so nothing looks arbitrary.
  - *Framing precision:* For empirical studies, prefer `evaluation dataset` over `benchmark` unless the paper's primary contribution is releasing a standardized public leaderboard infrastructure (calling an empirical study dataset a `benchmark` invites reviewers to judge it by benchmark-engineering criteria).
- **P4 — Headline Findings (Synced 1-to-1 with Section 4):** Summarize the verified answers to each RQ or experimental block using exact, locked numbers and crisp mechanistic takeaways.
- **P5 — Bullet Contributions (3-4 Bullets):** Map cleanly to Problem/Concept, Framework/Method + Dataset, Empirical/Mechanistic Insights (or SOTA Gains), and Artifact Release / Practical Guidance.

---

## 3. Background & Related Work

**Reader Question:** *How does your work sit relative to prior threads, and do I now possess every technical concept needed to read Sections 3 and 4 smoothly?*

- Group related work into 2-3 thematic lenses organized around *how they relate to your core thesis*, ending each block with a clear contrast sentence rather than a laundry list of `Author (Year) did X`.
- **Prerequisite Seeding Check:** Scan Sections 3 and 4 for every baseline architecture, retriever, reranker, metric, or domain concept you plan to mention later. Ensure every recurring technical concept is cleanly introduced in Section 2 or Section 3 so Section 4 never surprises the reader.

---

## 4. Method / Framework / Study Design

**Reader Question:** *Why did you design each component or taxonomy this way, and how does one concrete example flow from input to output?*

- **Motivate Before Listing:** Before presenting 5 scenarios, 5 mutation operators, or 3 architectural modules, state *where they come from* (published literature taxonomies, empirical workflow stages, failure modes) so reviewers never suspect arbitrary selection (`拍脑袋`).
- **Walk One End-to-End Case:** Anchor formal notation or pipeline stages to a concrete running example (or `Figure 2` overview diagram).
- **Keep Validation Out of Design:** Define how components work here; reserve audit pass rates and quality metrics for your Reliability/Validation subsection unless a threshold is part of data construction itself (and if a filter threshold was applied during construction, state clearly what `"accepted"` means!).

---

## 5. Experimental Setup

**Reader Question:** *Are the evaluated systems, baselines, datasets, and metrics fair, representative, and clearly bounded?*

- Cover **Datasets/Tasks**, **Evaluated Systems/Baselines**, **Implementation/Backbone Controls** (e.g., holding the reader LLM fixed across open pipelines while stating clearly when a closed commercial system is evaluated end-to-end), and **Metrics**.
- **Pre-empt Scope Questions Here:** If a downstream experiment (e.g., RQ4 controlled corpus edits or white-box gradient probing) applies only to a subset of systems (such as local-index or open-weight systems), state that architectural boundary explicitly in Setup so later subsections need only a one-clause reminder.

---

## 6. Results / Research Questions (`Section 4`)

**Reader Question:** *What are the clear, trustworthy answers to each research question, and how does each subsection naturally motivate the next?*

- **Lean Opening (1-3 Sentences, Zero Results):** State what this subsection evaluates, on what scope, using which metric, and end with a clean standalone sentence pointing to Appendix tables if needed. Never dump scheduling trivia or premature numbers in the opening.
- **Symmetrical `\paragraph{Analysis of ...}` Blocks:** Slice each RQ along clean orthogonal dimensions (e.g., `Analysis of Systems.`, `Analysis of Domains.`, `Analysis of Scenarios.`, or `Analysis of Main Comparison.`, `Analysis of Ablations.`, `Analysis of Efficiency.`). Keep heading style uniform across sibling subsections.
- **4-Part Linear Arc Inside Every Block:** Topic takeaway $\rightarrow$ Representative anchor numbers $\rightarrow$ Plain-English mechanism/trace explanation $\rightarrow$ Short active Appendix pointer.
- **`Finding` Callout Boxes (When Used by Venue Style):** Keep to 2 crisp sentences: Sentence 1 locks the core empirical pattern (with at most 1-2 anchor numbers); Sentence 2 states the concrete implication for users, system builders, or evaluation—and optionally bridges directly to the next RQ.

---

## 7. Discussion (`Section 5`)

**Reader Question:** *Stepping back from individual tables, what deeper misconceptions do your results overturn, and what concrete design or workflow changes follow?*

- **Never Rehash Section 4.** A Discussion that merely repeats RQ1-RQ4 numbers wastes half a page.
- **Recommended 3-Block Structure (~0.6-0.8 Page):**
  1. *Root Causes & Ecosystem/Practical Risks:* Use the **5-Step Dialectical Chain** ([references/paragraph-and-prose.md](paragraph-and-prose.md)) to test and overturn a naive intuition, expose the structural root cause, and explain macro stakes.
  2. *System / Method Design Implications:* Map concrete technical remedies directly onto the bottleneck stages uncovered in your results (e.g., `During retrieval...`, `During selection...`, `During synthesis...`).
  3. *Guidance for Practitioners & Future Evaluation:* Give specific, actionable operational habits and benchmark design lessons—**double-checking that no methodological recommendation accidentally criticizes your own earlier sections**.

---

## 8. Conclusion (`Section 6`)

**Reader Question:** *In 30 seconds, what are the four or five things I should remember when closing this PDF?*

- **Single Paragraph, 4-5 Sentences (~100-120 Words), Minimal or Zero Numbers:**
  1. *Identity:* What study, method, or system this paper presented.
  2. *Headline Phenomenon / Performance:* Core empirical or performance takeaway in plain qualitative language (at most one anchor figure like *"nearly half of responses"* if helpful).
  3. *Mechanism:* Where/why the effect arises across pipeline stages or components.
  4. *Intervention / Key Insight:* Why naive alternatives or surface fixes fail (or why the core mechanism succeeds).
  5. *Call to Action:* Constructive closing encouragement for builders, researchers, and benchmark designers.

---

## 9. Limitations & Ethical Considerations

**Reader Question:** *Is the author honest and self-aware about scope boundaries without sabotaging their own paper, and were data/human/deployment ethics handled responsibly?*

- **Limitations (2-3 Short Paragraphs with Clear Bold Lead-Ins):**
  - Cover genuine scope boundaries (e.g., *Corpus and Temporal Scope*, *Evaluated Systems and Live Drift*, *Single-Turn or Single-Edit Scope*).
  - Inside each block, follow a strict 3-beat rhythm in plain English:
    1. **Honest Boundary:** State clearly what was outside scope.
    2. **Why Core Findings Still Hold:** Explain plainly why within-system rankings, paired comparisons, or controlled ablations remain valid despite that boundary.
    3. **Concrete Future Direction:** Name the natural next step without clichés like *"is a promising avenue for future research"*.
- **Ethical Considerations (1 Direct Paragraph):**
  - Address corpus licensing/provenance, human annotation protocols (or clarify author-only blind audits with no external crowdworkers/PII), isolation of synthetic perturbations from public indexes/services, and constructive diagnostic intent.

---

## 10. Appendix

**Reader Question:** *Can I verify every deferred rubric, confidence interval, stage breakdown, and concrete example promised in the main text?*

- **1-to-1 Promise Fulfillment:** Every `"We report further details in Appendix A.X"` in the main text must resolve to an actual table, rubric, or breakdown in `A.X`.
- **Show Concrete Examples:** When main text summarizes human/LLM audits or failure modes, include clean tables of real **Pass vs. Borderline/Fail examples** in the Appendix so reviewers can inspect actual artifacts.
- **Same Hygiene Standards:** Remove deleted pilot-item stories and self-undermining exploratory micro-tests from the Appendix just as rigorously as from the main text.
