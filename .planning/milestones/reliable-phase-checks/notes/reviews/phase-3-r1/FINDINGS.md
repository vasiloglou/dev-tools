# Findings ledger: phase-3-r1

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
| F1 | An unrelated DEC can waive any verified finding | yes | blocking | fixed | 4a32a498c978793bcece50599df66877fe5167be | The wave corpus reproduces the old unrelated DEC acceptance. The proposed marker scopes the ruling to the base, changes and named refusal. A re-audited modification of candidate bytes now refuses. |
| F2 | A historically accepted planning rename fails successor admission under the stricter path check | yes | blocking | fixed | 4a32a498c978793bcece50599df66877fe5167be | The Git fixture verifies that a previous version judged only the destination. The original receipt replays without allowing a new acceptance of that rename. |
| F3 | Reserved planning Markdown, same-phase aliases and case variants can use the rename exception | yes | hardening | fixed | 4a32a498c978793bcece50599df66877fe5167be | The product checks the numeric phase, both reserved names and evidence path components without relying on filesystem casing. The Git fixture attempts a protected plan rename. |
