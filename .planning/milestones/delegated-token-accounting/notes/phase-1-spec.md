# Phase 1 · Native delegated usage

## 1. Status

Awaiting owner review. No implementation approval or collection consent.

## 2. Provenance

The [plan ruling](../001-plan.md) at 18a19f12 approves [the amended plan](delegated-token-accounting-plan.md) at fa2e1e88, SHA-256 `73a7325a9e62c57d826d5cb31c20f82c8a076afd7bbdd2a6be0926740e544d50`. [agy requested changes](reviews/plan-r1/review.md) on `0cbd97c206c95ee4236643454c22db4b69a88780bdc2e731888dd4dc7a92ef5d`. The owner accepted the repairs. Neither the amended plan nor this spec has a further review opinion. No predecessor phase.

## 3. Obligations

| Source | Requirement | Discharge |
|---|---|---|
| §§1–4 O1, §10 registration | Authorized descendants, durable lifecycle and late attribution | §6 A, D1, T1 and T3 |
| §§2–4 O2, §10 overlap | Count disjoint evidence once with explicit gaps | §6 B, D2, T1–T3 |
| §§1–4 O3, §6 | Independent driver, consent, private evidence and single writer | §6 A, T3–T4 |
| §§0, 5 O6 | Documentation, legacy refusal and paired delivery | §4, T5–T6 |
| §9 phase 1 | “Both installed reports reproduce §4 and the applicable §6 cases, reject cross-scope input and replay old snapshots.” | T1–T6 |
| §9 both phases, plan-r1 F2 and F4 | Old readers, journal comparisons, export and mutation checks | T4–T6 |
| [Earlier accounting sweep](../../development-token-accounting/notes/close-question-sweep.md), [hook close](../../ask-phase-capture-hooks/003-close.md), [controller close](../../unattended-phase-progress/006-close.md) | Unknown Claude output, incomplete census, no claim of real hook firing or controller qualification | §6 B, §9 |
| Plan §§7–8 and owner ruling | No launcher repair, measured entry and completion, manual rulings | §§8–11 |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O6","producer":"phase-1","consumer":"phase-1"}

## 4. Standing rules

- **A script change comes with a test.** T1–T5 exercise the capture and accounting functions below. T6 mutates installed behavior and checks callers.
- **The plugins are rebuilt, and released under a new version.** Run the project release bump, regenerate the component index, then T6. No tag.
- **A wording change says what prompted it.** #174 and the #172 helper-only example motivate explicit coverage language in `skills/coders/SKILL.md`.
- **Shared skills stay general.** Keep host names and local CI instructions here. Document the portable observer in the skill.
- **Both agents read the same file.** Check Codex resolved paths and Claude plugin-root substitution across both packages, preserving sync behavior and invocation controls.
- **Captures on the site are real output.** Use sanitized T1 output, including the missing attempt.
- **The page that describes it is updated too.** Update docs/coders.html, docs/token-accounting.html and docs/milestone.html with setup, withdrawal, recovery, partial totals and the driver boundary.
- **Every feature ships in both plugins.** Verify the inventory and empty transitional maps. Review both installations and pin changes in T6.

## 5. Goal

Within two implementation hours run T1 in both installations. Require exit 0, two of three attempts measured, 110 fresh input, 30 cache reads, 17 output and one missing child. If the budget expires, report the smallest unresolved boundary before extending coverage.

## 6. Design

| Capability | Component searches and evidence | Decision |
|---|---|---|
| Parent and child lifecycle | native child capture, journal activation, git grep SubagentStop | Adapt coders.capture. Existing child handling requires a matching open parent. |
| Deduplication, validation and reporting | usage deduplication report, normalize usage snapshot | Adapt coders.usage. Preserve historical identities and version 1 replay. |
| Installed controls | plugin parity, installed behavior | Adapt plugins.parity and reuse plugins.build and plugins.release. |

### A. Capture in skills/coders/scripts/usage_capture.py · 210–340 added lines

