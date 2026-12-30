All ten SHA-256 values match the brief, so this review reads the bytes it names. Nothing blocks a local close: F1 and F2 of the first close review are repaired, and the six findings below are for the close record or the owner.

One thing first: I am Claude Code (`claude-fable-5-2`), not a different tool from the session that wrote the close evidence. See F6.

## Findings

**F1: The owner's approval of a third phase 4 review round is asserted but not recorded.**
`008-phase-4.md:109`; `notes/phase-4-ruling.md:3`; `notes/auto-intake.md:27`, `:49`, `:53`.
- **What is wrong.** 008 says "the owner approved the third on 2026-12-30". The ruling says the budget is two rounds. The intake logs every other owner instruction and has no entry for this one, and its line 27 withholds authority to expand review budgets.
- **Raised before.** The phase-4-r3 reviewer said the approval appears only in its brief. That remark reached neither the ledger nor the sweep.
- **Consequence.** A reader cannot tell an owner ruling from an assistant's statement of one.
- **Reproduce.** `grep -n "third\|round 3" notes/auto-intake.md notes/phase-4-ruling.md` returns nothing.
- **Class.** Completeness. The owner can confirm it in the close record.

**F2: Phase-4-r1 F1 is missing from the sweep and its status differs between records.**
`notes/reviews/phase-4-r1/FINDINGS.md` row F1; `008-phase-4.md:111`, `:147`, `:159-164`; `evidence/close/verification.json:102-106`.
- **What is wrong.** The ledger defers it to "a follow-up to dev-tools#323". 008 says the limit "is accepted under the delegated ruling". The other three deferred phase 4 findings are swept under their own labels; this one appears only as a guide-text item.
- **Why it matters.** The limit lets a version 1 phase still open at the upgrade finish on the old release and then replay as complete with no outcome evidence. That touches clause c3, and plan §10 delegates no scope reduction. Phase 3 of this milestone took that route (`006-phase-3.md:152`).
- **Consequence.** A follow-up list built from the sweep omits the one hardening item on the replay rule, and the owner has not ruled on the limit.
- **Reproduce.** `grep -c "Phase-4-r1 F1" evidence/close/verification.json` prints 0.
- **Class.** Hardening. Name it in the close record as a residual for the maintainer.

**F3: `unjudged_outcomes` ships with no guide text, on a premise the phase itself refuted.**
`evidence/close/verification.json:84-88`, `:102-106`; `notes/phase-4-spec.md` §4; plan §5.
- **What is wrong.** The spec waived page and wording changes because "the described behavior is unchanged". Round 1 then added a new output key to both plugins. Plan §5 gives each phase its skill instructions and pages. "Outside the approved paths" is a limit an amendment could have lifted.
- **Consequence.** An agent on 0.3.27 sees `unjudged_outcomes` and no skill tells it the phase is not proven.
- **Reproduce.** `grep -rl unjudged skills docs plugins --include='*.md' --include='*.html'` returns nothing.
- **Class.** Completeness. It should precede the 0.3.27 release, and nothing ties the two deferrals to it.

**F4: The answer to the plan's first close question carries no caveat, and half of the first review's F1 is unanswered.**
`evidence/close/verification.json:134-136` against `:63-65`; `006-phase-3.md:160-161`; `notes/phase-3-observations.json`.
- **Missing caveat.** "All six were implemented, with observed results for each" does not say the results were read by hand or that no tool judged them. Only the answer at `:64` does.
- **Unanswered part.** The hand-read value for coverage-replay is two approval digests. For evidence-replay it is a map of file digests. Neither shows a refusal or the live-versus-simulated distinction the outcome names; those rest on the gate alone.
- **Stale by one phase.** The observations predate phase 4. The standing-check input pins `719da161…`; `devtools/release_plugins.py:54` now holds `932142f1…`.
- **Consequence.** An owner reading that one answer takes six independent observations of behaviour where there are four.
- **Class.** Hardening. Say it in the close record.

