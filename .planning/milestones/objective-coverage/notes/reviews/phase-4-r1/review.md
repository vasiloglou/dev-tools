All 18 SHA-256 values in the brief match, so this review reads the bytes the brief names. I request changes: Part 1 lets a version 1 phase that is still open complete with no outcome evidence, and the plan says to keep refusing that. Part 2 holds.

I ran no test. This session is read only, so I read the files, read the retained logs on `beast-3`, and ran the proof reader in memory.

## Findings

**F1: `complete` cannot tell a historical completion from a version 1 phase that is still open, so current work can reach the new branch and pass without outcome evidence.**
`skills/phase/process-phase/scripts/phase_tool.py:2745-2747`; `phase_verification.py:531`, `:570-582`; `milestone_state.py:1272`, `:1511`; `tests/test_objective_repairs.py:140-176`; plan `:105`; spec §6.
- **What is wrong.** The new branch keys on `not self.live`. In the milestone workflow `complete` is never live: `completion()` always replays at the parent of the record commit. A first completion today therefore reaches the same branch as a completion from last month.
- **What guards it.** Only two live commands refuse version 1: `start` when no start checkpoint exists (`milestone_state.py:1511`), and `attest` (`:1535` with `current=live`). Neither leaves anything in Git that `complete` checks.
- **Why that is not enough.** The attestation is deterministic. Replay accepts any committed bytes equal to `encode(expected)` (`phase_verification.py:581`), and `expected` no longer depends on a report. A release 0.3.21 to 0.3.26 `attest` writes those bytes with no objective check; the receipt format on `origin/main` (0.3.26) is the same dict. So can a hand.
- **The diff's own test shows it.** `test_completed_version_one_replay[completed]` uses only the candidate. It seeds the start checkpoint by hand (`historical_start`, `tests/test_tools.py:7226`), writes the attestation by hand (`:156-165`) and gets `status: complete` (`:175`). The `active` case is the same project at the same commit, and the live check refuses it at `:141-143`.
- **Consequence.** A phase started under 0.3.21 to 0.3.26 and still open at the upgrade gets "renew the version 1 approval" from the candidate's `attest`. If its attestation comes from the older client or is written by hand, `complete` returns complete, dependent phases may start, and close counts its outcomes as proven. The base refused this input with EVIDENCE. Plan `:105` says "Keep refusing a version 1 proof on active work", and the spec's "no current work can use it" holds only for the two live commands.
- **Roadmap.** Its `complete` is live (`phase_tool.py:9946`) and still refuses version 1, so the gap is in the milestone workflow. Roadmap replay reaches the branch only after an older tool recorded the completion.
- **Reproduce.** Run `tests/test_objective_repairs.py::test_completed_version_one_replay` and compare the `active` and `completed` cases. On `beast-3`, `/private/tmp/obj323-red-1.log` shows the base refusing `[dvtm-completed]` and `[dvtp-completed]` with "missing committed … objective-results.json"; `obj323-green-1.log` shows 8 passed at `9e2077ed`.
- **Resolution.** I see no committed fact that separates the two cases, so this needs either new state or an owner ruling that accepts the limit and states it in the guide. No scope reduction is delegated.

**F2: Completeness. The allowed case is proven only on a history the candidate wrote for itself.**
`tests/test_objective_repairs.py:132-187`; `tests/test_objective_coverage.py:297-310`.
- **No released writer.** The fixture builds the checkpoint and attestation with the candidate's own `encode`. The existing `old_writer` helper already archives a real revision for `roadmap_history`, `native_history` and `proof_history`, and `origin/main` (0.3.26) is in the clone.
- **No roadmap case.** The test uses the milestone workflow only. No test drives roadmap replay (`roadmap_replay`, `phase_verification.py:811`) through the new branch: `roadmap_history` takes the legacy exemption and `proof_history` has a report.
- **No real input.** The defect was found on this repository's phase 3. I found no retained run of the candidate against it.
- **Consequence.** None observed. By reading, phase 3 and a roadmap phase with a verification selection both reach the branch and pass. If a released history differs from the fixture anywhere earlier in replay, this test would not show it.

**F3: Hardening. The `report_judged` mark has no reader.**
`phase_tool.py:2747`; `phase_verification.py:531`; `milestone_state.py:1277-1284`; `phase_verification.py:663-667`, `:676`.
- **What is wrong.** `report_judged` occurs once in the product. `inspect` discards the return value of `self.stages(...)`. `completion()` then sets the phase scope under the comment "Replay above verified the exact proof and results", and `close_check` adds it to `proven`.
- **Consequence.** `complete` and `close` report an unjudged phase in the same shape as a judged one. The only public trace is that `verification.evidence` lacks `objective-results.json`. At this milestone's close, phase 3's six outcomes will satisfy `require_scope` with no tool having judged them, which is the open F1 of close-attempt-1.
- **Reproduce.** `grep -rn report_judged skills tests`. The new test reads the mark by calling `StageSnapshot.results` directly (`:178-187`).

