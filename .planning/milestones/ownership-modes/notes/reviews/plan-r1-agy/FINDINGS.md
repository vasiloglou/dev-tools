# Findings ledger for the first plan review

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Premature live policy switch | yes | blocking | fixed | 8617ba24 | Released verify refuses unknown formats. Plan §5 and test D defer live activation and test both readers in isolation. |
| 2 | Errors could be mistaken for missing ownership | yes | blocking | fixed | 8617ba24 | Missing exporter and mapping both raised Pending. Missing sources raised KeyError. Duplicate mode selected the last value. Spec §6 and A distinguish these. Actual ontology_search reads the snapshot, so test that consumer. |
| 3 | Stale and duplicate warnings | yes | hardening | fixed | 8617ba24 | The start and confirm paths retain previous fields. Spec §6 now selects current_warning exclusively on reuse. B counts stderr emissions. |
| 4 | Incomplete test matrix | yes | completeness | fixed | 8617ba24 | Compared original §8 against each case. Added A–D cases using the real md and json choices from phase_tool.py. |
