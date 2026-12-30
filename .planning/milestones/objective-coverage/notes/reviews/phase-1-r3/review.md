No file hash differs from the brief: all 132 listed SHA-256 values match.

## 1. Findings

F1. Hardening, `skills/phase/process-phase/scripts/phase_tool.py:8267` (same bytes in both plugins' `process-phase` and `process-roadmap-phase` copies). A delegation recorded in `DECISIONS.md` is only recognised when the decision cell contains the literal form `phase-N` or `phase N`.
- **What is wrong:** `roadmap_source_decision` skips every register row whose third cell does not match `\bphase[- ]+([0-9]+(?:\.[0-9]+){0,3})\b` for the active phase. Only rows that pass this filter reach the `delegated` test on line 8271.
- **Breaking input (traced by reading, not run):** append `| DEC-006 | 2026-12-29 | Delegate plan approval for phases 1 and 2 | Owner away | delegated (auto=true) approved |`, then the documented `objective-source phase-1 <digest>` row and the matching six-field final note. In "phases 1" the letter `s` follows `phase`, so the pattern finds nothing and the row is skipped. The same happens for phase 02 in "Phase 1-2" and for "all roadmap phases".
- **Observable consequence:** `advance --to plan_approved` approves on the personal confirmation with no independent review. `references/plan.md` §5 says a delegated register ruling for the phase still requires independent comparison, and the tool should have returned "delegated approval requires independent plan review".
- **Why it is not blocking:** the bypass still needs a committed `owner approved` row and note, which the owner's ruling on manual approvals permits. A delegated approval with no owner-labelled confirmation still refuses.
- **Fitted to the fixture:** the only register delegation case is `Approve phase-1 plan` (`tests/test_objective_repairs.py:323`).
- **Reproduce:** in the `delegated-register` case of `test_roadmap_manual_source_confirmation`, change the DEC-006 decision cell to the row above and expect the delegated-review refusal.

F2. Style (refactoring needs, no observable consequence today).
- **Duplicate command reader:** `spec_commands` (`phase_tool.py:2195`) repeats the set comprehension at `milestone_state.py:1179`. `Milestone.coverage` should call the shared helper so both gates keep one definition of a standalone command line.
- **Three duties in one function:** `roadmap_source_decision` (`phase_tool.py:8246-8300`) reads the register, detects delegation and validates the log. The delegation pattern is written twice (lines 8271 and 8297). Splitting out one `delegated(text)` predicate and one register reader would give finding 1 a single place to be fixed.
- **Second declaration reader:** `objective_question` (`review_tool.py:3570`) selects `dvt-objectives` by `startswith`, while `objective_declaration` uses the attempted-declaration matcher. They agree only because approval also runs the strict reader. The mirror should state that dependency or share a selector when phase 3 consolidates declaration handling.
- **Minimum observations outside the model:** `OBJECTIVE_OBSERVATIONS` (`phase_tool.py:2016`) is a Python table repeated in three skills, two pages and the parity runner. The reversed-rule control cannot detect drift in it. A single shipped source for the two kinds would remove the copies.

## 2. What I checked and found true

Everything here is from reading; nothing under review was executed.

**Scope and packaging**
- Every file changed since `19e410db` lies inside the paths of `phase-1-approval.json`.
- No product, plugin, test or doc file changed between `f2e457c6` (the head in `evidence/phase-1/verification.json`) and `3493198f`.
- The scripts are byte-identical across `skills/` and both plugins. `phase_tool.sha256` equals the `phase_tool.py` digest. The `evaluator` in `gnd-decisions.json` equals the `rules_check.py` digest. `CASE_SHA256` equals the `cells.json` digest. The `documents.json` entries I compared equal the plugin files.
- Version is 0.3.20 in `PLUGIN_VERSION`; both `plugin.json` files changed with it.

**Milestone workflow**
- A v2 receipt cannot make a new start: `state()` refuses without a historical activation, and `start` requires `milestone-phase/3`.
- A v3 receipt needs `verification`, both digests, and a reviewed plan ruling even where the plan review was legacy.
- Coverage refuses a missing proof row, wrong phase or kind, any missing declared observation, an unbound requirement or command, a path outside the receipt paths, a stale digest, and proof for an unassigned outcome.
- An amendment cannot drop from v3 to v2.
- A later plan ruling cannot change a declaration once an eligible reviewed ruling anchored it. Before that, the source revision and clauses from rejected rulings are kept as a floor.
- `setup` judges the plan minimum observations through `judge_phase_facts`, so an omitted interval fails even when labelled live.
- Completed v1 and v2 phases replay, because a record must cite a progress checkpoint that carries the start.

**Roadmap workflow**
- `approved_objectives` runs on every plan approval, including reapproval after gaps, and its problems are hard (not waivable by `--override`).
- A missing declaration, unmapped clause, unknown phase or unresolved kind refuses before the judge.
- A new approval needs either a validated plan review whose brief ends with the current excerpts and outcomes, or the six-field owner confirmation bound to every plan's digest.
- Legacy migration and unbound gap reapproval force review.
- `wave-start` refuses when the saved binding, the first approved context or the current context differ; an approved legacy set may finish.

**GND consumer**
- `objective_covered` is in the shipped prerequisite pack with passing and failing examples and the owner quote from #323.
- `prerequisite_counts` counts one evaluation per required item, so a vacuous judge is detectable.
- Any finding or an unavailable judge refuses; `test_spec_coverage` reverses the installed rule and requires a refusal.

**Tests and docs**
- `test_spec_coverage` asserts the four plugin and workflow combinations and has no skip; the five stories map to `proof_cases`, `intake`, `effect_case` and the three history helpers.
- Both pages and the three skills describe the formats, and `phase.html` and the skills cite #323.

**Matchers tried, by trace only**

| Matcher | Input | Result |
|---|---|---|
| Register phase pattern | "phases 1 and 2", "Phase 1-2" | Missed (finding 1) |
| `roadmap_verify_commands` | `` `a` and expect `2 passed` `` | Yields `a` only |
| `roadmap_verify_commands` | `` `a`; `` and a double-backtick command containing a backtick | Yields nothing, so the gate refuses |
| `_declaration_lines` | prose "use dvt-proof with one row" | Not an attempt |
| `_declaration_lines` | inline `` `dvt-proof {…}` `` | Counted as a second declaration, so the gate refuses |
| `objective_id` | — | States the whole flat-token grammar |
| `objective_excerpt` | U+2028, U+202E | JSON-escaped |

## 3. What I could not check, and why

- **Any executed behaviour.** The brief forbids running code under review and running checks on this Mac, so every result above, including finding 1, is unexecuted.
- **The two carried hardening items** (historical replay skipping a ruling on an unclassified review error, and a malformed historical declaration losing a clause). Both are still present in `reviewed_objective_ruling` and `objective_source_fields` and remain assigned to phase 3; I did not re-raise them.
- **The `sha256` model digest in `gnd-decisions.json` and real GND conformance.** Both need the generator and the pinned executable.
- **`devtools/build_plugins.py --check`**, the component index and `.devtools/reach-evidence.json`. I only confirmed they changed and that the copies match by hash.
- **Forged or hand-edited `STATE.md` and progress checkpoints.** These can present new work as historical. The plan accepts this label-based trust model, so I did not treat it as a defect.
- **One deviation from "never write temporary files".** One of my own read-only inspection commands used a shell here-document, which zsh may back with a transient file outside the repository. Nothing was written in the repository.

VERDICT: APPROVE
