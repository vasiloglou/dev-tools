# Phase 2 · Start and finish a measured turn

## 1. Status

Delegated approval (auto=true) on December 13, 2026 under the named invocation. The independent plan review and spec are separate instruments. No optional spec review. The approved [corpus](phase-2-corpus/README.md) precedes implementation.

## 2. Provenance

[Approved plan](unattended-phase-progress-plan.md) SHA-256 `bc83a15fa300bef494bc3bb1456b34fcc16ce750ab68b84e171b02b9fa21c234` and [plan gate](../001-plan.md). Start at fd8a6fca2d442a065f90543ef384337f6e5dad07. All 51 evidence digests in [phase 1](../002-phase-1.md) matched on entry. Plan-r1 F2 requires an enforceable barrier to writes. F4 and F5 constrain the pilot. Phase-1-r1 F3 identifies a stale activation. Only the owner's current instructions establish authority.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan §4 2A, §2, #145 acceptance 2 and 3 | Passive capability, effective client and single producer, worktree and trust verified before promising unattended execution | T01, T04–05, T10–11 |
| §4 2B, §10 D3/D5, §6 F3–4 | Recheck authority and bound effects at dispatch, serialize competing attempts, retain uncertain charges | T02–03, T06, T08–09 |
| §4 2C, §6 F1–2 and F5, phase 1 F3 | “A journal can reveal a conflicting open run. It cannot prove that the current client can submit or stop a turn in the target worktree.” Verify fresh evidence, interruption and recovery | T04–08, T11 |
| §§3, 5, 6 F6, §7 | Both delivered copies, reviewed additions, current guidance and negatives. No enrollment, trust migration or changes to historical charges | T09–10 and V3–V9 |
| §9 | “Run G1–G5 and controller tests. Exercise a permission-free passive probe, a denied launch, concurrent final reservation, a real qualified turn, failure before entry, a crash after dispatch and recovery. Verify no unapproved launch, no write before entry and one producer.” | V1–V10, T01–11 and the pilot record |
| Prior open questions | Pilot covers feasibility and offline recovery. The two actual installations, real interruption and full journey remain phase 4 obligations. | §7 and T11 |

## 4. Standing rules

- **R1 · Exact checkout.** Use Git roots and observed server thread details. T01, T04.
- **R2 · Fresh evidence.** Check the ID derived from the new turn, fresh journal membership and exact observed stop. T04–08.
- **R3 · Bounded authority.** Trusted supervisor checks current approval before launch, dispatch and mediated edits. T02–06.
- **R4 · Private observations.** No raw events in public results or tracked logs. T09.
- **R5 · Paired delivery.** Both packages in isolation and the historical floor. T10.
- **A script change comes with a test.** Controller validation, reservation, transport, event loop, writes, observation and recovery each require cases in tests/test_usage_controller.py. Probe, counts and pins require the three parity/caller files.
- **The plugins are rebuilt, and released under a new version.** Bump both via the release script, regenerate the catalog and index, no tag.
- **A wording change says what prompted it.** #145's empty prompt and the old witness starting before capture require precise intake, qualified dispatch, limits, recovery and cleanup guidance.
- **Shared skills stay general.** No owner, repository, budget or chosen model baked into the skill. Support the tested client interface only.
- **Both agents read the same file.** Check Codex absolute paths, Claude Code's plugin root, invocation policy and installation-specific paths. Existing Claude Code routes remain available. No new live Claude implementation claim.
- **Captures on the site are real output.** Explanatory text only, retain authentic captures.
- **The page that describes it is updated too.** Update docs/coders.html and docs/token-accounting.html with skills/coders/SKILL.md. Keep the native setup guide there aligned with the controller path.

## 5. Goal

Expose an installed, non-interactive Python controller for a trusted external coordinator. One call handles a single real turn. Qualification and implementation have separate bindings. A supported turn produces a fresh entry, any approved edits and an observed completion, or leaves a specific pending condition. The coordinator retains responsibility for deciding what may run. No autonomous authorizations.

## 6. Design

