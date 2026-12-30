All 62 SHA-256 values in the brief match the files I read. This review is read only: nothing was executed, so every finding is derived by tracing the code and needs a confirming run on `beast-3`.

## Findings

F1. **Blocking.** `skills/phase/process-phase/scripts/phase_tool.py:8625-8628`, reached from `check_legacy_stage` at `:8647`: legacy completion of a phase with a plan set refuses once `NN-CONTEXT.md` changes after the approval commit.
- **What is wrong:** the round 1 legacy-gap repair reuses `roadmap_stage_plans` for legacy work. That function requires an empty `git diff` from the approval commit to `HEAD` over the context, the manifest and every plan. The released protocol admits append-only edits to `NN-CONTEXT.md` between waves (`references/implement.md:98`, `wave_planning_appends` at `phase_tool.py:7706`, identical in `plugins-v0.3.19`).
- **Consequence:** `complete --phase NN` exits 1 with `EVIDENCE NN objective evidence: NN: changed approved plans or context` for a legacy phase that did only what `wave-start` admits. At `a8f0900e` it completed. The spec says "Preserve legacy completions".
- **Same anchor, other inputs:** the check also assumes `STATE.md`, the manifest and the plans landed in one approval commit. A manifest committed one commit after the `plan_approved` state gives the same refusal.
- **Bound phases:** the strict path has the same rule at `:8703`. `references/plan.md:368` says to preserve the context, but `implement.md:98` still invites appends, so a bound phase is refused only at `complete`, after every wave is accepted.
- **Reproduce:** in `tests/test_objective_repairs.py::test_legacy_gap_completion` (`:626`, non-stale case), append one line to `01-CONTEXT.md` and commit it after the second `approve_scan`. Expected: completes. Predicted: the refusal above.
- **Tests:** the regression test never touches the context after approval.

F2. **Blocking if a run confirms it.** `phase_tool.py:8629-8636` against `:9050`: the roadmap CRLF repair covers only a re-checkout after approval.
- **What is wrong:** plan approval writes the plan-set catalog from worktree bytes (`(pl.root/name).read_bytes()` at `:9050`). `roadmap_stage_plans` hashes the committed blobs returned by `StageSnapshot.read` and requires `catalog == expected`. On a checkout whose plans were already CRLF at approval the two never agree.
- **Consequence:** `complete` and `check --objective-evidence` refuse with `changed approved plan set`. This hits bound phases and, through `check_legacy_stage`, legacy phases with a plan set that completed at the baseline. The existing wave reader is consistent on such a checkout: `wave_layout` compares worktree bytes with the catalog (`:7100`).
- **Reproduce:** in `test_roadmap_evidence_crlf` (`:563`), set `core.autocrlf=true` and re-check out both plans before `approve`, not after. Expected: the check exits 0. Predicted: the refusal above.
- **Caveat:** I did not establish that every approval gate accepts a CRLF worktree. The plan-review reader takes a `crlf` argument, which suggests it does.
- **Related wording (style):** `references/plan.md:365` still says to keep the worktree identical to Git "including line endings", which the repaired reader no longer requires.

F3. **Hardening.** `phase_tool.py:8674-8680`: a legacy completion now needs a committed `STATE.md` in an approved status, and the shipped text says otherwise.
- **What is wrong:** the exemption needs `legacy` from `roadmap_objective_history`, which is true only if a committed `STATE.md` showed the phase active. Otherwise the code falls into the strict path and reads `STATE.md` through the live reader.
- **Consequence:** with `verified` only in the worktree, `complete` exits 1 with `index or worktree bytes differ from committed .planning/STATE.md`. With an untracked `STATE.md` it says `commit or restore`. Related legacy refusals say `restore the approved objective binding` for a phase that never had one.
- **Evidence in the diff:** three existing tests needed an added commit to keep passing (`tests/test_tools.py:1174`, `:1212`, `:7446`).
- **Contradiction:** `SKILL.md:474`, `docs/phase.html:870-871` and `references/plan.md:352-353` say legacy work "follows its original completion protocol". The 0.3.19 protocol commits the bookkeeping after `complete`.
- **Second decision owner:** `check_wave_objectives` (`:8729-8734`) already decides "legacy may finish" with `saved is None and legacy`. Completion now decides it again with stricter conditions.
- **Round 1 link:** the round 1 review raised this under its instructions item; the repair changed only Step 6.

F4. **Hardening.** `phase_tool.py:2332-2333` against `:2138-2155`: approval accepts observation lists that the evidence check can never satisfy.
- **What is wrong:** the plan gate judges minima, so every required observation must be present and every declared one mirrored in the proof. The new evidence check demands exact sets.
- **Breaking input 1:** an outcome with the seven overlap observations plus `"latency"`, mirrored in its proof row. Approval accepts it. The evidence check returns `expected exactly these observations` on every run. A roadmap declaration is fixed byte for byte, so the phase cannot finish.
- **Breaking input 2:** `dependency-allowed` in the `dvt-proof` row only. Approval accepts it, since nothing checks proof extras. The evidence check refuses until a gap cycle or amendment.
- **Should be:** the same refusal at the plan gate, which the "Consistent minima" obligation in the spec points at.

