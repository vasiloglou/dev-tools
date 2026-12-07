# Findings ledger: plan-r3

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
| F1 | Candidate skip conflates policy violation and unverified replay | yes | blocking | fixed | Local draft, digest below | Candidate changes and base-pinned execution are judged separately. A candidate skip alone exits 1. An actual unverified base replay exits 2. |
| F2 | Candidate can forge a matching checkpoint | yes | blocking | fixed | Local draft, digest below | Require independent replay when the checkpoint is the only evidence and add a known-failing control with a candidate-written pass. |
| F3 | Injection regressions could pass on pre-fix source | yes | hardening | fixed | Local draft, digest below | Reproduced the invalid UTF-8 traceback and both injected leaks. Require separate red results and proof the injection fired on both revisions. |

Local repairs pending owner approval.

85cd7e9d16919ba826f74f2b74ebbca3e05d521af60dc8447231ef06ccbbba8f  .planning/milestones/python-safety-contracts/notes/python-safety-contracts-plan.md
b0128f4943a9783b41fdcde39cb4b3d3132b0b5c39a6cbd07d4c9868e95d9fd3  .planning/milestones/python-safety-contracts/notes/phase-1-spec.md
