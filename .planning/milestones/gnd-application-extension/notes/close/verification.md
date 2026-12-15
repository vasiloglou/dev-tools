# Close verification · gnd-application-extension

The owner approved the [plan](../gnd-application-extension-plan.md) on 2026-12-14 at SHA-256 `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b`. That gate supersedes the historical pending caption. See [auto intake](../auto-intake.md) for the delegated approval scope and independent reviewer. The two phase records and original plan gate record remain immutable.

The tested revision is `2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698`. All pytest commands ran on beast-3 with Python 3.11 and GND at 391db8dea8f0fd488d1e07fce7fae34d3579bb52. The final full suite used four pytest-xdist workers with load scheduling in a separate temporary directory. The separate delivery command used four workers with work stealing. Required replay ran separately on the same revision. The ordinary suite used fresh fixture evidence.

## Exit criteria and question sweep

**Does the extension preserve every unaffected case and file?** Yes within the approved badge trial. [Phase 1](../../002-phase-1.md) froze the original CLI, provider, native model and authored and generated inventory. B1–B5 stayed intact and R1–R2 distinguish the additional roster format from invalid or unavailable observations. The provider trial changes only the roster adapter. A bound Boolean membership query cannot supply U1 enumeration, so it stays explicitly incomplete. U1 is an expected limit of the example. The regression control must also be incomplete. These observations close E1–E3.

[Phase 2](../../003-phase-2.md) resolves the installed trials requested at phase 1. Both plugins preserved the entry command. The additive check-out caller removes only matching entries. It preserves unrelated entries and separates denial from unavailable input. The model trial changed only the model, two authored files, two derived artifacts and manifest. The original skill still stopped on a hidden file. The two clients require explicit selection. Packaging, sync, parity and the three discovery pages changed together. The application IDs and trial inputs under [phase 2](../phase-2/trials.md) discharge E4.

**Which model changes remain unsupported at the tested GND revision?** The plan's pinned policy permits the reviewed operation addition with compatible references. Changing an existing operation in place is outside that policy. No destructive migration or arbitrary schema edit is claimed. This milestone exercised only the approved addition and refused changed model, proposal and preview inputs. General migration stays out of scope.

**Review and prior questions.** The plan review requests for required evidence, conflicting or missing models and path escape are covered by the installed and focused controls. The phase 1 assumption that all array regressions would be classified independently of scope and the phase 2 assumptions about JSON-only populations, unavailable input, file modes and generated ownership were corrected without changing the plan. Both first reviews identified three issues. Gemini approved both repaired phases. The recorded controls include the failures before each repair. No unanswered plan or phase question, open blocker, plan amendment or follow-up assigned to this milestone remains.

**Limits.** The operator exercised packaged instructions on isolated copies with pinned GND. Live installations, an external provider service, destructive edits and first adoption are outside this close. The adoption branch independently consumed the verified phase 2 revision. No publication or merge to main is part of this ruling.

**Full-suite environment correction.** The first close attempt on this revision used pytest-xdist in PYTEST_ADDOPTS. The full command exited 1 after 5,779 successes, four skips and four failures. Two workflow routing subprocesses could not find rg. Two pytest-selection cases inherited parallel settings and lost the expected deselection summary. I put ripgrep 16.0.0 on the temporary environment's PATH and supplied parallel options directly to the outer pytest invocation. No application, test or skill was changed. I repeated the four failing cases with the entire provenance parameter set, then repeated the full gate on the same Git tree. The four skips are outside the focused application and delivery matrix.

**Parity timeout.** On the six-worker retry all four earlier failures cleared. One parity subprocess reached its 240-second limit in test_parity_qualified_skill_is_not_an_agent. The same case had succeeded in the first full run. It then exited 0 on its own in 64.96 seconds with separate temporary storage. The timing is consistent with contention on beast-3. The retry used four workers and separate temporary storage at the same revision. No timeout, test or expected result changed.

**Temporary Git directory.** The four-worker run cleared the parity timeout. Its one failure came from test_verified_native_public_anchor. In tests/test_tools.py, progress_files walks the entire project with rglob before filtering out Git metadata. A loose-object directory disappeared during that walk, before the refusal check ran. The disposable repository then reported 135 packed objects and zero loose objects. This is consistent with concurrent packing, though the deleting process was not observed. Both earlier full runs executed that case successfully. The serial rerun of tests/test_python_safety_workflow.py executed all eight cases and exited 0. Both test files are unchanged from origin/main.

I ran the full gate again without the adoption suite competing for resources. The pytest process inherited GIT_CONFIG_COUNT=2 with maintenance.autoDetach=false and gc.autoDetach=false so automatic maintenance could finish in the foreground. These settings did not persist. No assertion, application file or Git hook changed.

## Recorded inputs

