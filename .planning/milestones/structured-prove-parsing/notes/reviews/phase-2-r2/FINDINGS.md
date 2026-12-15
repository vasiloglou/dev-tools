# Findings ledger: phase-2-r2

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
| F1 | CRLF fence closure | no | hardening | rejected | c75568df | _prove_document normalizes CRLF before _prove_lines. test_visible_methods writes CRLF for every case including fences and checks both public commands. |
| F2 | A nested goal label discards a sibling | yes | blocking | fixed | 46e16389 | test_prove_nested_goal_sibling detects the missing method for G2 |
| F3 | Comment removal synthesizes a heading | yes | blocking | fixed | 46e16389 | Both test_prove_heading_marker variants require the original marker separator |
