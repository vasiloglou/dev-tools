# Phase 1 implementation checks · 2026-12-16

The [owner gate](../../notes/phase-1-gate.md) covers implementation and local commits. These notes cover the [spec](../../notes/phase-1-spec.md) through `d61d6831`. Independent diff review, refactoring review and the numbered phase record remain open. No workers were dispatched by the preview. No live route was qualified and no release was published.

## Observed implementation

The released dvtm 0.2.45 controller used Codex CLI 0.177.4 and gpt-6.2-astra. All eight completed turns had matching observed completion checks with no trace issues. The two refusals had no measured run and remain charged. Ten reservations consumed the original two, the pinned five and three of the four authorized in the extension. No reviewer launches.

| Ledger | Qualification observations | Implementation observations | Refused before entry |
|---|---:|---|---:|
| Original | 1 | 26 for the fixture harness | 0 |
| Private pin | 1 | 16 for the reader, 32 for packaging | 2 |
| Extension | 1 | 28 for native verification, 4 for repair | 0 |

The two configuration comparisons differed from the qualified fingerprint. A new qualification preceded the native work. Each successful implementation had verified entry, measured stop and completion. The supervisor applied the measured edits, generated plugin copies and index files, maintained digest pins and evidence, ran checks and committed. Rechecked each completed row with the released `usage_capture.py check --journal JOURNAL --repo ROOT --milestone parallel-milestones --phase phase-1 --harness codex --session SESSION --completed RUN`. All exited 0. The sessions, journals and transcripts stay private.

## First proof and subsequent repairs

[Initial failures](first-run.md) precede the implementation. The first successful pair on beast-3 finished at 23:44 EST on December 15, about 30 minutes after the spec ruling and 22 minutes after the measured route ruling. The initial pair took 45.19 seconds. The [repeat on the ordinary reader](runs/g1.txt) took 14.04 seconds. The [final pair](runs/g1-native.txt) took 20.42 seconds. Each exited 0 against the unchanged [approved answers](../../notes/phase-1-answers/README.md). Only phase 1 of rule-backends became eligible. The two later phases still awaited their immediate predecessors and the last also awaited PyRel and Soufflé.

The installed example matches the approved manifest byte for byte. The harness reads the frozen corpus directly from the milestone notes and builds disposable writer and observer worktrees under pytest's temporary directory. There is no separate tests/fixtures/process-roadmap copy. New cases keep the initial answers unchanged.

* The ordinary reader in `ccb9009e` had SHA-256 `6738ee9e8e98b35b26f824875c6d68f8b268f1f314504abe3b586efc07d23288`. All 79 preview cases exited 0 in 388.52 seconds. Both missing-refusal mutations first exited 1 in 38.58 seconds on the absent roadmap probe. After wiring the probe, the nine direct packaging cases exited 0 in 27.29 seconds. The 423 downstream cases exited 0 in 742.43 seconds. Stopped the superseded packaging run after 24 cases when the native integration changed its inputs.
* The first installed native success case exited 1 against the ordinary reader. The first integration then reported a verification wait in all eight native cases. Git supplied a binary object ID and the installed review reader opened a write end of a pipe for batch input. Decode the arguments before comparison and allow a write-only file descriptor only when it is a FIFO. Retain the ban on writing files. The same 11 native, starting-ref and artifact cases exited 0 in 118.21 seconds. Both installations now accept the complete proof and withhold the result for an absent marker, absent committed inputs or a changed native citation.
* Reader SHA-256 for `d61d6831` is `4f0ad9218e78ca2c3a0a675a1af44ca109c6a4100ea910af3f5b9b3fc9ef439d`. The staged tree on beast-3 matched the commit tree `7af36e6c3777097d43cbf4f3c5f2f86dc0b7b260`. The merge base of origin/main and HEAD was `31a88c748421527cfab973edaedd1bf3bc7d737a`.

## Verification commands

