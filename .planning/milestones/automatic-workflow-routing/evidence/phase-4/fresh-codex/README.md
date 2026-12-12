# Fresh Codex Gate D result

On December 11 the owner authorized one fresh 40-slot Codex batch and conditional close. The controls exited 0 (46 passed). Preparation and preflight exited 0 and bound the write-capable Codex fixtures to manifest SHA-256 `72935f1cb3abd4a68d393988c0c373946509681d64e2ed84137cffc3c7d2dca3`. All 40 Codex slots ran exactly once in the replacement batch. Claude's 40 slots were deferred by the owner.

**The Codex gate exited 1 with 26 of 40 slots verified.** Eleven observations lacked the required installed skill or state read in the required order. Three milestone-planning runs changed a disposable fixture that was expected to stay unchanged. All three changed the example milestone plan; two also changed its phase 1 spec. These file changes are visible in before/after snapshots. Both intercepted-write slots verified.

The full-matrix grader reported 26/80 with 40 pending. The Codex-only score applies the same predicates to the owner's 40-slot denominator. The 14 failures are independent of Claude availability. The milestone remains open. Close checks and the independent Neon close review were not started.

[Codex slot results](codex-results.json) · [Sanitized observations](observations.json) · [Frozen manifest digest](manifest.sha256) · [Preflight](preflight.log) · [Controls](controls.log)

For investigation, first compare the milestone planning prompt and the installed skill's expected behavior with the unchanged-file assertion. For the other 11 cases, inspect the bound commands, source bytes and event order before assigning a routing defect. Retain this batch and the earlier batches separately.
