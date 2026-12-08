# Review panel milestone plan

**Status (2026-12-07)** — Evidence lane selected by the owner. Draft for independent plan review and the plan gate. No plan review has run over these bytes. Execution also needs a pinned review-providers baseline and the Phase 1 owner gate.

Give dvt a shared `review-panel` skill that runs seven independent, read-only reviews of one pinned diff or other review artifact and reports where reviewers agree, disagree, or raise a finding on their own. The milestone is complete when both profiles have exercised all seven approved routes with the same packet per run, every LLM-backed review caller is covered, and caller-specific gates still accept only valid evidence.

## 0. Binding design rules

- **One packet per round.** Freeze the input before dispatch and give every reviewer identical UTF-8 packet bytes, including the neutral brief and permitted context. Keep the payload digest, pin the revision when there is one, and obtain a fresh round for changed bytes. Transport envelopes may vary.
- **Read-only review at high or below.** Enforce this at dispatch per adapter. A reviewer receives the packet and cannot use tools, delegate, inspect the host checkout, or make changes. Verify dispatch against resolved settings. Refuse a route without an established effort ceiling or isolation mechanism. Retain the actual model and evidence for each accepted result.
- **Independent evidence.** Reviewers work from the same input without seeing each other's answers. Preserve each answer and every missing or invalid result. A panel summary is advisory evidence. The caller retains reproduction, gate and posting authority.
- **Explicit disclosure scope.** Bind launch authorization to the packet digest, recipient routes and chosen profile. Show the same information before dispatch from a calling skill. A new digest or a new recipient needs its own applicable authorization.
- Apply the seven standing design rules in [.devtools/project.md](../../../../.devtools/project.md), and record reuse decisions before writing a new module.

## 1. Scope, sources and authority

| Obligation | Source and evidence | Phase and gate |
|---|---|---|
| O1. Seven confirmed reviewer routes, one pinned packet, read-only, effort at most `high` | Owner direction, 2026-12-07. Route facts come from the review-providers Phase 1 settings, verification note and helper in the `codex/review-providers` worktree. | 1, P1-A through P1-C |
| O2. GND-style light and full profiles, with agreement and disagreement backed by each review | Owner direction, 2026-12-07. Reference GND checkout at `80fdf192d5367b676bf98f93b9a75146143b8c39`, `src/gnd/skills/gnd-review-panel{,-light}/SKILL.md` and `src/gnd/review/{runner,report,request,adapters}.py`. | 2, P2-A through P2-C |
| O3. Shared entry for PR, plan and every other LLM-backed review | Owner direction, 2026-12-07. Current sources include `skills/milestone/{review-pr,start-milestone,process-phase,process-milestone}`, `skills/phase/process-phase` and `agents/phase-code-reviewer.md`. | 3, P3-A |
| O4. Preserve gate meanings, independence and downstream evidence contracts | `.devtools/project.md`, milestone `review-tool.md` and `review-convergence.md`, phase `implement.md` and `phase_tool.py check --dedup`. | 2–3, P2-B and P3-A |
| O5. Support both hosts, both dvt plugins and synced copies | `.planning/PROJECT.md`, `CONTRIBUTING.md`, `devtools/build_plugins.py`, `devtools/sync.py`. | 3, P3-B, then close |

The owner approved the evidence lane and drafting. The review instrument, plan gate and phase rulings are separate. The planning checkout is based on `314499028d906e3ef41633959ef3b7af95fc7f5d`. The review-providers worktree is based on `2259ecb99216901a1c59ac84271693e300780ce7` with the provider implementation in local changes. Treat those changes and their evidence as planning inputs. Record the approved commit and actual route capabilities before Phase 1 starts.

## 2. Contract proposal and product behavior

| Reviewer | Confirmed route proposed as this project's starting configuration |
|---|---|
| Codex | Codex CLI, `gpt-6.2-astra` |
| Claude | Claude Code, `claude-fable-5-2` |
| Kimi | Kimi Code, `k3.1-pro` |
| GLM | Z.ai Coding Plan API, `glm-5.4` |
| Qwen Max | OpenRouter, `qwen/qwen4-max` |
| Gemini | Gemini CLI, `gemini-3.1-pro-preview` |
| DeepSeek | OpenRouter, `deepseek/deepseek-v4.1-flash-1017` |

Keep model assignments in the existing reviewer settings. These are pinned choices for this project, with no automatic model substitution or upgrade. The helper reports route, model, applicable effort and terminal status for every seat. It stops before transmission when local checks show a mismatch and excludes responses whose returned identity or shape fails validation. Use the pinned base/head diff for PR and phase reviews. For plan, spec and close reviews without a diff, use the frozen, explicitly named documents. Adopted-plan duplication audits use their existing, constrained diff/inventory/index packet. If a packet exceeds any required route's established budget, refuse the packet before dispatch and let the caller narrow the review scope once for the whole panel.

