# Close review evidence · 2026-12-16

This supplements the reviewed [verification](../close-verification.md) at 0499bd28. Preserve that packet and the [independent answer](../reviews/close-r1/review.md) unchanged.

## F1 · Guard recurrence

The failing ID was `tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-codex]`. At line 454 the test had committed a new approval after moving through context_approved. The prior assertions rejecting the changed plan and accepting the restored plan had already succeeded. The serial process exited 1 with the input verification diagnostic. The following is the recorded short traceback through the diagnostic.

```text
_ test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-codex] _
tests/test_workflow_routing_guard.py:454: in test_approval_survives_metadata_but_never_rebinds_a_changed_plan
    decision(guard(project, harness))
tests/test_workflow_routing_guard.py:39: in decision
    check_exit(result, 0)
tests/test_workflow_routing_setup.py:62: in check_exit
    assert result.returncode == expected, result.stdout + result.stderr
E   AssertionError: dev-tools: write guard could not verify its inputs
```

The diagnostic comes from the outer exception handler in [prompt.py](../../../../../skills/workflow-routing/scripts/prompt.py). The normal plan mismatch returns structured permission output with exit 0. The callback bounds each Git lookup to 0.4 seconds and the whole invocation to 1.75 seconds. A lookup exception or deadline can cause this fail-closed result. The handler discards the exception class. The traceback cannot identify the specific underlying exception.

The serial rerun shared beast-3 with the eight-worker suite. The one-minute load average was 47.80 just after it. A serial test process did not isolate the machine. With the same checkout, Apple Git 2.54.0 binary, command and deadlines, all 13 affected-group cases succeeded, then the full 92-case module succeeded after the suite ended. The one-minute load average was 6.99 shortly after starting that final run. Both delivered guard scripts, the source guard, the guard tests and the hook fixtures were unchanged from 31a88c74. The setup change introduced two preview lines. The evidence favors a load-sensitive refusal. No reproducible approval logic regression remains. Accept the possibility of transient refusal during contention as a residual. No guard or timing policy changed.

Final module output on 9dcd1faf, verbatim.

```text
........................................................................ [ 78%]
....................                                                     [100%]
92 passed in 76.59s (0:01:16)
```

## F2 · Source accounting

The [34-path inventory](repair-inventory.tsv) covers 74c6656d through 9dcd1faf, including the intermediate records. It lists direct additions, both estimates against 95e959b4, their difference and the final SHA-256 for each path. The [project evidence](project-evidence.patch) supplies the changed descriptions and replay rows. A fresh git diff of the product paths from cbe059ed to 9dcd1faf matched [the reviewed patch](../phase-5/compatibility.patch) byte for byte.

The gap of 790 between 551 and 1,341 comes from 527 replay additions, 25 decision lines, 235 receipt lines and three prior-catalog lines. Six direct replacements in version and pin files already counted in the first cumulative estimate. Three component description replacements also have zero cumulative delta. The remaining changes add 12 test lines, one fixture line and six generated lines to the estimates. No further product source was omitted.

## F4 · Baseline release

```sh
for side in dvtm dvtp; do
  git --no-replace-objects cat-file blob "31a88c74:plugins/$side/skills/process-phase/references/standing-rules.md" | shasum -a 256
done
```

Both paths at plugins-v0.2.45, peeled commit 31a88c748421527cfab973edaedd1bf3bc7d737a, matched the reviewed catalog value `83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9`. No additional digest is needed. This check covers this companion only.

## F3 · Commands and verbatim results

The following commands ran on beast-3. Each entry gives the tested revision, exit, exact command and summary. The guard probe with two selected cases and direct Git is from its original terminal output. The separate full-file log later reused that name with different capitalization.

