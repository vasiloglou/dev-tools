# Findings ledger: pr-73-r1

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
| F1 | Level 3 instructions omitted the extraction skill available to supported GND 0.6.x users. | yes | hardening | fixed | 77e1457 | The v0.6.0 tree ships gnd-extract and lacks gnd-populate. The skill, reference and site now name the legacy route. Both fresh-clone evidence cases exited 0 on the pinned judge. |
| F2 | The rules page described the install block as GND 0.3.1 from a tag. | yes | completeness | fixed | 77e1457 | Compared the caption and adjacent test-version text with the actual pinned command, corrected both, and removed the unnecessary version qualifier on guarded-rule syntax. Historical capture captions retain the versions actually used. |
