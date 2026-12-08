# Auto intake

## 2026-12-08 · Resume

The owner invoked `@dvtm:process-milestone ask-phase-capture-hooks auto=true` in this chat. Delegation covers the plan, spec and close rulings for this milestone. The draft and two prepared review briefs establish a resumed run. Reviewer payload and destination authorization is pending. Local preparation is active. Optional coder maintenance is omitted.

| Scope | Evidence | Next action |
|---|---|---|
| Plan gate | Both plan review rounds are unrun. Round two matches the current plan and draft spec digests at base `425b570f8119c7c2d089d5d05472a17687eb4f63`. | Obtain owner authorization for the review scope and Claude Code destination, run round two, then record the delegated plan ruling. |
| Phase 1 | No sibling dependencies. The spec awaits the plan gate. The released commit-checks readiness inspector exited 0 for `origin/main`; the managed hook is active and reachability is enabled. The component search found `coders.capture` for reuse. | Finish the spec and its implementability sweep after the plan gate. Phase completion evidence is pending. |
| Close | Requires the completed phase, exit evidence and independent close review. | Evaluate after Phase 1. |

## 2026-12-08 · Reviewer authorized

In this chat the owner selected “Authorize plan, phase diff, and close reviews.” Use Claude Code with its existing sign-in, configured model `claude-fable-5-2` and a `high` effort ceiling. Authorized payload is the plan and draft spec, followed by the relevant phase diff and close evidence. Read-only access is scoped to relevant worktree files and excludes credentials and private traces and journals.

## 2026-12-08 · Plan review and capture readiness

Plan round two completed with changes requested. The original reviewed files are retained under that review round. The amended packet addresses the findings and must receive the next independent review before the plan ruling.

The managed Git hook readiness inspector exited 0. The existing Codex capture definitions in the primary checkout target dvtm 0.1.67, whose usage adapter does not retain the phase activation required by the 0.1.76 checker. The milestone worktree-specific capture check exited 1 on an absent phase binding. Proposed scoped setup uses the worktree's Codex submit and stop definitions, the compatible worktree script and a private milestone journal. Setup authorization and observed firing are tracked separately.

## 2026-12-08 · Worktree-local capture setup authorized

The owner selected “Authorize worktree-local hooks” in this chat. Added local Codex `UserPromptSubmit` and `Stop` definitions for the milestone worktree and checked that Git ignores the local settings. The events use the worktree's compatible `usage_capture.py`, the local Codex session trace root and a dedicated private journal. JSON and command help checks exited 0. Codex trust and a fresh measured turn are still required. Reviewer access excludes the journal and raw traces.

The authorized worktree and private journal are armed for the capture verification boundary. The arm command exited 0. Finishing the plan and spec rulings remains a prerequisite for product edits. An armed journal by itself does not establish submit or stop observation.
