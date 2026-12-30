# Review: objective-coverage phase 1, round 3 (`19e410db` → `a86951ac`)

All 105 SHA-256 values in the brief match the files on disk, and `BRIEF.md` matches `run.json`'s `brief_sha256`. `diff.patch` equals `git diff` for the range minus the two earlier patches the brief lists by hash only. I executed no code under review and ran no tests, checks or builds; everything below is from reading and hand-tracing with `shasum`, `git`, `grep` and `sed`.

**Answer to the question.** By reading, a structurally weakened or missing proof is refused in both workflows and both plugins, and the seven r2 repairs are present. The change is still not ready: the roadmap gate now refuses every plan approval without a declaration, and many existing tests that this diff did not adapt still approve that way (F1). The one route I found where a delegated approval skips the independent comparison is F2.

## 1. Findings

### Blocking

**F1. Existing roadmap tests still approve pre-coverage fixtures with the current tool.**
- Where: `phase_tool.py:8331` calls `approved_objectives` on every advance to `plan_approved`; `:8188-8191` requires `NN-CONTEXT.md` with one `dvt-objectives` line. There is no legacy exemption.
- What: these tests run the current synced or installed tool on fixtures whose context has no declaration, and assert success or the old diagnostic:

  | Test | Line | Asserts | Now, by reading |
  |---|---|---|---|
  | `test_direct_plan_gate_publishes_receipt_and_refuses_missing_contract` | `tests/test_tools.py:5112`, `:5118` | exit 0 | `GATE_BLOCKED` |
  | `test_empty_gap_inventory_respects_legacy_dec_only[adopt=False]` | `:5208` | exit 0 with override | exit 1, hard `dedup:` problem |
  | `test_legacy_unicode_phase_retains_transition_and_explicit_check_behavior` | `:5245` | exit 0 | exit 1 |
  | `test_pinned_excerpt_and_required_search_receipt` | `:5258` | exit 0 | exit 1 |
  | `admitted_project` helper, used by 13 tests | `:5460` | exit 0 | exit 1 |
  | `test_approved_phase_can_register_added_plan_and_finish` | `:5477` | exit 0 | exit 1 |
  | `test_gap_wave_then_legacy_wave_advances_in_original_scope` | `:6273` | exit 0 | exit 1 |
  | `test_progress_roadmap_restart_and_complete` | `:7386` | success | `GATE_BLOCKED` |
  | `test_legacy_roadmap_wave_refreshes_its_proof` (4 cases) | `tests/test_wave_index_proof.py:256` | exit 0 | exit 1 |
  | `test_r1_roadmap_entry_and_wave` | `tests/test_governed_completion.py:1153-1164` | success | `GATE_BLOCKED` |
  | `test_a_phase_gsd_did_not_finish_is_carried_no_further_than_its_discussion` | `tests/test_from_gsd.py:244-248` | problems equal `dedup: no plans in adopted phase` plus the missing artifact | `dedup: bind exactly one unfenced dvt-objectives declaration` plus the missing artifact |

- I traced the rows at `:5112`, `:5245`, `:5477`, `:6273`, `test_wave_index_proof.py:256` and `test_from_gsd.py:244` end to end; the others share the same call and fixture. Lines `:5585`, `:5685`, `:5913`, `:5958` and `:6246` have the same call and I did not trace them.
- Consequence: these fail wherever the full `tools-phase` group runs. The r2 ledger row for F1 says the legacy fixture repair is done; it covered the milestone fixtures only.
- The GSD case also shows a product effect: the objective error is raised inside the same `try` as the contract and plan checks, so it hides "no plans in adopted phase", "run dedup-init" and the reuse problems until it is fixed.
- `tests/test_from_gsd.py` and `tests/test_wave_index_proof.py` are outside the approved `paths`, so the repair needs a path amendment.
- Reproduce on beast-3: `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_wave_index_proof.py tests/test_from_gsd.py tests/test_governed_completion.py -q -k "test_direct_plan_gate or test_empty_gap_inventory or test_legacy_unicode_phase or test_pinned_excerpt or test_approved_phase_can_register or test_gap_wave_then_legacy_wave or test_progress_roadmap_restart or test_legacy_roadmap_wave_refreshes or test_r1_roadmap_entry_and_wave or test_a_phase_gsd_did_not_finish"`.

