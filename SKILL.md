---
name: taojie-paper-writing
description: Draft, restructure, audit, and polish academic research papers across empirical studies, methods or systems papers, and benchmark papers. Use when writing or revising paper sections, paragraphs, abstracts, introductions, results, discussions, conclusions, limitations, captions, or appendices, or when auditing drafts from first-time reader and skeptical reviewer perspectives.
---

# Taojie Paper Writing

Write scholarly papers that a fresh domain reader can follow top-to-bottom on the first pass without guessing unintroduced concepts, sifting through lab-notebook clutter, or bridging missing causal steps, and that a skeptical top-venue reviewer cannot fault for arbitrary design choices or cross-section contradictions.

## Step 0: Scope, Permissions, and Project Profile

1. **Load local project rules first.** Before drafting, inspect the active repository's instructions (`AGENTS.md`, `RESEARCH_PRINCIPLES.md`, style guides, or a local `project-profile.md` created from [assets/project-profile-template.md](assets/project-profile-template.md)).
2. **Separate universal standards from project preferences.**
   - *Universal standards* (always enforced): prerequisite concept grounding, 3-tier information triage, single-axis paragraph flow, plain breathable sentences, restrained number selection, and cross-section defensive consistency.
   - *Project-configurable preferences* (follow local profile or ask once if consequential): venue formatting, locked research questions or canonical terms, punctuation restrictions, inline versus appendix confidence intervals, figure palettes, and edit/compile permissions.
3. **Default to plain-text previews before touching manuscript files.** During prose iteration, present clean readable text without raw LaTeX markup noise unless the author asks for LaTeX or direct file edits. Do not overwrite manuscript files, trigger PDF compilation, or push to external remotes without explicit authorization.

## The 3+1 Core Standard

Every passage must satisfy four conditions before the author sees it:

- **Readers never guess (Prerequisite Discipline).** Every technical term, system component, metric, acronym, or baseline appearing in sentence $k$ is already defined in sentences $1 \dots k-1$, or stated immediately in plain functional language. Never leak internal code names or shorthand labels into reader-facing prose.
- **Readers never sift (3-Tier Information Triage).** Main text carries only facts required to understand the question, judge comparison fairness, grasp the primary findings, and follow the mechanism. Reproducibility tables and full statistical bounds go to displays or the Appendix; chronological lab-notebook history (discarded pilot items, exploratory prompt tweaks, internal retry mechanics) is deleted from the paper completely.
- **Readers never bridge gaps alone (Straight-Line Logic).** Paragraphs open with a direct takeaway (never an Appendix pointer), advance along a single axis without `A -> B -> A` zig-zagging, mark the shift from observation to mechanism explicitly, and keep compared groups structurally balanced.
- **Reviewers find zero unforced landmines (Defensive Consistency).** Design choices and taxonomies cite literature or concrete workflow motivation rather than looking arbitrary. Claims match statistical evidence strength (`shows` vs. `suggests` vs. `we hypothesize`), and later sections never undermine earlier experimental protocols.

## The 6-Stage Gated Workflow

Execute stages in order for new sections or major rewrites; for focused paragraph edits, verify `G1`, `G3`, `G4`, and `G5`. If a gate fails, step back and fix it silently before presenting output.

| Stage | Core Action | Mandatory Exit Gate |
|---|---|---|
| **G1. Fact & Claim Grounding** | Assemble a verified data packet: exact denominators, comparison scopes, subtraction directions, statistical tests, and what the evidence *cannot* support. | Every planned claim maps to a verified source; observations, interpretations, and hypotheses are explicitly separated. |
| **G2. Exemplar Deconstruction** | For section-level writing, examine 1-2 published top-venue papers performing the same rhetorical job ([references/exemplar-deconstruction.md](references/exemplar-deconstruction.md)). | Paragraph count, opening move, number density, and transition structure are mapped without copying exemplar wording. |
| **G3. Skeleton & 3-Tier Triage** | Partition candidate details into **Main Text**, **Display/Appendix**, and **Delete** ([references/information-triage.md](references/information-triage.md)). When multiple drafts exist, merge complementary strengths here. | Removing any remaining main-text sentence would demonstrably harm comprehension, fairness, or credibility. |
| **G4. Plain-Text Drafting** | Draft following [references/section-playbooks.md](references/section-playbooks.md) and [references/paragraph-and-prose.md](references/paragraph-and-prose.md). | Short breathable sentences (~15-25 words on average), concrete subjects and verbs, varied cadence, and clear text-display division of labor. |
| **G5. Pre-Delivery Dual Audit** | Run the **Cold First-Time Reader** pass and **Skeptical Reviewer** pass ([checklists/pre-delivery-gate.md](checklists/pre-delivery-gate.md)), plus [scripts/check_draft.py](scripts/check_draft.py) when mechanical constraints apply. | All 13 pre-delivery checks pass; zero unintroduced terms, long-clause tangles, raw statistical jargon, or reviewer traps remain. |
| **G6. Author Polish & Full Sync** | Iterate with the author in plain text; once approved, convert to target markup and run [checklists/full-manuscript-sync.md](checklists/full-manuscript-sync.md) across Main Text, Captions, and Appendix. | Main-text promises, display highlights, captions, and Appendix details match 1-to-1 with zero stale leftovers. |

## Progressive Resource Router

Load only the reference or checklist required for the current task:

- **Deciding what belongs in Main Text vs. Appendix vs. Trash:** Read [references/information-triage.md](references/information-triage.md).
- **Structuring paragraphs, dialectical arguments, sentences, numbers, and figure/table callouts:** Read [references/paragraph-and-prose.md](references/paragraph-and-prose.md).
- **Drafting a specific paper section (Abstract through Appendix across Empirical, Method/System, or Benchmark papers):** Read [references/section-playbooks.md](references/section-playbooks.md).
- **Analyzing published top-venue reference papers for structure and pacing:** Read [references/exemplar-deconstruction.md](references/exemplar-deconstruction.md).
- **Inspecting concrete before/after fixes for common AI academic writing failures (or recording a newly discovered pattern):** Read [references/anti-patterns-casebook.md](references/anti-patterns-casebook.md).
- **Mandatory self-check before showing any draft to the author:** Run [checklists/pre-delivery-gate.md](checklists/pre-delivery-gate.md).
- **Whole-paper alignment before submission or final LaTeX commit:** Run [checklists/full-manuscript-sync.md](checklists/full-manuscript-sync.md).
- **Mechanical draft lint (word budgets, >35/45-word sentence alerts, inline CI clutter, cliché detection, project constraints):** Run `python3 scripts/check_draft.py <draft_file>` (resolve path relative to this skill directory).
