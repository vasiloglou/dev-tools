# Phase 4 — Validate the measurement with seven controlled faults

Delegated approval (auto=true), 2026-12-14. Implementation requires a fresh measured prompt.

## 2. Provenance

Approved plan §§0–10, 001-plan.md, 002-phase-1-override.md, 003-phase-2.md and 004-phase-3.md at a60f1dfd. Plan-r1 findings 2–6 require independent answers, designated controls, a surviving fault and verdict precedence. Phase-3-r2 approved repairs at 2b92fb60. Its opinion excludes e6328345 and this spec. Record 004 preserves that boundary. The native dependency limitation in record 002 remains open at close. Use the evidence lane without inventing a native receipt.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §4 C4 and §9 | “Detect 7/7 faults on designated controls. Withhold branch controls and require inadequate measurement. Require zero reference mismatches” | T1–T3 |
| §4 r1 and plan-r1 F3 | Seven specific pairings, all cross-branch cases removed in the negative view, individual survivors, no credit for unrelated errors | D1–D2, T1–T4 |
| §§0–3, held-by-checks Q8, records 003 and 004 | Independently judged controls, authentic pinned GND cases, distinct fault and product roles. Preserve missing variants, reductions and trial lineage | T2–T6 |
| §4 r1, §10 and plan-r1 F4–F6 | Separate malformed evidence from inadequate measurement, product defect and support. Retain observed counts. Explicit enforcement only | D3–D4, T3–T6 |
| §§5 and 8, CONTRIBUTING.md | Single shared source, dual installations, both sync paths, pin sites and Gemini diff review | T6–T7, §11 |
| §§6–7 and owner intake | Two predeclared seeds, one measurement per registered trial, real baseline and default timebox unchanged. Zero additional spend. Never change user code or GND | T2–T3, T6 |
| §4 C5–C6 and prior open questions | Retain original discrepancy, rule, subject, inputs, versions and dependency links for later promotion and scope matching. Carry unavailable native replay to close | D4, §9 |

## 4. Standing rules

- Independent expectations. Freeze designations and reviewed answers before executing any subject. T1 mutates an answer and duplicates a control.
- Visible limits. Report seven distinct outcomes, gaps, reference errors and observed product results even if credit is withheld. T2–T5.
- Reproducibility. Bind original manifest and variation IDs, plan, subject code and observations. T2 and T5.
- Compatibility. Preserve paid rules, plain trials, claim controls, old reports and all prior refusals. T6.
- A script change comes with a test. T1–T3 exercise example subjects and measurement, T3–T6 exercise the phase reader, T7 exercises installed probes.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump locally and check both exports. No publication.
- A wording change says what prompted it. Explain why an unrelated difference cannot demonstrate detection in trials.md.
- Shared skills stay general. Put lending fault names and policy in examples and fictional tests. Score the declared generic pairings in shared code.
- Both agents read the same file. Exercise Codex and Claude Code sync and the installed phase layouts.
- Captures on the site are real output. No new capture selected.
- The page that describes it is updated too. Add the measurement and product distinction to docs/phase.html.

## 5. Goal

Each seed must detect all seven designated faults and have zero reference mismatches. Removing all cross-desk membership cases must leave ignore-branch undetected, with 6/7 credit and inadequate_measurement. A complete independent fixture with a correct candidate exits 0 in required mode. The same fixture with a wrong candidate exits 1 for product_defect. The real example retains C2 gaps and therefore cannot earn supported merely by detecting seven faults.

## 6. Design

| Capability | Searches and inspected definitions | Decision |
|---|---|---|
| Controlled faults | measurement validation, fault detection, git grep generated, observe, checkout and measure | Adapt the explicit examples/prove-lending subject and adapter. Guarded-case synthesis in rules_check.py targets constraints, not the application |
| Coverage and result | execution variants, challenge evidence, git grep _execution_variants, _challenge_execution and check_challenge | Reuse phase.state strict readers, trial facts, execution links and earlier issue handling |
| Installed checks | probe workflow, installed parity, git grep _execution_probe | Extend plugins.parity with independent measured success and refusal controls |

Search and record reuse decisions before adding modules. Keep the existing generation and two-subject path available. Use the phase-4-corpus controls in the fictional tests. Author a matching, public example control plan under examples/prove-lending, independent of .planning at runtime. Freeze the plan before measuring. Keep input facts separate from the answer key, fault label and control ID.

