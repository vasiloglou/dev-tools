# Extend an existing GND application

Parallel execution amendment · Plan gate pending · [Gemini review history and reviewed digests](reviews/plan-review.md)

**Goal.** Deliver `gnd-existing-applications` for an application that already has a model. Show that an approved change works, existing behavior survives and ambiguous writes stop. Close requires E1–E4 in two phases. [Adoption](../../gnd-application-adoption/notes/gnd-application-adoption-plan.md) can start independently.

## 0. Binding design rules

| Rule | Failure prevented | Each spec must name |
|---|---|---|
| Baseline before edits | An edited candidate supplies its own expected answer | Original tree, approved exceptions and independently fixed cases |
| Preserve ownership | Generation replaces authored code | Permitted paths, source of ownership and zero-write control |
| Account for every ID | A skipped case looks successful | Complete ID comparison, effect and failure checks |
| GND owns decisions | Host code silently changes policy | Model elements and the necessity and types of each Python observation |

Apply the seven project rules and paired delivery obligation in [project policy](../../../../.devtools/project.md#standing-design-rules).

## 1. Scope, sources and authority

On 2026-12-14 the owner requested parallel experiments and sequential integration. Baseline `22393e38`. Admission under repository grace, receipt `785ad380df51e62f4e29335578ce1e20ebc6c766c43dccb58b023047f1c42bf6`.

| Obligation | Evidence |
|---|---|
| [#160](https://github.com/vasiloglou/dev-tools/issues/160) opening and criterion 1 | E1 captures the baseline. E4 preserves the [new-app safeguard](../../../../skills/gnd-application/SKILL.md). |
| #160 criterion 2 and [badge close](../../gnd-application-skill/005-close.md#question-sweep) | E2 maps requirements and explains the provider. E3 keeps unbound enumeration unresolved. |
| #160 criteria 3–4 | E2–E3 demonstrate the change and refusals. E4 repeats them through both installations. |
| [Contribution rules](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) | E4 owns distribution and documentation. Both phases follow §8. |

## 2. Contract proposal and product behavior

1. Require explicit selection and an approved change plan. Pin the environment and establish generator provenance. Identify affected behavior, interfaces, callers, tests, models, bindings and file ownership. Stop on missing or ambiguous models. Run required baseline checks on an isolated copy before editing. An expected failure for a new case is distinct from a broken baseline.
2. Map each approved ID to observed behavior, preserve or change, implementation, expected result and replay evidence. Reuse existing artifacts. Explain the source, types and necessity of any Python observation. GND decides outcomes.
3. Prepare the change in isolation. For model changes require a reviewed evolution preview matching the source, then validate and check conformance. Regenerate only owned outputs. Exercise the public interface and compare actual effects and the whole tree, including hidden and untracked files.
4. Apply only an approved diff to an unchanged target. Refuse ambiguous ownership, path escapes, collisions or local edits before any target write. Recheck the applied result. Regressions, unexpected differences, partial application, missing evidence or unresolved IDs prevent completion.

## 3. Dependencies and artifact homes

Neither extension phase depends on adoption. Adoption phase 1 may overlap either phase in a separate worktree and branch. Each milestone has its own plan and spec gates, records and evidence.

Extension owns the badge tests. Extension phase 2 delivers the shared skill, packaging, parity and site changes first. Adoption phase 2 requires its completion record and verified revision alongside adoption phase 1’s own completed work. Extension closes on its own verified revision without waiting for adoption.

Reuse a copy of the [badge trial and replay](../../gnd-application-skill/notes/phase-2/trial/evidence/README.md). The [pinned GND evolution gate](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/evolve/service.py#L788-L871) permits adding a new operation with compatible references. Changing an existing operation exits 18. Use that revision for the trials.

The component index identifies `plugins.build`, `plugins.parity`, `plugins.release` and `sync.copies` for delivery. No indexed workflow handles incremental application changes. Record the trial environment and replay inputs outside the target. Keep comparisons in `tests/test_gnd_existing_applications.py` and sanitized evidence in milestone-local `notes/phase-N/`.

## 4. Phases, deliverables and criteria

**Phase 1 · Extend the roster adapter.** E1 freezes the badge CLI baseline. E2 adds a second roster representation while keeping the model, original inputs and unrelated files intact. E3 demonstrates regression, overwrite and unsupported-requirement controls. Refresh the [earlier draft spec](phase-1-spec.md) against this plan before its ruling.

**Phase 2 · Deliver the skill.** E4 requires a completed extension phase 1 (E1–E3). Run the installed trials in §9. For the model trial add a check-out operation and a caller that uses it. Require an existing entry for check-out. Preserve the original entry operation, caller behavior and unrelated authored files. Stop for an owner ruling if the pinned tool cannot support the trial.

## 5. Documentation, skill and compatibility

Phase 1 documents replay. Phase 2 ships `skills/gnd-existing-applications/SKILL.md` with `disable-model-invocation: true` and its Codex `agents/openai.yaml` with `allow_implicit_invocation: false`. Register both files in the shared build, including the [builder’s agents exception](../../../../devtools/build_plugins.py#L187-L203), inventory, parity cases and both sync examples. Prove a missing or permissive policy fails.

Follow the contribution rules for independent parity expectations, caller pins, version bump and rebuild. Preserve existing commands, settings and the empty-destination guard. Update `docs/adopt.html`, `docs/gnd-application.html` and `docs/index.html` with real captures only.

## 6. Risks and required controls

- Break an old case while the new one works. Compare exits, output and state separately.
- Check for attempted writes as well as changed bytes. Exercise both an initial conflict and a stale preview, including a source change before apply.
- Distinguish a negative roster response from an unavailable provider. Retain actual GND verdicts and conformance evidence.

## 7. Out of scope

First adoption, destructive migrations, unbound enumeration, live service writes and changing the original `gnd-application` workflow.

## 8. Execution, approval and review protocol

Use released dvtm with manual rulings. For plan and close use `review_tool.py` with an authorized reviewer in a different tool from the actual driver, at most high effort. The owner selected Gemini for these plan reviews only. Keep briefs, digests, responses and findings ledgers. Reproduce findings before triage. Budget two substantive reviews per draft sequence and apply the released convergence rules. Resolve blockers before the plan gate. Record the ruling against the exact plan digest.

Each phase requires admission, a current spec, hook readiness and an owner ruling before implementation. Require private token capture with a live entry check and verified completed turns, failing controls first, focused gates, independent diff and refactoring reviews and a numbered record. Apply [project gates](../../../../.devtools/project.md#gates), including recorded searches for new modules, index refresh and strict checks, commit checks and applicable safety and reachability evidence. Use beast-3 over SSH for any local CI. Check required GitHub jobs when applicable.

At close replay §9, reconcile both records and all open questions, review and obtain a separate ruling. Full CI runs once at close. No delegation, paid trials, commits or publication are authorized by this plan.

## 9. Per-phase verification

| Gate | Required result |
|---|---|
| E1–E3 | Replay original acceptance, denial and unavailable cases. New roster inputs admit or deny correctly. Only the adapter changes. A regression or unbound enumeration through the membership-only provider yields incomplete. Ambiguous ownership causes zero writes. |
| E4 | In each of `dvtp` and `dvtm`, repeat the provider change, regression, ambiguous overwrite and unsupported case. Add check-out success and denial, stale-preview refusal and the original skill’s refusal of a hidden file. |

Phase 1 runs the first command below using fixture evidence only. In phase 2 an operator follows each plugin’s installed skill separately on fresh local copies and runs the real application. Automated checks compare the recorded results against independent expectations. Test both clients’ invocation policies offline. Live agent sessions are outside this gate. Bind each case to the installed skill digest, inputs, command, exit, effects and file changes. At delivery and close, supply the recorded trials to the focused application tests and require rejection of missing, stale or skipped cases. Ordinary test runs use self-contained fixtures. At delivery and close require every command below to exit 0.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
```

If native progression is selected, use this close declaration.

```text
dvt-close {"phases":["phase-1","phase-2"],"questions":["Does the extension preserve every unaffected case and file?","Which model changes remain unsupported at the tested GND revision?"],"requirements":{"application":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q","delivery":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close","reason":"Focused application and delivery gates cover each phase."}}
```

## 10. Owner decisions and open questions

The badge examples and clean required baseline are proposals for the plan gate. The phase specs own exact inputs, commands and test implementation.

- Does the extension preserve every unaffected case and file?
- Which model changes remain unsupported at the tested GND revision?
