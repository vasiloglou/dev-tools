# Phase 1 findings

Gemini requested changes. The pre-repair controls ran on beast-3. See [regression evidence](../../phase-1/review-controls.md).

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Array regression misclassified as scope drift | yes | hardening | fixed | 5e6df727b367587d43b702c00872ebd0ea2b2559 | Use the approved replacement digest. Check a behaviorally equivalent adapter and the exact old-array failures. |
| F2 | Literal non-ASCII names depend on ambient locale | yes | hardening | fixed | 5e6df727b367587d43b702c00872ebd0ea2b2559 | Supply literal UTF-8 and check lookup under a different default encoding. |
| F3 | Manifest aliases evade ownership check | yes | blocking | fixed | 5e6df727b367587d43b702c00872ebd0ea2b2559 | Freeze conflicts before baseline comparison. Require zero writes on noncanonical paths, collisions and aliases. |

## Convergence

Budget of two substantive rounds. Stop after round 2 or earlier on majority completeness or a majority of findings caused by the previous repair. Two consecutive flat or rising counts with falling severity also stop review. Reproduce remaining issues with executable controls.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Gemini | 3 | 0/3 | 1/3 | Unrated | CHANGES_REQUESTED |