Proposed interface for a trusted local adapter. Keep `hook(location, harness, event, trace_root)` compatible. A configured router sends child events exclusively to `delegate(location, repo, scope, event, *, trace_root)` via `usage_capture.py delegate --repo DIR --journal DELEGATED --scope FILE --trace-root ROOT` with one JSON event on stdin. Ordinary driver events remain on the original source. Disable by removing the route and withdrawing the scope. No automatic settings edits. Require the owner-approved, private scope file on each invocation.

Example scope and registration, with symbolic values for private fields

```json
{"version":1,"project":"project-key","worktree":"checkout-key","milestone":"demo","phase":"phase-1","activation":"a","harness":"codex","parent":"root","root":"ROOT","journal":"DELEGATED","driver_journal":"DRIVER"}
{"event":"start","attempt":"c1","parent":"root","at":"2026-12-16T10:00:00Z"}
```

Derive project and checkout from Git and compare with scope. Require a dedicated owner-only directory outside all worktrees and controller state. Create a fresh delegated journal there, never adopt another format. Reject alternate paths, links, multiple hard links, foreign ownership, unsafe modes, mismatched sources and caller-supplied role or authority. Validate before reads or writes. Lock and atomically replace the private file, using the transaction pattern with a separate format reader. No transcript content, prompts or free-form errors in retained data.

Journal envelope `{"version":2,"kind":"delegated","scopes":[],"attempts":[],"issues":[]}`. Bind each attempt to its original activation, parent and harness by private digest. Accept `start`, `stop`, `interrupt`, `fail` and `close` only from the configured adapter. Start, stop, interrupt and fail share the registration fields with their own event time. A stop adds `"trace":"FILE"` or `"trace":null` for missing usage. A close has the shape below. The trusted root may supply summaries at closure. The expected set includes the independent root when launched. Summary membership names private attempts, never extra launches.

```json
{"event":"close","at":"2026-12-16T10:05:00Z","expected":["root","c1","c2"],"summaries":[{"covers":["root","c1","c2"],"input_tokens":150}]}
```

Optional summary fields are input_tokens, cached_input_tokens, cache_write_input_tokens, output_tokens and reasoning_output_tokens. Use harness-specific semantics. Reject negative or inconsistent counters. An inclusive input alone supports no fresh-input split. Map trusted SubagentStop to stop. Validate the native session, turn when applicable, trace path and writer using the existing measure_trace rules. Resolve each parent chain to the authorized root. Hold out-of-order links pending until proven, quarantine cycles and cross-scope conflicts, never reparent on a phase switch. Trusted stop alone can register a matching child at stop time with incomplete inventory. Preserve pending registrations through restart. Match late evidence under the still-authorized original scope only.

A close supplies the exact expected attempt set from the trusted launcher. Include the separately matched driver in coverage once. Never derive closure from the observed stops. No launch inventory means unknown completeness. Reject invalid input with exit 1 and a safe reason. Valid events including missing evidence exit 0. Keep failed writes visible to the caller and never pretend an unrecorded launch is recoverable.

### B. Reconciliation in skills/coders/scripts/usage_accounting.py · 230–380 added lines

Extend `build_snapshot(args, *, window_fingerprints=False)` for optional `import --delegated-journal FILE`, alone or alongside `--journal`. Use `merge_delegated(state, observations, *, project, start, end)` before final selection. Retain v1 for legacy imports. New snapshots use `schema_version: 2` with the existing fields and a validated coverage array. Extend `read_snapshot(path, expected)`, `report(snapshot)` and `rollup(events, rates)` together. Require digest verification in the acceptance runs. The skill is the normative user reference.

