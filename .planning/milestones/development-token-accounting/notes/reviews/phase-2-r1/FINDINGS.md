# Findings ledger: phase-2-r1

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
| F1 | Claude initiated in a subdirectory is missed | yes | blocking | fixed | follow-up packet | Add candidate namespace discovery and a subdirectory control. |
| F2 | Nested unrelated Git checkout is counted | yes | blocking | fixed | follow-up packet | Require the actual cwd Git worktree root. |
| F3 | Later-day retry refuses unchanged evidence | yes | blocking | fixed | follow-up packet | The later-day retry fixture exited 1 before the fix and exits 0 after it. |
| F4 | Source exclusions use raw rows as their unit | yes | hardening | fixed | follow-up packet | Make counting units explicit. |
| F5 | Canonical routed model names lose their identity | yes | hardening | fixed | follow-up packet | Add a route-qualified model control and pseudonymize opaque aliases. |