**F5: Nothing records the build check at close.**
`evidence/close/verification.json:21-25`; plan `:129`.
- **What is wrong.** The cadence is "After regeneration and at close on beast-3". The tool asks for no result, and beast-3 holds no log of a close run.
- **What I ran.** On beast-3, in `/tmp/obj323-c-test_spec_coverage` at `7ed111ed`: `uv run --no-project --python 3.11 python -B devtools/build_plugins.py --check` exited 0.
- **Class.** Completeness. Cite a run in the close record.

**F6: The close reviewer is again the same tool.**
`evidence/close/verification.json:40-43`; `.devtools/project.md` Review instrument; commit `2eb705a8`.
- **What is wrong.** The project bar is a reviewer in a different tool for the close. The close evidence commit carries a Claude trailer and I am Claude Code in a separate read-only session. Codex wrote the product code.
- **Wording.** The residual says "The review ran" and "The maintainer was told". Both were written before this round ran.
- **Class.** Completeness. Only the owner can clear it, and the sweep leaves it to the maintainer.

**F7: Style. Two inventory assertions no longer observe anything.**
`tests/test_objective_coverage.py:556-571`, `:1070-1084`. `seen` is filled in the parent before the cases run. There is no observable consequence, because `run_cases` collects every job's exception.

## What I checked and found true

- **Close gates.** The three logs on beast-3 hold 140.90s, 197.84s and 302.84s. Their end times put all three starts at 12:12:27. The three checkouts are clean at `7ed111ed`, and `7ed111ed..HEAD` changes only `verification.json`.
- **First review F2.** The candidate dvtm reports phases 1 to 4 complete at HEAD. Phase 3 lists all six outcomes as `unjudged_outcomes`. The replay rule is `phase_tool.py:2744-2749` and applies only off the live path.
- **First review F1.** The "No gap remains" sentence is gone. `verification.json:64`, `006:233` and `008:147` state the hand reading.
- **First review F3.** All six digests in `006:169-174` equal the SHA-256 of the expected value in the committed observations file. Expected, output and readback are identical.
- **First review F5.** `008:127` gives the run order. The four witness logs show 16 cases each in 2.21s, 3.12s, 2.96s and 2.93s.
- **Phase 4 record.** Logs match 10 cases in 72.52s, 1 in 2.30s and 212 in 160.18s. The red and mutation logs show the two missing-key failures. Handwritten source is 27 lines and tests 269.
- **Case lists.** `test_scope_at_close` still holds 22 cases per plugin and the automatic close with its exact summary. The other two tests keep their cases.
- **Standing check.** It is wired at `gates.yml:167-169` and in `check_behavior`. I recomputed the dependency fingerprint at HEAD and it equals the pin.
- **Sweep coverage.** All 27 questions are present: 24 from records 001 to 008 and the plan's three. Every other deferred ledger row is swept.
- **Evidence digests.** The rows of 006 and 008 match the files. 007 matches the intake at its own commit.
- **Not published.** No remote-tracking ref contains HEAD.

## What I could not check, and why

- **The gates themselves.** The owner asked for no more long runs. The logs hold pytest output only, so exit 0 is inferred from "1 passed".
- **The close check.** `attest-close` writes, so I did not run it.
- **The rest of `test_objective_repairs.py` after `99dcb790`.** The record claims it only at `9e2077ed`.
- **The dvtp candidate on this repository.** Its provider is disabled here.
- **Hosted checks and the GitHub scope variable.** No pull request has run.
- **Phases 1 and 2.** I read their open questions and tool status, not their bodies.
- **Durability.** The branch is 87 commits ahead of `origin/main`, and it and `refs/dvt-backup/*` exist only in this `/private/tmp` clone. A reboot can clear both.

All eleven deferrals name only "a follow-up to dev-tools#323"; opening issues needs the owner.

VERDICT: APPROVE
