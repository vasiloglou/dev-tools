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
| F1 | Protocol omissions | yes | blocking | fixed | 11aa2b72 | Compared the private stream with the two example lines. Assert every envelope and effort branch in §6. |
| F2 | Unrestricted tools and ambient profile | yes | blocking | fixed | 11aa2b72 | The init advertised 60 tools. Empty HOME lost the login. Require a restricted agent and prelaunch profile checks. No claim of OS containment. |
| F3 | Old configuration and history | yes | blocking | fixed | 11aa2b72 | main loads settings before status. Specify a read-only exception and test legacy records separately. |
| F4 | Bootstrap ambiguity | yes | completeness | fixed | 11aa2b72 | Released reviewer --reviewer agy exited 2. The independent transport already produced this review. Plan §8 makes that procedure explicit. |
| F5 | Gate selection gaps | yes | completeness | fixed | 11aa2b72 | Added begin, range, changed, release and real stream replay. The full suite runs in close CI on main under project policy. |
| F6 | Standing rules and sequencing | yes | completeness | fixed | 11aa2b72 | Name the functions, tests and shared skill checks. The local fast lane now precedes the phase. |
