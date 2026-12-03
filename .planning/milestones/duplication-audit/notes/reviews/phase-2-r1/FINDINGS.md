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
| F1 | Publishing evidence moves the observed ref and falsely invalidates the audit | yes | blocking | fixed | Round 2 brief | Compare bound product inputs when only the branch tip moved. Refuse changed product inputs or rewritten ancestry. |
| F2 | Generic spec brief asks for an incompatible output and permits unrelated context | yes | blocking | fixed | Round 2 brief | The new dedup subject renders the restricted packet and JSON contract. The checker verifies the rendered brief. |
| F3 | Non-Python deletion requires review | yes | completeness | rejected | — | The owner specifically requires reviewer coverage for every non-Python product change. A pure Python removal demonstrates the mechanical zero-additions case. |
| F4 | Index contents do not have to match the candidate commit | yes | hardening | fixed | Round 2 brief | Check the actual catalog, generated module pages and graph against the candidate. Keep the required refusal when the current index changes. |
| F5 | A new same-name definition before its predecessor points at the wrong line | yes | hardening | fixed | Round 2 brief | Map unchanged physical lines before assigning the remaining occurrence count. |
| F6 | Non-object reviewer JSON raises an internal error | yes | hardening | fixed | Round 2 brief | Validate metadata and answer shape before reading fields. |
| F7 | Insufficient coverage for existing modules, same names and subsequent repairs | yes | completeness | fixed | Round 2 brief | Added downstream tests for separate same-name methods and repair preserving the old round. Live rehearsal remains in phase 3. |
| F8 | A Markdown bullet cannot retain a finding | yes | hardening | fixed | Round 2 brief | Accept an optional bullet before the documented disposition. |
| F9 | Small repeated helpers | yes | completeness | deferred | — | The revision helpers deliberately have different ancestry requirements. Further unification has no demonstrated effect; revisit at close. |
