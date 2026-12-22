# Reuse a measured Codex qualification across sessions and branches

Draft for [#264](https://github.com/vasiloglou/dev-tools/issues/264), 2026-12-21. Independent plan review has not run yet. The plan gate is pending.

**Goal.** A supervisor can start authorized work with a new ledger after a branch switch without paying for another qualification. Complete when O1–O5 hold in both plugins, focused gates have recorded results, independent diff and close findings are disposed, questions swept and the owner rules on close.

dvt-mvp {"version":1,"outcome":"Start supervised work twice across branches with one measured Codex qualification","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k qualification_reuse","expected":"Two independent supervised sessions complete work on two branches with exactly one earlier measured no-edit turn and two separate work charges in each provider demonstration.","checkpoint":"First focused comparison within 60 minutes of approved implementation entry"}
dvt-plan-review {"driver":"codex"}
dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"a1daff59c262603a1211ab6d42823b5f515fff92","path":".planning/milestones/codex-usage-compatibility/notes/phase-1-corpus","sha256":"8a7a921e7673b17759fa521027849c6c72ac70c29257efbfacd2319f96a4a985"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k qualification_reuse","edges":[],"adoption":{"mode":"incremental","decisions":["codex_qualification_reuse","codex_qualification_publication"],"consumer":"usage_controller.advance","application":"first"}}
dvt-close {"phases":["phase-1"],"questions":["Which launches consumed a measured turn and what evidence was shared?","Which changes invalidate reuse, and which stop the run without affecting a valid result?"],"requirements":{"O1":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k qualification_reuse","O2":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k qualification_concurrency","O3":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k qualification_identity","O4":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k qualification_authority","O5":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k qualification_status","controller":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py","consumers":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)","index":"uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict","range":"uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"Paired installation verification on beast-3 at phase verification and close","reason":"Both installed providers must enforce the same supervision and diagnostics"}}

## 0. Binding design rules

Apply the seven rules in CONTRIBUTING.md by name in the spec. Follow its paired plugin rule and .devtools/project.md §§ Gates and Standing design rules. Keep shared behavior general, preserve native observations and enforce fresh authority for every effect. A qualification says only that a particular Codex configuration completed a measured no-edit turn.

## 1. Scope, sources and authority

Base `a1daff59c262603a1211ab6d42823b5f515fff92` includes #263 and #265. Released dvtm 0.2.112 governs this milestone. The owner selected the evidence lane and authorized local planning commits and one Claude Code plan review only. No previous capture exception transfers.

| Obligation and source | Observed baseline and proposed change | Owner and gate |
|---|---|---|
| O1 · #264 Problem and acceptance 1–2 | #256's reported 0.179.0 observation exhausted its one-turn allowance. In skills/coders/scripts/usage_controller.py, drive and _Progress.runway require local qualification before work. Adapt coders.controller to perform or reuse it automatically. | phase-1 · O1 |
| O2 · #264 acceptance 1, 5 | Component searches for qualification, ledger and lock found the controller ledger and milestone.grants. Keep the ledger local. Grants authorize effects and cannot certify a measurement. Add private serialized publication and clear. | phase-1 · O2 |
| O3 · #264 acceptance 2–3, #197 | Reuse coders.controller's probe_codex, verified_thread, check_location and bounded drift handling. route_digest includes local state and checkout. Preserve that binding for work. | phase-1 · O3, consumers |
| O4 · #264 acceptance 4 | ledger, _Progress.worker and _measured_proof reconcile capacity, pending work and exact reservations. Protect every boundary including recovery. | phase-1 · O4, controller |
| O5 · #264 acceptance 5–6, CONTRIBUTING.md § Every feature ships in both plugins | Extend status, supervisor instructions and paired examples. Review inventory, cases, gate callers and generated output together. | phase-1 · O5, build, parity, index, range |

Directed reproduction on beast-3 at the base ran test_t05_route_bound_qualification and test_truncated_ledger_cannot_reset_cap in tests/test_usage_controller.py plus test_desktop_preflight_retry in tests/test_usage_progress.py. The 19 cases exited 0. They establish the earlier restrictions and recovery behavior. The new demonstration is pending.

## 2. Contract proposal and product behavior

Start through the existing measured supervisor entry `advance`. With authorized no-edit and work capacity, session A on branch A qualifies once and implements. Restart the client on authorized branch B with a fresh ledger and only work capacity. Session B verifies the same identity and implements directly. Neither requires a manual qualification command. Plain `inspect` stays passive.

