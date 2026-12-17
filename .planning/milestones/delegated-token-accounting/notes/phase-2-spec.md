# Phase 2 · External helpers and reviewer usage

## 1. Status

Awaiting owner review. No implementation, collection or reviewer launch authorized by this draft.

## 2. Provenance

[Plan §§0–10](delegated-token-accounting-plan.md) at fa2e1e88, approved in [001](../001-plan.md) at 18a19f12. The plan review addressed a prior draft, digest `0cbd97c206c95ee4236643454c22db4b69a88780bdc2e731888dd4dc7a92ef5d`. The owner accepted the amended plan, digest `73a7325a9e62c57d826d5cb31c20f82c8a076afd7bbdd2a6be0926740e544d50`.

[Phase 1 O2](../002-phase-1.md) at d3b539d9, SHA-256 `cee32dd136787917aef83889f14242d9a730009f0530cd47ba953c5ac8277c52`, establishes the native family. [agy](reviews/phase-1-r1/review.md) requested changes on the b4e3233a implementation, brief SHA-256 `c18ab612b0a19e86961bc82728061ae76656f39df84ac3097641ae902bb55d7e`. Input was truncated. The six repairs at 5d1646c7 and this spec carry no independent review opinion. Phase 2 fixtures were committed first at 0045c8f9. Released dvtm 0.2.45 governs this phase.

## 3. Obligations

