# Phase 2 · Dispatch authorized milestones in parallel

## 1. Status

owner-decided (2026-12-16) · [Owner ruling](phase-2-gate.md) (o)

## 2. Provenance

The owner approved [the plan](parallel-milestones-plan.md) at f11d1bf7 through [001](../001-plan.md) (o). [Plan review](reviews/plan-r1/FINDINGS.md) covered 2d2e8c6e only, SHA-256 82a7e288f8547897c32bb0d565d96c801403ff09b286796858e62ca09318ff92 (r1). [002](../002-phase-1.md) at 9d718198 records G1. [Gemini](reviews/phase-1-r4/FINDINGS.md) reviewed e0d49acf, with review text SHA-256 2333385d1fbf4a6d38dab0242e290d689500ae3dc376972b4e94aa27c7bd6e06. No independent opinion covers the revised plan, repaired preview or this spec. [Entry evidence](../evidence/phase-2/entry.md) binds the linked checkout. The owner requested phase 2 with manual gates retained.

## 3. Obligations

| Source | Required observation | Discharge |
|---|---|---|
| #171 A2, §§1–4 O3, F2 (r1) | One project lock, full selection, atomic phase and close exchange, both wave directions, path and capacity limits | §6 reservation and worker, §8 stories 1–3 |
| A2–A3 O4, §§3–4, #145 close | One checkout process and capture producer per worker, measured entry and stop, every successor checked | §6 worker, stories 1, 3 and 5 |
| A3 O5, F1/F3/F4 (r1), permissions close | Separate run and milestone authority, exact base or artifact, committed chain, bounded effects, independent review | §6 authority and evidence, stories 4–5 |
| §6 and deferred F5 (r1) | Require prior accepted shared revision before a new writer | §6 refresh, story 3 |
| §5, A6 O8 increment | Both installations, synced paths, paired effects and refusals, pin callers | §4, §6 delivery, G5 |
| 002, §§7–10 | Resolve cost-source and ambiguous headings. Preserve the three close questions. F6 rejected. F7 remains with phase 4 | D3, §9–11 |

Plan §9 selections follow.
> | G2 | 2 · Extend that file. Run `tests/test_usage_progress.py`, `tests/test_usage_controller.py`, `tests/test_milestone_actions.py` and affected wave cases in `tests/test_tools.py`. | Real disposable Git worktrees with controlled worker barriers. Verify event order, peak counts, distinct usage bindings, contention, owner stops and no cross-credit. |
> | G5 | Every phase · Focused plugin parity regression, build check, merge-base parity, `bash devtools/ci_local.sh parity`, strict index and applicable reachability, release and commit checks. | Paired effects and refusals, no skipped cases, generated exports current and no lost legacy invocation. |

dvt-obligation {"id":"O3","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O5","producer":"phase-2","consumer":"phase-2"}

## 4. Standing rules

| Rule | Application |
|---|---|
| Schedule across milestones | Preserve ordered phases inside each worker. Story 1 checks overlap at the first verified release. |
| Treat the manifest as data | No commands, grants or worker paths from project data. Stories 4–5 check provenance. |
| Keep one active worker per milestone | Project-wide identity independent of selection. Story 2 races two coordinators. |
| Keep private journals, grants, tokens and transcripts outside the repository | Store opaque references only. Story 5 scans public bytes and both streams. |
| A script change comes with a test | Map each surface below to G2 or G5, including mutation controls. |
| The plugins are rebuilt, and released under a new version | Bump both with release_plugins.py bump, check exports. Publication needs separate authority. |
| A wording change says what prompted it | #171 requires explaining why 31 can start while its third phase waits. |
| Shared skills stay general | Use declared refs, paths and settings. Test renamed slugs and alternate root. |
| Both agents read the same file | Check process-roadmap and process-milestone in Claude Code via ${CLAUDE_PLUGIN_ROOT}, resolved Codex paths and sync. |
| Captures on the site are real output | No site captures proposed. |
| The page that describes it is updated too | Update docs/milestone.html and docs/coders.html. Check adoption and contribution guidance. |
| Every feature ships in both plugins | G5 checks isolated success and refusal in dvtm and dvtp. Both transitional maps stay empty. |

## 5. Goal

G2 exits 0 when controlled workers in linked Git checkouts reach exactly the authorized peaks, 31 advances through two verified phases while 29 and 30 remain active, and only the two verified decisions together admit its third phase. Every denied transition makes zero unauthorized effects.