- stream controller / app server · receipts 6269c03cb4104229b0c07fa7a9f352dc, b3420c56c784465492c1cd279d273f99 · decision cd2ef8e1e2d4427b857b596f6f378365
- bind worktree phase / capture phase · receipts d5060a67fa4b46298cf94f03a2391a54, 477295cf2f5a48beb3429d95de7524b3 · decision bae140ca40184bfaa2b77b9069710d46
- controller launch / reserve calls · receipts ea2b0576feef43c094651ff460c8bd0a, f2057af75e0044f2b9b044535abe6201 · decision 6f23ee24377a4ac888fde8211d143e37
- paired behavior / plugin inventory · receipts 4b93fa50664b4959a002896b31e85c1e, 80adaa24553f449086e3657d730bd386 · decision ad88d2ad45b748969a64331fab9bc386

Add `skills/coders/scripts/usage_controller.py` as a small standalone adapter with a standard library interface. Reuse coders.capture and coders.usage unchanged. Leave review.rounds independent. Adapt plugins.parity, preserve plugins.build and plugins.release. The earlier development-token-accounting witness has no write barrier or guard against repeated dispatch. The product has no equivalent controller. No new settings or global scheduler.

### Trusted boundary

The trusted coordinator owns owner chat evidence, enforcement of remaining review scope and a real-time authority callback. A project file, chat text inside a repository, a command switch, a stale resume note or a journal cannot grant permission. Keep the live interface programmatic with no callable launch command taking permission from a project. Supply executable instructions for a trusted supervisor in the skill. CLI `inspect --repo ROOT --client codex` reads the current Git root and requested Git root, prints a fixed location/capability summary and returns 0 for a valid target with qualification pending. Unsupported client or missing checkout returns 1 and one correction. Never start the client during inspect.

Python entry `drive(route, work, authorize)`. Return a minimal public success result and keep the binding for private verification in the state directory. Controlled refusals raise `Blocked` with a fixed safe reason. Route and work are dictionaries supplied by trusted code. Document exact keys and validation. Route must bind canonical root, branch, executable, CLI version, model, producer, private state directory outside worktrees, trace root, positive launch cap, timeout and reviewer capacity. Select only the existing ChatGPT CLI account on the verified Codex route. Refuse unsupported producers, API credentials, paid extensions and any selected monetary ceiling that cannot be enforced. Work binds milestone, phase, purpose (qualification, implementation or recovery), scoped prompt and relative allowed files. Exact field names agreed with tests before implementation. A trusted callable `authorize(route, work) -> bool` checks the actual user scope, including active unit, account, approved bytes, revocation, time, remaining joint budget and external constraints. Only True permits continuation. A local authoritative private ledger must also enforce the route cap. No reviewer may be launched by drive.

Serialize attempts across processes with an exclusive lock at the stable approved state location. Use owner-private directories, validated paths, atomic durable updates, no symlinks. Reserve before starting the transport and retain each attempt across crashes. Refuse unknown or inconsistent state. Separate qualification evidence by route and account. Invalidate it after a changed executable, checkout, producer, account, configuration, branch or model. A known interruption is a retained gap requiring a new authorized recovery and re-verification. Unknown launch effects block further execution pending trusted reconciliation. Never reset an existing budget on a new request. Protect against concurrent cooperating supervisors. A malicious administrator replacing the executable and state is outside scope.

### Transport and write boundary

Use exactly the approved CLI with `--disable hooks --disable apps app-server --stdio` and an allowlisted environment. Initialize the 0.177.4 experimental protocol. Confirm the local account via account/read without persisting the response. Use thread/start in the target with no approval, no provider fallback, read-only sandbox, no network in the sandbox, hooks, apps and plugins disabled for this process or thread. Verify effective features including inherited sources through experimentalFeature/list with threadId and pagination. The schema says disabledPluginIds alone does not filter capabilities. Deny unknown effective settings. Do not modify trust files. Verify actual model, account continuity, sandbox, thread identity, cwd, approved branch and canonical transcript under the allowed root. No other tools with write authority. Bound reads, writes and shutdown. Reap on failure.

