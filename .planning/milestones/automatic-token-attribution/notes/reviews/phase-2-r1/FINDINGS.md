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
| F1 | Missing project or added keys disable capture | yes | hardening | deferred | n/a | Both plugins accepted each edited form at 8270ae67 and ignored it at 67813397. All 16 revisions of each script through 245bee81 wrote project and only the known keys. Both revisions accepted the original no-activation form. A missing project in a historical run is distinct from an arm entry. Owner to consider nonstandard manual imports separately at close. Do not infer project identity here. |
| F2 | Matrix alone misses removal of the legacy null review guard | yes | completeness | deferred | n/a | The 28 cases exited 0 even with the baseline truthiness check. Synthetic installed optional review after 3702285b arm returned setup_unavailable and kept both journals byte-identical. The mutant recorded observed and changed both. Retain this discriminator in phase 3 reviews under F6 with both harnesses. |
| F3 | Redundant automatic facts and procedural manual precedence | yes | completeness | deferred | n/a | Deleting opt_in or journal_state separately still selected unknown for valid opt-in. Reversing opt_in prevents arm and submit. No wrong assignment reproduced. Phase 3 restoration will cover the separate prior opt-in and current manual state and use independent controls for those facts. Record the redundancy at close. |
