# Phase 1 verification

Commands below use the pinned environment. `UV_CACHE_DIR` points to a writable copy of the required offline cache entries.

```sh
export DVT_PYTHON=/opt/homebrew/bin/python3.12
gate() {
    uv --offline run --no-project --python 3.12 --with pytest \
        --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' "$@"
}
```

| Command | Observed result |
|---|---|
| `gate python -m pytest 'tests/test_tools.py::test_approved_phase_gap_wave_after_verification[docs/components]' -q --tb=short` before the product edit | Exited 1 at `wave-start 01 2` with `WAVE_BLOCKED` and `dedup: phase branch moved after reviewed integration`. |
| `gate python devtools/release_plugins.py bump` | Exited 0, 0.1.90 → 0.1.91. |
| `gate python devtools/release_plugins.py status` | Exited 1, reporting 0.1.91 ready for release. |
| `gate python -m pytest tests/test_tools.py -k 'gap_wave_after_verification or ordinary_wave or gap_plan or empty_gap_inventory' -q --tb=short` | Exited 0, 7 tests. |
| `gate python -m pytest tests/test_tools.py -k 'pinned_excerpt_and_required_search_receipt or approved_phase_can_register_added_plan_and_finish' -q --tb=short` | Exited 0, 2 tests. |
| `gate python -m pytest tests/test_plugins.py -k 'scripts_are_copied_byte_for_byte_with_their_mode or phase_tool_in_a_plugin_reads_the_projects_settings' -q --tb=short` | Exited 0, 2 tests. |
| `gate python devtools/build_plugins.py --check` and `gate python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | Both exited 0. |
| `gate python -m pytest tests/test_tools.py -k 'gap_wave_after_verification or ordinary_wave' -q --tb=short` | Exited 0, 4 final cases covering default and custom receipt paths, historical replay, and independent refusals including product deletion by rename. |
| `gate python -m pytest tests/test_tools.py -k 'wave or approved_phase or plugin_audit_and_synced_audit or normal_adoption or function_rows_and_generated_plugin' -q --tb=short` | Exited 0, 51 tests. |

The installed usage capture check for the controller’s session and private journal exited 0 before editing and after the focused gates.

## Phase 1 review round 3, F1

The existing gap-wave CLI fixture recorded a search for `missing case` and excluded that receipt through the fixture’s `.git/info/exclude`. Approval of added plan `01-02` could read and bind the working copy. Both the reviewed wave 1 commit and the gap boundary commit lacked the receipt, so the receipt path was absent from their diff.

Before the product edit, `/tmp/issue129-run-gate python -m pytest 'tests/test_tools.py::test_approved_phase_gap_wave_after_verification[omitted-bound-receipt]' -q --tb=short` exited 1. The fixture’s `phase_tool.py --format json wave-start 01 2` exited 0 with `ok: true` for wave 2. The regression expected exit 1 and `WAVE_BLOCKED`.

`wave_gap_receipts` now reads every bound receipt from the gap boundary commit. It checks the file mode, digest, exact excerpt, receipt ID and version. A changed receipt path must also be absent from the earlier commit. The CLI fixture exercises omission, reuse of identical committed bytes, and overwrite with new approval-bound bytes.

For the commands below, `gate` is `/tmp/issue129-run-gate`. The first usage check under the system `python3` exited 1 during import. Repeating it with the pinned interpreter exited 0 before the regression was written.

| Command | Observed result |
|---|---|
| `gate python devtools/build_plugins.py` | Exited 0, regenerated three files at the existing version 0.1.91. |
| `gate python plugins/dvtm/skills/components/scripts/components_index.py write` | Exited 0. |
| `gate python devtools/build_plugins.py --check` | Exited 0. |
| `gate python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | Exited 0. |
| `gate python -m pytest tests/test_plugins.py -k 'scripts_are_copied_byte_for_byte_with_their_mode or phase_tool_in_a_plugin_reads_the_projects_settings' -q --tb=short` | Exited 0, 2 tests. |
| `gate python -m pytest 'tests/test_tools.py::test_approved_phase_gap_wave_after_verification' -k 'omitted or identical or overwrite' -q --tb=short` | Exited 0, 3 tests. Omission and overwrite each produced exit 1 and a receipt-specific `WAVE_BLOCKED` error. Identical pre-existing bytes produced exit 0. |
| `gate python -m pytest tests/test_tools.py -k 'wave or approved_phase or gap_plan or empty_gap_inventory or pinned_excerpt_and_required_search_receipt or plugin_audit_and_synced_audit or normal_adoption or function_rows_and_generated_plugin' -q --tb=short` | Exited 0, 58 tests. |
| `git diff --check` | Exited 0. |

The installed usage check for the requested session and journal exited 0 again after the focused gates.
