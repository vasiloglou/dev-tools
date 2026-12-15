# Close verification · gnd-application-adoption

The owner approved the [plan](../gnd-application-adoption-plan.md) on 2026-12-14 at SHA-256 `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7`. That gate supersedes the historical pending caption. See [auto intake](../auto-intake.md) for the delegated approval scope and independent reviewer. The two phase records and original plan gate record remain immutable.

The tested revision is `0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5`. All pytest commands ran on beast-3 with Python 3.11 and GND at 391db8dea8f0fd488d1e07fce7fae34d3579bb52. The final full suite used four pytest-xdist workers with load scheduling in a separate temporary directory. The separate delivery command used five workers with work stealing. Required replay ran separately on the same revision. The ordinary suite used fresh fixture evidence.

## Exit criteria and question sweep

**Which behavior moved into GND and which stayed in the host?** The original library had no model. [Phase 1](../../002-phase-1.md) verified the recovery claims and showed equivalent public behavior before changing policy. The original host validates input, dispatches, formats the result and supplies the independent summary. The model owns renewal eligibility and the renewal effect. Both input flags are available as native facts. There is no fallback decision. Changing the model changed the answer. With the model removed, renewal was unavailable and summary still worked. This resolves A1 and A2.

[Phase 2](../../003-phase-2.md) began from the clean, verified [two-parent integration](../phase-2/integration.md) and 184 executed baseline cases. The old operation and caller still work against the evolved model. The public caller now uses renew_available. Only a current reserved loan changes to denial. An overdue loan still yields the overdue message even if reserved and the verdict order is reversed. The real failed transition refuted the premise that its computed post-state must be empty. No denied call publishes the hypothetical renewal. Strict report rejection, contrary policy, missing model, changed request and both denial reasons have separate controls. This resolves A3.

**Can a second run recognize the adopted model without overwriting it?** Yes for both verified integrations. The [installed trials](../phase-2/trials.md) bind each installation to its own inputs and actual commands. A repeat checks the target on an isolated copy and reports extension applies without a writer call. The initial assumption that one exact tree identifies a working connection was refuted. The revised checks recognize the earlier equivalent integration and an unrelated file addition. They stop on partial or ambiguous adoption. A collision, missing baseline, unsupported ID, regression and target drift also produced zero writer calls. Eleven badge cases per plugin matched the extension evidence including the original new-app guard. This resolves A4.

**Review and prior questions.** Both predecessor revisions and all phase records were checked. The plan review follow-up on baseline failures, reservation sources, compatible references and drift is covered by phase 1 controls and the phase 2 preview and trials. Gemini approved both repaired phases. The first phase's truncated repair packet was retried with its repair diff in scope. The full delivery diff and separate repairs received independent review. No plan amendment or undisposed question remains.

**Limits.** No general migration guarantee is inferred from a pinned fixture. Untested models need their own conformance and public-call evidence. Protocol trials used local disposable copies and packaged procedures. No live client, live target, merge to main or publication is included.

**Full-suite environment.** The full invocation supplies worker and JUnit options directly to the top-level pytest command so that child processes can run their own selection checks. I supplied ripgrep 16.0.0 in the temporary test environment for the native routing cases. These controls do not alter the selected tests.

**Prior attempts and resource limits.** The first full run at this commit used six workers while another full suite ran on beast-3. Of 5,900 collected cases, ten failed. Six of the eight controller failures reported a deadline directly. Two workflow-routing guards also failed. All ten succeeded on the first serial rerun of both files. Two different routing cases failed during that rerun, then both succeeded while a third case failed on the narrower selection. A clean serial run in a separate temporary directory executed all 220 tests in both files with zero skips and zero failures. The report IDs match the first serial run exactly. No timeout, source, expectation or test selection was changed to get that result. Both files and the corresponding controller and routing code are unchanged from origin/main. The behavior is consistent with sensitivity to machine load. The exact cause of each guard refusal was not established. The full gate was then repeated at the same revision, with fewer workers and separate temporary storage. These 220 diagnostic cases are distinct from the 220 application cases.

## Recorded inputs

All numbered records were compared with their original commits. The private audit recomputed each evidence SHA-256 from the Git blob at the recording commit. Revisions below refer to their own trees. Required trial replay also checks the adjacent capture bytes against new executions.

    6e7d33155e03aba681d786c5474f4d0f5044dfb355ab48bdb3a1e0a3a16a13ed  001-plan.md
    e0decdf874b42b4c97e2170cfe0b5efb6575e7712650334f0d9498fef921ea98  002-phase-1.md
    f10e2d5d08ab89ea8197ac3c325f80218b34d9cc1a008aa8ac9475524735b8b0  003-phase-2.md
    63b036931074f67edf0aeb37c1c7f3d6a7995abd512ab15f6fadeb2422adbc1c  notes/phase-2/dvtm.json
    fbb7cdced870b23333dfe570a2aaec3e5b1a84495d9e7588808ad38b4717866b  notes/phase-2/dvtp.json
    85d860f7c695575b3daa3a94e478173eea640ec482e1c4bb7888c383289e9999  notes/phase-2/extension/dvtm.json
    264b673281b22b8761fdece33dcdce2278421e3a701de24052034900e6fe9c77  notes/phase-2/extension/dvtp.json

