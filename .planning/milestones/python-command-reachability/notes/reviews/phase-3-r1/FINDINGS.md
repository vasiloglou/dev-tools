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
| F1 | Definition-time factory call lost both witness and gap | yes | blocking | fixed | e6199c9b3357ec67cff83d859272f2aa2fc500e9 | test_forwarding_factory_has_definition_time_witness |
| F2 | Wildcard imports could shadow a factory or its wraps binding | yes | hardening | fixed | e6199c9b3357ec67cff83d859272f2aa2fc500e9 | test_forwarder_binding_after_star_import_stays_unknown |
| F3 | An unsupported decorated console root lost legacy body results | yes | completeness | fixed | e6199c9b3357ec67cff83d859272f2aa2fc500e9 | test_unsupported_console_wrapper_keeps_legacy_body_and_gap |
