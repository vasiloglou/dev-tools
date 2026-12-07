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
| F1 | First close brief referenced pre-rewrite integration and changing product bytes | yes | blocking | fixed | 6a44943 | Final report binds an ancestor after the upgrade compatibility repair. The integration note documents the actual merge and provenance. |
| F2 | Exact documentation walkthrough tool was ephemeral | yes | hardening | fixed | 6a44943 | Preserve the executable tools and instructions under notes/verification. The live clone+replay control and the reviewer’s independent replay both exited 0. |
| F3 | Phase 5 path sanitation needed an audit entry | yes | completeness | fixed | 6a44943 | The sweep identifies the tool change and preserved digests. |
