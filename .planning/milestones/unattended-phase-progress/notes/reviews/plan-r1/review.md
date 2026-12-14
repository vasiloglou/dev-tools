No SHA mismatch: the plan hashes to `c8e9790f…86a4` as the brief names. The file is untracked, so it is not literally "at `f1b498de7c8d`"; HEAD is that commit. I edited nothing and launched no client.

**Answer to the question.** Phase 1 can be implemented and verified as written. Phase 2 can, but only on its success branch. Phase 3's main criterion has no stated offline instrument. Phase 4 cannot be run as written under the stated constraints.

## Findings

F1. Phase 4 has no stated way to make a candidate package the only installed provider in a live Codex client.
- **Where:** plan lines 97, 157, 160 and 162 require each "candidate installation alone", "enable only that installation" and a recorded candidate digest. Line 124 rules out remote publication and silent settings edits.
- **What is wrong:** `README.md:385-386` says `codex plugin add` installs for the user in every project, from the marketplace. `.devtools/project.md:13-14` gives a local-candidate recipe for Claude Code only. Neither the unresolved list (line 168) nor D5 (line 178) names this mechanism.
- **Consequence:** the chat in A either runs released 0.2.14 text, so A1 says nothing about the change, or needs a user-wide plugin swap. That swap also replaces the released plugin this milestone is developed with (line 130).
- **Reproduce:** `sed -n 384,386p README.md`; `grep -n "plugin-dir" .devtools/project.md`; search the plan for "candidate" and "Enable only". Read only; whether Codex can load a plugin per project from a local path is a runtime fact I did not test.

F2. Phase 2's negative outcome has no path to a close.
- **Where:** lines 87 and 176 allow "return a concrete incompatibility" and "keep the route unavailable". Lines 7, 58 and 136 make all four predicates and all four phases mandatory.
- **What is wrong:** `phase_verification.py:532-543` refuses close unless every listed phase is recorded. Phase 2's own row (line 155) needs "a real qualified turn" and "no write before entry", so it cannot be recorded on the negative branch either.
- **Why the branch is live:** the only committed App Server integration sends `turn/start` first and the submit event after it (`development-token-accounting/notes/phase-3-stream-witness.py:141-142`). Entry-before-write is not given by the existing wiring.
- **Consequence:** if the client cannot hold writes, the milestone stalls at phase 2 with only an unplanned plan amendment, new gate and new review launch as the exit.
- **Reproduce:** read the cited lines.

F3. The plan never decides whether the thing that advances phases is a program or an agent turn following prose.
- **Where:** line 63 proposes "one installed supervisor" script; lines 53, 91 and 97 speak of a supervisor or outer coordinator that "remains active"; line 156 has phase 3 "count prompts, launches, … reviews, records and decisions".
- **What is wrong:** today the advancing step is prose (`skills/milestone/process-milestone/SKILL.md:165-172`), and line 39 itself notes earlier scenario readings "did not observe live adherence". No instrument is named that counts prompts for a prose workflow offline.
- **Consequence:** phase 3 can exit every gate with half of #145 still present: the coordinator's turn ends after dispatch and nothing resumes it. That would surface only in phase 4's live runs.
- **Reproduce:** read only.

F4. The plan does not total the launches its own denominators require, so D5 cannot be ruled against a number.
- **Where:** line 132 gives 6 review launches for this milestone. Line 160 adds 2 phase reviews and 1 close review per plugin demonstration, 6 more.
- **What is wrong:** the demonstrations' own plan reviews add 2, and 4C runs that "finish" (lines 99, 166) may add 2. That is 12 at minimum and 14 to 16 plausibly.
- **Consequence:** `notes/auto-intake.md:10` caps reviews at 14, leaving at most two spare and none for a re-review of amended bytes. The live evidence can be blocked at the last journey. This depends on the intake note, which the brief does not pin.
- **Reproduce:** count from the cited lines.

F5. Completeness. The plan's bytes say `auto=false` and "No implementation … has been requested" (lines 3, 30, 180), while `notes/auto-intake.md:5` records `auto=true` over the same hash.
- **What is wrong:** D3 and D5 (lines 176, 178) are "owner gate" decisions about launch limits and live trials, and under delegation those gates become delegated rulings. The plan does not mark them as owner-only.
- **Consequence:** the released protocol already bars auto from authorising paid calls, so the effect is ambiguity in the record, not a bypass.

## Checked and found true

- **Shape:** sections 0 to 10 match `start-milestone/SKILL.md:134-146`. Every cited path and section heading exists, and the relative links and both CONTRIBUTING anchors resolve.
- **Close line:** exactly one `dvt-close` line; it parses with the keys `phase_verification.py:532` requires.
- **Gates on the base:** `build_plugins.py --check` and `components_index.py --check --strict` exited 0 (run). `--parity-base` exists and `origin/main` is present.
- **Gate selectors (collect-only, not run):** 100 tests in the G1 and G3 files, 26 for `verified_native`, 24 for `parity_behavior`.
- **Parity counts:** `ci_local.sh:49` expects "8 solo, 12 dual", as G3 says. `python3` on this PATH is 3.9, so the shell form needs the PATH the plan asks for.
- **Baseline claim (line 37), by reading:** `usage_capture.py:197-222` keys a run by the event cwd's Git root, and `:110-119` filters by the requested root. So B gets exit 1 with the generic advice and an empty listing.
- **C1, attribution:** the completed check reads the transcript only if its recorded cwd is inside the event's worktree (`usage_capture.py:184`, `usage_accounting.py:229-232`). I looked for a way A's usage could satisfy B's completion and found none. Entry trusts the supplied cwd; line 52 covers that.
- **C3:** consent for capture setup and controllers stays explicit in the released text (`process-phase/SKILL.md:391, 472-473`) and in plan lines 50, 83, 93 and 124. One review per subject at high effort matches `.devtools/project.md` and the settings file.
- **Facts:** seven standing rules; all nine component ids exist; both plugins are 0.2.14; `ab3a259a` exists on `codex/milestone-permissions`; issue #145's four acceptance items match A1 to A4; no production controller exists, only the witness.

## Could not check

- Live Codex App Server behaviour: holding writes until entry, terminal events, per-project plugin loading. Nothing was launched.
- The owner's chat statements: including `dvtp`, and the intake selections.
- The December 13 fixture: not rerun, since that means creating temporary repositories.
- Full runs of G1 to G3, `ci_local.sh parity`, `check.py --staged` and the GND gate.
- The "38 of 38 modules" count, beyond the strict index check exiting 0.
- The content of the #144 plan §§4–5.

VERDICT: CHANGES_REQUESTED
