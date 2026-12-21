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
| F1 | The link name is literal even when planning_dir differs | yes | hardening | deferred | — | Direct workflow_scope variants on beast-3 accepted .planning and refused plans. D1 and plan section 7 deliberately retain the literal boundary. Documented on the site. Owner to consider configuration-aware aliases in a later routing milestone. |
| F2 | Only dvtm ran T4 and the refresh case | yes | completeness | fixed | 5e809ce5 | The original run had 12 cases. Parametrized both reader paths. The extended selection exited 0 for 24 cases. |
| F3 | Guards checked the cause alone | yes | hardening | fixed | 5e809ce5 | Assert the exact link in workflow-check and scope-refresh diagnostics for all ten guard inputs per reader. |
| F4 | Guide omits root location and ancestor wording | yes | completeness | deferred | — | Site now states both limits. Added the docs/.planning refusal in both plugins. Owner to carry the remaining build.md clarification to the next guide update. |
