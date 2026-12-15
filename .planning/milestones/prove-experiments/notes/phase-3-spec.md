# Phase 3 — Variation, transitions and small failure replays

Delegated approval (auto=true), 2026-12-14. Implementation requires a fresh measured prompt.

## 2. Provenance

Plan §§0–10 and records 001-plan.md, 002-phase-1-override.md and 003-phase-2.md at f3dfea7a. Plan-r1 findings 2, 4, 5 and 6 require independent cases, visible limits, a reference and a faulty subject before reduction, and explicit enforcement. Phase-2-r2 approved the repaired C2 diff at 9f4f4d2d. No prior opinion covers these new cases. Native replay remains unavailable under the sequencing decision. Preserve all earlier evidence in the evidence lane.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §9 C3 | “Renaming preserves the decision, late activation changes it. A dropped required variation is visible” | T1–T4 |
| §4 C3 and r1 | Render identifiers, representation, ownership and order. Compare every outcome. Retain each failure and its smallest replay with original IDs, transformations and recomputed expectation | D1–D3, T1–T5 |
| §§1–3, held-by-checks Q8 | One bounded model per case. Preserve trial registration, cost decisions, frozen real baseline and timebox. Use existing GND only | T2, T6 |
| §5, §8 and CONTRIBUTING.md | Both clients, both plugins and reference docs. Tests first. Review the shared diff independently | T6–T7, §11 |
| §§6–7 and §10 | Seeds 17 and 29, distinct trials, 100 cases and 60 seconds combined. No extra spend. Advisory by default. Preserve dependency and scope information | D3–D4, T3–T6 |
| 002 and 003 | Keep missing native replay visible at close. Avoid single-copy assumptions, label leakage and missing probe paths. Preserve the branch-specific discrepancy during reduction | T1–T7 |

## 4. Standing rules

- Independent expectations. Separate answers and the C2 table precede execution. Neither subject imports them. T1, T2 and T5.
- Visible limits. Keep unknown, unsupported, missing, skipped, exhausted and failed observations distinct. T3 and T4.
- Reproducibility. Use exact digest links from observations back to both frozen manifests. T3 and T5.
- Compatibility. No change to ordinary trials, paid decisions, claim controls, locks or inherited approvals. T6.
- A script change comes with a test. T1–T5 cover the adapter, subjects, reader and reducer. T6–T7 cover sync and installed probes.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump locally, rebuild both exports and check them. No publication.
- A wording change says what prompted it. A preserved decision can hide an adapter that discarded the variation. Show the check in trials.md.
- Shared skills stay general. Keep lending logic in examples/prove-lending and fictional tests.
- Both agents read the same file. Exercise Codex and Claude Code sync from shared sources and both installed phase layouts.
- Captures on the site are real output. No new capture selected.
- The page that describes it is updated too. Explain incomplete variation coverage and small replays in docs/phase.html.

## 5. Goal

Both seeds must reproduce the reviewed decisions on the reference with zero mismatches. The branch-blind subject must allow the wrong-desk case. Preserve that same deny-to-allow discrepancy through reduction. Advisory check --prove exits 0 on otherwise valid trials while reporting incomplete coverage. Required mode exits 1 for malformed, incomplete or unvalidated measurements. Phase 3 cannot establish full sensitivity.

## 6. Design

| Capability | Search terms and inspected source | Decision |
|---|---|---|
| Frozen evidence | challenge manifest, trial facts, git grep _challenge_manifest and trial_facts | Reuse phase.state file checks, method keys and kept closes |
| Render and evaluate | transition population, application operations, git grep api.transition and decide | Adapt generate.py and the explicit-operation pattern in examples/gnd-application/select_number.py. The prime example has no checkout history |
| Small failure replay | reduction replay, minimize failure, git grep def reduce and def shrink | New example-specific bounded search. No existing reducer preserves this discrepancy |
| Installation | installed parity, probe workflow, git grep def _challenge | Adapt plugins.parity probe and its independent expected cases |

