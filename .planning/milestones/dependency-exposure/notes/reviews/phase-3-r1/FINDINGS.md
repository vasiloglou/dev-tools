# Findings ledger for phase-3-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Indirect new bindings made the report overstate coverage | yes | blocking | fixed | c139686d | A re-export and a guarded definition both turned the alert into an extra with complete coverage. Qualify new indirect bindings and withhold unsupported negatives. |
| F2 | A moved helper from a surviving file earned first credit | yes | blocking | fixed | c139686d | Moving ask from a retained policy module produced one first match. Test removal from both retained and deleted modules. |
| F3 | Mapping pattern rest names and global writes escaped competing binding checks | yes | hardening | fixed | c139686d | Either competing binding alongside a function produced an unjustified first match. Exercise both forms. |
| F4 | Empty misses looked conclusive despite incomplete comparison | yes | hardening | fixed | c139686d | A relative import gave partial coverage and an empty miss list. Distinguish unknown totals and verified lower bounds. |
