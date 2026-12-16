# Verified milestone close in resume prompts

**Status, 2026-12-16** — Evidence lane, draft for [#176](https://github.com/vasiloglou/dev-tools/issues/176). The owner selected agy. [Round 1](reviews/plan-r1/review.md) requested changes on SHA-256 `93880739d9a0bd8e72a8fa46bf1fff1505a5ea453933a1f628341cf590e3c31a`. This revision addresses [all six findings](reviews/plan-r1/FINDINGS.md) and [round 2’s F1 and F2](reviews/plan-r2/FINDINGS.md). The second advisory agy review requested changes on SHA-256 `1139f59d166537d764076a3e2f9b704910ebb37e8ccc8d3c50f0976fefc9416c`. The third and final review is pending. The plan gate is pending. Codex is the driver. No phase has started.

**Goal** — On “resume”, show which milestone closed and where to inspect its accepted residuals, even after a correction and routine maintenance. Leave phase authority tied to the current revision.

**Completion** requires O1–O4 in the single required phase, the independent close review, a question sweep, a separate owner ruling and a verified numbered close record. An unknown result on the positive example fails the milestone.

dvt-mvp {"version":1,"outcome":"Resume demo after a verified correction and maintenance without reviving a phase","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py -k verified_close_resume","expected":"Both submit callbacks report demo closed at 003-close.md and its original commit with a residual reference and unknown phase and gate after close, correction and maintenance","checkpoint":"First focused run or 90 minutes of phase-1 implementation, whichever comes first"}

dvt-plan-review {"driver":"codex","decision":"owner selected","rounds":[1,2,3],"budget":3,"stop":"Stop after round 3 regardless of verdict."}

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

### History and workspace

1. Pin HEAD. Reject shallow or grafted history, disable replacements and lazy fetching. Walk actual parent links newest first, without path filtering, until the close introduction and its parent are known. Require a single parent on each visited commit through the close. Omit completion on any intervening merge, including a PR merge, even if its tree matches one parent. Earlier merges outside the interval are irrelevant. Never use dates or cross-milestone numbering to order events.
2. Compare each commit to its parent, including deletions and both sides of renames. Every change below the configured `milestones/` is an event, including drafts and reviews. The newest event must be a close or the end of a valid correction sequence. A successor draft, reopening, new phase or unsupported event suppresses older results. Only a later independently valid close can establish a new result. Apply the close-commit rules below to the full parent-to-close diff before accepting the result.
3. Check the close's entire cited file set, including paths outside the milestone directory, at introduction and at every subsequent edge. Any subsequent edit, even reverted, invalidates the result. Ignore uncited root files such as ROADMAP.md outside the milestone subtree. Reject staged, unstaged or non-ignored untracked changes in the event or evidence set. Ignore unrelated dirt. Require unchanged tracked bytes on disk regardless of ignore rules. Recheck the workspace and HEAD before emitting.
4. Batch history and blob reads. Inspect at most 512 commits including the close, plus its parent tree, 256 distinct evidence files and 8 MiB aggregate Git and file output, retaining existing smaller per-file and time limits. Test 100 unrelated commits as positive, 512 after close as unknown, and a merge hiding a reverted edit as unknown. No partial result on truncation or timeout.

### Close commit and evidence selection

Call the candidate close commit C3 and its milestone directory M. Compare raw Git paths, modes and blob IDs with the sole parent. Under the entire planning root’s `milestones/` subtree allow **only new regular files** in the sets below. Reject edits, mode changes, deletions, renames, other numbered records, other milestones and any unlisted addition, even if cited. Reject a rename crossing the boundary. Every permitted companion must have a unique citation in the close record that matches its path and SHA-256. Earlier evidence and the existing plan must remain byte-identical.

- **Record format** allows the new numbered close and, only if absent in the parent, M’s `notes/<id>-plan.md` bound by the owner ruling. No other milestone addition qualifies.
- **Native** requires the new numbered close and `evidence/close/attestation.json`. Only `notes/close-ruling.md` and, for delegated approval, `notes/close-delegation.md` may also be added under M. Require both applicable notes at C3 even if already present. Require plan and verification in the parent. Apply native replay’s change restriction to the whole repository.

Before permitting record-format fallback, inspect C3’s committed M tree independently of citations, the close header and referenced paths, and the canonical and cited plans. The following signals each require native verification, even if the record claims an owner ruling under the older format.

- Any path under M’s `evidence/`, including phase evidence alone, or a canonical or cited close ruling, delegation, verification or attestation file. Include phase approval receipts and structured close decisions. Treat an otherwise ambiguous older evidence folder conservatively as requiring native proof.
- Any unfenced native declaration in the plan or close, including `dvt-close` with empty questions, `dvt-obligation`, `dvt-mvp`, `dvt-plan-review` or `dvt-decision`. A malformed marker, missing cited input, unresolved path, incomplete scan or contradictory contract withholds completion. Never retry a failed native check as record format.

Require the canonical plan at M’s `notes/<id>-plan.md` and bind the ruling to it. The demo plan has no native signals. Only a complete scan with no signals permits the record-format checks.

### Close evidence and corrections

Require matching milestone, station, scope and numbered regular file. Verify unique citations by path and SHA-256. Reject duplicate keys, conflicting decisions, broken links and a phase-shaped close with only prose. Select exactly one evidence contract.

- **Record format.** Require a scoped close commit and unique record path as in the record format, successful exit gate and separate `ruling: owner approved <plan path> sha256 <digest>` with `n/a -- ruling` and matching cited milestone plan. Earlier AB2 is historical only. Only this form without any sweep declaration, citation or structured sweep file may use the unknown-count fallback in the example.
- **Native.** Bind the unique close addition by Git and native evidence even when the subject lacks a record trailer. Check the cited decision, project, planning root, milestone, plan, earlier records, verification, attestation and any delegated grant at introduction following [close_record](../../../../skills/phase/process-phase/scripts/phase_verification.py#L580). Reject contradictory commit metadata. AB2 cannot supply a required native phase. Compare the hook with native replay on the same original fixtures in §9. Leave execution checks untouched.
- **Residuals.** When structured evidence is present require the cited, digest-matched `milestones/<id>/evidence/close/verification.json`. Validate its sweep against the plan questions and earlier records using the native question and disposition rules. Reject missing, malformed, conflicting or incomplete evidence. Emit its relative path as source and the exact count of residual rows with owners. Test zero, one and several, excluding answered and deferred rows. Missing native evidence never becomes a legacy result.
- **Corrections.** After either close accept only a single file addition per correction commit, next consecutive NNN, same milestone, filename `NNN-close-records.md`, matching station and scope, `docs(close-records):` subject and unique matching Record trailer. Require one successful non-ruling command gate and exactly one evidence pair citing the original close by path and SHA-256, even on 005. Restrict the header to those fields plus date and skill. Require a nonempty explanatory body. Prose has no decision semantics. Reject extra structured decisions, altered residual sources, revocation or reopening records and gaps. Each correction preserves the original ruling, sweep and C3. Do not replay native execution admission against a later correction.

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

Review `devtools/plugin_inventory.json`, `devtools/plugin_parity.py` and `tests/fixtures/plugin-parity/cells.json` together. Judge a failing mutation, update affected expectations and refresh reviewed pins in the runner, `devtools/ci_local.sh` and `devtools/release_plugins.py`. Prepare the local version bump, rebuilt exports and refreshed index in the working tree only. Product commits, push, tag and publication each need separate owner authorization.

## 6. Risks and controls

- **False completion.** Test wrong path, scope, digest, duplicate candidate, missing or refused ruling, prose only, missing delegation, changed sweep, invalid correction, deletion, symlink, ambiguous merge, moving HEAD and incomplete history. Never skip a bad event to recover an older answer.
- **Prompt cost.** Bound history queries, bytes and time. Batch reads where needed. Use §2 limits. Exercise long unrelated history and a forced budget failure. Return unknown on insufficient evidence. Preserve the 1.75 s internal timer, 2 KiB output ceiling and 20-process small-fixture target of p95 ≤1 s and maximum ≤2 s per client, including startup.
- **Leakage or authority drift.** Plant private canaries in prompt and records. Require unchanged worktree snapshots and guard decisions. Only completion may extend otherwise identical unknown context. Construct output references from fixed templates and ASCII milestone IDs matching the existing MILESTONE grammar (64 characters maximum). Reject arbitrary path text, traversal, symlink components and Git modes other than 100644 or 100755. Test hostile names and byte-count the final UTF-8 envelope including newline. On overflow omit completion, never truncate fields. No subprocess may execute record text or invoke a reviewer, network service or permission request.

For O2, mutate one input at a time in both clients and assert completion is absent in each case.

- **Round 2 F1.** In C3 delete 002, edit 001, rename a prior record, change its mode, replace the existing plan while updating its digest, or add a reopening draft with and without a citation. Exercise the allowed close-only and close-plus-new-plan cases as positive controls.
- **Round 2 F2.** Give an otherwise valid record-format close each native signal in isolation without native close proof. Include an empty-question close declaration, an obligation alone, phase verification alone and an uncited close decision. Combine a native plan and phase verification with all close artifacts missing. Removing the last signal in a fresh legacy fixture restores the positive control. Intact native fixtures must still agree with replay.

## 7. Out of scope

No reopening of prior milestones, migration of old records, new approval format, change to native close admission, roadmap behavior, spending policies or live paid rehearsal. No publication.

## 8. Execution, approval and review

`auto=false`. Use released dvtm 0.2.45. The owner extended the agy budget from two to three rounds. Require F-prefixed IDs in round 3 and stop after that round regardless of verdict. Keep the original numeric headings and classification committed before repairs. The released helper expects F-prefixed IDs. Preserve any validation refusal and distinguish an independent advisory review from a validated round. A refused history blocks the plan gate until the released workflow can validate it. Record reviewed and ruled digests and any owner-approved delta at the plan gate. Only then prepare the phase spec on selection.

Phase 1 requires admission, hook readiness, harvest, spec and owner gate, test-first implementation, focused verification, independent diff review, refactoring review and a numbered record. Require private token capture, arm and live driver checks before implementation and completed-run evidence before accepting the record. Select driver, focused gates and slow cadence at the version 2 spec gate. Keep private observations out of Git. Use the released protocol for verification, attestation and replay. Review the close independently and sweep all questions before the separate close ruling. Commits, pushes, GitHub actions and release remain with the owner.

## 9. Verification story

Run local CI via SSH on beast-3 with prepared Python 3.11 and pinned GND. From the repository root the focused pytest prefix is `uv run --no-project --python 3.11 --with pytest python -m pytest -q`. Each required gate must exit 0 with the expected assertions executed. Save commands, revisions, counts, outputs and failures.

| Obligation | Gate | Required observation |
|---|---|---|
| O1 | Exact MVP selection above | Real installed callback processes emit the expected JSON at each revision. Missing output or an empty selection fails. |
| O2, O3 | Routing selection in `dvt-close` plus `tests/test_tools.py -k verified_native_close` with the pytest prefix | All positive and negative cases agree with §2. Extend test_verified_native_close so both installed callbacks observe the exact same original trees as native replay. Require closed on owner and delegated approvals, absent on invalid decision, missing delegation, tampered attestation or malformed sweep. Require agreement for every shared case. Test legacy AB2 separately. Retain stale-phase, pending-write and latency controls. |
| O4 | Pytest prefix with `tests/test_plugin_parity.py tests/test_sync.py` and installed parity in `dvt-close` | Isolated dvtm and dvtp × Codex and Claude Code each show a valid close and withhold a damaged one. Sync and upgrade preserve binding. |
| O4 | [Project gates](../../../../.devtools/project.md#gates) for build, merge-base parity, strict and changed index, staged and range checks | Regenerated packages and component coverage match source. Review affected public instructions and captures against the observed output. |

At close retain the phase proof, review rounds, residual dispositions and exit results. Run the full local suite once on beast-3 at close. Check required GitHub checks on an authorized PR and the hosted matrix when the numbered close reaches main.

## 10. Owner decisions and open questions

The plan gate must settle the proposed evidence boundary in §2, including the treatment of incomplete historical records and residual references. The question in `dvt-close` belongs to phase 1 and the close sweep. No phase approval or authority to spend follows from this plan.
