# Findings ledger: close-r1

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
| F1 | Omitted plan question and review inventory | yes | completeness | fixed | d7db68a | Close sweep dispositions all eight items and lists the unrun and run review rounds. |
| F2 | Worktree binding is verifiable only against private evidence | yes | hardening | fixed | d7db68a | Label the worktree-specific result as a coordinator attestation and distinguish the committed counts. |
| F3 | Commit history does not establish spec-before-edit ordering | yes | hardening | deferred | | Accepted close evidence boundary. The approved digest is retained and chronological ordering relies on the originating session. |
| F4 | Pre-rebase phase anchor requires originating-checkout refs | yes | hardening | deferred | | Accepted replay boundary. Transfer the original commit and start ref if another checkout needs the historical comparison. |
