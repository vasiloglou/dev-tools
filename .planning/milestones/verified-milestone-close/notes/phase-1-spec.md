# Phase 1 — Report a verified milestone close on resume

## 1. Status

Awaiting owner review. Spec and fixture proposal only. Implementation has no approval.

## 2. Provenance

[Plan](verified-milestone-close-plan.md) §§0–10 at 2eefac20, SHA-256 `6cc118902d975ffb80ec8a36450382b5c8f47266ff7597c7b0a63fb01816413f`. The [owner ruling](../001-plan.md) at d0d8f97a on December 16, 2026 supersedes the native validation condition in §8 for the plan gate alone (o). Preserve the original three rounds. The record identifies each reviewed digest. Round 1 informed the bounds and output contract (r1). Advisory round 2 informed the close diff and native evidence rules (r2). [Advisory round 3](reviews/plan-r3/advisory-review.md) approved the exact plan bytes. No reviewer has judged this spec or corpus. No earlier phase exists in this milestone.

The initial admission used the unpadded phase-1 target (request `de912ce8a6450b919e539a82bd791c1ac75a5c588674ba9a122cda30a85e9d31`, exit 0). During draft validation I corrected the target to `verified-milestone-close/phase-01` as normalized by milestone_state.py. Admission exited 0 under project grace, request `7de3788249e1f8c0a7fdfd1ae08fde3b29da1abb8e11dae370a4238230c1cf25`. Use that ID for resumption. The first hook inspection exited 2 because the linked checkout has a .git file. After binding the worktree to the shipped hooks, [readiness](../evidence/phase-1/readiness.json) and [reachability begin](phase-1/reach-start.json) exited 0 against origin/main at 0ca95c18. The merge base is e218f4fb. Keep the original reachability ref. No product tests have run for this phase.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| #176 reproduction, plan §§1–4, O1 | Prove resume on each revision and both planning roots in both clients | §5, §6 output, T1 |
| #176 evidence, §§2, 4, 6, O2 | Distinguish historical closure from incomplete, changed, reopened and superseded evidence | §6 rules 1–5, T2–T4 |
| #176 authority, §§0, 4, 6, O3 | Preserve revision binding, privacy, read-only behavior and resource ceilings | §6 rules 1, 6 and T4–T5 |
| §§3–5, O4 and CONTRIBUTING plugin rules | Shared implementation, isolated delivery, upgrades, compatibility, pin review and documentation | §6 surfaces, T6–T7 |
| §§7–10 and record 001 | Bound execution, provenance, close question and review scope | §7 decisions, §8 evidence, §9 exclusions |
| [Earlier routing sweep](../../automatic-workflow-routing/notes/close-sweep.md) | Live Claude guard and installed rehearsal coverage remain with the maintainer. The trailing-heading follow-up remains separate. | T5–T6 establish offline behavior only. Repeat this boundary in the record. |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}

dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}

## 4. Standing rules

| Rule | Binding |
|---|---|
| Observation only | Only the submit handler consumes completion. Compare actual guard responses in T5. |
| Evidence before inference | T2–T4 require a valid introduction and continuous evidence. Uncertainty withholds the object. |
| One portable reader | Keep the installed prompt.py self-contained. Exercise plugin and sync in T6. |
| A script change comes with a test | T1–T5 cover the reader and T6 mutates the installed behavior and checks the parity runner. T7 covers pin callers. |
| The plugins are rebuilt, and released under a new version | T7 prepares a local bump and rebuild. Tagging remains separate. |
| A wording change says what prompted it | Cite #176’s indistinguishable unknown results in the change rationale. |
| Shared skills stay general | Derive the planning root and workflow from the existing receipt. No dev-tools-specific milestone names or owner policy in the reader. |
| Both agents read the same file | T1 and T6 compare both actual commands and deployed bytes. |
| Captures on the site are real output | Use narration unless a retained run supplies exact output. Check any capture in T7. |
| The page that describes it is updated too | T7 covers adoption guidance and the milestone page. |
| Every feature ships in both plugins | Test success and refusal for each isolated provider and each client. Preserve both transitional maps and review the inventory. |

## 5. Goal

T1 must exit 0 with all five observations per client and root. In particular, after maintenance the owner can find the original close and residuals, while phase and gate remain unknown. Record the first failure against unchanged product bytes, the observed JSON, full revision, command, exit and elapsed time. Report at the first focused run or 90 minutes of implementation, whichever comes first. If the example fails, keep work on the smallest reproducer until demonstrated. Do not expand the fixture first.

## 6. Design

