All 55 SHA-256 values in the brief match the files I read. This review is read only: nothing was executed, so every finding below is derived by tracing the code and each needs a confirming run on `beast-3`.

## Findings

F1. **Blocking.** `skills/phase/process-phase/scripts/phase_tool.py:2386-2389` (`StageSnapshot.read`) refuses v3 attestation on a CRLF checkout that the existing reader accepts.
- **What is wrong:** it re-implements `Checkout.read` with an exact `path.read_bytes() == data` comparison. `Checkout.read` accepts the exact LF to CRLF expansion through `crlf_checkout` (`milestone_state.py:407-429`).
- **Consequence:** `Milestone.stage_results` reads the plan through the new reader first when live (`milestone_state.py:1354`). On a `core.autocrlf=true` or `eol=crlf` checkout, `milestone attest` and `check --objective-evidence` refuse with `EVIDENCE … index or worktree bytes differ from committed <plan>`. New starts must be `milestone-phase/3`, so such a checkout can no longer attest any new phase. A v3 roadmap phase hits the same refusal on `STATE.md`.
- **Reproduce:** `tests/test_tools.py::test_progress_r1_crlf` (lines 8502-8530, untouched by this diff). Its fixture is v3 (`native_progress` uses `objectives=True`), it re-checks out the planning folder with CRLF, then attests. Expected: attestation succeeds as at `a8f0900e`. Predicted: the `EVIDENCE` refusal above.

F2. **Blocking.** `phase_tool.py:8558-8564` (`roadmap_stage_results`, legacy exemption) refuses a legacy roadmap phase whose plan-set pointer changed after its first committed approval.
- **What is wrong:** the exemption requires `pointer(first) == pointer(approval[1]) == pointer(committed) == ident`. A gap cycle approved before the upgrade writes a new `dedup_plan_sets` id (`phase_tool.py:8972-8976`), so `first` and the current pointer differ.
- **Consequence:** `complete --phase NN` exits 1 with `EVIDENCE NN objective evidence: NN: restore the approved objective binding`, though no binding ever existed. The same branch runs on replay (`head is not None`), so `evidence-check` on an already completed legacy phase with a selection fails too. The spec says "Preserve legacy completions" and `docs/phase.html` says "Previously approved legacy sets may finish".
- **Reproduce:** with the baseline plugin, take a roadmap phase with no `dvt-objectives` through committed states `plan_approved` (set A), `gaps_found`, `plan_approved` (set B with a changed gap plan), `implemented`, `verified`. Then run `complete` with this build. Expected: completes as legacy. Predicted: the refusal above.
- **Tests:** none covers a legacy history with a changed plan set.

F3. **Hardening.** `phase_tool.py:2457-2463` (`StageSnapshot.results`) checks cleanliness through `_exposure_git`, whose environment drops `HOME` and nulls global config (`phase_tool.py:6409`).
- **What is wrong:** the existing `clean(db)` (`phase_verification.py:110-114`) runs the same `git status` with the user's environment. Two checks of one invariant now disagree on files ignored only by a global excludes file.
- **Consequence:** with a globally ignored `.DS_Store` or editor file in the tree, `git status` and `clean(db)` report clean, but attestation, the standalone check and roadmap `complete` refuse with `dirty worktree, index or changed evidence commit`. The message names no path. This repository's `.gitignore` has no `.DS_Store` entry.
- **Reproduce:** valid v3 evidence commit, a global `core.excludesFile` ignoring `*.tmp`, create `x.tmp`, run `check --objective-evidence`.

F4. **Hardening.** `skills/phase/process-phase/SKILL.md:473` (generated at `plugins/*/skills/process-roadmap-phase/SKILL.md:485`) tells the agent to run the objective check at Step 6 unconditionally.
- **What is wrong:** Step 5 and the milestone skill are conditional ("For active objectives", "For active v3 work"). Step 6 is not. On a legacy phase the standalone check skips the exemption (`completing` is false, `phase_tool.py:8558`) and reaches `objective_source` at line 8592.
- **Consequence:** exit 1 with `bind exactly one unfenced dvt-objectives declaration`, followed by "Keep missing outcomes pending", for a phase that `complete` would accept.
- **Related:** legacy `complete` now also needs the `verified` `STATE.md` committed. The diff had to add `commit(project)` to two existing legacy tests (`tests/test_tools.py:1174`, `:1212`), and no legacy instruction says so.

