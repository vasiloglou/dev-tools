# Findings ledger: plan-r1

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
| F1 | No next-wave admission command | yes | blocking | fixed | Working draft in plan-r2/brief.json | CLI parser has no dispatch command. Phase 3 now delivers wave-start and requires a negative two-wave rehearsal. |
| F2 | Direct plan approval bypassed reuse checking | yes | blocking | fixed | Working draft in plan-r2/brief.json | gate_problems does not call the plan checker. Phase 1 now owns that transition and an explicit bypass test. |
| F3 | Ordinary phases do not invoke activate | yes | blocking | fixed | Working draft in plan-r2/brief.json | activate is the out-of-order route. The spec captures HEAD at tests_approved and covers mid-upgrade initialization. |
| F4 | No recorded wave status for upgrade adoption | yes | blocking | fixed | Working draft in plan-r2/brief.json | STATE tracks phases. Adopt by phase status and a versioned contract. Owner ruling pending on grandfathering. |
| F5 | Cross-track diff unavailable before cherry-pick | yes | blocking | fixed | Working draft in plan-r2/brief.json | Implement guide cherry-picks to integrate. Plan now specifies a temporary integration branch and expected-head fast-forward. |
| F6 | AST inventory limited to Python | yes | hardening | fixed | Working draft in plan-r2/brief.json | Source scanner walks Python. Phase 2 requires reviewer inventory of other changed product files and a TypeScript refusal fixture. |
| F7 | Aggregate historical test cannot catch plan regressions | yes | completeness | fixed | Working draft in plan-r2/brief.json | cmd_check omits historical plans in --all. G exercises explicit check --plan of a legacy phase. |
| F8 | Negative candidates had no line grammar | yes | hardening | fixed | Working draft in plan-r2/brief.json | Original step 2 required a line while step 4 had no candidate. JSON null omits line and requires search plus reason. |
| F9 | Inputs were uncommitted | yes | completeness | fixed | Working draft in plan-r2/brief.json | git status identifies new files. Spec distinguishes baseline from planning bytes and includes the four receipt digests. |