Searches used the repository’s plugin copy of components_index.py with search --record at d0d8f97a. Receipt IDs below correspond to files in .devtools/components/receipts/.

| Capability and queries | Receipts in order | Decision |
|---|---|---|
| read prompt hook context / observe milestone record | `35c3bd2916b64bbe92867bea379c4cec`, `13a6fef1e6cd41e6ba69202dab34fcad` | Adapt routing.prompt context and bounded readers. Preserve milestone_facts as the independent phase reader. |
| close_record / question_sweep | `0e972e71bd4f45e9b8eeca224b5e9529`, `077bdcb42fb740ac9f50a4821e40eee8` | Reuse phase.state contracts and native fixtures as the test oracle. Adapt the necessary checks locally because the deployed companion cannot import or run project modules. |
| configure workflow routing / reconcile prompt hook settings | `ee87e24c4671455eb99ac433a973df92`, `82a682f4e1d94e489cb5841493d172d5` | Reuse routing.setup for apply, identity, delivery, upgrade and doctor. |
| plugin parity / installed plugin contracts | `df6c335d2ba740159826333670e6b7e0`, `ceeb59b61499474e805f413667c32bf4` | Adapt plugins.parity exercise_route. Reuse plugins.build and plugins.release for exports and checks. |

### Existing behavior

The [source excerpt](../evidence/phase-1/reader.txt) establishes the integration point only. The latency target and native equivalence require tests.

dvt-premises {"claims": {"reader": {"statement": "The submit context reads phase facts and handles a bound record separately.", "input": {"revision": "d0d8f97a498db5a8c9d3bd604309949ae0acb6d5"}, "command": "git show d0d8f97a498db5a8c9d3bd604309949ae0acb6d5:skills/workflow-routing/scripts/prompt.py | sed -n '371p;378p'", "kind": "measured", "observation": "source", "expected": "        phase, gate, *record = (roadmap_facts if workflow == \"phase\" else milestone_facts)(root, planning)\n    if record:\n"}}, "depends": ["reader"]}

dvt-observations {"source": {"statement": "The submit context reads phase facts and handles a bound record separately.", "input": {"revision": "d0d8f97a498db5a8c9d3bd604309949ae0acb6d5"}, "command": "git show d0d8f97a498db5a8c9d3bd604309949ae0acb6d5:skills/workflow-routing/scripts/prompt.py | sed -n '371p;378p'", "claim": "reader", "actual": "        phase, gate, *record = (roadmap_facts if workflow == \"phase\" else milestone_facts)(root, planning)\n    if record:\n", "authorized": true, "artifact": {"path": ".planning/milestones/verified-milestone-close/evidence/phase-1/reader.txt", "sha256": "5fb644d5b065d4c3a49e8df8dd0d99fee464f3f55cb23f5010f2461eddf90b0f"}}}

### Interface and order

Plan §2 governs acceptance. This section specifies its implementation order. Preserve the existing arguments and return convention of `context(event, harness, script)`, `milestone_facts(root, planning)`, `milestone_gate(root, planning, head)` and `write_guard(event, harness, script)`. Add private helpers in `skills/workflow-routing/scripts/prompt.py` (estimated 420–700 added lines). No new export, package, dependency, persistent cache or public command.