## 6. Design

| Capability | Component searches | Decision |
|---|---|---|
| Graph and proof | roadmap preview, milestone evidence | Reuse milestone.preview and phase.state. Adapt observation to expose pinned facts before rendering. |
| Exclusion | wave reservation paths, occupied | Adapt Execution.occupied and reuse common locking. New scheduler needed because wave assignments identify tracks inside one phase. |
| Per-checkout progress | usage controller, capture producer | Reuse coders.controller and coders.capture. Wrap the trusted supervisor for cross-milestone checks. |
| Authorization | milestone intake, milestone grants, milestone permissions | Reuse the intake, grants and permissions components for each child. Add a distinct run binding. |
| Delivery | plugin parity, installed plugin | Adapt plugins.parity and plugins.build using existing installed paths. |

### Run and event order

Make process-roadmap/references/dispatch.md the normative home for the following order. Under skills/milestone/process-roadmap/scripts adapt roadmap.py (80–150 lines) with main(argv=None, *, observer=None, supervisor=None). Expose NAME run --workers N [--select SLUGS] with the existing harness option. The skill maps workers=3 to --workers 3. A bare name remains preview. Reject missing, repeated or nonpositive limits, bad graphs and routes before writes. No command line grant, project-supplied launcher or implicit worker. A missing trusted host exits 2 with setup guidance. Keep preview independent.

Add dispatch.py (500–850 lines) with run(root, name, *, harness, selected, workers, supervisor), admit(snapshot, slug, unit, *, host) and settle(ticket, event, *, host). Expose run through the installed module for a trusted host to call with its supervisor object. The host provides fresh authority and checkout bindings, atomic capacity reservations, process launch in the approved directory and verified stop events. Package the adapter that invokes advance_worker in that child. Exercise this exact entry in both isolated installations. A standalone shell without a host cannot launch. Test doubles replace provider effects only. Use existing supervisor callbacks and process handles. Never accept completion from a child message alone.

1. Validate routing, committed selection and explicit run authority. Bind the canonical project, provider, manifest SHA-256, selected slugs in manifest order and positive maximum. Bind each milestone separately to topic, checkout, approved plan, driver, delegation and remaining effect limits. Changing the run tuple requires new run authority. A changed plan holds that milestone and dependent proofs. Preserve other grants and counters.
2. On entry and each verified event, take a fresh snapshot under the common lock. Resolve the effective first unfinished unit and predecessors with Phase 1 evidence. Require explicit order if fenced phase examples make fallback ambiguous. Refuse disagreement with the workflow. Recheck current tips, capacity and generation before publishing. Skip blocked candidates in manifest order. Unselected producers can supply evidence only.
3. Reserve all paths, milestone, checkout and capacity before any launch or authorized setup. Create a new topic only with explicit permission at its pinned base. Revalidate the resulting checkout. Spawn one child per active milestone with its own working directory. Do not change the coordinator directory. Dispatch other fitting work without waiting for siblings.
4. Recompute on confirmed receipts, denials, exits and releases. Ignore duplicate events. Hold unacknowledged launches or uncertain effects with their charges. Wait on actual active handles only. When no further work can advance, report units, proofs, waits and next actions. Exit 0 for completion or ordinary waits, 1 for unresolved effects and 2 for invalid invocation or missing integration.

### Reservation and refresh

Adapt skills/phase/process-phase/scripts/milestone_execution.py (170–320 lines). Share the existing milestone_state.py registration_lock on dvt-milestone-progress.lock in the Git common directory. Keep dvt-milestone-waves.json unchanged. Add a versioned sibling dvt-roadmap-reservations.json. Initial shape follows.

~~~json
{"version":1,"generation":0,"owners":{},"accepted":{}}
~~~

Key owners by project and slug. Bind a unique attempt, unit, generation, pins, topic, actual unit paths, opaque capacity reference and state reserved, active, yielding or held. Serialize read, compare and publish by flushed temporary file, atomic replace and directory sync. Reject corrupt or unsafe state. No worker wait, nested progress lock or remote call inside the lock. Use host-side atomic account debits across projects, with pending holds on partial failure. Avoid charging the same reservation twice.

Use Execution.reservations and released on admission. Make Execution.occupied consult roadmap ownership before wave publish and resume. Share path normalization and capacity checks in both directions, including milestone ownership, ancestor paths, NFC and case aliases. Refuse unprovable mappings. Require compatible installed writers. Reserve all planning, input, review, implementation, evidence and close paths for the unit. Compare actual writes including new files, deletions and renames before acceptance.