Record search receipts and decisions before adding modules. Start from the unchanged phase 2 generator. Do not edit frozen trial files. Use fresh registered trial folders for both seeds, one measured run per trial. Feed only a rendered application payload to each subject. Exclude labels, expected relations, metadata and precomputed decisions, including the C2 observations array. The adapter may expand authored abstract facts into histories. Preserve missing fields as missing. Never resolve a conflicting copy assignment by arbitrary selection. Preserve the full source and distinguish authored variations from synthesized facts.

In examples/prove-lending/experiment.py (about 260 lines) use render(value: dict, *, variant: str) -> dict, reduce_failure(payload: dict, *, subject: str, expected: str, observed: str) -> dict and measure(trial: Path) -> dict. In subjects.py (about 75 lines) use checkout(payload: dict, *, ignore_branch: bool = False) -> str. These are explicit local Python calls. No loading callables or commands from evidence. Use the pinned GND synthesis already consumed by C2. Temporal policy and representation belong to the application adapter. Use only existing GND APIs for any modeled transition. Do not require GND to validate saved reports.

Start from the eligible case. Make the application reconstruct availability at the checkout tick, active membership keyed by desk and local number, and the copy assignment. Compare ticks, preserving time order even if events arrive in reverse order. Values at the tick take effect first. A known blocker denies. Three confirmed conditions allow. Other cases remain unknown. The deliberate fault drops only the membership desk comparison. Prove a renamed local number reaches the subject and that an actual event time changed in the late case. Test the two-desk collision with unrelated events. Count every C2 decision case and at least the six non-base authored variations per seed. Use the separate seven-row corpus as an independent rendering control. Preserve zero-subject and unsupported gaps.

Normative order lives in skills/phase/process-phase/references/trials.md. Follow existing trial and C2 checks, freeze variations and independent answers before invoking either subject, then write observations and reductions separately. In phase_tool.py (about 180 lines) extend check_challenge via _challenge_execution(folder: Path, manifest: dict, inputs: dict, labels: dict) -> str. Retain existing C2 outputs when execution evidence is absent. Detect partial files and report them. Do not execute any subject from the checker. The following shapes use placeholders for lowercase SHA-256 values. Keep the field spellings and case-sensitive enums.

    variations.json
    {"version":1,"manifest_sha256":"<hex>","adapter_sha256":"<hex>","inputs_sha256":"<hex>","expectations_sha256":"<hex>","required":["rename","decimal","at-checkout","late","permuted","other-desk"],"cases":[{"id":"<hex>","source":"<C2 id>","variant":"rename","input_sha256":"<hex>","relation":"preserve"}]}

    execution.json
    {"version":1,"trial":"EXP-001-trial","manifest_sha256":"<hex>","variations_sha256":"<hex>","subjects_sha256":"<hex>","observations_sha256":"<hex>","reductions_sha256":"<hex>","truncated":false,"seconds":1.0}

    observations.json (one row shown)
    {"rows":[{"id":"<hex>","subject":"reference","manifest_sha256":"<hex>","observed":"allow"}]}

    reductions.json (one row shown)
    {"rows":[{"id":"<hex>","source":"<C2 id>","original_input_sha256":"<hex>","subject":"ignore-branch","transformations":["remove-note","remove-event-0"],"reduced":{"desk":1,"local":7,"checkout":10,"events":[["grant",2,7,9]]},"expected":"deny","observed":"allow"}]}

Bind variation-inputs.json and variation-expectations.json as exact ID-keyed objects and subjects.py as the frozen subject source. Hash raw files. Derive IDs from the canonical row without id, C2 manifest digest and adapter digest using C2 canonical JSON. Include one identity row per source with relation identity and variant base. Additional relations are preserve or reverse. Preserve equals the base decision. Reverse swaps allow and deny only. Compare against the original source, even if another variant fails. Observed values are allow, deny or unknown. A missing row means unexecuted. Never treat it as an unknown answer. Keep observations for both reference and ignore-branch. Validate exact sets, digests, unique keys, types and membership. Refuse duplicate or extra rows, stale links, symlinks and nonfinite numbers. Keep missing variants and missing executions visible with counts per obligation and variant. Report inadequate_measurement before product comparison while coverage or fault validation remains incomplete. Surface observed mismatches separately. A complete C3 run still awaits C4. Advisory notes preserve prior exits. Required mode cannot turn earlier issues green.

