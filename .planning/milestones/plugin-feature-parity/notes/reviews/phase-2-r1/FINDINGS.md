# Findings ledger: phase-2-r1

Reviewed f546b6b4. The independent reviewer verified the original migration and requested changes. Repairs have no additional review opinion.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | An archived GSD history blocks an otherwise identifiable roadmap | yes | blocking | fixed | 0b7cdd89 | paired_gsd_archive. In a disposable project the installed resolver rejected a roadmap with STATE.md, archive/gsd and milestones/v1-ROADMAP.md as ambiguous. Distinct live histories must still stop. |
| F2 | A disabled legacy provider key blocks its enabled successor | yes | blocking | fixed | 0b7cdd89 | paired_legacy_spelling. The installed provider_settings raised InvalidInput with dvt-phase disabled and dvtp enabled. Keep independent providers distinct. |
| F3 | Direct canonical execution lacks a saved-workflow guard | yes | blocking | fixed | 0b7cdd89 | paired_workflow_guard and paired_milestone_links. Neither canonical body called resolve. The milestone coordinators referred to the compatibility alias. Preserve the original migration commit and add the check to both installed protocols. |
| F4 | Milestone override checks lose a custom planning path | yes | blocking | fixed | 0b7cdd89 | paired_custom_override. With history/milestones and planning_dir set to history, installed check.locations returned an empty settings dictionary for PHASE. |
| F5 | The resolver recognizes headings the phase tool ignores | yes | hardening | fixed | 0b7cdd89 | paired_roadmap_grammar. A ROADMAP.md containing “## Phase 2 - cleanup notes” caused an ambiguity refusal beside a milestone history. PHASE_HEADING at phase_tool.py line 243 requires a colon. |
| F6 | The renderer reads argument-hint from the whole file | yes | hardening | fixed | 0b7cdd89 | paired_hint_from_header_only. The unbounded expression in build_plugin includes body examples as well as the header. |
| F7 | The pre-review appendix postdates the ruling | yes | completeness | fixed | 31e50804 | phase-2-ruling.md. The last pre-review hash began 9798db8c. The reviewed spec began d1a0e92f. The later delegated amendment binds the appendix and the scope of repairs separately. |
