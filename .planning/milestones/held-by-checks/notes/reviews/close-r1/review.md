I've finished the close review of `held-by-checks` at `8d5cad5`. The verdict is CHANGES_REQUESTED, and the main reasons are F1, F4 and F5. Writing to the plan file was disabled, so the full review is below.

**None of the SHA-256s were checked.** This session had only the Read, Grep and Glob tools, so I couldn't run `shasum`, `git` or any test. I can't confirm that the bytes I read are the ones the brief names. One indirect check: `devtools/PLUGIN_VERSION` reads `0.1.21`, which is the version record 009 states. All findings come from reading the files.

## 1. Findings

**F1 — blocks the release and C7. Phase 6, and everything after `37da549`, has not run on Linux or on Python 3.11.**
- `008-phase-5-integration.md:8-10`: the local CI script (`ci_local.sh`) exited 0 at `37da549`, before main was merged in. After the merge, which rebuilt the plugins at 0.1.20, only focused tests ran.
- `009-phase-6.md:38-40`: the only full test run in phase 6 was on macOS (902 passed).
- Commit `0e9d669` took the tests out of the pull-request job (`gates.yml:19-46`; `tests/test_ci_local.py:42` asserts they are gone). So PR 67 ran no tests on any platform.
- **What you'd see:** the hook unit (git's `core.hooksPath`, the hook's executable mode, `install.py`, `check.py --range`) and the agent-quality changes merged in by record 008 have never been tested on Linux or 3.11. Version 0.1.21 shouldn't be tagged until they are.
- **To reproduce:** `bash devtools/ci_local.sh linux-3.11 linux-3.14` at `8d5cad5`.

**F2 — evidence. Nothing records that the owner's conditions for publishing were met.**
- Phase 6: `notes/phase-6-spec-gate.md:3` allows publication only after "the local CI matrix exits 0". Record 009 has no `ci_local.sh` gate.
- Phase 4: `README.md:40` says publication came "after all three local CI jobs exit 0". Record 005 has no such gate.
- Phase 5: the merged and rebuilt tree in record 008 was published without running the local CI again.
- **What you'd see:** the close can't show the owner's condition was met for PR 65, PR 66 or PR 67.
- **To reproduce:** `grep ci_local 005-phase-4.md 009-phase-6.md` finds no gate row.

**F3 — the change to when CI runs is in no record, and record 009 names a different `gates.yml` from the one on main.**
- `README.md:44` paraphrases the owner's ruling, with no quote and no date. No numbered record holds it.
- Record 009 (line 107) binds `gates.yml` at `c0703d6d…`. The brief names `cbab7fcb…`, which is the file after `0e9d669` changed what CI runs. That change came after the phase 6 record and its review.
- The plan was also changed after the owner approved it: `001-plan.md` binds `7e1a2de5…`, and the brief names `0907ba93…`. The changes include section 9, lines 1178 and 1182 ("when the numbered close record reaches main"). No record covers them.
- **What you'd see:** the close record has no ruling to cite for what C7 now means.
- **To reproduce:** compare `shasum -a 256 .github/workflows/gates.yml` with 009:107, and run `git show 0e9d669 --stat`.

**F4 — the new CI schedule means C7 can't be shown inside the close record.**
- `gates.yml:5-9,48-49` runs the full matrix only on a push to main that touches `*/NNN-close.md`. The close record therefore merges before its own matrix runs.
- Records are never edited, so a failing matrix would show up on main after the close has already claimed C7.
- A follow-up record such as `011-close-ci.md` doesn't match the trigger pattern, so it wouldn't run the matrix again. There's no `workflow_dispatch` trigger either, so the only way to rerun is from the Actions page on GitHub.
- **What to do:** write C7 as pending in the close record. Before merging, run `ci_local.sh` with all three jobs on the close branch head and cite the result. Then let the matrix confirm it after the merge.

**F5 — blocks the release. The upgrade note the owner asked for would be left out of the release notes.**
- The local `.git/refs/tags` has no tag after `plugins-v0.1.9`. Versions 0.1.10 to 0.1.21 have all been bumped and reported "ready to tag". I didn't check the remote's tags.
- Record 002 (lines 239-246, and its open question P1.1) says the note that `runs` and `run_by` are now generated lives only in the body of commit `dc057f7`.
- `release_plugins.py:151` builds release notes from commit subjects only (`--format=- %s`).
- **What you'd see:** a tag of 0.1.21 with generated notes wouldn't announce what the owner ruled ("Yes, announce it"). Adopters who wrote their own `runs` or `run_by` lines would lose them with no warning.

**F6 — record 009 is missing things the plan asks of it.**
- It has no Boundary section, which records 001 to 006 all have.
- It has no `changed --base origin/main` gate (plan §9, "every, before a pull request").
- It cites no workflow run by URL (plan §9, phase 6 row); lines 142-144 leave that to the pull request.
- `README.md` stops at record 009 and doesn't mention the PR 67 merge at `8d5cad5`.