## What I checked and found true

- **Milestone attestation:** `phase_check` passes `stages` for `milestone-phase/3` only. `Verification.inspect` runs it after the review and delta checks (`phase_verification.py:533-539`). The report is read through `Verification.read`, so its digest enters `proof` and the attestation.
- **Milestone replay:** `completion()` passes the state at the record revision. Replay inspects the parent non-live, requires `proof.keys() <= citations`, and a later edit is caught as `changed phase evidence`.
- **Roadmap completion:** `cmd_complete` calls `objective_evidence(completing=True)` at `:9489`, before the deferral ledger and before optional verification. With a selection, `roadmap_selection` runs the check again inside `inspect`, and `roadmap_replay` inspects the parent.
- **Both installations:** the three scripts, `rules_check.py` and the rule pack have identical hashes in `skills/`, `plugins/dvtm` and `plugins/dvtp`. `phase_tool.sha256` holds the current tool hash, `gnd-decisions.json` names the current evaluator hash, and `documents.json` and `CASE_SHA256` match the files.
- **Round 1 dispositions, by reading:**
  - CRLF: `StageSnapshot.read` now accepts the exact expansion through the shared `_crlf_checkout`, and `Checkout.crlf_checkout` delegates to it with the same lazy-global pattern as `_declaration_lines`. Milestone digests come from committed bytes on both sides, so that workflow is consistent. The roadmap gap is F2.
  - Legacy gap approvals: a committed `plan_approved`, `gaps_found`, `plan_approved` history now anchors on the second approval, and a stale pointer is refused. The gaps are F1 and F3.
  - Global ignores: `git status` now runs with the user's configuration, as `clean(db)` does.
  - Instructions: Step 6, `plan.md` and `docs/phase.html` limit the standalone check to bound work.
  - Filename selection: live glob and `fnmatchcase` use one pattern and agree with `phase_plans` at approval.
  - Dependency alternatives: the decision is in `evidence_sufficient` as `any_of`. `positive-overlap` is no longer set by a constraint, `data.constrained` reports the route, and the tests include a changed model and an unpermitted input.
- **GND-first:** the owner is `evidence_sufficient` in `phase-prerequisite-rules.json`, consumed through `judge_phase_facts`. `rules_check.py:1208-1211` restricts dependency bindings to the literal `positive-overlap` outside the pack; no public input reaches another value, so this is style.
- **Trust boundary:** commands in a report are never executed. Report and `verification.json` go through `json.loads` with the duplicate-key hook and a NaN check. A simulation labelled `live` passes, which the documents state.
- **Matchers tried by reading:**
  - Plan selector with `01-PLAN.md`: excluded by both sides.
  - Plan selector with `01-02-plan.md`: excluded by both on POSIX. On Windows `Path.glob` ignores case and `fnmatchcase` does not, so they would differ. Style here.
  - Folder selector `startswith(nn + "-")` with `01.1-x` for phase `01`: excluded, as with the glob.
  - `stage_dependency` with a three-item chain: refused, as documented.
  - Borrowed-trace check: needs an item identical in every field, so one changed reading passes. Within the accepted manual-report boundary.
  - Git readers (`ls-tree -z`, `ls-files --stage -z`, `diff-tree -z`, `check-attr -z`): exact bytes or NUL splits, no pattern over rendered text.
  - `plugin_parity.py` reads the refusal by `message.endswith(detail)`: a test harness over its own message. Style.
- **`Verification.read`:** historical reads use `literal_path` and Git objects; live reads still go through `db.read` and `safe`.
- **Version:** `devtools/PLUGIN_VERSION` stays 0.3.20, as the spec directs.

## What I could not check

- **Any execution.** The brief forbids tests, builds and temporary files, so F1 to F4 are predictions.
- **Retained evidence for the repairs.** The ledger says all six were reproduced and names tests, but the range holds no gate output and `evidence/phase-2` does not exist. Spec §8 also asks for a failing-first reproduction on the prior implementation; no artifact shows it.
- **GND behaviour.** Whether the pinned GND judges `exists` with two atoms inside `any_of` as intended depends on the pack examples being run.
- **Uncommitted `gaps_found`.** If a gap cycle commits only its second approval, the anchor stays on the first approval and both paths refuse. `references/plan.md:347` tells the driver to commit the planning state, so I did not class it.
- **Selection commands.** A roadmap selection that omits a proof command is refused only at completion. `plan.md` says to include them; I did not check for an earlier gate.
- **Parity "live" control.** `fixture_stage_evidence` uses synthetic observations labelled live. The real workers run in `test_stage_evidence`; I could not confirm that satisfies "live and negative installed parity controls".
- **Component index and `reach-evidence.json`:** hashes match; correctness needs the index tool.

VERDICT: CHANGES_REQUESTED
