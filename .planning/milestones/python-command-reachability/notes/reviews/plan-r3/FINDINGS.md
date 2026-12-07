# Findings ledger: plan-r3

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
| F1 | Short gate rows omit required identity checks | yes | hardening | deferred | — | P1 and P2 specs discharge §2 and §4 with an explicit pinned-identity differential and revision-named interface control. |
| F2 | Short P3 row omits named gaps and some forwarding forms | yes | hardening | deferred | — | P3 spec verifies the gap, advisory status, keyword forwarding and successful wraps in addition to the short gate row. |
| F3 | Short P4 row abbreviates mandatory diagnostics and joined outputs | yes | hardening | deferred | — | P4 spec verifies every §4 diagnostic and both result combinations before completion. |
| F4 | Computed name and unbound name are distinct controls | yes | completeness | deferred | — | P2 spec requires both negative cases plus bound alias, slice comparisons and span witnesses. |
| F5 | Local argv mutation alone misses cached summaries | yes | hardening | deferred | — | P2 spec requires the interprocedural before-and-after control. |
| F6 | Dispatch fixture needs to fit the selected grammar | yes | completeness | deferred | — | Phase 1 corpus and spec pin direct argv guard patterns before implementation. |
| F7 | Normal path order lets an installed shadow lose | yes | hardening | deferred | — | Phase 1 spec requires a winning preload and an incomplete result. |
| F8 | Observed argv zero can differ from an installed script path | yes | completeness | rejected | — | The approved design intentionally normalizes argv zero. Phase 1 pins the bare console name through a literal oracle and documents the scope. |
| F9 | A focused run could skip selected GND tests | yes | hardening | deferred | — | P1 compatibility and P2–P4 acceptance require the pinned engine and recorded execution. |
| F10 | Runtime-only acceptance lacks a missing-engine control | yes | hardening | deferred | — | P1 spec requires a successful runtime-only run in an interpreter without GND. |
| F11 | Minimum project interpreter version belongs in the ruling | yes | completeness | deferred | — | P1 decision records Python 3.11+ and the public reference documents it. |
