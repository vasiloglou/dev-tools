# Review close-r1: milestone close for reliable-phase-checks

All 14 SHA-256 values in BRIEF.md match the files on disk at `d3f4fe6` with the uncommitted changes, so I read the bytes the brief names.

## 1. Findings

**F1: The coders gate is recorded under a command that cannot run** (hardening)
- **Where:** `notes/close-verification.json:98`. The same command appears in `003-phase-2.md:24`, `004-phase-3.md:26`, `005-phase-4.md:24` and `006-phase-5.md:24`.
- **What's wrong:** the recorded command is `python3.12 coders_tool.py check --base …`, but there is no `coders_tool.py` at the repository root. Plan §9 (line 100) requires the records to "Record actual commands and exits".
- **Consequence:** I ran the literal command from the root. It exited **2** ("can't open file …/coders_tool.py"), not the recorded 0. The command that was presumably meant, `python3.12 skills/coders/scripts/coders_tool.py check --base 7a3b194…`, exited 0: "12 commit(s) checked, 0 refused". The result holds, but anyone re-running the recorded commands gets a failure.
- **Reproduce:** run both commands above from the repository root.

**F2: The close suite ran a different command from the one the plan names, and the change isn't recorded** (hardening)
- **Where:** `notes/close-verification.json:15` and plan line 102.
- **What's wrong:** the plan requires "one local full-suite exit from `uv run --no-project --with pytest python -m pytest tests -q`". What actually ran was `--offline --python 3.11 --with pytest-xdist … -n 12 --dist load -p no:cacheprovider`. Neither the sweep nor the verification file mentions the change.
- **Also:** `close-tests.txt` contains no command, commit or exit code. The exit 0 appears only in the untracked `close-verification.json`.
- **Consequence:** the plan's close criterion is met only by an equivalent command that nobody stated as a substitute. Running in parallel with xdist could also hide test-order dependencies that a serial run would catch.
- **What I ran:** I re-ran the recorded xdist command at HEAD: exit 0, "1281 passed, 3 skipped". I did not run the plan's literal serial command.

**F3: The historical no-receipt residual is filed under the issue this milestone resolves** (completeness)
- **Where:** `notes/close-sweep.md:9`, against plan line 58 ("with the #90 disposition and any follow-up reference").
- **What's wrong:** the residual is "deferred … under issue #90". But Phase 3 resolves #90's main request (row 8 of the same sweep), and no separate follow-up exists. Searching the repository for "wave-recovery" finds only this milestone's notes and an older, also untracked, deferral in the duplication-audit milestone.
- **Consequence:** if the owner closes #90 when this milestone merges (closing issues is an owner action under plan §7), the residual is left with no open tracker.
- **Where I looked:** files only. I did not query GitHub.

**F4: The record of the four initial failures can't be checked from its own evidence** (hardening; bears on C2)
- **Where:** `notes/close-repair-tests.txt:1` and `007-close-repair.md:37`.
- **What's wrong:**
  - The file holds only the count "4 failed, 1277 passed": no test IDs, no failure output, no exit code. The original failing log isn't kept. The `original_test_log_sha256` in the verification file appears to be the un-normalized log of the passing run.
  - 007 doesn't say which phase introduced each failure. From the repair diff, the plain-facts `attribute` value type came from Phase 4. The hook refusal and the readiness output came from Phase 2. The selectors Phase 2 ran (`-k 'advance or wave or …'`) don't match the two tests that broke.
- **Consequence:** a reader can't confirm 007's description from the records alone.
- **What I ran:** I reproduced it myself in a temporary shared clone at `fa97d45`. Exactly four tests failed, and they are the four the repair edits:
  - `test_the_index_shows_which_script_runs_which`
  - `test_pre_trial_sync_upgrades_and_runs_a_plain_trial_without_gnd`
  - `test_a_project_with_no_load_gets_the_files_the_last_release_wrote` (the plain-facts check)
  - `test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch`

  So the substance is accurate. The evidence just isn't self-contained.
- **A note on the off-mode test:** the repair loosens it from byte-identical stdout to parsed-JSON equality after removing `readiness`. 007 calls this an "additive readiness report", which is accurate. It is still a deliberate output change to existing commands, made at close with no review.

**F5: The close repair's test and runtime edits have no review round** (completeness)
- **What's wrong:** `review_tool.py status` lists 77 unreviewed files. These include `tests/test_tools.py` (last read by phase-2-r1), `skills/commit-checks/references/upgrade-prior.json` and both plugin copies of `components_index.py`. This brief adds only `skills/components/scripts/components_index.py`. The sweep doesn't dispose of the unreviewed coverage the verification file itself reports (`"unreviewed": 65`).
- **Consequence:** the expectation changes to the fixtures (F4) reach close without any independent review.
- **Reproduce:** `python3 skills/phase/process-phase/scripts/review_tool.py status .planning/milestones/reliable-phase-checks/notes/reviews`

## 2. What I checked and found true

- **C1, records:** each of the five phases has a numbered record (002–006). Each one:
  - lists its focused gates as exit 0;
  - names its implementation commit and rebuilt plugin version (0.1.55 to 0.1.59, then 0.1.60 after the repair);
  - links a done review round.

  Every finding in every round is disposed: fixed at a named commit, or rejected (phase-1 F11, phase-5 F4). None is open.
- **Evidence hashes:** every evidence hash in 002–007 matches the current file. The one exception is `.devtools/reach-evidence.json`, which changes on purpose, and each record's hash for it matches the file at that record's own commit.
- **C1, full suite:** the recorded close command at HEAD gave exit 0 and 1281 passed, 3 skipped, matching `close-tests.txt`. The three skips are the non-UTF-8 filename tests, which the macOS file system refuses. So those code paths were not exercised on this host.
- **Other close gates, re-run:**
  - `build_plugins.py --check`: exit 0
  - `components_index.py --check --strict`: exit 0
  - `changed --base 6849821 --strict`: exit 0
  - `check.py --range 6849821..d3f4fe6`: exit 0. This one prints "skip: project rules are not configured" and "skip: phase branch checker not installed", so the 0 includes skipped checks.

  None of these runs changed the working tree.
- **The repair in `components_index.py`:** the only place the `attribute` value type is used is `module_stores_attribute` in `MODULE_FACTS`. The value type is now added only when `modules` is set, so the plain document's value vocabulary matches the baseline `7a3b194` again.
- **The phase-4 count:** "findings: 3" for phase-4 is correct. The ledger has F1, F2 and S1.
- **The plan-r1 ledger edit:** the uncommitted change to `plan-r1/FINDINGS.md` moves F1, F2, F3 and F5 to fixed at real commits and F4 to deferred. This is consistent with 001-plan.md's ruling table.
- **C2, the residual:** the no-receipt residual is described the same way in the plan (§4), 001, 004, 006 and the sweep: owned by the plugin maintainer and outside this milestone's scope.

## 3. What I could not check

- **The plan's literal serial full-suite command:** not run. My run used the recorded xdist command.
- **GitHub issue state** (whether #90 is open, or has a follow-up there): I worked from files only.
- **The owner rulings:** the "owner's message in this chat" behind 001 and the delegated rulings behind phases 2–5 can't be seen from the repository.
- **Hosted CI:** outside this local close, as the sweep itself says.

VERDICT: CHANGES_REQUESTED
