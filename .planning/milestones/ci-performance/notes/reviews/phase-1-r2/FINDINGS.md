# Findings ledger: phase-1-r2

Gemini via agy requested changes. The coordinator reproduced the issues and checked the corrections locally. The second round read the first repairs. The final changes have no further external opinion.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | An inner timeout left descendants alive | yes | blocking | fixed | 2ee200f5 | A real child holding a pipe outlived its worker. The new regression checks cleanup when the inner timeout ends the worker immediately. |
| 2 | Malformed report containers broke CLI diagnostics | yes | hardening | fixed | 2ee200f5 | Container tests and malformed reports now reach normal refusal. |
| 3 | Class prefixes passed as module paths | yes | blocking | fixed | 2ee200f5 | Test a nested ID and reject a class suffix in the path. |
| 4 | Replay accepted changed original groups | yes | blocking | fixed | 2ee200f5 | Swap the two test_tools groups during validation. Original membership and unit binding prevent acceptance. |
| 5 | Whitespace-only capture options | yes | hardening | fixed | 2ee200f5 | Check empty and whitespace options while retaining disabled capture when the output flag is absent. |
