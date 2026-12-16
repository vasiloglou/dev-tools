# Findings ledger for plan-r1

Compared the reviewed plan at f20b77f9 with the released behavior and checks on 2026-12-15. Each row concerns acceptance of the existing scope.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Incomplete decision matrix | yes | blocking | open | — | Lines 33–37 specify one example while line 51 requires stale and invalid cases. phase_tool.py supports both md and json. | agy | add | O1 | phase-1 | ENTRY needs a unique answer for each case. | none |
| F2 | Lifecycle and privacy tests lack owners | yes | hardening | open | — | Line 75 lists four controls absent from the gate rows at 93–95. check_phase already rejects child-only runs. | agy | add | O5 | all phases | Keep regressions visible across hand-off and replay. | none |
| F3 | Replay source and journal isolation unspecified | yes | blocking | open | — | Lines 65–67 omit journal selection. usage_accounting.py import accepts one journal and usage_controller.py ledger reconciles every retained run. | agy | add | O4 | phase-3 | Separate helper inputs before promising recoverable counts. | none |
| F4 | Later consumers and isolated gates implicit | yes | hardening | open | — | Lines 47–63 name first consumers only. Lines 93–95 lack installed checks. phase_tool.py obligation_map rejects repeated IDs. | agy | add | O5 | all phases | Name downstream checks while retaining unique declarations. | none |