Expose only a mediated edit via the experimental dynamic function `dvt_write` with object arguments `path` and `text`. Verify session, turn, current authority and exact allowed path for each request. Only root-contained regular files or new files under existing safe directories. Guard symlinks, traversal, hard-link alias effects and Git metadata. Use atomic replacement. Reject requests before entry, during qualification, after completion or for unknown methods. Ordinary tests are run by the driver through its read-only local shell. Do not run free-form shell commands in the controller.

Arm via the existing capture code before turn/start. Match a fresh thread and actual turn, call hook with a real UserPromptSubmit, verify the new ID, active binding and check_phase before servicing even a single edit. Verify the exact ID expected from the actual root, hashed session and turn. Never substitute an old open row. On matching completed terminal report Stop and require observed implementation coverage from the same ID. An early, mismatched or missing stop, driver error, timeout or interrupted call cannot return success. Retain gaps and private launch metadata for the coordinator. Keep all private paths and IDs out of returned diagnostics. An observed no-edit qualification never satisfies implementation. A driver edit alone cannot establish workflow success.

### Delivery

Update the shared inventory, coders skill pointers, version and generated trees. Add the reviewed export to ADDITIONS while preserving the 168-path union. Extend `Probes`, cells.json owners, documents and independent observations for both success and refusal without a live server. Require 177 paths and 43 executable pairs with unchanged case counts, review CASE_SHA256 and both pins in ci_local.sh and release_plugins.py. Exercise both copies with isolated mutations. Update affected tests, docs and component entries. Check inventory and all consumer assumptions, including general build tests.

## 7. Decisions

Adopt every obligation and T01–11 by delegation on December 13, 2026. D3 selects the trusted supervisor and mediated edit boundary. D5 uses a disposable local project with a linked target, one no-edit qualification then one write to a harmless text fixture in the target and a driver shell check. Restrict the pilot to the exact approved CLI 0.177.4, gpt-6.2-astra, existing account, controller-only capture, private state and sessions roots from intake, two turns at most 60 minutes each. No reviewer in the pilot. Remaining milestone and demonstration launches are protected by the outer counter. Reconcile a refusal or incompatibility before using contingency. No change to the owner's scope.

## 8. Tests and verification selection

V1 through V9 follow phase 1 in order. V10 exercises all new controller branches with no live call. Each command must exit 0. Each denial inside a test must stop the forbidden effect. An injected transport can use deterministic events and a synthetic journal. Test the actual installed code path independently. A synthetic stream never satisfies T11.

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"CI when the numbered close record reaches main","reason":"Focused gates cover changed behavior during each phase."}}

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py -q
```

| Obligations | Decision | Input boundary and invalidation |
|---|---|---|
| 2A, 2C | Run V1–2, V10 and T11 | Native users and direct API. Repeat for any script, test, model, installation or event change. |
| 2A–C | Run V3–7 | Both packages, all probes, base and both consumers. Any render, selection, workflow or pin change requires rerun. |
| 2B and delivery | Run V8–9, admission, readiness, begin, reach phase and strict changed | Actual staged tree, target, component entries, evidence. Recompute on change. |
| 2B | Run V10 and check the real reservation counts | Permission or limit changes invalidate the launch decision. |
| Broad checks | Cadence as above | The separate close CI covers unchanged behavior. No broad local replay or opt-in instrument. |

## 9. Out of scope for this phase

Phase 3 owns dispatch across units, direct invocation and hand-off. Phase 4 owns real isolated demonstrations and recovery. No global trust, persistent enrollment, pay-as-you-go support, in-client autonomous continuation or claim of a hostile sandbox escape defense.

## 10. Size

One new product module and one focused test file. Keep transport, authority, capture, private state and worktree effects separate and small. Report actual source and generated counts in the record.

## 11. Approval instrument

Corpus-first with the [approved outcomes](phase-2-corpus/README.md). No optional spec review. Feasibility checked against the installed 0.177.4 schema for thread configuration, read-only sandbox, dynamic tool requests and terminal events, the released journal interface and phase 1 measurements. Runtime feature reporting and write mediation still require the real pilot. An unsupported route stays pending.
