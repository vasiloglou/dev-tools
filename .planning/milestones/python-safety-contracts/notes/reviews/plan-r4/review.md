All three SHA-256 values match the brief. The milestone folder is untracked, so commit `314499028d90` names the checkout, not these bytes; the drafts are identified by their digests, as plan line 3 says.

**Summary:** the three plan-r3 findings are resolved in substance. Four small issues remain. Each can be settled in the phase-3 or phase-4 spec, or with a one-line edit at the gate. None blocks approval.

## 1. Findings

**F1. A changed fixture in C3 still has two possible exit codes, and a weakening made through collection config could still exit 2.** Hardening. Plan lines 38, 42 and 61.
- **What is wrong:**
  - Line 38 settles plan-r3 F1 for test files. The base-pinned case, fixtures and collection controls run against the candidate. A candidate-only skip or fixture edit counts as an unapproved weakening, which exits 1 even when the base-pinned case passes.
  - Line 42 keeps two sentences that apply to the same event. "Changed fixtures invalidate old evidence. A fresh successful run exits 0 when the accepted inputs still apply" points to 0. "An unapproved change to an accepted fixture … exits 1 when the verifier can establish the change" points to 1.
  - C3 (line 61) asks only for "the respective outcomes in §2" for a "changed fixture". It doesn't say whether that means a candidate edit (exit 1) or a base-side change, such as a rebase, that makes old evidence stale (rerun, exit 0).
  - Nothing says what happens when the verifier *cannot* establish the change.
  - "Collection controls" is not defined. Suppose the candidate's `pyproject.toml` or `pytest.ini` deselects the case (for example `addopts = -k "not receipt"`) and that file is not base-pinned. The base-pinned case is then uncollected, which exits 2. It is also a weakening, which exits 1. Line 42 says that when both occur the result is 2. C4 (line 62) expects 1 for an "attempted test weakening".
- **Consequence:** Two phase-3 implementations could return 0 and 1 for the C3 "changed fixture" control. A phase-4 config-level skip could return 2 where C4 expects 1.
- **Fix:** In the phase-3 spec, split C3's control into a candidate fixture edit (1) and a base-side fixture change (rerun, 0). List which configuration files count as base-pinned collection controls.
- **Reproduce:** By reading only.

**F2. "Only evidence" leaves the forged-checkpoint gap partly open, and C4 omits the control.** Hardening. Plan lines 39, 62, 96 and 107.
- **What is wrong:**
  - Line 39 says the verifier reruns selected cases "when that checkpoint is the only evidence".
  - Taken literally, a second artifact written on the candidate branch would make the checkpoint no longer the only evidence, and the case could then be inherited. That artifact could be a phase record citing the checkpoint, or a second checkpoint.
  - The plan never says which evidence the verifier may trust instead. Examples would be a result reachable from the protected target branch, or one produced by the trusted runner.
  - §10 row 3 (line 107) still allows inheritance "only with unchanged effective inputs" and says nothing about who produced the evidence. The existing rule (`skills/milestone/process-phase/references/verification-selection.md:107-110`) checks only inputs and digests.
  - The forged-checkpoint control (plant a passing checkpoint over a failing case, expect a rerun and exit 1) appears in §9 row 4 (line 96) but not in completion criterion C4 (line 62).
- **Consequence:** A phase-4 verifier could follow the wording and still inherit a forged pass, as long as the candidate commits a second candidate-written artifact. It would meet C4 as written, because C4 doesn't name the control.
- **Fix:** Reword line 39 to "rerun unless the evidence comes from the protected target branch or the trusted runner". Add the planted-checkpoint control to C4.
- **Reproduce:** By reading only.

