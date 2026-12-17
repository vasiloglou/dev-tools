# Findings ledger: pr-190-r14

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
| F1 | Predictable refusals after input preparation consume a reservation | yes | blocking | fixed | 0521970c | With PyRel capture limited to zero the run exited 1 before spending any coding charge. With auto false and close-ruling denied after completed phases it exited 1 after one review charge. Each left only an untracked inputs.json and one active slot. Denying inputs before preparation exited 0 with no active slot. The hold protects real edits. Address avoidable writes before refusal or reconcile only proven preparation effects. Regression coverage in `test_pr190_round14_preparation`. |
| F2 | Preview declares eligibility when only the topic contains a base input | yes | blocking | fixed | 0521970c | Gave DuckDB a main ref base and advanced its topic to the contract producer revision while main lacked that revision. Preview showed phase-1 eligible with contract and corpus verified. Dispatch returned wait base inputs. The preview must check the actual base, as required by preview.md line 41. Regression coverage in `test_pr190_round14_base`. |
| F3 | Final verified list omits inputs after attachment or exchange | yes | hardening | open | | A live PyRel attachment completed with verified=- despite a ticket containing contract and corpus. Pausing rule-backends at phase-1 until PyRel and Soufflé closed produced a phase-3 receipt and completion but verified listed only contract and duckdb. Reporting gap only. The attachment case recurs from round 13 F7. |
