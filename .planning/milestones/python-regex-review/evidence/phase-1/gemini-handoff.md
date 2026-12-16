# Phase 1 · Gemini handoff and verification

The owner selected Gemini through agy and delegated execution with auto=true. The local reviewer build resumed the paused milestone at 26daec6c, preserving the approved spec and six decisions. The implementation at bf3c23c6 has no product changes through 5fb80c63. See [the original checks](focused.md).

## Focused verification on beast-3

The tested checkout was `codex/python-regex-review` at 5fb80c63 with origin/main at 0d47df77. Commands below use the approval receipt verbatim. Each listed run exited 0. Counts overlap across selections.

| Gate | Exit | Observation |
|---|---:|---|
| MVP | 0 | 1 test cases |
| CALLS | 0 | 119 test cases |
| CHECKS | 0 | 403 test cases |
| SHIP | 0 | 339 test cases |
| SYNC | 0 | 25 test cases |
| CLIENTS | 0 | 106 test cases |
| BUILD | 0 | Plugin tree |
| EXPORT | 0 | Merge-base comparison |
| PARITY | 0 | 57 executable pairs, 0 skipped |
| INDEX | 0 | Component index |
| IMPACT | 0 | Branch comparison |
| CHANGED | 0 | Current upstream comparison |
| STAGED | 0 | Staged checks |
| RANGE | 0 | Committed range |
| REACH | 0 | Planning and native replays |
| GOVERNED | 0 | 3 test cases |
| CATALOG | 0 | 1 test cases |

The first lowercase REACH command in the native checkout exited 2 for a missing ref. The case-insensitive host maps the planning and native names to one file. A separate copy used [the original planning state](planning-reach-start.json) and matching original Git ref, staging only the state file. The receipt command there exited 0. The uppercase native state and its own original ref in the untouched candidate checkout also exited 0.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py::test_regex_review_staged_inventory -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py -k regex_review -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py tests/test_commit_install.py tests/test_reach_gate.py tests/test_python_safety_workflow.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_reach_upgrade.py -k parity_upgrade -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_ci_local.py -k 'paired or parity_wiring' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 31a88c748421527cfab973edaedd1bf3bc7d737a --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-regex-review/notes/phase-1-reach-start.json
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_governed_completion.py -k 'delivered_pr_judges_with_target_reader or r1_governed_pr_with_python_safety' -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_reach_upgrade.py::test_upgrade_prior_catalog -q
```

## Review boundary

The first read-only Gemini invocation for phase 1 at 5fb80c63 exited 1. The stream validator rejected its result and retained no usable verdict. The local receipt and frozen inputs are kept separately. This does not establish approval. The rejected attempt exposed an incorrect test assumption about the cumulative turn count. The owner allowed one repair recheck, with no fallback or extra credits.

The repair recheck at the identical revision also exited 1. The helper reported `agy stream rejected at turn 1 (capabilities)`. The review profile expects no advertised capabilities beyond finish. An offline agy 1.5.32 startup without a prompt or model selection listed 60 tools under the same agent. This diagnostic does not establish which tools were offered or exercised in the live session.

Keep the [first attempt](../../notes/failed-attempts/agy-phase-1-20261216T162137Z/run.json) and [recheck](../../notes/failed-attempts/agy-phase-1-20261216T164044Z/run.json) separate from valid rounds. Neither is a review. Both attempts for the phase have been used. The revision remains under independent review requirements. Do not advance to phase 2, switch reviewers or call the provider again under this grant.
