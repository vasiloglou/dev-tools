# Findings ledger: phase-4-r3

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
| F1 | Raw failed phase output suggests a candidate runner | yes | blocking | fixed | Pending repair commit | Raw output gives released-workflow guidance. Only takeover with an external launcher supplies a runnable command. Test the staged fake runner and persisted report. |
| F2 | Recovery omits the selected test interpreter | yes | hardening | fixed | Pending repair commit | Takeover accepts --safety-python and preserves it into the suggested replay command. |
| F3 | Interpreter fixture lacked external proof of execution | yes | completeness | fixed | Pending repair commit | The alternate-wrapper takeover control leaves a marker and verifies the actual violation. |