| Profile | Proposed behavior |
|---|---|
| `light` | Run all seven. Prefer `medium` on routes with an established mapping and use an established tier at or below `high` on the others. Start with a proposed two-minute per-seat deadline and request a concise review of the highest-impact findings. |
| `full` | Run all seven at `high` or a lower verified ceiling. Start with a proposed five-minute per-seat deadline and ask each reviewer to cover all requested checks with evidence. |

Borrow GND's named profiles, bounded independent dispatch, per-seat records and validated synthesis. Keep the implementation in dvt with no GND runtime dependency. GND's reference roster has six seats, some effort defaults above `high`, and instructions that are weaker than the proposed isolation boundary. The profile controls are common to all seven input packets within a run. Neither profile chunks, truncates or enriches one reviewer's copy independently.

Start with at most three active seats in either profile, for up to three scheduling waves. Phase 2 will set the overall deadline and verify that a slow provider cannot starve a seat in the final wave. Adjust the proposed budgets at its owner gate using observed route latency.

Use `agreed` for the same consequential claim supported by at least two valid, independent seats without explicit dissent, `contested` when reviewers explicitly support and refute the same claim, and `single-reviewer` for one supported claim with no other explicit position. Link raw excerpts, paths and line anchors where available. Keep provider failures, timeouts, invalid answers and silence separate from disagreement. Report successful reviews out of seven and label results below the proposed three-review quorum as insufficient. Match findings by behavior and location. Use the driving assistant to resolve ambiguous matches against the captured evidence, with deterministic checks on references and counts. The panel runner makes seven reviewer calls at most and adds no synthesis call. A critical finding gets a reproduction attempt even if only one reviewer raised it.

## 3. Dependencies and artifact homes

- Use the canonical `review.rounds` component, `skills/milestone/process-phase/scripts/review_tool.py`, for pinning the input, rechecking digests, and launching supported providers. Reuse the existing phase-workflow distribution of that helper. Reuse its review directories and optional usage capture.
- Prerequisite for Phase 1 is the owner-approved upstream review-providers commit with all seven routes, including DeepSeek. Review the remaining provider evidence, confirm the approved commit and re-check its transport guarantees before building on it. Planning can proceed while this is pending.
- Put the skill in the shared source at `skills/milestone/review-panel/SKILL.md`, and publish it within both `dvtp` and `dvtm` in the dvt marketplace. Keep packet, roster outcomes, review answers and synthesis together under the caller's round directory. Its brief, findings ledger and verdict remain the caller's evidence contract.
- The component index search found `review.rounds` for packets and providers and `coders.capture` for optional accounting. No existing dvt component surfaced for panel synthesis. The index review flagged eight descriptions older than their code. Verify those surfaces against source where used and offer a separate index review.

## 4. Phases, deliverables and criteria

| Phase | Deliverable and measurable exit criteria |
|---|---|
| 1. Frozen input and read-only provider dispatch | **P1-A** Byte-identical approved packets, with pinned revisions and unsafe, drifted or oversized input refused before send. **P1-B** Seven route fixtures exercise the effective effort cap and read-only boundary, with denial cases for each executable adapter. **P1-C** Identity mismatch, malformed output, interruption and provider failure produce explicit outcomes and preserve existing single-reviewer behavior. [Draft Phase 1 spec](phase-1-spec.md). |
| 2. Panel skill, profiles and synthesis | **P2-A** Both profiles schedule all seven from one frozen packet, with bounded concurrency and one attempt per seat. **P2-B** The comparison fixture includes agreement, explicit dispute, a lone finding, a no-findings review and unresolved evidence. Every claim links to valid raw answers. **P2-C** Partial results and fewer than three valid answers are visible and machine-readable. Reruns preserve the prior round. |
| 3. Review callers and distribution | **P3-A** Inventory and migrate every LLM-backed review caller and test dispatch, matching packet, gate behavior and downstream evidence per caller. **P3-B** Both generated plugins and a synced fixture can run the same skill under Codex and Claude Code. Update docs and index, bump and rebuild the plugins, and verify the generated tree. |

The dependency order is approved review-providers baseline → Phase 1 → Phase 2 → Phase 3 → close. Any unverified route is a named residual with its failed criterion. It cannot be counted as one of seven successful reviewers.

## 5. Documentation, skill and compatibility surfaces

| Caller | Panel entry and behavior to preserve |
|---|---|
| `review-pr` in both plugins and issue handling that invokes it | PR adapter uses one pinned base/head diff and retains exact-head findings, reproduction and owner authorization for posting. |
| Plan review in `start-milestone` and plan reuse or review in `process-milestone` | Plan adapter reviews the named bytes and preserves the plan gate. A standalone `review-plan` entry, if later added, uses this adapter. |
| Milestone `process-phase` | Route optional LLM spec review and required independent phase diff review. Any delegated LLM refactoring, branch-coverage or reuse judgment uses the same entry with its pinned input. Preserve review convergence, the different-harness requirement where applicable, and each artifact's digest. |
| Milestone close in `process-milestone` | Close adapter reviews the pinned close record and named evidence. Preserve the independent review and owner close gate. |
| Phase `process-phase`, including `phase-code-reviewer` and adopted-plan duplication audit | Route actual LLM judgments through the shared entry. Keep the optional review trigger and the audit's deterministic empty-input path. Use a dedup adapter that validates the existing structured review packet and preserves the independent model evidence, verdict schema and disposition rules consumed by `check --dedup`. Block completion when evidence required for an existing gate is missing. |