F5. **Hardening (code fitted to its examples).** `phase_tool.py:8606` lists plans with `name.startswith(nn + "-") and name.endswith("-PLAN.md")`, a second matcher beside the `nn + "-*-PLAN.md"` glob used at approval (lines 8496, 3562) and at line 8608.
- **Breaking input:** a tracked `01-PLAN.md` in the phase folder. The string test accepts it because one hyphen serves both ends; the glob does not.
- **Consequence:** approval succeeds and binds a set without it. Completion then refuses with `changed plan inventory` live, or `changed approved plan set` on replay. It should have ignored the file as approval did.

F6. **Completeness, non-blocking.** `phase_tool.py:2289-2300` records `positive-overlap` as observed when a self-reported `constraint` links two serial items.
- **What is wrong:** the decision that a dependency substitutes for the requested overlap is made in Python, outside the `evidence_sufficient` model, so a changed model cannot govern it.
- **Consequence:** `data.outcomes` and the attestation show a serial `comparisons` run exactly like a real overlap, with no marker that the constraint route was used. `test_stage_evidence` accepts this for an outcome whose clause is "Parallelize comparisons".
- **Gap against case 4:** no control shows "an actual change to requested behavior remains pending". Phase 3 owns the ruling, but phase 2 leaves nothing for it to key on.

## What I checked and found true

- **Milestone attestation:** `phase_check` passes `stages` for v3 only. `Verification.inspect` calls it after the review and delta checks, and the report digest enters `proof` and the attestation.
- **Milestone replay:** `completion()` passes the state at the record revision, replay inspects the parent non-live, and `proof.keys() <= citations` forces the report to be cited. A changed report is caught as `changed phase evidence`.
- **Roadmap completion:** `cmd_complete` calls `objective_evidence(completing=True)` at line 9407, before the deferral ledger and before `roadmap_verification`. The only writers of `completed_phases` are in `cmd_complete`. A deleted selection is still caught by the existing history check.
- **Both installations:** the three scripts, `rules_check.py` and the rule pack carry identical hashes across `skills/`, `plugins/dvtm` and `plugins/dvtp`. Skill links to `plan.md#record-objective-results` resolve in both.
- **Decision owner:** `evidence_sufficient` in `phase-prerequisite-rules.json`, consumed through `judge_phase_facts`. Deleting the rule is refused (`rules_check.py:1221`), and extra recorded bindings are refused (line 1204).
- **Bindings:** report `head` equals the tested commit, `objectives_sha256` equals the approved line, row `phase`, `kind`, `path` and `command` equal the proof, and the implementation blob is unchanged from tested head to evidence commit. Only the report, `verification.json` and latest-round files may follow the tested head.
- **Readers:** the report and `verification.json` go through `json.loads` with the duplicate-key hook; commands in a report are never executed. The Git readers in `StageSnapshot.read` and `tested` split NUL-delimited output, with no pattern over rendered text.
- **Matchers tried by reading:**
  - Commit-id and digest patterns are whole-token `fullmatch`.
  - `stage_dependency` with three items is refused, as documented.
  - The borrowed-trace check needs an item identical in every field, so a renamed `work` passes. That is within the accepted manual-report boundary.
  - The plan-name filter with `01-PLAN.md` is the F5 item.
- **`Verification.read` change:** historical reads now use `literal_path` instead of `safe`. Bytes come from Git and cited evidence is still read through `db.read`, so I found no weakening.
- **Version:** `devtools/PLUGIN_VERSION` is 0.3.20 from phase 1, as the spec directs.

## What I could not check

- **Any execution.** The brief forbids tests, builds and temporary files here, so the four findings with a reproduction are predictions, not observations.
- **`test_stage_evidence` and the parity cells.** I read them but saw no run output; `evidence/phase-2` does not exist yet.
- **Failing-first reproduction** on the prior implementation (spec §8): no artifact in the diff shows it.
- **Component index and `reach-evidence.json`:** hashes match the brief; correctness needs the index tool.
- **Plan-approval commit ordering.** The strict roadmap path needs a commit whose `STATE.md` is at `plan_approved` (line 8598). I did not establish whether an existing gate forces that commit before `implemented`.
- **No-selection roadmap completion** leaves no attestation, so a report edited afterwards is not detected. I did not determine whether phase 3 is meant to cover this.

VERDICT: CHANGES_REQUESTED
