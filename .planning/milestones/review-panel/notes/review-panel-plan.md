# Review panel milestone plan

**Status (2026-12-07)** — Revised after [round 4](reviews/plan-r4/review.md) (r4). This revision awaits independent review and the plan gate. Execution also needs a pinned review-providers baseline and the Phase 1 owner gate.

Give dvt a shared `review-panel` skill that runs seven independent, read-only reviews of one pinned diff or other review artifact and reports where reviewers agree, disagree, or raise a finding on their own. The milestone is complete when both profiles have exercised all seven approved routes with the same packet per run, every LLM-backed review caller is covered, and caller-specific gates still accept only valid evidence.

## 0. Binding design rules

- **One packet per round (r1).** Freeze the input before dispatch and give every reviewer identical decoded UTF-8 packet bytes, including the neutral brief and permitted context. Pin the revision and digest. The spec defines the transport envelope allowlist and rejects added host or project context. A changed packet starts a new round.
- **Read-only review at high or below.** Enforce this at dispatch per adapter. A reviewer receives the packet and cannot use tools, delegate, inspect the host checkout, or make changes. Verify dispatch against resolved settings. Refuse a route without an established effort ceiling or isolation mechanism. Retain the actual model and evidence for each accepted result.
- **Independent evidence.** Reviewers work from the same input without seeing each other's answers. Preserve each answer and every missing or invalid result. A panel summary is advisory evidence. The caller retains reproduction, gate and posting authority.
- **Explicit disclosure scope (r2).** Bind launch authorization to one round, packet digest, profile and resolved transport, endpoint, allowed serving backend, model and effort of each recipient. Preflight the entire roster before transmission. Changed input, routes or recipients require new authorization.
- Apply the seven standing design rules in [.devtools/project.md](../../../../.devtools/project.md), and record reuse decisions before writing a new module.

## 1. Scope, sources and authority

| Obligation | Source and evidence | Phase and gate |
|---|---|---|
| O1. Seven confirmed reviewer routes, one pinned packet, read-only, effort at most `high` | Owner direction, 2026-12-07. Route facts come from the review-providers Phase 1 settings, verification note and helper in the `codex/review-providers` worktree. | 1, P1-A through P1-C |
| O2. GND-style light and full profiles, with agreement and disagreement backed by each review | Owner direction, 2026-12-07. Reference GND checkout at `80fdf192d5367b676bf98f93b9a75146143b8c39`, `src/gnd/skills/gnd-review-panel{,-light}/SKILL.md` and `src/gnd/review/{runner,report,request,adapters}.py`. | 2, P2-A through P2-C |
| O3. Shared entry for PR, plan and every other LLM-backed review | Owner direction, 2026-12-07. Current sources include `skills/milestone/{review-pr,start-milestone,process-phase,process-milestone}`, `skills/phase/process-phase` and `agents/phase-code-reviewer.md`. | 3, P3-A |
| O4. Preserve gate meanings, independence and downstream evidence contracts | `.devtools/project.md`, milestone `review-tool.md` and `review-convergence.md`, phase `implement.md` and `phase_tool.py check --dedup`. | 2–3, P2-B and P3-A |
| O5. Support both hosts, both dvt plugins and synced copies | `.planning/PROJECT.md`, `CONTRIBUTING.md`, `devtools/build_plugins.py`, `devtools/sync.py`. | 3, P3-B, then close |

The owner approved the evidence lane and drafting. The review instrument, plan gate and phase rulings are separate. The planning checkout is based on `314499028d906e3ef41633959ef3b7af95fc7f5d`. The review-providers worktree is based on `2259ecb99216901a1c59ac84271693e300780ce7` with the provider implementation in local changes. Treat those changes and their evidence as planning inputs. Record the approved commit and declared route controls at the Phase 1 owner gate. Offline and live proof follow at their named gates. (r3)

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

Keep model assignments in the existing reviewer settings. These are pinned choices for this project. There is no automatic substitution. The helper reports route, model, effective effort and terminal status for every seat. Local refusal prevents all initial sends in a panel round. Missing or contradictory serving-model or effort evidence precludes a completed result. Use the pinned base/head diff for PR and phase reviews, named artifacts for plan, spec and close reviews, and the constrained diff/inventory/index packet for duplication audits. Add only caller-allowlisted context pinned to the same revision. Measure each qualified route's safe packet capacity under its exact live controls and use the minimum for the chosen profile. Missing capacity evidence means the route is unqualified. An oversized packet produces a refusal before any panel send. Scoped advisory reviews may use a smaller packet under new authorization. Gate-bearing callers keep their complete pinned input and follow the explicit contingency in §5. (r4)

