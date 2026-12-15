# Phase 1 findings

Gemini requested changes. The pre-repair controls ran on beast-3. See [regression evidence](../../phase-1/review-controls.md).

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Partial or failed verification can reach application | yes | blocking | fixed | b0350c839112879e4ab39630195ebd040148fd05 | Check incomplete inputs, failed reports and matching model identities before any copy. |
| F2 | Occupied destination and stale success rows | yes | blocking | fixed | b0350c839112879e4ab39630195ebd040148fd05 | Require a new subtree, compare observed outcomes and recompute coverage after drift. |
| F3 | Formatting-dependent control mutations | yes | hardening | fixed | b0350c839112879e4ab39630195ebd040148fd05 | Vary formatting and verify the contrary rule and checker refusal without relying on an exact source substring. |

## Convergence

Budget of two substantive rounds. Stop after round 2 or earlier on majority completeness or a majority of findings caused by the previous repair. Two consecutive flat or rising counts with falling severity also stop review. Reproduce remaining issues with executable controls.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Gemini | 3 | 0/3 | 2/3 | Unrated | CHANGES_REQUESTED |