## Executed cases

All 220 focused cases ran, matching the recorded phase 2 IDs. The ordinary full suite reported 5900 cases, 4 skipped. The following skip reasons come from JUnit. The complete XML stays outside Git.

- `tests.test_review_tool::test_panel_live_synthetic` — select the live synthetic node explicitly

- `tests.test_tools::test_changed_runs_in_a_project_whose_folder_name_is_not_utf8` — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence (temporary path omitted)

- `tests.test_tools::test_changed_prints_a_file_whose_name_is_not_utf8` — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence (temporary path omitted)

- `tests.test_tools::test_changed_runs_when_the_base_has_no_catalog_under_a_folder_not_utf8` — the file system refuses a name that is not UTF-8: [Errno 92] Illegal byte sequence (temporary path omitted)

    83e74f68749c2bbf071086cfd17bff1817d4ca1d3458d35c15c98bc89f63f761  app.xml
    5b898a18a0fc99dbf3bd50ba81b467f4eb6bf63f6fa7890976f7aab31d4382d8  full.xml

## Earlier attempts and diagnostic runs

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 6 --dist load --maxschedchunk 4 --tb=short --junitxml=../adoption-suite.xml
    10 failed, 5886 passed, 4 skipped in 6943.38s (1:55:43)
    exit 1
    SHA-256 bc6cc311921bd7068cd706d6537cfa13d01abf709aae137af8e97f69d3cbfe86  attempt/full.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_workflow_routing_guard.py -q --tb=short --junitxml=../adoption-retry.xml
    2 failed, 218 passed in 402.42s (0:06:42)
    exit 1
    SHA-256 307510a31f12c5f3d50c3481ad82361c41aa171f0a8aed9bf651421e16c5ac7c  retry.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_guard.py::test_c3_stale_or_unknown tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan -q --tb=short --junitxml=../adoption-targeted.xml
    1 failed, 17 passed in 54.89s
    exit 1
    SHA-256 9324415ba9997bc3ef13a803f81a0062a07aa4121ef5b25f4fa3fb0656148cc1  targeted.xml

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_workflow_routing_guard.py -q --tb=short --junitxml=../adoption-aIsolated.xml
    220 passed in 465.71s (0:07:45)
    exit 0
    SHA-256 0ff7623f8b4077aaba7b8022d2ac40f8980072fa7dc2f6dd464c8df1cee74d16  aIsolated.xml

The final full run executed the same test IDs as the preceding full attempt. These previously failing IDs all ran successfully in the final suite.

    tests.test_usage_controller::test_deadline_with_full_input_pipe
    tests.test_usage_controller::test_t04_damaged_entry[foreign]
    tests.test_usage_controller::test_t04_damaged_entry[missing]
    tests.test_usage_controller::test_t04_damaged_entry[stale-turn]
    tests.test_usage_controller::test_t06_write_barrier[symlink]
    tests.test_usage_controller::test_t07_measured_edit
    tests.test_usage_controller::test_t09_corrupt_retained_state
    tests.test_usage_controller::test_t11_lazy_trace_before_edit[lazy-missing]
    tests.test_workflow_routing_guard::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-claude]
    tests.test_workflow_routing_guard::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-codex]
    tests.test_workflow_routing_guard::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-codex]
    tests.test_workflow_routing_guard::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-codex]
    tests.test_workflow_routing_guard::test_c3_stale_or_unknown[changed-claude]

## Final gate results

    DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 98%]
    ....                                                                     [100%]
    220 passed in 319.68s (0:05:19)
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
    ................................                                         [100%]
    752 passed in 1533.85s (0:25:33)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=e99857a4de62d4f7667b3aa20745fc516808a8e62e62ffa7dabac8c4172ecb23
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../adoption-clean.xml
    5896 passed, 4 skipped in 4330.81s (1:12:10)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    coders_tool.py check --base origin/main
    check: 10 commit(s) checked after origin/main, 0 refused
    exit 0

    python3 <private>/audit.py .planning/milestones/gnd-application-adoption
    001-plan.md cf581af66ceb6ddebc0a1a236ef104db2f304f43 7 digests verified
    002-phase-1.md 7994e6df2c72c63c2afb7d2791eac04363aa848c 44 digests verified
    003-phase-2.md 0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5 50 digests verified
    exit 0

    review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/plan-r4 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2
    .planning/milestones/gnd-application-adoption/notes/reviews/plan-r4: plan review by agy (gemini-4-neon-high), done, 1 finding(s) in the ledger
    .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1: phase review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger
    .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2: phase review by agy (gemini-4-neon-high), done, 1 finding(s) in the ledger
    .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3: phase review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger
    .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1: phase review by agy (gemini-4-neon-high), done, 2 finding(s) in the ledger
    .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2: phase review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger
    exit 0