| Source | What must hold | Discharge |
|---|---|---|
| [#174](https://github.com/vasiloglou/dev-tools/issues/174), plan §§1, 4, 10 O4 | Register separate Codex calls before dispatch, retain ephemeral usage, distinguish retries, redelivery and recovery | §6 A–B, D1, T1–T3 |
| Plan §§1, 4 O5, [agy close](../../agy-review/003-close.md), plan review F1 | Both watchers, one writer, measured Codex and Claude, unsupported agy, unchanged review result | §6 C, D2, T4 |
| Plan §§0, 5, 9 O7, plan review F2/F4 | Old readers, both installations, guidance, pinned success and refusal probes | §4, §6 D, T6–T7 |
| §9 phase 2, §6, phase 1 O1–O3 and [findings](reviews/phase-1-r1/FINDINGS.md) | “Each installation reproduces §4 and all §6 controls, including restart, mixed providers, refused consent and sentinel checks.” Preserve O2 overlap and phase attribution | §6 B–D, D3, T1–T6 |
| [#172](https://github.com/vasiloglou/dev-tools/issues/172), [driver boundary](../../enforce-phase-token-tracking/003-phase-1-review-repair.md), [setup](../../ask-phase-capture-hooks/003-close.md), [controller](../../unattended-phase-progress/006-close.md) | Two helpers may be measured without a verified driver. Require separate consent and preserve private driver and controller bytes | §6 A, T2, T4–T5 |
| [Earlier sweep](../../development-token-accounting/notes/close-question-sweep.md), phase 1 open questions, plan §§7–8 | Unknown Claude fields, missing inventory, measured entry, no live qualification. Supply close evidence without claiming close | §8–11 |

dvt-obligation {"id":"O4","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O5","producer":"phase-2","consumer":"phase-2"}
dvt-obligation {"id":"O7","producer":"phase-2","consumer":"phase-2"}

## 4. Standing rules

- **A script change comes with a test.** Establish T1 and T4 failures before implementation. T2–T7 cover failure paths, downstream readers and mutations.
- **The plugins are rebuilt, and released under a new version.** Run `uv run --no-project --python 3.11 python devtools/release_plugins.py bump`, regenerate the index and run T7. No tag.
- **A wording change says what prompted it.** #172 showed helper evidence without driver evidence. The phase 1 agy verdict supplied no usage proof. Explain these distinctions in the coders skill and review reference.
- **Shared skills stay general.** Describe the portable opt-in interface, with no project hosts, credentials or local gate policy.
- **Both agents read the same file.** Verify resolved Codex paths, Claude plugin-root substitution, synced paths, invocation permissions and both workflow names. Preserve the source symlink.
- **Captures on the site are real output.** Use sanitized results from T1 and T4. Do not publish hand-computed examples as captures.
- **The page that describes it is updated too.** Update `docs/coders.html`, `docs/token-accounting.html` and `docs/phase.html` for consent, disablement, replay, failure and review behavior.
- **Every feature ships in both plugins.** T7 tests meaning and refusal in both deliveries. Review inventory, generated targets and both caller pins. Keep both transition maps empty.

## 5. Goal

In both installed plugins, T1 exits 0 on the seven-attempt story with four measured attempts, 158 fresh input, 42 cache reads, 28 output and explicit missing, unsupported and interrupted gaps. Reimport and digest replay preserve those values. Neither helper nor reviewer evidence can complete an implementation turn.

## 6. Design

| Capability | Component searches | Decision |
|---|---|---|
| Private registration, recovery and review capture | capture reviewer usage / record interrupted turn | Adapt coders.capture transactions and capture_review. Keep coders.controller independent. |
| Separate ephemeral process | codex exec / launch helper plus git grep for codex.*exec in skills/coders/scripts | No independent helper launcher there. Adapt the existing stream reader and subprocess handling in coders.capture. No new module. |
| Reporting and overlap | milestone phase rollup / token observations | Adapt coders.usage reconciliation, validation and rollups. Preserve v1 and v2. |
| Background dispatch and verdicts | review round / review verdict | Reuse review.rounds launch checks, packet and answer handling. Change the canonical watcher once. |
| Delivery | plugin parity gate / verify paired behavior | Adapt plugins.parity installed probes. Reuse plugins.build and plugins.release. |

### A. Explicit scope and lifecycle · skills/coders/scripts/usage_capture.py

Proposed interfaces. The updated `skills/coders/SKILL.md` is the normative reference for the following order. The review reference points there. All symbolic keys below stand for private values. No user setup changes during this phase.

```json
{"version":1,"project":"PROJECT","worktree":"CHECKOUT","milestone":"demo","phase":"phase-2","activation":"2026-12-16T00:00:00+00:00","parent":null,"driver_journal":null,"native_journal":null,"journal":"/PRIVATE_DIR/launches.json","sources":["codex-exec","review-codex","review-claude","review-agy"]}
```

1. Require an owner-provisioned launch scope and a separate private v3 launch journal. V2 native journals remain usable as-is. Bind canonical paths, Git project and checkout, phase and activation. Reuse private directory, file, lock, alias and controller exclusions. Source list is a nonempty unique subset. An absent parent means explicit phase authorization. A supplied parent must match an independent implementation run or an authorized native attempt in the named read-only journals. An armed driver alone never grants consent. Reject arbitrary roles, extra fields, path substitution or expanded sources. Disable by removing routing and revoking the private scope. Require fresh consent for changed inputs.
2. Use `register_launch(repo, scope, source, *, attempt, at)` and `finish_launch(repo, scope, attempt, *, at, outcome, observations, issues)`. Recheck consent under the private lock. Derive the source from the selected adapter. Bind a stable scoped attempt digest and immutable parent before dispatch. A fresh retry gets a new key. Concurrent claims for one key permit one dispatch. Never hold the writer lock while the child runs.
3. Persist using the existing atomic transaction discipline. The journal envelope and a pending attempt have these shapes. Store only digests of private bindings and call keys. Each scope stores the approved binding digest, project, checkout, milestone, phase, activation, source set, optional parent and input journal digests of canonical paths, and nullable closure. A scope digest binds the canonical serialized scope. Never store arguments, answers, raw events or free-form diagnostics.

```json
{"version":3,"kind":"launches","scopes":[],"attempts":[],"issues":[]}
{"scope":"SCOPE_DIGEST","id":"ATTEMPT_DIGEST","source":"codex-exec","started":"2026-12-16T23:59:59+00:00","ended":null,"status":"pending","observations":[],"issues":{}}
```

4. Terminal outcomes are `completed`, `failed` or `interrupted`. Measurement is independent. Derive measured from retained rows. Count missing for a successful supported call with no usable evidence, unsupported for agy or an unknown stream format. Preserve measured prefixes on failure and interruption. Gap reasons include `missing`, `pending`, `failed`, `interrupted`, `unsupported`, `truncated`, `uncertain_overlap` and existing identity, binding and counter gaps. An identical completion is idempotent. Contradictory completion refuses with exit 1 and preserves original bytes.
5. Use `usage_capture.py launch-close --repo DIR --launch-scope FILE --inventory FILE` with private `{"version":1,"expected":["a","b"],"at":"2026-12-17T00:01:00+00:00"}`. Resolve keys in the scope. Require exact unique registered membership, no inferred closure or subsequent registrations. A pending member can finish after closure. Allow identical replay. Reject conflicts. Each enabled inventory must close independently.

### B. External launcher and recovery · same module

```text
usage_capture.py launch --repo DIR --launch-scope FILE --attempt KEY -- codex exec --ephemeral --json ...
usage_capture.py launch-recover --repo DIR --launch-scope FILE --attempt KEY
```

- `launch_codex(argv, repo, scope, *, attempt, stdout, stderr)` accepts only the declared Codex exec JSON mode. Execute the argument vector once without a shell. Preserve stdin, stdout bytes, stderr and process status, including termination by signal where supported. No injected prompt or saved session. Invalid scope, unsupported command or pre-dispatch persistence failure exits 1 without launching. Emit a fixed redacted diagnostic separately on stderr. After dispatch, a collection failure cannot replace the child's result or trigger another launch.
- `read_launch_events(stream, *, source, attempt, declared_model)` consumes complete records incrementally. Tee helper stdout without decoding and re-encoding the caller's bytes. Normalize completed usage before disposing of private buffers. Persist progress by attempt and event identity. Use the trusted observer's UTC receipt time when the source lacks a trusted timestamp. Keep original times on replay. Reject invalid counters and contradictory stream identities. No counter from an incomplete line.
- Use a private per-attempt receipt beside the journal, atomically updated before final journal settlement. Format `{"version":1,"scope":"SCOPE_DIGEST","id":"ATTEMPT_DIGEST","ended":"2026-12-17T00:00:01+00:00","outcome":"completed","observations":[],"issues":{}}`. Bind to the pending registration and source. Only the trusted adapter writes receipts. Recovery derives the path from the binding, accepts no caller counters, checks permissions and current consent, and applies a matched terminal receipt once. Remove settled temporary files. Replay after cleanup recognizes a settled attempt without dispatch. Missing terminal proof leaves pending and recovery exits 1. A collector restart can replay durable evidence. It cannot reconstruct a lost stream or infer termination from silence. Never promise an unpersisted counter.
- Confirmed per-turn increments use provider call identity where available. Otherwise a single trusted delivery uses attempt plus stream identity and stable completed-turn ordinal. These local keys deduplicate a replay of that delivery only. An explicitly identified cumulative total with proven membership follows §6 D. An unlabeled or ambiguous total cannot be treated as a fresh increment. Test versioned synthetic adapters. Do not assume all writers emit the same fields.

Normalize rows using the existing observation fields. A Codex helper row in the private journal has this shape. The run digest is the registered attempt. The source version identifies the reader contract. Use `review_launch` for reviews and `claude-stream-result-v1` for Claude. Keep the legacy version validators closed to the new helper role and basis.

```json
{"id":"CALL_DIGEST","session":"SESSION_DIGEST","run":"ATTEMPT_DIGEST","harness":"codex","source_version":"codex-exec-json-v1","timestamp":"2026-12-17T00:00:01+00:00","provider":"openai","model":null,"model_basis":"unknown","milestone":"demo","phase":"phase-2","role":"helper","scope":"phase","scope_basis":"helper_launch","usage_basis":"partial","tokens":{"fresh_input":40,"cache_read":10,"cache_write":null,"output":8,"reasoning_output":null}}
```

For the existing Codex adapter require `thread.started` and a matching sequence of `turn.completed` usage records. Count a single complete turn once. In a multi-turn stream require distinct proven turn boundaries for increments. A summary covering multiple turns needs explicit membership from a trusted adapter, never from prompt text. Without such proof, retain only confirmed increments and flag the remainder. Claude uses the terminal result’s structured `modelUsage`. Capture status cannot determine the verdict.

### C. Reviewer dispatch · skills/milestone/process-phase/scripts/review_tool.py

```text
review_tool.py run ROUND --reviewer codex --launch-scope FILE --attempt KEY [--usage-journal DRIVER] [--wait]
```

Apply also to `claude` and `agy`. The source under `skills/phase/process-phase/scripts/` links to this watcher. Update `skills/milestone/process-phase/references/review-tool.md` and verify both delivered references. Check synced installations too.

- Extend `_launch_digest(root, out, run, journal, settings, *, launch=None)`, `watch(root, out, journal=None, *, pending=None, launch=None)` and `reviewer_command(argv, root, journal, run, sink, log, *, launch=None)`. In `cmd_run(args, settings)` require paired flags. Pass the private launch description to the background watcher through its existing parent-controlled channel with bounded framing. Bind scope bytes, attempt and selected source to the pending digest. Preserve the legacy protocol when disabled. The checksum does not grant authority. Keep direct watcher refusal, brief validation, model checks and dry-run semantics. No private paths or attempt keys in tracked artifacts.
- After watcher checks and before dispatch, claim one attempt. The opt-in route takes precedence over legacy capture even when both flags are present. Never call the legacy writer or fall back to unmeasured dispatch on explicit setup refusal. Preserve the existing disabled route including legacy setup fallback. Refuse unavailable delegated support before dispatch. Preserve the watcher failure state and safe reason.
- Extend `capture_review(argv, cwd, journal, harness, declared_model, sink, log, timeout, *, launch=None)` in usage_capture.py. Route Codex and Claude through the scoped launch using the same stream and receipt rules. Keep Codex answer-file handling and Claude result text extraction independent of usage validation. Preserve timeouts, exit codes, review bytes, digest and verdict. Record Claude modelUsage independently per model. Missing fields stay unknown.
- Wrap the existing agy packet dispatch with registration and settlement only. Never parse review prose as usage. Unsupported accounting must not mask a valid verdict or repair an invalid answer. Other packet routes remain unchanged without opt-in and refuse unsupported opt-in. Keep controlled status in the existing `usage_capture` field only, with `observed`, `measurement_unavailable`, `unsupported`, `setup_unavailable` or `write_unavailable`. Process success and usage coverage are independent.

### D. Import and replay · skills/coders/scripts/usage_accounting.py

```text
usage_accounting.py import --repo DIR --start DATE --end NEXT_DATE --launch-journal LAUNCHES [--delegated-journal NATIVE] [--journal DRIVER] --snapshot FILE
usage_accounting.py report --snapshot FILE --sha256 DIGEST --rollups
```

1. Extend `build_snapshot(args, *, window_fingerprints=False)` with `merge_launches(state, observations, *, project, start, end, native_state=None, driver_state=None, issues=None)`. Validate format, scope and each supplied journal path against the registered binding. Reject aliases and unrelated input before writing. Missing optional evidence yields a gap. Match scope before joining. Count a shared driver exactly once, even when named by both journals. Only an independently completed measured implementation run supplies driver evidence.
2. Combine candidates before final selection. Preserve provenance and add roles `helper` and `review` beside `implementation`, `subagent` and `unknown`. Assign provider and model from bounded, supported fields. Keep declared model provenance distinct from observed. Apply phase 1 model privacy controls. A provider call ID needs matching harness, scope and proven membership. Never join by clock, working directory, equal tokens or model. Keep equal distinct calls. Exclude conflicting counters, unassign conflicting bindings and flag both. For ambiguous overlap between a summary and history, exclude disputed contributions in that bucket. Preserve independently proven detail.
3. Reuse `reconcile_summaries(proposals)` and `delegated_totals(events, summaries, *, level="project", milestone=None, phase=None)`. Resolve by bucket. Exhaustive disjoint detail supersedes a matching total. Partial detail within a trusted total is non-additive. A cross-phase aggregate stays at project scope. Collapse a repeated dispute once. Codex fresh equals inclusive minus reads when both are known. Keep reasoning within output. Separate Claude fresh, reads and writes. Omit a combined inclusive value for mixed providers at every grouping level. Preserve explicit zeros and unknown-row counts.
4. Use half-open UTC windows. Count registrations by start and counters by observation. Carry late observations into their original phase, show resolved-later registrations on fresh import and never rewrite a prior snapshot. Count attempts with any retained counter as measured once per applicable window, including failed attempts. Keep lifecycle gaps visible. Missing driver, unresolved counters or known gaps force partial. Otherwise open inventory means unknown and verified closed coverage means complete.
5. Extend `validate_snapshot(snapshot, raw=None)`, `report(snapshot)` and `rollup(events, rates, *, native=None)`. Launch imports use schema 3 with the v2 fields and a validated `launches` array of per-source coverage, including sources with no rows. Preserve v1 and v2 read and write behavior without launch input. A public fragment for the combined case follows. Coverage reasons can overlap and must not be summed as attempts.

```json
{"schema_version":3,"coverage":{"phases":[{"phase":"phase-2","attempts":7,"measured":4,"coverage":"partial","gaps":{"missing":1,"unsupported":1,"interrupted":1,"unknown_counters":2}}]}}
```

Source coverage example for the retained array

```json
{"milestone":"demo","phase":"phase-2","source":"review-agy","attempts":1,"measured":0,"carried_in":0,"resolved_later":0,"inventory_closed":true,"gaps":{"unsupported":1}}
```

Verify digest, version, label and counter shapes. Never export launch keys, raw trace locations, prompts or errors. Replaying a snapshot uses no live journal. Expose a private per-attempt breakdown by local registration ordinal in the private launch snapshot, including source, status, measured counters and gaps. Use a private-only array named `launch_attempts` with entries such as `{"ordinal":1,"source":"review-agy","status":"completed","tokens":null,"gaps":{"unsupported":1}}`. Require the array on launch imports and omit it from public reports. No public ordinal is needed.

### Existing behavior and implementability

The [baseline](phase-2/baseline.txt) ran on beast-3 with Python 3.11 and synthetic clients. It establishes only the named controls. Stream, receipt and recovery semantics above are proposed contracts. They do not depend on live provider support for call IDs, totals or replay. Missing identity limits the join. The observer must survive long enough to persist evidence. The one process result cannot simultaneously encode a child exit and a collector failure, so D2 separates them. The unchanged phase 1 reader can continue consuming its original journal.

dvt-premises {"claims": {"existing": {"statement": "The installed family reproduces O2. Synthetic Codex and Claude review capture preserves the answer and digest. Child-only completion refuses and the synthetic agy packet controls execute.", "input": {"revision": "d3b539d9596c2886cea3d67af4cc00cf01871996"}, "command": "python -m pytest -q tests/test_usage_capture.py::test_delegated_phase_subtotal tests/test_usage_capture.py::CaptureTest::test_synthetic_review_launch_preserves_text_and_captures_usage tests/test_usage_capture.py::CaptureTest::test_completed_gate_refuses_unmeasured_child_only_and_interrupted_runs tests/test_review_tool.py::test_agy_packet", "kind": "measured", "observation": "baseline", "expected": "...........                                                              [100%]\n11 passed in 15.76s\n"}}, "depends": ["existing"]}
dvt-observations {"baseline": {"statement": "The installed family reproduces O2. Synthetic Codex and Claude review capture preserves the answer and digest. Child-only completion refuses and the synthetic agy packet controls execute.", "input": {"revision": "d3b539d9596c2886cea3d67af4cc00cf01871996"}, "command": "python -m pytest -q tests/test_usage_capture.py::test_delegated_phase_subtotal tests/test_usage_capture.py::CaptureTest::test_synthetic_review_launch_preserves_text_and_captures_usage tests/test_usage_capture.py::CaptureTest::test_completed_gate_refuses_unmeasured_child_only_and_interrupted_runs tests/test_review_tool.py::test_agy_packet", "claim": "existing", "actual": "...........                                                              [100%]\n11 passed in 15.76s\n", "authorized": true, "artifact": {"path": ".planning/milestones/delegated-token-accounting/notes/phase-2/baseline.txt", "sha256": "06161479dccbb8f10006a6178c6262d8eb1ae90ab628f8ca649d1dfdbd010d7e"}}}

## 7. Decisions

| ID | Open ruling | Proposed choice and cost | Alternative and cost |
|---|---|---|---|
| D1 | How should the launcher declare work? | Separate v3 journal, explicit private scope, stable attempt key and receipt. Adds a third optional import input and recovery state. Invalid registration exits 1 before launch. | Upgrade the native journal in place. Fewer paths but old native writers could stop working or silently lose evidence. |
| D2 | Which result wins when observation fails? | Explicit delegated setup must succeed before dispatch. After dispatch keep the process result and a separate redacted diagnostic. A successful child can exit 0 while coverage remains partial. | Return a collection error instead. This changes reviewer behavior and risks replaying completed work. |
| D3 | How much evidence permits a join? | Proven identity or explicit membership only. Uncertain overlap can lower the observed subtotal. Report the gap. | Accept session proximity or equal counters. This can double count redelivery or collapse real retries and would require amending §2. |
| D4 | Approval and verification | Use the eight fixture stories, §8 gates and §10 ranges. No separate spec review proposed. Preserve a later independent diff review. | Request an independent spec review before ruling, adding a separate launch and potentially a revised fixture set. |

## 8. Tests and verification selection

Use both installed copies with disposable projects, fake executables and explicit private locations. Write failing tests first. Test outputs below refer to product commands. Each selected pytest command must exit 0 with the required cases executed. No live dispatch.

| Test and obligation | File and falsifiable cases | Required result |
|---|---|---|
| T1 O2/O4/O5/O7 | tests/test_usage_capture.py::test_delegated_launch_family. Combined story, restart, both delivery orders, repeat import and digest replay | Before implementation fail for absent interface. After implementation exit 0 and match every answer-key bucket, role, gap and attempt count. Driver independently verifies. |
| T2 O3/O4 | tests/test_usage_capture.py. Helpers only, concurrent duplicate claim, equal retry, phased midnight restart, timeout, nonzero with counters, clean end without counters, missing or contradictory terminal evidence | Helpers retain both distinct calls. Driver check exits 1. Exactly one dispatch per claim. Recovery exits 0 only with matched proof or settled replay. Failed and interrupted calls keep observations. Pending, interrupted and missing remain distinct. Test closure with missing and extra members and late completion. |
| T3 O2/O4 | tests/test_usage_accounting.py and tests/test_usage_reporting.py. Stream, mixed and collision stories, conflicting summaries, 150 covering 40, exhaustive 100 + 50, cross-phase, ambiguous interval, zero, impossible cache or reasoning, repeated dispute | Match key in both orders and adjacent and combined windows. Summary never adds a call. Invalid snapshot or digest exits 1. Truncation retains the first confirmed increment and a gap. Verify private ordinals distinguish same-model siblings and do not appear in public output. Verify unknown versus closed inventory on otherwise complete data. |
| T4 O3/O5 | tests/test_review_tool.py and tests/test_usage_capture.py. Review story through both workflow paths in each package. Foreground and background, legacy only, neither, delegated only and both flags. Repeat each route without driver and with an unmeasured driver. Change pending inputs, invoke watcher directly, try dry-run, timeout, malformed verdict and setup failure | Compare answer bytes, SHA-256, status, exit and verdict with controls. Valid success exits 0, controlled failures exit 1. No launch on invalid binding or dry-run. No usage write on dry-run. Exactly one delegated writer on dispatch. agy remains unsupported with either verdict. Preserve disabled behavior including old Python fallback. |
| T5 O1/O3/O4/O5 | tests/test_usage_capture.py, tests/test_usage_controller.py, tests/test_governed_completion.py. Consent story, new root, revoked scope, foreign checkout, forged role and origin, symlink and hard link, unsafe mode, write failures before and after registration, stage-specific sentinels, late native stop and helper on same scope | Unauthorized setup exits 1 with no dispatch. Driver-only setup collects nothing extra. Only authorized journal and receipt change. Compare controller and driver bytes and completion checks. Verify private modes, cleanup, safe diagnostics, no retry, no leaked model, path or prompt in reports or retained evidence. |
| T6 O7 | tests/test_usage_reporting.py::test_delegated_legacy_readers. Extract both coders directories from 0d47df77f2c081abcfd836b21d616578b6a3cbde and d3b539d9596c2886cea3d67af4cc00cf01871996. Exercise legacy and native controls and feed launch journal to old check and import via their journal parameters and v3 snapshot to old report | Supported controls exit 0. New formats exit nonzero for format reasons with no mutation. Missing baseline fails the test. Current readers replay both earlier versions. |
| T7 O7 | tests/test_plugin_parity.py, tests/fixtures/plugin-parity/cells.json, devtools/plugin_parity.py. Extend Probes.usage_capture, Probes.usage_accounting and Probes.review_tool. Mutate installed success, refusal and duplicate legacy write independently. Inspect devtools/plugin_inventory.json, runner catalog digest and both digest pins in devtools/ci_local.sh and devtools/release_plugins.py | Unmodified paired gate exits 0. Each mutation makes its installed probe exit 1 naming the affected path. Check both client invocation surfaces, synced link and both workflow references. |

### Selection ledger

Run on beast-3 in the project environment with Python 3.11 and pinned GND. The exact commands below are selected now for implementation. For each run, changes to the listed boundary, selected tests, fixtures, toolchain or generated inputs invalidate the corresponding result. No inherited verdicts.

| Obligation | Disposition and command | Boundary and reason |
|---|---|---|
| T1 combined result | run 0 · `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py::test_delegated_launch_family -q` | First integrated proof after the red case. Both packages and all three journals. |
| T1–T6 journey | run 0 · `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py -q` | Direct readers, adapters, role and provider totals, privacy and old schema controls. |
| T4–T5 isolation | run 0 · `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_governed_completion.py tests/test_review_tool.py -q` | Downstream watcher, controller and completion authority. An opt-in live skip supplies no evidence. |
| T6 legacy | run 0 · `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_reporting.py::test_delegated_legacy_readers -q` | Pinned Git history and both installed readers. |
| T7 delivery | run 0 · `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` and `uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"` | Version, inventory, source and rendered exports. |
| T7 paired | run 0 · `bash devtools/ci_local.sh parity` and `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k parity -q` | Installed effects, mutations, workflow and release pins. |
| T7 index | run 0 · `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` and `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base d3b539d9 --strict` | Refresh index with write after code changes. Repeat changed against origin/main for branch impact. |
| T7 project checks | run 0 · `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged` and `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD` | Staged and committed search evidence. Recheck after new commits. |
| T7 reach | run 0 · `dvt-python RELEASE/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/delegated-token-accounting/notes/phase-2/reach-start.json` | Use the released launcher and saved start ref. Investigate removals and growth on original and local comparisons, refresh evidence after repairs. |
| T7 release | run 1 when due · `uv run --no-project --python 3.11 python devtools/release_plugins.py status` | Verify current tags and rendered version. Exit 2 is an error. No publication. |
| Broader historical suites | cadence · `uv run --no-project --python 3.11 --with pytest python -m pytest tests -q` | Full suite once at milestone close on beast-3. Hosted matrix on merge of the numbered close record. Check required jobs on an authorized PR. Reconsider selection if shared workflow or gate ownership changes. |

Admission, [hook readiness](phase-2/readiness.json) and [reach start](phase-2/reach-start.json) exited 0. Recheck measured entry after the owner gate. Only a separately authorized phase 2 driver can implement. Verify each completed turn, review the committed diff independently, reproduce findings before repair, conduct refactoring review and record results, actuals and remaining gaps. At close supply sanitized replay evidence and the three plan questions. No phase 1 reviewer or launcher authorization carries forward.

## 9. Out of scope

No provider calls for fixtures, billing, implicit scans, Desktop repair, driver or controller authority changes, new review providers, automatic settings, universal stream support or recovery of unregistered work. No claims about live hook firing. Milestone close, close review and publication are separate.

## 10. Size

Added lines before implementation. Allow 340–560 for capture and recovery, 230–400 for reconciliation and schemas, 100–190 for watcher wiring, 110–200 for probes and pins, 60–120 for guidance and 450–1100 for index and reach evidence. The phase 1 reader counted generated index and evidence under source. Include those costs here. Reuse the installed harness and parameterize routes. Generated includes both rendered plugins.

dvt-estimate {"source":[1290,2570],"tests":[650,1150],"fixtures":[45,160],"generated":[1400,3200]}

## 11. Approval instrument

Read [the stories](phase-2/README.md) and [inputs](phase-2/cases.json) before [the answer key](phase-2/answers.md). Rule on D1–D4, the verification scope and estimates. No phase 2 spec review has run. A ruling on this design alone does not consent to usage collection or external launches.
