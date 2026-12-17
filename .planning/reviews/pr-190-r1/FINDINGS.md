# Findings ledger: pr-190-r1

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
| F1 | Client truncated the full PR packet inside component receipts | yes | blocking | fixed | 0c901c01 | The archived diff has 237 paths. Gemini saw only its prefix. Rounds 3, 4 and 5 confirmed complete delivery of smaller packets covering all 31 authored product, test and documentation paths. Duplicate generated copies and historical evidence are outside that opinion. The client limit remains. |
| F2 | Missing context for the numbered review parser | yes | completeness | fixed | 0c901c01 | Commit 1d04d9de addressed the #171 plan review. Round 4 read both changes and their tests in delivery.patch. Its parser findings are separate. |
| F3 | Missing issue and status evidence | yes | blocking | fixed | 0c901c01 | Each supplement includes the issue body. Rounds 3 and 4 read delivery.md and example-status.txt. On beast-3 the recorded delivery commands exited 0 on 566337c1. Both clean installations matched each other and the recorded output byte for byte. |
