# Findings ledger: pr-190-r12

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
| F1 | Some successor fixtures fail before isolating their intended rule | yes | hardening | open | | Partial. A require trace in an isolated beast-3 copy put wrong-parent and gap at the check equality on original roadmap.py line 582. Off-topic-parent reached the ancestry guard at 556 and stale-check reached the freshness and binding guard at 576. Reject the claim that all four fail at pin equality. |
| F2 | Steering test deduplicates unacknowledged notices | yes | hardening | open | | test_pr190_exchange_sources exited 0 on beast-3 with a None-returning stub and one call for two observations. The sent set is updated before delivery. Dispatch documents advisory steering and no required retry. Same concern as round 9 F2. |
| F3 | Preview tests use the historical manifest | yes | hardening | open | | Both early DuckDB preview variants still exited 0 with the shipped source example replaced by an empty object in a disposable beast-3 clone. RAW reads the planning corpus. This does not establish a gap in every packaging check. Same as round 9 F3. |
| F4 | Preview base syntax and write scopes need clarification | yes | completeness | open | | On beast-3 decode accepted the printed object and rejected a bare ref with invalid-manifest. Neither write list covered its check.json evidence path. The example promises preview only, which works. Clarify the object syntax and extra scope needed for replacement. |
| F5 | Grant mismatch tests accept a successful wait | yes | hardening | open | | Both changed-limit and changed-selection returned 1 and held saved run authority on beast-3. Substituting code 0 and wait after invoke in a disposable test still satisfied the assertions. This is a test gap only. |
