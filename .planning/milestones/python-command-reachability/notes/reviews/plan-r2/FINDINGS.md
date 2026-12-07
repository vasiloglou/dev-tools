# Findings ledger: plan-r2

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
| F1 | Reports lack a shared join identity | yes | blocking | fixed | 878a45d310b07bdceea286d2a8310bf80cb3c53c | Pin source digest, commit, directories, invocation and target bindings across P1, P2 and P4. |
| F2 | Launcher parity control lacks its own oracle | yes | blocking | fixed | 878a45d310b07bdceea286d2a8310bf80cb3c53c | P1 requires an independent launcher plus known exit and output cases. |
| F3 | Post-processing could meet P2 without avoiding expansion | yes | blocking | fixed | 878a45d310b07bdceea286d2a8310bf80cb3c53c | P2 requires early pruning and a fan-out control. |
| F4 | Phase gates omit controls named by the requirements | yes | blocking | fixed | 878a45d310b07bdceea286d2a8310bf80cb3c53c | P2 and P3 exit criteria now name each omitted control. |
| F5 | Verifier routing for typed limits has no focused control | yes | hardening | fixed | 878a45d310b07bdceea286d2a8310bf80cb3c53c | P4 requires both routing controls before changing limit reporting. |
| F6 | Project interpreter choice lacks verification | yes | hardening | fixed | 878a45d310b07bdceea286d2a8310bf80cb3c53c | P1 pins interpreter selection and tests a project-only dependency. |
| F7 | Application stdout can corrupt the probe reply | yes | hardening | fixed | 878a45d310b07bdceea286d2a8310bf80cb3c53c | P1 uses separate completion data and pins process-level stdout cases. |
| F8 | Shared corpus has no durable home and status lacks section one | yes | completeness | fixed | 878a45d310b07bdceea286d2a8310bf80cb3c53c | Named the shared corpus home and status section. |
