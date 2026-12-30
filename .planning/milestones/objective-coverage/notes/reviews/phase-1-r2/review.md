# Review: objective-coverage phase 1, round 2 (`19e410db` → `8493b773`)

All 84 SHA-256 values in the brief match the files on disk, and `BRIEF.md` matches `run.json`'s `brief_sha256`. I executed no code under review and ran no tests, checks or builds. Everything below is from reading and hand-tracing; I ran only `shasum`, `git` and `grep`/`sed`.

**Answer to the question.** By reading, a structurally weakened or missing proof is refused in both workflows and both plugins. The verdict comes from `objective_covered`, and v3 receipts, digests and the first-declaration anchor hold. I found no route to approval that does not involve writing an `owner approved` label. The change is still not ready, for two reasons:

- Existing tests in `tests/test_tools.py` still call the current plugin on pre-coverage plans and should now fail (F1).
- The roadmap half of the phase's own requirement command no longer shows which control refused (F2).

## 1. Findings

### Blocking

**F1. The pre-start legacy fixture repair (r1 F2) is still incomplete.**
- Where: `tests/test_tools.py`. The refusals come from `milestone_state.py:1262` (`state()`) and `:1373` (`setup` now calls `binding(objectives=True)`).
- What: `prepare()` without `verification` runs under `prior_progress_writer`, which sets `objectives=False`. The plan gets no `dvt-objectives` line and the receipt is v1. These tests then call the current plugin and assert success:

  | Test | Line | Call | Expected refusal |
  |---|---|---|---|
  | `test_progress_cross_project_and_plan_gate` | 7703 | `setup` | `COVERAGE`, "bind exactly one unfenced dvt-objectives declaration" |
  | `test_progress_r1_plan_delegation` | 8354 | `setup` | same |
  | `test_progress_r1_crlf` | 8383, 8384 | `setup`, then `check` on an unstarted v1 | same, then "new starts require…" |
  | `test_mvp_first_pin_prose` | 10769 | `check` on an unstarted v1 | "new starts require…" |
  | `test_mvp_first_compatibility` | 10797, 10800 | `transition("start")` on an unstarted v2, then `setup` | "new starts require…" |
  | `test_mvp_first_compatibility_refusal[fresh]` | 10816 | `setup` matched against `legacy\|dvt-mvp\|pin` | the dvt-objectives message, which has none of those words |

- Probable as well: the `[edit]` and `[ruling]` cases at `:10826`. The anchor record `001` has no review, so `plan_review` at `milestone_state.py:869` should refuse with "plan review: missing plan-r1" before `legacy()` runs. I am less sure of this one.
- Consequence: these fail wherever the required checks select them. The r1 ledger row for F2 says the repair is done.
- Reproduce on beast-3: `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -q -k "test_progress_cross_project_and_plan_gate or test_progress_r1_plan_delegation or test_progress_r1_crlf or test_mvp_first_pin_prose or test_mvp_first_compatibility"`.

### Hardening

**F2. After the F5 repair, the roadmap refusals in `test_spec_coverage` count a setup refusal as the expected one.**
- Where: `tests/test_objective_coverage.py:158-204` (`proof_cases`), `:207-219` (`invalid_sources`) and `:236-259` (`effect_case`). The message is built at `phase_tool.py:2179-2192`.
- What: `confirm_roadmap_source` runs only just before `approve`. Until then a complete plan set is also refused, with: `objective_covered: Bind every required proof item … live-overlap: comparisons needs source comparison, plan review required for source comparison: need one owner DEC for objective-source phase-1 <digest>`.
- That message alone satisfies these roadmap assertions:
  - `refuse(p, "comparisons", "phase")` for a proof row on `phase-2`.
  - `refuse(p, "comparisons", "proof|row|missing")` for the whole comparison row removed.
  - `refuse(p, "proof")` for no `dvt-proof` at all.
  - `refuse(p, "proof", "one|duplicate|multiple")` for a duplicate line ("need **one** owner DEC").
  - `"interval|overlap"` for a plan outcome below the minimum ("live-**overlap**:").
  - `refuse(p, "report", "effect|write")` for the dry run ("live-**effect**: report").