1. **Bind.** Retain event_root, opt_in and provider checks. Only the milestone submit branch can call `_completion(root, planning, *, head)`, returning a dict or None. Pin the same full HEAD before phase observation. Never derive a phase from an ancestor or a closed milestone. If a valid current phase exists, skip completion. On a HEAD race discard revision-derived fields. Keep invalid events silent.
2. **Discover.** `_close_history(root, planning, *, head, budget)` returns a candidate introduction, sole parent and ordered intervening changes or None. Walk actual parent links without history simplification or timestamp ordering. Stop at the first candidate under the configured milestones subtree. Cross only unrelated commits and potential corrections. Reject shallow, grafted, missing or ambiguous ancestry and merges through the introduction. Ignore earlier merges. Disable replacement objects, lazy fetch and optional locks. Read raw NUL-delimited paths and modes. Never interpolate paths into a shell. Batch tree and blob reads with bounded stdout, a monotonic deadline and child cleanup. No per-commit process loop.
3. **Classify and check the introduction (r2).** `_close_evidence(root, planning, candidate, *, budget)` returns verified identity, citations and residual metadata or None. Compare the entire introduction edge. Apply the closed addition sets in plan §2, including the whole-repository native restriction. Inspect the committed milestone tree, header, references and both plan locations independently before deciding the contract. Any native signal selects native checks irreversibly. Refuse ambiguous scans. Use a bounded block reader matching milestone_state.record_header for supported record fields, unique keys, gate entries and path/digest pairs. Use the JSON decoder with duplicate-key rejection for decisions and evidence. Reserve regular expressions for flat tokens. Reject malformed scalars, duplicate mappings, forged quoted keys, conflicting subjects or trailers and prose masquerading as authority. Use repository-relative literal citations, validated regular modes, bounded files and exact SHA-256.
4. **Validate.** For record-format approval require the matching scoped commit, unique numbered addition, successful command, separate owner approval of the exact canonical plan and ruling exit literal from §2. For native evidence require the original parent’s selected phases, prior records and verification, then the new parent-bound attestation, matching terminal decision and any separately cited delegation. Match project root commit, planning root, milestone, plan hash, scope, verification results, attested evidence hashes and decision bindings against the original Git objects. Use milestone_state.record_fields and phase_verification.close_record, Verification.replay and question_sweep as reference semantics. Reject unverifiable bindings. Do not launch the phase engine. Require exact sweep key coverage, one disposition shape per question and nonblank owner for residuals. Count only accepted residual rows. An earlier AB2 never supplies a native phase.
5. **Check continuity.** `_close_continuity(root, planning, candidate, evidence, *, head, budget)` returns the correction summary or raises ValueError on invalidity. Apply every correction in chronological order under §2. Each must cite the original close directly. Verify all intervening changes including external citations and reversions. Check staged, unstaged and non-ignored untracked paths, regular modes and actual disk bytes. Reject symlink traversal. Repeat the relevant workspace check and HEAD check immediately before returning. There is no cross-request cache. If the checks disagree, withhold.
6. **Emit (r1).** Add only `completion` inside the JSON string in `hookSpecificOutput.additionalContext`. Use the existing event name. Preserve the unknown base on lookup failure. Reserve time to serialize before the existing 1.75-second timer. Enforce 512 commits including introduction plus its parent tree, 256 distinct evidence files, 8 MiB aggregate Git and file output for the lookup and existing smaller per-call and file limits. Measure the final encoded envelope including newline. If over 2,048 bytes remove completion. Never truncate a field. Treat lookup failures locally, leaving guard behavior unchanged.

Example after one correction, with C3 standing for the full commit ID obtained from Git.

```json
{"completion":{"milestone":"demo","state":"closed","record":"milestones/demo/003-close.md","revision":"C3","residuals":{"count":"unknown","source":"milestones/demo/003-close.md"},"corrections":{"count":1,"latest":"milestones/demo/004-close-records.md"}}}
```

Omit corrections at introduction. For a verified native sweep use an integer count and the relative verification path. Construct all paths from validated IDs and fixed templates. Omit completion entirely on refusal. No field carries private text or a new permission.

### Surfaces and estimates

Adapt `devtools/plugin_parity.py` (45–95 lines) inside `exercise_route(project, plugins, provider, mode, client)` using a separate disposable milestone fixture for each solo route. Keep route transfer controls intact. Review the independent expectations in `tests/fixtures/plugin-parity/cells.json`, the existing inventory and all affected instruction hashes. After review refresh CASE_SHA256 and both runner and catalog pins as applicable in `devtools/ci_local.sh` and `devtools/release_plugins.py` (1–4 lines each). Reconcile upstream runner changes before refreshing pins. No workflow change planned.

Update the shared routing SKILL.md and docs/adopt.html (10–25 lines each) for observed historical context, evidence limits, opt-in, preview and reapply. Check docs/milestone.html (0–12 lines). Explain that a merge or incomplete proof may hide a real historical close. Document the difference between accepted residuals and unknown counts. Update routing.prompt and plugins.parity component descriptions and regenerate the index.

## 7. Decisions for the owner gate

| ID | Open proposal | Alternative and consequence |
|---|---|---|
| D1 | Approve the narrated corpus and separate answer key with this spec and estimates. | Prose alone would leave exact absence checks less visible. |
| D2 | Use Codex as driver and the focused and slow selections below. Leave optional spec review unselected. | An independent spec review requires a separate request. The mandatory diff review remains. |
| D3 | Use the procedural spec ruling bound to exact bytes. Preserve private capture and every later proof requirement. | Native progress still rejects the historical packets. If a later required attestation cannot be issued, stop at that gate for an explicit ruling. No exception is inferred from record 001. |
| D4 | Report record-format closes with the close path and unknown residual count, and native closes with an exact sweep count. Treat ambiguous evidence as unknown. | Inferring zero or reading arbitrary prose would violate the plan. Record actual supported forms and all refusals in the close sweep. |

