# Close evidence: generated-scope-pins

- **Date:** 2026-12-21.
- **Tree:** the PR 251 head, 9fef2998, plus the close plan repair. The checks were rsynced to beast-3, macOS arm64, uv with Python 3.11.
- **Requirements:** the plan's `dvt-close` requirements, each run exactly as written.

## Exit gates

```
### pins
15 passed, 297 deselected in 56.71s
exit 0
### refresh
12 passed, 300 deselected in 25.75s
exit 0
### approval
24 passed, 288 deselected in 68.48s (0:01:08)
exit 0
### slow
1 passed, 311 deselected in 17.45s
exit 0
### index
42 passed, 1177 deselected in 27.28s
exit 0
### plugins
exit 0
### parity
plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=6bdef9ef0ea72f055602c9173fdfcbe969dc63a96fa92b9031aebe928160cec3
exit 0
```

The commands, in order:
- pins: `pytest -q tests/test_commit_checks.py -k scope_pin`
- refresh: `-k scope_refresh`
- approval: `-k scope_approval`
- slow: `-k fresh_clone_ci_job`, run on its own as the plan's slow selection
- index: `pytest -q tests/test_tools.py -k "workflow_index_verification or workflow_directory_alias_guard or scope_check"`
- plugins: `devtools/build_plugins.py --check`
- parity: `bash devtools/ci_local.sh parity`

All exited 0.

## Hosted checks

- PR 251 "Phase checks" (pull_request) succeeded on 9fef2998.
- The manual dispatch, run 50872916036 on 9fef2998:
  - Plugin checks: succeeded.
  - Commit checks: failed on the first commit only, c64395ef, with `ambiguous_scope`. That commit carries main's `scope.json`, 73c2577d. The owner approved it in the clone for PR 250, but it was missing from the repository variable `DEVTOOLS_COMPONENT_SCOPE_APPROVAL`. The remaining commits, which carry 773ab97e, exited 0, because 773ab97e was added to the variable before this run (step 1 of the owner's "run the 5 steps"). After the run, 73c2577d was added as well, under the same instruction.
- A re-dispatch on the final head is pending at this writing. The close record cites its result.

## Question sweep

| # | Source | Question | Disposition |
|---|---|---|---|
| 1 | plan `dvt-close` | Which member changes did the paths-pinned and content-pinned rows accept and refuse, and did the scope.json digest stay fixed for a skill script change and a version bump in dev-tools' own tree? | **Answer.** The paths pin accepts byte edits, including hand edits and the staged hook. It refuses any member added, removed or renamed, a symlinked member, and forged or mismatched pins. Content pins refuse any byte edit. Evidence: the pins gate above (15 tests) and `002-phase-1.md`. In dev-tools' own tree the digest held at 773ab97e through a skill edit and a bump: `evidence/phase-3/scope-digest.md`. |
| 2 | plan `dvt-close` | Which rows did the refresh command rewrite, and which did it refuse without writing? | **Answer.** It rewrites only stale rows (paths or content), or the named `--exclusion` rows. It refuses, writing nothing: an unknown exclusion (exit 2), an unapproved or uncommitted scope, any other scope hold, and a failed write, which restores every file or names the ones it could not. Evidence: the refresh gate above (12 tests) and `003-phase-2.md`. In phase 3 it reported "nothing to refresh" on the new rows. |
| 3 | 001-plan.md, plan §10 | Q1, Q2, Q3, Q6, confirmed at the phase-1 spec gate | **Answer.** Ruled by the owner (notes/plan-questions-ruling.md) and delivered: the paths pin (Q1); `ci_local.sh` keeps its content pin, so O6 stays deferred (Q2 (a)); the names `pin`/`paths`/`scope-refresh` (Q3); one PR for phases 1 and 2, PR 250 (Q6). The plan has no Q4. |
| 4 | 001-plan.md | Q5: approve #246's digest now | **Residual**, owner action outside this milestone. Owner: owner. |
| 5 | 002-phase-1.md Q-1 | Rebase onto 449fcf88 before the PR | **Answer.** The owner chose to merge origin/main instead (1f6ca35f), and PR 250 merged. |
| 6 | 002-phase-1.md Q-2 | Could the parity pins be derived instead of hand-renewed? | **Deferred.** Owner: owner. Target: a later milestone (not filed). |
| 7 | 003-phase-2.md Q-1 | Share one staged-replace writer between `replace_all` and the verification.json write | **Deferred.** Owner: owner. Target: a later milestone. |
| 8 | 003-phase-2.md Q-2 | Two approvals were needed before phase 3 (measured cost) | **Answer.** Recorded as the cost; phase 3 removes it for bumps and skill edits (question 1). The milestone took four clone approvals in all: dd03819e, 7510a302, 73c2577d and 773ab97e. |
| 9 | 004-phase-3.md | Prune old digests from the clone approval and the repository variable after merge? | **Residual.** Owner: owner. Both lists hold every digest an open branch may need; pruning is the owner's after the merge. |
| 10 | close (new) | `main`'s digest 73c2577d was missing from the repository variable, so manual commit checks failed on any commit carrying main's scope since PR 250 merged | **Answer, pending a hosted confirmation.** The digest was added to the variable (see hosted checks). The re-dispatch on the final head must pass before the merge; the close record states the gate. CONTRIBUTING's order of approval and commit (phase 3, F3) covers the variable too. |

## Plan repair

The canonical plan was amended at close with provenance (prior wording retained): the phase 3 criterion (from `004-phase-3.md`) and §9's affected consumers (from `002-phase-1.md`). Plan SHA-256 went from 5a271acf…b6a to d196b5a8…1c7.

## Inherited residual R-1

The first hosted run of the manual checks after merge (from `ci-scope-approval`). Run 50872916036 is the first hosted dispatch of this milestone's checks. It ran before merge, so R-1 is carried as a residual until a dispatch on `main` after the merge. Owner: owner.

## Obligations

| ID | Discharged by | Evidence |
|---|---|---|
| O1 | phase 1: the reader accepts `"pin": "paths"` over sorted member paths | `002-phase-1.md`; pins gate above |
| O2 | phase 1: `skills/components/references/build.md` documents both pins and when a paths pin is allowed | `002-phase-1.md`; build.md (paths pin, its limit, the older-reader refusal) |
| O3 | phase 3: plugin rows on the paths pin; CONTRIBUTING and docs/components.html rewritten | `004-phase-3.md`; `evidence/phase-3/scope-digest.md` |
| O4 | phase 2: `components_index.py scope-refresh` | `003-phase-2.md`; refresh gate above |
| O5 | phase 1 in both plugins | the plugins gate above (`build_plugins.py --check`) and parity; `pin` is in both delivered readers |
| O6 | deferred: Q2 ruled (a), so `ci_local.sh` keeps its content pin | notes/plan-questions-ruling.md; `003-phase-2.md` |
| O7 | phase 2 in both plugins | as O5; `scope-refresh` is in both delivered readers |