In examples/prove-lending/subjects.py add faulty_checkout(payload: dict, *, fault: str) -> str. Use explicit local substitutions. Always allow and always deny return their named decision. Ignore branch uses the C3 faulty implementation. Read future counts grants after the checkout instant. Ignore availability disregards the existing loan. Literal patron accepts the original identifier and wrongly rejects the renamed eligible member. Unknown as deny changes only the unknown result. Each fault must be independently demonstrable using a relevant case and a contrasting control, where applicable. Do not switch behavior by case ID or consume the answer file. Unknown fault names are errors.

In examples/prove-lending/experiment.py extend measure(trial: Path, *, validate_faults: bool = False) -> dict. Add --validate-faults for the example. Keep the old call valid. Use one generation and one measured invocation per seed in fresh trial folders. Freeze the control plan using the resolved variation rows before subject calls. Supply each subject only a fresh copy of the rendered payload. Collect one observation per case and subject. Reuse C3 reference and ignore-branch observations without executing them twice for scoring. Keep C3 reductions. The other faulty results are measurement controls, separate from product failures. Use the reference implementation as the known-correct candidate for demonstration, with its role stated explicitly. No external commands from evidence.

Check both seeds 17 and 29 independently using existing GND 0.7.1 at the project pin. Share the same 50-case and 30-second per-seed cap across generation, transformations, validation and reduction. Count cases once across subjects and charge every reduction candidate. Include all validation time in elapsed seconds. Stop on either limit, retain partial observations and report truncation. Never refreeze criteria after seeing results. Keep original trial folders immutable. The withheld view is a controlled subset of the same measurements. Verify every remaining ignore-branch result against the reference and explicitly identify which case IDs were withheld. A different error on an unrelated case never detects this fault.

In skills/phase/process-phase/scripts/phase_tool.py add _challenge_validation(folder: Path, *, execution: dict, cases: dict, answers: dict, observations: dict) -> dict. Adapt _challenge_execution, _challenge_manifest and check_challenge to propagate structured counts, failures and status. Preserve existing C2 and C3 reports without validation. Keep the existing check --prove command. Validate artifacts as data only. Use references/trials.md as the normative home for order, field names and exit behavior.

Versioned additions, with one illustrative pairing and one observation shown. Replace angle-bracket values with actual lowercase SHA-256 digests or IDs. Keep C3 execution.json version 1 as written. Retain raw file digest links to the original execution in the new validation report.

    fault-plan.json
    {"version":1,"trial":"EXP-001-trial","manifest_sha256":"<hex>","variations_sha256":"<hex>","subjects_sha256":"<hex>","candidate":"reference","controls":[{"fault":"always-allow","case":"<variation id>","expected":"deny","faulty":"allow"}]}

    fault-observations.json
    {"rows":[{"id":"<variation id>","subject":"always-allow","observed":"allow"}]}

    validation.json
    {"version":1,"trial":"EXP-001-trial","execution_sha256":"<hex>","plan_sha256":"<hex>","observations_sha256":"<hex>","withheld":["<variation id>"]}

Freeze the SHA-256 of the plan separately before measuring. Use the trial's CONTEXT front matter key fault_plan_<trial-id> with the raw lowercase plan hash to anchor each selected trial. Keep this independent of challenge mode. A missing anchor cannot yield support. Changing all report links cannot silently shrink the approved fault set. A foreign, duplicate or malformed binding must be reported. Absent validation and absent binding retain C2/C3 behavior. Use a dedicated negative fixture for a complete but unbound report.

Plan entries name distinct faulty subjects, one designated case each, and the exact independent and faulty outcomes. Require a nonempty plan, distinct roles and valid IDs. A control’s expected answer must agree with the frozen variation answer and differ from its designated faulty outcome. Names are opaque to shared code. A candidate can be reference or a distinct product subject, never a fault. Reuse already-bound C3 observations for subjects present there. Additional subjects use fault-observations.json. Reject duplicate observations across both sources. Only allow, deny and unknown are decisions. A missing row, invalid response or crash never counts as a detection. Never count an expected unknown as evidence of an ordinary binary decision. Check each trial separately. A second seed cannot repair a gap in the first.

Order for check --prove

