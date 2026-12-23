# Reliable delivery

**Amended draft · owner ruling pending · auto=false.** Baseline [0.3.0](https://github.com/vasiloglou/dev-tools/releases/tag/plugins-v0.3.0) at `4784560d`. [Claude Code round 1](reviews/plan-r1/review.md) via `review_tool.py` requested changes on `64847da1` (SHA-256 `83ad4702d242623f38b12084877a0710f96d0c33c8387a0b8ea17420fb038eb6`). This amendment addresses F1–F4 and F6. [F5 and F7](reviews/plan-r1/FINDINGS.md) remain deferred to phase 4. The independent opinion covers only the original draft. No implementation, experiment or publication is authorized.

**Goal.** When a run fails or a review repeats, the driver should be able to explain what happened, what evidence to trust and when to stop. Both plugins must produce the same result.

**First useful result.** Arm B and launch the shared hook from main. A fresh self-test distinguishes an event naming B from an event naming another checkout and from no observation. It reveals no paths and creates no eligible run. An empty journal alone remains inconclusive.

**Done when** four changes work in both installations, the protected failures below still refuse, the owner has a recorded disposition for each of the three held investigations, and the close review and question sweep are complete. A hold leaves the ticket open. It earns no credit for a delivered feature.

dvt-plan-review {"driver":"codex"}
dvt-mvp {"version":1,"outcome":"Tell a misdirected Claude submit from an unobserved submit without opening a run","core":["phase-1"],"requirement":"delivery","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_claude_delivery_diagnostic","expected":"Both plugins report wrong checkout, no observation and correct checkout for a fresh self-test, with no new eligible run or journal change","checkpoint":"First focused run within 60 minutes of authorized phase 1 implementation"}

## 0. Binding design rules

Use [project rules](../../../../.devtools/project.md) and [contribution rules](../../../../CONTRIBUTING.md). Each spec addresses the seven standing rules by name. Start with a failing test for each script change, rebuild and version both plugins, cite the incident behind wording, keep shared skills general, preserve both clients, show genuine captures and update the affected site pages. Keep both transitional maps empty. Check the inventory, parity cases, changed callers and paired positive and refusal behavior.

**Incremental** comes from `.devtools/gnd-adoption.json`. Pin only the [synthetic inputs](fixtures/claude-delivery/events.json). Read them into disposable worktrees. Keep this directory unchanged and write generated data elsewhere. The editable handler and accounting reader use the release above as their comparison baseline. The first example needs no later phase, provider account or live event.

dvt-prerequisites {"version":1,"outcome":"delivery","input":{"revision":"5c8baf47654cf6f84b533f11bba692cfc7fe47ff","path":".planning/milestones/reliable-delivery/notes/fixtures/claude-delivery","sha256":"a273767c79ee25bad7fb083db20e2ca4e756dba0f123c2c917e6bc81d02694ca"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_claude_delivery_diagnostic","edges":[],"adoption":{"mode":"incremental","decisions":["capture_probe_matches","decision_manifest_valid","panel_harness_eligible"],"consumer":"skills/coders/scripts/usage_capture.py:hook","application":"extend"}}

| Phase and decision | First consumer and facts | Required distinction |
|---|---|---|
| 1 · `capture_probe_matches` | `skills/coders/scripts/usage_capture.py:hook` receives a probe with freshness, correlation and checkout evidence | Distinguish a matching event, a different checkout and unavailable evidence. |
| 3 · `decision_manifest_valid` | `devtools/build_plugins.py:build` reads the manifest, model, evaluator, tool revision and rendered bytes | Accept a consistent offline export. Refuse altered or incomplete input. |
| 4 · `panel_harness_eligible` | Route selection before `panel_cli_recipe` in `skills/phase/process-phase/scripts/review_tool.py` uses seat, model, harness and delivery evidence | Admit a verified route. Refuse missing or incompatible evidence. |

The declaration names the first public consumer. The three operations depend on multiple facts and have distinct callers. On beast-3 run the installed `phase_tool.py adoption --milestone reliable-delivery --permit extend --route-only` for route inspection. Require exit 0 and `gnd-existing-applications`. A single Boolean `--rule` binding cannot represent these operations.

Apply that skill’s richer model procedure separately in phases 1, 3 and 4. Before coding, map only that phase’s ID to its operation, facts, public caller and expected effects. Each spec pins its own MODEL and PROJECT paths. Require `gnd validate MODEL` and `gnd conformance MODEL PROJECT --format json` to exit 0 with all assertions executed. Then run the corresponding §9 command through both installations. Check allowed, opposite and unavailable inputs. In a disposable build, invert the rule at fixed input and require the caller’s outcome to change. Retain the model, reports and observed effects. Route selection alone proves no behavior. Stop on unsupported bindings.

Phase 1 needs only its own operation. Phase 2 changes guidance. Phase 3 preserves the existing `claude_file_scope` and `claude_import_diagnostics` guards, including their individual Boolean replays.

## 1. Scope, sources and authority

The owner requested one plan for the pending tickets. This is a local development milestone. Earlier approvals belong to their original artifacts. No GitHub issue assignment changes. [#294](https://github.com/vasiloglou/dev-tools/issues/294), #281 and #285 are closed.

| Source and obligation | Existing evidence | Owner of the proof |
|---|---|---|
| [#292](https://github.com/vasiloglou/dev-tools/issues/292) F1–F3 | `coders.capture` filters by activation and session and ignores unarmed events. `coders.usage` counts matching rows. [Desktop close](../../desktop-usage-capture/007-close.md) leaves live delivery unverified. | Phase 1 · delivery, privacy |
| [#296](https://github.com/vasiloglou/dev-tools/issues/296) F2–F3 | `review.rounds` already handles session reuse. `test_claude_follow_up` covers verification and spec. The PR case needs explicit coverage. | Phase 2 · continuity |
| [#290](https://github.com/vasiloglou/dev-tools/issues/290) F1–F2 | `plugins.build` returns the reader unchanged when project policy is absent. `plugins.parity` and `plugins.release` can independently exercise shipped readers. | Phase 3 · manifest, consumption |
| [#277](https://github.com/vasiloglou/dev-tools/issues/277) route and delivery requirements | `review.rounds` has seven seats, Light and Full profiles, and direct API routes alongside CLI recipes. | Phase 4 · harness |
| [#288](https://github.com/vasiloglou/dev-tools/issues/288) experiment | `milestone.preview`, `phase.state` and `coders.controller` already support provisional work. Local plan `aa1d0bb1` has an open review. | Phase 4 hands the decision to the owner at close |
| [#209](https://github.com/vasiloglou/dev-tools/issues/209) timing target | Local `focused-delivery` amendment `d0441bf6`, `notes/focused-delivery-plan.md`, `verdict.md` and `offline-gnd-193.md`. Zero complete pairs. | Owner at close, existing Phase 2 stays paused |
| [#221](https://github.com/vasiloglou/dev-tools/issues/221) dispatch evidence | `coders.capture` can inspect configuration. A later listing cannot establish what selected an earlier event. | Owner at close, explicit start required |

## 2. Contract proposal and product behavior

A diagnosis describes only what was observed. A new review round gets a new brief and may retain context. A published decision table must be independently reproducible. A review seat must identify the actual reviewer and harness. If a result cannot be established, explain what is unknown and keep the existing refusal. Never infer permission, delivery or measured savings from missing data.

## 3. Dependencies and artifact homes

Use phase 1 as the first checkpoint. Phases 2 and 3 require that proof but share no technical dependency on each other. Phase 4 uses phase 2’s vocabulary and a verified phase 1 baseline. Execute in listed order unless the owner changes the selection. No held experiment is a prerequisite.

Keep specs in `notes/phase-N-spec.md`, reviews in `notes/reviews/`, sanitized evidence in `evidence/phase-N/` and immutable numbered records at the milestone root. Keep private traces outside Git. Reuse [capture](../../../../skills/coders/scripts/usage_capture.py), the [review helper](../../../../skills/phase/process-phase/scripts/review_tool.py), the [builder](../../../../devtools/build_plugins.py) and the [independent checks](../../../../devtools/plugin_parity.py). Search the index before adding a function or module.

## 4. Phases and obligations

The owner decides each hold at close (§10). These destinations preserve the investigation IDs without scheduling work.

dvt-obligation {"id":"study-288","defer":"#288 independent-plan-drafts, pending owner decision on overlap evidence"}
dvt-obligation {"id":"study-209","defer":"#209 focused-delivery phase 2, pending new ruling and budget"}
dvt-obligation {"id":"study-221","defer":"#221 isolated CLI study, pending explicit owner start"}

### Phase 1 — Diagnose Claude capture in linked worktrees

dvt-obligation {"id":"delivery","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"privacy","producer":"phase-1","consumer":"phase-1"}

Launch the shipped handler from main with only B armed. Replay the fixture with disposable absolute paths, a fresh single-use probe and private state separate from the journal. A null checkout means send nothing. Exercise main and B separately. Reject stale or repeated probes. A timeout means no observation. No probe can satisfy entry or completion.

Arm A and B for the trace-root controls. Try A’s root, then an explicitly authorized root covering both. Explain the narrowest sufficient scope and never widen it automatically. An ordinary synthetic submit and stop pair outside probe mode counts B alone. On mismatch suggest comparing `--session` or `CLAUDE_CODE_SESSION_ID` with the hook’s `session_id`. Keep foreign and absent sessions indistinguishable.

### Phase 2 — Clarify when a review resumes

dvt-obligation {"id":"continuity","producer":"phase-2","consumer":"phase-2"}

Use a simulated reviewer on unchanged PR revisions. Show the default reuse of an approval, an authorized new round with a new brief and saved context, and an authorized independent replacement using `--no-reuse-session`. Verify invocation arguments and the review budget. Make the reviewer responsible for findings and the driver responsible for the ledger. Match the short approval summary to the head, base, target branch and live tip rules. Without the old patch or target evidence identify exactly which comparison cannot be made. Keep posting authority separate.

### Phase 3 — Verify the rules used to build both plugins

dvt-obligation {"id":"manifest","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"consumption","producer":"phase-3","consumer":"phase-3"}

Before writing, verify the actual GND revision against the declared pin. Render deterministic Boolean decisions into a versioned manifest binding models, evaluator, verified revision and results. Use a shared renderer for packaging, source-only exports and reachability replay. A clean offline build works without GND. Refuse missing inputs, stale outputs, edited tables and unverifiable generation. Repeat identical builds and compare bytes.

Exercise both installed readers against independently expected answers. Detect a reader that ignores the table. Keep 40 local tokens and exclude 900 foreign tokens with a shared prompt ID. Retain delegated refusal and out-of-window malformed-row coverage. Compare against the version-only release so a packaging change cannot silently alter accounting.

### Phase 4 — Verify the coding assistant behind each panel seat

dvt-obligation {"id":"harness","producer":"phase-4","consumer":"phase-4"}

Prefer each model’s compatible coding assistant. Otherwise use Claude Code only with the requested model demonstrably pinned. Separate the actual model, effort, harness version and billing route. For seven seats × two profiles × two installations, record a verified route or a specific refusal. Require complete packet delivery and read-only isolation. Reject truncation, failed authorization, a substituted model or raw chat fallback. Keep non-panel behavior unchanged. Use offline fixtures first. A simulated route never qualifies a live seat.

Prepare the §10 decision report for the owner. Include available evidence, proposed budgets and existing holds. Do not start the studies.

## 5. Documentation and compatibility

Phase 1 updates the coders skill, setup guidance and [usage guide](../../../../docs/coders.html). Phase 2 aligns the [PR skill](../../../../skills/milestone/review-pr/SKILL.md), helper reference and [milestone guide](../../../../docs/milestone.html). Phase 3 owns export instructions, toolchain pins, migration and rollback guidance. Phase 4 owns the panel skill, routing examples and the public capability matrix. Verify every changed instruction in both packaged copies and on the rendered page. Use sanitized real output for illustrations. Preserve invocation restrictions, legacy entry points and synced projects.

## 6. Risks and controls

- A diagnostic could accidentally create a run. Use a separate, bounded probe and a journal equality check. Never log transcript contents or another session’s details.
- A builder and verifier can agree on a wrong rule. Keep known expected results outside the renderer and prove that an intentionally ignored decision fails verification.
- A reviewer can claim a model without proving it. Hold unverified routes. No new provider access, paid trial or credential is authorized.
- The previous two repair-preview failures reproduced on the earlier base and #283. Re-establish the baseline if touching that path. Keep that result separate from live client qualification.
- Stop scope growth once the named outcome and refusals are demonstrated. Carry unrelated findings to an owner decision instead of reopening accepted work.

## 7. Outside the current grant

Phase 1 may change the shipped diagnostic handler and guidance after its spec gate. Leave installed hook registrations, live settings and normal capture eligibility unchanged. Exclude live client qualification, automatic decomposition, development CLI builds, reviewer substitutions, deployment and approval policy changes. Keep prior milestones and GitHub assignments intact. Each experiment requires separate authority and a revised selection.

## 8. Execution and review

Codex prepared the draft. One independent Claude round is complete. Bring the amended digest and the reviewed digest to the owner together. Record any approval and its reason in the plan-gate record using `dvt-plan-delta`. No new review round or phase spec is authorized here.

Each numbered phase needs a spec, explicit owner gate, private capture arm and live driver check, implementation and focused verification on beast-3, independent diff review, refactoring review, completed-run check and record. Follow the project’s coder sampling rules for eligible jobs. Stop on missing capture or a material change to approved inputs. Recheck combined behavior, bump and rebuild changed skills, regenerate the index and verification, then check the staged and PR ranges. Monitor macOS Phase checks. No full suite. Commit, push, post, merge and release require separate authority.

No spend or execution budget has been granted. Proposed first checkpoint is 60 minutes from authorized phase 1 implementation. If the distinction is unobservable, report that limit before expanding the design. Each later spec sets a bounded verification budget. Close with a separate independent review, a question sweep, the owner’s decisions, verification evidence and a close record.

## 9. Verification

The four selectors are proposed tests to add in their phases. Run the exact `dvt-close` commands below on beast-3. Each must exit 0 and demonstrate every mapped assertion. Missing or skipped evidence fails the criterion.

In phase 1 substitute the worktree and transcript placeholders in memory. Use the existing hook envelope in `tests/test_usage_capture.py` (`CaptureTest.claude_hook`). Bind the diagnostic challenge through an existing submit field such as `prompt`. Document the field using sanitized event evidence before claiming client compatibility. Never invent client fields. Consume it only during explicit self-test mode and never retain the payload. Outside that mode, send an ordinary synthetic pair with no challenge. A live client observation is optional, requires separate authorization and must be reported separately. Without it, native Desktop delivery remains unverified.

| Phase and obligations | Proposed selector in `tests/` | Required observations |
|---|---|---|
| 1 · `delivery`, `privacy` | `test_usage_capture.py::test_claude_delivery_diagnostic` | Both plugins distinguish all three probe outcomes with identical journal bytes and no eligible run. Assert no paths, identifiers, challenge or transcript content in diagnostic output. Foreign and absent sessions must have identical output and exits. Cover stale probes, excluded and authorized roots, and one ordinary B observation. |
| 2 · `continuity` | `test_review_tool.py::test_pr_review_session_choice` | Same revisions, three choices, correct brief and session behavior. Check ledger roles and approval wording in both exports. |
| 3 · `manifest`, `consumption` | `test_plugins.py::test_decision_manifest_parity` | Two repeat builds, source export and replay, wrong pin before writes, broken input refusals, independent inversion and usage controls. |
| 4 · `harness` | `test_review_tool.py::test_panel_harness_routes` | All 28 combinations accounted for, explicit unavailable cases, model, packet and isolation controls. Report live gaps. |

dvt-close {"phases":["phase-1","phase-2","phase-3","phase-4"],"questions":["What can a failed submit prove without a live client?","Which panel routes have live evidence?","#288 · Does a measured wait justify an overlap trial, and who owns the decision?","#209 · Should the timing pilot remain paused, and who owns any renewed budget?","#221 · Is there explicit authority to start the CLI study, and who owns the hold?"],"requirements":{"delivery":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_claude_delivery_diagnostic","continuity":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py::test_pr_review_session_choice","manifest":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_decision_manifest_parity","harness":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py::test_panel_harness_routes"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after changes to installed behavior and at close on beast-3","reason":"Verify both packaged installations offline"}}

## 10. Owner decisions and open questions

At the plan gate confirm the four phases, Incremental route and first checkpoint. The recommended disposition for all three studies is **hold**. Preserve the original records and budgets.

The former phase 4 `decisions` obligation moves to the owner’s close sweep. Phase 4 supplies a sanitized report for study-288, study-209 and study-221. For each study the close reviewer must find its issue, evidence or explicit gap, named owner, disposition and next authorization condition in the question sweep. Record each ruling at close. An absent answer blocks close. A panel test cannot authorize a study.

### #288 — Is there enough independent work to overlap?

Local `independent-plan-drafts` at `aa1d0bb1`, `notes/reviews/plan-r1/FINDINGS.md`, `notes/architecture/reconciliation.md` and `timing-retrospective.md` supersede the initial premise. Seven plan findings remain open. Both reviews requested changes. All eight handoffs examined had one successor plan, approved after close. First look for an actual wait with two approved plans. Compare preparing the successor earlier and using #289 unchanged. If no split is needed, stop there.

If selected, resolve the prior findings and freeze a traceable 18.x or 19.x case. Use the producer-held directory control where Translation waits and only Covers can edit. Preserve the whole-draft and permanently protected controls. Require trusted inputs, scope, grants, locks, resources, ordinary acceptance and revalidation after drift. Show one actual retained edit and no duplicate work. Compare both plugins at equal budget, reporting request-to-acceptance time, productive overlap, total tokens and discarded or repeated work. Keep automatic decomposition off without consistent measured gains and owner approval.

### #209 — Can faster delivery preserve review quality?

Keep the original `focused-delivery` phase 1 complete and phase 2 paused. Its amendment needs a ruling, frozen inputs, revised spec and renewed budget. Round 1 counts against its three-round cap. Retain the failed pilot with zero complete pairs. If restarted, follow the [latest ticket update](https://github.com/vasiloglou/dev-tools/issues/209) and the archived verdict. Match #193, agy-review and codex-hook-updates with alternating order, equivalent GND permissions, reviewer settings and gates. Keep the historical comparison arms separate from this release.

Trace every consumer before review, preserve full cumulative diffs and prior patch references, and only overlap authorized checks on immutable inputs. Reuse evidence only where permitted with identical inputs, tools, environment and command. Retain stopping limits, independent final review and close. Require both known defects and a hidden regression to block, 73 valid links counted once and stale receipts refused. Stop on leakage, incomplete pairs or quality loss. Record review calls, waits, repeated checks, interruptions and fresh versus cached tokens. Require 25% median spec-to-close reduction and at least 25% in two of three pairs with no regression on request or first-plan clocks. Claim whole-cycle savings only if the request clock independently meets the target.

### #221 — Can a CLI report the hook registry used at dispatch?

Wait for an explicit start before setup. Retain the two-engineering-day cap on beast-3, isolated binary, settings and linked checkouts, disabled development hooks and no paid prompts. If started, pin the Codex CLI, bind ordered matches including duplicates and eligibility to the invocation, thread, checkout and registry revision. Pause after selection, replace a same-slot command and reload. Require the original snapshot or refusal. Return the patch, sanitized observations, limits and maintenance estimate. Keep the inspection warning and both clients unqualified pending owner review. No distribution or Claude changes.

**Close questions**

- What can a failed submit prove without a live client?
- Which panel routes have live evidence?
- #288 · Does a measured wait justify an overlap trial, and who owns the decision?
- #209 · Should the timing pilot remain paused, and who owns any renewed budget?
- #221 · Is there explicit authority to start the CLI study, and who owns the hold?