## 8. Tests and verification selection

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"Once at milestone close on beast-3","reason":"Focused routing tests and installed parity cover phase work. The full suite checks repository integration at close."}}

Use SSH to beast-3 with a prepared environment, Python 3.11 and pinned GND. Test first after the spec gate and measured entry. Run T1 on unchanged product bytes, expecting exit 1 on the missing positive object. Collection errors or empty selections fail to establish the baseline. Every final command below must exit 0 and execute its assigned cases. Retain red and green observations and counts. T1 is the exact O1 command.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py -k verified_close_resume
```

T2–T5 use the routing selection and native comparison. T6–T7 add delivery and packaging checks.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_workflow_routing_setup.py
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k verified_native_close
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_sync.py
bash devtools/ci_local.sh parity
```

| Gate | Cases, files and line estimates | Required observation |
|---|---|---|
| T1 O1 | A, test_verified_close_resume in test_workflow_routing_hooks.py (all hook additions 350–580 lines) | Actual installed commands match every revision and both roots, including original commit identity, exact fields and correction count. |
| T2 O2 | B, C, E, F in parametrized test_close_evidence in the same file | Each independent mutation suppresses the result. Pair every refusal with its intact control. Include both sides of each rename. |
| T3 O2 | D in tests/test_tools.py::test_verified_native_close (60–120 lines) | Configure both clients before the fixture freezes its base. Compare callbacks and native replay on identical original trees. Test subsequent corrections separately. |
| T4 O2, O3 | G, H in test_close_history and test_close_limits in the hook file | Verify successor identity, no fallback, full history continuity and inclusive boundaries. Inject moving HEAD and timeout. Force oversized serialization independently of the constrained slug. |
| T5 O3 | I, J and existing B5–B7. Extend test_workflow_routing_guard.py (20–50 lines) | For each client time 20 fresh shell callbacks including startup. Save all readings, versions, command, fixture digest and nearest-rank p95. Require p95 ≤1 s, max ≤2 s and the correct object each time. Retain an injected slow failure control. Compare snapshots, raw outputs and guard decisions. |
| T6 O4 | J in tests/test_plugin_parity.py, test_sync.py and test_workflow_routing_setup.py (60–140 lines total) | Mutation makes parity exit nonzero before restoration. Require four isolated positive and refusal pairs, sync and receipt-bound upgrade. No skipped provider. |
| T7 O4 | [Project gates](../../../../.devtools/project.md#gates) and CONTRIBUTING installed behavior | Local release bump, build check, merge-base parity, strict and changed index, staged and range checks, reachability phase against original start. Review both exports and caller pins. Record actual commands, exits and coverage. |

Keep fixtures independent of the reader. Vary names, roots, subjects and record numbers beyond demo. Test each accepted and refused branch with a reachable input. Recheck adjacent cases after repairs. Require a separate independent diff review and refactoring review. One seat covers the project’s stated bar. No extra panel, live paid rehearsal or historical full suite during this phase. Reserve the full run for close and check GitHub checks on an authorized PR.

Before implementation arm and verify a fresh driver turn with the released capture helper. Require its matching completed run before recording completion. Retain public verification, reachability and review evidence without private session data. A missing observation or required attestation blocks progression. No subsequent phase depends on this one.

### Implementability check

The existing callback already dispatches both clients through one installed file. Keep the classification and history reads local to that file. Budget checks need deterministic boundary tests as well as real processes, since the deadline may expire before a size limit is reached. The focused run supplies the phase proof. The original native fixture commits verification before attestation. Compare its approval and refusal trees before adding any correction. The tests must not require native replay to accept later records. The earlier procedural plan ruling supplies no substitute for a later attestation.

## 9. Out of scope

No edits to earlier records, native verifier, review validator, routing permissions, roadmap behavior, guard policy or spending decisions. No live Claude follow-up, unrelated refactor, new module, publication or merge. No claim about all historical shapes or production latency follows from the small offline fixture.

## 10. Size

dvt-estimate {"source":[480,835],"tests":[490,890],"fixtures":[10,100],"generated":[900,2500]}

Estimates cover additions including regenerated copies. Record actual additions by category and account for growth against the approved ranges.

## 11. Approval instrument

Use the [fixture stories](phase-1-corpus/README.md) and [separate answer key](phase-1-corpus/answers.md) with this spec. Freeze their exact bytes and the retained observation before approval. Bind all four, the plan and the estimate in the dated phase ruling only after the owner decides D1–D4. No phase approval has been recorded.
