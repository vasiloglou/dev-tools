All 67 SHA-256 values in the brief match the files I read. This review is read only: nothing was executed, so every finding is derived by tracing the code and needs a confirming run on `beast-3`.

## Findings

F1. **Blocking, by reading.** `skills/phase/process-phase/scripts/phase_tool.py:8595-8608` (`roadmap_stage_approval`): the approval anchor ignores a re-approval whose `gaps_found` state was never committed.
- **What is wrong:** the anchor resets only on a committed non-approved status. The released gap amendment commits once, after re-approval (`references/implement.md:98`: "enter `gaps_found`, run `dedup-init` …, re-approve and commit"; `references/plan.md:337-342` says the same). History then holds `plan_approved` (set A) followed by `plan_approved` (set B), and the anchor stays on A.
- **Consequence, legacy:** `complete --phase NN` exits 1 with `EVIDENCE NN objective evidence: NN: legacy completion requires committed STATE.md showing plan_approved …` (`:8611-8614`). The committed history does show `plan_approved` with the matching pointer, so the brief's rule is met and the remedy "restore the approval history" cannot be followed. At `a8f0900e` the phase completed.
- **Consequence, bound:** the same history gives `missing matching plan approval` (`:8726-8730`) from the standalone check and from `complete`. It arises when the driver commits the gap plan or decision log without `STATE.md`.
- **No way out:** `check_wave_objectives` (`:8758-8763`) still admits every wave, so the refusal first appears at `complete`. `verified` has no outgoing transition (`:224-231`).
- **Released and tested history:** at `plugins-v0.3.19`, `tests/test_tools.py::test_approved_phase_can_register_added_plan_and_finish` runs `advance --to gaps_found`, `dedup-init --gap-plan`, `advance --to plan_approved` and only then commits. `wave_approved_plan_additions` (`:7729`) exists to admit exactly that state diff.
- **Reproduce:** in `tests/test_objective_repairs.py::test_legacy_gap_completion` (`append` or `late-manifest`), delete the two `commit(p.root)` calls at `:698` and `:701`. Expected: completes. Predicted: the legacy refusal above.
- **Tests:** the regression test commits `gaps_found` on its own, so it never produces this history.
- **Direction:** start a new cycle when a `plan_approved` commit carries a different plan-set pointer, or follows `implemented`.

F2. **Hardening.** `phase_tool.py:8630-8634` (`check_context_append`, called at `:8648`): legacy completion applies append-only to the whole span since the approval commit, which is wider than the released rule.
- **What is wrong:** the released protocol enforces append-only between waves only (`wave_planning_appends`, `:7716`). Wave 1 has no earlier boundary (`:7961`), and an owner DEC may waive planning movement (`wave_moved_waivable`, `:7929-7950`).
- **Breaking input:** a legacy phase with a plan set. After the approval commit and before `wave-start 01 1`, correct one existing line of `01-CONTEXT.md` and commit.
- **Consequence:** `complete` returns `01-CONTEXT.md: restore the approved context and append wave notes only`. It should complete, as at `a8f0900e`.
- **Recoverable:** restore the approved bytes and re-append the correction. No legacy instruction mentions the context. The legacy path's substantive context rule, no `dvt-objectives` line, is checked separately at `:8677-8679`.

F3. **Completeness, non-blocking.** `tests/test_objective_repairs.py:625-729`: the two checks round 2 relaxed have an allowed case and no refusal control.
- **Context:** `test_r2_binding_context_append` and the `append` variant only append. No test rewrites approved bytes, and no test asserts `append wave notes only`.
- **Plans:** I found no test that commits a plan edit after approval and expects `changed approved plan NAME` (`:8654-8658`). `test_roadmap_evidence_crlf` is refused earlier, by the worktree reader.
- **Stale pointer:** the `stale` variant asserts only `01 objective evidence` (`:727`), which any `EVIDENCE` refusal satisfies.
- **Workflows:** `test_r2_binding_unsupported_observation` runs the roadmap gate in both installations. The milestone plan gate shares `objective_source` but has no case.
- **Consequence:** deleting `check_context_append` or the per-plan hash loop would leave every regression test green.

