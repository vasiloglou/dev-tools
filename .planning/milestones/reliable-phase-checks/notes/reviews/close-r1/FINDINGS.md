# Findings ledger: close-r1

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
| F1 | Recorded coder-attribution commands omit the script path | yes | hardening | fixed | b485e7433c87d7bfa927d9945b2588198371f89a | The close addendum gives the actual tool location and the five successful root-relative reruns at the frozen tips. |
| F2 | The distributed close-suite command lacks an explicit decision and adjacent exit record | yes | hardening | fixed | b485e7433c87d7bfa927d9945b2588198371f89a | The delegated close addendum records checkout, exact command, exit, worker settings, and the limit of the distributed run. |
| F3 | Historical wave recovery has no local tracking reference separate from issue #90 | yes | completeness | fixed | b485e7433c87d7bfa927d9945b2588198371f89a | The local wave-recovery follow-up names the plugin maintainer, target and verification conditions. |
| F4 | The first run’s four cases are not self-contained in the repair evidence | yes | hardening | fixed | b485e7433c87d7bfa927d9945b2588198371f89a | The complete sanitized failing log includes command, checkout, exit, test IDs and diagnostics. The addendum relates each failure to its phase change. |
| F5 | Current-byte review coverage for the close repair is not explained in the evidence | yes | completeness | fixed | b485e7433c87d7bfa927d9945b2588198371f89a | The addendum specifies which repair bytes the close round read and which are supported by local gates. It preserves the one-round limit. |
