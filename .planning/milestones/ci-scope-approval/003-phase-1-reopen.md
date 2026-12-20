---
milestone: ci-scope-approval
station: "phase-1 reopen"
skill: "process-milestone-phase (dvtm 0.2.95), auto=true"
scope: phase-1
date: 2026-12-19
gates:
  - command: "dvt-python skills/commit-checks/scripts/reach_gate.py pr --target cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4"
    exit: 1
    output: "at 7cd375e6: 82 obligations, 82 missing (main's body moved into run_command); at 7a908af0: 10 obligations, 10 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'scope_approval or regex_review_trusted_workflow'"
    exit: 0
    output: "35 passed, 249 deselected in 100.93s (0:01:40)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'workflow_index_verification or workflow_directory_alias_guard or scope_check'"
    exit: 0
    output: "42 passed, 1177 deselected in 38.00s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python -I skills/commit-checks/scripts/reach_gate.py pr --target cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4"
    exit: 0
    output: "at aba90395: ok true, 0 missing, 0 errors (10 obligations, all supplied)"
  - command: "DEVTOOLS_COMPONENT_SCOPE_APPROVAL='{...4 digests...}' uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --root . --range cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4..5a9482f2"
    exit: 0
    output: "regex review exited 0; cumulative reachability exited 0; component index and search exited 0 for each of the 7 commits"
  - command: "plugins/dvtm/skills/components/scripts/components_index.py changed --base cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4 --strict"
    exit: 0
    output: "with GND, disposable local clone at ec308e15: 45 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py"
  trigger: "separately run on beast-3"
  reason: "1 failed, 364 passed at the pre-review tree; a named rerun at ec308e15 is pending and is reported in the close record"
---

# Phase 1 reopen: reachability evidence and the review's gaps

The owner reopened phase 1 at close ("reopen", 2026-12-19) after the close
preparation found the branch failing the project's cumulative reachability gate,
and the close review (close-r1, agy) returned CHANGES_REQUESTED.

## What landed

- ba9cb3e8: `components_index.main` is back in place. The phase-1-r1 F3 repair
  had moved its body into `run_command`, so the gate counted the whole function
  as changed (82 obligations). The `--range` refusal stays; the in-process reset
  is dropped, since only tests call `main` in-process. Two tests the plan
  promised: a range check passes on one clone digest with no variable, and a
  range check ignores a staged-only `scope.json` (close-r1 F2). Pins refreshed;
  the branch's scope digest is `61d7fc4cb2c941612e7313b8878bbf2ca0af579494abc9b1bbd7477820e9c57a`.
- aba90395: ten rows in `.devtools/reach-evidence.json` (now sha256 `44c591c1dd8d8192349710ac9ee7376b5c95fc95291f114713267712df86ff7b`), one
  per removed_arm obligation in `check_view`, `snapshot`,
  `authorized_exclusions`, `committed_scope_file` and `main`.
- 5a9482f2: plan close repair (close-r1 F3, F4); plan sha256 `e265e78c3b7148e552df9148c3e6dc4e7c62a1ed593d3361b93d0d1915e1e1c6`. The ruled
  plan was `63a2eb33…`; the amendment is for the owner's close ruling.
- This commit: the close-r1 ledger (`notes/reviews/close-r1/FINDINGS.md`,
  sha256 `e479adb42efb720b5468c3e3e8a59173827b17bf21610b071241604097ade6e8`) and the corrected close notes (`notes/close-gates.md`, sha256
  `0da7a2bea2897e88a31b9297e53233ff25672283067d30854b3c67b00a51973c`).

## Review

close-r1 (agy) read the close notes at ec308e15: F2, F3, F4 blocking and fixed;
F1 completeness, fixed; F5 open (the reopen bytes are unreviewed); F6 deferred.
No review round has read ba9cb3e8, aba90395 or 5a9482f2.

## Boundary

- The phase-entry reachability start (`reach_gate.py begin`) was never
  recorded; the cumulative `pr` gate against the merge base stands in for it.
- Each commit is judged on its own scope: the variable for this PR's commits
  job must list `529b3574…`, `a5c168aa…`, `e2964318…` and `61d7fc4c…`.
- Committed with the hook skipped on the owner's approval for these four
  commits; the installed hook judges scope against HEAD (IF-6).
- Usage capture remains waived for phase 1 (phase-1-owner-waivers.md).

## Refactoring review

None needed: the reopen removes a refactor (`run_command`) rather than adding
one.

## Open questions

- Q-3 (carried): a close-r2 over the reopen bytes, or accept them unreviewed?
- Q-4: the parity file's one failure is unnamed until the rerun finishes.
- Q-5: do GitHub repository variables reach fork pull_request runs? (close-r1 F6)

## Refuted premises

- IF-7: "Moving a function's body behind a new wrapper is a small change."
  The cumulative reachability gate counts every arm of the moved body as
  removed, so a wrapper costs evidence for the whole function.
