# Findings ledger for close-r2

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Range and mandatory checks could be read as sharing a revision | yes | completeness | fixed | 918a62ac | Verified the range revision is the parent of eff2c082. The clarification names both revisions and the commands they cover. |
| 2 | Earlier budget omits the additional close review | yes | completeness | fixed | 918a62ac | Compared the original allowance, the subsequent owner decision and the two complete runner receipts. Count the truncated attempt and the complete review separately. |
