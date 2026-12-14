# Findings ledger for phase-5-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Empty matches could open a scope | yes | blocking | fixed | 39d15db2b4f08adb74195143727568123086759f | Total subset decline, policy-denied changed ref and later grant expansion now require actual selected coverage. A refusal leaves no new standing action. |
| F2 | Independent once stalled on prior spend | yes | blocking | fixed | 39d15db2b4f08adb74195143727568123086759f | Tests check spent standing allowance, independent bounds, missing proof and refusal of standing dispatch. |
| F3 | Ordinary standing revocation or expiry suppressed fresh once | yes | blocking | fixed | 39d15db2b4f08adb74195143727568123086759f | Both clients exercise fresh one-time intake. Original verified once resume after standing expiry already worked. Existing inactive standing markers cannot be relabelled. |

See the [ruling](../../phase-5-review-ruling.md) for convergence and scope.