| Profile | Proposed behavior |
|---|---|
| `light` | Run all seven. Use the exact route levels from Phase 1 §6, proposed as `medium` for Codex and Claude and `high` on the other five. Use a shorter deadline and a concise brief. Default for advisory reviews. |
| `full` | Run all seven using the exact Phase 1 controls for `high`. Allow more time and require evidence for every requested check. Required whenever a review satisfies an existing gate. |

Borrow GND's named profiles, bounded independent dispatch, per-seat records and validated synthesis. Keep the implementation in dvt with no GND runtime dependency. GND's reference roster has six seats, some effort defaults above `high`, and instructions that are weaker than the proposed isolation boundary. The profile controls are common to all seven input packets within a run. Neither profile chunks, truncates or enriches one reviewer's copy independently.

Start with at most three active seats in either profile, for up to three scheduling waves. Put the gate-bearing seat in the first wave for gate-bearing runs. Phase 2 will set the overall deadline using offline scheduling fixtures and verify that a slow provider cannot starve a later seat. Use separately authorized live latency evidence to tune budgets before activation. (r3)

Use `agreed` for the same consequential claim supported by at least two distinct completed seats without explicit dissent, `contested` when reviewers explicitly support and refute the same claim, and `single-reviewer` for one supported claim with no other explicit position. Leave ambiguous matches ungrouped and flag them as unresolved. Link raw excerpts and available locations. Keep failure, invalidity, timeout and silence separate from dissent. Report completed reviews out of seven, including the driver's matching seat, and label fewer than three completed reviews as insufficient for panel synthesis. The driver's matching seat also counts toward advisory agreement because it reviews independently from the same packet. It cannot satisfy the different-harness gate. The driving session proposes the groups from recorded answers. The runner validates claim references, excerpt text, seat counts and labels deterministically and adds no synthesis call. Reproduce consequential findings before disposition regardless of how many seats raised them. (r2)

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

The gate order is approved review-providers baseline → Phase 1 spec approval → Phase 1 offline verification and close → Phase 2 → Phase 3 activation → milestone close. Phase 1 spec approval requires declared controls and evidence methods. Phase 1 close requires all seven offline fixtures and four real CLI-boundary probes. A failed offline criterion blocks Phase 1 close and the Phase 2 owner gate. The owner may allow preparatory Phase 2 fixture drafting against the pinned interfaces while those gates remain pending. At Phase 3, first use the spec's synthetic-only qualification admission to establish live evidence and capacity per pin and profile. Then run a separately authorized seven-seat verification with a synthetic packet and normal production preflight in each profile. Qualification results establish capabilities. The seven-seat verification results exercise the panel end to end. Neither is project review evidence or counts toward a project review quorum. Activation and milestone close need both. (r3)

## 5. Documentation, skill and compatibility surfaces

For this project, the gate-bearing seat is Claude for a Codex driver and Codex for a Claude driver. Resolve the driver from the caller's established identity. Refuse a gate-bearing launch for an unknown driver. The caller declares its answer contract in the pinned brief before authorization. A gate-bearing seat must be `completed` with caller-valid output and matching pins. Its review is evidence for the existing gate. The owner still rules on approval and the caller still reproduces and dispositions findings. (r2)

**Operational contingency (r4).** Before any seat starts, a known unavailable or safety-held seat or oversized complete packet refuses the panel with zero sends. After the first seat starts, a seat's ordinary outage, including an expired login at recheck, ends only that seat's attempt. The scheduler still considers all other seats, even if the unavailable seat was gate-bearing. A valid gate-bearing answer remains usable if the round is eligible and the caller's usual rules are met. A missing gate-bearing answer leaves the gate pending. A stale subject or interruption stops pending dispatch and makes the round ineligible for current gate use.

