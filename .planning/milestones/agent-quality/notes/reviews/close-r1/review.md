The focused suite exited 0 (103 passed). All 16 file hashes match the brief. The full suite is still running; I'll give the verdict once it finishes.

The full suite is still running. A monitor will report when it exits, and then I'll give the verdict.

# Close review close-r1: agent-quality

**Verdict: changes requested.** I found no fault in the code. All gates I reran exited 0, and the phase evidence checks out. But the close notes overstate C6 (Gemini's coder), cannot show that the owner approved the six paid runs, and leave four deferred questions with nowhere to go. The paid trial also ran on a script version that is not in any commit.

All 16 files match the SHA-256 values in the brief, at `2e02cdf` plus the uncommitted changes. I changed nothing in the repository.

## 1. Findings

**F1. The close sweep reports C6 as met for all five coders, but Gemini was never run through the command line the pool ships.** (completeness)
- **Where:** `close-sweep.md:11` against `skills/phase/process-phase/references/implement.md:106` and `notes/phase-5-prove.md:35-41`.
- **What's wrong:** C6 (plan line 63) asks for one real brief per coder "through its own command line".
  - The shipped Gemini line is `gemini -m <model> --approval-mode yolo -p …`.
  - The run that was measured used `--skip-trust --approval-mode auto_edit --output-format stream-json` with no `-m`, and the CLI exited 124 (timed out).
  - Record 006:111 says so itself: "No replacement Gemini invocation is claimed proven to completion."
  - The sweep says "All five authorized working trees passed both gates" and lists no leftover gap. The C6 row of the phase 5 ledger (F1) was "fixed" by documenting the difference, not by proving the shipped line.
- **What someone would see:** a reader of the close takes Gemini as a proven secondary coder. The plan's example trial roster includes `gemini`, yet `implement.md:161` gives trial instructions only for Qwen and Kimi. A project that adds `gemini` to `[trials]` runs a command that was never shown to complete.
- **To reproduce:** compare `implement.md:105-108` with `phase-5-prove.md:35-36` and the 124 in the table at line 15.
- **Fix:** mark C6 as partly met for Gemini and add a carried-forward item with a destination.

**F2. The paid qwen/qwen4-max trial ran on a script that is in no commit.** (hardening)
- **Where:** `notes/phase-6-trial.md:5` and `007-phase-6.md:113`.
- **What's wrong:**
  - The launched script's SHA-256 is `8ac961f2…` (also in `/private/tmp/agent-quality-phase6-launched-tool.sha256`).
  - I hashed every committed version of `coders_tool.py`, in both the source and plugin paths, across all commits that touch them: none matches. The phase 6 commits hold `94290f…` at `b1cb489`, `468d6c…` at `8eb4b6e` and `4374b6…` at `a7c8895`.
  - The trial's files are dated 15:35:20 to 15:35:56. That is after `b1cb489` (15:32:19) and before `8eb4b6e` (15:37:05).
- **What someone would see:**
  - The only live C7 evidence comes from bytes nobody can now read.
  - The independent review read `8eb4b6e`, not the launched script.
  - The claim "later fixture-only changes" cannot be checked.
  - The offline replay against the final script partly makes up for this. The trial result and the replay are distinct, as C1 claims.
- **Fix:** the close record should say that the runner is not retained, and that C7 holds for the shipped code only through the replay.

**F3. No file shows the owner approved the paid runs; the auto=true delegation doesn't cover them.** (completeness)
- **Where:** `README.md:30` and `notes/phase-6-gate.md:3`, against plan §8 (`agent-quality-plan.md:731-735`).
- **What's wrong:**
  - Plan §8 says each paid run is asked for by name and coder, and that "no delegation covers" a paid run.
  - The README's only record of what the owner authorized lists `auto=true`, local commits and Claude Code subscription reviews. Paid runs are not on that list.
  - The phase 5 and phase 6 approvals are labelled "Delegated approval (auto=true)".
  - `phase-5-spec.md:3`, `phase-6-spec.md:3` and record 007:111 state that "the owner authorized" the runs, but never quote or date the owner's words. `001-plan.md` does quote them for the plan gate.
- **What someone would see:** six paid provider sessions (five in phase 5, one in phase 6) whose authority under S0.6 rests on a delegated approval. I cannot check the conversation itself; the finding is about what the record holds.

**F4. Q3–Q6 are deferred to unnamed "maintainers", with no issue, milestone or ruling as a destination.** (completeness)
- **Where:** `close-sweep.md:23-26`.
- **What's wrong:**
  - The plan's close amendment (line 837) promises "owners and targets".
  - In dev-tools the maintainer is the owner, so "the coders maintainer" and "the review workflow maintainer" name no new holder.
  - No issue is filed or proposed. The component-index close turned its proposals into issues 39–46.
  - A smaller point: Q1, Q2 and Q8 were settled under delegated approval, not by the owner directly. The sweep says "Resolved at the phase 2 gate" without saying that gate was delegated.
- **What someone would see:** these questions go nowhere after the close.

**F5. The close sweep says "The existing plan PR was #57", but #57 is still open.** (style)
- **Where:** `close-sweep.md:41`.
- **Details:** `gh pr view 57` shows state OPEN, head `claude/agent-quality-metrics-0db534`, and that branch has 4 commits not pushed. `origin/main` has also moved to `7ade622` (PR #58), so the six stacked branches start from an old base.

## 2. Checked and found true

- **Attribution gate:** `coders_tool.py check --base d878631` gave "18 commit(s) checked, 0 refused", exit 0.
- **Other gates:** `build_plugins.py --check` and `components_index.py --check --strict` each exited 0. Both plugins are at version 0.1.15.
- **Tests:**
  - `tests/test_coders.py`: 103 passed, exit 0.
  - Full suite, run exactly as record 007 states it: 712 passed, 3 skipped (the non-UTF-8 filename fixtures), exit 0. The reported numbers reproduce on this host without the pinned-GND path.
- **Phase records 002–007:**
  - Every gate is measured, with a commit named.
  - The only non-zero exit is C4's expected exit 3 in record 004.
  - All 214 evidence digests match the bytes at the commit that added each record.
- **Plan:** the plan body is still the approved version (`663be9fa…` at `c7ca629` and at HEAD), and the uncommitted close changes only add 16 lines.
- **Trial result:** `/private/tmp/agent-quality-phase6-live/{result.json,report.txt,trial.patch}` match `phase-6-trial.md`. The patch is `75eed59e…`, and before.json equals after.json. The trial capture in `docs/coders.html:78-79` is that real output.
- **C7 code and test:** the runner (`coders_tool.py:972-1140`) works in a temporary private clone. It writes only `result.json` and `trial.patch` into the folder it names before starting, keeps raw logs in the Git common directory, and holds the run cap in a SQLite reservation. The test at `tests/test_coders.py:852-882` checks that HEAD, the index tree, the rounds file, the worktree list, branches, and the modified and untracked files are unchanged.
- **Review coverage:**
  - Rerunning `review_tool.py status` on each round gives exit 1 everywhere, matching `close-review-status.md`.
  - Every finding in each ledger was reproduced and is fixed or rejected; none is open.
  - Ledger counts match: 7, 3, 5, 3, 7 (5 findings plus 2 style notes) and 4.
  - The six repair commits had no second independent opinion, and the status note says so honestly.
- **Q7:** the reread-answers README (line 33) does say "Closed: no."
- **Owner-only actions:** no push, merge or tag was made for the implementation. The six local topic branches exist.

## 3. Could not check

- **The owner's actual words for the paid runs (F3)** are in a conversation I can't see.
- **The launched trial script's bytes (F2)** were not kept, and the raw provider transcripts are private, so I checked only their digests as recorded.
- **`devtools/ci_local.sh` (C8)** I did not run. It needs podman, and no push is pending.
- **The past paid runs** were not repeated; that is out of scope and would cost money.

VERDICT: CHANGES_REQUESTED