### Hardening

**F2. An owner confirmation can be replayed for a later plan set after gaps.**
- Where: `phase_tool.py:8243-8296` (`roadmap_source_decision`) and `:8211`.
- Input: phase 01 is approved manually with DEC-007 and the final `objective-source` note. The phase goes to `gaps_found`. A delegated driver adds a gap plan, changes the comparisons proof command to another listed `verify` command, appends nothing to the log, and advances.
- Returned, by reading: approved. `migration` is false because the binding exists, no review was ever selected, the register row is unchanged and the log's last line is still the owner's note.
- Should be: refused pending independent review, per the F5 ruling for delegated approvals. Today that depends on the driver appending its own delegated `dvt-decision` first.
- Bound: the proof rows must still be structurally complete and the objectives are anchored. What is skipped is the comparison for the new plan set.
- Fix direction: bind the confirmation to the plan-set digest, or require it to follow the latest `gaps_found` transition. No test covers a gap re-approval on the manual path.

**F3. A milestone declaration refused after its plan ruling cannot be corrected.**
- Where: `milestone_state.py:858-866`. The anchor is the first plan ruling whose plan has any declaration, valid or not.
- Input: `001-plan.md` rules a plan whose declaration leaves clause `c2` unmapped. `setup` refuses with "map or clarify objective clauses". The author maps `c2` and records `002-plan.md`.
- Returned, by reading: "restore the original approved objective declaration", permanently, because the bytes differ from the first ruling. A syntactically bad first declaration refuses with "bind exactly one unfenced dvt-objectives declaration" naming the current, valid plan.
- Consequence: the remedy the first refusal gives cannot be followed without rewriting a committed record. `intake()` in `test_objective_coverage.py:227-238` exercises all nine refusals after a ruling and none of the recoveries. The roadmap workflow is unaffected, since it anchors on the first approved state.
- Fix direction: anchor on the first ruling whose declaration passes `objective_source`, or assign the recovery to phase 3's change chain by name.

**F4. The GND judge is now required for every new approval in every adoption mode, and no guidance says so.**
- Where: `phase_tool.py:2163-2179` (`check_objectives`), reached from `:8331` and from `milestone_state.py:1373-1378` and `:1066`.
- Evidence: the parity runner had to add a judge to the roadmap probe that runs under the explicit Legacy policy (`devtools/plugin_parity.py:3346`). Legacy fixtures in `tests/test_tools.py` configure none.
- Consequence: an adopter without the pinned executable gets "objective coverage: prerequisites: prerequisite rules require GND at cec8cc36…" on every roadmap plan approval, milestone `setup` and v3 entry. Before this change the Legacy plan gate needed no judge. It fails closed.
- Should be: stated in the three skills and both pages, with the install command in the refusal as `phase_rules` already gives it.

**F5. The `verify` reader yields no command for common legal forms (standing check).**
- Where: `phase_tool.py:8165-8183`.
- Inputs, hand-traced:
  - `` Run `pytest tests/x.py -q`. `` returns nothing, because of the trailing period.
  - `` `pytest a` and `pytest b` `` returns nothing, not even the first command.
  - A bulleted list under `verify:` returns nothing for backticked items, and `- pytest a` with the dash for plain ones.
- Returned: "comparisons needs command". Should be: the quoted commands, or a diagnostic naming the grammar.
- `plan.md` documents the grammar and the gate fails closed, so I label this style unless the owner wants the forms accepted.

### Style (no breaking input)

- `status --planning` gives no signal when a new plan has no declaration at all (`phase_tool.py:2200-2213`); only the gate refuses.
- Manual confirmation loads `milestone_state.py`, which `native_adapter` calls optional. A partial sync gets "install milestone_state.py beside phase_tool.py" and can approve only through review.
- `phase_tool.py:8263`: a delegated register row written "phases 1-2" is not detected.
- `plugin_parity.py` `missing_intervals` still compares the last four words of the tool's own message.
- GND-first: who may confirm and the per-kind observation table are still decided in Python; reversing the rule changes neither. `check_objectives` also recomputes the missing set in Python for its message.