All focused CI used beast-3 with a prepared project environment, Python 3.11.18, pytest 9.2.0 and GND 0.7.4. The packaging run distributed all 805 cases across five pytest-xdist 3.9.0 workers with default selection. The full suite stays on milestone-close cadence.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py::test_early_duckdb_preview -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -k "installed_native_completion or starting_ref or committed_copy" --tb=short -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py::test_roadmap_probe_rejects_missing_refusal --tb=short -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py::test_roadmap_probe_rejects_missing_refusal tests/test_plugin_parity.py::test_independent_cases_cover_the_verified_union tests/test_plugins.py::test_roadmap_preview_invocations tests/test_plugins.py::test_paired_catalog tests/test_sync.py::test_roadmap_preview_uses_synced_delivery --tb=short -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py tests/test_workflow_routing_setup.py -q
uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -n 5 -q --tb=short --durations=8
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --strict --base HEAD
uv run --no-project --python 3.11 python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/parallel-milestones/evidence/phase-1/reach-start.json --summary --output ../reach.json
uv run --no-project --python 3.11 python devtools/release_plugins.py status
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python plugins/dvtm/skills/process-phase/scripts/phase_tool.py status --planning --milestone parallel-milestones --phase phase-1 --format json --base "$(git rev-parse d40bc642)" --candidate "$(git rev-parse d61d6831)"
~~~

The build and merge-base inventory checks exited 0 in 0.49 and 0.23 seconds. Offline parity exited 0 in 203.43 seconds with 8 solo, 12 dual, 201 paths, 57 executable pairs, 0 skipped, SHA-256 `597a2ceb64ed8203c6267c45403f24beed92dfbda35a3a724232f66bc1c9e116`. The strict index and changed checks exited 0 in 0.79 and 20.26 seconds. The release subsystem advisory reflects the changed parity pins. Inspection confirmed both callers require the same runner, cases and summary. Release status exited 1 in 0.79 seconds as expected for unpublished 0.2.48 ready after merge.

[Ordinary](runs/preview-reach.json) and [native](runs/native-reach.json) phase reachability checks each exited 0 after binding the reviewed build replays to the corresponding candidate. Each reports 13 cumulative and 13 local obligations with zero missing. The staged native check exited 0 in 27.27 seconds.

The full G1 preview selection exited 0 with 90 cases in 1,145.66 seconds. The repeated O2 selection exited 0 with 423 cases in 863.73 seconds. The commit range through `d61d6831` exited 0 in 276.65 seconds.

## Packaging regression and reruns

The five-worker packaging command exited 1 after 3,896.21 seconds. Of 805 cases, 800 succeeded. The first-release, setup mutation and successor migration cases reported a 240-second timeout in the dvtp probe. Two other release cases observed no first tag in their disposable repository after an unchecked tag command. They did not retain the command's stderr, so the cause of those two failures is unconfirmed. The first-release dry run also exited 0 when repeated in its disposable repository.

Reran only the five failing nodes in two concurrent jobs on the same tree with the same worker timeouts. No assertion, code, fixture or timeout adjustment. All 805 cases have a successful result across these runs. The first invocation did not exit 0.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py::test_a_change_needs_a_bump_before_it_can_be_tagged 'tests/test_plugin_parity.py::test_feature_mutations[r2-text-setup]' -q --tb=short
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py::test_the_first_release_tags_the_version_in_the_tree tests/test_release_plugins.py::test_nothing_to_release_without_a_plugin_change 'tests/test_release_plugins.py::test_parity_release_migration[successor-True-True]' -q --tb=short
~~~

The two-case job exited 0 in 531.64 seconds with one pytest temporary-directory cleanup warning. The three-case job exited 0 in 571.17 seconds. Lower concurrency is worth considering for future runs of these slow fixtures.

## Size and open question

The phase tool's estimate comparison from `d40bc642` to `d61d6831` exited 0. Source added 3,403 lines against 610–1,150. Tests added 799 against 420–900, fixtures 23 against 130–450, and generated plugins 2,118 against 1,150–2,600. The reader grew to 796 lines with the isolated native integration. The skill and reference together total 167 lines. The product sample counts as source and the approved corpus counts as planning.

**cost-source** · Why did source exceed twice its upper estimate, and how can the next addition be narrower? The tool counts 1,158 component receipt and decision lines, 884 reachability lines and 226 index lines as source. The remaining 1,135 lines include the reader, sample, documentation and packaging. At the next planning decision or close, budget explicitly for these project files and estimate the number of separately bound candidate trees before scheduling multiple rebuilds.