1. Filter to the project and authorized scope. Attribute registration counts and observations to their respective half-open UTC windows. A carried-in completion adds no attempt. Preserve original phase and immutable earlier snapshots.
2. Deduplicate by verified provider observation identity across live and historical evidence. Keep equal-valued distinct calls. Exclude conflicting amounts, unassign conflicting bindings and report reasons. No matching by timing alone.
3. Resolve each bucket by proven membership. Prefer exhaustive disjoint detail. Partial detail inside a trusted total is non-additive. Keep indivisible multi-phase totals at project scope. Suppress disputed contributions when overlap is uncertain. Accept summary membership only from a trusted source explicitly listing covered calls, never from trace prose.
4. Emit phase, role, harness, provider and model rows with provenance. Roles here are `implementation` and `subagent`, with `unknown` for unresolved attribution. Preserve fresh_input, cache_read, cache_write, output and reasoning_output as known sums and unknown-row counts. Zero is known. Claude transcript output stays unknown. Reasoning is within output.
5. Example public coverage fragment

```json
{"phase":"phase-1","attempts":3,"measured":2,"gaps":{"missing":1},"coverage":"partial"}
```

Show pending, missing, interrupted, failed and unsupported separately. Retain measured portions. A gap, unresolved applicable counter or absent verified driver forces partial. Otherwise require verified closed inventory for complete, else unknown. Never derive driver authority from delegated data. Use the independent matched driver evidence read-only. Require an exact project, worktree, activation and parent run match with completed implementation observations for the measured-driver indicator. Never export the binding. A report cannot confer phase approval. Emit allowlisted labels only. Keep private breakdowns local.

### Existing behavior

The baseline ran in a Python 3.11 virtual environment on beast-3 using the selected tracked files at 18a19f12. Its three tests establish only the existing contracts named below.

dvt-premises {"claims": {"existing": {"statement": "The baseline supports matching Claude child attribution, rejects child-only completion and replays the test snapshot identically from both plugin copies.", "input": {"revision": "18a19f12b0a71b83adfb772d91a4d970b57a3e60"}, "command": "python -m pytest -q tests/test_usage_capture.py::CaptureTest::test_child_usage_keeps_parent_phase_and_separate_role tests/test_usage_capture.py::CaptureTest::test_completed_gate_refuses_unmeasured_child_only_and_interrupted_runs tests/test_usage_reporting.py::UsageReportTest::test_identical_replay_from_both_installed_copies", "kind": "measured", "observation": "baseline", "expected": "...                                                                      [100%]\n3 passed in 1.83s\n"}}, "depends": ["existing"]}
dvt-observations {"baseline": {"statement": "The baseline supports matching Claude child attribution, rejects child-only completion and replays the test snapshot identically from both plugin copies.", "input": {"revision": "18a19f12b0a71b83adfb772d91a4d970b57a3e60"}, "command": "python -m pytest -q tests/test_usage_capture.py::CaptureTest::test_child_usage_keeps_parent_phase_and_separate_role tests/test_usage_capture.py::CaptureTest::test_completed_gate_refuses_unmeasured_child_only_and_interrupted_runs tests/test_usage_reporting.py::UsageReportTest::test_identical_replay_from_both_installed_copies", "claim": "existing", "actual": "...                                                                      [100%]\n3 passed in 1.83s\n", "authorized": true, "artifact": {"path": ".planning/milestones/delegated-token-accounting/notes/phase-1/baseline.txt", "sha256": "ea1f5c44be8e8070781bfbaddeac830caecef4ae17c3e19b586e5b2f9328631e"}}}

## 7. Decisions

| ID | Proposed ruling and cost | Alternative and cost | Status |
|---|---|---|---|
| D1 | Use the scoped adapter, dedicated journal and explicit closure in §6 A. Requires an additional private setup. | Stop-only capture cannot establish an inventory or prove completeness. | Open |
| D2 | Apply §6 B per bucket. Withhold ambiguous contributions and expose gaps. | Adding both an uncertain summary and its detail can inflate the subtotal. | Open |
| D3 | Use the fixture corpus, Codex driver, §8 verification and §10 estimate. Proceed directly to focused tests after measured entry. | An independent spec review needs a separate reviewer selection and launch before implementation. | Open |

