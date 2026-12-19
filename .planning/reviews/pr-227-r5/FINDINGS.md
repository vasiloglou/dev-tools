# Findings ledger: pr-227-r5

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
| F1 | the parity catalog still pins the base bytes of review-convergence.md and review-tool.md | yes | blocking | fixed | cd20c788 | plugin_parity.py exited 1 "unreviewed content" before, exits 0 after; ci_local.sh parity exits 0 |
| F2 | IDs distinct to phase_tool but equal once stripped refuse every declared ID | yes | blocking | fixed | cd20c788 | test_plan_triage_declared_obligations (" list", "list" and "csv" all authorized) |
| F3 | an ID decoded with a line break cannot be written in a ledger cell | yes | hardening | deferred | | Same follow-up issue as pr-227-r3 F2, filed on the owner's approval: the planning check could refuse such IDs before review |
