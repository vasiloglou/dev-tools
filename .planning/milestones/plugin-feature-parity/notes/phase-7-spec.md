# Phase 7 · Share verification and review

## 1. Status

Delegated approval (auto=true), 2026-12-13. The separate [ruling](phase-7-ruling.md) binds the scope and exact bytes.

## 2. Provenance

[Approved plan](plugin-feature-parity-plan.md) at SHA-256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. [Prior phase](../007-phase-6.md) at 1280b5746994255b14410cba70b42d635a8213c8b671a61f4077122a35baf024. Base d421fc3a51cdfb75ec2befd1d2a8d52568c6c7a9. The first plan review predates the approved revisions. No independent opinion on this spec is implied. Admission for phase-07 exited 0 with ID 595442bd641a065cb19ed79d25070be7160996a1f32c88ae941fdb1208a7ce74. Readiness and reach begin exited 0. Preserve both starting artifacts under phase-7/. Use the released workflow for coordination.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §4 | Connect token checks, Python safety, evidence and verification selection, findings, refactoring, numbered records, question sweep, issue routing and close. |
| Criteria | 7A Enforce selected gates with both structures. 7B Preserve stronger existing defaults and consent. 7C Missing required review, capture or unresolved blocking finding prevents completion. |
| §9 quoted below | Each clause is selected in §8 on the proposed tree. |
| §§0–3 and prior record | Plan §1 assigns ask-phase-capture-hooks/003-close, enforce-phase-token-tracking/003-phase-1-review-repair and auto-workflow-gates/003-close here. Native execution and setup establish neither captured usage nor a successful independent review. The journal remains private. Preserve gaps and require a completed observed implementation run. Keep the selected lock and execution evidence from phases 5 and 6 and the original approval and recovery rules. |
| §§5–6 | Inspect both native completion paths and their admission and approval settings, usage_capture.check_phase, the verification-selection reference, trusted Python safety and reach triggers, review_tool status and findings, panel gating, refactoring, question sweep, numbered record and close guidance, issue policy, role references, toolchain and inventory and all corresponding documentation. |
| §§7–8 and 10 | Maintain authority and local scope. Apply the decisions in §7 below. |

> | 7 | T test_review_tool.py test_usage_capture.py test_python_safety_workflow.py test_plugins.py. Compare normalized evidence, exit and refusal outcomes. Offline tests cannot satisfy real independent reviews. | Reviewers and owners |

## 4. Standing design rules

- **Every feature ships twice from one source.** Use the common authored inputs identified below and verify each installation alone. Compare both refusal and success paths.
- **Preserve both contracts.** Respect saved workflow, project settings, explicit invocation and existing roots. A namespace alone never converts an existing project.
- **Verify an installation in isolation.** Exercise Codex and Claude Code delivery metadata in disposable projects with no sibling plugin. Keep setup and run evidence separate.
- **Preserve authority.** No automatic grant, capture opt-in, trial, payment or publication from a newly delivered file. Preserve owner and delegated rulings.
- **A script change comes with a test.** Exercise the named functions through the public checks in §8. Require a pre-fix failure for repairs.
- **The plugins are rebuilt, and released under a new version.** Use release_plugins.py bump for a delivered change. Commit the version, generated output and updated component index. No tag or publication.
- **A wording change says what prompted it.** Tie amended guidance to the observed installation or workflow gap in comparison.md.
- **Shared skills stay general.** Leave repository-only contribution and review requirements in the project files.
- **Both agents read the same file.** Preserve shared skill bodies, launchers and settings for both clients. Test any named invocation-policy difference.
- **Captures on the site are real output.** Retain observed transcripts or regenerate from actual commands. No synthetic captures.
- **The page that describes it is updated too.** Update affected pages with their behavior. The initial search of authored code, agents, examples, tests and docs found 127 files with namespace, workflow, launcher or template references. Repeat the search on the final tree and check the relevant sites in §3.

## 5. Goal

