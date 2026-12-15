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
| F1 | Missing integrated release and CI selections | yes | blocking | fixed | evidence/close/verification.json | Repeated 323 release and parity tests and 32 CI wiring cases on 9e78fc75. |
| F2 | Prior red platform run was on an earlier candidate | yes | blocking | fixed | evidence/close/verification.json | Ran the entire Python 3.11 suite on the final integrated revision on the designated remote Mac, 6434 passed and 4 explicit skips. The platform script selects 3.14 on macOS. Preserve that earlier red result and the clean 17-case reruns. No Linux result or waiver claimed. |
| F3 | Missing layout and lending transcripts | yes | completeness | fixed | evidence/close/verification.json | Repeated direct probes on the candidate and bound exact outputs and commands. |
| F4 | Hosted status missing | yes | completeness | fixed | evidence/close/verification.json | Recorded phase checks and queued grant status separately from 11 successful local cases. |
