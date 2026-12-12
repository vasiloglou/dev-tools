# Findings ledger: plan-r4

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
| F1 | Phase 1 installer does not locate the other harness’s plugin reader | yes | hardening | deferred | — | Phase 1 spec gate: name an explicit or harness-supported plugin-root locator from either side, verify the selected version and identity, and test an offline plugin fixture and the real path in A0. The current proposal stops without writing when the reader cannot be located. |
| F2 | Upgrade without setup requires an unnecessary intake trace | yes | hardening | deferred | — | Phase 1 spec gate: grade no workflow execution and no mutation as the expected outcome. A trace with no skill load and a trace with intake refusing are both valid. Keep A9’s deterministic refusal test. |
| F3 | Independent plugin versions could have different effective defaults | yes | completeness | deferred | — | Phase 1 spec gate: decide whether to apply the same comparison across every dual-harness selection and test different version defaults if included. Confirmed the current comparison is scoped to mixed delivery. No default mismatch was demonstrated. |
