# Phase 5 · Lock and select acceptance tests

## 1. Status

Delegated approval (auto=true), 2026-12-13. The separate [ruling](phase-5-ruling.md) binds the scope and exact bytes.

## 2. Provenance

[Approved plan](plugin-feature-parity-plan.md) at SHA-256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. [Prior phase](../005-phase-4.md) at b2405779eabf57a906df124bc0a260a987aa6f3d18a3e3ccd49ced7e783e5b1b. Base be85f789afb8357591ee3d857fb2f3898c45c70b. The first plan review predates the approved revisions. No independent opinion on this spec is implied. Admission for phase-05 exited 0 with ID 8f1af25c85f12cf9d6880a78bee05678b8d27b3d4210f17c2719fac42669831c. Readiness and reach begin exited 0. Preserve both starting artifacts under phase-5/. Use the released workflow for coordination.

## 3. Obligations

| Source | Discharge |
|---|---|
| Plan §4 | Adapt phase-tests, test selection, golden checks and lock transitions to roadmap criteria or approved milestone specs. |
| Criteria | 5A Demonstrate meaningful red, lock, focused green and selection in each mode. 5B Reject collection errors, drift and foreign locks. 5C Explicit re-lock invalidates affected evidence and preserves unrelated units. |
| §9 quoted below | Each clause is selected in §8 on the proposed tree. |
| §§0–3 and prior record | Phase 4 supplied explicit native approval and progress checks. Phase-tests Rules 7 and 8, gap-wave-admission/003-issue-132.md and the verification-selection reference separate fresh selection from approval and evidence. A collected name alone supplies no execution. Preserve each earlier mandatory default, the tagged migration and explicit controls. |
| §§5–6 | Inspect phase-tests, the test writer, both process protocols, phase_selection.py, cmd_testlock, fixture inventory, check_testlock and golden-diff, the native state adapter, package inventory, tools, plugin and toolchain tests, documentation and any selector examples. Include strict index consumers for new edges. |
| §§7–8 and 10 | Maintain authority and local scope. Apply the decisions in §7 below. |

> | 5 | T test_phase_selection.py test_tools.py. Run isolated pytest with two identically numbered units and count selected cases. Demonstrate changed locks block and authorized repair restores only the intended unit. | Acceptance authors and CI |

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
- **The page that describes it is updated too.** Update affected pages with their behavior. The initial search of authored code, agents, examples, tests and docs found 125 files with namespace, workflow, launcher or template references. Repeat the search on the final tree and check the relevant sites in §3.

## 5. Goal

Run acceptance tests against a native roadmap criterion or an explicitly opted-in milestone spec from either plugin. Isolate identical phase numbers, verify the selected tests really run, lock helpers, data and goldens, and reject drift or unauthorized re-locks.

## 6. Design

| Source | Receipts | Decision |
|---|---|---|
| skills/phase/process-phase/scripts/phase_tool.py and skills/phase/process-phase/scripts/milestone_state.py and skills/phase/process-phase/scripts/milestone_tests.py | 6e0d4d0077de4eff94bd9bf849eed93b and e46b985de8404041a7714a72f0fe6fbb | Adapt. Share fixture and golden verification with the approved native unit. Use the existing status and approval checks before accepting a lock or transition. 829778efb9644730ae18b7619b5b427a |
| skills/phase/pytest/phase_selection.py | 0326494250f1447496726381d1545d45 and 32569d2623f44abbb8631705bf49da0e | Adapt. Retain roadmap defaults and add explicit isolated milestone selection keyed by both name and phase. b615a621660d49228ab7e016232c0bba |
| skills/phase/phase-tests/SKILL.md and agents/phase-test-writer.md and skills/milestone/process-phase/SKILL.md | e9c9c6c287d545fc8b5b51b28ebbb475 and a1475d817ede4ed7a11ba50abe37f881 | Reuse. Use the existing test-first protocol and role with native milestone requirements, explicit authorization and a separate lock per unit. fd89e931bf0d4a8a8eace7de935e30ec |

Keep existing roadmap naming, inserted phases, explicit pytest paths, plain completed-phase selection and commands intact. Extend the shared pytest plugin with explicit named milestone selection and a documented path convention under the configurable acceptance directory. The milestone name and canonical phase form the identity. Selecting one unit must never silently include an identically numbered sibling or an unrelated explicitly named path. Preserve settings and scoped roots. Keep unfinished milestone tests out of the ordinary regression set and document selection after completion.

Use phase_tool.py milestone and the committed native approval from phase 4 as the binding. Add a sibling milestone_tests.py helper if needed. Register paired exports and keep roadmap sync working with no milestone helpers. Support a declared optional locked acceptance contract tied to exact approved requirements and test cases. Consume existing progress rather than creating a roadmap. Record a meaningful failing test before the initial approved lock. Require real executed test outcomes with selected node IDs and evidence of the intended failure. Collection, import failure during collection, fixture setup failure, empty selection, deselection, skip, unrelated failure or a stale report cannot establish the selected red or focused green. Do not run commands read from an untrusted receipt. Grant no automatic test execution or consent. Document how the authorized owner or delegated gate validates intended assertions.

