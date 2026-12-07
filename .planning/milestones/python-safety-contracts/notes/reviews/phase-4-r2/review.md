I reviewed the Phase 4 repairs and found no approval blocker. All five earlier reproductions are now refused or reported correctly. I have two non-blocking findings.

All four SHA-256 hashes the brief names matched, both at the start and at the end. I ran my reproductions as stdin scripts in disposable temp repos, using the `project` fixture and `installed_phase` helper from the tests. Nothing was written to the repository.

## 1. Findings

**F1 (hardening) — the takeover's `next_command` still runs the runner in the working tree, so a rewritten runner can print a green result.**
- **Where:** `skills/commit-checks/scripts/python_contracts.py:312-315`, inside `phase_compare`.
- **What's wrong:** `next_command` is built from `repo / unit / "scripts/python_contracts.py"`, the copy in the working tree, with `--trusted` added. The hand-off to the protected runner happens inside that same file, so a rewritten runner never makes it. The earlier round listed this under F1 ("Also affected"), but the ledger's F1 repair only covers `phase_tool`.
- **Reproduce** (run, not just read):
  1. Install commit-checks, `begin`, then commit `VALUE = 4`.
  2. Replace `.devtools/commit-checks/scripts/python_contracts.py` with a script that prints `{"status": "enforced", "violations": 0}` and exits 0. Commit it.
  3. Run `handoff.py takeover --json --safety-target base --safety-state <anchor>`.
- **Observed:** the takeover view itself is correct: `status: unverified`, case `unverified`. But its `next_command` names the replaced runner, and running it word for word exits 0 and prints `{"status": "enforced", "violations": 0}`.
- **Severity:** this is a misleading next step, not a gate bypass. `phase_tool complete` still refuses that tree (see check 1 below).
- **Fix direction:** have `next_command` point at the phase tool, or at a runner copied out of Git, rather than the working-tree file.

**F2 (completeness) — none of the four tests would notice if `--safety-python` stopped reaching replay.**
- **Where:** `tests/test_python_safety_workflow_review.py:27`.
- **What's wrong:** `complete()` passes `--safety-python sys.executable`. That is the same value `phase_tool.py:3545` and `python_contracts.py:341` use when no interpreter is given. If the flag were dropped anywhere between `phase_tool` and `replay`, the tests would still pass.
- **Observed:** the behaviour itself is correct (see check 4 below); only the test fails to pin it down.
- **Reproduce:** read only. Compare line 27 with `phase_tool.py:3545`.
- **Fix direction:** assert that the report's `cases[0]["command"][0]` equals an interpreter other than `sys.executable`, such as a wrapper script.

## 2. What I checked and found true

1. **A candidate runner cannot bypass protected completion** (`phase_tool.py:3506-3548`). When the merge base or the target has the policy, the coordinator and its four dependencies are copied out of Git at that revision. The tool's location is chosen from the base's `.devtools.toml`, not the candidate's.
   - **The earlier round's exact repro, with the runner overwritten but not staged:** exit 1 with `PYTHON_SAFETY`. The protected runner refused the dirty input ("stage proposed evidence inputs"), and `phase_status: verified` was kept.
   - **Committed runner plus rewritten `check.py` and `reach_gate.py`, plus a candidate `.devtools.toml` pointing at an `evil/` unit:** exit 1, with `"violations": 1` from a real replay.
   - **Protected phase whose anchor file the candidate deleted:** exit 1. It does not fall back to a trial.
2. **A late adoption can trial.** `test_policy_first_adoption_has_a_cumulative_trial_without_prior_anchor` passes: `status: trial`, `phase_start: null`, phase complete. `phase_compare` (`python_contracts.py:299-300`) asks for the anchor only when the anchor file exists or the base or target has the policy. Because of that, check 1's deleted-anchor case cannot use the trial route.
3. **A missing checkpoint is visible** (`handoff.py:1520-1523`).
   - Plain text view: `Python safety: the previous Python safety report is missing`.
   - JSON view: `status: unverified`, `checkpoint: missing`.
   - With no checkpoint argument, the text view reads `Python safety: unverified`.
   - A non-zero exit from the inspection now forces `unverified`.
4. **The selected interpreter reaches replay.** I passed `--safety-python` as a logging wrapper script.
   - The wrapper logged both the `--version` probe and the `-m pytest` call.
   - The report's `cases[0].command[0]` was the wrapper, and the result was `satisfied`.
   - `--safety-python /nonexistent/python` gave exit 1 with `PYTHON_SAFETY` and `"unverified": 1`.
   - `advance -h` lists the flag.
5. **`--trust` cannot recurse.** `allow_abbrev=False` is set on every subcommand (`python_contracts.py:337`). `--trust`, `--tru` and `--t` on `compare`, `phase` and `begin` each exit 2 at once with "unrecognized arguments"; there was no timeout in any of the nine cases. The child arguments are now listed one by one and never include `--trusted`. A plain `--trusted compare` still exits 0.
6. **Gates.**
   - The four focused tests: 4 passed.
   - `python3 devtools/build_plugins.py --check` exited 0.
   - The product, `dvtp` and `dvtm` copies of `python_contracts.py` and `handoff.py` are byte-identical. `phase_tool.py` matches between the product and `dvtp`; `dvtm` has no copy of it.

## 3. What I could not check

- **The full suite and real GitHub Actions:** I ran only the focused tests the brief asks for, plus my own reproductions.
- **A candidate rewriting the local `base` branch or the `refs/devtools/reach-start/*` refs:** this is the same trust boundary the earlier round named, and I did not build a reproduction for it.
- **A protected unit at an older base that lacks one of the five copied files:** this would be a false red ("missing protected Python safety dependency"), not a bypass. I read it but did not run it.

VERDICT: APPROVE
