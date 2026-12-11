# Findings ledger for phase-1-r3

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A missing committed receipt escaped validation when its path was absent from the diff. | yes | blocking | fixed | 684c7277ec171073398aca6395748cabedc3678d | Reach gate snapshot. The gap-wave CLI regression covers a missing receipt and reuse of unchanged committed bytes. |
