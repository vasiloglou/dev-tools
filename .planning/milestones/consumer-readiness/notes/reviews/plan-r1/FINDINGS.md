# Plan review · first round

Reproduced by comparing the preserved draft in b155b400 with the cited readers and controls. The classifications reflect the impact on testable gates. Fixes apply to the design only. The original opinion covers the original drafts.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Candidate unavailable as release | yes | blocking | fixed | 412b7b04 | Latest tag 0.2.14 lacks the new mode. P2B now binds the tested commit and package digest. |
| F2 | Provider settings leak | yes | blocking | fixed | 412b7b04 | setup.py provider_settings opens local settings. T6 adds read traps and §6 restricts resolution. |
| F3 | Missing delivery evidence | yes | blocking | fixed | 412b7b04 | delivery_sources omits coders. T1 explicitly binds a second delivery root. |
| F4 | Startup authority | yes | blocking | fixed | 412b7b04 | Default unknown rows prevented silence. G5 tests permission and target transitions. |
| F5 | Legacy choices | yes | hardening | fixed | 412b7b04 | False rules and declined sync units lack a dated exception. G3 preserves them while T2 reports gaps. |
| F6 | Schema ambiguity | yes | blocking | fixed | 412b7b04 | No intent precedence or effective date. §6 records both. Test grace at and after expiry. |
| F7 | Route conflicts | yes | blocking | fixed | 412b7b04 | Resolver maps Conflict to 1. C25 now agrees. InvalidInput remains 2. |
| F8 | Inherited events | yes | blocking | fixed | 412b7b04 | Codex supports main checkout handlers. C26 reports unknown to avoid duplication. |
| F9 | Migration verdicts | yes | hardening | fixed | 412b7b04 | G3 and G4 omitted named paths. Added explicit downgrade and bad intermediate commit outcomes. |
| F10 | Recovery scope | yes | blocking | fixed | 412b7b04 | usage_accounting.py line 502 retains unknown history. G2 now tests four scoped statuses. |
| F11 | PR coverage | yes | hardening | fixed | 412b7b04 | Nine rows lack PR data. G2 owns enforcement evidence, with a phase 1 local-only legend. |
| F12 | Repeatable verification | yes | blocking | fixed | 412b7b04 | P2 lacked a single-project invocation. G2 now compares it to roster mode. |
| F13 | Replay limits | yes | hardening | fixed | 412b7b04 | Manual reports are data. G4 explicitly limits public claims. |
| F14 | Self-adoption | yes | hardening | fixed | 412b7b04 | The released workflow writes future records. §4 excludes activating the new policy here. |
| F15 | Pins and callers | yes | hardening | fixed | 412b7b04 | Catalog locks both skills. V2 adds test_tools.py and C27 separates versions. |
| F16 | Mode and digest | yes | completeness | fixed | 412b7b04 | Draft mode preceded the delegation. Updated the binding with the changed plan to keep native validation possible. |

## Convergence

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Claude | 16 | 0/16 | 9/16 | blocking | CHANGES_REQUESTED |

No prior repairs. One completeness finding. No trend yet. One remaining plan call within the two-call cap.
