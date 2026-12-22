# Reuse a measured Codex qualification across sessions and branches

Draft for [#264](https://github.com/vasiloglou/dev-tools/issues/264), 2026-12-21. Claude Code requested changes on draft 55aac152, SHA-256 5eccc88d761903f88b266e7b7f5db44684eab4651964166b1b5d54cf5f6e950d. This amendment addresses [F1–F10](reviews/plan-r1/FINDINGS.md) and has no separate review. The plan gate is pending.

**Goal.** A supervisor can start authorized work with a new ledger after a branch switch without paying for another qualification. Close requires O1–O5 in both plugins and the evidence and ruling in §8.

dvt-mvp {"version":1,"outcome":"Start supervised work twice across branches with one measured Codex qualification","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse","expected":"Two independent supervised sessions complete work on two branches with exactly one earlier measured no-edit turn and two separate work charges. Per provider A uses two startups and turns, B one startup and turn.","checkpoint":"First focused comparison within 60 minutes of approved implementation entry"}
dvt-plan-review {"driver":"codex"}
dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"a1daff59c262603a1211ab6d42823b5f515fff92","path":".planning/milestones/codex-usage-compatibility/notes/phase-1-corpus","sha256":"8a7a921e7673b17759fa521027849c6c72ac70c29257efbfacd2319f96a4a985"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse","edges":[],"adoption":{"mode":"incremental","decisions":["codex_qualification_reuse","codex_qualification_publication"],"consumer":"usage_controller.advance","application":"first"}}
dvt-close {"phases":["phase-1"],"questions":["Which launches consumed a measured turn and what evidence was shared?","Which changes invalidate reuse, and which stop the run without affecting a valid result?"],"requirements":{"O1":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse","O2":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_concurrency","O3":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_identity","O4":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_authority","O5":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_status","controller":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py","consumers":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)","index":"uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict","range":"uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"Paired installation verification on beast-3 at phase verification and close","reason":"Both installed providers must enforce the same supervision and diagnostics"}}

## 0. Binding design rules

Apply the seven rules in CONTRIBUTING.md by name in the spec. Follow its paired plugin rule and .devtools/project.md §§ Gates and Standing design rules. Keep shared behavior general, preserve native observations and enforce fresh authority for every effect. A qualification says only that a particular Codex configuration completed a measured no-edit turn.

## 1. Scope, sources and authority

Base `a1daff59c262603a1211ab6d42823b5f515fff92` includes #263 and #265. The installed dvtm 0.2.112 governs this milestone. The base ships 0.2.113. The owner selected the evidence lane and authorized local planning commits and one Claude Code plan review only. No previous capture exception transfers.

| Obligation and source | Observed baseline and proposed change | Owner and gate |
|---|---|---|
| O1 · #264 Problem and acceptance 1–2 | #256's reported 0.179.0 observation exhausted its one-turn allowance. In skills/coders/scripts/usage_controller.py, drive and _Progress.runway require local qualification before work. Adapt coders.controller to perform or reuse it automatically. | phase-1 · O1 |
| O2 · #264 acceptance 1, 5 | Component searches for qualification, ledger and lock found the controller ledger and milestone.grants. Keep the ledger local. Grants authorize effects and cannot certify a measurement. Add private serialized publication and clear. | phase-1 · O2 |
| O3 · #264 acceptance 2–3, #197 | Reuse coders.controller's probe_codex, verified_thread, check_location and bounded drift handling. route_digest includes local state and checkout. Preserve that binding for work. | phase-1 · O3, consumers |
| O4 · #264 acceptance 4 | ledger, _Progress.worker and _measured_proof reconcile capacity, pending work and exact reservations. Protect every boundary including recovery. | phase-1 · O4, controller |
| O5 · #264 acceptance 5–6, CONTRIBUTING.md § Every feature ships in both plugins | Extend status, supervisor instructions and paired examples. Review inventory, cases, gate callers and generated output together. | phase-1 · O5, build, parity, index, range |

Directed reproduction on beast-3 at the base ran test_t05_route_bound_qualification and test_truncated_ledger_cannot_reset_cap in tests/test_usage_controller.py plus test_desktop_preflight_retry in tests/test_usage_progress.py. The 19 cases exited 0. These cover the baseline only.

## 2. Contract proposal and product behavior

Through `advance`, session A qualifies once and implements. Restart on authorized branch B with a fresh work-only ledger. B verifies the same identity and implements directly. Plain `inspect` stays passive.

