# Findings ledger: close-r2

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
| F1 | Provisional ledger repair references are not Git commits | yes | hardening | fixed | 752502c | Replace provisional references throughout the milestone ledgers. The underlying documentation repair is at b252c2d. |
| F2 | Shipped skill text sends readers to unverified hook setup | yes | blocking | fixed | b252c2d | Direct the installed skill to verified stream integrations and require a local synthetic check for terminal hooks. |
| F3 | Live evidence version and release fixture verification differ | yes | hardening | fixed | b252c2d | Public docs and the sweep identify 0.1.56 live evidence and 0.1.57 fixture coverage separately. |
| F4 | The live pricing pages can change after the review date | yes | hardening | fixed | b252c2d | Retain the USD scenario source URLs, check date, exact figures and card SHA-256. Later page revisions remain possible. |
| F5 | The stop instruction omits the stream controller | yes | completeness | fixed | b252c2d | Stop the controller or disable the configured hook, and omit review journal capture. |
