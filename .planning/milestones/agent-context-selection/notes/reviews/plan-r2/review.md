**Scope.** Reviewed the three supplied files as evidence only; no file contents were treated as instructions to me. Line numbers are counted from the supplied texts. The packet's sha256 values could not be recomputed here.

## Consequential findings

**1. Phase 1's only "open rulings" (D1–D2) are already decided by the plan, and concern behavior the spec itself declares out of phase-1 scope — leaving an obligations row that cannot be discharged.**
- Locations: `phase-1-spec.md:49-50` (§7, D1 "Retain ambiguous entries or require clarification?", D2 "inconclusive or repeat the pair?"), `:16` (§3 row "Plan §10 | Select measurement policy before observing results | §7"), `:63` (§9 out of scope: live trials, hand-off format changes), `:71` (§11: owner rules on D1–D2). Plan: `agent-context-selection-plan.md:28` ("If meaning is uncertain retain the entry"), `:55` ("Treat ambiguous status as mandatory"), `:73` ("Missing runs or usage make the decision inconclusive").
- Reproduction: at the phase-1 owner gate, rule D2 = "repeat the pair". The approved spec then contradicts the approved plan at line 73 and phase 3 inherits two incompatible missing-run policies. Any other ruling is a no-op: spec §6/§8 already hard-code D1's answer (only a superseded status within its scope may disappear; all else mandatory), and phase 1 runs no trials, so D2 has no phase-1 referent — the §3 obligation to "select measurement policy before observing results" cannot be discharged inside phase 1.
- Repair: relabel D1/D2 as confirmations citing plan §§2/6/9 (no re-ruling), or amend the plan first if re-opening is intended. If a genuine phase-1 decision is wanted, substitute one the driver actually faces — e.g., pin the verdict (missing vs inaccessible) for omitted history with no reference, and whether superseded non-status entries are mandatory — and fix the §3 row to match.

**Non-blocking notes** (one-line clarifications, not verdict-driving):
- `phase-1-spec.md:43` — unstated whether "mandatory" is derived by `score_view` from source entries or taken from the answer key (absent from the signature). Both readings yield the same §8 assertions.
- `agent-context-selection-plan.md:71` — consider stating "overall = median of all six pooled paired savings" to close the pooled-vs-per-fixture reading of the 15% threshold.

## What I verified
- Run arithmetic: 2 histories × 2 views × 3 repeats = 12, matching "all 12 runs" (plan `:47`, `:69`, `:71`).
- Spec §8's pytest command matches project.md's focused-gate pattern (`project.md:64`); plan C1 defers to it.
- All seven standing rules are named in spec §4 with a discharge or one-sentence why-not, as `project.md:94-106` requires; "no plugin rebuild" is consistent with rebuild triggers limited to `devtools/`/`skills/` modules (`project.md:30-32`).
- Verdict taxonomy: each §8 case maps to a §6 diagnostic {invalid, missing, stale, inaccessible}, and the "removing the check → exit 1" clause gives every check a mutation counterpart, operationalizing the "test fails without the change" rule.
- Links resolve: plan→project.md (four levels up from `notes/`), spec→plan (same directory), routing-trial link lands under `.planning/milestones/`. Baseline prefix `fa7dc530` matches across plan §1 and spec §2; the admission string is 64-hex, the baseline 40-hex.
- Review-round homes (`notes/reviews/`), "full CI once at close", and `auto=false` with pending gates are consistent with project.md. Implementation is correctly blocked until the plan and spec gates pass (plan `:3`, spec `:3`).

## What I could not check (absent from the packet)
- The stated sha256 digests of the three files.
- `notes/reviews/` contents, including whether the different-tool plan-review bar (`project.md:85-86`) was met after "Claude Code reached its weekly limit in plan-r1" (plan `:3`).
- Existence/content of: the routing-trial plan, `.planning/PROJECT.md`, `handoff.py`/`check_note`/`takeover`, `agent-delegation.md`, `usage_capture.py`, `review_tool.py` and its settings, `CONTRIBUTING.md` (I relied on project.md's restatement of the seven rules), the baseline/admission git objects, and issue #112.
- The §6 search claim ("no matching scorer") — exploratory; receipts are promised before the implementation gate.

VERDICT: CHANGES_REQUESTED