# close-r1 review: reachability-evidence at ccb0fd3

**Changes are needed before close.** The claim (C1) that a forged start after a branch rename can't drop local obligations is false; I reproduced a case. Separately, two tests in the committed suite fail at ccb0fd3.

**Files read:** all 18 SHA-256 values in the brief match, and HEAD is `ccb0fd33d3c1`.

**Working tree changed during the review:** at 20:54 another process modified `tests/test_sync.py`. It isn't one of the brief's files, and I didn't touch it. The edit looks like a repair for F2 below. My findings are about the bytes at ccb0fd3.

## 1. Findings

**F1 (blocking, reproduced): after a branch rename, a re-recorded start drops the phase's local obligations.** `skills/commit-checks/scripts/reach_gate.py:106-110` and `133-146`.
- **What's wrong:** the reference that holds the original start record is named from a hash of the branch name plus the file path. After `git branch -m`, that name is free again. So deleting the start file and running `begin` creates a fresh start at the current commit, and nothing objects.
- **Consequence:**
  - Commit the new start file and `phase` exits 0 with the local deletion obligations gone.
  - The cumulative PR check still exits 0, because the deleted code was added during the phase.
  - The phase gate never sees the deletion.
- **Control:** without the rename, the same re-`begin` refuses with "reference already exists". The rename is what opens the gap.
- **How the phase tool reaches it:** `begin` is reached directly from the command line. Through the phase tool it's also reachable by setting `phase_status` back to `not_started`, because advancing from that status calls `begin`.
- **Repro** (disposable repo, same setup as the `project` fixture in `tests/test_reach_gate.py`):
  1. Commit `new.py` on `feature`, then `begin --state start.json`.
  2. `git rm new.py` and commit. `phase` exits 1, with 0 cumulative and 2 local missing.
  3. `git branch -m renamed`, `rm start.json`, `begin`, and commit the new file.
  4. `phase` now exits 0 (0 local obligations), and `pr` exits 0.
- **Suggested direction:** key the reference on the start file's path alone. Or have `begin` refuse when another start reference for the same path records a start that is an ancestor of HEAD.

**F2 (blocks close, reproduced): two tests in the committed suite fail at ccb0fd3.** `tests/test_sync.py:1683-1685` against `examples/components-check.yml:30-37`.
- **What's wrong:** the example workflow now runs the range check inside a multi-line `run: |` block. The test still looks only for single-line `run: … --range` lines and asserts it finds exactly one.
- **Consequence:**
  - `test_example_hook_and_delivered_pr_command_judge_each_commit[phase]` and `[milestone]` fail with `assert 0 == 1`.
  - The full suite, and so the main-branch CI run that the close record triggers, would fail at this commit.
- **Repro:** `git archive ccb0fd3 | tar -x -C $T`, then in `$T` run that test with `uv run --no-project --with pytest python -m pytest`.

## 2. Checked and found true

- **Adoption outcomes:** `reach_gate.py pr --target origin/main` on this branch gives an adoption trial, merge base `56d2434`, 3 obligations, 0 missing, `evidence_ok` true, in 2.9 s. The ids and spans match `phase-3-adoption.json`. All three rows are removed arms with no proved path, and the old span wasn't observed in any of them.
- **Round-two repair for F1:** an edited start refuses, and an edited start committed after a rename refuses ("restore the original begin ref").
- **Committed start bytes:** what's committed in the start file doesn't matter. Only the bytes held by the reference are used.
- **Inconclusive results never discharge a row alone:** in `reach_evidence.orm.json`, a row is satisfied only with a disposition, a static result, an observed replay and coverage. Inconclusive and bounded results reach observed and coverage only after the base and head replays succeed.
- **Growth rows:** coverage needs a trace hit on a changed line or verified metadata.
- **Candidate findings:** advisory dead-code labels never feed the satisfaction rules.
- **Base policy and verifier:**
  - The PR and phase gates use the base's policy and its pinned verifier.
  - A head that relaxes the threshold, or swaps in its own verifier, is ignored.
  - The CI PR job runs the base worktree's runner once the base has a policy.
- **Joint evidence:** one evidence file serves both gates. The local comparison reuses its rows, with `local_removals` swapped in as the declared removals.
- **Round-two F2 and F3:** the trailing-slash destination normalizes. The phase report's head is kept under its own reference, with its tree recorded.
- **Focused tests:** the three reach test files (`test_reach_gate.py`, `test_reach_changes.py`, `test_reach_evidence.py`) ran 60 tests and exited 0.
- **Question sweep:** its rows match what the code does.

## 3. Not checked

- **Full suite and main-branch CI:** the brief assigns these to the driver. I only exported and ran the test behind F2.
- **Historical PRs #78 and #77, and the five pilot witnesses:** I didn't rerun these timings or replays.
- **Plugin copies and component index:** I didn't run the build check or the index check.

## 4. Residuals, not blockers

- **Weak adoption evidence:** all three adoption rows are cleared by the build root's `--check` replay without reaching the changed lines. The plan allows that route for an unrelated root, but the evidence is weak.
- **Workflow protection:** on a pull request the workflow file comes from the PR itself, so branch protection is what guards the required check. The sweep records this.
- **Rebase:** after a rebase, no reference keeps the recorded start commit alive. Garbage collection could eventually remove it, and the phase gate would then refuse.

VERDICT: CHANGES_REQUESTED
