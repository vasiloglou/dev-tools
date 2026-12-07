# Findings ledger: phase-5-r1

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
| F1 | Runtime mislabeled as triage and seeded denominators missing | yes | blocking | fixed | bd1be89 | Field measures are unavailable. The known observation reports command runtime and each group has explicit counts. |
| F2 | Natural journal fixture lacked the project mapping and setup | yes | completeness | fixed | bd1be89 | Retained the config and journal bytes, setup and invocation. Reran the disposable Git fixture. |
| F3 | Direct-child cleanup leaves descendants and can wait again | yes | hardening | fixed | bd1be89 | Readme and result scope explicitly limit the recipe to a direct child without descendants. The outer harness has a separate 10-second timeout. Process-tree supervision is outside the example. |
| F4 | Registry size mislabeled as a live-object count | yes | hardening | fixed | bd1be89 | Clarified exact registry size, whole-process allocation deltas, measurement overhead and separately held references. |
| F5 | Advisory recommendation lacks a cited accuracy test | yes | completeness | fixed | bd1be89 | Cite Phase 2 tuning and both holdbacks. Label the deliverables as example scripts. |
| F6 | Initial observation described as cold, warm order is only approximately balanced, and runner is from source | yes | completeness | fixed | bd1be89 | Scope the first observation per selection and disclose cache treatment. Five alternating warm pairs necessarily have an odd count. Source bytes match the packaged copies. |
