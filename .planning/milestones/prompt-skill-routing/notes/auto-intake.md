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

## 2026-12-20: native phase checker dropped

Owner instruction, in chat: "drop it", after the native checker (phase_tool.py
milestone) refused to start phase 2 without a verified phase 1 record, which
needs agy usage evidence that cannot be observed. For phase 2, phase 3 and the
close, no phase-N-approval.json, phase-N-progress.json, verification.json or
attestation is written. Each phase keeps its spec, a ruling recorded in the
spec, focused tests, one independent review round and a plain numbered
record. Phase 1 gets a plain record now; its committed native files stay as
history.

## 2026-12-20, phase 3 live-run fixes

The first live Claude Code run reported every turn `unrouted`. The owner
answered "Approve all" to:
- fixing the directive so every turn declares, and naming `${DVT_PYTHON:-python3}`;
- counting a Claude `/<skill>` prompt as use of that skill;
- rerunning the four Claude turns;
- trusting the rehearsal folder in Codex for its four turns, with the entry removed afterwards.

The coordinating session relayed the owner's instruction not to set
`devtools.componentScopeApproval`. A changed `scope.json` digest goes to the
owner, and the hook is not skipped without the owner's approval for that round.
