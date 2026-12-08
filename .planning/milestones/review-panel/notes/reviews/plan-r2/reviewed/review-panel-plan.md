# Review panel milestone plan

**Status (2026-12-07)** — Revised after [round 1](reviews/plan-r1/review.md) (r1). This revision awaits independent review and the plan gate. Execution also needs a pinned review-providers baseline and the Phase 1 owner gate.

Give dvt a shared `review-panel` skill that runs seven independent, read-only reviews of one pinned diff or other review artifact and reports where reviewers agree, disagree, or raise a finding on their own. The milestone is complete when both profiles have exercised all seven approved routes with the same packet per run, every LLM-backed review caller is covered, and caller-specific gates still accept only valid evidence.

## 0. Binding design rules

- **One packet per round (r1).** Freeze the input before dispatch and give every reviewer identical decoded UTF-8 packet bytes, including the neutral brief and permitted context. Pin the revision and digest. The spec defines the transport envelope allowlist and rejects added host or project context. A changed packet starts a new round.
- **Read-only review at high or below.** Enforce this at dispatch per adapter. A reviewer receives the packet and cannot use tools, delegate, inspect the host checkout, or make changes. Verify dispatch against resolved settings. Refuse a route without an established effort ceiling or isolation mechanism. Retain the actual model and evidence for each accepted result.
- **Independent evidence.** Reviewers work from the same input without seeing each other's answers. Preserve each answer and every missing or invalid result. A panel summary is advisory evidence. The caller retains reproduction, gate and posting authority.
- **Explicit disclosure scope (r1).** Bind launch authorization to one round, the packet digest, profile and resolved transport, destination, model and effort of each recipient. Preflight the entire roster before transmission. Changed input or recipients require new authorization.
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

Keep model assignments in the existing reviewer settings. These are pinned choices for this project. There is no automatic substitution. The helper reports route, model, effective effort and terminal status for every seat. Local refusal prevents all initial sends. Missing or contradictory serving-model and effort evidence precludes a completed result. Use the pinned base/head diff for PR and phase reviews, named artifacts for plan, spec and close reviews, and the constrained diff/inventory/index packet for duplication audits. Add only caller-allowlisted context pinned to the same revision. Reject packets over the smallest route byte limit. A scoped review may narrow its packet. Where a gate requires the entire input, narrowing cannot satisfy it without recorded complete coverage from separately authorized, pinned rounds and an adapter with a tested coverage rule. Until then, the oversized gate stays pending. (r1)

| Profile | Proposed behavior |
|---|---|
| `light` | Run all seven. Use the exact route levels from Phase 1 §6, proposed as `medium` for Codex and Claude and `high` on the other five. Use a shorter deadline and a concise brief. Default for advisory reviews. |
| `full` | Run all seven using the exact Phase 1 controls for `high`. Allow more time and require evidence for every requested check. Required whenever a review satisfies an existing gate. |

Borrow GND's named profiles, bounded independent dispatch, per-seat records and validated synthesis. Keep the implementation in dvt with no GND runtime dependency. GND's reference roster has six seats, some effort defaults above `high`, and instructions that are weaker than the proposed isolation boundary. The profile controls are common to all seven input packets within a run. Neither profile chunks, truncates or enriches one reviewer's copy independently.

Start with at most three active seats in either profile, for up to three scheduling waves. Phase 2 will set the overall deadline and verify that a slow provider cannot starve a seat in the final wave. Adjust the proposed budgets at its owner gate using observed route latency.

Use `agreed` for the same consequential claim supported by at least two distinct completed seats without explicit dissent, `contested` when reviewers explicitly support and refute the same claim, and `single-reviewer` for one supported claim with no other explicit position. Leave ambiguous matches ungrouped and flag them as unresolved. Link raw excerpts and available locations. Keep failure, invalidity, timeout and silence separate from dissent. Report completed reviews out of seven, including the driver's matching seat, and label fewer than three completed reviews as insufficient for panel synthesis. The driver's matching seat also counts toward advisory agreement because it reviews independently from the same packet. It cannot satisfy the different-harness gate. Validate every cited claim, evidence reference and count. The panel runner adds no synthesis call. Reproduce consequential findings before disposition regardless of how many seats raised them. (r1)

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

