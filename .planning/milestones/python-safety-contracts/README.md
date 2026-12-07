# Python safety contracts across phases

Proposed on 2026-12-06. Claude Code recommends approval of the plan at SHA-256 `85cd7e9d16919ba826f74f2b74ebbca3e05d521af60dc8447231ef06ccbbba8f`. The owner approved that exact draft on 2026-12-06. [Plan gate record](001-plan.md)

- [Milestone plan with the Phase 6 amendment](notes/python-safety-contracts-plan.md) · [Owner amendment](002-plan.md)
- [Catalogue of checks for Python and coding-assistant workflows](notes/check-catalog.md)
- [Phase 1 draft spec and reproduced failures](notes/phase-1-spec.md)

## Roadmap status

| Phase | Deliverable | Status |
|---|---|---|
| 1 | Fix and preserve two public failure paths | Complete locally. See [Phase 1 record](005-phase-1.md) |
| 2 | Find related exception and cleanup paths | Complete locally. See [Phase 2 record](007-phase-2.md) |
| 3 | Register and replay safety contracts | Complete locally. See [Phase 3 record](009-phase-3.md) |
| 4 | Carry decisions through phases, takeover and PR | Complete locally. See [Phase 4 record](011-phase-4.md) |
| 5 | Measure adoption, liveness and memory | Complete locally. See [Phase 5 record](013-phase-5.md) |
| 6 | Write the GitHub Pages guide with Claude Code Fable 5.2 | Complete locally. See [Phase 6 record](015-phase-6.md) |

All six phases are complete locally. See the [delegated milestone close](016-close.md) and [question sweep](notes/close-sweep.md). The GitHub Pages source is ready. Publication and the full CI matrix follow an owner-authorized merge.

## Independent review

- [Initial completed review](notes/reviews/plan-r2/review.md) and [12 dispositions](notes/reviews/plan-r2/FINDINGS.md).
- [Review of the repairs](notes/reviews/plan-r3/review.md) and [three follow-up corrections](notes/reviews/plan-r3/FINDINGS.md).
- [Final focused review](notes/reviews/plan-r4/review.md) and [remaining phase-spec decisions](notes/reviews/plan-r4/FINDINGS.md).

The first launch attempt stopped at login. The three completed reviews used the released process-phase review helper with Claude Code Opus. The reviewed drafts remain local. The earlier ledgers identify local repairs by digest pending publication in Git.