Persist the last accepted writer revision and blob or deletion for every shared path across release (F5). Before a new grant require that revision in the new tip and matching current bytes, or separately authorized conflict resolution with verified integration evidence and rerun comparisons. Otherwise wait for refresh. Never merge automatically. Keep the original roadmap starting base separate from this refreshed unit pin.

### Worker and authority

Add worker.py beside dispatch.py (330–600 lines). Bind advance_worker(ticket, *, route, selection, supervisor) to usage_controller.at_checkout and advance with scope="milestone", phase null and all ordered phases. Preserve direct and legacy scope="roadmap". Use a supervisor wrapper with authorize(unit, stage, *args) and reconcile(unit). The initial null admission checks identity. Each phase admission exchanges paths atomically after the preceding verified receipt. Guard reconcile(None) before any close effect, including entry after the last phase. Keep ownership through the verified close. A blocked transition yields completed paths and releases its slot only on confirmed stop. An uncertain predecessor keeps ownership.

Check authority before every effect and at acceptance. Reuse milestone_intake.decide and milestone_grants action checks for review, capture, repair and commit. Require matching branch, checkout, route, single producer, live entry and completed usage for each coding turn. Debit before spend. Keep independent reviewer limits separate. A run grant supplies no individual rulings. Preserve auto=false unless explicitly delegated for that milestone. A missing gate stops before that effect. Require a host that enforces write scopes before writes and audits actual changes afterward. Refuse an unsupported route. Hold changed generations or unmatched results without refund or cross-credit.

### Evidence and delivery

Add write_inputs(ticket, *, checkout, evidence) in worker.py (120–220 additional lines). Reuse Evidence.input_links and accept. Check base ancestry and exact bytes. For artifact links, copy verified regular Git blobs only to distinct reserved destinations after approval. Reject links, aliases, traversal, existing conflicts and unsafe ancestors. Recheck copies before use and acceptance. Commit the unit input manifest with project, slug, unit, plan_sha256, original base, predecessor and links even for empty inputs. Emit exactly one dvt-roadmap-record binding its path and digest and the outputs in the existing record. Verify the committed result from an independent checkout.

Adapt devtools/plugin_parity.py Probes.roadmap and inventory, build and release checks where counts change (100–260 lines). Review cells.json, document hashes, independent counts, sync, devtools/ci_local.sh and both skill callers. Add a failing mutation first. Rebuild paired exports from source. Document required supervisor callbacks, refusals, limits and offline coverage.

dvt-premises {"claims":{"host":{"kind":"assumption","statement":"A host may lack enforceable worker isolation or shared capacity accounting."},"order":{"kind":"assumption","statement":"An ordinary plan may contain phase headings inside examples."}},"depends":[]}
dvt-observations {}

Both cases have explicit refusal controls. No live availability assumption is required.

## 7. Decisions

| ID | Proposed ruling | Alternative and cost | Status |
|---|---|---|---|
| D1 | Enable explicit run through a trusted supervisor with separate checkout processes and event-driven admissions. | A CLI that starts arbitrary project commands loses the permission and capture boundary. Missing integration exits 2. | Approved (o) 2026-12-16 |
| D2 | Use the common progress lock, separate reservation file, current-unit exchange and durable last-writer pins. | Whole-milestone ownership serializes independent work. Releasing all history permits stale writes. | Approved (o) 2026-12-16 |
| D3 | Hold ambiguous fallback orders for explicit clarification. Accept exact proofs only and require refresh before shared writes. | Guessing can admit the wrong phase. Waiting can require an owner amendment even for a harmless example. | Approved (o) 2026-12-16 |
| D4 | Approve the stories, answers, estimates, focused gates and fixture-first implementation. Omit optional spec review. | Independent spec review needs a separate launch. Retain mandatory diff review after implementation. | Approved (o) 2026-12-16 |

## 8. Tests

On beast-3 with pinned GND use PT for uv run --no-project --python 3.11 --with pytest python -m pytest and PY for uv run --no-project --python 3.11 python. Every positive selection expects exit 0. Assert exact inner exits from [the answers](phase-2-answers/README.md). Keep initial failing output before production edits.

