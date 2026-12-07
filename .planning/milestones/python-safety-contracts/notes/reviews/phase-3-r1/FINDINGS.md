# Findings ledger: phase-3-r1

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
| F1 | Old fork silently bypasses newly protected policy | yes | blocking | fixed | Pending repair commit | Refuse an old fork when the target’s policy or accepted inputs changed since its merge base. Reconcile Git first. |
| F2 | A report for an unrelated test can appear green | yes | hardening | fixed | Pending repair commit | Check the registered node’s pytest result name and isolate its temporary location. Deliberately hostile Python still requires the project sandbox. |
| F3 | Replay tests resolve the real home | yes | hardening | fixed | Pending repair commit | Assign the child its own disposable home. |
| F4 | Directory inputs pass schema but cannot be tested | yes | hardening | fixed | Pending repair commit | Validate accepted inputs as tracked regular files before selection. |
| F5 | Whole pytest settings file causes conservative invalidation | yes | completeness | deferred | — | Approved pilot uses complete configuration bytes as trusted input. Narrow semantic comparison is future adopter-driven work. |
| F6 | Unverified advisory case differs at adoption vs enforcement | yes | completeness | rejected | — | An incomplete first trial exits 2. Enforced mode gives advisory-only cases diagnostic effect, as planned. |
| F7 | Malformed candidate policy is an infrastructure refusal | yes | completeness | rejected | — | Exit 2 reflects inability to validate the changed policy and still blocks the change. |
| F8 | Runner identity tied to the source repo’s layout | yes | hardening | fixed | Pending repair commit | Bind actual runner bytes and recognize its name independently of the delivery path. |