All numbered records were compared with their original commits. The private audit recomputed each evidence SHA-256 from the Git blob at the recording commit. Revisions below refer to their own trees. Required trial replay also checks the adjacent capture bytes against new executions.

    a40d9f6999fd04be887f21394b6c59c225e973e61c9e730bb5dc3449bd4622ef  001-plan.md
    d670d78f4f621cf66af0172f890e858d5a9fc5c228681a25cbb408236dae67e9  002-phase-1.md
    25f25656df9b458fec10f2ceb8c0c18e077e17e19062be2f677c6a059a4fcbec  003-phase-2.md
    d51232a6f9579d1faa00344b93df6e589325e065cb62aa2deaa0d3484d18b994  notes/phase-2/dvtm.json
    041ee66db9fb433fb9fc9b1fa7d94823efbf0f45769f1a44b21f58159cc2504b  notes/phase-2/dvtp.json

## Executed cases

All 111 focused cases ran, matching the recorded phase 2 IDs. The ordinary full suite reported 5787 cases, 4 skipped. The following skip reasons come from JUnit. The complete XML stays outside Git.

- `tests.test_review_tool::test_panel_live_synthetic` — select the live synthetic node explicitly

- `tests.test_tools::test_changed_runs_when_the_base_has_no_catalog_under_a_folder_not_utf8` — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence (temporary path omitted)

- `tests.test_tools::test_changed_runs_in_a_project_whose_folder_name_is_not_utf8` — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence (temporary path omitted)

- `tests.test_tools::test_changed_prints_a_file_whose_name_is_not_utf8` — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence (temporary path omitted)

    f893ef4ab7d88fb1aed60a1d2f6857bf99708acbbcb323557f4a8537bd6c3b2f  app.xml
    1f54df257af59aba6ff0fe43f563af347d883a82eafc0b9fc3e775ba21968e8e  full.xml

## Earlier attempts and diagnostic runs

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
    4 failed, 5779 passed, 4 skipped in 5378.04s (1:29:38)
    exit 1
    SHA-256 8f2549d4a505e52873580d5830e727bbc2a93057519b4260c0b8d502257a7f81  initial/full.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_rehearsal.py::test_fresh_native_file_provenance tests/test_tools.py::test_phase_numbers_above_99_work_like_any_other tests/test_tools.py::test_plain_pytest_leaves_out_phases_that_are_not_complete -q --tb=short
    17 passed in 7.04s
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 6 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-suite.xml
    1 failed, 5782 passed, 4 skipped in 7182.93s (1:59:42)
    exit 1
    SHA-256 fef0352498b2197d8991f1ca1b9700d4ff0f54b667c95293d12ebae77694470b  attempt/full.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py::test_parity_qualified_skill_is_not_an_agent -q --tb=short --junitxml=../extension-eIsolated.xml
    1 passed in 64.96s (0:01:04)
    exit 0
    SHA-256 71bb29dde8d022adb22dc3262e303d70ad8e1281eb0eaf8e6ec72098c1b37b0c  eIsolated.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-clean.xml
    1 failed, 5782 passed, 4 skipped in 3982.04s (1:06:22)
    exit 1
    SHA-256 ed016c6262e69241a17bf672babc7d16ebaef180c417e8e6a2919a931ab15492  four-workers/full.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_python_safety_workflow.py -q --tb=short --junitxml=../extension-eAnchor.xml
    8 passed in 97.22s (0:01:37)
    exit 0
    SHA-256 e102a04442f5ec1eb6ecb07be82698e54370adb2948cb083c69bc3a005bd0243  eAnchor.xml

The final full run executed the same test IDs as the preceding full attempt. These previously failing IDs all ran successfully in the final suite.

    tests.test_plugin_parity::test_parity_qualified_skill_is_not_an_agent
    tests.test_python_safety_workflow::test_verified_native_public_anchor
    tests.test_tools::test_phase_numbers_above_99_work_like_any_other
    tests.test_tools::test_plain_pytest_leaves_out_phases_that_are_not_complete
    tests.test_workflow_routing_rehearsal::test_fresh_native_file_provenance[cat .planning/STATE.md; rg --files .planning | rg absent-1-expected2]
    tests.test_workflow_routing_rehearsal::test_fresh_native_file_provenance[command8-0-expected8]

## Final gate results

    DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 168.62s (0:02:48)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 47%]
    ........................................................................ [ 57%]
    ........................................................................ [ 67%]
    ........................................................................ [ 76%]
    ........................................................................ [ 86%]
    ........................................................................ [ 95%]
    ...............................                                          [100%]
    751 passed in 1472.54s (0:24:32)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=5ce656aad2f13ae78f0f007b0ef9e570e3527a1da1b29d975bb7a12715e29041
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-standalone.xml
    5783 passed, 4 skipped in 3217.14s (0:53:37)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    coders_tool.py check --base origin/main
    check: 5 commit(s) checked after origin/main, 0 refused
    exit 0

    python3 <private>/audit.py .planning/milestones/gnd-application-extension
    001-plan.md 268626a9f9fea39e672ffdb2f72f4af28dadffb1 7 digests verified
    002-phase-1.md b12f8aebd9df0e23bce310cc9b26710e90ff6c10 28 digests verified
    003-phase-2.md 2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698 56 digests verified
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/plan-r4 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2
    .planning/milestones/gnd-application-extension/notes/reviews/plan-r4: plan review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger
    .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1: phase review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger
    .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2: phase review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger
    .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1: phase review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger
    .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2: phase review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger
    exit 0
