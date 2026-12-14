### Findings

- **F1 (Critical, C7/C8)** `skills/phase/process-phase/scripts/phase_tool.py:647-664` (`retained_drafts`): `git log --first-parent --raw` omits `-m`, so Git emits no raw diffs for merge commits. Counterexample: commit A approves `01-01-PLAN.md` (`source:[1,10]`); branch B edits it unapproved; `git merge --no-ff B` creates M. At `HEAD=M`, C7 drops M from baselines; at `--base M`, C8 replays A's stale bytes and fabricates a ratio on an unapproved base (or misses merged approvals/receipts).
- **F2 (High, C8 milestone)** `skills/phase/process-phase/scripts/phase_tool.py:907-924,1024` (`native_estimates`, `estimate_actual`): `Checkout`, `Milestone`, and `unit.approval_history(present[-1])` sit outside `except adapter["Refusal"]`; `estimate_actual` catches only `(ValueError, KeyError, TypeError, ToolError)`. Counterexample: editing `phase-1-approval.json` while deleting `phase-1-ruling.md` fails at line 915 and escapes instead of reporting unestimated actuals (unless `Refusal` subclasses `ValueError`).
- **F3 (High, C7)** `skills/phase/process-phase/scripts/phase_tool.py:760-768` (`obligation_changes`): undeferring into a phase (`{"id":"csv","defer":"export"}` → `{"id":"csv","producer":"phase-1","consumer":"phase-2"}`) yields empty `added`, `removed`, `deferred`, `transfers` (and no `transfer_warnings` even for 3 items) because `"producer" in old[key]` is false while `key in common`.
- **F4 (Medium, C8 prose; standing check)** `skills/phase/process-phase/scripts/phase_tool.py:881-904` (`prose_decision`, `prose_estimate`): unanchored `re.match` accepts `"Adopt §7, the verification scope and estimates on these bytes. REJECTED"`, binding a rejected estimate; trailing space on `"## Bound inputs (SHA-256) \n"` or uppercase SHA hex returns `None`.
- **F5 (Medium, C7/C8; standing check)** `skills/phase/process-phase/scripts/phase_tool.py:683-689,708-717,725-735,750,839`: fence-/level-blind Markdown parsing:
  - `planning_rows`: fenced `dvt-estimate` example + real line yields `{}`; prose starting `dvt-obligation ` raises `ValueError` (crashing C7 / wiping C8 plan estimates).
  - `phase_sections`: `### 1. Detail` truncates `phase-1`; unnumbered `## Appendix` is absorbed into the last phase.
  - `gate_count`/`measure_draft`: `b"\n".join(parts.values())` leaks `verification=True` across roadmap plans into non-verification tables; `# comment` in a fence resets `verification=False`.
  - `estimate_ranges`: `# 11 items` in a fence under `## 10. Size` splits §10, dropping `dvt-estimate`.

### Extensions
- `skills/phase/process-phase/scripts/milestone_state.py:312-371,1028-1070`: historical `Checkout(revision=...)` and `approval_history()`.
- `phase_tool.py:886-887`: undocumented delegated prose-ruling pattern (fitted to `phase-5-gate.md`).

### Verified
- Static audit of shared `phase_tool.py`, `milestone_state.py`, `phase-5-spec.md`, docs, templates, parity probe, and `test_tools.py`: `initial`/`previous` reversion, strict `>25%` (`*4>*5`) and `>2×` (`added>upper*2`), zero/missing/binary ratio withholding, NUL-safe `added_lines`.
- Matchers checked: `planning_rows`, `phase_sections`, `gate_count`, `estimate_ranges`, `prose_decision`, `prose_estimate`, `producer_order` (style: misses `"Phase 1"`), `cost_category`.

### Could not check
- Read-only packet: no test execution or `build_plugins.py --check`.
- Diff truncated (~4.7MB omitted: `plugins/dvtp/*`, remaining generated files).
- Omitted code: `Refusal` base class, `Planning.dir` vs `PLANNING`, and whether `dedup-init` writes `dedup_plan_sets`/`plan-sets/*.json` before `plan_approved` (allowing `roadmap_estimate:862-878` to bind unapproved plans).

VERDICT: CHANGES_REQUESTED
