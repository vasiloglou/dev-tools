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
| F1 | Missing Codex turn at registration | yes | hardening | fixed | 5d1646c7 | test_delegated_review_f1. A start could create an unusable binding. The proposed corrupt observation did not follow, since measure_trace already returned unconfirmed_child. Reject missing turns at creation and preserve an existing binding. |
| F2 | Provider models were pseudonymized | yes | blocking | fixed | 5d1646c7 | test_delegated_review_f2. Eight public names became aliases. Recognize bounded families and keep private suffixes aliased. Replace synthetic T1 names with public models. No new pricing entitlement. |
| F3 | Cross-phase total also appeared as unassigned | yes | blocking | fixed | 5d1646c7 | test_delegated_review_f3. Unassigned showed 150 without an unassigned call. Keep the total at project scope. |
| F4 | Duplicate delivery hid exhaustive detail | yes | blocking | fixed | 5d1646c7 | test_delegated_review_f4. A repeated driver observation left a matching summary active and made a conflicting one trusted. Use the same trace issue policy for coverage and completeness. |
| F5 | One disputed bucket counted twice | yes | blocking | fixed | 5d1646c7 | test_delegated_review_f5. Conflicting totals for the same members produced two unknown rows. Collapse the dispute once per membership, scope, harness, bucket and detail. |
| F6 | A mismatched trace mutated the journal | yes | blocking | fixed | 5d1646c7 | test_delegated_review_f6. A foreign session, checkout or turn added an unbound gap. Refuse mismatched evidence before writing. Keep the gap for a genuinely unknown parent. |
