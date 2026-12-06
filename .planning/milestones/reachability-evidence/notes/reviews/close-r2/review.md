# close-r2 review: reachability-evidence at 3c77ac8

**Approve.** The two blockers from close-r1 are fixed. Both new tests failed when I removed the branch-name fix, and I couldn't break the repaired begin with any rename or hand-off sequence I tried. I found three hardening issues and nothing blocking.

**Files read:** all nine SHA-256 values in the brief match, and HEAD is `3c77ac8b3763`. I worked only in throwaway copies outside the repository.

## 1. Findings

**F1 (hardening): the new "already has a recorded start" check is never tested on its own.** `skills/commit-checks/scripts/reach_gate.py:138-140`, with the tests at `tests/test_reach_gate.py:81-86` and `:229-231`.
- **What's wrong:** both new test assertions only check that begin exits non-zero. In both tests the start ref still exists, so `update-ref` with the all-zero old value refuses before the new check matters.
- **Consequence:** if someone later deletes lines 138-140, the suite stays green. Yet those lines are the only protection in a hand-off clone, which doesn't fetch `refs/devtools/*`. With them, a clone that deletes the start file and re-runs begin is refused ("this phase already has a recorded start"). Without them, nothing stops a fresh start there.
- **Repro:** in an exported copy, replace the `if git(repo,"log",…)` condition with `if False`. Then run `pytest tests/test_reach_gate.py -k "local_deletion or recorded_start"`: 2 passed.
- **Fix:** add a test that runs begin in a clone with no ref, or after `git update-ref -d`, and asserts the refusal message.

**F2 (hardening): restarting a phase on a fresh branch fails with a raw git error.** `reach_gate.py:106-109` and `:145`.
- **What's wrong:** the ref is now keyed on the start file's path alone. If phase work on one branch is abandoned and the phase is restarted on a new branch from `main`, the old ref blocks the new begin.
- **Consequence:** begin exits 2 with `git update-ref: fatal: … cannot lock ref 'refs/devtools/reach-start/<hash>': reference already exists`. The refusal itself is the safe choice. But the message doesn't say what to do, and `skills/phase/process-phase/SKILL.md:25` doesn't say how the owner clears the old ref.
- **Repro:** I ran it in a scratch repo: `git switch -c retry main`, then `reach_gate.py begin --target main --state start.json`.

**F3 (completeness): the base-worktree branch of the delivered workflow is never executed.** `examples/components-check.yml:33-36`, tested by `tests/test_sync.py:1684-1688`.
- **What's wrong:** the example adopters have no `.devtools/reachability.json`, so the `git cat-file -e` check is always false.
- **Consequence:** the `git worktree add "$RUNNER_TEMP/reach-base"` path and the base runner never run in any test. The only coverage is a string match at `tests/test_ci_local.py:44`. A break there (wrong path, a failed worktree add under `bash -e`) would first show up in an adopter's CI.
- **Fix:** add a case where the adopter has a policy committed at the merge base.

## 2. Checked and found true

- **Re-begin after a rename (C1):** after `branch -m`, deleting the start file and re-running begin exits 2. That held in three cases:
  - The start file was committed: the history check refuses.
  - The start file was never committed: the existing ref refuses.
  - A hand-off clone with no ref: the history check refuses.
- **Through the phase tool:** it uses the fixed path `phase_dir/NN-REACH-START.json` (`phase_tool.py:3512`), so a fresh start can't be made under a different file name.
- **Restored original keeps the local obligations:** the phase gate exits 1 with `deleted_module` and `deleted_definition` in its local obligations. `phase_start` is still the original start, the cumulative PR check stays ok, and the phase exits 0 only once evidence is added (test at `:87-95`).
- **Edited start after a rename:** still refuses with "restore the original anchor".
- **The tests catch the old bug:** with `anchor_ref` put back to branch-plus-path keying, both tests fail.
- **Delivered workflows (F2 from close-r1):** both `phase` and `milestone` now run the real multi-line `run: |` block through `bash -e`, with the PR environment set. The good history exits 0, and the bad intermediate commit exits 1 naming the module.
- **Ref naming:** git's error is turned into a `ValueError`, so every refusal exits 2 with no traceback. Refs under `refs/devtools/` are shared across worktrees, and the paths for different phases don't collide.
- **Focused tests:** `test_reach_gate`, `test_reach_changes`, `test_reach_evidence` and the two workflow test cases: 62 passed, exit 0.

## 3. Not checked

- **Full suite, main-only matrix and `build_plugins.py --check`:** the brief assigns these to the driver.
- **`close-adoption.json` and `close-sweep.md`:** I only confirmed their hashes and didn't recompute their contents.
- **Unchanged parts of close-r1:** taken as historical evidence, as the brief says.
- **Rebase garbage-collection residual:** still open, as close-r1 recorded.

VERDICT: APPROVE
