### Findings

All references are to `.planning/milestones/python-regex-review/notes/python-regex-review-plan.md`.

1. **Direct contradiction on the plan-review driver (lines 12, 99).**
   - Line 12 declares `dvt-plan-review {"driver":"codex"}`.
   - Line 99 requires `One authorized independent Claude Code round with --subject plan precedes the plan gate.`
   - The machine-readable directive and §8 prose disagree on which reviewer driver satisfies the plan gate.

2. **Unresolved fail-open vs. fail-closed ambiguity for local `--staged` checks without target enrollment (lines 44, 46, 52).**
   - Line 44 states: `Report candidate-only setup as pending activation. A project without selection keeps existing outcomes...`
   - Line 46 states: `Resolve a trusted integration target from owner-controlled local setup for the hook and from BASE for --range BASE..TIP. ... Record required local enrollment outside the checkout so removing a policy on the branch cannot look like opting out.`
   - Line 52 specifies exit `2` for `missing target binding`.
   - In `--staged` (where `BASE` is not provided), if `.devtools/<policy>` is present in `HEAD` or the index **and** no external local enrollment or target binding has been configured yet (for example, a fresh clone/worktree of an already-enabled repo, or an existing checkout that pulled after the owner enabled policy on `main`), the checker has no trusted target to distinguish "candidate-only setup (pending activation, exit `0`)" from "enabled repo missing local target binding (exit `2`)". The plan must specify how `--staged` classifies the `(local enrollment/target present? × policy in HEAD/index?)` states so newly cloned or updated checkouts do not silently fail open.

3. **Ambiguous policy-drift check and missing exit code (lines 44, 46, 50, 52, 113–115).**
   - Line 46 requires: `Use the unique merge base with HEAD or TIP for the source baseline and require the protected policy to agree with the target. Reconcile drift before judging.`
   - First, "the protected policy" is ambiguous between `policy@MERGE_BASE` and `policy@CANDIDATE`. Comparing `policy@CANDIDATE` to `policy@TARGET` would contradict line 44 (`Candidate policy edits cannot change their own verdict`), line 114 (`Candidate-only decision or wrong scope on a protected base` -> exit `1`), and legitimate owner-decision PRs that edit the policy file without adding regex calls.
   - Second, assuming it means `policy@MERGE_BASE == policy@TARGET`, line 52 does not list policy drift among exit-`2` failures (nor specify exit `1`), and §9 (lines 107–115) has no acceptance case for an unreconciled branch whose target policy has moved ahead of `MERGE_BASE`.

4. **Exit-code and responsibility conflict on "stale enforcement" (lines 52, 89, 119).**
   - Line 52 lists `stale enforcement` as an exit-`2` outcome under the checker's results.
   - Line 89 states `Never execute an unknown bundle for diagnosis`, and line 119 states `Preserve readiness exit 1 for an unusable hook and 2 for inspection errors. Show a required preflight refusal even if an old hook reports success.`
   - An outdated checker bundle cannot be relied on to report exit `2` for its own staleness, and Phase 2's external readiness/preflight check uses exit `1` (not `2`) for an unusable/stale hook. Distinguish (a) `check.py` encountering a policy schema/version newer than its supported capability (exit `2`), from (b) external readiness/preflight refusing a missing or stale hook bundle (exit `1`).

