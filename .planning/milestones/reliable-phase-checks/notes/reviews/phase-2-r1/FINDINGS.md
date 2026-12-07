# Findings ledger: phase-2-r1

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
| F1 | An effective hook at a custom sync destination refuses phase entry | yes | blocking | fixed | b70954d6b3cc13fae18400755bc07763153a2e23 | The real sync fixture tests status and first advance from a path containing spaces, using the receipt and using only configuration. |
| F2 | An older delivered hook is reported missing and its proposed installer refuses | yes | hardening | fixed | b70954d6b3cc13fae18400755bc07763153a2e23 | The real plugin fixture exercises both Python cases. A known legacy hook that works remains effective. An unavailable launcher reports outdated and points to update inspection. |
| F3 | Pre-entry instructions are nested under reachability-only guidance | yes | completeness | fixed | b70954d6b3cc13fae18400755bc07763153a2e23 | Both delivered workflows now put their check in Step 0. |
