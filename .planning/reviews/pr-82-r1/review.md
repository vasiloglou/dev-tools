I've drafted the review of PR #82, but it isn't finished. Plan mode only allowed reading files and running checks in memory, so the reproductions that need throwaway Git repos haven't been run. The ExitPlanMode tool isn't available in this session, so I can't ask for approval the usual way. The draft and the remaining steps are in `~/.claude/plans/read-private-tmp-dvt-pr82-review-cfrjxt-sunny-flute.md`.

The diff's SHA-256 matches the brief (`031bc44c…`) and the checkout is at `4784c1a`.

**Draft findings**

- **F1 (blocking; read the code, not run): a customised PR workflow is never accepted** (`reach_adopt.py:120-129`, `reach_upgrade.py:268-274`).
  - The shipped workflow template itself says to add a step installing the project's dependencies. Real Python projects need that for the replay.
  - Once anyone does, `enable` exits 2 ("manual PR integration required") and `inspect` reports the PR check as `manual`.
  - Every sync, including a no-op, then prints "Reachability partial" for good. The only way to silence it is `decline`, and after that `enable` refuses to run.
- **F2 (ran in memory): the check for an existing range job misses legal forms** (`reach_adopt.py:128`).
  - It returned no match for `"${runner}" --range`, for `check.py \` with `--range` on the next line, for `--range` at the end of a line, and for `"$RUNNER"`.
  - In those cases `enable` adds a second `components-check.yml`, so CI runs two range jobs.
- **F3 (ran in memory): workflow steps are silently skipped** (`reach_upgrade.py:171-195`).
  - Steps written as `run: >-`, `|+`, `|2`, `python3.12 …` or in flow style give no entry point and no message.
  - Separately, Poetry's `[tool.poetry.scripts]` table is never read, so a Poetry project gets an empty list of choices.
- **F4 (blocking for C1; inferred): sync's advice uses the wrong copy of the inspector** (`devtools/sync.py:491`).
  - It runs the script from sync.py's own checkout, not from the source sync actually read.
  - When that checkout is behind its upstream and `--as-is` isn't passed, sync delivers the upstream files. The project is then compared against the older local scripts and reported "stale" on every sync. The advice also points at an old inspector whose `enable` refuses.
  - The tests always pass `--as-is`, so they never reach this case.
- **F5 (to confirm): gitignored control files** (`reach_adopt.py:209`). If one of the control files is untracked and gitignored (for example `.devtools/reach-upgrade.json`), `git add` will likely refuse it and `enable` would exit 2.
- **F6 (hardening; inferred):** GitHub runs the workflow file from the PR itself, so a PR that edits the workflow can skip the check pinned to the base.
- **F7 (future risk, not a regression here):** `upgrade-prior.json` lists none of the files that `verify_base_tools` compares. Once a later release changes `reach_evidence.py`, `enable` will refuse on every project that already has the policy, unless `--previous-release` is passed.

**Checked and found true (by reading):**
- The `install.py` and `reach_gate.py` refactors behave as before.
- `enable` leaves the project's Git index untouched and only writes files after the trial succeeds. The trial commits it keeps survive only until `git gc` prunes them.
- A first adoption trial is advisory (it exits 0 with missing evidence). On a base that already has the policy, missing evidence exits 1.
- Sync's advice runs after a no-op apply, but not after a dry run, a refused run or a failed `after_apply` command.

**What's left:** if you say go, I'll build throwaway repos under `$TMPDIR` to reproduce F1, F2, F4 and F5, and run `tests/test_reach_upgrade.py`. Nothing in the repository will be touched. Then I'll write the final review in the brief's format, marking what I ran and what I inferred. The verdict I expect is `VERDICT: CHANGES_REQUESTED`, mainly because of F1 and F4.
