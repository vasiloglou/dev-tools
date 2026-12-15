# Phase 5 — Promote a reduced discrepancy into a locked regression

Owner-decided (2026-12-14, delegated under auto=true). Await measured entry before implementation.

## 2. Provenance

Plan §§0–10, 001-plan.md, records 002–005 and auto-intake.md through f263dcee. Plan-r1 F2–F6 require independent evidence and separate outcomes. Phase-4-r2 approved the diff through 634abafe (brief SHA-256 f6142c87bd8b0856e1a630161edf79d72f18617d8283fffdd91e62707fdb2e60). That review excludes this spec. The owner override in 002 still governs the missing native dependency receipt.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §§1, 4 C5, 9 and record 005 | Propose a stable test of a real failure naming source trial, rule, expected answer and replay. Demonstrate red on the faulty subject and green on the reference | D1, T1–T3 |
| §4 r1, records 003–005 and plan-r1 F2, F5 | Bind original manifest, generator, adapter, replay and expectation. Preserve transformations and the independent label. Keep the original evidence | D2, T1–T4 |
| specify.md, phase.state check_testlock and §4 C5 | Normal initial approval, exact fixture inventory, changed label or helper exits 1, no silent lock amendment | D3, T3–T5 |
| §§0, 2–4 and plan-r1 F3, F4, F6 | Preserve prior exits, incomplete evidence, coverage, legacy projects, trial roles and independent scope limits | D4, T2, T6 |
| §§5–8, CONTRIBUTING.md and intake | Public fictional inputs only, no added spend, existing GND only, both plugins and synced clients, documentation and pin sites, Gemini review | T1, T6–T7, §11 |
| §10 and 002 | Scope import belongs to C6. Carry native replay to close | §9 |

## 4. Standing rules

- Independent expectations. T1–T3 use the split key, including an opposite control. Never copy an observed answer into the oracle.
- Visible limits. T2 and T6 retain the inadequate verdict and reject incomplete replay credit.
- Reproducibility. T1 and T4 bind provenance, input and expected decision to locked bytes.
- Compatibility. T5–T6 retain legacy acceptance and paid, advisory and required trial behavior.
- A script change comes with a test. T1–T6 cover the reader and example. T7 exercises the parity runner and its pins.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump locally and build_plugins.py --check. Publication remains with the owner.
- A wording change says what prompted it. Two failures reduced to identical facts. Explain why the source identities still matter.
- Shared skills stay general. Keep the branch policy and subject selection in the fictional example.
- Both agents read the same file. Exercise both relocated sync paths and installed deliveries in T6–T7.
- Captures on the site are real output. No new capture selected.
- The page that describes it is updated too. Update docs/phase.html with proposal and approval boundaries.

## 5. Goal

A stable reviewed regression exits 1 against ignore-branch and 0 against the reference on both seeds. check --testlock exits 0 for the approved inventory and 1 after any promoted byte is changed or removed. A proposal alone cannot change an exit, write an approval or confer support.

## 6. Design

| Capability | Component searches and inspected definitions | Decision |
|---|---|---|
| Propose a regression | challenge execution, replay reduction, git grep _challenge_execution and _challenge_manifest | Adapt phase.state validated reduction rows. No second trial reader |
| Protect the replay | testlock, fixture inventory, acceptance fixture, git grep fixture_files, check_testlock and cmd_testlock | Reuse exact inventory and the existing Specify gate. Keep milestone_tests.Acceptance separate from roadmap lock semantics |
| Paired installed checks | installed parity, plugin probe, git grep _execution_probe and _validation_probe | Adapt plugins.parity with a checked regression and tamper case in the installed layouts |

Use skills/phase/process-phase/references/trials.md for proposal semantics and references/specify.md for review and lock order. Link them from templates/PROVE.md. In skills/phase/process-phase/scripts/phase_tool.py add _replay_proposal(*, manifest: dict, execution: dict, variations: dict, reduction: dict) -> dict. Adapt _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> dict and _challenge_manifest(folder, trial, pin=None, *, proposals=None). Keep check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list. Reuse the same validated data in memory. No evidence-supplied code runs.

1. Explicit flat CONTEXT frontmatter challenge_replays: propose selects read-only suggestions in check --prove. Absence preserves existing output. Reject duplicate or invalid settings as configuration issues with exit 1. Preserve existing challenge mode. Check registered local methods, kept unchanged trials, frozen source identities and C2–C4 links first. Stage proposals per trial and expose them only after validation succeeds. An invalid trial cannot supply a proposal or discard an unrelated valid one.
2. Select each completed C3 discrepancy with an agreeing reference observation on that case and a distinct faulty subject. Exclude reference errors, absent reference, unexecuted or matching observations, truncated runs, incomplete reductions and additional C4 observations without a replay. A coverage gap elsewhere does not erase a concrete discrepancy. A zero-deletion replay is valid. Keep separate identities for identical payloads. No arbitrary evidence paths.
3. Emit a notes entry prefixed by the literal text "replay proposal " followed by deterministic compact sorted JSON for each selected pair, ordered by trial, variation ID and subject. Keep earlier diagnostics and exit codes even on CHECK_FAILED. Use raw SHA-256 for linked files and the existing canonical _challenge_digest for values, including the expected decision string. Angle brackets below stand for the actual values. Bind both the C2 dependencies and C3 adapter. Preserve every reduction field inside replay.

    {"version":1,"trial":"EXP-001-trial","seed":17,"manifest_sha256":"<hex>","obligation":"checkout","rule_sha256":"<hex>","dependencies":{"generator":"<hex>","adapter":"<hex>","model":"<hex>","decisions":"<hex>","gnd":"<hex>"},"variations_sha256":"<hex>","adapter_sha256":"<hex>","subjects_sha256":"<hex>","reductions_sha256":"<hex>","expectations_sha256":"<variation expectations file hex>","replay_sha256":"<canonical reduction hex>","expected_sha256":"<canonical decision hex>","replay":{"id":"<variation id>","source":"<source id>","original_input_sha256":"<hex>","transformations":["remove-note","remove-event-0"],"subject":"ignore-branch","expected":"deny","observed":"allow","reduced":{"checkout":10,"desk":1,"events":[["grant",2,7,9]],"local":7}}}

