# Phase 3 — Preserve pending outcomes through close

## 2. Provenance

Plan amendment 005-plan.md at db03e422, the earlier plan at b609c99a, ruling 002-plan.md, records 003-phase-1.md and 004-phase-2.md and the original request in #323 govern this phase. The owner delegated phase work including repairs under auto=true. No change to the requested scope is delegated.

## 3. Obligations

| Source | Obligation | Delegated decision |
|---|---|---|
| #323 criteria 3 and 4, plan §§0–4 | continuity | Require a separate owner ruling for each change and prove remaining work in both workflows. |
| 003-phase-1.md and the two approval rounds | Authority | Preserve historical anchors and readable clauses, check delegated groups, share readers and reconcile observations. |
| 004-phase-2.md | Evidence | Retain the execution requirement for every remaining outcome and resolve phase-2-r4 F1 for missing or transferred phase branches. |
| Plan §§5–10 | Delivery | Check both packages, guidance and compatibility. Retain the cost question for close. |

## 4. Standing rules

- A script change comes with a test. Exercise cases 1–5 and the installed consumer.
- The plugins are rebuilt, and released under a new version. Use 0.3.22 for this local candidate because the installed release advanced to 0.3.21, regenerate both copies and verify before recording. Publication remains separate.
- A wording change says what prompted it. Explain the simulation in #323.
- Shared skills stay general. Only overlap requests require concurrency.
- Both agents read the same file. Exercise both packages and both public workflows.
- Captures on the site are real output. No new capture.
- The page that describes it is updated too. Update docs/milestone.html and docs/phase.html.


Preserve PR #333 and verify the 2026-12-30 owner amendment through a separate focused end-to-end case invoked by test_scope_at_close. Use real installed intake, review and native phase commands and verified close. Supply only offline responses to reviewer clients. Count and bound every interaction including stalled waits. Prove that rejection, correction and renewed verification require no extra owner input within the grant. Require current proof throughout. Never treat auto intake as authority to change scope.

Wire the same offline check for both providers into automatic macOS Phase checks and exact-candidate release validation. Verify the workflow, runner, checksums and failing controls on beast-3. A missing, skipped or stalled scenario cannot count as success. Keep the full suite manual. Leave hosting and publication untouched.

## 5. Goal

An owner can see every requested outcome at close, with evidence or a specific change the owner authorized. A reviewer cannot waive the request.

## 6. Design

dvt-obligation {"id":"coverage-replay","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"evidence-replay","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"continuity","producer":"phase-3","consumer":"phase-3"}
dvt-obligation {"id":"installed-scope","producer":"phase-3","consumer":"phase-3"}

dvt-obligation {"id":"auto-close","producer":"phase-3","consumer":"phase-3"}

dvt-obligation {"id":"standing-check","producer":"phase-3","consumer":"phase-3"}

