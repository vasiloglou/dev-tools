# Phase 6 · Share execution and recovery

## 1. Status

Delegated approval (auto=true), 2026-12-13. The separate [ruling](phase-6-ruling.md) binds the scope and exact bytes.

## 2. Provenance

[Approved plan](plugin-feature-parity-plan.md) at SHA-256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. [Prior phase](../006-phase-5.md) at 2ab8b0706a10159d8753ec7141ac2e5e67dd358005ab3c7614d135fd2864d174. Base 0c2bbf7e9333cbd9ba00e695d81e3d97baf6136d. The first plan review predates the approved revisions. No independent opinion on this spec is implied. Admission for phase-06 exited 0 with ID bb8a40eb8ff43cee50982cab88bd44b5faa1ed7178ab06d96b22bc77c64c8923. Readiness and reach begin exited 0. Preserve both starting artifacts under phase-6/. Use the released workflow for coordination.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §4 | Make the five roles, pool limits, scoped diff gate, isolated trials, rehearsal, waves, adoption and deduplication work with both structures. |
| Criteria | 6A Complete serial and bounded parallel fixture runs. 6B Refuse out-of-scope edits, duplicate admission, unauthorized cost and mismatched receipts. 6C Resume interrupted work without replaying an accepted wave. |
| §9 quoted below | Each clause is selected in §8 on the proposed tree. |
| §§0–3 and prior record | The phase 5 record requires the fresh acceptance proof for a selected unit and a human DEC to change a lock. Plan §1 assigns agent-quality C6 and C7, held-by-checks O55.1 and O55.4, wave-adoption/002-verification and gap-wave-admission/004-issue-134 here. Prior CLI evidence and waivers cannot authorize a new cost or a later wave. Adopted candidates and later gaps still need independent scope and receipt checks. |
| §§5–6 | Inspect phase_tool commands for branches, deduplication, wave start, acceptance, adoption, trial and rehearsal, the native adapters, coder_pool, codex_gate, the five roles, both process-phase guides, implementing references, coders and trial guidance, package and toolchain inventory, selector and tests, phase, milestone and coder pages. |
| §§7–8 and 10 | Maintain authority and local scope. Apply the decisions in §7 below. |

> | 6 | T test_phase_round_checks.py test_phase_trials.py test_phase_rehearsal.py test_coders.py test_tools.py. Prove peak execution respects the configured limit and unauthorized starts and duplicate writes are zero. | Coders and trial owners |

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
- **The page that describes it is updated too.** Update affected pages with their behavior. The initial search of authored code, agents, examples, tests and docs found 126 files with namespace, workflow, launcher or template references. Repeat the search on the final tree and check the relevant sites in §3.

## 5. Goal

Expose the same execution controls through both plugins on a native milestone unit and on a roadmap. Exercise real local scope checks, bounded parallel and serial work, primary and trial separation, rehearsal, reviewed candidate adoption and interruption recovery without starting a paid tool.

## 6. Design

| Source | Receipts | Decision |
|---|---|---|
| skills/phase/process-phase/scripts/phase_tool.py and skills/phase/process-phase/scripts/milestone_state.py and skills/phase/process-phase/scripts/milestone_execution.py | bd34bbdd8aa44a7cacfc5471624194ab and c85f9347ec824fd0b831f5a90024731a | Adapt. Use approved native milestone progress as the wave identity. Preserve the roadmap audit and approved candidate protocol with exclusive admission and verified predecessor checks. b43ceeee08674b28b504f8e15f1d9be6 |
| skills/phase/process-phase/scripts/milestone_execution.py and skills/phase/process-phase/scripts/coder_pool.py and skills/phase/process-phase/scripts/codex_gate.py | dc1d807d3e25494e84c90ce1af6770af and 65b9a5fd2b2c4853b54e66fe6043900e | Reuse. Reuse existing pool resolution, trial restrictions and scoped round checks with native approved paths, accounts and budgets. e62efc845e1f4a03a93ef71ec6431aaa |
| skills/phase/process-phase/scripts/milestone_execution.py and skills/milestone/process-phase/SKILL.md and skills/phase/process-phase/references/implement.md | 8e5936411dbc4d3c8e679a3ccf932b52 and 87ed6cf0ab544cc0bd81f60474853522 | Adapt. Apply existing trial isolation, spend and rehearsal admission to explicit milestone tracks without authorizing providers. Keep role guidance shared. 7a1e9c7342864d81a01128a32ff0d022 |

Preserve the existing roadmap CLI, evidence and authority. Extend the explicit phase_tool.py milestone actions with an opt-in, approved execution declaration bound to a committed spec and the active phase identity. Add a sibling milestone_execution.py adapter as needed and register paired exports. Reuse the installed coder pool and scoped diff gate. Do not introduce a second roadmap. Keep standalone roadmap sync and unselected milestones working. Publish actionable instructions for all five existing roles with the explicit native unit, requirements, allowed paths, receipts, settings and limitations.

Require committed plan and approval identity, branch and checkpoint, declared tracks, scope, base revision, line budgets and non-overlapping ownership for concurrent writes. Bind each assignment and result to one unit, wave, track, role, input and candidate. Keep serial order, enforce the configured effective track and account caps and deny disabled or implicit tools. Exercise real offline disposable Git candidates. Compare actual changes to admitted paths and budget using the existing scope gate or its common implementation. Protect locks, project checks and required search and deduplication evidence, including combined candidates. Check the actual candidate, independent audit receipt and adoption decision before accepting recorded work. Inspect committed integration evidence without silently merging or changing branches.

