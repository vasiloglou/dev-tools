# Findings ledger: phase-1-r1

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
| F1 | Deeply nested corrupt receipts raise RecursionError | yes | hardening | deferred | — | Reproduced on Python 3.13. Carry to the maintainer's receipt schema and input-limit work. C1 covers ordinary JSON and UTF-8 decode errors. |
| F2 | Well-formed wrong-shaped receipts can crash or appear missing | yes | hardening | deferred | — | Existing failure, named in the approved Phase 1 boundary. Carry to receipt schema and input-limit work. |
| F3 | Other tools have separate receipt readers | no | completeness | deferred | — | The reviewer did not reproduce a crash at those callers. Review them as distinct boundaries when a concrete adopter case warrants it. |
| F4 | Missing real apply and close-injection coverage | yes | completeness | deferred | — | Real apply reaches the tested reader before writes. Temp close is inside the ownership try/finally. The declared R2 variants cover serialization and replacement; general fault injection remains future work. |
| F5 | File failure may leave an updated report ref | yes | hardening | deferred | — | Phase 4 owns the interrupted publication control and its recovery diagnostic. The Phase 1 page claim is scoped to the output file. |
