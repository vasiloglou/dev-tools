# Verified milestone close in resume prompts

**Status, 2026-12-16** — Evidence lane, draft for [#176](https://github.com/vasiloglou/dev-tools/issues/176). At drafting, the independent Claude Code review had not run because it requires a committed draft. The plan gate is pending. Codex is the driver. No phase has started.

**Goal** — On “resume”, show which milestone closed and where to inspect its accepted residuals, even after a correction and routine maintenance. Leave phase authority tied to the current revision.

**Completion** requires O1–O4 in the single required phase, the independent close review, a question sweep, a separate owner ruling and a verified numbered close record. An unknown result on the positive example fails the milestone.

dvt-mvp {"version":1,"outcome":"Resume demo after a verified correction and maintenance without reviving a phase","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py -k verified_close_resume","expected":"Both submit callbacks report demo closed at 003-close.md and its original commit with a residual reference and unknown phase and gate after close, correction and maintenance","checkpoint":"First focused run or 90 minutes of phase-1 implementation, whichever comes first"}

dvt-plan-review {"driver":"codex"}

dvt-close {"phases":["phase-1"],"questions":["Which close and correction forms did both installed callbacks recognize and which stayed unknown?"],"requirements":{"routing":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_workflow_routing_setup.py","parity":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Focused routing tests and installed parity cover phase work. The full suite checks repository integration at close."}}

## 0. Binding design rules

- **Observation only.** Never use completion for approval, execution, write access, delegation or spending. Keep the existing guard and the owning workflow independent of the prompt.
- **Evidence before inference.** Require an unambiguous committed ruling, matching record and unchanged evidence. On uncertainty omit the close. Never copy a prompt, free-form prose or private data into context.
- **One portable reader.** Keep the deployed companion self-contained, bounded and read-only. Preserve opt-in, provider and worktree isolation. Apply the seven [standing design rules](../../../../.devtools/project.md#standing-design-rules) by name at the spec gate, including paired plugin coverage.

## 1. Scope, sources and authority

The owner selected the evidence lane and requested planning on December 16. No delegation. Baseline `origin/main` at `e218f4fb8d8854fc47954e4c18044f1fd2a58fbd` matches the issue. No applicable dependency in the [roadmap](../../../ROADMAP.md).

The issue reports that only the first phase is recognized. Inspection confirms that [milestone_facts](../../../../skills/workflow-routing/scripts/prompt.py#L231) requires a phase-scoped HEAD before inspecting any record. [B5](../../../../tests/test_workflow_routing_hooks.py#L270) deliberately withholds stale phase facts. The issue reproduction remains to be run in phase 1.

| ID | Source and observed constraint | Proposed obligation and proof |
|---|---|---|
| O1 | #176, Reproduction and Requested behavior 1–2. [Earlier routing spec D3–D4](../../automatic-workflow-routing/notes/phase-2-spec.md) limits prompt fields. | Phase 1 demonstrates closed state, original provenance and residual visibility in both clients. |
| O2 | #176, Requested behavior 2–3. [Record format](../../../../skills/milestone/process-phase/references/milestone-record-format.md) covers append-only records, rulings and the close. | Phase 1 verifies continuity and refuses edits, ambiguity, reopening and succession. |
| O3 | #176, Requested behavior 4. [Routing plan §§2, 6](../../automatic-workflow-routing/notes/automatic-workflow-routing-plan.md) and [phase record 003](../../automatic-workflow-routing/003-phase-2.md) separate context from permission. | Phase 1 preserves revision binding, privacy, latency and guard results. |
| O4 | [Project gates](../../../../.devtools/project.md#gates) and [plugin contribution rules](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins). | Phase 1 ships tested shared behavior, paired probes, upgrade guidance, index and generated packages. Close rechecks routing and parity. |

## 2. Proposed behavior

Submit an ordinary resume prompt through each installed `UserPromptSubmit` handler. In a disposable Git worktree, commit `001-phase-1.md`, `002-AB2.md` with stale review text, an owner-approved `003-close.md`, a digest-bound `004-close-records.md`, then unrelated maintenance. Use scoped subjects and record trailers as in #176. Include one accepted residual. Check every revision.

At each of the last three revisions, decode `additionalContext`. Keep `phase` and `gate` at `unknown`. Add a distinct `completion` object with milestone `demo`, state `closed`, planning-root-relative record `milestones/demo/003-close.md` and the full Git revision introducing that close. Keep any correction reference separate. Preserve existing phase fields for a valid current phase. Omit completion when unverified.

Show accepted residuals by count and a stable reference to the verified sweep containing their details and owners. For older records without a structured sweep, point to the close record for residual review and mark the count unknown. Never infer zero from missing data. Test zero, one and multiple residuals. Bound references to validated local record or sweep locations.

### Evidence and ordering

1. Start from a fixed HEAD and configured planning root. Select the latest relevant milestone event in Git history across milestones. Ignore unrelated commits. Never order milestones by filename, timestamps or record number. Unsupported or ambiguous newer activity blocks fallback to an older close.
2. Verify a unique numbered addition bound to its commit, milestone, station and scope. Require close gate evidence and an explicit approved ruling with matching artifact path and SHA-256 as defined by the record format. Support the native cited `close-ruling.md` decision form as well, checking project, milestone, plan, attestation and any required delegation. A malformed native binding cannot fall back to a weaker form. Check cited close inputs against their committed bytes and current worktree. An earlier legacy ID need not satisfy today's phase grammar.
3. Accept only subsequent, consecutively numbered, separately committed corrections with matching identity and explicit path and SHA-256 evidence binding the original close. Verify every intervening correction. Preserve the ruling and original revision. Reject conflicting decisions, broken links and altered evidence, including a committed edit later reverted. A correction cannot create a missing ruling.
4. A later reopening, new phase, successor plan or other unresolved milestone activity suppresses the old close. Include planning changes before a numbered record and dirty relevant files. A successor's own verified close can then stand alone. Recheck HEAD before emission.

The issue's phase-shaped example alone supplies no structured close ruling. Use the record contract for the positive fixture and keep a bare phase-shaped close as a negative control. The native [close_record](../../../../skills/phase/process-phase/scripts/phase_verification.py#L580) rejects following records. Verify historical facts for display at the close revision and check continuity separately. Preserve that verifier's execution rules.

## 3. Dependencies and artifact homes

Component index review and searches for prompt context, milestone facts, close records, corrections, residuals and plugin parity locate the following owners. The one stale description concerns `cleanup.scan`, outside this work.

| Component | Existing capability and use |
|---|---|
| `routing.prompt` | Extend `skills/workflow-routing/scripts/prompt.py` beside `context`. Reuse bounded Git, file and binding checks. Preserve `milestone_facts` phase semantics and isolate `milestone_gate`. |
| `phase.state` | Use `milestone_state.py` record parsing and `phase_verification.py` close and sweep checks as reference contracts. Compare against `tests/test_tools.py::test_verified_native_close`. The standalone hook cannot import the project or depend on an installed phase engine. |
| `routing.setup` | Reuse `setup.py` and `hook_setup.py` for installation, ownership receipt and upgrade checks. |
| `plugins.parity`, `plugins.build`, `plugins.release` | Extend installed probes and independent expected results. Reuse build, parity and release checks. |

Use this milestone's `notes/` for the plan, later spec, rulings and reviews, `evidence/` for public verification and the milestone root for numbered records. No new state file or module is assumed.

## 4. Required phase and criteria

### Phase 1 — Report a verified close on resume

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}

Start with the five-commit example in §2 and the exact O1 test. Record the initial failure, then the first observed result and elapsed time. At the checkpoint report any blocker before broadening the fixture. One phase owns the reader and all required checks. There is no prerequisite phase or optional dependency.

- **O1** — Both clients agree at all five revisions, including the exact residual reference. Repeat with unrelated nonempty commits and consecutive valid corrections.
- **O2** — Every invalid case in §§2 and 6 omits completion. Test a valid new close after succession. Include both owner and delegated native fixtures.
- **O3** — Existing phase and roadmap results, opt-out silence and write decisions remain unchanged. Satisfy the bounds in §6.
- **O4** — Both packaged installations and sync deliver the behavior. Upgrade, parity, documentation and indexing checks in §§5 and 9 are complete.

**Inherited boundary.** The [prior close and sweep](../../automatic-workflow-routing/notes/close-sweep.md) leave live Claude guard and installed rehearsal coverage with the maintainer. Offline callbacks here do not settle that work or the separate trailing-heading follow-up.

## 5. Documentation, skills and compatibility

Phase 1 updates `skills/workflow-routing/SKILL.md` and `docs/adopt.html` at the submit-hook guidance. Explain the observed confusion in #176, output, unknown cases, residual lookup and preview/reapply after upgrade. Check `docs/milestone.html` for consistency. Use only real captures. Preserve old configurations, custom planning roots, existing phase consumers and provider selection.

Review `devtools/plugin_inventory.json`, `devtools/plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` together. Judge a failing mutation, update affected expectations and refresh reviewed pins in the runner, `devtools/ci_local.sh` and `devtools/release_plugins.py`. Run the release bump, rebuild both exports and refresh the component index per project rules.

## 6. Risks and controls

- **False completion.** Test wrong path, scope, digest, duplicate candidate, missing or refused ruling, prose only, missing delegation, changed sweep, invalid correction, deletion, symlink, ambiguous merge, moving HEAD and incomplete history. Never skip a bad event to recover an older answer.
- **Prompt cost.** Bound history queries, bytes and time. Batch reads where needed. Freeze exact limits at the spec gate. Exercise long unrelated history and a forced budget failure. Return unknown on insufficient evidence. Preserve the 1.75 s internal timer, 2 KiB output ceiling and 20-process small-fixture target of p95 ≤1 s and maximum ≤2 s per client, including startup.
- **Leakage or authority drift.** Plant private canaries in prompt and records. Compare worktree snapshots, output keys and guard decisions with and without close evidence. No subprocess may execute record text or invoke a reviewer, network service or permission request.

## 7. Out of scope

No reopening of prior milestones, migration of old records, new approval format, change to native close admission, roadmap behavior, spending policies or live paid rehearsal. No publication.

## 8. Execution, approval and review

`auto=false`. Use released dvtm 0.2.45. Commit the draft only on owner request. Run one independent Claude Code plan review with `review_tool.py` and retain the brief, answer, run and classified findings in `notes/reviews/plan-r1/`. Commit classification before repairs. Record reviewed and ruled digests and any owner-approved delta at the plan gate. Only then prepare the phase spec on selection.

Phase 1 requires admission, hook readiness, harvest, spec and owner gate, test-first implementation, focused verification, independent diff review, refactoring review and a numbered record. Require private token capture, arm and live driver checks before implementation and completed-run evidence before accepting the record. Select driver, focused gates and slow cadence at the version 2 spec gate. Keep private observations out of Git. Use the released protocol for verification, attestation and replay. Review the close independently and sweep all questions before the separate close ruling. Commits, pushes, GitHub actions and release remain with the owner.

## 9. Verification story

Run local CI via SSH on beast-3 with prepared Python 3.11 and pinned GND. From the repository root the focused pytest prefix is `uv run --no-project --python 3.11 --with pytest python -m pytest -q`. Each required gate must exit 0 with the expected assertions executed. Save commands, revisions, counts, outputs and failures.

| Obligation | Gate | Required observation |
|---|---|---|
| O1 | Exact MVP selection above | Real installed callback processes emit the expected JSON at each revision. Missing output or an empty selection fails. |
| O2, O3 | Routing selection in `dvt-close` plus `tests/test_tools.py -k verified_native_close` with the pytest prefix | All positive and negative cases agree with §2. Native close replay, stale-phase refusal, pending writes and latency controls retain their expected results. |
| O4 | Pytest prefix with `tests/test_plugin_parity.py tests/test_sync.py` and installed parity in `dvt-close` | Isolated dvtm and dvtp × Codex and Claude Code each show a valid close and withhold a damaged one. Sync and upgrade preserve binding. |
| O4 | [Project gates](../../../../.devtools/project.md#gates) for build, merge-base parity, strict and changed index, staged and range checks | Regenerated packages and component coverage match source. Review affected public instructions and captures against the observed output. |

At close retain the phase proof, review rounds, residual dispositions and exit results. Run the full local suite once on beast-3 at close. Check required GitHub checks on an authorized PR and the hosted matrix when the numbered close reaches main.

## 10. Owner decisions and open questions

The plan gate must settle the proposed evidence boundary in §2, including the treatment of incomplete historical records and residual references. The question in `dvt-close` belongs to phase 1 and the close sweep. No phase approval or authority to spend follows from this plan.
