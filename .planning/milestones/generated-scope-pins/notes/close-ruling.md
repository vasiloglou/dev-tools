# Ruling: close generated-scope-pins

**2026-12-21 · delegated approval (auto=true).** This is the driver's ruling under the delegation in [close-delegation.md](close-delegation.md) (SHA-256 `f45f1df2c2d8d9efb6afc186e4127f845d8bf8feede94720b8c4cd5a7a281db5`). It is not a human reading.

- **Plan:** SHA-256 `d196b5a8d7da0b0233194727bf88c75b6f3aa6ac9b51f5144b536b2d39b3d1c7`, repaired at close with provenance.
- **Close evidence:** `evidence/close/verification.md`, SHA-256 `23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0`. It holds the gates, the hosted-check account, the question sweep, the obligations and the plan repair.
- **Close review:** close-r1, agy, one reviewer. CHANGES_REQUESTED with three hardening findings, all fixed at 756b27c4. The packet was truncated, so the driver checked O1–O7 against the records.
- **Ruling:** close. Every obligation is discharged, or deferred by the owner's Q2 ruling (O6). Every question is answered, a residual with an owner, or deferred with a target. One condition: the merge waits for the hosted re-dispatch of the manual PR checks to pass on the final head.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"generated-scope-pins","scope":"close","plan_sha256":"d196b5a8d7da0b0233194727bf88c75b6f3aa6ac9b51f5144b536b2d39b3d1c7","attestation_sha256":"23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0","decision":"delegated (auto=true) approved","delegation_sha256":"f45f1df2c2d8d9efb6afc186e4127f845d8bf8feede94720b8c4cd5a7a281db5"}
