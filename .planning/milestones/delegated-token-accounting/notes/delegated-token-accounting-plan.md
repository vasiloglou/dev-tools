# Delegated token accounting

**Goal.** Show the owner what each kind of coding agent consumed during a phase, which calls lack evidence and whether the driver was measured independently.

**Revised draft · 2026-12-16 · plan gate pending.** The [agy review](reviews/plan-r1/review.md) requested changes on SHA-256 `0cbd97c206c95ee4236643454c22db4b69a88780bdc2e731888dd4dc7a92ef5d`. The [ledger](reviews/plan-r1/FINDINGS.md) tracks the four repairs and links the rejected first attempt. The amended bytes have no independent review opinion. The review budget is exhausted.

**Complete when** both isolated installations reproduce the same hand-calculated subtotal and coverage gaps across restart, the driver checks remain independent, private evidence stays local, all required checks exit 0, and the close review, question sweep and owner ruling are recorded.

dvt-plan-review {"driver":"codex","decision":"owner selected","rounds":[1],"budget":1,"stop":"Stop after the authorized retry regardless of verdict. Two agy launches total including the rejected attempt."}
dvt-mvp {"version":1,"outcome":"Replay a phase with a measured driver, a repeated native child and a missing child in each installation","core":["phase-1"],"requirement":"O2","command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py::test_delegated_phase_subtotal -q","expected":"Two distinct observations yield 140 input including 30 cached and 17 output, one missing child and partial coverage in each plugin","checkpoint":"First focused run after wiring the native example, within two implementation hours"}
dvt-close {"phases":["phase-1","phase-2"],"questions":["Which delegated sources had measured usage and which gaps remain?","How did replay resolve conflicting or inclusive observations?","What verifies the driver independently of helpers and the controller journal?"],"requirements":{"journey":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py -q","isolation":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_governed_completion.py tests/test_review_tool.py -q","paired":"bash devtools/ci_local.sh parity","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","index":"uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict","legacy":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_reporting.py::test_delegated_legacy_readers -q","exports":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3 and the hosted matrix on merge of the numbered close record","reason":"Focused gates cover each phase during development"}}

## 0. Binding design rules

