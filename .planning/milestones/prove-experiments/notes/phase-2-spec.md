# Phase 2 — Reproducible lending populations

Delegated approval (auto=true), 2026-12-14. Implementation requires a fresh measured prompt.

## 2. Provenance

Plan §§0–10 at 5e30a9db and record 001-plan.md. The plan-r1 ledger prompted separate answers and genuine synthesis. The phase 1 dependency is the owner's sequencing decision in 002-phase-1-override.md at that revision. The two Gemini phase 1 reviews cover earlier revisions. No independent opinion attaches to this spec. Native phase 1 replay remains unavailable. Use the released evidence-lane protocol and keep the owner decision distinct from every measured result.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §4 C2, §9 | Same seed reproduces case IDs and labels. Empty coverage and swapped labels cannot earn Go | T1–T4 |
| §§1, 3 and held-by-checks Q8 | One bounded model per case, explicit relationships and cardinalities, no assumed composition | T1, T2 |
| §4 amendments and plan-r1 findings 1, 2, 4, 6 | Freeze inputs and labels, separate constraint and application decisions, expose uncovered variants | T2–T6 |
| §§2, 6, 7 | Keep the real baseline, timebox and owner control. Limit the fictional run to 100 cases and 60 seconds total | T3, T5 |
| §§5, 8, 9 and phase 1 boundary | Preserve registration, paid rules, legacy and both deliveries. Separate structural support from actual execution | T4–T7 |
| §10 | Advisory default and explicit enforcement. Preserve dependency digests for phase 6 | D1–D3 |
| Owner ruling and phase 1 record | Report missing native replay at close and require independent review of this diff | §11 |

## 4. Standing rules

- Independent expectations. T2 reads a separately judged answer key. GND's label applies only to the constraint.
- Visible limits. T3 and T5 preserve denominators and refuse credit for incomplete runs.
- Reproducibility. T1 binds facts, stable case IDs, seed and version. T4 mutates raw evidence.
- Compatibility. T6 covers both unselected projects and selected controls.
- A script change comes with a test. T1–T7 cover the generator, validator and installed probe through public entry points.
- The plugins are rebuilt, and released under a new version. Use release_plugins.py bump locally, update the component index and check both exports. No publication.
- A wording change says what prompted it. A matched binary pair cannot establish case coverage. Explain that limit in trials.md.
- Shared skills stay general. Lending policy lives under examples and in fictional tests. The shared reader checks generic case bindings.
- Both agents read the same file. Test Claude Code and Codex sync paths and the two installed phase layouts.
- Captures on the site are real output. No new capture selected.
- The page that describes it is updated too. Add coverage and mode semantics to docs/phase.html.

## 5. Goal

Generate at least one conforming and one violating population using the pinned GND. Replay in an independent directory with identical canonical facts, IDs and labels. Freeze a case manifest before any subject runs. Missing evidence exits 1 when required. A valid unexecuted corpus cannot establish product support.

## 6. Design

| Capability | Searches and location | Decision |
|---|---|---|
| Generate populations | synth population, generated rule cases, git grep def generated in rules_check.py | Adapt the existing subprocess pattern. Guarded rule examples do not produce the lending populations |
| Bind reports | trial evidence, claim controls, git grep def check_claim_controls in phase_tool.py | Reuse trial_facts, trial_home, the kept-close checks and strict file reader |
| Exercise deliveries | installed parity, probe workflow, git grep def _claim_controls in plugin_parity.py | Extend the isolated phase probe and mutation controls |

Record search and reuse receipts before adding any governed module. Keep the demonstration in examples/prove-lending/ with model.json, inputs.json, answers.json and generate.py. Use generate(model: Path, out: Path, *, seed: int) -> dict and decide(available: bool | None, branch: bool | None, active: bool | None) -> str. The demonstration is run explicitly. The checker never executes a model or an application.

Use GND model version 4. A copy belongs to at most one branch. A branch can hold many copies. Membership keys combine branch and local member number. A current loan binds one copy to at most one borrower. Start with a supported copy-to-branch uniqueness constraint. Check the actual grouped facts independently for a duplicated copy with different branches. Preserve the complete population and GND sidecar. Use gnd synth with explicit --seed, --baseline-seed, --class and --out. Use seed 17 and the predeclared generalization seed 29, one registered trial per seed, one measurement per trial. Replaying generation for determinism is a generation check only. A missing or quarantined class blocks C2. No authored substitute. Use dependency version 0.7.1 at 391db8dea8f0fd488d1e07fce7fae34d3579bb52 with synth.

Independently inspect the confirmed facts, then derive application labels from a reviewed table. Any established false means deny. Three true values mean allow. All other combinations mean unknown. Check all 27 combinations and the separate anchors. Preserve branch identity and the checkout instant. Include authored boundary, empty, partial, late activation and unsupported cases separately from generated ones. Empty means zero subjects. Unsupported means no generator coverage. Do not turn either into a deny.

For each trial store challenge.json with raw SHA-256 bindings to a manifest, inputs and expectations. Keep answers out of subject inputs. Write new files only, refuse conflicting replacements. Close the manifest before evaluating any subject. Use lowercase SHA-256 and canonical UTF-8 JSON with sorted keys, compact separators and no NaN for derived IDs. Sort fact rows by canonical bytes, retaining duplicates. Exclude timestamps and machine paths from identities. Include origin, normalized facts, model digest, seed, variant and generator version. Keep wall time and truncation in a separate run summary. Bind retries to the same immutable inputs.