- The reversal control (`:254`) shows no change of decision in the roadmap workflow: the valid mapping is refused before the rule is reversed and after.
- Consequence: cases 2 and 5 are not shown for the roadmap workflow in either plugin by the milestone's own `coverage` command. The cases file says "Never count a setup error as the expected refusal."
- Fix direction: the confirmation binds only the objectives digest, which is constant across the variants, so confirm first. `plugin_parity.py:3396-3411` already does this.
- Read only; the product code handles each case by my reading.

**F3. The delegation checks in the manual path have no test and no writer.**
- Where: `phase_tool.py:8267-8268` (delegated register row), `:8280-8285` (earlier delegated `dvt-decision`) and `:8249-8250` (prior review removed).
- No test asserts "delegated approval requires independent plan review" or "restore the prior plan review"; `grep` finds neither string under `tests/` or `devtools/`.
- The cases `delegated-log`, `auto-colon`, `auto-negated` and `auto-granted` (`tests/test_objective_repairs.py:249-257`) replace the final note with prose. They refuse with "need an exact dvt-decision", exactly as `missing-log-decision` does, and would pass with the detectors deleted.
- Nothing in the roadmap workflow writes a structured delegation. `SKILL.md:172-178` and `plan.md` step 4 tell the driver to record `auto=true` in the log as prose. No reference gives a `dvt-decision` with `auto` or a delegated register row that names the phase.
- Input: a discussion log holding the prose the skill prescribes ("auto=true for phase 01; delegated approval of the test lock …"), then the final `owner approved` note and the matching DEC row. Returned, by reading: approved with no review. The `manual-prose` case shows prose is ignored.
- Consequence: the tool's only real control between delegated and manual is the `owner approved` label. That matches the plan's label-based trust model, but the F5 ruling's delegated refusal has no executable evidence.
- Fix direction: define the structured delegation note the detector reads and test an earlier delegated note followed by a valid final one, or remove the unreachable branches.

**F4. The roadmap review brief does not show the outcomes it asks the reviewer to compare.**
- Where: `review_tool.py:3600-3610` renders revision, digest and clauses only. `PlanHistory.draft` (`:3879-3888`) and `brief` (`:3939-3944`) fix the file inventory to the `NN-*-PLAN.md` set.
- Input: `01-CONTEXT.md` maps clause `c2` "Parallelize comparisons" to an outcome `O7` of kind `live-effect` with `["effect","outputs"]`, and the plans carry a matching proof row.
- Returned: a question with `> c2 | Parallelize comparisons` and a proof row for `O7`. The clause-to-outcome link and the declared kind live only in the context, which is not in the packet.
- Consequence: a packet reviewer cannot do what `plan.md` asks ("trace each requested stage to an outcome, plan and proof"). The milestone workflow is unaffected because the plan file carries the declaration.
- Should be: render each outcome's id, clause, kind and observations, or add the context to the inventory.

**F5. The new `verify` reader rejects the shipped plan template's own form (standing check).**
- Where: `phase_tool.py:8165-8183`; `skills/phase/process-phase/templates/PLAN.md:67`, which this diff does not change.
- Input, verbatim from the template: `` `.venv/bin/python -m pytest tests/unit/<pkg>/test_<topic>.py -q` plus directly affected acceptance ids ``.
- Returned, by hand-trace: the tail " plus directly affected acceptance ids" is neither empty, `and expect …` nor `, then …`, so the loop breaks and yields no command. Approval refuses with "needs command".
- Should be: the template updated to the documented grammar, or the command accepted.
- It fails closed. The templates also carry no `dvt-objectives` or `dvt-proof` placeholder, although every new roadmap approval now requires both.

**F6. A superseding owner confirmation is refused.**
- Where: `phase_tool.py:8269`.
- Input: DEC-007 confirms an earlier draft's digest, the context is corrected before first approval, and DEC-008 confirms the current digest with a matching final note.
- Returned, by reading: "need one owner DEC for objective-source phase-1 …", because both rows are candidates.
- Consequence: the manual path stays closed for that phase unless someone edits or deletes the owner's earlier row, which conflicts with "Preserve prior entries". `owner_row` already demands the exact marker and a unique DEC id.

### Completeness

**F7. Size is well past the approved estimate and no record states it yet.**
- By `git diff --numstat`: source (skills and parity runner) +1043 against 620; tests +1011 against 540; generated +3903 against 2600; fixtures +31, within range.
- The r1 ledger says to retain the variance in the record.

### Style (no breaking input)

