# Phase 3 runtime checkpoint

The approved phase-3-spec.md and gate are at 0e6fe4b2. The installed tests are at da865e3c and the accounting change is at 33124558. Both measured turns had verified entry, observed completion and no trace issues in the private replay. The separate approval covers 24 reserved turns and 12 review attempts for this milestone run. At this checkpoint the private ledger has ten reservations including qualification. The three independent phase reviews ran through Gemini via agy after Claude Code was quota limited.

Gemini approved the runtime diff in phase-3-r1. The full surrounding files were truncated. No runtime opinion applies to later documentation changes. No refactoring needed for the runtime. The existing scope_totals loop already partitions observations by scope and has the role, harness and identity for the two distinct helper counts. Use known sums from summarize. The digest update in check_behavior has no reuse in ignored_inventory. The catalog reflects coders.usage, plugins.parity, plugins.release, subsystem.measured_turn and subsystem.release.

## Remaining obligations

A launch after the accounting work exited 1 before reservation. An npm update removed the authorized executable and replaced it with 0.178.0. The released controller requires 0.177.4. No gap or incomplete turn was recorded. Obtain the outstanding revised launch consent for the retained copy and qualify the changed route with the same limits before any edits. Keep the original controller journal. A snapshot belongs in a different owner-private folder outside all worktrees. Do not add files in the controller state directory.

Finish the separate collection and replay instructions in the skills and site per plan §4. Recheck the missing journal default as distinct from refusing a symlink. Rebuild and refresh the pins and component index. Recheck the affected gates, completed turn evidence and cost against 0e6fe4b2. Record the final review scope and refactoring decision. Phase 3 remains pending until its numbered record. Then run the close gates, independent integrated review, question sweep and delegated close. Keep all work local.

## Runtime checks

On beast-3 except for worktree reachability and the local index comparison. Each summary below is the observed result for the named command.

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py -k desktop_counts -q --tb=short
    exited 1
    9 failed, 1 passed in 2.25s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py -k desktop_counts -q --tb=short
    exited 0
    4 passed, 6 subtests passed in 3.87s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_journey.py -q --tb=short
    exited 0
    291 passed, 6 subtests passed in 119.93s (0:01:59)

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_ci_local.py -k 'usage_accounting or parity_wiring' -q --tb=short
    exited 0
    7 passed, 311 deselected in 8.35s

    python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    exited 0

    bash devtools/ci_local.sh parity
    exited 0
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=8cadd06982367b11a4861c6dcfc50b87da622c566ea12bc28dc02a7658e47ea5

    reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-3-REACH-START.json --summary
    exited 0
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

    plugins/dvtm/skills/components/scripts/components_index.py changed --base 0e6fe4b2 --strict
    exited 0
    search rules: no new findings
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 0e6fe4b2 (0e6fe4b): 20 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
