All 74 SHA-256 values in the brief match the files I read. This review is read only: nothing was executed, so every statement below comes from tracing the code and needs a confirming run on `beast-3`.

## Findings

F1. **Hardening, optional, by reading. Not a round 3 regression.** `skills/phase/process-phase/scripts/phase_tool.py:8718-8720` and `:8731-8735` (`roadmap_stage_results`): a bound phase whose `phase_branch` was missing or different at the approval commit cannot pass the evidence check.
- **What is wrong:** the live check needs the current branch to equal `phase_branch` in `STATE.md`, and the anchor check needs the approval commit's `phase_branch` to equal the current one. The plan gate does not check the field, and `branch --set` runs at any status (`:9266-9298`). `wave_registration_only` admits a `phase_branch:` change after approval (`:7486-7497`), and `wave_context` falls back to `base_branch` when the field is absent (`:7978`).
- **Breaking input 1:** `STATE.md` with no `phase_branch` at approval. Left unset, the check returns `select the approved phase branch`. Set afterwards, it returns `missing matching plan approval`.
- **Breaking input 2:** approve and commit, then `branch --set phase/01-other` on that branch and commit. The anchor does not move (same status, same pointer), so the result is the same refusal.
- **Consequence:** `check --objective-evidence` and `complete --phase NN` exit 1 with `NN pending [...]: missing matching plan approval`, which names neither the branch nor a remedy. At `verified` there is no outgoing transition (`:224-231`), so recovery means redoing the tested commit on the approval-time branch.
- **Evidence in the diff:** the parity fixture approved without the field at the baseline and needed `phase_branch: main` added to pass the new check (`devtools/plugin_parity.py:3413`).
- **Why optional:** `orient.md:51` tells the driver to select the branch in Discuss, and `plan.md:369` says "Use the approved branch". Refusing a missing field at the plan gate, or naming the branch in the message, would close it.
- **Reproduce:** in `tests/test_objective_repairs.py::test_r2_binding_context_append[append]`, inside `approve_and_append`, switch to a new `phase/01-…` branch, run `branch --set` for it and commit. Expected: completes or names the branch. Predicted: the refusal above.

## What I checked and found true

- **Round 3 repair 1, reapproval without a committed gap** (`phase_tool.py:8589-8622`). The anchor now restarts on a `plan_approved` commit that follows `implemented` or carries a different plan-set pointer. Histories I walked:
  - `plan_approved` A, `plan_approved` B: anchors on B.
  - `plan_approved` A, `implemented` A, `plan_approved` A or B: anchors on the last.
  - `plan_approved` A, a second `STATE.md` commit with the same status and pointer: stays on the first, so a state edit cannot reset the context prefix.
  - Committed `gaps_found` between approvals: unchanged from round 2.
  - Final pointer swapped back to A: `restore the approved plan-set pointer`.
- **Round 3 repair 2, legacy context.** `check_context_append` is called only on the bound path (`:8737`). Legacy completion still refuses a `dvt-objectives` line in the context (`:8682-8684`) and still checks plans against the catalog.
- **Round 3 repair 3, negative controls.** `test_r2_binding_context_append` now has `rewrite` and `plan` cases with exact messages, the `stale` case asserts the pointer message, and `test_r3_binding_unsupported_observation` covers the milestone plan gate. I traced each to the line that raises it.
- **Legacy approvals need committed history.** `:8707-8708` and `:8618-8621` enforce it; `SKILL.md` Step 6, `plan.md` and `docs/phase.html` state the same rule, including "for the current cycle".
- **Bound appends precede the tested revision.** `tested()` admits only the report, `verification.json` and latest-round files after the tested head (`:2479-2492`). An append committed between the recorded head and the report fails `head must match the full tested commit`.
- **Milestone attestation.** `phase_check` passes `stages` for `milestone-phase/3` only (`phase_verification.py:610-616`). `inspect` runs it after the delta check and requires the report in `proof` (`:533-539`), so its digest enters the attestation.
- **Milestone replay.** `replay` inspects the parent and requires `proof.keys() <= citations` (`:584-586`). `completion()` then compares every cited file with the record revision (`milestone_state.py:1100-1103`).
- **Roadmap completion.** `cmd_complete` calls `objective_evidence(completing=True)` at `phase_tool.py:9524`, before the deferral ledger and optional verification. With a selection, `roadmap_selection` runs the same check inside `inspect` (`phase_verification.py:781`).
- **Both installations.** The three scripts, `rules_check.py` and the rule pack have identical hashes in `skills/`, `plugins/dvtm` and `plugins/dvtp`. `phase_tool.sha256`, the `gnd-decisions.json` evaluator and `documents.json` match the files. `PLUGIN_VERSION` stays 0.3.20.
- **GND-first.** `evidence_sufficient` is unchanged since round 2 and is consumed through `judge_phase_facts`. The anchor walk reads history in Python and overrides no model verdict; style.
- **Trust boundary.** Report commands are never executed. A hand-committed `STATE.md` could already move the anchor before round 3 by committing `gaps_found`, so the repair adds no new forgery path. `check_objectives` still re-judges the plans at the evidence revision (`:8740`).
- **Cases 1 to 5.** `test_stage_evidence` runs real barrier workers and exercises each named variation in the four combinations. The one gap is that a simulation labelled `live` passes, which the documents state.
- **Matchers tried by reading:**
  - Anchor walk with a phase switch between two same-pointer approvals: stays on the first.
  - Anchor walk with a deleted `STATE.md` commit: skipped.
  - Anchor walk with a legacy-to-bound migration in one commit: resets, because the added `dvt-proof` changes the pointer.
  - Context prefix check with a prepended line: refused. With an approved blob lacking a final newline plus an append: accepted.
  - Plan hash fallback with an LF blob and a CRLF catalog hash: accepted. With an edited plan: `changed approved plan NAME`.
  - Round file allow-list in `tested()` against the files `Verification.review_round` reads: the same seven names.

## What I could not check

- **Any execution.** The brief forbids tests, builds and temporary files, so F1 and every trace above are predictions.
- **Retained evidence for the repairs.** The round 3 ledger says all three were reproduced and names tests, but the range holds no gate output and `evidence/phase-2` does not exist. The repair commit landed minutes before this round started.
- **Failing-first reproduction** on the prior implementation (spec §8): no artifact shows it.
- **Verification-only correction commits.** `tested()` admits repeated `verification.json` commits (`:2488`), but no test produces one. `test_verified_native_record_blocks` was switched from a second commit to `--amend` in this range, and I could not tell from reading why.
- **Same-pointer reapproval after an uncommitted gap on a bound phase.** The anchor stays on the first approval, so a context rewritten during that gap would be refused. I did not establish that a gap cycle without a plan change occurs in practice.
- **Selected verification with wave notes.** `roadmap_selection` pins `context_sha256` (`phase_verification.py:763`, present at the baseline). I did not trace whether an append admitted by `plan.md` survives that pin.
- **GND behaviour.** Whether the pinned GND judges the `any_of` branch as intended depends on the pack examples being run.
- **Component index and `reach-evidence.json`:** hashes match; correctness needs the index tool.

VERDICT: APPROVE
