# Adopt GND in one part of an existing application

Parallel execution amendment · Plan gate pending · [Gemini review history and reviewed digests](reviews/plan-review.md)

**Goal.** Extend `gnd-existing-applications` to move one decision from an existing host into GND. Demonstrate equivalent behavior before applying a requested change. Close requires A1–A4 in two phases. Only phase 2 depends on extension.

## 0. Binding design rules

| Rule | Failure prevented | Each spec must name |
|---|---|---|
| Recover before changing | A requested change gets mistaken for existing behavior | Original source evidence, baseline and separate target |
| One decision owner | Two implementations can disagree | Removed host branch and the model decision replacing it |
| Protect unrelated files | Adoption takes over the application | Allowed edits, fresh destination and before/after inventory |
| Explain every requirement | Unverified behavior gets counted | Exact IDs, observation, binding rationale and unresolved verdict |

Apply the seven project rules and paired delivery obligation in [project policy](../../../../.devtools/project.md#standing-design-rules).

## 1. Scope, sources and authority

On 2026-12-14 the owner requested parallel experiments and sequential integration. Planning baseline `22393e38`. Admission under repository grace, receipt `785ad380df51e62f4e29335578ce1e20ebc6c766c43dccb58b023047f1c42bf6`.

| Obligation | Evidence |
|---|---|
| [#160](https://github.com/vasiloglou/dev-tools/issues/160) opening and criterion 1 | A1 records the existing application and baseline. A4 checks routing and preserves the new-app guard. |
| #160 criterion 2 | A1 maps every ID. A2 explains the host boundary. A3 proves the change. A4 owns the unsupported-requirement control and replays the extension provider case. |
| #160 criteria 3–4 | A2 proves preservation. A3–A4 demonstrate the change, regression and overwrite controls in both installations. |
| [Extension plan](../../gnd-application-extension/notes/gnd-application-extension-plan.md) and [contribution rules](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) | A4 preserves the existing routes, permissions and paired delivery. Both phases follow §8. |

## 2. Contract proposal and product behavior

Start with an explicit first-adoption request, approved plan and named target. Inspect the selected behavior, interfaces, sources, tests, bindings and ownership before writing.

| Observed target | Outcome |
|---|---|
| No model or prior integration artifacts, free destination and runnable checks | Run baseline tests on a copy. Proceed there only if they succeed. |
| A valid model with a working connection to the selected behavior and consistent ownership | Report that extension applies. Stop without writes. Extension needs its own explicit request. |
| Partial, conflicting or ambiguous evidence, occupied destination without a complete integration, or missing or failing required baseline | Identify the conflict and stop without writes. |

Map each approved ID to preserve or change, source evidence, implementation and expected result. Follow the pinned [recovery procedure](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/docs/guides/evolution-and-recovery.md) for the original behavior only. Verify the recovered claims, then compare the integrated candidate with the baseline before changing policy.

After validation, conformance and public-interface checks, apply only the approved diff to a freshly rechecked, unchanged target with a free destination. Recheck behavior and file scope on the applied tree. Keep unrelated files intact. Any regression, missing evidence, partial application or unresolved ID prevents completion.

## 3. Dependencies and artifact homes

The adoption plan gate and phase 1 are independent of extension. Phase 1 may overlap either extension phase on a separate branch and worktree. Use the pinned GND recovery tools, a standalone library fixture, `tests/test_gnd_application_adoption.py` and adoption’s own evidence. Keep the shared skill, extension tests, packaging, parity and public docs untouched. This phase tests the fixture directly, without the installed workflow.

Before the phase 2 spec ruling, require completed records for adoption phase 1 and [extension phase 2](../../gnd-application-extension/notes/gnd-application-extension-plan.md#4-phases-deliverables-and-criteria). Record both verified revisions in the phase 2 spec and require both as ancestors of the integration head. Check the delivered extension contracts and open findings, then replay the two focused test suites together. Stop on missing evidence, conflicts or regression. Extension close is independent of this gate.

Keep the original library fixture independent of GND. Archive its recovery bundle with frozen source evidence under `notes/phase-1/`. Deliver the current model and adapter with the application. Bind their revisions and verification results separately under `notes/phase-2/`.

## 4. Phases, deliverables and criteria

**Phase 1 · Recover and preserve.** A1 records a Python library application's renewal and summary behavior. A2 replaces only the renewal decision with GND. The loan inputs are native facts. No Python predicate is needed. Prove that the model controls renewal and that summary still works independently. Before its ruling, refresh the [earlier draft spec](phase-1-spec.md) against §3. Its extension-close prerequisite, shared test path and D3 dependency are superseded. Resolve integration details at the phase 2 gate.

**Phase 2 · Change the renewal rule.** A3 requires the integration gate in §3. Use the [pinned additive evolution path](https://github.com/vasiloglou/gnd-public/blob/391db8dea8f0fd488d1e07fce7fae34d3579bb52/src/gnd/evolve/service.py#L788-L871) with a reviewed preview. Add a new operation requiring positive facts for a current loan and an unreserved loan, leaving existing definitions intact. Switch the public renewal command to the new operation. Verify the invoked operation and result. Stop on refusal or drift and seek an owner ruling if the pin cannot support the change. A4 delivers the workflow and exercises §9 in both installations.

## 5. Documentation, skill and compatibility

Phase 1 documents only the fixture. Phase 2 reuses extension’s comparison and delivery infrastructure and updates the same shared skill and the discovery, adoption and GND application pages. Follow the extension delivery rules for sync, parity, release bump and rebuild. Keep explicit invocation in Claude Code and Codex. Verify `disable-model-invocation: true` and `agents/openai.yaml` with `allow_implicit_invocation: false` in both packages and sync examples.

## 6. Risks and required controls

- **False equivalence.** Change a cited source to invalidate recovery. Separately change the model and remove it to prove the host cannot silently substitute its old decision.
- **Denied renewal.** Preserve the host's denial message on stdout without publishing a renewal effect. GND decides eligibility. The host formats reported reasons by identity, giving overdue priority if both fail, regardless of report order.
- **Scope drift.** Compare the full file inventory and watch for attempted writes on refusals. Require a typed input, source and justification for any external Python observation in the extension replay.

## 7. Out of scope

Whole-application translation, destructive migration, direct generation into a live project, changing existing GND operations in place and weakening `gnd-application`’s empty-destination guard.

## 8. Execution, approval and review protocol

Use released dvtm with manual rulings. For plan and close use `review_tool.py` with an authorized reviewer in a different tool from the actual driver, at most high effort. The owner selected Gemini for these plan reviews only. Keep briefs, digests, responses and findings ledgers. Reproduce findings before triage. Budget two substantive reviews per draft sequence and apply the released convergence rules. Resolve blockers before the plan gate. Record the ruling against the exact plan digest.

Each phase requires admission, a current spec, hook readiness and an owner ruling before implementation. Require private token capture with a live entry check and verified completed turns, failing controls first, focused gates, independent diff and refactoring reviews and a numbered record. Apply [project gates](../../../../.devtools/project.md#gates), including recorded searches for new modules, index refresh and strict checks, commit checks and applicable safety and reachability evidence. Use beast-3 over SSH for any local CI. Check required GitHub jobs when applicable.

At close replay §9, reconcile both records and all open questions, review and obtain a separate ruling. Full CI runs once at close. No delegation, paid trials, commits or publication are authorized by this plan.

## 9. Per-phase verification

| Gate | Required result |
|---|---|
| A1–A2 | Verify all recovery claims. Match original outputs, exits and state for all four loan combinations, summary and invalid input. Missing model prevents renewal. Summary remains usable. |
| A3 | Only the current, reserved loan changes from approval to denial. Both overdue cases retain the original reason. No denied case produces an effect. |
| A4 | Exercise adoption success, regression, destination collision, unsupported ID, partial adoption and a repeat request per plugin. Require the §2 outcomes and replay extension controls including the original hidden-file refusal. |

Phase 1 requires this command to exit 0 on the independent fixture, with no extension files required.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q
```

At the §3 integration gate run the first command below against both sets of fixtures. In phase 2 an operator follows each plugin’s installed skill separately on fresh local copies and runs the real application. Automated checks compare the recorded results against independent expectations. Test both clients’ invocation policies offline. Live agent sessions are outside this gate. Bind each case to the installed skill digest, inputs, command, exit, effects and file changes. At delivery and close, supply the recorded trials to the focused application tests and require rejection of missing, stale or skipped cases. Ordinary test runs use self-contained fixtures. At delivery and close require every command below to exit 0.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
```

If native progression is selected, use this close declaration.

```text
dvt-close {"phases":["phase-1","phase-2"],"questions":["Which behavior moved into GND and which behavior stayed in the host?","Can a second run recognize the adopted model without overwriting it?"],"requirements":{"application":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q","delivery":"bash devtools/ci_local.sh parity"},"slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close","reason":"Focused application and delivery gates cover each phase."}}
```

## 10. Owner decisions and open questions

The proposed example is library renewal. Phase specs own exact fixtures and commands.

- Which behavior moved into GND and which behavior stayed in the host?
- Can a second run recognize the adopted model without overwriting it?