## 8. Tests and verification selection

Use the exact named commands in the approved plan's `dvt-mvp` and `dvt-close.requirements` declarations. Run locally via SSH on beast-3. Every positive test selection must exit 0 in both deliveries with all intended cases collected. First observe the new test fail on the missing behavior. A collection error supplies no proof.

| Case | File and assertion | Selection |
|---|---|---|
| T1 O2 | tests/test_usage_capture.py::test_delegated_phase_subtotal, family case. Run actual arm, submit, delegate, stop, import and digest-bound report --rollups. Check both roles and full arithmetic. | Run exact O2 first |
| T2 O2 | tests/test_usage_accounting.py and tests/test_usage_reporting.py. Nested, full, partial, conflict, unknown and Claude cases. Reverse order, replay twice, compare 150 with 40 non-additive, vary missing versus zero. Add conflicting phase, ambiguous scope, cross-phase summary and invalid digest. Invalid snapshot exits 1. | Run journey |
| T3 O1 | tests/test_usage_capture.py. Midnight in adjacent and combined windows, concurrent writers, late parent, unbound stop, unresolved registration, crash, interruption, failure, unsupported writer, closure mismatch and revoked consent. Expect explicit gaps or refusals per §6. | Run journey |
| T4 O3 | tests/test_usage_capture.py, tests/test_usage_controller.py and tests/test_governed_completion.py. Helper and private cases, absent driver, verified driver with missing child, forged labels, controller isolation, one writer. Compare driver and controller bytes. Inject prompt, identifier and path sentinels into model labels, errors and traces. Check public outputs and temporary cleanup on success and failure. Invalid bindings and driver-only completion without observations refuse. | Run journey and isolation including existing reviewer regressions |
| T5 O6 | tests/test_usage_reporting.py::test_delegated_legacy_readers. Use the plan §9 pinned Git baseline and both copies. Old format controls exit 0. New journal and snapshot inputs must produce format-specific nonzero exits in old check, import and report. | Run legacy |
| T6 O6 | tests/test_plugin_parity.py. Mutate one installed effect and require detection. Add paired success and refusal to usage_capture and usage_accounting probes in devtools/plugin_parity.py and tests/fixtures/plugin-parity/cells.json. Review catalog, runner and pins in ci_local.sh and release_plugins.py. | Run build, paired, index and exports plus focused tests below |

Run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k parity -q`. Run release status, staged and range checks and changed index per project rules. Retain the [reach start](phase-1/reach-start.json) and run the installed reach_gate.py phase with target origin/main and the same state file before completion. Review new obligations against the original base. No inherited test verdicts. Full suite and unrelated historical suites stay on the plan's close cadence. Check GitHub jobs on any authorized PR.

Phase admission and reach start exited 0. Readiness initially exited 2 because the linked checkout has a Git file. After selecting the existing source hook for this worktree, [readiness](phase-1/readiness.json) exited 0. Before implementation require explicit setup consent where needed, fresh driver entry and matching measured completion before recording or advancing. Preserve gaps. Independent diff review and refactoring review follow verification.

## 9. Out of scope

Phase 2 owns external launches and reviewer changes. No live client qualification, private history scan, controller edits, implicit setup, Desktop repair or spend estimates. Unsupported native variants remain gaps.

## 10. Size

Capture and accounting estimates appear in §6. Allow 60–130 lines for parity probes and caller pins and 50–100 for skill and site guidance. Tests include both isolated installations. Generated files cover plugin copies and the refreshed component index.

dvt-estimate {"source":[550,950],"tests":[380,700],"fixtures":[30,120],"generated":[900,2200]}

## 11. Approval instrument

Proposed fixture-first gate. Read the [case guide](phase-1/README.md) and [ten stories](phase-1/cases.json) before the separate [answer key](phase-1/answers.md). Decide D1–D3 and the estimate with this spec. No spec review has run. Phase 2 awaits the verified O2 record.