### Refactoring needs

- **One historical-writer helper.** `prior_progress_writer`, `old_writer` and `archived_plugin` repeat the baseline SHA; F1 is again the sites that missed it.
- **Isolate the objective check** from the other plan-gate diagnostics in `_plan_approval_problems`.
- **Structured missing items** from `check_objectives`, so tests and parity stop matching message text.
- **One command-line reader.** `spec_commands` duplicates `milestone_state.py:1100`.
- **One declaration reader.** `review_tool.objective_question` re-reads `dvt-objectives` with its own prefix test.
- **One receipt-format table** for `governed.py:350`, `:503`, `usage_capture.py:586` and `milestone_state.py`.
- **One decision-cell reader** for `roadmap_source_decision`, `approval_markers` and `owner_row`.

## 2. Checked and found true

- **r2 repairs.**
  - F1: the named milestone sites use the historical writer. The same class remains in roadmap tests (my F1).
  - F2: roadmap cases confirm the source first, and `comparison_ready` rejects a refusal that mentions the comparison. The reversal control approves before and after and refuses with the reversed rule.
  - F3: `earlier-delegation`, `delegated-register` and `deleted-review` reach the three detectors. The skill, `plan.md`, the template and `docs/phase.html` give the structured line.
  - F4: every outcome is rendered as one JSON line in the question for both workflows, and a live approval requires the latest brief to end with it.
  - F5: the template line holds only the command, in source and both plugins.
  - F6: the last register row wins. Earlier rows must be valid owner rows for other digests, and a duplicate digest, a stale latest row or a delegated draft refuses.
  - F7: the ruling records the counts at `8493b773` against the original ranges.
- **Milestone path.**
  - `setup` requires the declaration, a review and the plan minima.
  - A v3 receipt binds both digests, maps each outcome to its requirement and exact command and holds the path inside `paths`.
  - Amendments cannot leave v3. A v2 receipt starts nothing new, and completed and started v2 phases replay.
- **Roadmap path.** Problems from the check are hard and cannot be overridden. The binding is always written with the plan set. A changed declaration is refused at re-approval and at wave start, and an approved legacy set can still start waves.
- **GND consumer.** One decision serves both workflows through `judge_phase_facts`. A missing checker, missing judge or inconsistent verdict fails closed. Older populations get empty evidence relations. `gnd-decisions.json` names the current `rules_check.py` hash.
- **Parity.** Scripts, rule pack and templates are byte-identical across `skills/` and both plugins. Versions are 0.3.20, `phase_tool.sha256` holds the tool's hash and `CASE_SHA256` equals the `cells.json` digest. The catalog has paired success and refusal for both workflows.
- **Receipt.** `spec_sha256` and `ruling_sha256` match the files, and every changed file is inside `paths`.
- **Matchers hand-traced.**
  - `roadmap_verify_commands`: the five test inputs, the template line and the three inputs in F5.
  - The phase regex at `:8263`: `phase-1`, `phase-1.1`, `phase-10`, `Phase 01` and `phases 1-2`.
  - `_declaration_lines` through `objective_lines`: the three template comments and the spec's own prose are not counted as attempts.
  - `owner_row` against a padded `phase-01` row: refuses.
  - `objective_excerpt`: a printable value cannot add a line.

## 3. Could not check

- **Any execution.** F1 to F5 are from reading.
- **Other untouched fixtures.** I did not trace `test_review_tool.py`, `test_milestone_grants.py`, `test_reach_upgrade.py` or `test_process_roadmap.py` for the same class as F1.
- **Pinned GND.** Whether it accepts `source: "user-supplied"` and returns the expected binding counts.
- **`gnd-decisions.json` `sha256`.** I did not find its definition to recompute it.
- **Transcription.** Whether a declaration matches the owner's words is outside any gate.
- **Later phases.** Live evidence, scope changes and close.

VERDICT: CHANGES_REQUESTED
