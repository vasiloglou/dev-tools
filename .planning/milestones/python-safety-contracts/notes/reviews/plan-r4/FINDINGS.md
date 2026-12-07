# Findings ledger: plan-r4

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
| F1 | Fixture and collection changes need distinct acceptance cases | yes | hardening | deferred | — | Phase 3 spec must pin the applicable pytest configuration, conftest, fixtures and collection options from the accepted base. A verified candidate-only change exits 1. A fixture change accepted on the target invalidates prior evidence and the refreshed successful run exits 0. Inability to verify a required input exits 2. |
| F2 | Multiple candidate artifacts could be mistaken for independent evidence | yes | hardening | deferred | — | Phase 4 spec must allow inheritance only from the protected target or an independently trusted runner with matching inputs. Any number of candidate-written claims still requires replay. Make the two-forged-artifact rejection an explicit C4 acceptance case. |
| F3 | Missing report bytes and rerun outcomes need separate cases | yes | completeness | deferred | — | Phase 4 spec must distinguish recovery inspection from verification. Inspection identifies missing evidence. Verification reruns when available and takes the replay result. A selected case exits 2 if it remains unverified and replay cannot run. |
| F4 | Provenance prose omits the last repair round | yes | completeness | rejected | — | The round briefs and this README establish the review lineage. Rewriting the plan’s provenance sentence would change the exact bytes Claude approved. |