Use exclusive durable admission before action, validate status, resume and accepted frontier against Git and immutable inputs, and refuse duplicate dispatch, wrong branch, stale receipt and replay. Rehearsal must bind the exact declared request, inputs, assets and authorized spend scope, including on resume. No optional invocation, payment, trial or user opt-in by default. Keep trials isolated from primary changes and require separate reviewed adoption. Include a practical supervisor protocol for running and verifying the tracks with existing tooling. Never auto-run commands from untrusted data. Require the final verified execution evidence at completion if selected. Ensure a later amendment, unrelated phase or later gap cannot reuse a stale approval.

## 7. Decisions

Retain D1 and D3. Select only offline synthetic workers and local Git operations in disposable project fixtures. No command from a receipt, real provider dispatch, live trial, payment, publish, remote push or real project merge. Preserve all existing independent decisions, per-account caps, hook and capture requirements.

## 8. Tests and selection

- 6A. Use temporary Git projects, both installed packages and the existing roadmap commands or focused roadmap tests. Exercise isolated native milestone tracks in serial and bounded parallel groups with synchronized offline workers. Measure observed peak, accepted candidate IDs and write counts against the configured limits. Exercise all five role handoffs, trial isolation, rehearsal, reviewed integration and optional selection.
- 6B. Assert no dispatch or protected mutation for over-cap, conflicting scopes, duplicate unit, unauthorized cost or trial, mismatched input or approval, stale branch or asset, wrong scope or budget, missing or invalid review, duplicate components or missing search evidence and unauthorized adoption. Check real diff bytes, receipts and exact refusals. Use positive controls including different units with the same number.
- 6C. Interrupt between admission, execution and acceptance. Verify durable recovery and no repeated acceptance, double write or rerun of a prior wave. Require the selected evidence before native completion. Check the unselected path.
- Run all five modules in the plan, the package, toolchain and graph consumers and affected direct checks. Use isolated pytest workers for long modules as appropriate. Keep plugin checkout fixtures separate from the long state run.

Run the selected direct and downstream tests below, in groups if needed. Every command must exit 0. Refusal cases inside the tests must observe the specific diagnostic, no unrelated refusal and unchanged owned files. Use Python 3.11 with pinned GND on PATH and the installed plugin P with the milestone notes N.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_round_checks.py tests/test_phase_trials.py tests/test_phase_rehearsal.py tests/test_coders.py tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py tests/test_own_index.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-6/reach-start.json" --summary
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 0c2bbf7e9333cbd9ba00e695d81e3d97baf6136d --strict
```

R1 and R6 require an independent inventory and a real absence control. R2 and R7 require client policy and qualified entry checks. R3 requires isolated paths and no fallback. R4 and R5 require comparison of owned bytes and denial without side effects. Invalidate results on a change to the selected code, generated files, settings, fixture, client metadata or relevant history. Recheck staged and cumulative evidence on a new target. No inherited green result. Full platform and historical lanes retain the project cadence.

## 9. Out of scope

No production worker, real paid rehearsal, trial, project opt-in, live client or automatic Git merge. The phase 7 evidence policy owns private capture, review and close gates in addition to this execution admission. Phase 8 owns prior project hand-off and migration. No conversion, publishing, remote changes, live client claims, trials or paid launches other than the one authorized phase diff review.

## 10. Size

Estimate 500–950 implementation lines, 350–700 test lines and 70–180 guidance lines. Count generated copies separately.

## 11. Approval instrument

Spec and named cases, without an optional spec review. The implementation sweep located the inputs, stable entry points, explicit refusals and executable checks above. Both plugins now expose all roles, pool and diff tools. The roadmap commands read phase directories and plan sets, so the native milestone entry needs the verified identity and committed declarations introduced in phase 4. The acceptance gate in phase 5 demonstrates historical replay and a selected optional contract. Verify caps and denials through the real entry point with deterministic no-cost workers and fresh projects. The mandatory review uses one read-only Claude Code round at high effort. Record measured driver entry and completion, review, regression evidence, refactoring decision, limits and open questions before advancing.

### Execution review repairs

Review 6-r1 requests eight dispositions. Reproduce F1–F8 against the candidate. Align Python audit rows with the precise question and preserve non-Python coverage. Bind accepted history to the exact admitted question and brief, with stable versioned validation instead of rerendering from current mutable wording. Recheck accepted work without private candidate refs in a clean clone. Retain verifiable candidate and base content or reachable proof, including per-track and combined audits and adopted trials. Preserve independent review and exact diff checks. Do not accept arbitrary digests when objects disappear.

Refuse conflicting paid rehearsal inputs before reservation or work. Preserve product movement checks across every approval amendment. An explicit clarification with unchanged execution inputs must not need a spurious extra product change. Retain scope control for material changes. Prevent completed reservations from blocking an unrelated unit after branch deletion. Keep pending reservations exclusive with actionable diagnostics. Process legal JSON Unicode strings without accidental line splitting in both declaration formats. Check related duplication observations. No actual trial, paid dispatch, secret data, client settings, live adopter repository or publication. Rerun the authorized focused modules.
