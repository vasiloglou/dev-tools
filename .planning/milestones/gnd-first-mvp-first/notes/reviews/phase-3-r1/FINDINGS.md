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
| F1 | Imported non-regex functions and local names were treated as regex engines. | yes | blocking | fixed | f32a60fc | The binding and local scope cases distinguish imported matchers from shlex.split and shadowed names. |
| F2 | A type annotation supplied the only apparent call. | yes | blocking | fixed | f32a60fc | The signature and call context controls require a direct body call. |
| F3 | The audit inferred the first parameter and missed renamed or transformed bodies. | yes | blocking | fixed | f32a60fc | The position, selection and forwarding cases check the parameter and its uses across assignments. |
| F4 | Unpacking hid compiled patterns. | yes | blocking | fixed | f32a60fc | Pattern cases cover unpacking, local and module bindings and containers. |
| F5 | Header extraction and a type test looked like second parses. | yes | hardening | fixed | f32a60fc | Boundary cases distinguish input versions and ordinary non-parsing predicates. |

All [eight examples](../../phase-3/reproduction.md) were replayed on both revisions. The [final selection](../../phase-3/repaired.ids) includes the additional regressions. The review covered cb7dfb2a. No subsequent opinion was authorized.