**F7 — obligation O54.A isn't met as written.**
- Plan line 1305: for a coder started outside the `implement.md` command lines, the brief check is only advice, and "The record of phase 3 says so."
- Searching `004-phase-3.md` and `notes/phase-3-spec.md` for `another way|advice|O54.A|not seen by` finds nothing.
- **What you'd see:** the close can't mark O54.A done. It has to state that limit as a residual.

**F8 — the plan still says no work has happened.** This changes no gate, but it misleads.
- Plan lines 23-26: "No phase's spec is approved. No code is written. Nothing is committed."
- Lines 730, 812, 938, 988 and 1060 still say "*Spec:* an outline until…".
- Section 8 says reviews use Codex. Phases 2 to 6 used Claude Code, with the owner's authorization, but the plan doesn't say so.

**F9 — residual. Every phase's repairs were made after its independent review.**
- The unreviewed repairs are `dc057f7` (phase 1), `f6bf52c` (2), `df281ba` (3), `2f2cbe7` and `c61ae5f` (4), and `658a483` plus the changes of records 007 and 008 (5).
- Phase 6's repair `6dc71ba` fixes three blocking findings, and its reviewer only saw the earlier `5beb714`.
- `0e9d669` was never reviewed.
- This close review read records, not diffs. The close record should list all of these as unreviewed.

**F10 — residual. A pull request can switch off its own search check.**
- Finding F2 of the phase 3 review was rejected (`phase-3-r1/FINDINGS.md:8`). With an empty rule list staged, the check printed nine notices about missing starter rules and exited 0.
- The pull-request check judges each commit by that commit's own rules. So a pull request that empties `rules.json` passes `require_search` with notices only.
- The plan allows this (P3.11, K18), but it's the kind of gap issue 54 is about. I'd carry it as an open question, for example whether to judge each commit by the base commit's rules.

**F11 — evidence. The last part of C1 isn't shown at the current head.**
- C1 asks that dev-tools' own `review` print the heading "Flow steps that no earlier step imports or runs" with 0 rows under it.
- Record 002 doesn't quote that output. Phases 2 to 6 then added script calls (5, then 7, per records 003 and 005), and no later record shows the group still empty.
- Phase 1's open question P1.5 (the group's row text still says "imports") is also unresolved.
- **To reproduce:** `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py review`.

**Residuals the close sweep should carry**, each from a record:
- **Phase 1:**
  - P1.2, the site capture (the owner's call).
  - P1.3, the deferred F3.
  - P1.4, `show` reading the graph twice.
  - P1.5.
  - The two refactorings it deferred.
- **Plan questions:** Q1 to Q3, Q5 and Q7 to Q10. Q4 is answered, and record 005 settles Q6.
- **Left out of this milestone:**
  - J7 (the remainder), J4 and K6 from `issue-sweep`.
  - Q1 to Q4 from `sync-reports`.
- **Phase 2:** a regression test for the Claude CLI's argument boundary.
- **Phase 4:**
  - What the probe can't see: a launcher that dispatches and then returns the refusal code.
  - Whether adopters' real launchers pass the refusal on.
- **Phase 5:** squash merges and cherry-picks (its rejected F4).
- **Owner actions:**
  - Releasing 0.1.10 to 0.1.21 (OS.2).
  - Closing issues 39, 40, 54 and 55 on GitHub.

## 2. Checked and found true

- There are 40 obligation rows, and each maps to a phase record except O54.A (F7) and the release part of OS.2 (F5).
- Every phase record shows a failing control (exit 1) on the merged base before its exit-0 run.
- Every phase had one independent review by a different tool: Codex for phase 1, Claude Code for phases 2 to 6, with the owner's authorization recorded. No ledger row is left open.
- The GND pin is v0.6.0 everywhere:
  - `gates.yml:37,77` and `ci_local.sh:19`.
  - `examples/rules-check.yml:23`, and `examples/components-check.yml:24`, which pins the v0.6.0 commit `4fa91552`.
  - `commit-checks/scripts/check.py:13`, which also refuses anything older than 0.6.0 (line 155).
  - The docs.
- The rule to pin the latest GND tag (D26) was followed: v0.5.2 in phase 2, then v0.6.0, the latest at each later spec gate (phase-6-spec:26).
- `tests/test_ci_local.py` matches the new `gates.yml`: seven gate commands, the commit-range check in the pull-request job, and the tests only in the close matrix.
- The timings are within their limits: P3.7 measured 1.221 and 1.649 s against 2 s, and P5.5 measured 2.038 and 1.521 s against 5 s.
- `.devtools/project.md:77`, `CONTRIBUTING.md:45` and `AGENTS.md:64` describe the new CI schedule the same way.

## 3. Could not check

- The SHA-256s, any gate, any test, and `ci_local.sh`, because there was no shell in this session.
- Anything on GitHub:
  - The PR descriptions and PR 67's workflow runs.
  - The remote tags and the state of the issues.
  - Whether branch protection still requires the old matrix job names. If it does, pull requests would wait forever for checks that no longer run.
- The contents of commit `0e9d669`, and whether a GND tag newer than v0.6.0 exists.

VERDICT: CHANGES_REQUESTED
