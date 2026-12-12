# Phase 3 round two

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Hyphenated rate-limit with a structured HTTP 400 can escape the stop terms | yes | hardening | deferred | — | Reviewer supplied no ID. The synthetic payload returned turn_failed with halt false. No further launch is authorized. Remove the entire launcher in R4. Never reuse for live work. |

The verdict was APPROVE. The sole hardening observation touches a repaired line. The self-inflicted ratio is 1/1 and the same-seat count fell from two to one. Stop review under §8. The two historical failed attempts did not encounter this message. The summary replay and the independent masked review stand.
