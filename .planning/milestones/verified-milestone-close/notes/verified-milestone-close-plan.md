# Verified milestone close in resume prompts

On December 17, 2026 the owner approved the simplified architecture for [#176](https://github.com/vasiloglou/dev-tools/issues/176). This amendment supersedes the duplicate verifier design at 4d771bb1. The original plan ruling, phase ruling, test observations and reviews retain their original scope and digests. See [the owner instruction](auto-intake.md).

**Goal** — On “resume”, show which milestone closed and where to inspect its accepted residuals, even after a correction and routine maintenance. Leave phase authority tied to the current revision.

**Completion** requires O1–O4 in the single required phase, the independent close review, a question sweep, a separate owner ruling and a verified numbered close record. An unknown result on the positive example fails the milestone.

dvt-mvp {"version":1,"outcome":"Resume demo after a verified correction and maintenance without reviving a phase","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py -k verified_close_resume","expected":"Both submit callbacks report demo closed at 003-close.md and its original commit with a residual reference and unknown phase and gate after close, correction and maintenance","checkpoint":"First focused run or 90 minutes of phase-1 implementation, whichever comes first"}

dvt-close {"phases":["phase-1"],"questions":["Which close and correction forms did both installed callbacks recognize and which stayed unknown?"],"requirements":{"routing":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py -k close","parity":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k parity_verified_close_solo"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k verified_native_close","trigger":"At milestone close on beast-3 with focused tests only","reason":"Exercise both installed providers and historical refresh."}}

## 0. Binding design rules

- **Observation only.** Never use completion for approval, execution, write access, delegation or spending. Keep the existing guard and the owning workflow independent of the prompt.
- **Evidence before inference.** Require an unambiguous committed ruling, matching record and unchanged evidence. On uncertainty omit the close. Never copy a prompt, free-form prose or private data into context.
- **One portable reader.** Keep the deployed companion self-contained, bounded and read-only. Preserve opt-in, provider and worktree isolation. Apply the seven [standing design rules](../../../../.devtools/project.md#standing-design-rules) by name at the spec gate, including paired plugin coverage.

## 1. Scope, sources and authority

The original reproduction showed the phase-only reader losing the closure after 003. The first implementation duplicated the verifier in the submit handler. The amendment removes that duplicate and keeps the four obligations.

| ID | Source and observed constraint | Proposed obligation and proof |
|---|---|---|
| O1 | #176, Reproduction and Requested behavior 1–2. [Earlier routing spec D3–D4](../../automatic-workflow-routing/notes/phase-2-spec.md) limits prompt fields. | Phase 1 demonstrates closed state, original provenance and residual visibility in both clients. |
| O2 | #176, Requested behavior 2–3. [Record format](../../../../skills/milestone/process-phase/references/milestone-record-format.md) covers append-only records, rulings and the close. | Phase 1 verifies continuity and refuses edits, ambiguity, reopening and succession. |
| O3 | #176, Requested behavior 4. [Routing plan §§2, 6](../../automatic-workflow-routing/notes/automatic-workflow-routing-plan.md) and [phase record 003](../../automatic-workflow-routing/003-phase-2.md) separate context from permission. | Phase 1 preserves revision binding, privacy, latency and guard results. |
| O4 | [Project gates](../../../../.devtools/project.md#gates) and [plugin contribution rules](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins). | Phase 1 ships tested shared behavior, paired probes, upgrade guidance, index and generated packages. Close rechecks routing and parity. |

## 2. Proposed behavior

Submit an ordinary resume prompt through each installed `UserPromptSubmit` handler. In a disposable Git worktree, commit `001-phase-1.md`, `002-AB2.md` with stale review text, an owner-approved `003-close.md`, a digest-bound `004-close-records.md`, then unrelated maintenance. Use scoped subjects and record trailers as in #176. Include one accepted residual. Check every revision.

Use the record-format owner ruling below for demo. Commit its plan and one accepted residual in the close record's body (no structured sweep). Decode both clients' `additionalContext` against these independent expectations. C1 and C3 denote the full Git IDs introducing records 001 and 003.

| Revision | Phase and gate | Expected fields |
|---|---|---|
| 001 | phase-1, recorded | Top-level milestone demo and revision C1, completion absent |
| 002 | unknown, unknown | No milestone, revision or completion |
| 003 | unknown, unknown | Only the completion object below added to the unknown context |
| 004 and maintenance | unknown, unknown | Same completion plus nested correction count 1 and latest record 004 |

```json
{"completion":{"milestone":"demo","state":"closed","record":"milestones/demo/003-close.md","revision":"C3","residuals":{"count":"unknown","source":"milestones/demo/003-close.md"}}}
```

After 004 add `corrections` inside completion with only `count` and `latest` (here `milestones/demo/004-close-records.md`). After a second valid correction expect 2 and the 005 path. Never emit a list or copy record content. Repeat the sequence under both `.planning` and `my plans`. Resolve evidence paths from the repository root and emit paths relative to the selected planning root. All other context keys retain their current meaning.

### Native close

Keep a single authority. The installed milestone close command first runs the existing verifier. After success it atomically stores a private, versioned receipt outside the repository. Bind it to the resolved worktree, planning root, original close revision, record, digest, evidence paths and accepted residual count. Derive the count from the verified question sweep. The receipt grants no authority. A cache failure must never convert a refused close into a verified one or break an otherwise valid close.

On an existing checkout, after cloning, or after losing the receipt, use the installed milestone refresh-close action with the milestone and terminal phase. Locate the unique close introduction and run the same verifier through the historical Checkout there. Do not reset the checkout or treat later corrections as a new close. Until verification succeeds omit native completion. Never execute project code or refresh during prompt submission.

### Resume and continuity

Keep phase and guard logic independent. On unknown milestone phase, inspect bounded first-parent history from pinned HEAD. Stop at the newest milestone event. Allow unrelated maintenance and consecutive, single-file, append-only close-records corrections with a successful command and the original record path and SHA-256. Omit completion on unsupported history, ambiguities, altered or reverted evidence, dirty relevant files, reopening, a successor or changed HEAD. Validate the receipt and evidence against the immutable close. Recheck the workspace before reporting. No free-form text enters the output. Keep the existing 1.75 s timer and 2 KiB output ceiling.

### Legacy compatibility

Only support the documented owner-approved record format for the issue example. Require a scoped close commit, matching trailer and header, a successful command, and a separate owner ruling on the exact cited canonical plan and its digest. Reject native markers and conflicting evidence. Never reinterpret failed native proof as a legacy approval. Keep the record reference with unknown residual count. Earlier AB2 text has no authority.

## 3. Dependencies and artifact homes

Use milestone_state.Checkout, Milestone and phase_verification.close_record for native proof. Keep the portable routing companion independent of project imports. Keep local receipts outside Git. Store public test observations under evidence/phase-1.

## 4. Required phase and criteria

### Phase 1 — Report a verified close on resume

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}

One phase covers O1 display, O2 evidence continuity, O3 separation from permission and O4 delivery through both plugins. The [phase spec](phase-1-spec.md) defines the focused checks.

## 5. Documentation, skills and compatibility

Document refresh on a fresh checkout, the supported legacy form, residual references and unknown results. Rebuild both plugins from their shared sources.

## 6. Risks and controls

Keep receipts private and worktree-specific. A repository file cannot assert native verification. On missing, invalid or stale evidence, omit completion. Do not widen phase approval or write permissions.

## 7. Out of scope

No new reviewer, native proof parser in the hook, migration of old records, broad CI, tag or publication.

## 8. Execution, approval and review

The owner authorized supervised Codex implementation and local commits. Stop agy reviews. Preserve prior records and the procedural plan ruling. The amendment does not confer a native approval or close the milestone.

## 9. Verification story

Use focused regressions on beast-3 for the issue sequence, verifier receipt and refresh, refusal and continuity, installed routing and guard behavior. Count added production lines against d0d8f97a before integration and the PR base e1ec714d after integration in skills, agents and devtools, including parity and release tooling, excluding generated copies, tests, planning and documentation. Maximum 499.

## 10. Owner decisions and open questions

The owner accepted explicit refresh for existing native closes and the size cap. Carry any unverified delivery or close checks into the phase evidence.
