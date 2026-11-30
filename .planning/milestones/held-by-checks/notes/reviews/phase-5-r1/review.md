# Phase 5 review (`4ccb224` → `a4152862db88`): one finding blocks approval

The main problem is that there is no evidence for P5.5, the 200-branch timing. The branch registration, merge handling, state, rule and round-gate code mostly hold up on reading. Five smaller findings follow.

**I could not check the SHA-256 values.** This session had only read and search tools, so no shell and no `shasum`. I can't confirm the files are the bytes the brief names. In the diff itself, the `skills/` and `plugins/` copies of `rules_check.py`, `codex_gate.py`, `phase_tool.py` and the rules JSON have identical blob ids. I read the `skills/` copies. For the same reason I ran nothing: no tests, no GND, no git. Every finding below comes from reading only.

## 1. Findings

**F1 — completeness, blocking. P5.5 has no evidence.**
- **Where:** spec §Obligations row 3 and plan P5.5 ("measured, and reported as measured"). The code is `skills/phase/process-phase/scripts/phase_tool.py:2286-2355` (`branch_facts`).
- **What's wrong:**
  - Nothing in the diff has a fixture with 200 or more branches, a timing, or the fixture size. `tests/test_phase_branches.py` has no timing at all.
  - No phase 5 record exists yet (the folder has records 001 to 005 only).
  - The spec also asks to reuse Git history and tip observations. The cache `seen[(tip, exclusions)]` only skips branches that share a tip. Every unregistered branch with its own tip still starts its own `git log`, so `status` and every transition start one git process per branch, plus the GND start.
- **What you'd see:** nobody can say whether `status` stays under five seconds with 200 branches.
- **To reproduce:** create 200 branches with one commit each, enable `phase_branch_check`, and time `phase_tool.py status` with GND installed. Not run here.

**F2 — completeness and hardening. P5.8 is half tested, and a branch failure is reported as a trial failure.**
- **Untested:** `tests/test_phase_branches.py:615-631` and `:677-686` check only `advance` without a judge. They assert only `code != "INTERNAL"`. Nothing checks that `complete` refuses without GND, or that the message names the check that did not run and what to install, which P5.8 requires.
- **Misreported:** `judge_trial_facts` (`phase_tool.py:2903-2924`) is reused with `family="branches"`. It still raises `TRIAL_JUDGE` with "trial judgment unavailable", hints "check the installed components skill", and calls a bad verdict an "invalid trial verdict".
- **What you'd see:** with the check on and GND missing, `advance` prints `error TRIAL_JUDGE` and a trial hint, in a phase that may have no trials.
- **To reproduce:** use the test's `fixture-absent-gnd` setting, then run `complete --phase 01` with the state at `verified`. By reading, it exits 2 under the TRIAL_JUDGE code.

**F3 — completeness, documentation. `phase_branch` now changes on transitions, and the docs still say it can't.**
- **Where:** `skills/phase/process-phase/references/orient.md:51` says "`advance` does not change it" and calls `branch --set` "the only writer of that key".
- **What's wrong:** with the check on, `update_frontmatter` (`phase_tool.py:337-341`) runs `switched_phase_branches` (`:2277-2283`) on any change of `current_phase`. That covers `advance` from an inferred next phase, `complete` when a later phase exists, and `activate`. Each one rewrites `phase_branch` to `base_branch`. The `cmd_branch` docstring was updated; orient.md was not.
- **What you'd see:** after `complete --phase 01` with phase 2 on the roadmap, `branch` reports `phase_branch: main`.

**F4 — hardening (K9). Merged branches and other phases' branches can be named as this phase's work.**
- **Where:** `phase_tool.py:2341-2355`.
- **What's wrong:** a branch's "own" commits are its commits that the base and this phase's registered tips don't reach. Two cases still get named:
  - a branch that was squash-merged or cherry-picked into the base;
  - another phase's registered branch that hasn't merged yet.

  Either one is named whenever it touches a file this phase's plan names, and the only remedy offered is to register it to the wrong phase. K9 names exactly "a merged branch, a branch of another phase".
- **To reproduce:** this is a scenario, not run.
  1. Register `topic/reader` for 01 and squash-merge it into `main`, keeping the local branch.
  2. Complete phase 01.
  3. Give phase 02 a plan naming `src/reader.py`.
  4. Run `advance`. I expect it to stop with `UNREGISTERED_BRANCH topic/reader` for phase 02.

  This conflicts with the "changed and reverted" requirement, so whatever the fix is needs a ruling.