## What I checked and found true

- **Milestone attestation:** `phase_check` passes `stages` for `milestone-phase/3` only (`phase_verification.py:610-616`). `inspect` runs it after the delta check (`:533-539`), and the report digest enters `proof` and the attestation.
- **Milestone replay:** `replay` inspects the parent and requires `proof.keys() <= citations` (`:584-586`). The test expects a later edit to surface as `changed phase evidence`.
- **Roadmap completion:** `cmd_complete` calls `objective_evidence(completing=True)` at `phase_tool.py:9518`, before the deferral ledger and optional verification. With a selection, `roadmap_selection` runs the same check inside `inspect` (`phase_verification.py:781`).
- **Both installations:** the three scripts, `rules_check.py` and the rule pack have identical hashes in `skills/`, `plugins/dvtm` and `plugins/dvtp`. `phase_tool.sha256`, the `gnd-decisions.json` evaluator and `documents.json` match the files.
- **Round 2 repairs, by reading:**
  - **Wave notes and late manifests:** the manifest is read at the evidence revision, so it may land after the approval commit. Plans are bound through the catalog hashes and the pointer. A context append committed at or before the tested head is accepted; a later one is refused by `tested()` (`:2488`). The remaining gaps are the first two findings.
  - **CRLF at approval:** a committed LF blob is accepted when its exact CRLF expansion matches the catalog hash (`:8654-8658`). `roadmap_source_decision` hashes the same worktree bytes (`:8815`).
  - **Legacy history:** `:8702-8703` gives the recovery message, and `SKILL.md`, `plan.md` and `docs/phase.html` now state the committed-history rule.
  - **Extra observations:** approval now enforces the same exact set as the evidence check (`:2108`, `:2204`, `:2338-2343`). All eight shipped examples conform.
- **GND-first:** `evidence_sufficient` is unchanged since round 2 and is consumed through `judge_phase_facts`. The new extras refusal is vocabulary validation in Python, like the field checks; I found no input where it overrides a model verdict. Style.
- **Trust boundary:** report commands are never executed, the report goes through `json.loads` with the duplicate-key hook, and a simulation labelled `live` passes, as the documents state.
- **Reuse:** `check_context_append` restates the prefix rule of `wave_planning_appends` over `StageSnapshot.read`. No breaking input. Style.
- **Matchers tried by reading:**
  - Context prefix test with an approved blob lacking a final newline plus an appended note: accepted. With one earlier line changed: refused (second finding).
  - Plan hash fallback with LF blob and CRLF hash: accepted. CRLF blob and CRLF hash: accepted directly. Blob with a lone CR and a different catalog hash: refused.
  - `fnmatchcase(name, nn + "-*-PLAN.md")` with `01-PLAN.md`: excluded on both sides. With phase `01.1`: the dot is literal.
  - `check_observation_extras` with `["effect","outputs","stage"]` on `live-effect`: refused. `dependency-allowed` on `live-effect`: refused earlier at `:2082`.
  - Approval walk with `plan_approved` A then `plan_approved` B: anchors on A (first finding).
  - Test pattern `committed (?:[^\r\n]*/)?STATE\.md`: matches the message at `:8584`.
- **Tool writes:** no script writes `NN-CONTEXT.md` after `init`.
- **Version:** `devtools/PLUGIN_VERSION` stays 0.3.20.

## What I could not check

- **Any execution.** The brief forbids tests, builds and temporary files, so all three findings are predictions.
- **Retained evidence for the repairs.** The round 2 ledger says all four were reproduced and names tests, but the range holds no gate output and `evidence/phase-2` does not exist. The repair commit landed about nine minutes after the round 2 review finished.
- **Failing-first reproduction** on the prior implementation (spec §8): no artifact shows it.
- **GND behaviour.** Whether the pinned GND judges the `any_of` branch as intended depends on the pack examples being run.
- **Approval on a CRLF checkout.** I traced the evidence side. I did not establish that every approval gate accepts CRLF worktree plans; `test_r2_binding_crlf_at_approval` would show it.
- **Component index and `reach-evidence.json`:** hashes match; correctness needs the index tool.

VERDICT: CHANGES_REQUESTED
