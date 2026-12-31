No SHA mismatch: the plan file hashes to `da5d176d…b361` at `daf9628ae141`, as the brief names. Everything below is from reading; I ran no tests and no project code.

## Findings

**F1.** No acceptance test or implementation location is assigned for the c5 and c6 outcomes (plan lines 11, 16, 108, 110).
- **What is wrong:** `dvt-close` keeps three commands (`coverage`, `evidence`, `continuity`), and line 108 says "Use only these focused cases". Phase 3 now carries six obligations. `auto-close` and `standing-check` have prose only: no selector, no file, no workflow or release-gate path.
- **Consequence:** the delegated phase-3 spec gate must invent the requirement, command and path with nothing in the plan to compare against. The installed `close_check` (0.3.21 `phase_verification.py:623-660`) then runs only the three commands, so close can exit 0 with no command that exercises uninterrupted auto mode. This is the gap c1 names.
- **Reproduce:** read line 110 against the six `dvt-obligation` lines at 77-82.

**F2.** The standing check does not fit the PR job as it stands, and the plan names none of the changes needed (line 11; `.github/workflows/gates.yml:157-167`).
- **What is wrong:**
  - "Phase checks" has `timeout-minutes: 5` and five steps, with no uv, pytest or GND.
  - The existing focused tests took 437.91 s and 362.15 s on beast-3 (`003-phase-1.md:10`, `004-phase-2.md:10`).
  - `tests/test_ci_local.py:47-57` pins the five steps.
  - `.devtools/project.md:311` and `CONTRIBUTING.md:45,279` say installed behavior checks are manual.
  - The release gate (`devtools/release_plugins.py:192-225`) runs `plugin_parity.py` under `-I -S -B` with a fixed input list, so "the same test" cannot be a pytest node as line 108 describes.
  - "Both packaged providers" is not resolved to a scenario matrix (plugins, workflows, Claude Code and Codex).
- **Consequence:** every PR times out on the required check, or the scenario is trimmed with no stated floor.
- **Reproduce:** read the files cited.

**F3.** The state of `standing-check` at close is undefined (lines 11, 16).
- **What is wrong:** the outcome is `live-effect`, but line 11 forbids publication, so no PR run can be observed inside the milestone. "Report … separately from hosted enforcement" does not say whether local wiring evidence closes the outcome or leaves it pending.
- **Consequence:** at close the driver either labels static proof as live (against c2 and c3) or stops for the owner (against c5).
- **Needed:** an owner ruling now. The plan should also say the step extends the existing required job, since a new job would need a protection edit.

**F4.** The c5 proof does not separate a simulated driver from live behavior (line 11).
- **What is wrong:** in 0.3.21, "Ask once for the remaining work" is skill prose for the driving model (`process-milestone-phase/SKILL.md:596-621`). Only `milestone_intake.py` `decide`/`record` is deterministic. An offline scenario has no model, so "capture every prompt" counts a scripted stand-in. The plan discloses controlled reviewers but not a simulated driver, and does not define what counts as a prompt or wait.
- **Consequence:** `auto-close` can be closed on a run that never shows a real driver reaching close unprompted.
- **Needed:** define the prompt operationally and name the live evidence, or have the owner accept the scripted proof.

**F5.** The cited intake changes are not in this branch (line 5).
- **What is wrong:** `e14aaa4e` is not an object in this clone. `devtools/PLUGIN_VERSION` is 0.3.20 and the newest local tag is `plugins-v0.3.19`. The "Ask once" text is absent from `skills/milestone/process-phase/SKILL.md` and from the generated `plugins/dvtm`.
- **Consequence:** there is nothing to "preserve"; phase 3 must first integrate main, which the plan neither schedules nor bounds. Reading `cmd_bump` (`release_plugins.py:242-251`), a patch bump here yields 0.3.21, which is not "beyond 0.3.21".
- **Reproduce:** `git cat-file -t e14aaa4e`; `git tag --list 'plugins-v*'`.

**F6.** For the owner: the c5 and c6 transcription cannot be verified (lines 5, 7-9, 16).
- **What is wrong:**
  - The source is "the active #323 session"; no retained record holds it.
  - c6 starts lowercase ("make the…"), which suggests a clipped sentence, and embeds "Include this in your phase 3 amendment."
  - `auto-intake.md` has no 2026-12-30 entry and still says "one plan round" and "No … additional plan rounds", while line 15 says the owner selected rounds [1,2].
- **Consequence:** the declaration is frozen byte for byte at first approval (`milestone_state.py:864-866`), so any slip becomes permanent.
- **Needed:** the owner confirms both excerpts and the round selection before the ruling.

**F7.** For the owner: line 15 conflicts with line 11.
- **What is wrong:** line 15 stops reviews after round 2 and continues after repairs. Line 11 makes the regression "fail on an unreviewed revision". The installed convergence rule says repaired bytes carry no reviewer opinion.
- **Consequence:** this amendment, if repaired after this round, is in the state its own test rejects.
- **Needed:** say whether a `dvt-plan-delta` repair counts as reviewed.

**F8.** Hardening: two outcome behaviors are narrower than their clauses (line 16).
- `evidence-replay` (c2) is `live-effect` with no overlap observations and is limited to "each remaining outcome". The kind is forced, because started phases cannot take outcomes (`milestone_state.py:869-876`). Phase 3 prose should require reading back phase 2's retained intervals and a serial refusal.
- `installed-scope` (c4) omits full-proof success, which only line 84 keeps.

**F9.** Style: stale statements.
- Line 3 says "changes no requested behavior"; line 5 adds two criteria.
- Line 29 says "four acceptance criteria".
- Line 84 says "criteria 3 and 4" and describes no c1, c2, c5 or c6 work.
- Line 102 says "one" plan review.

## Checked and found true

- Section 1 is byte-identical to `b609c99a` (`diff` returned empty), so c1–c4 are verbatim.
- c1–c6 are identical across the plan prose, the declaration and the brief.
- The declaration line hashes to `faf954ba…fba5b`.
- All six clauses map to an outcome in the unstarted phase-3, with a valid kind and the minimum observations.
- Phase 1 and 2 receipts are `milestone-phase/2`; 0.3.21 is installed.
- `gates.yml` matches `WORKFLOW_SHA256` today, and the runner pins exist in both `ci_local.sh` and `release_plugins.py`.
- Refusal outside scope and owner-only scope change are retained (lines 11, 51, 84-86, 114).

## Could not check

- Issue #323 itself and PR #333: I did not contact GitHub.
- The owner's 2026-12-30 words: no retained source exists.
- Whether the installed gates accept this plan, and actual runtimes on a hosted runner: running was not permitted.

VERDICT: CHANGES_REQUESTED