**Admission and cost (F2, F4).** Before plan, prepare or ready, validate provider, workflow, current checkout and branch, permissions, protocol, executable, local limits and recovery state. Refuse failed admission without launch or host effects. Preserve completed resumes without discovery. Require explicit authority for identity discovery and prospective work. Initialize a fresh private ledger only on admission. Reserve one startup durably before connecting. Choose a versioned pending reservation over a separate discovery launch, which would exhaust B's only turn. Bind the route, unit, deadline and reservation id. No journal or dispatch is legal while pending. Extend reconciliation, capacity, settlement and resume readers together. Keep pending state out of latest journal and retry selection. Block a second reservation until resolved.

Use that connection for account/read and the selected attempt. Convert the reservation exactly once to its normal purpose, charge and journal before thread creation. On a hit reserve work. On a miss require separate no-edit authority and room for both launches, turns, cost and time before either dispatch or host effects. Explain a refusal. Keep all original deadlines. Count proven pre-dispatch refusals as startup-only under approved max_startups, otherwise charge a turn. Uncertain discovery retains a conservative charge and blocks progress until private settlement proves its outcome. Never refund or synthesize a run. Refresh the work proof baseline after qualification and verify the exact fresh implementation reservation even when admission reserved it earlier.

**Identity and scope (F6, F7).** Both installed providers share one controller-owned private store per OS user on this machine outside projects. Key by exact version, model and locally keyed digest of the signed-in ChatGPT userId and workspaceRouting.chatgptAccountId. Require both nonempty plus the existing account checks. Both saved protocol exports allow missing identifiers. Block automatic reuse and publication if ambiguous and explain the manual route. Email alone cannot select a result. Treat plan type and routing changes as compatibility changes. Confirm the same account before dispatch and publication. Verify actual thread version, model, provider, checkout, session, read-only sandbox, network restrictions and inventory on each launch. Refuse disagreement.

Bind the approved binary identity and content, exported protocol and a canonical digest of qualification policy (feature restrictions, server controls, contracts, decisions, sandbox, prompt and evidence schema). Changes invalidate incompatible evidence. A packaging bump alone preserves it. Keep keyed identity, bindings, generation, category digests and authenticated measurement summary. Exclude plaintext identifiers, prompts, traces, paths, grants and costs. Keep legacy ledger data private and separate.

**Publication and clear (F3, F5).** Acquire the combination lock after discovery with no ledger lock held. Recheck pending state and authorization after waiting. Nest only key then ledger, never wait for a key under a ledger lock. Bound waits by the original deadline. A timed-out waiter records one pre-dispatch refusal under the rule above. Persist a producer marker before a qualification turn. Hold exclusive production through durable reconciliation and atomic publication. Waiters reread the result and pay only for their own work on a hit.

Qualification uses empty files and no write tool. Require successful completion, matching native session, positive usage observations, zero issues and reconciled journal and ledger. An interrupted producer blocks the combination across ledgers until the originating reservation is reconciled. Recover verified publication once or release a proven failure for a newly authorized attempt. Neither clear nor another ledger can erase uncertainty.

Explicit supervisor clear under the same lock advances a durable generation and retires all variants of the selected combination. Revalidate generation at dispatch under lock. Clear cancels unused proofs and preserves completed evidence. New supervised ledgers always consult the store. Existing legacy ledgers finish only on their original local terms. Explicit manual drive neither consumes nor publishes shared results. Never import old rows, move a ledger between branches or let a shared hit override local gaps, recovery, exhausted grants or file checks.

**Configuration (F1).** Retain distinct verified variants under a combination using sorted digests of effective flags, registrations and capabilities. A branch switch alone costs no qualification. On a new safe inventory with an existing baseline, refuse work before dispatch and name the changed categories. Preserve #197's single authorized retry bound to that work across restart. Require max_startups and three available startups counting the refusal, measured requalification and retry, plus approved spend. Otherwise stop. Serialize the recovery and recheck for concurrent publication before spending. Repeated drift stops. A return to an already measured variant reuses it. Unsafe settings, account mismatch, missing native evidence and protocol failure never trigger drift recovery.

## 3. Dependencies and artifact homes