The normal gate order is approved review-providers baseline → Phase 1 → Phase 2 → Phase 3 → close. Under proposed D5, Phase 1 may close and Phase 2 may start after the seven offline fixtures and real boundary tests meet P1-A through P1-C against the approved pin. Outstanding live evidence transfers explicitly to Phase 3 and blocks activation of gate-bearing panel callers and milestone close. A route that lacks a viable verified control remains disabled and its Phase 1 criterion open. Phase 2 fixture-only work may proceed on the pinned interfaces by owner ruling, with its phase gate pending. Shipping a six-seat panel, marking a missing seat completed or substituting a model automatically cannot satisfy the milestone. If a route becomes unavailable, record the failure and apply D5. (r1)

## 5. Documentation, skill and compatibility surfaces

For this project, the gate-bearing seat is Claude for a Codex driver and Codex for a Claude driver. Resolve the driver from the caller's established identity. Refuse a gate-bearing launch for an unknown driver. A required seat must be `completed` with caller-valid output and matching pins. If missing or invalid, retain the report and leave the gate pending, regardless of the other seats. A completed result supplies the existing review evidence and does not grant owner approval. Other seats' findings still go through reproduction and disposition. The rollout keeps the legacy single-reviewer path available until panel activation. Once a caller selects the panel, it cannot silently fall back to a different route or reinterpret a missing required seat. (r1)

| Caller | Profile and pinned input | Evidence accepted by caller |
|---|---|---|
| `review-pr` in both plugins and issue handling that invokes it | Full. Base/head diff and approved relevant files at the pinned head. | Gate-bearing seat's code review at exact head. A missing seat leaves the independent review pending. Posting retains separate owner authorization. |
| Plan review in `start-milestone` or `process-milestone`, including a future `review-plan` | Full. Named plan, spec and explicitly cited context approved for the round. | Gate-bearing seat's verbatim review and verdict as plan evidence. Missing evidence leaves the plan gate pending. |
| Milestone phase diff and any selected independent spec review | Full. Exact diff and approved files or named spec bytes and pinned context. | Gate-bearing seat's review and verdict. Preserve spec and phase rulings, finding reproduction and bounded convergence. |
| Delegated advisory refactoring, coverage or reuse judgment, and optional `phase-code-reviewer` | Light by default. Full and the gate-bearing seat if the project makes that judgment a gate. Use the scoped diff or artifact and approved tests, inventory or component entries. | Advisory calls retain the recorded findings and quorum state. Gate-bearing calls retain the existing acceptance rule and block on missing required evidence. |
| Milestone close in `process-milestone` | Full. Named close record and approved evidence. | Gate-bearing seat's independent review and verdict. Missing evidence leaves the close gate pending. |
| Adopted-plan duplication audit | Full. Existing pinned diff/inventory/index packet and approved counterpart excerpts at the candidate revision. A genuinely empty deterministic inventory uses zero model calls. | Extract only the gate-bearing seat's complete, validated existing structured audit result into the checker input, with its pinned packet hash and independently sourced run metadata. Pass through its verdicts verbatim, with no majority vote or synthesis rewrite. If it fails schema, location, digest or driver checks, `check --dedup` retains its failure path. Advisory findings stay in the ledger. |

At Phase 3 harvest, trace direct review commands, indirect agent launches and structured judge entry points. Record a route or a reason for each item in the inventory and test the routed cases. Local self-checks, coding, and deterministic tests keep their current paths. Panel leaf calls terminate at a provider adapter. Update the public skill and phase documentation and the named helper references when the behavior ships.

## 6. Risks and required controls

