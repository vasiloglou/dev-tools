# Close gates and question sweep: ci-scope-approval

Prepared 2026-12-19 for the close review (close-r1) and the owner's close
ruling. Driver: Claude Code (claude-opus-5-5). Gates ran on beast-3 in a clean
checkout of ec308e15 (focused tests only, as the project requires).

## Exit gates (`dvt-close`)

| Requirement | Command | Exit | Output |
|---|---|---|---|
| commit-checks | `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval` | 0 | 21 passed, 261 deselected in 65.85s |
| index (as planned) | `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k ambiguous_scope` | 5 | 1219 deselected in 0.90s (no test selected) |
| index (repaired) | `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k "workflow_index_verification or workflow_directory_alias_guard or scope_check"` | 0 | 42 passed, 1177 deselected in 39.10s |
| slow | `uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job` | 0 | 1 passed, 281 deselected in 4.62s |

The planned `index` selection matched no test name; the plan's close repair
(§10, 2026-12-19) names the reader's scope approval cases instead. Both rows are
kept.

Not established at close:

- Native progress: `phase_tool.py milestone status` reports MISSING_APPROVAL
  (no `phase-1-approval.json` receipt), so `attest-close` and `milestone close`
  cannot run. The close is recorded in prose and by the owner's ruling only.
- A hosted run: the manual commits job runs the merge base's `check.py`, so no
  pre-merge GitHub run can prove the change (plan §6 residual).
- The strict component check exits 2 on beast-3 without GND (0 to fix, 0 to
  reread). With GND, in a disposable local clone at ec308e15, it exited 0, and the
  branch's staged check over the reopen tree exited 0 (003-phase-1-reopen.md).
- `tests/test_plugin_parity.py`: 1 failed, 364 passed at the pre-review tree;
  the failing test is unnamed. A named rerun at ec308e15 is pending; its
  result goes in the close record.
- `tests/test_ci_local.py` and `tests/test_plugins.py`: 13 failed, the same 13
  as origin/main on beast-3 (002-phase-1.md lists them).
- Cumulative reachability: `reach_gate.py pr --target cedf1800` exited 0 at
  aba90395 (10 obligations, all supplied); the full range check over every
  branch commit with all four scope digests in the variable exited 0.

Every `scope_approval` test is in the selection `-k scope_approval`: 23 at
ba9cb3e8, including `ambiguous_scope_without_the_index_flag`,
`index_flag_is_refused_for_a_range`, `range_with_one_clone_digest` and
`range_ignores_a_staged_scope`.

## Question sweep

| Question | Source | Disposition |
|---|---|---|
| Which approval sources and digest lists did the staged hook, the local range check and the simulated CI job each accept, and which did they refuse? | plan `dvt-close` | **Answer.** Staged hook: accepts only the clone's own approval, one digest or a list naming the staged scope (`test_scope_approval_staged_hook_accepts_a_scope_change`); refuses a missing approval, the old digest alone, and an approval supplied only in the environment (`..._staged_hook_refuses[missing,old,environment]`). Local range check: accepts the environment variable naming both digests in a clone with no configuration, and a clone value byte-identical to it (`..._range_takes_two_digests_from_the_environment`, `..._identical_clone_and_environment_values_are_one`); refuses no value, an empty value, malformed JSON, an empty list, a repeated or uppercase digest, a list naming neither digest, a non-string entry, a clone value that differs from the variable, a value starting with `--`, and an approval committed in the checkout (`..._range_refusals[...]`, 11 cases). Simulated CI job: the gates.yml step run in a fresh clone passes with the variable and refuses with `ambiguous_scope` without it (`..._fresh_clone_ci_job`). |
| Q-1: the two counted commits lack Coded-By trailers | 002-phase-1.md | **Answer.** Owner ruled "Add Coded-By trailers"; history rebuilt with identical trees; `coders_tool.py check --base cedf1800` exited 0, 0 refused. |
| Q-2: generate `examples/components-check.yml` from the reference template? | 002-phase-1.md, IF-5 | **Deferred.** Owner: maintainer. Target: the next milestone that touches delivered templates. A test now fails if their pins drift. |
| Q-3: a second review round over the repaired bytes (7cd375e6), or accept them unreviewed? | 002-phase-1.md | **Owner's ruling at close.** Proposed residual: the repairs are a pin and an argument check, each with a regression test that fails on the pre-fix code; close-r1 reads the records, not the diff. |
| Growing excluded folders (#235 Impact 1 / Expected 1) | plan §7, §10 | **Deferred.** Owner: maintainer. Target: a successor milestone; #235 gets a reply only with the owner's approval. |
| Plugin version 0.2.96 is also taken by PR 232 | phase 1 implementation | **Residual.** Owner: maintainer. Whichever lands second moves to the next version and refreshes its pins. |
| The repository variable and the clone approval must list `e296431891fe2cb02bfe5fadcd4eca0df726d323afc8ecde6cfa06d09a27133a` | 002-phase-1.md boundary, plan §10 | **Superseded** by the row below: the branch head's digest is now `61d7fc4c…`. |
| Usage capture unmeasured; hook readiness excepted for phase 1 | phase-1-owner-waivers.md | **Residual.** Owner: maintainer, waived 2026-12-19 ("Waive both; implement"). Issue 231 / PR 232 addresses Claude Code capture. |
| No native approval receipt for phase 1 | 002-phase-1.md boundary, close-r1 F3 | **Owner's ruling at close.** Proposed residual. Owner: maintainer. Not written after the fact, since it would misstate the order. |
| IF-1, IF-2 (refuted premises) | 002-phase-1.md | **Owner's ruling at close.** IF-1 needs no plan text; IF-2 amended O2, §2 and §6 (plan §10 close repair, close-r1 F4). |
| The planned `index` exit requirement and the `dvt-mvp` command select no `test_tools.py` test | close gates, close-r1 F3 | **Owner's ruling at close.** Plan close repair, 2026-12-19; repaired selections exited 0. |
| GitHub repository variables on fork pull requests | plan §6, close-r1 F6 | **Deferred.** Owner: maintainer. Target: a fork-PR probe. The docs withhold secrets from fork runs and are silent on `vars`. |
| The approval must list every scope digest a release's commits carry (`529b3574…`, `a5c168aa…`, `e2964318…`, `61d7fc4c…` for this branch) | 003-phase-1-reopen.md | **Residual.** Owner: maintainer sets the variable and the clone approval before the PR's commits job. |