5. **Missing acceptance cases and behavioral specifications in §9 for required §2, §6, and close-gate controls.**
   - **Tampering & execution-order controls (lines 52, 88, 117–119):** Line 88 mandates `Test a candidate that removes its policy and replaces its checker` and `Run the protected comparison before any project commands and preserve its exit through the existing checks`, and line 52 mandates `Preserve unrelated failures`. Neither Phase 1 (line 117) nor Phase 2 (line 119) schedules the policy-removal + checker-replacement negative control, nor defines exit-code precedence if regex evaluation exits `2` alongside an unrelated exit-`1` failure (or whether exit `2` short-circuits before project commands).
   - **Standalone inventory edit, candidate-only setup, and reverted call (lines 44, 46, 107–115):** Line 46 defines `A standalone edit is informational` (needed for Commit 1 of split-commit Order B to exit `0`) and `A reverted call leaves no net new pattern obligation`, and line 44 defines `candidate-only setup as pending activation`. None of these appear in the §9 verification matrix. Also, line 46's `Identify inventory edits anywhere in the proposed history` vs. comparing baseline to index/`TIP` leaves reverted inventory edits across commits unspecified.
   - **Working checkout vs. installed release (lines 13, 119, 131):** `dvt-close` and §10 ask `Which evidence distinguishes a working checkout from an installed release?`, but §9 Phase 2 (line 119) only lists `missing, stale, current and unselected installations` without an explicit acceptance case distinguishing an uninstalled working checkout from an installed release.
   - **Manual hook under required preflight (lines 72, 83, 119):** Phase 2 must preserve existing manual hooks for unselected projects while labeling unknowns and requiring a usable checker when selected, but the plan does not specify or test whether an unverified manual hook exits `1` (unusable) when regex review is enabled vs. `0` when unselected.
   - **Additional §2/§3/§6 cases absent from §9 (lines 48, 52, 58, 91):** Moving a call across symbols or files, alternate `GIT_INDEX_FILE` / unstaged reversals, merge histories, subproject prefixes, and distinguishing legitimate guarded-source deletion from failed reads or missing required inventory are not explicitly represented in §9 (line 121 defers fixture selectors to specs, but expected outcomes for candidate policy removal without regex changes and missing required inventory vs. inventory deletion should be pinned).

### What I Verified

- **Claim 1 (First example / same-change inventory expansion):** Verified in the plan text (lines 7, 11, 111). The first example and `dvt-mvp` directive specify staging `re.compile(r"\bexample\b")` in `src/parser.py` (`parse`) plus its signature in `tests/test_patterns.py`, verifying the inventory test exits `0`, `check.py --staged` exits `1` reporting path, `parse`, line, `compile`, and `tests/test_patterns.py`, and restoring the index returns exit `0`.
- **Claim 2 (Split commits, unchanged calls, and line moves):** Verified as designed in §2 and §9 (lines 46, 48, 50, 109, 112), with the caveats noted in Finding 5. Comparing `MERGE_BASE` against index/`TIP`, denying authority to inventory contents, and counting normalized AST call identities by `(path, qualified symbol, operation, pattern, flags)` supports rejecting either split-commit order while keeping unchanged calls and pure line moves clean, and blocking a second copy once a count-1 decision is integrated (line 50).
- **Claim 3 (Opt-in preservation and release/checker/coverage diagnostics):** Partially verified (lines 22, 44, 52, 72, 83, 117, 119). Unselected preservation and Phase 2 diagnostic separation are planned, but gaps remain for unconfigured local checkouts of enabled repos (Finding 2), stale-enforcement exit codes (Finding 4), manual hooks under required preflight, and working-checkout vs. installed-release verification (Finding 5).
- **Directive and structural consistency:** Verified that `dvt-mvp`, `dvt-plan-review`, `dvt-close`, and `dvt-obligation` lines (lines 11–13, 66–68, 74–76) are valid JSON, that obligations O1–O6 align between §1 (lines 34–38) and §4 (lines 66–68, 74–76), and that the two close questions in `dvt-close` (line 13) match §10 (lines 130–131).

### What I Could Not Check

- Existing repository source files, tests, workflows, and installer/packaging code referenced in the plan (`skills/commit-checks/scripts/check.py`, `install.py`, `python_reach.py`, `python_contracts.py`, `rules_check.py`, `tests/test_commit_checks.py`, `tests/test_commit_install.py`, `tests/test_phase_trials.py`, `.github/workflows/gates.yml`, and `devtools/*`).
- External/linked documents and issue text not included in the packet (GitHub issue #173 criteria 1–6, `.devtools/project.md`, `CONTRIBUTING.md`, `ROADMAP.md`, and prior milestone records).
- `dvtm` 0.2.45 schema validation of `dvt-*` directives and `review_tool.py` behavior.
- Execution of any tests, hooks, or commands.

VERDICT: CHANGES_REQUESTED