**F5 — completeness, minor. The phase page's captured session leaves out `status`.**
- **Where:** `docs/phase.html:654-682`.
- **What's wrong:** the spec asks to capture "the public status, refused advance, register and repeated advance sequence". The page shows advance, register, advance, with no `status` step. There is also no script that reproduces the capture, so I couldn't confirm it is genuine.

**F6 — style.**
- **What:** `codex_gate.py` `run_project_checks` finds `skip:` by matching lines of the checkers' own output. It could be handed that as data instead.
- **Why it's only style:** it only changes the note in the summary, never the exit code. I have no input that breaks it.

## 2. Checked and found true (by reading)

**P5.1 — registration.**
- `--register` refuses a branch that doesn't exist (`show-ref --verify refs/heads/NAME`).
- It doesn't rewrite the file when the branch is already registered, and it never switches the checkout.
- It refuses a phase other than the current one.
- An old `phase_branch` reads as registered, to the phase in its name or else the current phase.
- The data is JSON in frontmatter, so commas survive. `parse_frontmatter`'s quote stripping can't damage a value that ends in `}`.

**P5.2 and P5.3 — `status`, `advance` and `complete`.**
- `status` lists each branch with whether it is registered, and reports `branch_check_error` when the scan can't run.
- `advance` and `complete` check branches before any write. In `complete` that is before `set_roadmap_status`, so the roadmap is safe too.
- `--override` cannot waive the refusal.
- With the check off, nothing new runs in `status`, `advance` or `complete`. The test against `plugins-v0.1.9`, which is the same files as `d878631`, compares bytes. `branch --set` now writes `registered_branches` even with the check off, which the spec asks for.

**P5.4 — what isn't named.**
- The base branch is skipped.
- A branch whose tip equals the base or a registered tip is skipped. A branch is never subtracted from itself (`covered - {name}`).
- A clean merge of the base adds nothing, because `-c` only shows files that differ from every parent. A hand-resolved merge counts.
- A revert still counts, because commits are walked rather than end-to-end diffs.
- Paths are `:(literal)` and relative to the project root, which is the working directory, so the nested layout works and same-named files outside the project are ignored.

**Trial metadata.**
- Trial branches must equal `trial/NN/<id digits>`.
- A missing trial folder, or a trial-status warning, exits 2.
- A trial branch of the phase counts as registered.

**GND.**
- The branch pack has one rule with a remedy, examples that pass and fail, and a fail example scoped to another phase.
- The population must hold all four fact types and a non-empty `branch_scan`.
- An empty scan still needs the judge.
- The generalisation from `trial_rules` to `phase_rules` keeps the trial path as it was: same file name, and `entry_with_receipt` only for trials.
- CI, `ci_local.sh`, `project.md` and `test_ci_local.py` all add `test --branches --require`.

**The round gate.**
- It resolves `--base` to a commit and checks components, required search and project rules against it, untracked work included.
- It falls back to the base's committed catalog, `rules.json` and settings, so deleting one in the round doesn't skip a check.
- The log is confined to `NN-EVIDENCE` (resolve check, `O_NOFOLLOW`, regular file with one link) and added to `--ignore`.
- The cache is moved to a temporary folder and Git's optional locks are off.
- With no checks found, the legacy output and exit are unchanged. Errors exit 2.

**The rest.** The STATE and SUMMARY templates, `implement.md` §2.3 and §2.6, `orient.md`, the example toml (where the setting is validated as a bool) and the index entries are all updated.

**The standing check (matchers I tried).**
- `for-each-ref` output split on tab: ref names can't contain a tab.
- `":()" if "*" in name else ":(literal)"`: `modules/[x]/*.py` treats `[x]` as a character class, the same as the existing `overlap` and `fnmatch` grammar. That's consistent, so not a finding.
- JSON frontmatter with branch names `topic/a,b`, `it's` and Unicode: safe, and Git forbids spaces and `#`-style breakers like ` #` anyway.
- The `trial/NN/DDD` check is derived from `TRIAL_ID`.
- `BRANCH_NAME` is the existing pattern.

## 3. Not checked

- **SHA-256s, the tests and GND:** no shell was available.
- **Pathspec environment variables:** whether `GIT_LITERAL_PATHSPECS`, `GIT_GLOB_PATHSPECS` or `GIT_ICASE_PATHSPECS` in the user's environment change the scan. If magic is disabled, the scan could silently find nothing. This needs a run to confirm.
- **Timing (P5.5):** see F1.
- **The phase page capture:** whether `docs/phase.html` was actually captured.
- **Earlier review:** I did not read the existing `review.md` or `FINDINGS.md` in `phase-5-r1`, to keep this review independent.

VERDICT: CHANGES_REQUESTED
