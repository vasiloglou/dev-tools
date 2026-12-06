# Review phase-3-r2: phase 3 diff, `d61c575` plus the uncommitted changes

**Overall:** the case that blocked in r1 is fixed: a phase that introduces the policy now completes. But C1's second sentence is false in one setting (F1), and I found one legal configuration that stops the automatic phase start (F2). I'm asking for changes; neither finding is a defect in the normal path.

All 46 SHA-256 values in the brief match the files on disk.

## 1. Findings

**F1: an altered anchor is accepted once the branch name changes.** Class: hardening. This makes C1 partly false.
- **Where:** `skills/commit-checks/scripts/reach_gate.py:106-124` (`anchor_ref` and `checked_anchor`).
- **What is wrong:** the anchor's protecting ref is named from a hash of the current branch name and the anchor path. The ref also exists only in the local repository. If the ref is not found, the code trusts the first commit that added the anchor file as the original. So an anchor edited before its first commit is accepted in any of these cases:
  - the branch is renamed;
  - the work is checked out on another clone or machine (a hand-off or takeover, where `refs/devtools/*` is not pushed);
  - HEAD is detached.
- **What you would see:** with an established policy, the phase-local deletion obligations disappear and the phase gate exits 0.
- **Reproduced:**
  1. Policy on `main`. On `feature`, commit `new.py`, then run `begin`, then commit the deletion of `new.py`.
  2. `phase` exits 1 with 2 missing local rows.
  3. Edit the anchor's `start` to point at HEAD. `phase` exits 2 ("differs from its recorded begin"), which is correct.
  4. Commit the edited anchor and run `git branch -m feature phase-01`. `phase` now exits 0 with `local.obligations: []`.
  5. Rename the branch back and it exits 2 again.

  The cumulative PR check does not catch this, because `new.py` is not in the merge base.

**F2: a sync `dest` ending in `/` stops the automatic begin.** Class: hardening.
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:3530-3535`.
- **What is wrong:** `devtools/sync.py:162` accepts `dest = "tools/commit-checks/"` and strips the trailing `/`. `phase_tool` instead concatenates `dest + "/scripts/reach_gate.py"`, giving a double slash.
  - `git ls-tree` tolerates the double slash, so the unit is found.
  - `git show base:tools/commit-checks//scripts/reach_gate.py` rejects it.
- **What you would see:** in a project with an enabled policy at its base, `advance` out of not_started fails with `REACH_EVIDENCE: missing trusted base component reach_gate.py`. The same project with `dest = "tools/commit-checks"` advances and exits 0. `reach_gate.blob` is not affected because it normalises the path with `Path`.
- **Reproduced:** in a temporary project, with both forms of `dest`.

**F3: the kept report names a commit that never lands.** Class: completeness.
- **Where:** `reach_gate.py:60-66` and `phase_tool.py:3545`.
- **What is wrong:** when staged changes exist at `complete`, which is the normal case before the phase commit, `head` is a throwaway `commit-tree` object with a timestamp. It is not an ancestor of the commit that later lands, git will eventually garbage-collect it, and the report does not record its tree. The F4 disposition says the code verifies "the recorded head". That is only shown when the staged tree equals HEAD (`test_reach_gate.py:137`), and nothing checks the report afterwards.
- **Reproduced (E1):** the report's head `00255b8…` is not an ancestor of HEAD, either before or after the phase commit.

**F4: misleading recovery text.** Class: style.
- When the anchor is missing, the message says "reconstruct begin with the original phase and target SHAs". It does not name `begin --head <start>`, which does work (E2b below).
- `phase_tool`'s hint on every anchor refusal is "supply revision-bound evidence", which points at the wrong fix.

## 2. What I checked and found true

- **C1, first half:** a phase that starts without a policy records no anchor. When it then adds the policy and stages it without committing, `complete` exits 0 with `status: adoption-trial`, `evidence_ok: false`, and local status "policy introduced during phase; no prior baseline". No anchor is invented. The committed variant passes too (`test_adoption_without_preexisting_phase_anchor`).
- **Missing and altered anchors on the original branch:** both refuse with exit 2.
- **Upstream turns the policy on mid-phase (E2):** `complete` refuses, as P2 requires. Recovery with `begin --head <original start>` followed by `complete` exits 0.
- **Base-pinned coordinator:** `phase_tool` runs `reach_gate`, `reach_changes` and `check` from the policy base, and `reach_gate` takes the verifier and worker from the base. Replacing the working copy of `reach_gate.py` still refuses. `gates.yml` and the example workflow run the base worktree's `check.py`, which calls the gate next to it with `cwd` set to the PR checkout.
- **Staging:** unstaged or untracked `.py` files, policy files and evidence files under `runtime_inputs` are refused by name. Unrelated notes are ignored.
- **Report retention:** the report is written atomically, and also on a failed result.
- **Exit status:** `check.py` combines the gate's status with the per-commit results using `max`.
- **Real adoption trial:** I re-ran the classifier from merge base `56d2434` to both HEAD and the recorded tree `5138e9d`. Both give the same three `removed_arm` obligations, and the `install.py` blob matches what is staged now.
  - A note on that trial: all three rows are `unproved`. Their evidence is `build_plugins.py --check`, which by the evidence's own disposition does not run the changed `infer` arms. The verifier accepts this by design.
- **Tests:** `tests/test_reach_gate.py` and `tests/test_reach_evidence.py` give 28 passed when run in a throwaway uv environment with the pinned gnd from `gates.yml`. Without gnd, 22 of them fail on "No module named 'gnd'". `build_plugins.py --check` exited 0.
- **Matchers tried (standing check):**

| Matcher | Input I tried | Result |
|---|---|---|
| Sync-dest concatenation in `phase_tool` | `dest` with a trailing `/` | Breaks (F2) |
| Branch-keyed anchor ref | Renamed branch | Breaks (F1) |
| `phase_tip` dirty-file filter | An untracked runtime-input `.json` | Refused, which is correct |
| `phase_tip` dirty-file filter | An unrelated `.md` | Ignored, which is correct |
| `reach_gate` `item["source"] == "skills/commit-checks"` | A trailing-slash `source` | Not run. `install.py:43` uses the same exact equality, so this is an existing convention: style |
| `controls` membership by plain string | An `evidence_path` written as `./...` | Not run. The gate still judges the staged file, so I found no consequence: style |

## 3. What I could not check

- **CI on GitHub:** not run. I only read `gates.yml` and the example workflow.
- **Rebase followed by a hand-off:** the recorded `start` commit may not exist on another machine. I read the code but did not reproduce it.
- **The five published witnesses and the timings in `phase-3-adoption.json`:** not re-measured.
- **gnd:** to get the tests to run, I fetched gnd temporarily into the uv cache from the pinned public URL in `gates.yml`. Nothing was installed permanently, and no repository file changed.

VERDICT: CHANGES_REQUESTED