At Phase 3 harvest, trace direct review commands, indirect agent launches and structured judge entry points. Record a route or a reason for each item in the inventory and test the routed cases. Local self-checks, coding, and deterministic tests keep their current paths. Panel leaf calls terminate at a provider adapter. Update the public skill and phase documentation and the named helper references when the behavior ships.

## 6. Risks and required controls

| Risk | Control and evidence |
|---|---|
| A CLI with nominal read-only mode can read or write outside the proposed scope | Require a tool-free or enforced isolation mechanism for each route. Test a reviewer attempting tool use, reading a host-only canary and writing outside its scratch directory. |
| Project settings, provider mapping or response aliases can silently change the model or effort | Resolve before dispatch with route-specific allowlists. Compare returned identity when available and record how the model was established. A missing trustworthy identity is visible as invalid evidence. |
| Reviewers see different files or stale bytes | Build once, compute the digest before authorization, compare the same bytes at dispatch, and treat later edits as a new review subject to review. |
| A majority or a plausible answer masks a missing gate | Keep counts, explicit dissent and unsuccessful seats visible. Preserve the gate's required independent reviewer and structured evidence. Reproduce findings before disposition. |
| Reuse bypasses cost, destination or posting limits | Show recipients and profile before dispatch, schedule one attempt per seat under a time budget, and keep posting as a separate owner action. |

## 7. Out of scope

Provider expansion beyond seven, automatic discovery or upgrade of model defaults, implementation-agent orchestration, automated fixes and automatic publishing. There is no planned change to the project or plugin owner's authority to merge, post, or tag a release.

## 8. Execution, approval and review protocol

Use the evidence lane and default `auto=false`. The proposed plan instrument is one independent Claude Code review at `high` on the plan and draft Phase 1 spec only, after separate authorization of that packet. Record the reviewed digest and the owner ruling at the plan gate. Each phase needs its own approved spec, focused verification, independent review, refactoring review and record. The released single-reviewer tool can review this milestone until the panel is available.

For implementation evidence, use controlled fixtures before separately authorized, synthetic-only live checks. Record exact command exits, route and effort evidence, packet digest, and residuals. Use the released workflow to judge the phase and use the built plugins to verify the new workflow. Publication and release tagging follow their existing owner gates.

## 9. Verification story

| Phase | Evidence required | Consumers |
|---|---|---|
| 1 | Focused `tests/test_review_tool.py` gate exits 0. Each admitted route receives exactly the approved packet. Local refusals send zero requests. Synthetic route evidence documents the read-only mechanism, canary results where applicable and ceiling. | Both plugin copies and panel dispatch |
| 2 | Proposed focused `tests/test_review_panel.py` gate exits 0. Four controlled claim outcomes and partial-run cases exercise report counts, source references, missing seats and deadlines. Both named profiles admit all seven fixtures and preserve prior rounds. | Standalone skill and workflow adapters |
| 3 | Focused caller and distribution tests, locally built plugin runs, and `python3 devtools/build_plugins.py --check` exit 0. Add one positive and one blocked or partial case per gate-bearing caller. Confirm both plugin copies and a synced fixture can resolve their shared routes. Run one separately authorized, synthetic-only seven-seat review per profile and record the per-seat outcomes and one digest per round. | PR, plan, spec, phase, close and adopted-plan workflows |
| Close | Account for all criteria and residuals, record the independent close review, and run the repository's full regression at milestone close using its prescribed matrix. | Owner and release consumers |

Phase 2 and Phase 3 specs will pin exact new test files, budgets and commands at their owner gates.

## 10. Owner decisions and open questions

| ID | Proposed decision and consequence | Status |
|---|---|---|
| D1 | Use both seven-seat profiles, with `light` the proposed default for an authorized caller and `full` explicit or selected in project review policy. Both keep all seven. | Open |
| D2 | Adopt the GND-style quorum of three valid responses for reporting. Existing independent gate rules and required structured evidence still apply, so three valid seats cannot override a missing required reviewer. | Open |
| D3 | Allow a tool-free transport or an independently demonstrated host isolation mechanism for a CLI. A route without either remains blocked, preventing a seven-success close. Approve the route capability table in the Phase 1 spec before implementation. | Open |
| D4 | Approve the recipient and packet for independent plan review. Confirm the upstream provider commit and separately authorize synthetic live checks when the fixture and routes are ready. | Open |