**F3. The report-ref case expects exit 2, while the checkpoint rule expects a rerun.** Completeness. Plan lines 39 and 96; spec line 48.
- **What is wrong:**
  - A candidate-written checkpoint that is the only evidence leads to a rerun, and the exit then follows the rerun's result.
  - A phase report ref advanced before a failed file publication must instead exit 2 "when it is the only evidence for a selected case".
  - The ref (`skills/commit-checks/scripts/reach_gate.py:215-218`) points at the head commit and carries no result bytes. A verifier that can rerun the case could reach 0 or 1, as it does in the checkpoint case.
  - The plan doesn't say why this case must be unverified instead of rerun.
- **Consequence:** A phase-4 implementer has to choose between 2 and the rerun's result for the same kind of situation: local evidence that can't be trusted.
- **Fix:** In the phase-4 spec, either state that this case reruns like a checkpoint, or say why a rerun isn't possible.
- **Reproduce:** By reading only.

**F4 (style). The provenance lines cite only plan-r2.** Plan line 3 and spec line 7.
- Both say the drafts were revised after plan-r2. Neither mentions the plan-r3 repairs that produced the current digests.
- No observable consequence beyond an incomplete audit trail. The plan-r3 ledger does record the digests.

## 2. What I checked and found true

**Plan-r3 F1 (skip or fixture edit: exit 1 or 2).** Resolved for test-file edits.
- Line 38 now separates two things: running the base-pinned case, and a policy check on candidate edits to the accepted test and its inputs.
- A candidate skip alone is a weakening that exits 1, even when the base-pinned case passes. A base-pinned case that is skipped, uncollected or broken is unverified and exits 2.
- Line 42's "if both occur, return 2" no longer catches a plain skip in a test file, so C4's exit 1 can be met. The leftover cases are in F1.

**Plan-r3 F2 (forged checkpoint).** Resolved in substance.
- Line 39 requires a rerun "even when its recorded input digests match".
- §9 row 4 adds a known-failing case with a planted passing checkpoint, which must exit 1.
- The wording gaps are in F2.

**Plan-r3 F3 (baseline cases).** Resolved.
- Spec line 73 runs S1, S2, R1 and each R2 variant separately, by node ID. Each run must collect exactly one case and fail it on the pre-fix source, for a stated reason.
- It also requires proof that each R2 injection fired on both revisions, and that the healthy controls stay green on both.
- The baseline is kept in `notes/phase-1-baseline.md`.

**The stated reasons hold against the code** (checked by reading):
- `sync.read_json` (`devtools/sync.py:205-206`) calls `read_text(encoding="utf-8")` and then `json.loads`.
- `main` (`sync.py:1493`, handler at line 1539) catches only `SyncError`.
- So S1 exits 1 with a `JSONDecodeError` traceback, and S2 exits 1 with a `UnicodeDecodeError` traceback.
- In `reach_gate.main`, the temporary file is created with `delete=False` in the destination's parent directory.
  - A failed `os.replace` raises `OSError`, which is caught: exit 2, temporary file left behind (R1 and the first R2 variant).
  - An `OSError` or `TypeError` raised during `json.dump` is also caught: exit 2, temporary file left behind (the second R2 variant).
- The required red reasons are therefore reachable.

**Other checks:**
- Every relative link in the three files resolves. The `#gates` and `#standing-design-rules` anchors exist (`.devtools/project.md:57` and `:92`).
- `e8a08fc66fcb…` is a commit in this repository.
- The spec cites the plan at its current digest, `85cd7e9d…`.
- The review budget in plan §8 still holds. r2 was the completed review, r3 reviewed the repaired draft, and this round is the one focused follow-up the budget allows.
- The rest of the plan is unchanged in structure, and the plan-r2 resolutions recorded by plan-r3 still stand: protected one-time grants, partitioned C2 thresholds, and the C5 liveness and retention thresholds.

## 3. What I could not check

- **Phase 1 cases:** I didn't run S1–S4 or R1–R4. This session runs in plan mode, so I took no actions that create files, temporary fixtures included. The red reasons above come from reading the code.
- **Phases 2–5:** their commands don't exist yet, so I checked them by reading only.
- **Full test suite:** I didn't run it.

VERDICT: APPROVE
