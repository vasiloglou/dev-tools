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
| F1 | The parity digest changed after phase 4 with no explanation | yes | completeness | fixed | fd7bd6c412c46bb5576d60734f6b05639adbfb45 | Merging main changed it. `target_merge` in verification.json shows that only the version file has a change that is not main's own |
| F2 | The rulings were added to a file that 005 pins | yes | completeness | fixed | fd7bd6c412c46bb5576d60734f6b05639adbfb45 | The pinned file is restored. study-rulings.md quotes the owner's answers and its digest is recorded |
| F3 | Counts alone do not show that the same tests fail on main | yes | completeness | fixed | fd7bd6c412c46bb5576d60734f6b05639adbfb45 | failures.txt lists the 33 tests and equals the two baseline files. The phase 1 baseline has no list and is now stated as a gap |
| F4 | The exit commands were not run one by one as written | yes | completeness | fixed | fd7bd6c412c46bb5576d60734f6b05639adbfb45 | Four separate runs of the plan's commands exited 0 |
| F5 | The sweep misstated truncation, shortened conditions and named a role | yes | completeness | fixed | fd7bd6c412c46bb5576d60734f6b05639adbfb45 | The text is corrected and each study has its evidence and gap. The part about names is rejected: this project defines the owner as the maintainer |
