# Issue #132 verification

Commands below use the pinned environment. `gate` is:

```sh
uv run --no-project --python 3.11 --with pytest --with pytest-xdist \
    --with 'get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@391db8dea8f0fd488d1e07fce7fae34d3579bb52' "$@"
```

## Regressions

- `test_supervisor_relock_of_another_phase_after_accepted_waves`: phase 01 accepts two waves; the
  track of wave 1 (case `candidate`) or the supervisor commit (case `supervisor`) raises a limit in
  phase 02's locked test. The supervisor commit adds `DEC-002` and runs
  `testlock --phase 02 --write --relock --dec DEC-002`. `advance --to implemented` must exit 0.
  Seven refusal cases keep it at exit 1 with `phase branch moved after reviewed integration`:
  a relock row naming an unknown DEC, a changed `created`, a dropped history, a changed `phase`,
  a lock hash that differs from the committed test bytes, an edit to phase 01's acceptance test,
  and a product edit.
- `test_approved_phase_gap_wave_after_verification[unbound-searched-receipt]`: the existing #129
  route with `require_search` off. The gap plan's `searched:` line names a new receipt that approval
  does not bind. `wave-start 01 2` must exit 0; the existing refusals (receipt edited after
  approval, made executable or a symlink, an unreferenced receipt, product edits) still exit 1.

| Command | Observed result |
|---|---|
| `gate python -m pytest tests/test_tools.py -k "relock_of_another_phase or unbound-searched-receipt" -q --tb=no -n 10` before the product edit | Exited 1: 3 failed (`candidate`, `supervisor`, `unbound-searched-receipt`), 7 passed (the refusal cases). |
| same command after the product edit | Exited 0. |
| `gate python -m pytest tests/test_tools.py -k "relock or gap_wave_after_verification" -q -n 10` | Exited 0, 18 tests. |
| `gate python devtools/release_plugins.py bump` | Exited 0, 0.1.91 → 0.1.92. |
| `gate python devtools/build_plugins.py --check` | Exited 0. |
| `gate python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | Exited 0. |
| `gate python -m pytest tests/test_tools.py -k "wave or approved_phase or gap_plan or empty_gap_inventory or pinned_excerpt_and_required_search_receipt or plugin_audit_and_synced_audit or normal_adoption or function_rows_and_generated_plugin or relock or testlock" -q -n 12` | Exited 0, 71 tests. |
| `gate python -m pytest tests/test_plugins.py -k "scripts_are_copied_byte_for_byte_with_their_mode or phase_tool_in_a_plugin_reads_the_projects_settings" -q` | Exited 0, 2 tests. |
| `gate python skills/commit-checks/scripts/check.py --staged` | Exited 0 (component index 0 to reread). |
| `gate python -m pytest tests -q -n 16 -x` | Exited 0: 1820 passed, 4 skipped. |
| `gate python skills/commit-checks/scripts/check.py --range origin/main..HEAD` after adding the ten reachability dispositions to `.devtools/reach-evidence.json` | Exited 0: 10 obligations, 0 missing. |
