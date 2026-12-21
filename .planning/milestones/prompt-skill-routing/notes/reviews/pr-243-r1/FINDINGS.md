# Findings ledger: pr-243-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | The packet the reviewer read was cut off before any code, test or doc diff | yes: diff.patch is 1,529,193 bytes over 105 files; the reviewer's read stopped about 108 KB in, inside .planning; the product diff (skills, tests, docs, devtools) is about 2,350 added lines in 14 files | blocking (for the round) | fixed | pr-243-r2 | Owner chose a code-only second round (pr-243-r2), which read the 77 KB code diff. The round reviewed records only. Claims 1 to 5 got no code-level review. Repair is a new round with a packet the reviewer can read whole, for the owner to decide. |
| F2 | Codex routing reports unrouted on every turn under the default sandbox | yes (005-close.md residual F3; evidence/phase-3 report-run2) | completeness | deferred | -- | Known residual, stated in the PR body. Owner: maintainer. Target: follow-up issue (codex-declare-approval). |
| F3 | Claude Code plugin delivery keeps a declare command no prefix rule admits | yes (005-close.md residual; evidence/close) | completeness | deferred | -- | Known residual, stated in the PR body; C1 not rehearsed. Owner: maintainer. Target: follow-up issue. |
| F4 | Claims 1 and 2 overstate behaviour given F7, F10 second half, F12; Claim 2 not exercised live after the fix | partly: F7, F10 second half and F12 are recorded residuals; the post-fix live run did route a follow-up after a short reply (turns 2 and 3 routed), but the model declared the short reply continue:components, not none, so the lane-then-continue path is shown by tests only | completeness | deferred | -- | Owner: maintainer. Target: the PR description, edited only with the owner's approval. Proposed: narrow claim wording in the PR body to name the residuals beside the claims; no code change. |
| F5 | check.py --range exited 1; 0.2.100 not in 005-close.md; full suites not run at close | partly: the exit 1 is recorded with its cause (issue 239, historical commits); build check, parity and the strict index ran on the 0.2.100 tree (005 gates; the record does not name the version); the full suites were not run by the project's focused-checks rule | completeness | rejected | -- | Focused checks only is the owner's standing rule; the required macOS PR checks are the broad gate. |