For each discrepancy enumerate permitted deletions of annotations and irrelevant events from a bounded payload. Keep the issuing desk, local identity, checkout and source linkage. Choose the smallest valid replay by canonical byte length with canonical byte order breaking ties. Recompute the independent expectation from the candidate facts before replay. Require the same subject and exact ordered pair of differing outcomes. A crash, missing fact or different discrepancy never counts. Keep an unchanged original if no permitted deletion preserves the failure. Store deletions in replay order and verify they regenerate the saved bytes. Stop the search on budget exhaustion and report incomplete reduction. Charge candidate work to the shared cap, with at most 50 cases and 30 seconds per seed including generation. Count a case once across subjects. A determinism replay is a verification check only.

## 7. Decisions

| ID | Question and costs | Delegated ruling under auto=true, 2026-12-14 |
|---|---|---|
| D1 | A normalized identifier alone can hide a discarded transformation | Bind rendered bytes, preserve the original and assert the transformation reached the subject |
| D2 | Any mismatch is cheaper to retain but can replace the original defect | Require the identical subject, recomputed answer and observed discrepancy. Minimize only within the declared finite deletion space |
| D3 | Treating incomplete evidence as a defect misclassifies the measurement | Retain observations, report inadequate_measurement first and defer sensitivity to C4 |
| D4 | Default enforcement changes legacy exits. Unbounded retries can bias coverage | Explicit required mode only. Preserve both fixed seeds, budgets, scopes and dependency digests. Defer imports to C6 |

## 8. Verification selection

Write failing cases before production edits. All local CI runs on the designated remote host with Python 3.11 and pinned GND.

| ID | Test and expected observation | Gate |
|---|---|---|
| T1 | All seven controls agree. Rename and decimal representation change bytes while preserving decisions. A no-op transformation and a changed answer are detected | FOCUS |
| T2 | At-tick activation allows, late activation denies, input permutations preserve outcomes, multiple copies and branch collisions select the right identity. Missing facts stay unknown. Reference has zero mismatches. Ignore-branch allows the wrong desk | FOCUS |
| T3 | Both seeds, exact ID sets, deterministic results, subject isolation and unchanged source digests. Missing, duplicate, foreign, stale, malformed, symlinked and partial evidence fail required mode with exit 1 | FOCUS |
| T4 | Drop a required variation or execution, exhaust either cap and retain a mismatch simultaneously. Show denominator, uncovered reason and inadequate_measurement. Advisory exits 0 and required exits 1. Earlier failures remain failures | FOCUS |
| T5 | Remove annotation and unrelated grant, retain the wrong-desk witness. Independent exhaustive small-case comparison, unchanged minimal input, corrupted lineage, alternate mismatch, crash and changed expectation. Bad reductions refused | FOCUS |
| T6 | C1 and C2 fixtures, ordinary trials, paid restrictions, mixed methods and both synchronized clients keep exits | FOCUS |
| T7 | Both installed layouts observe execution counts and refusal. Mutation removes the comparison or hides a missing variation and both probes detect it. Verify inventory, catalog, pins, build, staged bytes, reach and index | PARITY, MUTATION, BUILD, INDEX |

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Refresh shared discuss.md, trials.md, templates/PROVE.md and docs/phase.html. Inspect devtools/plugin_inventory.json and both generated layouts. Update devtools/plugin_parity.py, tests/fixtures/plugin-parity/cells.json and runner pins in devtools/ci_local.sh and devtools/release_plugins.py. Check strict changed index against f3dfea7a and merge-base exports against 378d6ef2. Run the full matrix once at milestone close.

## 9. Outside phase 3

No GND changes, external projects, live services, arbitrary model execution, new costs, universal mutation framework, lock promotion, imports, releases or merges. No seven-fault score or product support claim. A fictional experiment cannot establish fidelity to a real baseline.

## 10. Size

Estimate 515 source lines, 330 tests and 100 documentation and parity lines. Count regenerated deliveries separately.

## 11. Approval instrument

Corpus first. Read phase-3-corpus/README.md and inputs.json independently of answers.json. The reviewed table is separate from subject execution. Use the approved Gemini 4 Neon High through agy for the phase diff, dev-tools only, existing subscription, no additional spend. No separate spec review or controller authorized.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
