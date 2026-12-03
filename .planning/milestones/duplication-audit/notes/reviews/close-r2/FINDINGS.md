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
| F1 | Restart abandons installed or unreviewed product changes | yes | blocking | fixed | 78792e6 | Both pre-fix cases reproduced. The repaired gate rejects both before allocating a retry. |
| F2 | Future renderer updates may invalidate frozen briefs | yes | hardening | deferred | — | The question sweep assigns the plugin maintainer a compatibility check before the first change to the released renderer. |
| F3 | First close ledger identified its preparation commit as the review | yes | completeness | fixed | 78792e6 | Both independent rounds are retained in this commit. The first ledger now cites the commit carrying the actual independent opinion. |
| F4 | Shared paths duplicated in scope checking | yes | hardening | fixed | 78792e6 | Both checks call wave_shared_paths. |
| F5 | Legacy restart silently ignored and repeat behavior undocumented | yes | hardening | fixed | 78792e6 | Legacy restart refuses. Instructions document that each explicit restart creates a separate attempt. |
| F6 | Recovery and state-movement tests missing | yes | completeness | fixed | 78792e6 | The focused gate covers an accepted wave, interrupted acceptance, unrelated STATE.md changes, direct product edits and an empty commit. The unrelated STATE case originally exercised the phase context. Close-r3 F1 records its replacement by a guard-specific assertion in d160b38. |
