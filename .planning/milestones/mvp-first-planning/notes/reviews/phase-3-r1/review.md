### Findings

- **F1** (`skills/milestone/process-phase/scripts/review_tool.py:2674-2682`, reused at `skills/phase/process-phase/scripts/phase_verification.py:147`): `declarations()` uses a regex `(?:[*_\x60\]]+|[.):|\-–—]|\s+\||$)` that drops legal Markdown headings/bullets with spaced dashes and double-counts later references.
  - Counterexample: `### F1 — Missing check\nVERDICT: APPROVE\n` returns `[]` instead of `["F1"]`, allowing `No findings.` in `FINDINGS.md` to silently drop `F1` (or rejecting a `CHANGES_REQUESTED` review as empty). Conversely, `- **F1.** Issue\n` plus a summary row `| F1 | blocking |` or wrapped `` `F1` also fails `` returns `["F1", "F1"]` instead of `["F1"]`, failing `plan_rows()`.

- **F2** (`skills/milestone/process-phase/scripts/review_tool.py:2763-2777`): `plan_obligations()` parses roadmap YAML frontmatter with regexes (`^requirements:([^\n]*(?:\n[ \t]*- [^\n]*)*)` and `REQ-[A-Z]+-\d+`) rather than a YAML parser.
  - Counterexample: Legal frontmatter with a comment/blank line (`requirements:\n  # core\n  - REQ-CORE-001`), multiline flow list (`requirements: [\n  REQ-CORE-001\n]`), or digit/short ID (`requirements: [REQ-V2-01, REQ-1]`, matching `REQ-1` in `skills/milestone/start-milestone/SKILL.md:172`) returns `set()` instead of those IDs, refusing valid `Action=add` rows.

- **F3** (`skills/phase/process-phase/scripts/phase_tool.py:4319-4327`): At the roadmap approval boundary, `roadmap_plan_review()` reads `evidence.parent / "plan-ruling.md"` directly from the working tree without checking Git commit/index state, unlike `Milestone.plan_review()` (`skills/phase/process-phase/scripts/milestone_state.py:673`).
  - Counterexample: After repairing a reviewed roadmap plan and closing `plan-r1/FINDINGS.md`, an untracked `01-EVIDENCE/plan-ruling.md` with `dvt-plan-delta` passes `advance --to plan_approved`, leaving no retained delta ruling in Git history.

- **F4** (`skills/milestone/process-phase/scripts/review_tool.py:2912`, `3015`, `3034`, `3066`): `PlanHistory.draft()` runs `load_settings(raw=config) if PLUGIN else load_runtime_settings(self.root)`.
  - Counterexample: In a synced installation (`PLUGIN` falsy, supported by `phase_tool.py:4321`), `draft(rev)` ignores the committed `.devtools/review_tool.settings.json` blob, making `policy == settings` and `settings == load_runtime_settings(self.root)` tautological; uncommitted settings edits bypass committed policy and replay reads live settings.

- **F5** (`skills/milestone/process-phase/scripts/review_tool.py:1367-1373`): `panel_subject()` restricts `ReviewedPlan` to `rel.name.endswith("-plan.md") or ROADMAP_PLAN.fullmatch(rel.name)`.
  - Counterexample: `notes/plan.md` (accepted by `plan_subject()` and `PlanHistory.brief():2956`) under `panel_policy="required"` always raises `PanelRefusal("stale_subject")` in `plan_answers()`, even when unchanged.

### Verified
- Dispatch/watcher/panel boundary (`cmd_run`, `watch`, `_panel_preflight`, `review_frozen_packet`, `panel_plan_problem`) enforces `plan_convergence()` measured stops and owner round/budget/stop grants before launching.
- Standing-check matchers analyzed: `declarations()` (`### F1 — ...`, `| F1 |`), `plan_obligations()` (YAML comments/multiline/`REQ-1`), `plan_marker()`/`selected_in_history()` (`dvt-plan-review  {...}` — consistent), `panel_subject()` (`notes/plan.md`).

### Could not check
- Packet truncated after 5.68 MB (generated `plugins/` files omitted).
- Unincluded context (`cmd_run` body, `packet_review`, `load_runtime_settings`, `evidence` definition in `phase_tool.py`, `PANEL_SEATS`).
- Code/test execution (read-only packet review).

VERDICT: CHANGES_REQUESTED
