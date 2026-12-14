# Findings ledger for close-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | The review cut off during phase 3 | yes | blocking | fixed | 8450c632 | The review reports losing 319,231 bytes. The reconstructed input was 510,813 bytes with rules. Round 2 uses 124,324 bytes. Check the final marker, phase 4 count and both questions in the response. The transport cutoff itself was not measured independently. |
| 2 | The first three review ledgers were absent | yes | completeness | fixed | 8450c632 | Compare both file inventories. Round 2 includes all four original opinions and ledgers. This supplies the history without extending the phase opinions to later changes. |