1. Preserve all prior issues. Check selection, methods, kept registrations and C2/C3 integrity before reading validation. Validate exact field sets and unique keys, types, file locations, actual raw hashes, IDs, observation pairs, subjects and answer links. Reject malformed or contradictory evidence in required mode with exit 1. Treat an orphan validation artifact as partial evidence. Never follow symlinks or execute saved code.
2. Count reference, candidate and control observations over the declared case set. Detect a fault only if the designated reference agrees with the independent answer and the designated faulty subject gives exactly the predicted different decision. Record each fault as detected, survived or untested. Report numerator and denominator, distinct survivor names, missing controls and mismatches. Do not trust submitted scores. A wrong answer elsewhere earns zero credit on the designated pair.
3. Evaluate the withheld view separately, keeping its original denominator. The primary score uses the full case set. In the withheld view a designated case deliberately removed leaves its fault undetected. Report survived when the faulty subject agrees on the retained nonempty controls. Missing evidence without an executed contrast is untested. Keep the negative view visible without treating it as a failure of the full run.
4. Missing or empty required coverage, missing executions, truncation, incomplete reductions, an unreliable reference, unbound criteria or any undetected required fault yield inadequate_measurement before product comparison. Report product mismatches even then. A valid complete measurement with a wrong candidate yields product_defect. Only full agreement with complete validation yields supported. Required mode exits 0 only when all methods are supported and all earlier gates permit it. Advisory notes preserve prior exits. Older frozen examples cannot gain support by omission.

## 7. Decisions

| ID | Alternatives and cost | Delegated ruling under auto=true, 2026-12-14 |
|---|---|---|
| D1 | Counting any difference overstates detection when the wrong case fails | Score the exact designated outcome against independent and reference answers |
| D2 | Removing controls from the denominator hides a blind spot | Fix the denominator and show full and withheld views separately |
| D3 | Aggregating candidate and faulty mismatches makes a working instrument look defective | Keep roles distinct. Withhold product credit first on measurement gaps. Required enforcement stays opt-in |
| D4 | Self-reported criteria allow an easier plan to replace the original | Pin each trial plan independently. Preserve the original dependency chain and defer imports and locks |

## 8. Verification selection

Tests first on the designated remote host with pinned GND and Python 3.11. Record red and final exits, timing, case counts, revision and review limits.

| ID | Cases and expected results | Gate |
|---|---|---|
| T1 | Seven independent pairs match the approved selectors and split key. Each fault exhibits its own behavior. Invalid name, same outcome, repeated fault, wrong control, altered answer and role overlap refuse | FOCUS |
| T2 | Both registered seeds detect 7/7 with zero reference errors. Distinct stable IDs, exact observation sets, timing, immutable inputs and preserved C3 replays. Full fictional coverage gaps still withhold support | FOCUS |
| T3 | Drop all cross-branch evidence in the negative view. Ignore-branch survives with no retained mismatches, 6/7 and inadequate_measurement. Wrong-case differences, unrelated errors, no retained cases, missing rows, crash and either exhausted cap earn no false credit | FOCUS |
| T4 | Independent complete fixture gives supported and required exit 0. A wrong candidate gives product_defect and exit 1. Reference mismatch plus wrong candidate, surviving fault plus wrong candidate, missing base, missing variant, missing reduction or unexecuted case never yields support. Advisory preserves the prior exit | FOCUS |
| T5 | Duplicate and foreign IDs, stale hashes, invalid encoding, links, unknown fields, nonfinite numbers, partial files, omitted anchor and rebound shorter plan. Exercise changed semantic fields with all dependent hashes recomputed | FOCUS |
| T6 | C1–C3 reports, legacy, paid, native and mixed trial methods, prior failures, multi-trial isolation and both synced clients retain their contracts | FOCUS |
| T7 | Both installed layouts exercise complete support, required refusal and advisory reporting. Mutations erase a paired comparison or bypass adequacy priority and both probes catch them. Check inventory, pins, staged tree, index and reach | PARITY, MUTATION, BUILD, INDEX |

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Refresh references/discuss.md, references/trials.md, templates/PROVE.md, docs/phase.html, devtools/plugin_parity.py and tests/fixtures/plugin-parity/cells.json. Inspect devtools/plugin_inventory.json, both generated delivery maps and runner pins in devtools/ci_local.sh and devtools/release_plugins.py. Strict changed index uses a60f1dfd. Merge-base exports use 378d6ef2. Full matrix once at milestone close.

## 9. Outside phase 4

No GND changes, live services, external applications, automatic code generation, universal mutation framework, lock promotion, scope imports, publication or merge. The fault score measures these declared controls only. Do not narrow the full fictional trial to erase known gaps.

## 10. Size

Estimate 200 example lines, 225 reader lines, 350 tests and 115 documentation and parity lines. Count regenerated copies separately.

## 11. Approval instrument

Corpus first. Read phase-4-corpus/README.md and controls.json before answers.json. These hand-judged pairings are independent of any implementation. No separate spec review. Use agy Gemini 4 Neon High for the independent phase diff review on dev-tools material only, existing subscription, no additional spending. No helpers or stream controller approved.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
