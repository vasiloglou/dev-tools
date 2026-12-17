# Findings ledger: pr-190-r16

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
| F1 | Some invalid successor fixtures stop at mismatched proof pins | yes | hardening | open | | Partial. In a disposable beast-3 clone a trace of require placed wrong-parent and gap at roadmap.py line 586. Off-topic-parent reached the ancestry check at 560 and stale-check the freshness and binding checks at 580. The claim about all four is too broad. Same as round 12 F1. |
| F2 | The preview fixture reads a historical manifest | yes | hardening | open | | Both early DuckDB preview variants exited 0 after replacing the source example with an empty object in the disposable clone. RAW reads the planning corpus. The claim about the entire suite is too broad since test_sync.py line 723 reads the shipped example and the parity inventory pins it. Same as round 12 F3. |
| F3 | Branch base wording suggests a bare string | yes | completeness | open | | On beast-3 decode accepted the printed object and rejected a bare refs/heads/main with invalid-manifest. Clarify preview.md lines 28–29. Same syntax issue as round 12 F4. |
| F4 | Grant mismatch assertions allow a successful wait | yes | hardening | open | | Changed-limit and changed-selection both returned 1 and held saved run authority. Substituting code 0 and wait after invoke in a disposable clone still satisfied the assertions. Test coverage gap only. Same as round 12 F5. |
