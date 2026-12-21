# Findings ledger for plan-r1

The reviewed plan at 16da7f998303f8a3ea76666f84b3732c19a5892d has SHA-256 e04655a5d140fb58eca4920eaa8aadf433db34d46459d7ece4d4c85735f527f8. The first retained draft has 1,790 words, five obligations and five gates. Its phase 1 section has 141 words, five obligations and zero gate rows, SHA-256 4b65a35a7751a745aab774d847a2335610bcdb8a35ac5b6c0be55364ec633268. There is no prior revision or spec. The released planning reader and prerequisite check exited 0 on beast-3 with complete history.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Schema success omits inventory limits | yes | hardening | open | pending | The pilot lines 9–11 describe live flags. The fixture at test_usage_controller.py lines 169–182 selects them by fault only. | claude | add | O4 | phase-1 | Separate live and static evidence. | none |
| F2 | Previous CLI lacks an export gate | yes | blocking | open | pending | Section 4 calls only for real 0.179.0. Both real exports succeeded in isolation on beast-3. | claude | add | O3 | phase-1 | Protect the previously measured CLI. | none |
| F3 | Close can omit decision cases | yes | blocking | open | pending | The original controller command selects the existing file with no new node required. | claude | add | O2 | phase-1 | Make omitted decision cases fail collection. | none |
| F4 | Unattended caller hides failures | yes | hardening | open | pending | Controller lines 1051–1054 combine causes and 1198–1204 mask ordinary refusals. | claude | add | O4 | phase-1 | Separate safe diagnostics from private errors. | none |
| F5 | Existing command remains passive | yes | completeness | open | pending | Prior spec line 52 forbids client start. Section 2 retains exit 0 for a valid root. | claude | add | O1 | plan gate | State the exception and default explicitly for owner review. | none |
| F6 | Unrelated additions undefined | yes | hardening | open | pending | The exports share four statuses and ten server requests. Controller lines 604–636 handle only selected cases. | claude | add | O1 | phase-1 | Make new enum and request cases testable. | none |
| F7 | Probe lacks a measured bound | yes | completeness | open | pending | Section 1 lacks argv, size and time. Repeated both real exports in an empty home. | claude | add | O1 | phase-1 | Set feasible limits from observations. | none |
| F8 | First consumer and binding paths differ | yes | completeness | open | pending | Released phase_tool.py lines 2295–2302 require exact names for Boolean bindings. The three structured decisions use different functions. | claude | add | O2 | plan gate | Distinguish first outcome from structured model proof. | none |

One seat reported eight findings, including three completeness findings and zero caused by prior repairs. No trend is measurable. The owner authorized one round.
