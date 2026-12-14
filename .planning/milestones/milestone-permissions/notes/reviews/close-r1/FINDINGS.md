# Findings ledger for close-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Earlier observation used different grant bytes | yes | blocking | fixed | 60fbe8774ebd8ee318c6c43261e37cfaf8a55933 | The close-local-result note records actual local inference, installed hashes, refusal and unchanged spend on 0.2.26. |
| F2 | Status was not a verdict and review limits were incomplete | yes | blocking | fixed | 60fbe8774ebd8ee318c6c43261e37cfaf8a55933 | The verdict table and sweep name the exact later repairs and the absence of an independent opinion on them. |
| F3 | Missing CI and transient routing limits | yes | completeness | fixed | 60fbe8774ebd8ee318c6c43261e37cfaf8a55933 | The final sweep records both the isolated result and the unverified full matrix. |

The three numbered comments correspond to F1–F3. The initial close evidence is preserved at 0d72d69a.
