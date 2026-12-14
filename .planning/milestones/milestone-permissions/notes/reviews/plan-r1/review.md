The plan file's SHA-256 matches the brief (`d2350ce8…3a26`), and HEAD is `f1b498de7c8d`. Nothing was written, staged or sent. "Plan" below means `.planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md`.

## 1. Findings

**F1 (blocking; C1, A1 against A3). A second milestone cannot reuse a grant without a new owner interaction.**
- Plan lines 9, 11, 61, 63, 89, 105, 177.
- The plan pins each permitted worktree by location and filesystem identity, says a new linked worktree needs a scoped addition through the owner channel, and makes a branch change raise its own question.
- `git worktree list` shows every milestone here in its own worktree and branch (`.codex/worktrees/<milestone>/dev-tools` on `codex/<milestone>`); `skills/milestone/process-milestone/SKILL.md:181` requires topic branches.
- Consequence: the second milestone's worktree does not exist at first enrollment, so the second start always produces a worktree addition and a branch question. A1's "zero repeated permission questions" holds only in the 2A fixture that pre-enrols both worktrees.
- Reproduce: `git worktree list`, then read the lines above.

**F2 (blocking; C2). The owner-proof mechanism cannot be built from what §3 lists.**
- Plan lines 61, 77, 178.
- Helpers import only the standard library, and the parity gate runs `python3 -I -S -B` (`devtools/ci_local.sh:50`). The standard library has no public-key signature check, and a grep of `skills/` and `devtools/` finds no signing code.
- A symmetric key would have to be readable by the verifier the agent launches, so it is not "unavailable to the agent".
- Today's "owner channel" is any non-empty string (`review_tool.py:1626-1628`), and the installation is taken from an environment variable, a flag or the script's own path (`skills/workflow-routing/scripts/setup.py:428-438`). Line 61 rules out exactly those sources.
- Consequence: phase 2 needs an external signer or a new dependency that the plan does not name. If none qualifies, D3 disables reuse and A1 is unreachable, yet all five phases stay mandatory and phase 1 runs first.
- Reproduce: the grep and the cited lines. The standard-library limit is from knowledge, not a run.

**F3 (blocking; C2). Counters cannot be both owner-authenticated and debited by the helper.**
- Plan lines 63, 71, 77, 132.
- The debit is written by a process the agent starts, without the owner key. The "protected revision witness" names no protection; the existing one is a plain file written by the same user (`review_tool.py:1612-1624`).
- Consequence: restoring a counter and its witness together refills a balance undetected, so the "cannot silently refill" and rollback checks in 2B and R4 cannot be shown. The plan must say who the adversary is.
- Read only.

**F4 (blocking; dependency). Phase 4's bounded-route gate has no candidate and no fallback.**
- Plan lines 71, 77, 104, 138, 180.
- Reviewer launches carry no spend ceiling (`review_tool.py:710-733`); one launch makes many requests, bounded only by a timeout.
- The only local billing evidence says "Actual spend and subscription usage need a separate source" (`development-token-accounting/notes/close-question-sweep.md:5`).
- Enforcement must be demonstrated on a real control interface, a synthetic price is refused, and paid experiments are out of scope.
- Consequence: if no route qualifies, every review needs one-time permission, so A1 fails for the reviewer and phase 5 is blocked with no defined outcome.
- Read only.

**F5 (blocking; C3, A2). A2 does not say which kind of evidence satisfies it.**
- Plan lines 10, 28, 30, 99, 162, 181.
- "Inherited hook" and "one producer" are native-client behaviours. The symptom was not reproduced, native firing is "unverified" (`ask-phase-capture-hooks/002-phase-1.md:96,104`), simulated events "cannot remove this limit", and no live observation is authorized.
- Consequence: A2 either closes on a model of client inheritance nobody observed, or cannot close. D6 settles this but is gated at "Phase 5 and close"; it belongs at the plan gate. A1's question count has the same gap: it is helper output, not an observed conversation.
- Read only.

**F6 (hardening; A4). A local-only choice can be lost on resume.**
- Plan lines 12, 53, 65, 89.
- The plan does not say where a per-scope local-only or one-time choice is kept. Today it lives in `notes/auto-intake.md` in the checkout, and losing it falls back to local-only (`skills/milestone/process-phase/SKILL.md:461-468`).
- Consequence: with a matching standing grant, a lost note (new worktree, hand-off, clean) lets covered effects run against the owner's local-only choice.
- Read only.

**F7 (hardening; A3). The dimensions are not independent.**
- Plan lines 11, 55, 71.
- A reviewer change can change the billing route and so the budget question; a branch change implies a worktree change (F1). "Each changes only its own permission question" then fails outside a fixture that holds the others equal.

**F8 (completeness; C4). Installations with both plugins are not covered.**
- Plan line 162 requires 16 groups, which match the four solo milestone cells. The 12 dual cells in `tests/fixtures/plugin-parity/cells.json`, including `unbound/milestone/*`, are only "preserved".
- Consequence: a grant enrolled under one plugin and used under the other, or two helper versions side by side, has no required scenario.

**F9 (completeness). Two traceability gaps.**
- Plan line 75 links `phase-1-spec.md`, which is absent from this worktree (`ls` of `notes/`).
- The source table (lines 34-43) cites issue acceptance 1, 3 and 4 only; acceptance 2 has no source row.

## 2. Checked and found true

- Every cited path exists except `phase-1-spec.md` and the planned journey test.
- Every named function and class exists: `project_identity`, `worktree_roots`, `PanelCoordinator`, `cmd_run`, `watch`, `resolve_workflow`, `plugin_install`, `reconcile`, `route`, `close_check`, `SKILLS`, `Probes`.
- Both plugins are at 0.2.14; the eleven cited component ids are in the index.
- The parity gate reports 8 solo and 12 dual, as the plan says.
- The seven standing rules and the CONTRIBUTING anchor exist; the line 99 quote is verbatim (`ask-phase-capture-hooks/003-close.md:67`).
- The `dvt-close` line satisfies `close_check`'s shape: one declaration, four keys, terminal `phase-5`, slow command distinct from the requirements. I parsed it; I did not run close.
- 4A names a real gap: `review_tool.py _watch DIR` runs the argv stored in the round's `run.json` with no authority check (lines 1219, 2919).

## 3. Could not check

- The text of issue 144: there is no local copy and external calls are barred, so the A1–A4 mapping is unverified.
- The admission exit, "38 of 38 modules" and the index review result: I did not run those commands.
- Native Codex and Claude Code hook inheritance, and any CLI spend-ceiling flag: these need a live client or external documentation.
- The phase 1 spec: absent, and outside this review.

VERDICT: CHANGES_REQUESTED
