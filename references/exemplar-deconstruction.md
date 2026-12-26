# Top-Venue Exemplar Deconstruction

When starting a new section or rescuing a section that feels flat, study **1-2 published papers from the target top venue** (e.g., ACL, EMNLP, NeurIPS, ICLR, ICML, KDD, ICSE, CHI) that perform the **exact same rhetorical job**.

> **Golden Rule:** Borrow the *rhetorical skeleton, pacing, and move sequence*—never copy phrases, sentence templates, or statistical claims that do not match your data.

---

## Step 1: Match by Rhetorical Task, Not Just Topic

Pick exemplars based on what the section needs to *accomplish* for the reader:

| Target Section's Rhetorical Job | What Kind of Exemplar Section to Inspect |
|---|---|
| **Validating an automated judge or synthetic pipeline** | Papers with a compact 2-block validation section (bias-controlled setup + strict pass criterion + negative control + human agreement). |
| **Showing widespread prevalence across systems, domains, and tasks** | Empirical study `Prevalence` sections using a 1-2 sentence lean opening + orthogonal `\paragraph{Analysis of ...}` slices + `Finding` boxes. |
| **Diagnosing where failures occur inside a multi-stage pipeline** | Diagnostic RAG/system papers separating upstream availability ceilings from downstream utilization losses and conditional slices. |
| **Reporting null, weak, or bidirectional effects of interventions** | Optimization/perturbation papers that honestly report near-zero or negative surface-edit effects and unpack offsetting stage dynamics. |
| **Writing a high-impact Discussion without repeating Results** | Empirical papers opening Discussion with a 5-step dialectical refutation of a naive hypothesis followed by stage-mapped mitigations. |
| **Writing tight Conclusions and Limitations** | Recent long papers at the exact target venue using ~100-word single-paragraph Conclusions and non-defensive 3-point Limitations. |

---

## Step 2: Extract a 6-Point Move Map

Read the exemplar section and jot down a concise private Move Map before drafting your own prose:

1. **Opening Budget:** How many sentences appear before the first subheading? Does it withhold results and strictly define scope + metrics?
2. **Decomposition Axis:** How are `\paragraph` headings named and ordered? Are they symmetrical (`Analysis of X.`, `Analysis of Y.`, `Analysis of Z.`)?
3. **Internal Rhythm per Block:**
   - Sentence 1: Global verdict + display pointer?
   - Sentences 2-3: Extreme high/low anchors or group contrast?
   - Sentences 4-5: Immediate behavioral/mechanistic explanation (*why* the best/worst behaves that way)?
   - Final Sentence: Appendix pointer or Finding callout?
4. **Number Discipline:** How many numbers appear per paragraph? Where do ranges (`14.8% to 18.6%`) replace exhaustive lists? Where do confidence intervals live?
5. **Display Integration:** What work does the main Table or Figure carry so the prose does not have to repeat it? What is bolded or annotated?
6. **Cross-Section Handoff:** How does the final sentence or Finding box turn this section's answer into the motivation for the very next section?

---

## Step 3: Adapt to Your Verified Data Packet

Map your own verified findings onto the Move Map while checking for mismatches:

- If the exemplar compares homogeneous black-box LLMs on one shared prompt set, whereas your study compares heterogeneous multi-stage pipelines with different observable intermediate states, **explicitly add a comparability boundary** rather than forcing an invalid pooled average.
- If an exemplar uses a catchy domain metaphor that obscures precision in your setting, keep the logical move (e.g., *Intuitive Hypothesis $\rightarrow$ Partial Confirmation $\rightarrow$ Hard Counterexample $\rightarrow$ Root Cause $\rightarrow$ Risk*) and use your project's exact canonical terminology.
