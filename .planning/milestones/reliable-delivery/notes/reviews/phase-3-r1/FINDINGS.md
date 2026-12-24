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
| F1 | A source-only export accepts a manifest whose model digest is null, a number or malformed text | yes | hardening | fixed | a6cbff3be4492bacc2c6077d1b88f45acedcef2c | Seven values in `test_decision_manifest_controls`, which failed before the repair |
| F2 | A broken policy link is read as a source-only export and a pipe blocks the check | yes | hardening | fixed | a6cbff3be4492bacc2c6077d1b88f45acedcef2c | The same test covers missing, linked, folder and pipe inputs. The old builder exited 0 on the link and timed out on the pipe. A missing or folder model already gave a clean refusal, so that part did not reproduce |
| F3 | The commit instructions omit the files a new pin rewrites | yes | completeness | fixed | a6cbff3be4492bacc2c6077d1b88f45acedcef2c | `CONTRIBUTING.md` now names every file the build changed |
| F4 | Results bypass, a failing GND beside a valid manifest and several refusals were not tested | yes | completeness | fixed | a6cbff3be4492bacc2c6077d1b88f45acedcef2c | Added to both manifest tests, with the stray import removed |
