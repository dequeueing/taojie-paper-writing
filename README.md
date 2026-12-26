# `taojie-paper-writing`

A cross-project academic paper writing and auditing skill for **Antigravity** and **Codex CLI**, built for empirical studies, methods/systems papers, and benchmark papers across CS, AI/ML, NLP, and Software Engineering.

## Core Design Principles (`3 + 1 Standard`)

1. **Readers Never Guess (Prerequisite Discipline):** Every concept, system component, metric, or acronym used in sentence $k$ must already be grounded in sentences $1 \dots k-1$ or stated in plain functional English. No raw implementation shorthand (`cutoff crossings`, `3/3/3 scores`, unintroduced `BM25`) in reader-facing prose.
2. **Readers Never Sift (3-Tier Information Triage):** Strictly separate **Main Text** (comprehension, comparison fairness, core findings, causal mechanisms), **Displays & Appendix** (reproducibility details, master 95% CI tables, concrete Pass/Fail examples), and **Delete Completely** (chronological lab-notebook history such as discarded pilot items or debugging rounds).
3. **Readers Never Bridge Gaps Alone (Straight-Line Logic & Breathable Prose):** Open paragraphs with direct takeaways (never Appendix pointers), advance along one logical axis without `A -> B -> A` zig-zagging, use the **5-Step Dialectical Chain** for analytical Discussion sections, keep sentences concise (~15-25 words), interpret statistics plainly, and end paragraphs with short active Appendix pointers.
4. **Reviewers Find Zero Unforced Landmines (Defensive Consistency):** Ground every taxonomy and design choice in literature or workflows, calibrate claim verbs to evidence strength, match genre labels (`evaluation dataset` vs. `benchmark`), and prevent late-section critiques from undermining earlier experimental sections.

## Repository Layout

```text
taojie-paper-writing/
├── SKILL.md                          # Main workflow & 6-stage gated orchestrator
├── agents/
│   └── openai.yaml                   # Codex CLI skill display metadata
├── references/
│   ├── information-triage.md         # 3-Tier triage (Main Text vs. Appendix vs. Delete)
│   ├── paragraph-and-prose.md        # 4-part results arc, 5-step Discussion chain, sentence & number rules
│   ├── section-playbooks.md          # Playbooks from Abstract to Appendix across paper genres
│   ├── exemplar-deconstruction.md    # Extracting rhetorical skeletons from top-venue reference papers
│   └── anti-patterns-casebook.md     # 12 concrete Before/After fixes + extensible lesson template
├── checklists/
│   ├── pre-delivery-gate.md          # Mandatory Cold Reader + Skeptical Reviewer dual audit before delivery
│   └── full-manuscript-sync.md       # Whole-paper promise, display, caption, and Appendix alignment check
├── assets/
│   └── project-profile-template.md   # Per-project configurable writing profile template
└── scripts/
    ├── check_draft.py                # Zero-dependency draft linter (long sentences, clichés, inline CIs, project rules)
    └── sync_install.sh               # 1-command installer/updater for Antigravity & Codex global skills
```

## Installation & Multi-Machine Setup

Clone directly into either global skill location (or clone anywhere and run `scripts/sync_install.sh` to install into both **Antigravity** and **Codex CLI**):

```bash
git clone https://github.com/dequeueing/taojie-paper-writing.git ~/.gemini/config/skills/taojie-paper-writing
bash ~/.gemini/config/skills/taojie-paper-writing/scripts/sync_install.sh
```

To pull updates on any machine and sync both agents:

```bash
cd ~/.gemini/config/skills/taojie-paper-writing && git pull && bash scripts/sync_install.sh
```
