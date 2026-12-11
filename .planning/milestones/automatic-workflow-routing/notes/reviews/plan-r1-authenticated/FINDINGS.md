# Findings ledger: plan-r1-authenticated

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Roadmap skill forbids model invocation | yes | blocking | open | — | Current main has the flag and manual-only wording in source and generated dvtp. Claude Code documents the effect. Assign phase 1 the entry contract and release migration. Preserve ordinary fixes and existing owner gates. |
| F2 | Baseline and dependency map need reconciliation | yes | blocking | open | — | Remote and local origin/main agree at 476b7f00, ten commits past the planning baseline and 185 ahead of HEAD. phase_tool.py changed. Re-inspect dependency homes on the pinned baseline before the gate. Main advancing during the review does not invalidate the verified plan digest. |
| F3 | Cross-harness skill-load evidence has an unresolved prerequisite | yes | blocking | open | — | Gate B can mark observability blocked only after phase 1. Gate D requires proof from both harnesses. Move a minimal positive and negative trace check ahead of delivery and require an owner ruling if either harness cannot provide evidence. Codex observability itself remains unverified. |
| F4 | Hook-configuration upgrade cases are absent from Gate B | yes | blocking | open | — | Phase 1 excludes hook files and phase 2 owns their mutation. Gate B needs preview, no-op rerun, conflict, coexistence and stale hook path cases. A versioned path is present in this checkout's existing usage hook. |
| F5 | Global delivery setting cannot represent mixed delivery | yes | hardening | open | — | Phase 1 has a single delivery field. README supports repository-only sync for Codex and project-scoped plugin delivery in Claude Code. The mixed case follows from those options. README does not explicitly promise mixed routing. Recommend per-harness delivery and an adopter upgrade fixture. |
| F6 | Live replay needs an executable scoring rule | yes | hardening | open | — | Gate D already freezes prompt cases, expected outcomes and a run budget. It should also explicitly freeze repetitions, scoring thresholds and the treatment of missing or failed traces, with a grader command deciding the exit. |
| F7 | Hook error and changed-trust outcomes are unspecified | yes | hardening | open | — | Codex skips changed non-managed hooks until trusted again. Claude Code supports a configurable block-on-error mode and Codex documents calls can proceed after failure. Verify failure direction and diagnostics for each supported harness. A programmatic Codex trust probe was not established. |
| F8 | Adoption obligations and instruction-file ownership are incomplete | yes | hardening | open | — | #117 names obsolete namespaces and required PR check setup. Current phase setup creates the trial pointer and later checks it. Assign both doc requirements and test that either setup order preserves the pointer. |
| F9 | Plan status still predates the review | yes | completeness | open | — | The wording was accurate when the draft was written. Update status and cite this round together with the substantive amendment. Keep the reviewed bytes intact until then. |