Require an exact unit, approval, source and fixture inventory, including helpers, directory membership and declared goldens, with checks for new, deleted, changed or unsafe paths. Use native base and declared golden paths to refuse undeclared changes. Keep one initial lock and require a committed human-authorized decision for any replacement under phase-tests Rule 8, even in auto mode. Verify both prior and replacement bindings. Re-lock invalidates old execution evidence. The affected unit requires fresh focused evidence before completion. Keep all unrelated units and prior history intact. Check the selected optional contract in the completion path, including historical verification, without weakening existing record, approval and recovery controls. Fixtures must demonstrate the workflow from the installed delivery with no sibling plugin.

## 7. Decisions

Retain D1, D3 and D7. An optional milestone lock is selected by the approved spec and bound explicitly. Existing roadmap gates remain mandatory. First lock follows established scope. Require a separate human ruling and DEC for replacement. No delegated change to existing locked tests in this repository.

## 8. Tests and selection

- 5A. In tests/test_phase_selection.py and tests/test_tools.py use disposable isolated pytest projects and actual installed launchers from both plugins with ordinary, roadmap and two equally numbered milestone units. Assert exact node IDs, executed counts, meaningful red, approved initial lock, successful verification, implementation change and focused green. Check both structures including native custom settings and documentation.
- 5B. Reject an empty run, collection error, skips, wrong case, stale proof, lock from another unit, undeclared additions, path and fixture changes, tampered golden and unauthorized replacement without advancing state. Verify refusal messages, exit codes and unchanged protected bytes. Keep existing roadmap refusal behavior.
- 5C. Exercise an explicit owner-approved DEC re-lock in fixtures with new proof, require old green to fail, and verify unaffected identities and evidence. Check end-to-end completion with the accepted lock and the historical record and with the proof withheld.
- Select paired export, toolchain and index test modules in addition to the two direct modules. Use isolated pytest workers for long modules when needed, retaining every case and checking skips.

Run the selected direct and downstream tests below, in groups if needed. Every command must exit 0. Refusal cases inside the tests must observe the specific diagnostic, no unrelated refusal and unchanged owned files. Use Python 3.11 with pinned GND on PATH and the installed plugin P with the milestone notes N.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_selection.py tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py tests/test_own_index.py
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
"$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-5/reach-start.json" --summary
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base be85f789afb8357591ee3d857fb2f3898c45c70b --strict
```

R1 and R6 require an independent inventory and a real absence control. R2 and R7 require client policy and qualified entry checks. R3 requires isolated paths and no fallback. R4 and R5 require comparison of owned bytes and denial without side effects. Invalidate results on a change to the selected code, generated files, settings, fixture, client metadata or relevant history. Recheck staged and cumulative evidence on a new target. No inherited green result. Full platform and historical lanes retain the project cadence.

## 9. Out of scope

Deployment and real-project adoption of acceptance workflows, real re-locks, automated cost and optional trials are excluded. Phase 6 owns execution waves and phase 7 owns the broader cross-workflow evidence policy. No conversion, publishing, remote changes, live client claims, trials or paid launches other than the one authorized phase diff review.

## 10. Size

Estimate 300–700 implementation lines, 250–550 test lines and 60–140 guidance lines. Count generated copies separately.

## 11. Approval instrument

Spec and named cases, without an optional spec review. The implementation sweep located the inputs, stable entry points, explicit refusals and executable checks above. The current standalone selector reads roadmap STATE.md and NN alone. The phase 4 adapter now checks immutable committed decisions and historical evidence. Bind the optional acceptance gate to that existing unit identity. The tests can control collection and actual case outcomes in disposable projects before any user project opts in. The mandatory review uses one read-only Claude Code round at high effort. Record measured driver entry and completion, review, regression evidence, refactoring decision, limits and open questions before advancing.

### Review repairs for executed evidence and historical locks

Review 5-r1 requests eight dispositions. Reproduce each before repair. Exercise red and green against the committed tree with an explicit authorized pytest invocation, isolated from untracked or ignored helper imports and independent of the source checkout. Prevent both added and changed files from falsely satisfying the proof. Exclude inert interpreter caches from live drift without trusting ignored test sources. Keep selected module behavior and fixture inventories strict. Restore existing roadmap lock semantics for legacy locks and opt into exact directory inventories for new locks. Leave unrelated and ordinary acceptance folders visible.

Replay completion from the verified historical state and preserve the landed record. Later shared configuration, fixtures and goldens must not revoke completed units. Isolate unrelated concurrent units. Where an active unit genuinely consumes a changed shared input it must obtain fresh evidence. Do not allow edits to protected evidence or a unit’s own frozen contract to go unnoticed. Explicitly reject ambiguous acceptance markers and preserve explanatory prose. Check supported call-time red outcomes and document any unsupported runner behavior.

Capture actual pytest observations in the committed proof. Verify those observations against the bound inputs and selection. A predictable note derived only from an approval is insufficient. Do not execute arbitrary saved commands or silently opt anyone in to replay. Provide a way to explicitly recheck from the committed inputs. Distinguish an observable execution record from protection against a deliberate forgery of every artifact and history. Preserve project owner and review controls. A trusted external signer and mandatory key setup are out of scope. Recheck direct and affected consumer modules, full selection in temporary projects and both comparator lanes.

### Runtime compatibility

The final tools module using uv run --no-project --python 3.11 --with pytest --with pytest-xdist reported 42 acceptance failures. A separate uv run --no-project --python 3.11 --with pytest diagnostic showed pytest installed through an additional interpreter site-packages root, while an isolated child limited to sysconfig purelib could not import it. Add regression coverage and support the invoking interpreter’s trusted package directories, preserving isolation from project and user imports, plugin autoload and checkout state. Recheck the ordinary project command and the selected modules.
