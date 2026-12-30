# Findings ledger: pr-85-r2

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
| F1 | Build replays verify packaging only | yes | hardening | rejected | — | The policy root is the builder. Its replay measures the builder on each revision. Inspector behavior has separate four-ID tests and both 0.1.53 bundle migrations have executed successfully. |
| F2 | Some older vendored installations require previous-release | yes | hardening | deferred | — | Both base and head omit the 0.1.52 manifest hashes. Broader historical compatibility belongs in a future reachability adoption change. The existing --previous-release option takes a trusted prior plugin directory. |
| F3 | Tag-dependent test, pending settings pin, and marketplace refresh commands | yes | completeness | deferred | — | CI fetches tags and historical tests already require them. The owner publishes plugins-v0.1.54 after merge. Batch the exact refresh commands into the next adoption-doc update. CLI help confirms claude plugin marketplace update dvt and codex plugin marketplace upgrade dvt. |
