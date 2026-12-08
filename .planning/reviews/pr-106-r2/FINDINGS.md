# Findings ledger: pr-106-r2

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
| F1 | Active Claude Desktop 2.1.335 refused | yes | blocking | fixed | pending commit | The adapter validates versioned rows by required fields and counter rules. A 2.1.335 import and report replay regression now succeeds. |
| F2 | Auto mode still conflicts with the prompt boundary | yes | blocking | fixed | pending commit | The phase table and owner-gate section now require arming and a fresh driver turn before implementation. Delegated approval carries through that boundary. |
| F3 | Early Stop can omit later usage | yes | hardening | open | — | Reviewer reproduced an early synthetic Stop. A separate controller lifecycle hardening phase is needed. |
| F4 | Initial current-version test omitted report replay | yes | completeness | fixed | pending commit | The regression now replays a private snapshot with both writer versions. |
| F5 | Coverage writer shows adapter reference version | yes | completeness | rejected | — | The docs intentionally define this as the adapter reference, with source versions retained per row. |