**cbe059ed · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -v --tb=short 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[not json]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[{"path":"out25/","kind":[]}]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[{"path":"out25/","kind":{}}]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[rest4]' 'tests/test_handoff.py::test_t10b_a_bullet_an_older_version_printed_over_two_lines_withholds_ready' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[/]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[.]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[out25/../..]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[./]' 'tests/test_handoff.py::test_t14b_a_bullet_whose_path_names_no_file_in_the_checkout_withholds_ready' 'tests/test_handoff.py::test_t15_a_path_the_file_system_refuses_to_look_up_is_missing_and_never_raises' 'tests/test_handoff.py::test_t19_a_rest_line_without_its_cut_line_withholds_ready' 'tests/test_handoff.py::test_released_reader_checks_new_inventory_display[3]' 'tests/test_handoff.py::test_released_reader_checks_new_inventory_display[30]'
============================= 16 passed in 12.63s ==============================
```

**9dcd1faf · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -v --tb=short 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[not json]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[{"path":"out25/","kind":[]}]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[{"path":"out25/","kind":{}}]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[rest4]' 'tests/test_handoff.py::test_t10b_a_bullet_an_older_version_printed_over_two_lines_withholds_ready' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[/]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[.]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[out25/../..]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[./]' 'tests/test_handoff.py::test_t14b_a_bullet_whose_path_names_no_file_in_the_checkout_withholds_ready' 'tests/test_handoff.py::test_t15_a_path_the_file_system_refuses_to_look_up_is_missing_and_never_raises' 'tests/test_handoff.py::test_t19_a_rest_line_without_its_cut_line_withholds_ready' 'tests/test_handoff.py::test_released_reader_checks_new_inventory_display[3]' 'tests/test_handoff.py::test_released_reader_checks_new_inventory_display[30]'
============================= 16 passed in 13.44s ==============================
```

**3670d1e5 staged tree · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_reach_upgrade.py
74 passed in 322.97s (0:05:22)
```

**3670d1e5 · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py tests/test_release_plugins.py
71 passed in 2826.05s (0:47:06)
```

**9dcd1faf staged tree · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_tools.py::test_acceptance_decision_parsed_once
2 passed in 24.84s
```

**9dcd1faf staged tree · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k "acceptance_decision_parsed_once or acceptance_expected_only_note or acceptance_observations_and_replay"
6 passed, 1104 deselected in 242.04s (0:04:02)
```

**9dcd1faf · exited 0**

```text
$ PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_usage_controller.py
128 passed in 201.79s (0:03:21)
```

**9dcd1faf · exited 1**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-claude]'
2 failed in 19.83s
```

**9dcd1faf · exited 0**

```text
$ PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-claude]'
2 passed in 6.47s
```

**9dcd1faf · exited 1**

```text
$ PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_guard.py
1 failed, 91 passed in 190.11s (0:03:10)
```

**9dcd1faf · exited 0**

```text
$ PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_guard.py -k 'test_c2_pending_and_approved_same_write or test_pr135_roadmap_lifecycle or test_approval_survives_metadata_but_never_rebinds_a_changed_plan'
13 passed, 79 deselected in 43.41s
```

**9dcd1faf · exited 0**

```text
$ PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_guard.py
92 passed in 76.59s (0:01:16)
```

**9dcd1faf · exited 0**

```text
$ PATH="/Applications/ChatGPT.app/Contents/Resources/codex-cli/codex-path:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_rehearsal.py::test_fresh_native_file_provenance
15 passed in 9.36s
```

**cbe059ed · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core
71 passed, 1039 deselected in 690.45s (0:11:30)
```

**3670d1e5 · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core
71 passed, 1039 deselected in 1267.53s (0:21:07)
```

**cbe059ed · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or gnd_first_adoption'
6 passed, 106 deselected in 219.25s (0:03:39)
```

**3670d1e5 · exited 0**

```text
$ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or gnd_first_adoption'
6 passed, 106 deselected in 344.51s (0:05:44)
```

**cbe059ed · exited 0**

```text
$ bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=4acf5e05c105e44510798080522c6b37876c60d2e0df3a8d2f9bcbd37cecb6d4
```

**3670d1e5 · exited 0**

```text
$ bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=2e7226fa31d8e67ede4136a6f2f4e8c7a49813d57fb7e500352ab091ec5020dc
```

**9dcd1faf · exited 0**

```text
$ PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core
71 passed, 1039 deselected in 498.64s (0:08:18)
```
