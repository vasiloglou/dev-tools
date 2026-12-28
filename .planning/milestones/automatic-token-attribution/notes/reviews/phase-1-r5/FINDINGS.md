# Findings ledger: phase-1-r5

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
| F1 | Colon after emphasis let a marked command inherit reader | yes | blocking | fixed | d50c4e9abda8793c3fdabdff018d92da23167099 | On both packages at 6bb48834 and a4dd9f6f the three prompts credited reader/phase-1 instead of project. Unformatted and punctuation-inside controls held. test_automatic_attribution_planning r4-F1 includes installed hook examples and all skill names across wrappers, prefixes, separators and file controls. |
