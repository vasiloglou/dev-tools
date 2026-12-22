# Phase 1 — Automatic Codex qualification and reuse

## 1. Status

awaiting owner review

## 2. Provenance

[Owner ruling](../001-plan.md) 6b2e6d10 approves [the plan](codex-qualification-reuse-plan.md)
at cfb5ffa8 for [#264](https://github.com/vasiloglou/dev-tools/issues/264), SHA-256
23a02e6e4b9c5a41ee5300a5cd4544be302205dc6bec2d69afa9ae7ff269c4f2. Claude Code [reviewed](reviews/plan-r1/review.md)
5eccc88d761903f88b266e7b7f5db44684eab4651964166b1b5d54cf5f6e950d.
F1–F10 refer to the [dispositions](reviews/plan-r1/FINDINGS.md) in the approved
amendment. Neither the amendment nor this spec has an independent opinion.

Installed dvtm 0.2.112 reported plan_approved, component status Ready and
phase-01 admission 454b9e32cd6a80f95e021d0a037e75a3c02a37c426478065720dd4cfd00b000e.
The [anchor](reach-start.json) freezes the phase start at 6b2e6d10 and target
origin/main at a1daff59 (0.2.113). The [readiness inspection](phase-1-readiness.json)
on beast-3 exited 1 for a missing hook, then 0 after enabling the checked-in
hook in the disposable clone. Retain the original reach ref and recheck the
implementation checkout before entry. The local coder pool showed no trial
policy. No comparison or paid run was selected.

## 3. Obligations

| Source | Requirement | Discharge |
|---|---|---|
| Plan §§1–4, O1, F2/F10 | One supervised call, one qualification across sessions and branches, no added discovery charge on success | §6.1–2, D1, A1–A3 |
| §§2,6, O2, F3/F5 | Private authenticated results, serialized production, crash recovery, clear and manual compatibility | §6.3–4, D2–D3, B1–B7 |
| §§2,6, O3, F1/F6/F7 | Exact identity, compatibility, native checks, inventory variants and #197 retry limit | §6.2–5, D4–D5, C1–C5 |
| §§0,2, O4, F4 | No borrowed permissions, work evidence, file scope, charges or recovery | §6.1–5, D1/D6, D1–D4 stories |
| §§5,8, O5, F8/F9 | Public status, documentation, paired delivery, review and release controls | §6.6, §8, D7, E1–E2 |
| §§9–10, 001 questions | Explain charges, evidence shared and invalidation versus local refusal | §6, §8 branch table and final phase evidence |
| [#256 close](../../codex-usage-compatibility/notes/close-question-sweep.md), rows 002.1–3 | Freeze comparison, separate imports, retain three protocol decisions and private probe boundary (owner, cfb5ffa8) | §4, D7, §§9–10 |

There is no prior phase or accepted residual in this milestone. The earlier inventory
refusals remain unexplained. The #256 capture exception ended with that work.

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

## 4. Standing rules

- **A script change comes with a test.** Controller and store use A–D, worker D4, parity runner E2. Exercise every exposed helper through a real consumer and a refusal.
- **The plugins are rebuilt, and released under a new version.** Bump once after resolving the active source version. Regenerate both copies, manifests, component index and verification proof. Run build and parity in §8.
- **A wording change says what prompted it.** #264 reports an exhausted one-turn route. Replace the Desktop example's compulsory manual call and explain the scoped fallback.
- **Shared skills stay general.** Keep machine names, installed versions, owner policies and project CI out of shipped decisions.
- **Both agents read the same file.** The shared coders guide owns the contract. Verify Claude Code's plugin root and Codex absolute paths in both packages.
- **Captures on the site are real output.** Keep existing valid captures. Replace any affected ones from recorded installed commands only. Label synthetic examples.
- **The page that describes it is updated too.** Update the four pages and their sentence checks in §6.6.
- **Every feature ships in both plugins.** Review inventory, cells, documentation, case selection and gate callers together. Keep transitional maps empty. E2 must detect a one-sided loss.

**GND-first and reuse first.** Incremental adoption selected `first` for
`usage_controller.advance`. The released route check exited 0 against the
approved #256 corpus at a1daff59. At implementation entry recover only the two
new decisions in an isolated workspace with the CONTRIBUTING.md pin. Freeze
baseline calls, recover and validate the model before changing its consumers.
Retain model, generated bindings, reversal and rollback under notes/phase-1-model.
Extend the controller's generated decision reader. Leave codex_protocol,
codex_route_identity and codex_usage_evidence intact.

| Sole decision owner | Typed observations → public effect | Independent challenges |
|---|---|---|
| codex_qualification_reuse | Admission, account, generation, integrity, compatible variants, inventory, recovery and retry facts → block, qualify, reuse or requalify | A1 hit, C2 missing identity, C4 drift. Reverse the variant requirement with A1 fixed. A work-only hit must cease to advance. |
| codex_qualification_publication | Producer, current identity, generation, terminal proof, reconciliation and uncertainty → publish, withhold or hold | B3 verified recovery, B4 zero observations. Raise the required count with one observation fixed. No reusable result may appear. |

**MVP-first and executable evidence.** First reproduce the A1 failure on unchanged
installed copies. Run O1 within 60 minutes of approved implementation entry.
Keep failed attempts and elapsed time. On a miss hold expansion and identify the
smallest failing transition. No prebuilt cache may substitute for the first turn.

**Structured inputs and general repairs.** Parse the response and stored bytes
once into typed facts. A reader failure yields a refusal. Never parse diagnostics.
Filesystem checks, server calls, locks, clocks and library authentication provide
observations only. The two models own the new decisions. Vary an input and
then the model independently, detect a forced bypass, restore and rerun. Stop
for the owner if an unsupported predicate, new runtime dependency or additional
decision is required. No second hand-coded decision table.

## 5. Goal

O1 exits 0 in each provider. A uses two startups and two measured turns.
After restart B uses one startup and one work turn with a fresh one-turn
ledger. Across both branches there are three distinct native sessions, one
verified qualification and two independently verified implementations.

## 6. Design

| Capability | Phase component searches on beast-3 | Decision |
|---|---|---|
| Supervision | qualify controller route, drive measured turn | Adapt coders.controller and its existing peer, probe and workflow walk. |
| Accounting | private ledger, reserve launch | Adapt coders.controller. Keep milestone.grants as authority only. |
| Native proof | verify session, usage capture | Reuse coders.capture and coders.usage readers unchanged. |
| Private state | atomic replace, exclusive lock, qualification store, cache qualification | Adapt controller file replacement and locking. Git grep for flock and qualification caches found local locks only. Add a private store within coders.controller. |
| Delivery | plugin parity, installed behavior | Adapt plugins.parity, reuse plugins.build and plugins.release. |

### 6.1 Admission and reservation (F2, F4)

Keep `advance(route, selection, supervisor)`, `drive(route, work, authorize, *, prior_route=None, requalify_for=None, deadline=None)`
and `settle(route, work, confirm, *, prior_route=None)` callable as today in
`skills/coders/scripts/usage_controller.py`. One measured advance with new
state selects automatic qualification. Manual drive continues using local
version 1 state. An existing v1 ledger remains local on its exact route.
Never promote it, downgrade v2 to v1, or let direct drive consume v2 results.
No change to passive inspect, ordinary work or already completed receipts.

1. Validate provider and selection, canonical checkout, branch, route, deadlines,
   current admission and checkpoint. Check local gaps, ceilings and exact recovery
   before discovery. Require the trusted host's positive prospective work and
   discovery authority via `authorize(route, selection, unit, stage, work=None)`
   with stages `work-intent` and `discovery`. Obtain an immutable request
   from `preview_work(unit, stage)` using approved paths, prompt and review
   limits without materializing files. Bind its digest at admission. These
   calls permit no edits. Refuse if the host cannot fix the request yet. Do this before any plan, prepare, ready or materialization.
2. Check executable, identity, version and exported protocol with the #256
   private probe. Under the local ledger lock initialize v2 only in pristine
   approved state. Preserve the original marker and non-increasing limits. Refuse
   missing files behind an existing marker. Reserve one startup against
   the current unit and approved route. A pending row is terminal in the
   list, held against turn capacity and a conservative cost reservation.
   Hold the intended work cost once on discovery. Before converting to
   qualification require the extra qualification cost. Do not double count
   held work when it becomes the work reservation.
   It cannot own a journal, a turn ID or a session yet.
3. Use `_Progress.admit(self, unit, stage, *, deadline)` as a context manager
   around the first pending effects and worker. Keep the same App Server
   connection in memory through discovery and the chosen attempt. Release
   ledger locks before callbacks or lock waits. No host effect may consume the
   held slot. Carry the original monotonic deadline through waits, preparation,
   qualification and work. Recheck the persisted elapsed budget on resume.
4. Under the combination lock, reread state and choose the launch (§6.2).
   On a miss require the exact no-edit request, positive time remaining
   and sufficient cost, startup and turn capacity for both launches. Use stage
   `qualification` with purpose `qualification`, files `[]` and prompt
   `Reply ready without editing.` Reserve work capacity while qualifying.
   A work-only miss stops here. A hit requires no qualification scope.
5. Convert the same pending reservation once to an ordinary bound row
   with its final purpose, work digest and journal before thread creation.
   For a candidate bind the preview and check actual inventory before
   plan or preparation. Hold the restricted, idle thread through those
   effects only on a verified match. After preparation require host work
   identical to the preview and reauthorize before dispatch. After a
   qualification reserve a separate work connection and reconfirm the
   combination before preparation. Never attach
   implementation tools to a qualification thread. On repair or recovery
   repeat admission for the exact requested unit.

**Ledger fragment.** Retain the v1 book fields and existing bound row fields.
The following illustrates the v2 additions before conversion. Bracketed names
stand for private typed values in examples, never literal on-disk identifiers.

```json
{"version":2,"attempts":[{"status":"discovering","reservation":"<32hex>","route":"<64hex>","milestone":"demo","phase":"phase-1","stage":"implementation","charge":"turn"}]}
```

Require fixed-length lowercase hex, exact types and one current reservation.
Include work_sha256 for the preview and the existing repo, branch, project,
model and trace-root bindings. Bind a standalone clear to its own request.
Reject duplicate keys and unknown row variants. Teach `ledger`, `capacity`,
`budget_balance`, `last_attempt`, `milestone_usage`, runway, review and settlement
about pending and pre-bind refusals. Keep these rows out of journal selection
and retry history. A pre-bind refusal has status `refused` and stage, with no
journal. A successful standalone clear closes its own reservation with status
`cleared`, no journal and the same startup accounting as a proven refusal. An interrupted discovery holds the slot until a private audit proves
no dispatch or records unresolved spend. No automatic refund. A confirmed
pre-dispatch refusal consumes one startup and consumes a turn only on combined
caps. A qualifying turn also spends its qualification cost. Preserve the
original max_turns minimum, max_startups, review and per-action budget checks.

### 6.2 Identity and lookup (F1, F6, F7)

Use `read_account(response, *, key)` for the typed account observation and
`qualification_identity(response, route, *, key)` as its consumer.
Call account/read with refreshToken false on the selected peer. Require
the existing ChatGPT type and email checks, nonblank userId plus
workspaceRouting.chatgptAccountId, and valid planType, backendOrigin and
accountRoutingOverride. Refuse absent, malformed or ambiguous data. Never
recover identity from a local credential file or email. Recheck on the same
peer immediately before turn submission and publication. Preserve all
existing header and actual thread checks. An account change mid-attempt
blocks that attempt. A new launch selects its own combination.

Use an OS-user private key and domain-separated HMAC-SHA256 over canonical
UTF-8 JSON arrays for identifiers and authentication. The combination is
[CLI version, userId, chatgptAccountId, exact model]. Neither provider plugin,
checkout, branch nor ledger enters that key. Bind a result to canonical binary
identity and content, consumed protocol facts, plan and routing attributes,
and a digest of the effective policy (decision constraints, feature and server
restrictions, read-only sandbox, prompt and proof schema). Hash the actual
inputs, exclude packaging version. Recheck binary stability around launch.
Incompatible bindings invalidate the entry. Protocol failure blocks without
spending a turn. A checkout refusal cannot discard another checkout's evidence.

For a candidate start a restricted work thread and compare its three sorted
inventory digests against **all** compatible variants before dispatch.
Recheck actual model, provider, read-only sandbox, network, disabled tools,
MCP pages, branch and native session. Only a match permits reuse. A new safe
inventory takes §6.5. Do not infer inventory from a branch name.

### 6.3 Private evidence and publication (F3, F5)

Keep the new private functions in the shared controller so both installed
providers use one format and no additional import path. Use
`read_qualification(body, combination, *, key)` → verified immutable record
or absent, `select_qualification(body, combination, facts, *, key)` → reuse decision, and
`publish_qualification(root, record, proof, *, key, generation)` → committed
generation or refusal. Each audited consumer calls its reader directly once before branching.
The body is the bounded byte payload selected by the authenticated head.
A success variant has the following shape.

```json
{"version":1,"combination":"<64hex>","generation":1,"binding":"<64hex>","producer":null,"variants":[{"flags":"<64hex>","registrations":"<64hex>","capabilities":"<64hex>","proof":"<64hex>","observations":1}],"tag":"<64hex>"}
```

The controller uses a fixed private directory under the OS account's home,
`.devtools/qualification-v1`, independent of cwd, project config, plugin
version and caller environment. Reject locations in a worktree or aliased
with state or traces. Private directory 0700, regular files 0600, same UID,
no symlinks or shared inodes. Validate ancestors and use relative operations
on a pinned directory handle. Create one random 32-byte key exclusively under
an initialization lock. Missing key with existing data is corruption.
Use per-combination lock and data files named by keyed digests. Authenticate
canonical sorted compact JSON excluding tag with a distinct domain. Verify
before use with the standard library's constant-time comparison. Reject
duplicate keys, unknown fields, wrong types, nonpositive counts, duplicate
inventories, invalid tags and unsupported revisions. Bound reads to 1 MiB.
Stop safely on overflow. Keep raw identities, prompts, paths, rollout data,
permissions and budget out of this store.

Use a durable authenticated head per combination naming the current generation
and immutable record digest. Write and sync the record, atomically replace
and sync the head, then retire obsolete data. An orphan cannot constitute a
hit. A missing referenced record or replay against a newer head blocks use.
This protects against interrupted writes and accidental substitution.
A malicious same-user process or restoration of the entire private directory
is outside the local trust boundary.

1. Persist discovery under the local lock, release it, then acquire the
   combination lock within the remaining deadline. Recheck the ledger and
   account. If both locks are needed, take combination then ledger. Never
   wait for the combination while holding a ledger. Waiters retain their
   single pending startup, recheck after wakeup and have no retry on timeout.
2. On production, atomically replace null producer with an authenticated
   opaque reservation binding before the no-edit dispatch. Hold exclusive
   production through settlement. Limit the lock around a normal work hit
   to validation and actual dispatch. Recheck generation under lock at
   turn/start. A stale generation refuses that launch. Never hold a lock
   while asking the owner for additional authority.
3. Publish only the matching generation after a completed no-edit turn with
   matching server, session, native header, exact model and turn, positive
   observed usage, zero issues, no write and durable local ledger/journal
   agreement. Bind the proof digest to the originating reservation and
   observation. Clear the marker in the same atomic publication. A known
   failure withholds success. An indeterminate attempt keeps the marker.
4. Reconcile a stranded marker only against the original local reservation.
   Require private settlement and the original proof, including the recorded
   identity recheck, before completing publication once. A proven unsuccessful
   attempt permits a newly authorized attempt after reconciliation. If proof
   is unavailable, hold and identify the required recovery. Never silently
   steal a producer lock or qualify through another ledger.

### 6.4 Clear and diagnostics (F3)

Provide `clear_qualification(route, supervisor)` in the installed module.
Require a trusted host callback `authorize_clear(route, stage)` returning
exactly true at `discovery` and again at `clear-qualification`. Use a new
accounted discovery with stage `clear` to identify the current combination.
Recheck account and route before clearing. Never accept a caller-supplied
key. Start no turn and charge one startup (one turn-cap slot on combined
caps). No implementation or edit grant is needed.
Clear under the combination lock advances the generation, commits an empty
variant set and returns `{"status":"cleared"}`. An unresolved producer blocks
clear. A clear racing dispatch orders before or after it. Preserve a dispatched
turn's charges, journals and completed proof. Never clear other combinations.

Report to the host via `qualification_status(outcome, reason)` with outcomes
`performed`, `reused`, `invalidated`, `blocked` and allowlisted reasons
`first-use`, `match`, `cleared`, `binding`, `identity`, `inventory`, `authority`,
`capacity`, `evidence`, `pending`, `timeout` or `checkout`. The host maps
reasons to fixed advice. Preserve the existing completed return object
`{"status":"completed"}` and typed Blocked refusals. Keep diagnostics visible
through advance's generic exception handling. Never interpolate raw exceptions,
identifiers, hashes, paths, features or private settings. A reporting failure
must never permit work or repeat a settled turn.

### 6.5 Drift, workers and work proof (F1, F4, F10)

Only changed safe effective inventory can spend #197's exception. Preserve the
refused work digest, route and changed categories through restart. Require
max_startups, three slots including the refusal, separate requalification
authority and cost plus remaining work allowance. After acquiring the key
recheck for an already published matching variant. Otherwise run exactly
one authorized no-edit requalification against the observed target, charge
startup capacity and qualification cost, retain the old variant and retry
only the pinned work. Stop on repeated drift, changed identity or exhausted
limits. A local gap always wins over a hit. Recovery continues to require
its original unit and proof.

For a v2 hit retain the local prefix immediately **before** the held work
reservation. After qualification refresh that prefix before reserving work.
`_measured_proof(route, work, project, before, result)` must verify the exact
prefix plus one matching new completed row, unique session, reservation,
journal run and issue-free observed coverage. Preserve fresh measured entry,
current authorization and parent, checkout and branch rechecks at each edit.
No shared record can satisfy review, recovery, attestation or completion.

In `skills/milestone/process-roadmap/scripts/worker.py` adapt both Supervisor
and PhaseSupervisor. Split read-only reconciliation from prepare_inputs.
Keep `reconcile(self, unit)` free of input creation on prospective admission.
Add `prepare_authorized(self, unit)` after discovery permits progress and
before host preparation. Call it through the installed adapter only. Preserve
ticket, ownership, transfer and receipt checks. Forward preview_work without preparing inputs or borrowing a slot. Accept
work-intent and discovery without work or file effects. Permit qualification only for the
exact empty-file unit. Require current controller and capture authority,
reserve each applicable host debit once per distinct attempt and action,
and retain partial debit failures. Extend `controller_capacity(self)` and
`work(self, unit, stage)` to recognize only this walk's held reservation.
Keep the worker's before/after evidence check independent of qualification.
A partial or missing grant holds. No automatic expansion of signed grants.

### 6.6 Delivery and pin sites (F8–F9)

Update skills/coders/SKILL.md (supervisor, budget and Desktop blocks),
skills/milestone/process-milestone/SKILL.md, skills/phase/process-phase/SKILL.md
and skills/milestone/process-roadmap/references/dispatch.md. Replace the
mandatory preliminary drive with advance. Show authority, work-only reuse,
scoped clear, unavailable identity, controlled manual fallback and drift.
Align docs/{coders,token-accounting,milestone,phase}.html and the SUPPORT
checks in tests/test_usage_journey.py. Recount affected literals at execution.

Extend `Probes.usage_controller(self, path)` in devtools/plugin_parity.py
with isolated measured success and refusal. Review devtools/plugin_inventory.json,
tests/fixtures/plugin-parity/{cells,documents}.json, the 0.179.0 protocol
fixture and devtools/ci_local.sh runner, input hashes and asserted summary.
Regenerate changed pins from actual reviewed files. Obtain separate approval
for any new exclusion digest. Never copy prior scope approvals. Rebuild via
devtools/release_plugins.py bump and regenerate .devtools/components with
the project plugin reader. Preserve independent negative controls.

### 6.7 Measured premises

The [casebook](phase-1-corpus/README.md) records the commands and baseline
boundary. Live availability is deliberately outside the dependency list.
Missing runtime fields take C2 even when the schema admits them.

dvt-premises {"claims":{"schema":{"kind":"measured","statement":"Both saved account responses allow absent or null user and routing identities. The routing object requires a string chatgptAccountId.","input":{"revision":"6b2e6d10d1a1eb844d97d38b2d6c21c9fad86c12"},"command":"python3 -c 'import json,sys\nfor path in sys.argv[1:]:\n a=json.load(open(path))[\"documents\"][\"v2/GetAccountResponse.json\"]\n p=a[\"properties\"]\n w=a[\"definitions\"][\"WorkspaceRouting\"]\n print(path.split(\"/\")[-1], sorted(a[\"required\"]), p[\"userId\"][\"type\"], p[\"workspaceRouting\"][\"anyOf\"], w[\"properties\"][\"chatgptAccountId\"][\"type\"], \"chatgptAccountId\" in w[\"required\"])' tests/fixtures/codex-protocol/{0.177.4,0.179.0}.json","observation":"schema","expected":"0.177.4.json ['requiresOpenaiAuth'] ['string', 'null'] [{'$ref': '#/definitions/WorkspaceRouting'}, {'type': 'null'}] string True\n0.179.0.json ['requiresOpenaiAuth'] ['string', 'null'] [{'$ref': '#/definitions/WorkspaceRouting'}, {'type': 'null'}] string True\n"},"baseline":{"kind":"measured","statement":"The installed example, admission refusals, route binding, drift recovery and truncated ledger controls complete at phase entry.","input":{"revision":"6b2e6d10d1a1eb844d97d38b2d6c21c9fad86c12"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_desktop_route_guide_example tests/test_usage_progress.py::test_progress_admission_before_any_effect tests/test_usage_progress.py::test_desktop_preflight_retry tests/test_usage_controller.py::test_t05_route_bound_qualification tests/test_usage_controller.py::test_truncated_ledger_cannot_reset_cap","observation":"baseline","expected":"...........................                                              [100%]\n27 passed in 33.03s\n"},"live":{"kind":"assumption","statement":"A particular signed-in server might supply both identifiers. Admission must handle either result."}},"depends":["schema","baseline"]}
dvt-observations {"schema":{"claim":"schema","statement":"Both saved account responses allow absent or null user and routing identities. The routing object requires a string chatgptAccountId.","input":{"revision":"6b2e6d10d1a1eb844d97d38b2d6c21c9fad86c12"},"command":"python3 -c 'import json,sys\nfor path in sys.argv[1:]:\n a=json.load(open(path))[\"documents\"][\"v2/GetAccountResponse.json\"]\n p=a[\"properties\"]\n w=a[\"definitions\"][\"WorkspaceRouting\"]\n print(path.split(\"/\")[-1], sorted(a[\"required\"]), p[\"userId\"][\"type\"], p[\"workspaceRouting\"][\"anyOf\"], w[\"properties\"][\"chatgptAccountId\"][\"type\"], \"chatgptAccountId\" in w[\"required\"])' tests/fixtures/codex-protocol/{0.177.4,0.179.0}.json","actual":"0.177.4.json ['requiresOpenaiAuth'] ['string', 'null'] [{'$ref': '#/definitions/WorkspaceRouting'}, {'type': 'null'}] string True\n0.179.0.json ['requiresOpenaiAuth'] ['string', 'null'] [{'$ref': '#/definitions/WorkspaceRouting'}, {'type': 'null'}] string True\n","authorized":true,"artifact":{"path":".planning/milestones/codex-qualification-reuse/notes/phase-1-corpus/account-schema.txt","sha256":"d933dec61a0316efad1a17f9216da10ac5576c21ec193b6f7dc3ebb3d5efa036"}},"baseline":{"claim":"baseline","statement":"The installed example, admission refusals, route binding, drift recovery and truncated ledger controls complete at phase entry.","input":{"revision":"6b2e6d10d1a1eb844d97d38b2d6c21c9fad86c12"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_desktop_route_guide_example tests/test_usage_progress.py::test_progress_admission_before_any_effect tests/test_usage_progress.py::test_desktop_preflight_retry tests/test_usage_controller.py::test_t05_route_bound_qualification tests/test_usage_controller.py::test_truncated_ledger_cannot_reset_cap","actual":"...........................                                              [100%]\n27 passed in 33.03s\n","authorized":true,"artifact":{"path":".planning/milestones/codex-qualification-reuse/notes/phase-1-corpus/baseline.txt","sha256":"eed0fca36f61f6cec47538d3c0198c190af52a4ee6dc9a2a3437ae4e16e5006d"}}}

## 7. Decisions

Each proposal implements the approved plan. All phase rulings remain open.
Story IDs below refer to the casebook.

| ID | Proposed ruling | Cost of the alternative | Owner |
|---|---|---|---|
| D1 | Use a single convertible v2 reservation and one peer through admission. Charge B2/D1 refusals under the original cap rules. | Separate discovery consumes B's sole startup. A free probe loses spend evidence. | Open |
| D2 | Use the private authenticated store, scoped generation clear and explicit host notification. Preserve v1 in place. | Promotion would trust unverifiable rows. Whole-store clear discards unrelated measurements. | Open |
| D3 | Serialize by combination. Require origin reconciliation on uncertain production. | Automatic timeout takeover can duplicate a paid turn. The safer choice can block if the original ledger is lost. | Open |
| D4 | Require both identifiers and the existing account checks. Refuse ambiguous clients with manual guidance. | Email-only fallback can conflate workspaces. Some signed-in clients may need manual qualification. | Open |
| D5 | Retain multiple compatible inventories and one bounded #197 retry. | A single slot makes alternating checkouts pay repeatedly. Unbounded retries lose the spending ceiling. | Open |
| D6 | Require prospective authority and defer materialization. Keep exact work approval and independent proof. | Hosts lacking these stages must update or remain on the manual route. Starting effects early breaks D1's refusal case. | Open |
| D7 | Select both modeled decisions, paired delivery and the focused gates below. Preserve #256's protocol model and private probe policy. | Expanding the earlier protocol redesign would require separate scope and new model evidence. | Open |

## 8. Tests and verification selection

The following rows quote the [plan's §9](codex-qualification-reuse-plan.md).
Use the [independent results](phase-1-corpus/expected.json) committed at
5d031e43. Each node in tests/test_usage_progress.py must execute under both
installed providers with no skips. Every positive and refusal assertion must
exit 0. A refused action must also produce its specified exception or exit.

| Requirement | Approved verification story | Test and cases |
|---|---|---|
| O1 | O1 runs the Desktop example twice with stable inventory across processes and branches. Require A's qualification and work, B's work only, three distinct native sessions and exact startup and turn counts with and without max_startups. | test_qualification_reuse, A1–A3 |
| O2 | O2 races processes, times out a waiter, interrupts discovery and publication, corrupts a record and clears before and after dispatch. Assert §2 charges, one producer, no partial hits, fresh qualification after clear, preserved completions and legacy isolation. | test_qualification_concurrency, B1–B7 |
| O3 | O3 varies version, model, user and workspace independently at fixed email. Require a distinct match or new qualification. Missing identity blocks. Exercise binary and policy changes, packaging-only reuse across providers, reordered inventory, A→B→A variants with one recovery then reuse, insufficient startups, restart, repeated drift and unsafe sandbox. | test_qualification_identity, C1–C5 |
| O4 | O4 covers missing authority or capacity, checkout changes during dispatch, exhausted state and pending recovery. A work-only miss incurs one discovery refusal with zero host effects or dispatched turns. Failed admission launches nothing. Require fresh proof for each completion. | test_qualification_authority, D1–D4 |
| O5 | O5 checks redacted diagnostics, clear and passive inspection. Require measured success and refusal in parity and exercise roadmap and milestone consumers. Distinguish synthetic observations from live runs. | test_qualification_status, E1–E2 |

Use independent processes, isolated private roots and deterministic barriers.
Record actual call order, turn/start counts, journal and ledger deltas, host
effects, writes and redacted diagnostics. Vary each malformed field separately.
Interrupt before and after each durable boundary. Check exact-cap equality,
one slot short, time expiry, duplicate identities, active denials, unsafe
storage, invalid heads, overflow and notification failures. Challenge the
reader with a fabricated success and the observer with an omitted event.
Require these controls to detect the wrong result before trusting the harness.

### Verification ledger

Run only on beast-3. Each run row selects the corresponding command lines
below, in order, with expected exit 0. Rerun on changed inputs or repairs.
The released plugin root is P. Stage checks use the proposed index. Range
checks use committed history with origin/main available.

| Obligation | Selection | Inputs, justification and invalidation |
|---|---|---|
| O1–O5 | run O1–O5 | Real installed entry, synthetic peer, approved corpus. Rerun on any identity, accounting, installation or status change. |
| O2–O4 | run controller | Manual compatibility, native proof, reservation and drift. Rerun after controller, capture or protocol changes. |
| O1–O5 | run consumers, workers | Guides, supervisor transitions and both adapters. Dispatch helper cases are collected by test_process_roadmap.py. Exercise fresh state and grant refusal in a new test_dispatch_qualification_reuse there. |
| O5 | run paired, release, build, parity | Runner, manifests, both plugin trees and site copies. Detect missing or weakened provider behavior and stale release pins. |
| O1–O4 | run accountReader, storeReader, model | Typed reader flow and original, changed and bypassed outcomes. Repeat on reader, model, generated bindings or fixture changes. |
| O1–O5 | run index, changed, staged, reach, range | All changed sources, index, original reach anchor, generated outputs and merge base. Re-evaluate at integration. |
| Broader historical or full suites | cadence only | Separate owner-selected run required. No inherited green result or full replay is claimed. Monitor required PR checks when applicable. |

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_concurrency
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_identity
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_authority
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_status
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_dispatch_qualification_reuse tests/test_process_roadmap.py::test_dispatch_inputs tests/test_process_roadmap.py::test_dispatch_authority tests/test_dispatch_delivery.py::test_isolated_dispatch
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'controller or progress or opposite_provider'
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py::test_parity_behavior_before_tag
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)
bash devtools/ci_local.sh parity
"$P/bin/dvt-python" "$P/skills/process-phase/scripts/phase_tool.py" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_account --consumer qualification_identity --body-parameter response --format json
"$P/bin/dvt-python" "$P/skills/process-phase/scripts/phase_tool.py" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_qualification --consumer select_qualification --body-parameter body --format json
"$P/bin/dvt-python" "$P/skills/components/scripts/rules_check.py" --root . check --repair-evidence .planning/milestones/codex-qualification-reuse/evidence/phase-1/repair.json --format json
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state .planning/milestones/codex-qualification-reuse/notes/reach-start.json
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
```

Keep the plan's slow parity command, trigger and reason. Retain the pinned
GND recovery, validation and conformance commands with actual model paths
and nonempty assertions in the evidence. Run the release status diagnostic
with tags present. Expect exit 1 for a ready untagged bump, separately from
the gates. Refresh reachability dispositions and replays for changed arms.

**Implementability sweep.** The pending reservation closes the account-before-
purpose gap. A nonmutating preview is required before input materialization.
The host may still refuse exact work later. A candidate can be checked on
the actual restricted thread before a work turn. A stale candidate cannot
authorize a write. Directly test a standalone clear with and without a separate startup cap.
The combination lock orders clear and dispatch without
a ledger-held wait. The admitted peer can expire during preparation, which
must refuse within the same deadline. Tests can inject this condition before
submission. The offline example requires no access to a live account.

## 9. Out of scope

No synchronization between machines, Claude qualification changes, automatic
upgrade, import of old observations, expanded work permissions, reset of
spending limits or live pilot. No generalized probe directory policy or
further decomposition of the #256 contracts. No release tag or publication.

## 10. Size

dvt-estimate {"source":[1050,2050],"tests":[750,1350],"fixtures":[100,500],"generated":[1550,3400]}

Estimated added lines against 6b2e6d10 using phase_tool cost categories.

| Path or group | Low | High |
|---|---:|---:|
| usage_controller.py including policy bindings, admission, ledger and store | 600 | 950 |
| process-roadmap/scripts/worker.py | 70 | 150 |
| devtools/plugin_parity.py and ci_local.sh | 100 | 200 |
| Skills, docs, inventory and other source metadata | 80 | 150 |
| Component and reach evidence counted under source | 200 | 600 |
| test_usage_progress.py and test_usage_controller.py | 500 | 850 |
| Roadmap, installed parity, guide and review regressions | 250 | 500 |
| tests/fixtures including paired cases and documents | 100 | 500 |
| Generated plugins and manifests classified as generated | 1,550 | 3,400 |

The two installed copies dominate generated lines. Keep planning evidence
separate. Count imported work separately against any integrated parent and
also preserve the original comparison. Report generated inventory counted
under source explicitly. Reserve room for review regressions in the test
range. Record overruns above twice a positive upper estimate as open questions.
These ranges confer no spending authority.

## 11. Approval instrument

Propose corpus-first approval. Read the [21 stories](phase-1-corpus/README.md)
before the [answer key](phase-1-corpus/expected.json). The owner rules on
those bytes, D1–D7, the verification scope and estimates, and whether to run
an optional independent spec review. The approved plan review is exhausted.

Before implementation require a separate go-ahead and working private capture
for the authorized driver in this exact checkout. Verify fresh entry before
edits and observed completion on the same run. Hold on a gap for an explicit
owner ruling. Phase completion requires the focused results, independent
diff review, findings dispositions, refactoring review and phase record.