An isolation, destination or effort-control incident places a durable safety hold on the **seat**, across both profiles and all current and replacement configurations. The hold applies to panels, single-reviewer exceptions and seven-seat verification. Matching active attempts are cancelled where possible and cannot yield eligible evidence. The incident also holds the affected round's gate evidence, including completed answers. The seat's identity comes from the fixed roster and survives route, backend, model, launcher, policy, profile and host changes. A new configuration may be declared and may collect offline and separately authorized sealed synthetic evidence for remediation while the hold is active. Neither a successful probe, an accepted capability record nor a configuration change lifts it. Only the owner can approve readmission for the exact configuration after accepting offline and synthetic evidence for both profiles against the current hold. Previous and other configurations remain unavailable under that ruling, old round holds remain in force, and new project review requires a fresh grant. Both driving hosts and every caller use the same authoritative safety state. If it is unavailable, project dispatch refuses. See spec §6 for state and race handling. (r4)

For an oversized input or ordinary availability failure, an existing gate that permits a single independent review may use an explicitly authorized **single-reviewer exception**. The workflow first records the unsuccessful panel round. The owner authorizes a distinct round for the established different-harness reviewer, the entire pinned review packet, and the caller's answer contract. Use only a qualified read-only route capped at `high` with its own measured capacity and the same subject and context. An unavailable gate-bearing route or a packet too large for that route keeps the gate pending. No unattended fallback, reduced-roster panel or retry of a seat in the same round. The exception is single-reviewer evidence and cannot count toward seven-seat verification, quorum or activation. A control incident must be cleared before an exception can be used with any affected route or subject. (r2)

| Caller | Profile and pinned input | Evidence accepted by caller |
|---|---|---|
| `review-pr` in both plugins and issue handling that invokes it | Full. Base/head diff and approved relevant files at the pinned head. | `text_final_verdict` with the caller's code-review vocabulary. Preserve exact-head findings and separate authorization for posting. |
| Plan review in `start-milestone` or `process-milestone`, including a future `review-plan` | Full. Named plan, spec and explicitly cited context approved for the round. | `text_final_verdict` with the plan review's vocabulary, such as `READY` or `REVISE` when that pair is chosen. Record the verdict verbatim as plan evidence. |
| Milestone phase diff and any selected independent spec review | Full. Exact diff and approved files or named spec bytes and pinned context. | `text_final_verdict` with the vocabulary of the specific phase diff or spec brief. Preserve spec and phase rulings, finding reproduction and bounded convergence. |
| Delegated advisory refactoring, coverage or reuse judgment, and optional `phase-code-reviewer` | Light by default. Use the scoped diff or artifact and approved tests, inventory or component entries. | `text` with no mandatory verdict for advisory judgments. If project policy makes the review gate-bearing, use Full, declare that caller's required contract, and require the established independent seat. |
| Milestone close in `process-milestone` | Full. Named close record and approved evidence. | `text_final_verdict` with the close review's vocabulary and the gate-bearing seat's independent evidence. |
| Adopted-plan duplication audit | Full. Existing pinned diff/inventory/index packet and approved counterpart excerpts at the candidate revision. A genuinely empty deterministic inventory uses zero model calls. | `dedup_json`. Extract only the gate-bearing seat's validated result with its packet hash and independently sourced run metadata. Preserve its verdicts verbatim and the existing schema, location, digest and driver checks. Advisory findings stay in the ledger. |

At Phase 3 harvest, trace direct review commands, indirect agent launches and structured judge entry points. Record a route or a reason for each item in the inventory and test the routed cases. Local self-checks, coding, and deterministic tests keep their current paths. Panel leaf calls terminate at a provider adapter. Update the public skill and phase documentation and the named helper references when the behavior ships.

## 6. Risks and required controls

| Risk | Control and evidence |
|---|---|
| A CLI with nominal read-only mode can read or write outside the proposed scope | Require the Phase 1 isolation contract, deterministic real-boundary probes and effective tool/config evidence. An incident holds the seat across profiles and successor configurations until the owner readmits a specific pin. |
| Project settings, provider mapping or response aliases can silently change the model or effort | Resolve before dispatch with route-specific allowlists. Require serving identity and effective effort evidence for a completed result. A requested value by itself supplies neither proof. |
| Reviewers see different files or stale bytes | Build once, compute the digest before authorization, compare the same bytes at dispatch, and treat later edits as a new review subject to review. |
| A majority or a plausible answer masks a missing gate | Keep counts, explicit dissent and unsuccessful seats visible. Preserve the gate's required independent reviewer and structured evidence. Reproduce findings before disposition. |
| Reuse bypasses cost, destination or posting limits | Show recipients and profile before dispatch, schedule one attempt per seat under a time budget, and keep posting as a separate owner action. |
| Isolating a CLI removes its existing authentication | Provide only an approved route credential through the isolated transport or runner-controlled store. Exercise both driving hosts with isolated authentication. Keep a route disabled if its auth depends on broad access to the host home. |

