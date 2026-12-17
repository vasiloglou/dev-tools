# Phase 1 · implementation and focused verification

2026-12-16 · [Spec](../../notes/phase-1-spec.md) · [First example](mvp.md) · [Delegation](../../notes/auto-intake.md)

## Candidate and limits

On `codex/python-regex-review`, the [owner ruling](../../notes/phase-1-ruling.md) at a3e35e04 preceded the phase start at 3f904751. The test commit 3cccb44b preceded the complete implementation. The workflow mirror and two consumer checks entered the spec at 80ba2b70 under delegated approval. The checkpoint at e074082f binds approval SHA-256 `b5c72c32713b6c80a68cbdf7d7004282881593eff8ca907eeacc4ab184a45e4e`. The Git hook and coder check exited 0 for the local implementation at bf3c23c6. Both providers carry the local 0.2.46 build. There was no release, push or consumer enrollment.

The diff from a3e35e04 through bf3c23c6 added 1,146 lines of source, instructions and workflow, 1,171 of tests, 95 of parity fixtures and reach evidence, and 2,853 of generated files, index descriptions and component search records. Each is within the estimate. Planning added another 128 lines.

The checker reads the staged tree or range tip and the protected history. The inventory supplies a notice, never clearance. An exact trusted decision sets a ceiling. Code using dynamic values can change at runtime without changing the syntax. Wrappers, rebinding at runtime, third-party engines and arbitrary data flow remain outside the guarantee. Removing every local sign can hide remote activation from a staged check. The independent range and phase 2 preflight are essential.

## What changed during verification

- The [A1 command](mvp.md) exited 1 before setup support, then 0 after the first implementation. The later `CALLS` run against that narrow implementation exited 1 with 103 failures and 5 successes. The first parallel run found a nested-project bug and fixture mistakes. Filtering the project prefix before reading filenames and correcting the history setup and expected counts brought 121 focused cases to exit 0. Twelve legacy controls also exited 0.
- Against the old exports, 18 delivery tests failed and two edited-file controls succeeded. Both new providers now exercise installed calls and refusals, including stale and missing files, substituted checker, target drift, decision and count. The first installed fixture restored a deleted policy only on disk. It now restores the selected index too. The component check needed the original eight search receipts and four decisions. Both clients needed the extra runtime path in their expected catalog and 196 shared files. Regenerating after normalizing the affected source modes restored 100644 for the delivered files.
- The build graph changed after the initial checker comparison. The final reach replay covers four removed arms for the checker, parity runner and release check at both comparisons. The early one-row estimate is superseded. [Investigation](phase-1-reach.json) retains the command output. On the case-insensitive host the planning and native state filenames coincide. The isolated investigation used the original [planning state](planning-reach-start.json) and matching Git ref. The native anchor at a3e35e04 remains intact. The only additional staged difference for that comparison was the state file.
- The first concurrent parity run hit the 240-second worker limit. An isolated invocation exited 0 with the original timeout and no skipped pair. Superseded intermediate serial and old-fixture runs were stopped. Only completed checks count.

## Measurement

The owner authorized one synchronous submit handler and one stop handler for each implementation session. The complete selected pair was verified before each launch. No global trust settings changed. The [MVP note](mvp.md) records the initial attempts and 58 completed observations. The subsequent functional, delivery and catalog repair sessions recorded 68, 101 and 18 observations respectively. For each, the supervisor separately matched the submitted prompt to the live native CLI turn. The entry check and matching completed check exited 0. Counts cover those CLI sessions. The supervising conversation and its SSH orchestration are outside that capture.

```sh
usage_capture.py arm --repo . --milestone python-regex-review --phase phase-1
usage_capture.py check --repo . --milestone python-regex-review --phase phase-1 --harness codex --session <private>
usage_capture.py check --repo . --milestone python-regex-review --phase phase-1 --harness codex --session <private> --completed <private>
```

## Gate inputs

