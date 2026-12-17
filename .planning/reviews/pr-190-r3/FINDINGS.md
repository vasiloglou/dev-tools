# Findings ledger: pr-190-r3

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
| F1 | The live status fixture omits held PyRel | yes | hardening | open | | Instrumented dvtm journey on beast-3 showed worker=- and wait-capacity for PyRel despite its held slot. It did not show eligible as predicted. The injected snapshot omits PyRel and the test only checks its later coordinator report. |
| F2 | Clone fixture does not exercise original grant transfer | yes | hardening | open | | Logged unequal saved common_sha256 values on the two clones. The fixture denies exclusive ownership with a new local grant. dispatch.py checks equality before reconciliation. A successful transfer across paths remains unproved. |
| F3 | Journey reads a planning copy of the manifest | yes | hardening | open | | Both journeys still exited 0 after invalidating the source example in a disposable clone. Separate plugin and sync checks cover delivery and the current copies match. The journey alone cannot detect drift. |
| F4 | Missing exit assertions for changed selection and limit | yes | hardening | open | | Both real invocations returned 1. Substituting code 0 and report wait after invocation still satisfied the remaining test assertions. No incorrect production exit observed. |
| F5 | Supervisor event and wakeup contract underspecified | yes | hardening | open | | dispatch.py calls steer_changed only after host.wait returns and reads event.get("attempt"). dispatch.md does not specify a wakeup on an external revision. The test supplies a synthetic notification. The proposed kind field is not required by settle. |
