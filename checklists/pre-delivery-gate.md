# Mandatory Pre-Delivery Dual Audit Gate (`Stage G5`)

**STOP before presenting any drafted or revised section/paragraph to the author.**
Switch out of the **Writer** mindset (which knows all hidden lab history) and run two independent passes on the exact text you are about to show. If **any** item fails, revise silently first.

---

## Pass A: Cold First-Time Reader Simulation ("No Guessing, No Sifting, No Bridging")

Read the draft assuming you know **only** what has been explicitly written in the manuscript prior to this passage:

- [ ] **A1. Zero Unintroduced Concepts:** Every technical term, baseline component, metric, acronym, or subset qualifier in sentence $k$ was defined in sentences $1 \dots k-1$ or is self-explanatory in plain English.
- [ ] **A2. Zero Lab-Notebook Leakage:** No discarded pilot counts, warmup runs, internal file/batch logistics, or confusing round-scheduling matrices remain in the main text.
- [ ] **A3. Direct Opening & Clean Closing:** No paragraph opens with an Appendix reference or undefined compound label; Appendix pointers stand alone as short active sentences (`We report ... in Appendix X.`) at paragraph ends.
- [ ] **A4. Single-Axis Flow & Balanced Contrast:** No paragraph zig-zags (`A -> B -> A`). When comparing two groups or systems, neither group feels abruptly abandoned or disproportionately padded without clear framing.
- [ ] **A5. Explicit Observation-to-Mechanism Bridge:** Shifts from reporting numbers to explaining causes (`To understand why...`, `Logs suggest...`, `We hypothesize that...`) are explicitly signposted, and qualitative examples genuinely prove the stated mechanism rather than merely repeating *"one goes up, one goes down"*.
- [ ] **A6. Breathable Sentences & Varied Cadence:** Every sentence is easy to parse in one breath (no tangled 40+ word multi-clause chains or ambiguous `compared with` attachments), free of literary clichés (`文绉绉`) or opaque metaphors, and adjacent sentences do not copy-paste identical frames.
- [ ] **A7. Restrained Numbers & Interpreted Statistics:** Prose reports anchor numbers rather than reciting every chart cell, avoids inline CI bracket clutter (unless required by project profile), translates statistical tests into plain scientific meaning, and gives complete `Who + Action + Purpose` recommendations.

---

## Pass B: Skeptical Top-Venue Reviewer Simulation ("Zero Unforced Landmines")

Read the draft wearing the hat of a critical, time-pressed area chair or reviewer who knows the entire manuscript:

- [ ] **B1. Grounded Design Choices:** Every taxonomy, operator set, dataset scope, or evaluation restriction is anchored in literature, real workflows, or architectural constraints—nothing looks arbitrary (`拍脑袋`).
- [ ] **B2. Calibrated Claim Strength:** Causal verbs (`causes`, `proves`, `eliminates`) are used only where controlled interventions justify them; observational associations use calibrated verbs (`is associated with`, `suggests`, `we hypothesize`). Null results (`no statistically significant gain`) are never overstated as proof of exact zero effect everywhere, and claims are scoped to the evaluated settings/operators.
- [ ] **B3. Positioning Precision:** Framing nouns (`evaluation dataset` vs. `benchmark`, `framework` vs. `system`) match what the paper actually delivers so reviewers do not judge the paper against the wrong genre rubric.
- [ ] **B4. Zero Cross-Section Self-Sabotage:** Nothing in this passage contradicts or undermines the experimental assumptions of earlier or later sections (e.g., praising multi-run controls in a way that invalidates single-run aggregate sections).
- [ ] **B5. No Self-Inflicted Spotlights on Irrelevant Noise:** Exploratory dead ends or minor sub-metric variance that has zero impact on downstream conclusions have been pruned rather than defensively over-explained in the main text.
- [ ] **B6. Text-Display Self-Containment:** Every referenced Figure or Table adds distinct value, key table cells are visually highlighted with clear caption explanations, and denominators/units are unambiguous.