Make selected verification, review and completion controls available and enforceable from both plugins for native roadmaps and native milestones. Missing required observations and unresolved blocking findings prevent completion. Keep all existing defaults, stronger project policy, cost and consent decisions.

## 6. Design

| Source | Receipts | Decision |
|---|---|---|
| skills/phase/process-phase/scripts/phase_tool.py and skills/phase/process-phase/scripts/milestone_state.py and skills/phase/process-phase/scripts/phase_verification.py | a56876109b6d4fe4b8a2501f2d663fc7 and 90019a5ae304433caf894e48a9b5a66c | Adapt. Use the same verification checks from the native completion paths. Preserve existing default gates, scope, revision and independent project safety policy. 59a7b6e587eb4ca4a92f84f3023245ce |
| skills/milestone/process-phase/scripts/review_tool.py and skills/phase/process-phase/scripts/phase_verification.py | aadc26c2393e47bf8486677c7f7f6b59 and a4a8fac2801d44b183682378a2629c42 | Reuse. Read the existing review format with its independent status and findings checks. Do not invoke a reviewer or issue implied approval. 9f5ace618f3d415b89a050eda49e7e06 |
| skills/coders/scripts/usage_capture.py and skills/phase/process-phase/scripts/phase_verification.py | b019c6ead2bb4c4185c3c232955ad3c6 and b446ce95e66943c0b7ce5769df83f4ba | Reuse. Verify the explicitly selected private driver evidence through the installed check. Publish only the minimal unit-scoped result, never private traces. bc4c9a4e0d224905aa0f5aa0e9fecf57 |
| skills/milestone/process-milestone/SKILL.md and skills/handle-issue/SKILL.md and skills/phase/process-phase/scripts/phase_verification.py | 21b79425ed0b4360929828f5bc249dba and 638fbcb84a1849f4902b7de348384d5a | Adapt. Apply the policy floor to the selected review, capture, safety, refactoring and close evidence. Preserve independent consent and the issue workflow. 11de6feb63c1424b87f89ca4a2b18d80 |

Adapt the existing phase_tool completion paths and an adjacent phase_verification.py helper for the shared evidence contract. Use the native roadmap approval and a committed scoped opt-in for stronger optional gates. Preserve roadmap policy on code review, regression and evidence. Keep the milestone’s mandatory independent review, refactoring, private capture and verification selection as the floor for new native progression. Preserve already completed historical units and existing manual coordinators without silently weakening them. Use explicit evidence versioning or migration if needed. Respect native project settings, active branch, milestone, canonical phase, revision and selection and protect against deletion of a chosen contract. Avoid a second copy of state or reinterpretation of planning files.

Read and verify the existing independent review instrument, bound brief, reviewer identity, exact reviewed scope, findings ledger and permitted dispositions. Require a valid panel where policy requires one. A missing, unresolved, invalid or blocking result must deny completion with an actionable diagnostic. Keep the distinct refactoring decision, selected focused and slow-cadence evidence, numbered record and issue boundaries. Carry a question sweep to close with explicit answers, assigned residuals or accepted deferrals and a distinct independent close review and close ruling. Document and check the real entry points and evidence artifacts. Close verification must not send, publish or issue payment.

Use the existing usage_capture completed-run semantics with explicit private inputs at live finalization. Do not discover personal journals, infer consent or store raw data in a Git artifact, log or diagnostic. Maintain public replay from immutable minimal attestations without requiring another project’s journal or replaying paid work. Respect existing opt-in, session, harness, active binding and interruption requirements. Apply the existing Python safety and reach gates wherever configured at the trusted base, including effective settings changes. No arbitrary execution of commands from an evidence file. Keep gates and historical review separate.

## 7. Decisions

Retain D1, D3, D5 and D7. Preserve mandatory milestone review, capture and refactoring and distinct roadmap defaults. No new automatic review, capture, paid action or issue posting. Fixture-only journals, reviewers, controls and evidence. Existing milestone usage under the released coordinator is unchanged.

## 8. Tests and selection

