# Automatic workflow routing

Status (2026-12-10): Draft. Independent plan review has not run because no review launch was selected. Plan gate pending in manual mode.

**Goal.** An adopter can install or upgrade dev-tools, give Codex or Claude Code an ordinary development prompt, and observe the owning workflow before the first implementation write. Adoption works for both the phase and milestone workflows, through plugin installation and sync.

**Completion.** Gates A–D in §9 exit 0 on the approved cases. The installed-artifact rehearsal demonstrates skill selection and owner-gate behavior directly in both harnesses. The milestone close includes evidence and limitations, the question sweep, independent close review and the numbered close record.

**Baseline.** Planning inspected the locally available origin/main at `ca13fca2` and the current checkout at `31449902`. The execution branch must reconcile the current default branch before the first phase. The installed planning protocol is dvtm 0.1.67. No product implementation or cross-harness replay has been run for this milestone.

## 0. Binding design rules

Each phase spec discharges the seven rules in [the project rules](../../../../.devtools/project.md#standing-design-rules) by name. Adopting repositories own workflow selection, lane and gate policy. Each rule has one normative home. Routing conveys the owning workflow and observed state while the existing workflow owns authorization. Tool callbacks and commit checks each claim only behavior they can observe. Automated verification must reject a known-bad control.

## 1. Scope, sources and authority

| ID | Source | Obligation and evidence status | Phase / gate |
|---|---|---|---|
| R1 | [#117, Proposed behavior 1](https://github.com/vasiloglou/dev-tools/issues/117) | Select the repository's workflow and route ordinary prompts before the first implementation write. Preserve direct read-only answers, project lanes and explicit skill requests. Proposed behavior. | 1/A, 4/D |
| R2 | [#117, Installation and upgrades](https://github.com/vasiloglou/dev-tools/issues/117), README plugin install and sync examples | Set up new and existing plugin and sync adopters, preserve their files and settings, make repeat application a no-op, and diagnose incomplete activation. User-wide Codex installs are documented. | 1/A, 2/B, 4/D |
| R3 | [#117, Proposed behavior 2](https://github.com/vasiloglou/dev-tools/issues/117), harness hook references in §3 | Deliver shared read-only context through both harnesses' prompt hooks, scoped to an opted-in repository, with explicit unknown or conflicting state. Harness capability documented. Installed behavior pending. | 2/B, 4/D |
| R4 | [#117, Proposed behavior 3](https://github.com/vasiloglou/dev-tools/issues/117), project rules §Gates | Prove a narrow write refusal where approval and write scope are observable. Confirm Git and PR evidence checks independently. Existing Git checks observed. Hook coverage pending. | 3/C, 4/D |
| R5 | [#117, Proposed behavior 4](https://github.com/vasiloglou/dev-tools/issues/117) | Decide whether an optional manual `go` entry point earns its place. Automatic routing works without it. | 4/D, optional |
| R6 | [#117, Acceptance evidence](https://github.com/vasiloglou/dev-tools/issues/117) | Capture what loaded, what happened before the first write and whether the required gate was respected. Demonstrate both delivery modes, both workflows and both harnesses. | 4/D |
| R7 | [CONTRIBUTING.md](../../../../CONTRIBUTING.md) and project rules | Update each affected public surface in the phase that changes it. Regenerate plugin artifacts, bump when skills or agents change, and verify the generated tree. | 1/A–4/D |

The owner authorized planning this capability and posting the approved triage reply on #117. The plan and phase specs await their own rulings.

## 2. Contract proposal and product behavior

Repository setup explicitly chooses the phase or milestone workflow and records enough information to resolve it in each selected harness. Both instruction files expose the same repository guidance. Setup retains the project's lane rules and points to the appropriate project policy. For synced repositories, resolve configured skill and planning destinations through the sync configuration. For plugin repositories, bind routing to the selected installed namespace even if both workflow plugins are visible. An unrelated repository receives no guidance or restriction from a user-wide plugin installation.

Before a write, use the project's applicable workflow rule. A milestone-planning request uses `start-milestone`, a named milestone execution uses `process-milestone`, and a numbered phase uses the selected workflow's `process-phase`. Issue triage, PR review and hand-off requests use their dedicated skills. A routine fix follows the project's fast lane when applicable. Read-only questions can be answered directly. When the project requires an owner ruling and none applies, surface the decision before implementation. A follow-up ruling remains subject to the workflow's existing scope and recording rules.

The prompt hook supplies bounded facts for the current repository and worktree. It emits the configured workflow, the active phase when established, and the gate status when supported by existing records. Missing, stale or conflicting state remains unknown. Resolve it within the owning workflow. The hook uses a shared reader and harness-specific event adapters. It does not persist or transmit prompt text.

Deliver the narrowest useful local enforcement as an opt-in mode. Start with supported native write operations for which the destination and applicable phase gate can be resolved. Preserve planning and approval work. A targeted refusal names the missing prerequisite. Publish observed coverage and the outcome when state or hook execution cannot be verified. The PR check independently enforces repository evidence and does not depend on ephemeral hook context.

## 3. Dependencies and artifact homes

| Existing home | Proposed use |
|---|---|
| `sync.copies` in `devtools/sync.py` | Reuse configured destinations, delivery receipts and upgrade conventions. Keep project-owned instruction content outside managed copies. |
| `commits.install` and `commits.check` | Adapt preservation and doctor patterns. Reuse staged and commit-range checks for Git evidence. Harness hooks have their own configuration surface. |
| `plugins.build` and `plugins.release` | Generate and version both plugin distributions. Use documented plugin-relative execution or a version-independent repo-local companion, subject to the adapter rehearsal. |
| `phase.state` and milestone specs and records | Use roadmap state and registered branches where available. Use the milestone workflow's approved-spec evidence for its gate. Confirm the authoritative binding for each route before enforcing it. |
| `coders.capture` and `review.rounds` | Use existing event and evidence patterns as references. Keep usage capture independent. Confirm observable skill-load traces in phase 2 before treating them as phase 4 evidence. |
| [auto workflow gates](../../auto-workflow-gates/notes/auto-workflow-gates-plan.md), [architecture ontology](../../architecture-ontology/notes/architecture-ontology-plan.md) | Preserve delegated approval and first-use admission at skill entry. Neither is a prerequisite for proving which skill was selected. Recheck shared entry points before delivery. |

The component review reported one description older than its code, `coders.attribution`, outside the planned routing path. No prior milestone close assigns a carryover to this plan in the records inspected. Hook contracts: [Codex](https://learn.chatgpt.com/docs/hooks#userpromptsubmit) and [Claude Code](https://code.claude.com/docs/en/hooks#userpromptsubmit).

## 4. Phases, deliverables and criteria

| Phase | Depends on | Deliverables and exit criteria |
|---|---|---|
| 1. Repository setup and instruction routing | Plan and phase 1 owner gates | Read-only preview and diagnostics, repeatable setup, repo-owned workflow selection and shared instruction routing, initial plugin and sync delivery. Gate A covers conservation of existing configuration and versioned setup fixtures. |
| 2. Prompt context and hook wiring | Phase 1 | Read-only state resolution, harness adapters, install and upgrade reconciliation of hook entries, actionable trust/activation diagnostics, and an observed skill-load trace strategy. Gate B covers event execution, isolation and callback coexistence. |
| 3. Owner gates on intercepted writes | Phase 2 | Opt-in, narrowly scoped write guard and independent commit-evidence demonstration. Gate C covers approved, pending and stale cases, explicit coverage gaps, and planning allowed while implementation is pending. |
| 4. Installed-artifact rehearsal | Phases 1–3 | Rehearse both workflows and delivery paths from released-style artifacts using normal setup commands. Replay ordinary prompts in both harnesses. Publish measured limits and adoption guidance. Gate D completes the product contract. Optional `go` requires an owner ruling and the same route evidence. |

Each phase owns a spec, owner gate, focused verification, independent diff review, refactoring review and numbered record. Milestone close follows all implementation phases.

## 5. Documentation, skill and compatibility surfaces

Phase 1 owns the initial adoption and upgrade instructions in README, `docs/adopt.html`, the two sync examples and the relevant skill entry or reference. Phase 2 updates those surfaces with hook registration and restart/trust instructions once available. Phase 3 documents supported operations and the handoff to Git checks. Phase 4 owns the complete rehearsal and final user-facing instructions. Each phase updates any other public page it changes and replaces captures from actual output. Generation goes through `devtools/build_plugins.py`, and release version changes follow `devtools/release_plugins.py bump` when required. Existing Claude and Codex handlers, Git hooks and CI jobs remain adopter-owned.

## 6. Risks and controls

- **Incorrect ownership.** Test both installed namespaces, explicitly selected repository workflow, custom synced paths, absent keys, and conflicting configuration. A setup conflict is actionable and leaves files intact.
- **Unexpected changes to an adopter.** Preview a file list and deterministic diff before applying. Test duplicate managed sections, symlink escapes, malformed settings, interrupted writes and repeated application. Use the existing companion installer as a reference.
- **A prompt hook mistaken for authorization.** Require scoped approval under the workflow itself. Stale or unavailable state cannot produce a positive gate result. Check worktree and phase binding on follow-up turns.
- **False evidence from the replay.** Grade observed load and write events. Include a known wrong skill and a write-before-gate trace as negative controls. Report an unobservable event as missing evidence.
- **Fragile hook invocation.** Use repository opt-in, documented trust requirements and a stable command path. Rehearse moved paths, a new clone, an installed version upgrade and disabled hook wiring. Report only trust state the harness exposes.
- **Overstated write coverage.** Test each claimed adapter/tool path. Report observed shell, alternate-tool and hook-failure behavior. Use a missing-evidence commit to show what PR checks can independently verify.

## 7. Out of scope

A portable filesystem security boundary, autonomous classification of every prompt, global changes to the user's harness configuration, new approval semantics, automatic branch-protection changes, and repository-wide migration of planning records. The adopter's chosen workflow and existing policy remain authoritative.

## 8. Execution, approval and review protocol

`auto=false`. The plan gate follows independent plan review using the project's `review_tool.py` with Claude Code reviewing the exact plan bytes. The owner rules on the plan and each phase spec. No reviewer has been launched. Follow the repository's required gates, the other-harness diff review, and the refactoring review in each phase. Use the bounded convergence rule. If a second round is needed, propose at most one repair round before returning unresolved design decisions to the owner. Record reviewed SHA-256 digests and the final disposition. Full CI runs at milestone close under the project rules.

## 9. Verification stories

| Gate | Verification and expected results | Consumers |
|---|---|---|
| A | Focused setup tests exercise four workflow × delivery combinations for new setup and upgrade. Preview leaves bytes unchanged. Apply exits 0 on valid input. Reapply exits 0 with an empty diff. Conflict exits nonzero without changing files. The generated plugin check exits 0. | Plugin and sync adopters, both harnesses |
| B | Adapter contract tests and a local harness smoke run observe one context result per opted-in prompt in each harness, no context in an unrelated repo, and existing handlers still running. Worktree changes, missing/ambiguous state and hook diagnostics are distinguishable. Establish how the harness proves skill loading or mark replay blocked. | Codex and Claude Code |
| C | Replay a pending approval blocking a supported implementation write, an approved equivalent succeeding, and spec/approval work proceeding. Exercise stale and unknown state and the declared disabled-hook behavior. The commit-range command refuses a commit missing required evidence and exits 0 on the positive control. | Owner, coding agent, CI |
| D | Rehearse four workflow × delivery combinations in both harnesses with fresh and upgrade fixtures. Freeze the prompt cases, expected outcomes and run budget before execution. Every required trace must establish the expected skill or direct response, gate ordering and first write or absence of write. Examples include a named milestone, numbered phase, routine fix, ambiguous write, read-only question, and owner-ruling follow-up. Both deliberately bad traces must fail grading. Include at least one user-supplied miss if available and identify it as such. | Adopters, users and close reviewer |

Phase 1's focused command is proposed in its draft spec. Later phase commands, supported harness versions, prompt-corpus size and callback latency budget are unresolved until their specs. Phase 4 must reserve access to both harnesses before execution and count unavailable observations as incomplete evidence. Closure retains sanitized fixtures, observed events, exits, digests, coverage limits and the independent close review.

## 10. Owner decisions and open questions

- Plan gate pending after the configured independent review. Proposed default is project-scoped opt-in during adoption. Phase 1 specifies the preview, apply and diagnosis contract.
- Phase 2 must settle the portable plugin hook entry point and the supported harness floor. Phase 3 must settle exactly which writes and approval sources can be verified before advertising enforcement.
- Optional `go` remains a phase 4 decision. The ordinary prompt cases define completion.
- Seek examples of actual missed routing from the owner if available. The existing issue gives a scenario, and the plan permits clearly labeled representative cases when historical traces are unavailable.
