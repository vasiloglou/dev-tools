# Findings ledger for PR #78, round 1

Reviewed and independently checked at 387920030d8ff28b99d19d7897aff05d1c6d2228. The owner decides disposition of open findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Stale callback after reassignment in if and literal for | yes | blocking | open | — | Runtime called other in both fixtures. Forward returned helper in both. The loop returned no gaps and marked other outside modeled paths. The candidate report was advisory. The two-arm control also returned an impossible witness. |
| F2 | Tests without GND | yes | hardening | open | — | A Python interpreter with pytest and without GND, with no gnd on PATH or GND_PYTHON override, produced 30 failures and one pass in test_reachability.py. |
| F3 | Unreachable overload group blocks an unrelated root | yes | hardening | open | — | CLI exited 2, reporting multiple definitions of demo.conv:conv. |
| F4 | Flat-layout default indexes a local virtual environment | yes | hardening | open | — | CLI exited 2 on duplicate get_provider in a vendored dependency under .venv. |
| F5 | Path-growing recursion reaches the documented bound | yes | hardening | open | — | Runtime called walk four times. Static query exited 2 on the context limit. No precision increase proposed under D4. |
