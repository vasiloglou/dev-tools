# Phase 1 — A claim and its controls

Awaiting owner review. Blocked on plan review, plan ruling and the phase spec gate.

## 2. Provenance

[Plan](prove-experiments-plan.md) §§0–4 and 9, draft SHA-256 bb91ab08fef0f24ffbfe172172b23598519d9ba5c0c9f72954ea4c19b65ee269. Repository baseline 378d6ef2. No review or approval yet.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| Plan C1, §§2 and 9 | A refutable claim and paired controls on a kept method | §6, T1–T4 |
| held-by-checks close OO.1, OO.2, OO.7, Q6 | Use registration, native close and prior decisions unchanged | §6, T5 |
| Plan §§0, 5, 6, 8 | Independent labels, visible limits, deterministic replay and compatibility | §§4, 6, T6–T7 |
| Project gates and CONTRIBUTING.md | Both plugins, focused tests and documentation | §§4, 8 |

## 4. Standing rules

- **Independent expectations.** Author the two labels before evaluating the lending example. T3 reverses the observed answer.
- **Visible limits.** Missing or indeterminate observations cannot satisfy a required control. T2–T4 exercise each refusal.
- **Reproducibility.** Bind the report to an existing trial ID and a content digest in the method evidence. T4 changes the bytes.
- **Compatibility.** T5–T7 preserve existing trials and installed behavior.
- **A script change comes with a test.** Exercise check_prove and check_claim_controls through the public command in tests/test_phase_trials.py.
- **The plugins are rebuilt, and released under a new version.** Rebuild both packages, verify parity and run release_plugins.py status. Coordinate release_plugins.py bump before release. No tag here.
- **A wording change says what prompted it.** A complete method table can omit a discriminating pair. Add that example to the trial guidance.
- **Shared skills stay general.** Only the example refers to lending. Controls express a binary claim in any project.
- **Both agents read the same file.** Check Claude Code and Codex invocation paths for the installed phase tool in both layouts and the synced copy.
- **Captures on the site are real output.** No capture proposed.
- **The page that describes it is updated too.** Update docs/phase.html with the selected mode and exact limit.

## 5. Goal

For an explicitly selected phase, check --prove exits 0 only when existing checks succeed and each retained method has evidence of both control outcomes. A missing or mismatched control exits 1. Report a structural check of supplied observations. The command never executes the application.

## 6. Design

| Capability | Index searches and source inspection | Decision |
|---|---|---|
| Read methods and trials | “prove method record”, “trial evidence”, phase.state | Adapt check_prove, reuse read_trials, trial_home and trial_directory |
| Judge observations | “generated rule cases”, “synth population”, “inherited claims”, “oracle verification”, git grep check_prove and generated | Keep structural checks in phase.state. components.rules generates rule examples, a different responsibility |
| Preserve existing locks | “testlock fixture”, “acceptance lock”, git grep check_testlock | Reuse existing paths unchanged. Promotion belongs to phase 5 |

No new module planned. Collect required search decision IDs at phase harvest before adding any module.

Normative behavior belongs in skills/phase/process-phase/references/trials.md. Add a pointer in discuss.md and an optional example in templates/PROVE.md. In skills/phase/process-phase/scripts/phase_tool.py retain check_prove(pl: Planning, nn: str, notes=None) -> list. Add check_claim_controls(pl: Planning, nn: str, methods: list) -> list returning ordinary prove issues.

1. Read the phase CONTEXT front matter. Absent claim_controls preserves current behavior. The only explicit value is required. Reject any other value. Require prove_format 2 and a trial home in required mode.
2. Apply existing method and trial checks. For every Go or Pivot goal require one method row and a kept, closed trial in this phase. Use the registered directory under the trial home. Do not infer folder ownership from a method path. Retain existing Kill and deferral rules.
3. In prove.md under heading “Claim controls” require one table with columns Goal, Trial id, SHA256. Match exactly the retained goals and trial IDs. One trial can cover several goals. Bind each row to the raw bytes of controls.json in that trial. Reject missing, nonregular, symlinked, escaped or digest-mismatched files. Reject invalid UTF-8, duplicate JSON keys and unknown fields.
4. Example for one trial, with required keys shown below.

```json
{"version":1,"trial":"EXP-001-trial","claims":[{"goal":"G1","hypothesis":"Only active members may borrow.","scope":"One available copy at one branch","falsifier":"Inactive member allowed","limits":"No renewals","controls":[{"id":"active","expected":"allow","observed":"allow"},{"id":"inactive","expected":"deny","observed":"deny"}]}]}
```

5. Require integer version 1, matching trial, one claim per linked goal, nonblank strings, unique control IDs per claim, both allow and deny expectations, and matching observations for all controls. An observed unknown yields a distinct inconclusive issue. Report goal, trial and control ID where available. Do not print payloads. Never silently drop a failed control. A failed exploration remains in the trial log. A Pivot documents the replacement claim and keeps the earlier evidence separately.

## 7. Decisions

| ID | Options and cost | Ruling |
|---|---|---|
| D1 | Explicit required mode refuses incomplete evidence with exit 1. Default enforcement would break existing trial consumers. | Open |
| D2 | Binary controls permit paired checks now. Rich outcomes require a later schema and new refusal tests. | Open |

## 8. Tests

In tests/test_phase_trials.py use separate parametrized cases per branch. Expected codes below are command exits.

- T1. Valid native trial, plain trial, two goals sharing a trial, measured Pivot and correctly deferred Kill each exit 0.
- T2. Missing side, empty list, duplicate ID, blank text, wrong enum, extra field, invalid version, malformed JSON, duplicate key or invalid encoding each exit 1.
- T3. Wrong allow, wrong deny and unknown each exit 1 with distinguishable diagnostics.
- T4. Missing goal, extra goal, duplicate method, duplicate binding, trial mismatch, changed digest, missing file, directory, symlink or outside path each exit 1.
- T5. Open, dropped or foreign trial, malformed mode or selected legacy format each exit 1. Unselected legacy and format 2 retain prior exits. Paid authorization tests remain unchanged.
- T6. Rechecking identical inputs exits 0 with identical verdict and no subject invocation.
- T7. Add installed cases to tests/fixtures/plugin-parity/cells.json and update devtools/plugin_inventory.json as required. Both plugins accept the pair and refuse the missing negative. Verify sync paths without a source checkout.

Focused gates, each expected to exit 0 after implementation, with Python 3.11 and the project GND pin:

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
bash devtools/ci_local.sh parity
```

Record driver, private token capture, focused gates, slow cadence, acceptance selection and any required search receipts at the phase gate. Full matrix at milestone close.

## 9. Outside phase 1

No synthetic generation, fault injection, automatic promotion, claims about authentic execution, or change to any existing lock.

## 10. Size

Estimate 120 Python lines, 190 test lines and 60 guidance and fixture lines, excluding generated copies. Record actuals separately.

## 11. Approval instrument

This prose and its example. A plan ruling does not approve this spec.