| G2 case in tests/test_process_roadmap.py | Observation |
|---|---|
| test_dispatch_early_duckdb | Story 1 at limits 1, 2 and 3. Check barrier order, stop before release, alternate decisions and exactly one third admission. |
| test_dispatch_contention | Story 2 in both orders including interrupted attempts, normalized paths, capacity and independent progress. |
| test_dispatch_successor | Story 3 on phase exchange, close and final-prefix entry. Check zero stale writes and fresh pins. |
| test_dispatch_inputs | Story 4 with both modes and each substitution. Replay each committed unit from another checkout. |
| test_dispatch_authority | Story 5 for each effect, private markers, invalid CLI, stale grants, manual gates, ambiguous order and cross-credit. |

| Gate | Command | Expected exit |
|---|---|---|
| G2 first overlap | `PT tests/test_process_roadmap.py::test_dispatch_early_duckdb -q` | 0 |
| G2 all stories | `PT tests/test_process_roadmap.py -q` | 0 |
| O4 controller and native transitions | `PT tests/test_usage_progress.py tests/test_usage_controller.py tests/test_milestone_actions.py -q` | 0 |
| O3 wave exclusion | `PT tests/test_tools.py -k wave -q` | 0 |
| O5 action grants | `PT tests/test_milestone_grants.py tests/test_milestone_permissions_journey.py -k "revoke or fresh_delegation or matched_actions" -q` | 0 |
| G5 paired delivery | `PT tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -q` | 0 |
| Generated exports | `PY devtools/build_plugins.py --check` | 0 |
| Merge base compatibility | `PY devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"` | 0 |
| Installed parity | `bash devtools/ci_local.sh parity` | 0 |
| Index integrity | `PY plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | 0 |
| Phase component changes | `PY plugins/dvtm/skills/components/scripts/components_index.py changed --base 9d718198 --strict` | 0 |
| Reachability binding | `PY plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/parallel-milestones/evidence/phase-2/reach-start.json` | 0 |
| Release readiness | `PY devtools/release_plugins.py status` | 1 when ready after merge |
| Staged paths | `PY skills/commit-checks/scripts/check.py --staged` | 0 |
| Branch history | `PY skills/commit-checks/scripts/check.py --range origin/main..HEAD` | 0 |

The first two commands cover direct G2 cases. The next three cover downstream controller, wave, delegation and revocation behavior. G5 covers packaging and project checks. Defer historical recovery, unrelated suites and live qualification to their own gates. G5 adds test_roadmap_dispatch_probe_rejects_missing_refusal in test_plugin_parity.py and installed run and missing-host cases in test_plugins.py and test_sync.py. Prove each installation in isolation. Treat release status exit 1 as expected only for an unpublished build ready after merge. Keep packaging concurrency at most two after the Phase 1 timeouts. Full tests run in CI when the numbered close record reaches main.

**Implementability sweep.** Use a distinct manifest for the registry race in phase 2 of 31 so that missing support decisions cannot mask a path wait. A separate close race starts with verified phase prefixes. Host test credentials and real Git effects isolate provider calls. The fixture can hold both siblings while a third child advances. Use actual process and effect barriers with bounded timeouts, independent event logs and Git inspection. A successful launch alone proves neither overlap nor acceptance.

## 9. Out of scope

Plan §7 applies. Hold changed inputs and interrupted attempts. Phase 3 owns replacement processing and phase 4 owns takeover and replay. Preserve all three close questions. No live multi-worker trial, GND engine run, new messaging protocol, automatic merge or publication.

## 10. Size

Phase 1 cost-source is addressed by counting metadata separately within source. Its 4051 additions included 1326 reach lines plus index and receipts. Allow 1300–2400 product lines, 250–600 instructions and docs, and 1300–3500 evidence and component lines. Reuse the proof reader, controller and wave lock. Keep replacement and recovery outside this addition. Inspect actuals after the first dispatch example.

dvt-estimate {"source":[2850,6500],"tests":[950,2100],"fixtures":[60,420],"generated":[2600,5400]}

## 11. Approval instrument

Review [stories](phase-2-corpus/README.md) and [independent expected outcomes](phase-2-answers/README.md) before implementation. Bind both, plan and spec by digest in the owner ruling. Proposed development driver is the released dvtm controller, private pinned Codex CLI 0.177.4 and gpt-6.2-astra in this linked checkout using the same account. Limit to ten attempts including at most two no-edit qualifications, 900 seconds each, refusals charged. Stop when implementation checks are satisfied. Require private capture, arming, measured entry before edits and verified completed usage. Local commits only, failing harness first. No reviewer launch, client setting change or push under this grant.