## 7. Out of scope

Provider expansion beyond seven, automatic discovery or upgrade of model defaults, implementation-agent orchestration, automated fixes and automatic publishing. There is no planned change to the project or plugin owner's authority to merge, post, or tag a release.

## 8. Execution, approval and review protocol

Use the evidence lane and default `auto=false`. With Codex driving this milestone, use Claude Code at `high` for independent plan review of the plan and draft Phase 1 spec only, after separate authorization of that packet. Record the reviewed digest and the owner ruling at the plan gate. Each phase needs its own approved spec, focused verification, independent review, refactoring review and record. The released single-reviewer instrument can review this milestone until the panel is available.

For implementation evidence, use controlled fixtures before separately authorized, synthetic-only live checks. Record exact command exits, route and effort evidence, packet digest, and residuals. Use the released workflow to judge the phase and use the built plugins to verify the new workflow. Publication and release tagging follow their existing owner gates.

## 9. Verification story

| Phase | Evidence required | Consumers |
|---|---|---|
| 1 | Focused helper tests exit 0. Codecs expose the same decoded content, preflight failures send zero requests, and each real CLI boundary denies deterministic read, write and execution probes. T6 and T8 fixtures prove that holds survive a profile switch or replacement configuration, that evidence alone cannot lift a hold, and that only a current owner ruling readmits the named pin. Live evidence remains due before activation. | Both plugin copies and panel dispatch |
| 2 | Proposed focused `tests/test_review_panel.py` gate exits 0. Five fixture cases cover agreement, explicit dispute, a lone finding, no findings and unresolved evidence. Partial-run cases exercise missing seats and deadlines. Both profiles admit all seven fixtures and preserve prior rounds. | Standalone skill and workflow adapters |
| 3 | Caller and distribution tests and `python3 devtools/build_plugins.py --check` exit 0. Test each §5 contract, a missing gate-bearing seat despite other successes, an ordinary recheck outage while a gate-bearing seat is still pending, a control incident holding a previously completed answer, a recorded whole-input exception and its refusal cases, a seeded finding requiring approved context outside the diff, and unchanged dedup verdict delivery. Verify isolated launch under both driving hosts. Before activation, attach P1-T6 qualification evidence with measured usable capacity and complete the separate seven-seat synthetic verification for each profile. | PR, plan, spec, phase, close and adopted-plan workflows |
| Close | Account for all criteria and residuals, record the independent close review, and run the repository's full regression at milestone close using its prescribed matrix. | Owner and release consumers |

Phase 2 and Phase 3 specs will pin exact new test files, budgets and commands at their owner gates.

## 10. Owner decisions and open questions

| ID | Proposed decision and consequence | Status |
|---|---|---|
| D1 | Default advisory reviews to `light` and require `full` for gates, with both profiles using all seven. Apply the exact effort matrix and gate-bearing seat table. | Open |
| D2 | Adopt the GND-style quorum of three valid responses for reporting. Existing independent gate rules and required structured evidence still apply, so three valid seats cannot override a missing required reviewer. | Open |
| D3 | Allow a tool-free transport or an independently demonstrated host isolation mechanism for a CLI. A route without either remains blocked, preventing a seven-success close. Approve the route capability table in the Phase 1 spec before implementation. | Open |
| D4 | Approve the recipient and packet for independent plan review. Confirm the upstream provider commit and separately authorize synthetic live checks when the fixture and routes are ready. | Open |
| D5 | Keep seven verified, completed routes in both profiles as the close criterion. Approve the separate synthetic paths in §4 and the seat-level safety hold in §5. The hold covers both profiles and survives any successor pin. Only the owner can readmit a specific pin against the current hold after accepting evidence for both profiles. Readmission does not replace the new packet and recipient grant. | Open |
| D6 | Approve packet-only gate reviews with pinned, caller-allowlisted context and measured route capacities. Approve the explicit one-reviewer exception for eligible existing gates when a complete panel review cannot launch or finish. This exception never qualifies a panel. | Open |