Each spec discharges the seven [standing rules](../../../../.devtools/project.md#standing-design-rules) by name and the [paired plugin rule](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins). Test each script change first. Cite the motivating run for wording, keep shared instructions general and identical across clients, update affected pages using real sanitized output and bump and rebuild both plugins for every skill or agent change. Keep collection opt-in, evidence private and driver verification independent.

## 1. Scope, sources and authority

The owner requested this evidence-lane plan for [#174](https://github.com/vasiloglou/dev-tools/issues/174). [#172](https://github.com/vasiloglou/dev-tools/issues/172) reports two measured ephemeral helpers with an unverified Desktop driver. That case motivates the partial result. Launcher diagnosis stays with #172. The owner selected agy for the plan review and authorized local planning and review commits only.

Baseline `0d47df77` on main has product 0.2.46. The installed dvtm 0.2.45 governs this plan. The [roadmap](../../../ROADMAP.md) assigns no prerequisite. Ontology admission exited 0 under the project's ownership grace policy. Component review identified one older description, unrelated `cleanup.scan`. Sections 4 and 9 propose tests.

| ID | Source and obligation | Producer and first consumer | Gate |
|---|---|---|---|
| O1 | #174 scope and nested agents. [Prior sweep](../../development-token-accounting/notes/close-question-sweep.md) leaves broader child writers open. Bind only authorized descendants. | Phase 1 capture and import | Native tree and refusal cases |
| O2 | #174 counters, overlap and gaps. Prior sweep preserves unknown Claude output. | Phase 1 reconciliation and report | First example and overlap cases |
| O3 | [Driver verification](../../enforce-phase-token-tracking/003-phase-1-review-repair.md), [setup consent](../../ask-phase-capture-hooks/003-close.md) and [controller boundary](../../unattended-phase-progress/006-close.md). Keep helper-only usage partial. | Phase 1 checks, repeated for each phase 2 source | Driver and isolation cases |
| O4 | #174 external and ephemeral launches, interruptions and restart. | Phase 2 launch and replay | Combined journey |
| O5 | #174 reviews and [agy boundary](../../agy-review/003-close.md). Preserve reviewer behavior and report unsupported usage. | Phase 2 reviewer and report | Review controls |
| O6 | Project rules and #174 acceptance. Ship the native example, guidance and paired controls. | Phase 1 installations | Delivery gates |
| O7 | Same sources. Ship the combined example, guidance and paired controls. | Phase 2 installations | Delivery gates and close |

## 2. Contract proposal and product behavior

The owner selects a project, checkout, milestone, phase, activation, permitted sources, private journal and allowed trace roots or streams. Show what will be retained and how to stop. Require fresh consent for expansion. Existing driver capture alone enables no additional source. A launch or trusted lifecycle event registers one expected attempt with its parent privately. Match completion to that attempt across a restart, even when the parent has ended. Never infer ancestry from time, working directory or model alone.

Report observed counters by phase, role, harness and model with provenance. Distinguish implementation, native child, external helper and review. Show counts of attempts, measured attempts and gaps by reason, including calls without token rows. A private per-attempt breakdown can distinguish same-model siblings by local ordinal. Public results omit identifiers. Distinguish missing fields from measured zero. For Codex subtract cached reads from inclusive input to obtain fresh input. Preserve Claude's separate input, cache reads and writes. Keep reasoning within output. Do not manufacture a comparable total across incompatible buckets.

Select each stable observation once across live capture, history, launch summaries and replay. Collapse identical evidence. Quarantine conflicting counters, leave conflicting assignments unassigned and explain both. Use disjoint detail when it fully covers an inclusive summary. With partial detail, count a trustworthy inclusive summary once at its proven scope. Display covered detail as non-additive and flag attribution gaps. For 150 inclusive input with only 40 traced to one child, report 150, show 40 within it and keep the missing sibling explicit. An aggregate spanning phases stays outside phase totals. If overlap cannot be resolved, exclude disputed contributions and show the gap. Never subtract guessed child costs. Equal counts on distinct calls remain distinct.

A known attempt without evidence remains missing, interrupted, failed or unsupported as appropriate. Keep any independently observed counters. Show open attempts as pending. Unknown inventory means unknown completeness, even if all registered calls ended. Missing driver evidence always makes the phase partial. Only the existing driver check can verify completion. Use a dedicated private delegated journal, imported explicitly alongside the driver journal. Bind launches to the authorized scope even if no driver ran. No delegated interface may arm a driver, write its journal, select the implementation role or supply evidence to `check_phase`. Reject journal aliases and forged origin fields. Keep legacy paths when delegation is disabled. With delegation enabled, route each opted-in event to one writer only.

Use half-open UTC windows by observation time for counters and by registration for attempt counts. A later window shows a carried-in completion under the original phase without a second launch. Reimporting the earlier window shows the late resolution separately without moving tokens. Use the observed stop time for registration when a trusted matching stop alone establishes an observed child with unknown inventory. Refuse unbound stops with a gap. For an unwritable journal, report the failure immediately. Keep incomplete registrations pending until reconciled. Without durable registration, a later report cannot recover that attempt. Default to unknown completeness.

## 3. Dependencies and artifact homes

| Verified component | Existing behavior and proposed reuse |
|---|---|
| `coders.capture` | In `skills/coders/scripts/usage_capture.py`, reuse private transactions, activation, `measure_trace`, `capture_review` and `check_phase`. A matching `SubagentStop` can already add rows to an open parent. It cannot inventory silent launches. |
| `coders.usage` | In sibling `usage_accounting.py`, extend `select_evidence`, `merge_capture`, snapshot validation and `scope_totals`. Existing summary suppression uses session intervals. Descendants need explicit coverage evidence. |
| `review.rounds` | Both process-phase review scripts route Codex and Claude Code through optional capture. The agy packet reader validates the verdict separately. Preserve both contracts. |
| `coders.controller` | `usage_controller.py` reconciles reservations against dedicated journals. Keep qualification, implementation and recovery state outside delegated writes. |

Keep synthetic cases in existing tests. Store plans, specs, reviews and redacted evidence under this milestone. Before adding any module, record the component search and reuse decision. Keep artifacts outside Git when they contain raw inputs or private state.

## 4. Phases and acceptance criteria

### Phase 1

**Read one native family.** This is the only core phase. Start with the existing child fixture in `tests/test_usage_capture.py`. In a disposable project per plugin, enable delegated capture, arm a phase, submit synthetic Codex events and run the proposed `usage_accounting.py import --journal DRIVER --delegated-journal DELEGATED --start DATE --end NEXT_DATE --snapshot FILE`. Allow delegated-only import when the driver is absent. Run `report --snapshot FILE --sha256 DIGEST --rollups`.

| Attempt | Input including cached | Cached | Output |
|---|---:|---:|---:|
| Driver, model A | 100 | 20 | 12 |
| Child, model B, delivered twice | 40 | 10 | 5 |
| Second child registered without usage at completion | unknown | unknown | unknown |
| Observed subtotal | 140 | 30 | 17 |

Require 110 fresh input, 30 cache reads and 17 output, two measured attempts of three, one missing and partial coverage. Verify both role/model rows. First show the missing behavior with the proposed O2 test, then run the same selection after wiring this example. Budget two implementation hours to the first result. If missed, record the failing boundary before widening the example.

Then prove nested parentage with a grandchild, out-of-order delivery, late events, repeated history, an inclusive parent summary, conflicting counters and an unrelated checkout. Require refusal or a visible gap for invalid lineage, cycles, unapproved paths and ambiguous scope. Preserve the existing Claude child fixture and unknown output. A child-only run must fail driver completion. A verified driver remains independently verifiable with missing children. Run the shared controls in §6, including the 150/40 case, before accepting O1–O3.

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O6","producer":"phase-1","consumer":"phase-1"}

### Phase 2

**Include separate launches and reviews.** Depends on the verified phase-1 O2 record. Native stops miss ephemeral processes. Add an opt-in Codex JSON launcher that registers before dispatch and persists counters before stream disposal. Distinguish retries from redelivery.

In delegated mode both `review.rounds` watchers register each reviewer before dispatch under the authorized parent or phase without requiring a driver. Route Codex and Claude Code through `capture_review` with that scoped attempt and call identity, using only the delegated journal. Suppress legacy writes. For agy record unsupported usage separately from the verdict. Test each route with both settings present and repeat without a driver.

Repeat the three-attempt table in phase 1 with a helper contributing 50 input including 10 cached and 8 output, a Codex review contributing 10 including 2 cached and 3 output, one unsupported agy review and one interrupted helper with no counters. Restart the collector between helper registration and completion, replay duplicate results, then repeat import. Require 200 input including 42 cached, 158 fresh and 28 output. Four of seven attempts contribute. Preserve one missing, one unsupported and one interrupted attempt. Separately exercise two measured ephemeral helpers with an absent driver, a Claude review with partial counters and a failed process with observed usage. Preserve process exit, output and review digest. After a collector crash, durable registration stays pending across restart. Only a matched terminal event resolves it. Test interruption and completion without counters (missing) separately.

dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O5","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O7","producer":"phase-2","consumer":"phase-2"}

## 5. Documentation, skills and compatibility

Update `skills/coders/SKILL.md`, `docs/coders.html` and `docs/token-accounting.html` in each phase with sources, consent, recovery and examples. Phase 1 covers the verification boundary in `docs/milestone.html`. Phase 2 covers review guidance in both process-phase references and `docs/phase.html`. Preserve existing invocations, synced use and disabled behavior. Retain old journals and snapshot replay without rewriting them. Version any new representation that old readers could silently miscount. Keep existing journals usable. Prove refusal in the opposite direction under §9.

Both phases own the shared source, inventory review, paired success and refusal in `tests/fixtures/plugin-parity/cells.json` and `devtools/plugin_parity.py`, a failing mutation in `tests/test_plugin_parity.py`, and reviewed pins in the runner, `devtools/ci_local.sh` and `devtools/release_plugins.py`. Check both installed namespaces, clients and workflows. Keep transitional maps empty. Regenerate plugins and the index. Preserve activation and invocation permissions.

## 6. Risks and controls

Run each applicable case in both installations.

- A restart or phase switch can attach an old completion to new work. Restart with two concurrent writers, switch phases at UTC midnight, then finish yesterday’s child. Assert §2 in adjacent and combined windows. Test a stop without a start, all known calls measured with unknown inventory, and write failure before and after registration.
- Parent summaries can hide children or inflate totals. Check §4 in both orders, partial coverage and ambiguous intervals. Complete detail of 100 + 50 replaces a 150 summary. Keep an indivisible cross-phase summary outside both phases. Contrast zero with missing and count 4 reasoning within 12 output as 12. In phase 2, join helper and reviewer summaries to trace history only by proven scope and call identity. Test equal-valued retries, stream redelivery and a two-turn stream ending in a cumulative summary. Count each confirmed increment once. Truncate the second turn and retain the first with a gap. Quarantine uncertain cumulative evidence.
- Public output can leak prompts, paths or IDs through diagnostics, model labels and error text. Inject unique sentinels and inspect reports, diagnostics and retained evidence. Use private temporary streams and reject symlink escapes. Check private permissions and cleanup on success and failure. With driver-only setup, and again after an unapproved root or source expansion, assert no additional collection. Keep the intended reviewer answer separate.
- Test absent and armed-but-unmeasured drivers with each delegated source alone and forged implementation labels. Require partial reports and completion refusal. In phase 2 combine the Codex driver in §4 with a Claude observation of 8 fresh, 3 read, 2 written and unknown output. Require separate provider rows, 12 known output plus one unknown and no combined inclusive input claim.
- Assert one writer for every delegated event, including `SubagentStop`, and reject forged origins and journal aliases including hard links. Compare driver and controller bytes before and after isolated delegated writes. Require a closed, trusted launch inventory matching all attempts, resolved counters and independent driver evidence for complete coverage. Remove the inventory closure and expect unknown coverage.
- An unsupported adapter or write failure can disappear. Surface a redacted collection failure even when no journal entry can be written. Never relaunch work to obtain counters.

## 7. Out of scope

No global process discovery, implicit transcript scans, billing estimates, changes to controller authority, default hook installation or Desktop launcher repair. No claim of native client firing, universal writer support or live provider qualification from synthetic cases. An unobserved and unregistered process cannot be individually inventoried.

## 8. Execution, approval and review

Manual owner gates, `auto=false`. Use the installed review helper with `--subject plan` and `--reviewer agy` on the committed plan alone. Both attempts are retained. The owner authorized no further launches. Classify before repair and account for amended bytes at the plan gate. No spec before that ruling. Each phase needs an obligations harvest, fixture-first spec, owner gate, admission and commit-hook readiness, test-first implementation, focused verification, independent diff review, refactoring review and numbered record. Check reachability and applicable ownership rules. Use the installed phase protocol for fresh private driver entry and matching measured completion in each phase. Missing evidence blocks advancement. Setup and collection require separate consent.

Run local CI via SSH on beast-3 with the project environment and pinned GND. Check required GitHub jobs when a PR exists. At close retain sanitized replay evidence, sweep the declared and recorded questions, obtain independent close review and owner ruling, and record the close. Commit, push, publication, GitHub actions and merge remain subject to owner authority.

## 9. Verification story

Add the proposed O2 and legacy test nodes in phase 1. Require exit 0 and the stated outcomes in each installation. Skips supply no evidence.

| Phase | Gate | Required result and consumer |
|---|---|---|
| 1 | Exact O2 command above, then the close journey command | Both installed reports reproduce §4 and the applicable §6 cases, reject cross-scope input and replay old snapshots. |
| Both | Close legacy command | Extract both installed coders script directories from Git commit `0d47df77f2c081abcfd836b21d616578b6a3cbde` into isolation. Confirm old fixtures work. Feed new delegated journals to old `check --completed` and import, and new snapshots to old report. Require nonzero format refusals without mutation. Missing baseline fails the test. |
| Both | Close isolation command | Require §6 journal comparisons, driver refusal and intact controller reconciliation. |
| 2 | Close journey and isolation commands | Each installation reproduces §4 and all §6 controls, including restart, mixed providers, refused consent and sentinel checks. Reviewer output and process semantics survive failures. |
| Both | Close build, paired, index and exports commands plus focused parity tests | Inspect both deliveries and refusals, legacy readers, mutation detection and reviewed pins. |

## 10. Owner decisions and open questions

| Ruling needed | Proposed decision | Owner gate |
|---|---|---|
| Which sources count toward acceptance? | Require native descendants, separate Codex JSON helpers, both existing review adapters and explicit unsupported agy coverage. | Plan |
| How should ambiguous overlap appear? | Apply §2 to each bucket. Keep attribution within an inclusive total non-additive. | Phase 1 |
| How does a launcher declare expected work? | Approve a private registration and completion interface with explicit scope and restart fixtures. Specify exact commands and schema before implementation. | Phase 1 for native events, phase 2 for external calls |

Carry forward the prior limits on native firing, Claude output and open-ended inventory. At close name the tested sources, remaining gaps and evidence for each answer.
