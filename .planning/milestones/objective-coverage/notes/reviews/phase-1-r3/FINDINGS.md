# Findings ledger: phase-1-r3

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
| F1 | Multi-phase delegation may be skipped in the roadmap register | yes | hardening | deferred | — | The singular phase matcher at phase_tool.py line 8267 misses plural and range declarations. Phase 3 will check the delegated scope and require review on ambiguous delegated approvals. |
| F2 | Repeated command, declaration and delegation readers and observation lists | yes | hardening | deferred | — | Source inspection confirms the parallel definitions. Phase 2 will check the proof minima against actual evidence. Phase 3 will consolidate declaration, command and register handling with scope history. |