One core phase keeps both decisions with their first mandatory consumer. Incremental adoption from .devtools/gnd-adoption.json. Recover the affected behavior in the existing controller first. The immutable #256 corpus supplies protocol examples only. Before consumer changes, model reuse and publication against independent expected transitions in notes/phase-1-corpus, with the model and replay evidence under this milestone. Add branch, concurrency and failure examples separately from the inherited input. Exercise a bypass and restore the original refusal to show the checks discriminate. No upstream phase or live credential is required for the demonstration.

## 4. Phases and criteria

### Phase 1

Deliver O1 first, then O2–O5 with the same supervised path, both installations and documentation. Keep the #256 protocol checks intact. Resolve its [F6 carryover](../../codex-usage-compatibility/notes/close-question-sweep.md) before the spec gate.

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

## 5. Documentation and compatibility

Update skills/coders/SKILL.md including the executable Desktop example, both workflow guides, affected docs pages and real examples for first use, work-only reuse, missing capacity, drift, invalidation and explicit clear. Call advance directly without a preceding manual drive. Preserve unmeasured and manual callers. Surface performed, reused, invalidated or blocked with a safe reason and next action through the supervisor, including when advance wraps a refusal. Review both harnesses, devtools/plugin_inventory.json and tests/fixtures/plugin-parity with both transitional maps empty. Extend devtools/plugin_parity.py for measured success and refusal, review the cells and refresh affected devtools/ci_local.sh pins and summary with any required scope approval. Bump and rebuild through devtools/release_plugins.py. Keep the release tag separate.

## 6. Risks and controls

Reject unsafe ownership, links, permissions, corrupt records and unverifiable provenance. Stop with recovery instructions. Check generation and live authority at the point of use. Revalidate branch, session, edit scope and authority before edits and replacements.

## 7. Out of scope

No cross-machine sync, Claude qualification changes, live paid pilot, broader file access, budget reset, automatic upgrade or import of old observations. No diagnosis of the two historical #197 refusals without evidence.

## 8. Execution, approval and review

Commit the draft, obtain one independent local Claude Code 2.1.354 review through review_tool.py and record reproduced findings before repair. Leave beast-3 on 2.1.353 by owner choice. Plan ruling precedes spec and estimates. Freeze the comparison base and separate generated inventory, imported work and review regressions as learned from #256. Require a separate spec ruling, capture decision and implementation authority. Record focused verification, independent diff review, refactoring review and phase evidence. Close requires independent review, reruns, a question sweep and owner ruling.

## 9. Verification story

O1–O5 are proposed focused tests on beast-3 using the installed desktop_route fixture, fake App Server and isolated private roots. Require each named node in both installations with no skips. Count requests, writes, observations and ledger deltas against independent expectations.

- O1 runs the Desktop example twice with stable inventory across processes and branches. Require A's qualification and work, B's work only, three distinct native sessions and exact startup and turn counts with and without max_startups.
- O2 races processes, times out a waiter, interrupts discovery and publication, corrupts a record and clears before and after dispatch. Assert §2 charges, one producer, no partial hits, fresh qualification after clear, preserved completions and legacy isolation.
- O3 varies version, model, user and workspace independently at fixed email. Require a distinct match or new qualification. Missing identity blocks. Exercise binary and policy changes, packaging-only reuse across providers, reordered inventory, A→B→A variants with one recovery then reuse, insufficient startups, restart, repeated drift and unsafe sandbox.
- O4 covers missing authority or capacity, checkout changes during dispatch, exhausted state and pending recovery. A work-only miss incurs one discovery refusal with zero host effects or dispatched turns. Failed admission launches nothing. Require fresh proof for each completion.
- O5 checks redacted diagnostics, clear and passive inspection. Require measured success and refusal in parity and exercise roadmap and milestone consumers. Distinguish synthetic observations from live runs.

## 10. Owner decisions and open questions

Propose one phase and local per-user reuse across independently authorized checkouts on this machine. Prefer explicit per-combination clear over deleting a whole account's results. Retain the three #256 protocol decisions and private probe directory for this milestone. Defer broader contract decomposition and directory generalization to the next protocol redesign under the owner. Confirm the incremental decisions, first consumer and corpus above. One supervised call tests identity, serialization and accounting together (F10). The spec must show how to hold the admitted connection across preparation, settle pending state and preserve the exact work proof. The saved schema cannot establish which identifiers a live client supplies. No live reuse claim follows from offline gates. If a supported client lacks reliable identity, return to the owner before relaxing the rule.