- 7A. In tests/test_review_tool.py, test_usage_capture.py, test_python_safety_workflow.py and test_plugins.py and the affected native tests exercise both isolated installations and both native structures. Compare normalized identities, commands, selected gates, exit outcomes and refusal reasons. Demonstrate healthy verified completion, record, question disposition and close where applicable. Exercise real helper boundaries on local fixture data and overrides.
- 7B. Keep stronger defaults and selected project checks. Test configured Python safety, verification selection and invalidation, disabled consent or wrong driver, stale or missing evidence, scope mismatch and recovery. Assert no secrets or private paths leak. Exercise issue guidance without posting.
- 7C. Remove the required review, completed observation or positive evidence, introduce open blocking findings, a wrong unit, stale review or an unanswered close question. Require nonzero refusal before completion writes. Restore the intended evidence and demonstrate recovery. Check unchanged ledger and project status on refusal. Existing versioned records and native unselected behavior must remain readable.
- Keep fixture review answers separate from the single real authorized review. Run affected package, toolchain, index and phase consumer modules using parallel pytest workers for long modules where appropriate. Isolate the package selection from checkout-heavy runs.

Run the selected direct and downstream tests below, in groups if needed. Every command must exit 0. Refusal cases inside the tests must observe the specific diagnostic, no unrelated refusal and unchanged owned files. Use Python 3.11 with pinned GND on PATH and the installed plugin P with the milestone notes N.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_usage_capture.py tests/test_python_safety_workflow.py tests/test_plugins.py tests/test_tools.py tests/test_toolchain.py tests/test_own_index.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-7/reach-start.json" --summary
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base d421fc3a51cdfb75ec2befd1d2a8d52568c6c7a9 --strict
```

R1 and R6 require an independent inventory and a real absence control. R2 and R7 require client policy and qualified entry checks. R3 requires isolated paths and no fallback. R4 and R5 require comparison of owned bytes and denial without side effects. Invalidate results on a change to the selected code, generated files, settings, fixture, client metadata or relevant history. Recheck staged and cumulative evidence on a new target. No inherited green result. Full platform and historical lanes retain the project cadence.

## 9. Out of scope

The completion controls do not replace human decisions, client consent or the real review. No private driver data in Git, optional paid instruments, live trial, actual issue action, release, migration of existing adopter projects or historical rehearsal. No conversion, publishing, remote changes, live client claims, trials or paid launches other than the one authorized phase diff review.

## 10. Size

Estimate 450–900 implementation lines, 350–700 test lines and 70–160 guidance lines. Count generated copies separately.

## 11. Approval instrument

Spec and named cases, without an optional spec review. The implementation sweep located the inputs, stable entry points, explicit refusals and executable checks above. The existing completion paths and status readers already cover native unit identity, approval, lock and execution. The missing link is verified final evidence. The roadmap complete path performs configured safety and reach checks. The milestone coordinator calls independent tools and retains private capture. Bind public receipts to the verified scope, keep fresh checks at live finalization and honor prior historical verification. Explicit test fixtures must exercise the same refusal logic. The mandatory review uses one read-only Claude Code round at high effort. Record measured driver entry and completion, review, regression evidence, refactoring decision, limits and open questions before advancing.

### Review repairs · phase-7-r1

Reproduce F1–F10 with isolated local cases before accepting any repair. Extend the verification adapter, the native parser, shared review helper and local fixtures as needed. Both packages must support forward recovery after a refusal, ordinary text and raw changes, unambiguous finding declarations and legitimate record blocks. Keep log files private. Validate product links by Git metadata without following them or relaxing evidence paths. Exercise public replay with untrusted receipts, wrong repair ancestry and policy introduction. Reject collection aliases in both input contracts. Repeat the selected module and generation gates.

Public replay must check every public predicate available historically, including review, verdict, ledger and patch. A private operation cannot be authenticated from untrusted repository bytes alone. At a live completion boundary require actual evidence where applicable and document the difference between private observation and public consistency. Preserve offline replay without claiming private proof or re-running paid tools. Do not create a new trust service or signing system.