4. Review the proposal against the original trial and independent answer before adoption. Compare the selected JSON to fresh output using the original trusted manifest and dependencies. Never use a digest supplied only by the edited proposal as its own authority. Preserve the original trial. The reviewed fixture is a frozen copy. It does not require the old trial or GND to execute. Reject a changed label even with a recomputed self-digest in the adoption demonstration.
5. In examples/prove-lending provide a hand-authored regression test and instructions for copying it and the reviewed fixture into a disposable project. Use a test function test_checkout_replay() and a fixed local subject selector for the two reviewed implementations. Call checkout(payload, *, ignore_branch=False) with input data only. Fail on an unknown selector. Run the same assertion and identical file bytes on either subject. Keep helper and fixture under lock, leaving the application under test free to change. No generation of test code from trial data.
6. Follow Specify. Trace the rule, reproduce the expected assertion failure and review the contrast, helper, file inventory and limits. Record the initial delegated ruling in the disposable demonstration before testlock --phase 04 --write --fixture tests/fixtures/p04_replay. Use tests/acceptance/p04_replay/ for the test and local helper. Run check --testlock 04 and the identical regression on the reference. A later change needs the existing human-approved DEC and explicit relock. Never relock as part of promotion. No actual adopter lock changes.

## 7. Decisions

| ID | Cost of alternatives | Delegated ruling (o), 2026-12-14 |
|---|---|---|
| D1 | Writing tests from evidence bypasses review. Manual transcription can drop provenance | Offer data only by explicit selection and compare to a fresh read before locking |
| D2 | Deduplicating by payload loses the seed and source. Timing makes repeated proposals unstable | Preserve each exact lineage, omit wall time and select the nonempty reduction for the demonstration |
| D3 | Locking only the test permits silent relabeling. Locking the product prevents a fix | Lock the test, helper and exact fixture inventory with existing approval |
| D4 | Requiring full support hides useful failures. Treating a replay as support erases gaps | Allow verified case-local proposals independently of the overall verdict. Preserve all exits |

## 8. Tests and verification selection

| ID | File and cases | Expected outcome |
|---|---|---|
| T1 | tests/test_phase_trials.py, promotion on seeds 17 and 29 with both selectors. Compare every field and digest independently, repeat read and compare trial bytes | Two stable distinct proposals per seed. Required 1 for inherited gaps, advisory 0 |
| T2 | Same file, missing or wrong reference, matching observation, truncated and incomplete, zero deletion, altered source, missing or stale child, malformed validation and foreign or unkept trial | No unverified proposal. Zero deletion retained. Malformed selected evidence required 1, advisory preserves prior exit |
| T3 | Same file, actual example in disposable acceptance project, nonempty reduction and same-desk contrast, both seeds | Assertion red 1 for branch fault, green 0 for reference, unconditional denial fails contrast. Invalid selector refuses |
| T4 | Same file, edited label with refreshed digest before review, then separate edits to locked expectation, replay, manifest link, generator, adapter, test and helper. Remove and add fixture | Refuse edited proposal. Clean lock 0, each change 1, restoration 0 |
| T5 | Same file plus tests/test_tools.py lock selection. Existing lock, repeated write, relock without DEC, legacy inventory | Unauthorized writes refuse with unchanged bytes. Existing clean lock 0 |
| T6 | tests/test_phase_trials.py and tests/test_phase_trial_rules.py. Absent selection, invalid and duplicate settings, prior failure, mixed trials, paid and legacy, both synced clients | Existing exits preserved, bad configuration 1. Isolate malformed trial |
| T7 | devtools/plugin_parity.py and tests/test_plugin_parity.py. Both installed layouts expose a checked proposal and reject tampered locked fixture. Mutate proposal binding and lock comparison separately | Correct parity exits 0, each broken delivery detected. Mutation tests exit 0 |

Run focused gates on beast-3 with pinned GND 0.7.1, Python 3.11 and one measurement per fresh trial. Preserve 50 cases and 30 seconds per seed and the mandatory baseline. Demonstrate both seeds without tuning. Reuse measured outputs for repeated checks.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'testlock or relock or malformed_active_lock' -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or promotion' -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Use strict changed index against f263dcee, staged and range checks, reach, build parity-base 378d6ef2, coder and release status. Inspect devtools/plugin_inventory.json and both transitional maps. Refresh tests/fixtures/plugin-parity/cells.json, runner pins in devtools/ci_local.sh and devtools/release_plugins.py, component descriptions and generated deliveries. Keep the rest of the historical suite and full matrix for milestone close.

## 9. Outside phase 5

No changes to GND, application code outside the fictional example, lock approval policy or historical locks. No external service, automatic promotion, import, scope credit, proof of global minimality or new native receipt. C6 owns the full walkthrough and inheritance.

## 10. Size

Estimate 85 shared reader lines, 60 example lines, 260 test lines, 70 parity lines and 65 documentation lines. Count regeneration separately.

## 11. Approval instrument

Corpus first. Read phase-5-corpus/README.md and controls.json before answers.json. Test the new behavior red first. No separate spec review. Require the independent phase diff review through agy Gemini 4 Neon High on dev-tools material only under the existing subscription. No helpers, controller or additional spending.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
