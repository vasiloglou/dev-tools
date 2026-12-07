# Findings ledger: plan-r5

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
| F1 | Hosting check required before the site can merge | yes | blocking | fixed | Local amended plan, pending plan record | Move the hosted observation outside local Phase 6 and close. |
| F2 | Default reviewer matches the documentation author | yes | blocking | fixed | Local amended plan, pending plan record | Require Codex for Fable’s Phase 6 diff review, as selected at intake. |
| F3 | Shared navigation check omitted | yes | hardening | fixed | Local amended plan, pending plan record | Name the existing navigation test in the Phase 6 verification row. |
| F4 | Natural regression could be unavailable | yes | hardening | fixed | Local amended plan, pending plan record | Use the reproduced seeded scenario, with its provenance visible. |
| F5 | Adopter fixture can be discarded | yes | completeness | fixed | Local amended plan, pending plan record | Require Phase 5 to keep the fixture or its deterministic recipe. |
| F6 | Earlier record conflates direction and reviewed text | yes | hardening | fixed | Delegated plan ruling after follow-up | Treat 002 as owner direction. Bind the reviewed revision through a new delegated record. |
| F7 | Original plan path now contains an amendment | yes | hardening | fixed | Preserved baseline and next plan record | Resolve 001’s approved plan digest against the archived baseline, as identified by 002. |
