## PR #82 round 3 review at `7e73a40`: V1 and F4 are fixed, no new blocking regressions

**Bytes check:** `.planning/reviews/pr-82-r3/diff.patch` hashes to `819db10b…2c59`, which matches the brief. The checkout is at `7e73a40fc258eb27e9a0064303403a2dfdfc5b67`. I left the working tree unchanged; `git status` shows only the three untracked review folders that were already there.

**What I did myself:** I read the source and ran one matcher probe that wrote no files. I did not run the test suite or build fixtures. Where I mention test results or witness runs, they are the driver's reports and I haven't reproduced them.

### 1. Findings

- **F1 (completeness, falls under the deferred F3; not blocking).**
  - **Where:** `skills/commit-checks/scripts/reach_upgrade.py:178`, in `python_invocations`.
  - **What's wrong:** the block-scalar test is `stripped in {"|", "|-", ">"}`. It doesn't cover the other legal YAML block headers `>-`, `>+`, `|+` or indentation indicators like `|2`.
  - **What I ran:** `"steps:\n  - run: >-\n      python tools/x.py\n"` returned `[]`, and so did the `|+` form. It should have returned `['python tools/x.py']`, which is what the `|` form returns.
  - **Consequence:** the invocation is dropped without any diagnostic, so that entry point is never offered as a candidate.
  - **Status:** this is the class of problem the owner already deferred as F3 ("some valid workflow invocations … have no diagnostic"), and 7e73a40 doesn't touch this code. I'm recording the inputs that break it, not raising a new blocker.
- **F2 (style, no observable defect).**
  - **Where:** `reach_upgrade.py:322-325`.
  - **What:** when the reference release isn't the running checkout, the advice prints the relative path `skills/commit-checks/scripts/reach_upgrade.py`, even when `--source` named a permanent folder whose absolute path is known.
  - **Why it's fine:** for a temporary upstream snapshot the wording is correct, because that folder is deleted when the run ends.
- **F3 (hardening, hypothetical).**
  - **Where:** `devtools/sync.py:492`.
  - **What:** the advice runs the *running* checkout's `reach_upgrade.py`, which is `SOURCE_ROOT`, against `--reference-release <delivered tree>`. So the file list it checks (`VERIFIER_FILES`) and its logic come from the running version, while the bytes it compares against come from the delivered one.
  - **When it would show:** only if a later release renamed or removed a verifier file. Advice would then report "independent release reference unavailable", which reads as partial; a newly added file would just not be checked.
  - **Why it's not a blocker:** neither case exists at this head, and the behaviour before the fix had the same split.

### 2. What I checked and found true

**V1 is fixed (from reading the code).**
- When the policy already has roots, `select_policy` refuses `--root` (`reach_adopt.py:52-53`). So `retain_roots=not choices` (line 74) means one of two things:
  - existing configured roots are kept whenever they resolve at both base and head, whatever the include/exclude scope says;
  - newly chosen roots must still be in scope.
- `root_report` adds configured roots first (`reach_upgrade.py:139-140`). `add` keeps the first entry for a key, so a pyproject or `__main__` entry with the same key can't override the `retained` flag.
- The report still shows `in_scope` separately, so scope is reported but no longer blocks.
- `inspect_project` (line 276) uses the default `retain_roots=True`. So the policy check no longer drops to `manual` for a resolved root that is merely out of scope.
- A root outside `source_dirs` still fails, because `module_name` raises inside `resolve`, so retention doesn't hide a broken binding.
- The new test `test_retain_resolved_root_outside_growth_scope` covers this case and checks that the policy is left unchanged.

**F4 is fixed (from reading the code).**
- `cmd_apply` passes the `source_root` that was resolved to `advise_reachability`, and that is passed on as `--reference-release` (`sync.py:493-494`, `564`).
- Every reference in `inspect_project` now goes through `release` / `reference_unit`: the verifier, worker, index, phase tool, `phase_tool.sha256` fallback and workflow template. The module-level `UNIT` and `RELEASE` are no longer used there.
- **Explicit `--source` folder:** `resolve_source` returns the folder itself, and the comparison is made against it. `test_sync_advice_checks_delivered_release` covers this.
- **Temporary upstream snapshot:** `source_root` is the `devtools-upstream-*` temp folder. Its cleanup is added to `args.cleanups` and runs only in `main()`'s `finally` (`sync.py:1541-1544`), after `cmd_apply` returns. So the folder still exists while the advice runs.
- `--reference-release` is refused for any command other than `advice` (line 305), so `inspect` and `enable` keep using their own release.

**No regression in the case where the source is the running checkout:** `release == RELEASE`, both resolved, so the message and the comparison are the same as before the fix.

**The three plugin copies of `reach_upgrade.py` and `reach_adopt.py` match the `skills/` source**, going by `git show --stat`, which reports identical line counts.

**Standing check (code fitted to its examples):** 7e73a40 adds no regular expression, string split or literal-name branch. I probed the PR's existing `python_invocations` matcher:

| Input | Result |
|---|---|
| `\|` block | correct |
| quoted `"python3  tools/x.py"` with extra whitespace | correct |
| `>-` block | dropped (F1) |
| `\|+` block | dropped (F1) |

### 3. What I couldn't check

- The driver's results, which I did not re-run:
  - the 160 focused tests that exited 0;
  - both regression tests failing on `4784c1a`;
  - the two witness runs matching apart from the proposed commit and tree IDs.
- The temporary-upstream F4 path has no test in this diff. My conclusion that it works comes from reading the cleanup order, not from running it.
- Sync's `values` token substitution can make delivered bytes differ from the release bytes, which would show as `stale`. That was true before this change too, and I didn't test it.

VERDICT: APPROVE