1. Reconcile the selected workflow, current authorization, checkout, branch, ledger and deadline. Refuse unresolved gaps, exhausted capacity or a mismatched recovery before lookup can enable work. Preserve explicit manual qualification and existing local recovery. Never infer shared evidence from legacy rows.
2. Move account discovery ahead of the lookup. Charge a bounded authorized startup before contacting the selected App Server. Check executable identity and exported protocol, read the signed-in ChatGPT account from that server and use the exact requested model. Reuse that connection for the chosen attempt where safe. Reconfirm identity, effective model, provider, session, sandbox, network restrictions, feature and server inventory on the actual launch. Refuse mismatches before a turn or edit.
3. Use one controller-owned private store per OS user on this machine outside repositories, selected independently of project input. Index by exact CLI version, a private account identifier and model. Use the controller's verified account signal with local keyed derivation. Require an unambiguous account and refuse unavailable identity. Never persist plaintext account data there. Bind evidence to the approved executable, protocol and controller policy revision and canonical effective configuration. A matching local route alone cannot bypass invalidation. A branch, checkout path, session ID or ledger is never part of the shared key.
4. On a miss, require separate current no-edit authority, time and capacity for qualification and requested work before dispatch. Explain missing scope or capacity. Run the existing measured path with empty files, no write tool and read-only sandbox. Publish only after durable journal and ledger reconciliation, native session agreement, successful completion, positive observations and zero issues. Then recheck work authority, identity and remaining capacity. A hit skips only that no-edit turn.
5. Serialize same-key producers across processes with a bounded wait and recheck under the lock. Use a consistent lock order with local ledgers. Atomically publish a versioned, integrity-checked minimal result. Exclude prompts, traces, paths, permissions, reservations and budget. Reject damaged, unsafe or incompatible storage. Failed or interrupted production cannot publish success. Require reconciliation for indeterminate attempts before retry. Waiters validate their own launch. Scoped explicit clear serializes with publication and revokes outstanding proofs before subsequent use.
6. Preserve #197's single authorized retry for confirmed effective drift, including restart, startup limits and the same work binding. Reordering is harmless. Repeated drift stops. Denied checkout, identity disagreement, missing native evidence and protocol refusal never trigger that retry. Report performed, reused, invalidated or blocked with a safe reason and next action.

## 3. Dependencies and artifact homes

One core phase keeps both decisions with their first mandatory consumer. Incremental adoption from .devtools/gnd-adoption.json. Recover the affected behavior in the existing controller first. The immutable #256 corpus supplies protocol examples only. Before consumer changes, model reuse and publication against independent expected transitions in notes/phase-1-corpus, with the model and replay evidence under this milestone. Add branch, concurrency and failure examples separately from the inherited input. Exercise a bypass and restore the original refusal to show the checks discriminate. No upstream phase or live credential is required for the demonstration.

## 4. Phases and criteria

### Phase 1

Deliver the complete supervised path, private lifecycle, diagnostics, both installations and documentation. O1 is first. O2–O5 are required before close. Keep the #256 protocol checks intact. Resolve its [F6 carryover](../../codex-usage-compatibility/notes/close-question-sweep.md) before the spec gate.

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

## 5. Documentation and compatibility

Update skills/coders and both workflow guides, affected docs pages and real examples for first use, work-only reuse, missing capacity, drift, invalidation and explicit clear. Preserve unmeasured and manual callers. Review both harnesses, devtools/plugin_inventory.json and tests/fixtures/plugin-parity with both transitional maps empty. Bump and rebuild through devtools/release_plugins.py. Keep the release tag separate.

## 6. Risks and controls

A local qualification journal cannot serve two branches without weakening the route check. A single private store with per-key serialization avoids a daemon and an always-on service. Protect private ownership, permissions and atomic replacement. Validate freshness and provenance at dispatch. A stale snapshot or concurrent clear cannot restore authority. On store failure stop safely with recovery instructions. Preserve every run's own journal and startup, turn, time and recovery limits.

## 7. Out of scope

No cross-machine sync, Claude qualification changes, live paid pilot, broader file access, budget reset, automatic upgrade or import of old observations. No diagnosis of the two historical #197 refusals without evidence.

## 8. Execution, approval and review

Commit the draft, obtain one independent local Claude Code 2.1.354 review through review_tool.py and record reproduced findings before repair. Leave beast-3 on 2.1.353 by owner choice. Plan ruling precedes spec and estimates. Freeze the comparison base and separate generated inventory, imported work and review regressions as learned from #256. Require a separate spec ruling, capture decision and implementation authority. Record focused verification, independent diff review, refactoring review and phase evidence. Close requires independent review, reruns, a question sweep and owner ruling.

## 9. Verification story

The O1–O5 selectors above are proposed tests. Run focused checks only on beast-3. Use the real installed controller with a deterministic fake App Server and isolated private roots for each provider. Count actual requests, writes, observations and ledger deltas against independently specified outcomes.

- O1 demonstrates the two launches in §2 with one qualification, two implementation turns, distinct native sessions and separate charges.
- O2 races independent processes, interrupts publication, damages evidence and clears during use. Require a single successful producer, no partial hits and a fresh qualification after clear.
- O3 varies version, account and model independently, replaces the binary and changes protocol, effective inventory and sandbox. Require matching evidence, refusal or exactly one bounded drift recovery as applicable.
- O4 removes each authority or capacity, switches checkout during dispatch, reopens exhausted state and introduces pending recovery. Require zero unauthorized turns or writes and fresh proof for each completion.
- O5 checks safe diagnostics and passive inspection. Exercise success and refusal under both plugins, including roadmap and milestone consumers. Preserve only redacted evidence and distinguish synthetic observations from live runs.

## 10. Owner decisions and open questions

Propose one phase and local per-user reuse across independently authorized checkouts on this machine. Prefer explicit per-combination clear over deleting a whole account's results. Retain the three #256 protocol decisions and private probe directory for this milestone. Defer broader contract decomposition and directory generalization to the next protocol redesign under the owner. Confirm the incremental decision scope and these boundaries at the plan gate. At spec time settle the account discriminator, exact storage and clear interface, lock ordering, startup accounting and recovery transitions against the available protocol. Stop for an owner decision if account identity cannot be distinguished reliably.
