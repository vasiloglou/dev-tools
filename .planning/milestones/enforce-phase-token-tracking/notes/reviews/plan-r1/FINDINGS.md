# Findings ledger: plan-r1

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

F1 fixed by defining separate entry and completion predicates and real prompt boundaries. F2 rejected in part: the bundled Codex writer on this machine produced one observed row in a real App Server turn, replayed with 13,457 fresh input, 14,720 cache read and 9 output tokens; stock CLI writer limits are documented. F3 intentional under the owner's enforcement requirement; remediation is mandatory. F4 fixed with one shared default and explicit override. F5 fixed by the v1 optional activation timestamp and migration rule. F6 fixed by the partial counter rule. F7 fixed in the spec amendment. F8 adopted focused pytest.
