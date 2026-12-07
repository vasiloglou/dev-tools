# Findings ledger: phase-2-r3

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
| F1 | Unsupported interceptors can appear to propagate | yes | blocking | fixed | Pending repair commit | Unknown inner handlers and context managers invalidate an outer except witness; finally evidence still applies. |
| F2 | Cleanup after an earlier handler exit appears guaranteed | yes | blocking | fixed | Pending repair commit | Require cleanup at a dominating position and test a conditional return. |
| F3 | Positional and unpacked deletion settings appear managed | yes | hardening | fixed | Pending repair commit | Track the positional setting and report unpacked arguments as unresolved. |
| F4 | An unmodeled raised value is assumed converted | yes | hardening | fixed | Pending repair commit | Only recognized distinct exception constructors discharge the possible propagation. |