| Risk | Control and evidence |
|---|---|
| A CLI with nominal read-only mode can read or write outside the proposed scope | Require the Phase 1 isolation contract, deterministic real-boundary probes and effective tool/config evidence. A model declining to attempt an action proves no denial. |
| Project settings, provider mapping or response aliases can silently change the model or effort | Resolve before dispatch with route-specific allowlists. Require serving identity and effective effort evidence for a completed result. A requested value by itself supplies neither proof. |
| Reviewers see different files or stale bytes | Build once, compute the digest before authorization, compare the same bytes at dispatch, and treat later edits as a new review subject to review. |
| A majority or a plausible answer masks a missing gate | Keep counts, explicit dissent and unsuccessful seats visible. Preserve the gate's required independent reviewer and structured evidence. Reproduce findings before disposition. |
| Reuse bypasses cost, destination or posting limits | Show recipients and profile before dispatch, schedule one attempt per seat under a time budget, and keep posting as a separate owner action. |
| Isolating a CLI removes its existing authentication | Provide only an approved route credential through the isolated transport or runner-controlled store. Exercise both driving hosts with isolated authentication. Keep a route disabled if its auth depends on broad access to the host home. |

## 7. Out of scope

Provider expansion beyond seven, automatic discovery or upgrade of model defaults, implementation-agent orchestration, automated fixes and automatic publishing. There is no planned change to the project or plugin owner's authority to merge, post, or tag a release.

## 8. Execution, approval and review protocol

Use the evidence lane and default `auto=false`. The proposed plan instrument is one independent Claude Code review at `high` on the plan and draft Phase 1 spec only, after separate authorization of that packet. Record the reviewed digest and the owner ruling at the plan gate. Each phase needs its own approved spec, focused verification, independent review, refactoring review and record. The released single-reviewer tool can review this milestone until the panel is available.

For implementation evidence, use controlled fixtures before separately authorized, synthetic-only live checks. Record exact command exits, route and effort evidence, packet digest, and residuals. Use the released workflow to judge the phase and use the built plugins to verify the new workflow. Publication and release tagging follow their existing owner gates.

## 9. Verification story

| Phase | Evidence required | Consumers |
|---|---|---|
| 1 | Focused helper tests exit 0. Codecs expose the same decoded content, preflight failures send zero requests, and each real CLI boundary denies deterministic read, write and execution probes. Phase 1 §8 separates offline gates from required synthetic live evidence before activation. | Both plugin copies and panel dispatch |
| 2 | Proposed focused `tests/test_review_panel.py` gate exits 0. Five fixture cases cover agreement, explicit dispute, a lone finding, no findings and unresolved evidence. Partial-run cases exercise missing seats and deadlines. Both profiles admit all seven fixtures and preserve prior rounds. | Standalone skill and workflow adapters |
| 3 | Caller and distribution tests and `python3 devtools/build_plugins.py --check` exit 0. Test each §5 mapping, including other seats completing while a required seat is missing, a seeded finding requiring an approved file outside the diff, and an unchanged valid dedup verdict reaching the checker. Verify isolated launch under both driving hosts. Before activating gate-bearing callers, attach P1-T6 evidence and complete the separately authorized synthetic seven-seat rounds for both profiles. | PR, plan, spec, phase, close and adopted-plan workflows |
| Close | Account for all criteria and residuals, record the independent close review, and run the repository's full regression at milestone close using its prescribed matrix. | Owner and release consumers |

Phase 2 and Phase 3 specs will pin exact new test files, budgets and commands at their owner gates.

## 10. Owner decisions and open questions

| ID | Proposed decision and consequence | Status |
|---|---|---|
| D1 | Default advisory reviews to `light` and require `full` for gates, with both profiles using all seven. Apply the exact effort matrix and gate-bearing seat table. | Open |
| D2 | Adopt the GND-style quorum of three valid responses for reporting. Existing independent gate rules and required structured evidence still apply, so three valid seats cannot override a missing required reviewer. | Open |
| D3 | Allow a tool-free transport or an independently demonstrated host isolation mechanism for a CLI. A route without either remains blocked, preventing a seven-success close. Approve the route capability table in the Phase 1 spec before implementation. | Open |
| D4 | Approve the recipient and packet for independent plan review. Confirm the upstream provider commit and separately authorize synthetic live checks when the fixture and routes are ready. | Open |
| D5 | Keep seven verified, completed routes in both profiles as the close criterion. Permit controlled fixture work and carry live validation into Phase 3 under §4. If a provider is unavailable, a compatible model or route may be re-pinned only with an owner ruling, capability evidence, updated tests and authorization naming the new recipient before dispatch. Otherwise the missing seat blocks close. | Open |