Illustrative field shapes, substituting actual hashes and IDs at generation time

    {"version":1,"trial":"EXP-001-trial","manifest_sha256":"<hex>","inputs_sha256":"<hex>","expectations_sha256":"<hex>"}
    {"version":1,"seed":17,"obligations":[{"id":"checkout","rule_sha256":"<hex>","scope":{"branch":"north"},"required":["eligible","inactive"],"dependencies":{"model":"<hex>","generator":"<hex>","adapter":"<hex>","decisions":"<hex>","gnd":"<hex>"}}],"cases":[{"id":"<hex>","obligation":"checkout","variant":"eligible","origin":"authored","input_sha256":"<hex>"}],"uncovered":[]}
    {"<hex>":{"available":true,"branch":true,"active":true}}
    {"<hex>":"allow"}

Use manifest.json, challenge-inputs.json and challenge-expectations.json in the registered directory. Generated cases also bind population and sidecar hashes, constraint ID and conforming or violating class. Require one unique ID per case, matching input and answer sets, explicit scope and dependencies. List missing variants by obligation with reason, count and denominator. Never silently truncate.

In skills/phase/process-phase/scripts/phase_tool.py add check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list. Normative order lives in references/trials.md. Preserve prior prove issues. CONTEXT challenge defaults to advisory for supplied evidence, required only on selection. Refuse other explicit values. No report and no selection leaves previous exits unchanged. Require phase-local registered kept trials for reported methods. Reject symlinks, escapes, malformed fields, duplicate keys, stale hashes and mismatched IDs with exit 1. A missing required report exits 1. Well-formed but incomplete evidence reports inadequate_measurement before any product comparison. Preserve observed counts even if no credit is due. Advisory findings leave a prior exit 0 unchanged. Required incomplete evidence exits 1. Execution and fault checks arrive in phases 3 and 4. A frozen corpus alone cannot yield supported, even if its generation command exited 0.

## 7. Decisions

| ID | Alternatives and cost | Ruling on 2026-12-14 under auto=true |
|---|---|---|
| D1 | Default enforcement changes legacy exits. Explicit selection limits refusal to intended consumers | Explicit required mode and advisory reporting otherwise |
| D2 | Combining synthesis and application answers would hide labeling errors. Separate labels require additional checks | Keep independent decision anchors and constraint rechecks |
| D3 | Accepting empty or merely generated evidence would overstate coverage. Withholding credit postpones support until observations exist | Withhold credit and retain uncovered obligations |
| D4 | A second seed costs part of the same budget. Expanding after seeing results biases coverage | Freeze seeds 17 and 29, 100 cases and 60 seconds combined, zero additional spend |

## 8. Verification selection

Write failing cases before production edits. Run on the designated remote host with Python 3.11 and pinned GND. Preserve exits, timing, counts and revision.

| ID | Case and expected result | Gate |
|---|---|---|
| T1 | Real synthesis both classes and independent replay exit 0. Compare exact ID, fact and label sets. Missing class, quarantine, different facts or wrong uniqueness prediction fail the evidence check | FOCUS |
| T2 | Independent 27-row truth table and nine approved anchors agree. Flip a known answer and require refusal. Confirm wrong branch, inactive, late activation and boundary outcomes | FOCUS |
| T3 | Empty, partial, unsupported and exhausted budgets expose counts and reasons. Authored cases never earn synthesis credit. Confirm one trial per seed and the combined caps | FOCUS |
| T4 | Missing file, symlink, directory, invalid encoding, duplicate key, unknown field, stale digest, duplicate or foreign case, mismatched trial and overwrite each exit 1 | FOCUS |
| T5 | Missing, extra or swapped labels refuse. Valid unexecuted manifest reports inadequate_measurement, advisory exits 0 and required exits 1. Missing required reports and invalid mode exit 1 | FOCUS |
| T6 | Unselected legacy, phase 1 claims, existing paid restrictions, synced readers and ordinary trials retain exits | FOCUS |
| T7 | Both isolated plugins observe the advisory and required branches, including a mutation that drops enforcement. Check catalog, pins, inventories, index and merge-base exports | PARITY, MUTATION, INDEX, BUILD |

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Check staged bytes, applicable reachability obligations and strict changed index against the phase start. Run the broader matrix once at milestone close. No historical replay or network-dependent acceptance run selected.

## 9. Outside phase 2

No GND edits, production subject execution, mutation scoring, lock changes, evidence inheritance or public release. The fictional example cannot validate an adopter's real baseline.

## 10. Size

Estimate 230 generator lines, 180 checker lines, 300 tests and 100 documentation and parity lines. Count regenerated files separately.

## 11. Approval instrument

Corpus first. The fictional stories and separate inputs and answers in phase-2-corpus bind the decision anchors. The actual synthesis results must be discovered from the pin. The implementability sweep confirmed the pin exposes the requested class, baseline seed and seed options. T1 must establish actual support and determinism before integration. The CLI alone gives no such evidence. No separate spec review. Use the previously authorized Gemini 4 Neon High through agy on dev-tools material only for independent diff review. No controller approved.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
