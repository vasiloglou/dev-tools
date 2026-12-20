# Intake: prompt-skill-routing

## 2026-12-20: leaner protocol for phases 2 and 3

Scope: phases 2 and 3 of this milestone. Owner instruction, in chat: "make
phase 2 and 3 leaner we don't need all this overhead"; on the draft, "yes and
please don't over do it by running full regression tests too often, only in
the end".

Delegated (auto=true) for phases 2 and 3:

- Spec rulings, and amendments that leave scope, paths and requirements
  unchanged, are recorded as delegated approval. Other in-scope repairs are a
  dated note in the record, not an amendment.

Unchanged and still the owner's:

- Plan amendments, changes to scope, paths or requirements, commits, pushes,
  merges, releases and anything posted to GitHub.
- One `--no-verify` approval per phase, asked once at its start. It covers the
  implementation commit and the review-fix commit while the staged hook
  refuses scope.json changes (#231).

Process:

- Scope pins, scope rulings, reach evidence and the component index are
  refreshed once, before the phase's implementation commit.
- One independent review round on the finished diff. Fixes get a regression
  test. There is no follow-up round, and the record names the fixes as
  unreviewed.
- Checks are focused, on beast-3: the phase's own test files, plus the parity
  run once at the end. The broader regression of neighbouring test files runs
  once, at the end of each phase. A full-suite run still needs the owner's
  explicit request for that run. A red that also fails on main is noted, not
  investigated.
- Native attestation is not pursued: agy usage cannot be captured, so phase
  records are written without it and say so.

Scope trims, applied in each phase's spec as owner-ruled deferrals:

- Phase 2 keeps O5 to O7: routing policy and the Codex adapter. The refactors
  refactor-tool-name-rule, refactor-sync-name-check and refactor-prompt-size
  move to a later milestone. R6 (journal bound) stays only if it is a few
  lines; otherwise it is deferred.
- Phase 3 runs four live scenarios per harness: continuation, a short
  approval, a topic change and an explicit skill request. They are judged by
  reading the journal and the transcript; there is no automated grader.

Declined: none. Phase 1 stops at edced280, verified and not attested.