- `phase_tool.py:8148`: `norm_phase` raises `ToolError`, which `_plan_approval_problems` does not catch. A malformed historical `current_phase` exits as `BAD_PHASE`. It fails closed.
- `phase_tool.py:8246`: `sys.modules[__name__]` works only when the tool runs as a script.
- `plugin_parity.py` `missing_intervals` still compares the last four words of the tool's own message.
- `tests/test_tools.py:8367`: `test_progress_r1_exact_command` now gets `COVERAGE` for any command, valid or not.
- GND-first: who may confirm (migration, delegation, owner row) is decided in Python and handed to `objective_covered` as one ready-made fact. The per-kind observation table is also Python data. Reversing the rule changes neither.

### Refactoring needs

- **One historical-fixture helper.** `prior_progress_writer`, `old_writer` and `archived_plugin` repeat the baseline SHA in three files, and F1 is the sites that missed it.
- **One receipt-format table** for `governed.py:350` and `:503`, `usage_capture.py:586` and five sites in `milestone_state.py`.
- **Structured missing items** from `check_objectives`, so tests and parity stop matching message text. F2 is the cost of not having them.
- **One decision-cell reader.** `roadmap_source_decision` adds two regexes beside `approval_markers` and `owner_row`.
- **One `verify` reader.** `roadmap_verify_commands` and `listed()` read the same field differently.
- **One declaration reader.** `review_tool.objective_question` re-reads `dvt-objectives` with its own prefix test.
- `fixture_judge` in the parity runner is a second evaluator of the rule pack.

## 2. Checked and found true

- **The four corrections from the superseded review.**
  - Pre-start fixtures: the sites it named are repaired (`execution_ready`, `LockedUnit.start`, the seven named tests). Others remain: F1.
  - Free-prose delegation detection: removed. Detection is now structured; `release-notes` and `manual-prose` approve. The replacement's gaps are F3.
  - Command normalization: `./` is kept and expected-output text cannot bind (five test inputs and the doc example hand-traced).
  - Approval paths: every changed file is inside `phase-1-approval.json` `paths`, and the ruling's third entry names the three additions.
- **r1 repairs.** F1 (`governed.py` accepts v3 at entry and retention), F3 (stable IDs, printable revision, JSON-quoted excerpts, live approval requires the safe suffix), F4 (no outcome on a phase with a record or progress at the first declaration), F6, F7, F9, F10 and F11 read as the ledger says.
- **Milestone path.** `setup` requires the declaration and a review. A v3 receipt binds both digests, maps each outcome to its requirement and command and holds the path inside the approved paths. Amendments cannot leave v3. Every non-recorded action passes `state()`.
- **Roadmap path.** `approved_objectives` runs on every advance to `plan_approved`, its problems are hard, the binding is always written to `STATE.md`, and a changed declaration is refused at re-approval and wave start.
- **GND consumer.** One decision serves both workflows through `judge_phase_facts`. A missing judge, a mixed rule pack or a wrong binding count fails closed. `gnd-decisions.json` names the current `rules_check.py` hash.
- **Parity.** Scripts and rule pack are byte-identical in `skills/` and both plugins; both carry the guidance; versions are 0.3.20; `phase_tool.sha256` holds the tool's hash; `CASE_SHA256` equals the `cells.json` digest. The roadmap parity cell confirms the source first, so its weak-proof refusal is discriminating.
- **Docs.** The example digest `21f1d565…` is the SHA-256 of the example `dvt-objectives` line. The pages match the code on the command grammar and the v3 wording.
- **Matchers hand-traced.**
  - `roadmap_verify_commands`: the five test inputs, the doc example and the template line (F5).
  - `_declaration_lines` through `objective_lines`: prose mentioning `` `dvt-proof` `` is ignored; a bare `## dvt-proof` heading counts as an attempt, as the existing reader does.
  - `objective_id`: a flat token.
  - The phase regex at `:8262`: `phase-1`, `phase-1.1` and `phase-10` separate correctly.
  - `objective_excerpt`: a printable value cannot add a line.

## 3. Could not check

- **Any execution.** F1 to F6 are from reading. I did not resolve the CI `$SELECTION`.
- **Pinned GND.** Whether it accepts `source: "user-supplied"` and returns the expected binding counts.
- **Transcription.** Whether a declaration matches the owner's words is outside any gate.
- **Gap re-approval on the manual path.** The confirmation must be the log's last line again; I could not tell whether that is intended.
- **Later phases.** Live evidence, scope changes and close.

VERDICT: CHANGES_REQUESTED