**F4: Style. Three weaker diagnostics in the parallel tests.**
`tests/test_objective_coverage.py:489-504`, `:556-571`, `:1059-1073`, `:1641-1648`.
- Cases now run in spawned children that import the test modules without pytest's assertion rewriting. A bare `assert` there reports the source line and no values.
- `seen` is filled while the cases are queued, so the two inventory assertions no longer say anything about execution. `run_cases` covers that instead.
- If `run_cases` raises in `test_scope_at_close`, the test waits for the auto close run and then drops its result. The test still fails.

## What I checked and found true

- **No version 2 phase reaches the branch.** `objective_declaration` accepts only integer versions 1 and 2. Version 2 requires `entry` on every row, version 1 forbids it, and plans must share one version. So "no `entry`" equals "version 1" for any assigned outcome.
- **Matcher tried.** I ran `objective_proofs` at `9e2077ed` in memory and applied the new condition (`proofs.keys() == set(assigned)` and no `entry`):

  | Input | Result |
  |---|---|
  | Version 1, one row | accepted, branch true |
  | Version 2, one row with `entry` | accepted, branch false |
  | Version 2, row without `entry` | refused |
  | Version 1, row with `entry` | refused |
  | Version 1, row with `entry` written as `\u0065ntry` | refused |
  | Version `true`, `1.0`, `"1"`, `3` | refused |
  | Duplicate `version` key | refused |
  | Version 1 and version 2 plans mixed, either order | refused |
  | Version 2 with empty rows beside version 1 rows | refused |
  | Version 2, `entry` null | refused |
  | Version 1 with `current=True` | refused with the renew message |
  | One proof against two assigned outcomes | branch false |

- **Live paths stay strict.** Milestone `attest`, `check --objective-evidence` and `observe` use a live snapshot and `current=True`. Roadmap `check`, `observe`, `complete` and live verification do the same.
- **Reports are still judged.** Any committed report, valid or not, skips the branch because `raw` is not `None`.
- **The approval mapping is still replayed.** `state(rev)` re-runs approval history and coverage before the branch is reached.
- **Case lists, before and after.**
  - `test_spec_coverage`: 18 jobs. Each side and workflow has proofs, intake, effect and history; milestone adds native. `legacy_authority` moved into the proofs job with the same plugin folder.
  - `test_stage_evidence`: 12 jobs, with the same folders and the same `effect` argument.
  - `test_scope_at_close`: 22 names on two sides, 44 jobs. The ten transition names, four defects, both branch values and both `amended` values are the same. The auto close call and both of its assertions are unchanged.
- **No swallowed failure.** `run_cases` reads `job.exception()` for every job. A child exception that cannot be pickled, a crashed child and a broken pool all come back as named failures. A `pytest.skip` inside a case would now fail, not skip.
- **No shared state found.** Each case has its own home, plugin copy, `HOME` and archived old writer. The repository is only read. `REAL_GND` reaches the children through the initializer.
- **Pins and copies.** I recomputed `AUTO_CLOSE_SHA256` and the new `AUTO_CLOSE_DEPS_SHA256` and both match. The five `phase_tool.py` copies are identical and both `phase_tool.sha256` files hold their digest.
- **Retained logs on `beast-3`.** The clean checkout `/private/tmp/obj323-green` is at `9e2077ed`.
  - `obj323-green-1.log`: 8 passed in 27.10s.
  - `obj323-green-2.log`: 1 passed in 2.37s.
  - `obj323-green-3.log`: 212 passed in 160.18s; it does not name its selection.
  - `obj323-smoke.log`: 26 short close cases passed through `run_cases` in 22 s.
- **Release facts.** Tags 0.3.21 and 0.3.24 and `origin/main` (0.3.26) have `milestone-phase/3` and no `objective-results`.
- **Reuse.** The repair reuses `StageSnapshot.results`. `run_cases` is new; I found no existing case runner.

## What I could not check, and why

- **Any test run.** The session is read only. The pass results above come from the logs.
- **The three close tests at this revision.** They have not been run, as the brief says. `test_scope_at_close` now runs the auto close exercise beside up to eight workers with its 780 and 720 second limits unchanged, and I could not measure that.
- **The candidate against this repository's phase 3, and a roadmap replay.** Both are from reading (F2).
- **A phase written by a real 0.3.26 `start` and `attest`, then completed by the candidate.** I compared only the receipt format.
- **`modules/skills.md` and `verification.json`.** I did not regenerate the index or run `build_plugins.py --check`. The `reach-evidence.json` change is an escape of one en dash and reads as the same JSON.

VERDICT: CHANGES_REQUESTED
