# Findings ledger: pr-245-r2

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
| F1 | PR description cited 0.2.100 after integration | yes | completeness | fixed | b2563f5e | At fc28c828 the PR body still named 0.2.100. The integration commit carries 0.2.101 in devtools/PLUGIN_VERSION and both plugin manifests. Updated the PR body to match and describe the installed writer fixture. Read it back with gh pr view 245 and checked that only the intended paragraph changed. |
