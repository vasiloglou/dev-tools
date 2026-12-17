# Findings ledger: pr-190-r17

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
| F1 | Repair refusal can release an unaccepted measured turn | yes | blocking | fixed | 77534fe2 | On beast-3 a no-edit implementation with repair requested and repair limit zero recorded a completed turn and three charges. It exited 0 with wait repair and released the slot without a receipt. With edits the same refusal exited 1 and retained ownership. Preserve evidence of a completed turn across repair preparation. Regression coverage in `test_pr190_round17_refusal[noop]`. |
| F2 | Partial debit allows repeated capture charges without starting work | yes | blocking | fixed | 77534fe2 | With positive limits and the controller balance exhausted, two invocations each exited 0 with wait controller and zero active slots. Capture cost rose from zero to one and then two. Only qualification appeared in usage. The charges persisted, contrary to a literal reading of “discarding” in the review. The defect is repeat spending without work or reconciliation. Regression coverage in `test_pr190_round17_refusal[partial]`. |
| F3 | Final report omits verified inputs on attachment and exchange | yes | hardening | open | Live PyRel attachment completed with verified=- despite four sources on its ticket. With rule-backends paused until both backend decisions arrived, phase-3 produced a receipt and close completed but the final report listed only contract and duckdb. Same as round 14 F3. |