dvt-proof {"version":1,"rows":[{"id":"coverage-replay","phase":"phase-3","kind":"live-effect","path":"skills/phase/process-phase/scripts/phase_tool.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"evidence-replay","phase":"phase-3","kind":"live-effect","path":"skills/phase/process-phase/scripts/phase_verification.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"continuity","phase":"phase-3","kind":"live-effect","path":"skills/phase/process-phase/scripts/milestone_state.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"installed-scope","phase":"phase-3","kind":"live-effect","path":"skills/phase/process-phase/scripts/phase_tool.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"auto-close","phase":"phase-3","kind":"live-effect","path":"skills/milestone/process-phase/SKILL.md","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]},{"id":"standing-check","phase":"phase-3","kind":"live-effect","path":"devtools/release_plugins.py","requirement":"continuity","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close","observations":["effect","outputs"]}]}

For each effect invoke the installed gate, check its actual exit and output, then read back the committed or unchanged state and compare with the expected decision. Keep the original live workers and serial controls.

Adapt phase.state and components.rules. Use Incremental. Extend the shipped prerequisite model with scope_change_valid. Feed the real judge facts for each required transition and matching explicit ruling. Test the public consumer with the decision reversed. Keep unrelated rules unchanged.

Trace approved declarations along first-parent history from original approval or explicit migration. Compare successive approvals, including amendments between checkpoints. For each affected outcome require an unambiguous owner_row in the planning root DECISIONS.md with unique DEC-NNN, objective-change, ID, old and replacement plan digests or roadmap plan-set digests, and descriptions of previous and revised scope. Reject missing, stale, ambiguous, unrelated or reused authority. Preserve the first approved clauses and the intermediate chain on replay. Retain existing approval, evidence and review bindings. Require remaining or revised work to have current proof and results. Gate resume, amendment, completion, historical verification and close, including roadmap completion before any deferral shortcut. Keep completed legacy work readable.

### Observed execution (owner instruction, 2026-12-30)

The owner asked whether the milestone met #323. A run on beast-3 at 7bfe9fb9 submitted simulated comparisons with mode set to live. Both plugins accepted them in both workflows. Honestly labeled simulation and serial work were refused. The owner directed closing this gap before close. This belongs to the evidence outcome replayed here and leaves the plan declaration unchanged.

- `dvt-proof` version 2 adds `entry` to each row. It is the qualified name of the function in `path` that performs the requested work, for example `comparisons`. A wrapper that accepts the operation as an argument is a wrong choice because a substitute can run through it. The reviewer compares the choice with the behavior.
- `phase_tool.py observe --phase NN [--milestone NAME]` is the only action that runs approved commands. Require a clean tested commit and an active approval. Run each distinct approved command once without a shell. Bound its time. Print a witness and write nothing into the project.
- The witness is a delivered Python module loaded into the command's Python processes. It records each completed call whose code belongs to the committed `path` and `entry`, with start and finish on `monotonic_ns`, process and thread. Include threads, child processes and coroutines from first entry to final completion. An exception is not a completed call.
- `objective-results.json` version 2 carries the witness. For live overlap require one distinct witnessed call inside each item's interval, and compute positive overlap from the witnessed calls. For a permitted dependency require the witnessed calls in producer then consumer order. For a live effect require a completed witnessed call. Judge this as the observation `execution` through the existing `evidence_sufficient` rule.
- Missing, stale or empty witness evidence, an unsupported runtime and an entry absent from `path` leave the outcome pending with the entry and remedy named. Never fall back to the `mode` label.
- Require version 2 for new approvals and live checks. Replay committed version 1 history on its original protocol. A version 1 active approval needs a renewed proof before evidence.
- Status, check, attest, complete and replay never execute project commands.

Limits. A committed witness can still be edited by hand, and a stub called inside the named entry still counts as a call to it. State both in the guide. The independent reviewer checks the entry and can repeat `observe`.

### Round 3 findings

Reproduced on beast-3 in both plugins on 2026-12-30.

- F1 blocking. `Approve all gates through close` and `Delegate all approvals` advanced to plan_approved on manual confirmation. This is the third wording gap of the same kind. Replace vocabulary matching with a closed rule. Every delegated DEC row applies to this phase unless it is a recognized tool marker for another subject or definitely selects only other phases. The control that accepted unrelated delegated prose changes to a refusal naming the row and independent plan review.
- F2 completeness. The guard holds when a checkpoint intervenes. Add the missing control.
- F3 hardening. An approval committed under a refused ruling keeps the phase pending after correction. Keep that receipt in the chain as void. It can never authorize a start. The current receipt still needs full validation.

### Delivery consumers found by the affected suites (2026-12-30)

Focused runs on beast-3 at 447d3bb8, at main c70c1852 and at the parent of c88ed1fd separate these causes.

- The component index names every delivered script in SYNC_SCRIPTS. It refused objective_witness.py as ambiguous_scope in synced copies and stopped phase work there. Add the module to that list and keep the refusal of unknown scripts.
- The entry inventory, own index and paired catalog tests name the delivered modules. Add the new module.
- Since phase 1 of this milestone 23 native review tests start work without objectives and stop before their own assertions. Give them current approvals so that they exercise their original refusals again. Two paired invocation and two startup wording tests expect sentences that later work replaced. Assert the current guarantee.
- The milestone guide links to the roadmap guide's evidence section. That link is broken when only the milestone skills are synced. Use a target that works in the plugin and in both synced workflows.
- Four adoption hook tests in tests/test_sync.py already fail before this milestone with missing_proof. They are outside this phase and stay disclosed.

Three native cases in tests/test_python_safety_workflow.py and one in tests/test_usage_capture.py have the same cause as the 23 review tests. Repair them the same way. The remaining failures in the adoption hook, GSD conversion, round check, rehearsal and automatic reach tests exist at the parent of c88ed1fd. They predate this milestone and stay disclosed.

## 7. Decisions

Use existing owner labels and committed history. The labels do not authenticate the speaker. Never infer consent from automatic approval, a residual, a reviewer, a clarification or a dependency report. Keep errors specific to the outcome and the missing evidence. Keep the owner in control of actual changes. The positive example uses a disposable fixture.

## 8. Tests and verification selection

Lock phase-3-cases.md. Demonstrate a missing check before implementation. Run focused checks only on beast-3, including installed parity and historical controls. Invoke devtools/auto_close.py for both packaged providers through the continuity selector, the existing macOS job and the exact-candidate release gate. Fail on missing cases, skips, timeouts or incomplete close and count all observed requests for input. Bind the runner and fixture hashes. Keep budgets and owner-only changes explicit.

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check","trigger":"After regeneration and at close on beast-3","reason":"Verify generated plugin contents against shared source"}}

Add these cases to the same selector for both plugins and both workflows. Accept a real overlapping run with its witness. Refuse simulated items labeled live, real calls that ran serially inside overlapping reported intervals, a witness from another stage, one call reused for two items, a missing witness and an entry that never ran. Cover threads, a child process and a coroutine in tests/test_objective_witness.py. Reverse the rule in a disposable installation. Add the F1, F2 and F3 cases.

## 9. Out of scope

No production workload changes, new service, general tracing platform or owner scope decisions.

## 10. Size

dvt-estimate {"source":[500,3500],"tests":[260,1300],"fixtures":[4,170],"generated":[900,6500]}

## 11. Approval instrument

Use the five corpus stories with exact negative controls. The observable inputs settle the contract. Retain independent diff review, refactoring review, measurement and native attestation.
