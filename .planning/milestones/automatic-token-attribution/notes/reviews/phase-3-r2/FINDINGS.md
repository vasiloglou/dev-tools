# Findings ledger: phase-3-r2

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
| F1 | Abandoned open driver keeps blocking restore | yes | hardening | deferred | n/a | Both installed copies refused after a dead session from another assignment. The following turn was implementation. Required no-open guard. Owner to consider separate abandoned-run recovery before relaxing it. |
| F2 | A later unadmitted interruption prevents release | yes | hardening | deferred | n/a | In both packages restoration exited 1 and the next ordinary row stayed implementation. The spec preserves assignments on interruption. Owner to consider an explicit recovery route, keeping the failure guard. |
| F3 | Legacy terminal instructions lack an isolated regression | yes | completeness | deferred | n/a | Removing the final paragraph from a disposable dvtm coders copy left the guidance test green. Installed parity checks the file digest. Check all delivered copies at close and assign permanent text coverage to the owner of guidance maintenance. |
| F4 | Unborn branch handling assumes show-ref --exists support | yes | hardening | deferred | n/a | Simulating unsupported option exit 129 on an unborn branch caused both packages to refuse and include the synthetic worktree path in stderr. No actual old Git version tested. Guided restoration requires a committed record. Owner to consider portable diagnostics in Git compatibility work. |
