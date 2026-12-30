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
| F1 | CRLF expansion rejected by evidence reader | yes | blocking | fixed | 19b6b018a91543561de31dd65ee9fe80b7876550 | test_progress_r1_crlf and test_roadmap_evidence_crlf cover exact expansion and reject mixed or staged changes. |
| F2 | Legacy gap approvals with a changed plan set cannot finish | yes | blocking | fixed | 19b6b018a91543561de31dd65ee9fe80b7876550 | test_legacy_gap_completion exercises both valid historical approvals and substitution. |
| F3 | Global ignores disagree with the verification cleanliness check | yes | hardening | fixed | 19b6b018a91543561de31dd65ee9fe80b7876550 | test_roadmap_evidence_global_ignore varies only the active global excludes file. |
| F4 | Roadmap guide requests objective checks without an active binding | yes | hardening | fixed | 19b6b018a91543561de31dd65ee9fe80b7876550 | Step 6 limits the command to bound work. The legacy cases and document parity exercise the boundary. |
| F5 | Roadmap filenames use two different selectors | yes | hardening | fixed | 19b6b018a91543561de31dd65ee9fe80b7876550 | test_roadmap_evidence_plan_glob excludes the overlapping filename. |
| F6 | Dependency evidence represented as positive overlap | yes | completeness | fixed | 19b6b018a91543561de31dd65ee9fe80b7876550 | test_stage_evidence checks actual overlap, explicit permission, observed linkage, GND reversal and unconditional refusal. |
