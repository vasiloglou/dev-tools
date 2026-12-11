# Issue #134 and PR #133 review verification

`gate` is the pinned environment from `issue-132-verification.md` (Python 3.11, pytest, pytest-xdist, GND at 391db8de).

## Regressions

- `test_owner_override_waives_planning_only_branch_movement`: after two accepted waves, a supervisor commit edits ROADMAP, writes a new 01 lock, adds an acceptance test and appends a DEC row. `advance --to implemented --override DEC-001` must exit 0. It must return `moved_override` with the three unadmitted paths and record `dedup_moved_overrides` in STATE. These still exit 1: no override, an unknown DEC (`UNKNOWN_DEC`), and a product edit with the override.
- `test_unadmitted_plan_can_be_amended_and_reapproved[unadmitted|accepted]`: an approved wave-2 plan is edited, registered with `dedup-init --gap-plan` and re-approved, and `wave-start 01 2` exits 0. The same route for the accepted wave-1 plan exits 1 (`WAVE_BLOCKED`).
- `test_ordinary_wave_refuses_verification_and_discussion_edits` (changed from #131): appends to `01-CONTEXT.md`, `01-TESTS.md`, `01-INVENTORY.md` and `01-DISCUSSION-LOG.md` between waves are admitted. A rewrite of any of them, and a `01-VERIFICATION.md` append, still exit 1.
- PR #133 review cases. In `test_supervisor_relock_of_another_phase_after_accepted_waves`, each of these must be refused without an override: `fixture-covers-test`, `dropped-file` and `not-object`. In `test_approved_phase_gap_wave_after_verification`, `unbound-crlf-plan` must be admitted and `unbound-fenced-example` refused.
- The #132 refusal cases now assert the refusal without an override. With `--override DEC-001` they assert the recorded waiver (#134 semantics). Product movement stays refused either way.

| Command | Observed result |
|---|---|
| `gate python -m pytest tests/test_tools.py -k "ordinary_wave_refuses or owner_override_waives or unadmitted_plan_can_be_amended" -q -n 6`, test commit 6edc207 | Exited 1: 3 failed (`unadmitted`, override, appends), 1 passed (`accepted`). All three failed on `phase branch moved after reviewed integration`. |
| `gate python -m pytest tests/test_tools.py -k "fixture-covers-test or dropped-file or not-object or unbound-crlf or unbound-fenced" -q -n 6`, test commit 760e59b | Exited 1: 5 failed. `not-object` returned `INTERNAL` `AttributeError: 'list' object has no attribute 'get'`. |
| both selections after the fixes | Exited 0. |
| first full run after the fixes | Exited 1: 10 parametrized cases of `test_pre_trial_sync_upgrades_and_runs_a_plain_trial_without_gnd` failed because every advance output gained a `moved_override` key; fixed by adding the key only when a waiver applies. |
| `gate python -m pytest tests/test_tools.py -k "pre_trial_sync_upgrades or relock or gap_wave_after_verification or owner_override or unadmitted_plan or ordinary_wave or approved_phase or wave" -q -n 14` | Exited 0, 83 passed. |
| `gate python -m pytest tests -q -n 16` | Exited 0: 1828 passed, 4 skipped. |
| `gate python devtools/build_plugins.py --check` and `components_index.py --check --strict` | Exited 0. |
| `gate python skills/commit-checks/scripts/check.py --range origin/main..HEAD` | Exited 0: reachability 27 obligations, 0 missing. |
