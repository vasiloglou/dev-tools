# Findings ledger: pr-73-r2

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
| F1 | Receivers on 0.6.0–0.6.6 cannot verify v2 extraction evidence. | yes | hardening | fixed | 4c62b4e | On 0.6.0 the original fresh-clone v1 case succeeded and the v2 case failed. Writer and receiver instructions now name the v2 minimum, and failed v2 verification prints the required version. Both cases exited 0 on real 0.6.0, 0.6.7 and 0.7.1 binaries with the appropriate expectations. |
| F2 | The fresh-clone test exercised the installed verifier without covering the oldest receiver. | yes | completeness | fixed | 4c62b4e | The test now checks the receiver's own version for the old-reader case and asserts the diagnostic and absence of waivers. Tested the oldest accepted runtime, minimum v2 reader and exact CI pin. A 0.7.1 receiver also accepted v1 evidence made with the 0.6.0 bundle. CI installs the full commit pin. |
| F3 | The experiment outcomes docstring named the former pin. | yes | completeness | fixed | 4c62b4e | Removed the obsolete version qualifier and regenerated the plugin copy and component index. Build and strict index checks exited 0. |
| F4 | Updating a component's reread field replaces the previous note. | yes | completeness | rejected | — | The components skill defines this single field as the latest reread and explicitly requires updating it. Git retains the previous notes. |