The commands are the named rows in the approved [verification selection](../../notes/phase-1-spec.md#verification-selection) and amendment. The runs used disposable checkouts on beast-3, CPython 3.11.18, pytest 9.2.0, the pinned GND revision a3d23770ee9cff395b18614345e26040d0ffb7bf and Apple Git 2.54.0. Parallel pytest runs used xdist work stealing with the same selections. The observer settings and private traces stayed on the original machine.

The target moved from 31a88c74 to 0d47df77 while the gates ran. Both share merge base 31a88c74 with the candidate. The target-dependent rows use the refreshed tip. No GitHub PR or required checks exist for this local branch. A simulated merge found overlap in the component catalog and root page, local CI, parity runner, release runner and parity tests. Reconcile before integration, including the shared 0.2.46 version. No merge was attempted in the worktree.

## Completed focused checks

The [command and digest list](gate-results.json) binds each exit to its command, input tree and output digest. Tree e44e7417 is the implementation at bf3c23c6, including staged runs from e074082f. Tree 8243ecff is its investigation copy. The staged and range commands reported the project's unselected policy and skipped the unconfigured project rules and uninstalled phase branch checker. The disposable fixtures test actual selection. Pytest counts overlap between rows.

| Gate | Tree | Exit | Observation |
|---|---|---|---|
| MVP | e44e7417 | 0 | 1 passed in 10.41s |
| CALLS | e44e7417 | 0 | 119 passed in 211.19s (0:03:31) |
| CHECKS | e44e7417 | 0 | 403 passed in 412.41s (0:06:52) |
| SHIP | e44e7417 | 0 | 339 passed in 2145.88s (0:35:45) |
| SYNC | e44e7417 | 0 | 25 passed in 122.90s (0:02:02) |
| CLIENTS | e44e7417 | 0 | 106 passed in 25.59s |
| BUILD | e44e7417 | 0 | Generated files match. Empty stdout. |
| EXPORT | e44e7417 | 0 | No difference against merge base 31a88c74. Empty stdout. |
| PARITY | e44e7417 | 0 | 8 solo, 12 dual, 197 paths, 57 executable pairs, zero skipped. |
| INDEX | e44e7417 | 0 | Strict component index current. Empty stdout. |
| IMPACT | e44e7417 | 0 | changed against 31a88c748421527cfab973edaedd1bf3bc7d737a (31a88c7): 90 file(s) differ; 0 to fix, 0 warning(s), 0 to reread |
| CHANGED | e44e7417 | 0 | changed against origin/main (31a88c7): 90 file(s) differ; 0 to fix, 0 warning(s), 0 to reread |
| STAGED | e44e7417 | 0 | Component index and search exited 0. Project rules and phase-branch checker unselected. |
| RANGE | e44e7417 | 0 | 17 commits. Cumulative reachability and per-commit checks exited 0. |
| REACH | 8243ecff | 0 | Four obligations resolved in each view. No missing evidence or errors. |
| GOVERNED | e44e7417 | 0 | 3 passed, 68 deselected in 17.40s |
| CATALOG | e44e7417 | 0 | 1 passed in 2.35s |

The full local suite remains due at milestone close. The GitHub matrix requires the corresponding main-branch event.

## Independent review pending

The [brief](../../notes/failed-attempts/claude-phase-1-20261216T062614Z/BRIEF.md) covered a3e35e04 through bf3c23c6 and the spec. The [configured run](../../notes/failed-attempts/claude-phase-1-20261216T062614Z/run.json) exited 1. The [response](../../notes/failed-attempts/claude-phase-1-20261216T062614Z/review.md) reports a weekly limit. No review opinion or findings were returned. The brief preserves the original attempted paths. Its patch can be reconstructed from these two commits with the released review helper. The empty ledger template is excluded.

The [status entry](../../notes/auto-intake.md) preserves the budget and stops external calls. The [phase 2 preparation](../../notes/dispatch-preparation.md) maps existing consumers only. The required review, refactoring decision, native attestation and phase record remain pending. Do not use these results as an attestation of later commits.
