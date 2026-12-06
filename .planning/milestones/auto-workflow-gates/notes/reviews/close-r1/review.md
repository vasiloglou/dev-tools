I've finished the close review: **changes requested**. The shipped skill text meets the auto contract within its recorded limits; the problem is the review evidence. The milestone's own close step requires the review helper's `status` command to be run before any review is cited, and right now it exits 1 on every review round of this milestone. That is quick to fix and needs no product change.

All five SHA-256 values in the brief match the files on disk, and HEAD is `e81482ed8570`. I edited nothing; the only untracked folder is `close-r1/`.

## 1. Findings

**F1: blocking for the close record, recoverable.** All five findings ledgers (`notes/reviews/{plan-r1,plan-r2,phase-1-r1,phase-1-r2,phase-1-r3}/FINDINGS.md`, line 1) use their own columns (`ID | Verified evidence/Verification… | Class | Disposition`). The helper expects `Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes` (`review_tool.py:134`, read at `:669`).
- **What's wrong:** `plugins/dvt-milestone/skills/process-milestone/SKILL.md:150-153` says to run the helper's `status` before citing any review. Because the header doesn't match, the helper finds no rows.
- **What you'd see:** `status` reports "the ledger has no rows" for every round and exits 1. No ledger has a yes/no `Reproduced` column, so the "reproduce before believing" rule is shown only in free prose. A close record citing these reviews would be citing rounds the helper flags as having problems.
- **Fix:** rewrite the ledgers in the helper's columns, then rerun `status` until it exits 0, apart from close-r1 itself.
  - `002-phase-1.md` cites `phase-1-r3/FINDINGS.md` by digest. That citation stays checkable from history at `e81482e`.
  - The close record should say the ledger bytes changed after `002` cited them.
- **Reproduce:** `python3 plugins/dvt-milestone/skills/process-phase/scripts/review_tool.py status .planning/milestones/auto-workflow-gates/notes/reviews; echo $?` gives exit 1.

**F2: hardening (process). Phase review went one round past the plan's own limit.**
- **The rule:** `notes/auto-workflow-gates-plan.md:60` says "One review round may follow a verified blocker repair. Stop on hardening alone."
- **What happened:** round 1 found a blocker, so round 2 was allowed. Round 2 approved with hardening and completeness findings only, yet round 3 ran on the repair of round 2's hardening finding F1.
- **What the record says:** `close-sweep.md:14` says review "stopped after two approvals and no new blocking finding". That restates the rule in a way that permits round 3.
- **Consequence:** one Claude review call beyond the delegated limit. It was the authorized tool, so this is not an unauthorized action. It did mean the final shipped bytes carry a review opinion.
- **Fix:** the close record should state the deviation in the plan's own words rather than the restated rule.
- **Reproduce:** compare the `VERDICT` lines and `FINDINGS.md` of phase-1-r2 and phase-1-r3 with plan line 60.

**F3: completeness. The phase record doesn't list all the gates it ran, and lacks the boundary statement.** `002-phase-1.md:7-11` lists two gates. The body mentions others without their commands: the strict index, the reach gate output, the staged check and the branch commit range.
- `milestone-record-format.md` says "every selected gate is in the front matter with its own exit". `review-and-record.md:53` requires the record to say "one reviewer is one reviewer" in a boundary section.
- `002` has neither the boundary section nor that sentence. The earlier milestone's records (`reachability-upgrade/002`, `003`) did include it.
- **Consequence:** a reader can't recompute those gate claims from the record. Records can't be edited, so the close record should list those commands with their exits and add the boundary statement.
- I reran two of them myself:
  - `components_index.py --check --strict` exited 0.
  - `check.py --range 2ea1e2f..HEAD` exited 0.

**F4: an issue that predates this milestone, not a blocker.** `process-phase/SKILL.md:371` requires each commit to carry a coder stamp and a `check --base` before completion. The project keeps `.devtools/coders_tool.settings.json`.
- **What you'd see:** `coders_tool.py check --base 2ea1e2f` exits 1. It refuses `cc63948`, `53bf350` and `5460d7b` for having no `Coded-By` trailer.
- **Why it isn't a blocker:** the reachability-upgrade milestone has the same gap (8 of 8 commits refused from `24724f6~1`), and CI does not run this check.
- **Fix:** the close record should name it as a residual. Rewriting the local commits would change hashes that the records and review briefs cite.

**F5: style.** These would have no observable effect on a workflow decision:
- The approved plan bytes still say "Plan review pending" (`plan.md:3`), and the spec still says "Awaiting plan review and delegated approval" (`phase-1-spec.md:3`).
- `docs/milestone.html` dropped the earlier "does not … invent a result" bullet.

## 2. What I checked and found true

- **Shipped files:** the source and plugin copies of both skills differ only in the build's path substitutions. `build_plugins.py --check` exited 0, and the version is 0.1.52 in both plugin manifests.
- **The nine spec scenarios, walked against the shipped text by reading:** each has wording that produces the expected result.
  - Owner chose Claude and local close: Claude reviews only within the grant (`process-phase:102-105`, `process-milestone:141-144`).
  - A project-suggested paid reviewer when the owner chose local-only: blocked, never used (`:88-89`, `:106-109`; `process-milestone:109-110`).
  - First run with no choice yet: one bundled intake with a local-only option, unanswered grants nothing (`:84-90`).
  - A nested phase reuses the milestone's choice; a direct phase's grant ends with that phase (`:99-100`).
  - An old milestone resumed without a verifiable choice goes local-only (`:96-99`).
  - Coder maintenance that is due but not selected keeps the installed version without a made-up owner answer (`:10-16`).
  - Manual mode keeps its stops: the STOP rows, the step 2 go-ahead and `process-milestone:46-48`.
  - A failed gate gets a status entry and the completion record stays pending (`:106-109`).
  - A revocation is honoured at once (`:94-95`).
- **Ordering:** the plan and spec ruling (`fb35f01`) comes before the first product commit (`cc63948`). All evidence digests cited in `001` and `002` match the files on disk.
- **Link:** the `#auto-intake` link from `process-milestone:50` resolves to the heading at `process-phase:80`.
- **Authority:** the owner-only items in `.devtools/project.md:110-115` (merge, tag, posting to GitHub) aren't widened by the new text. The coordinator's PR line now requires authorization for the scope.
- **Close sweep:** its rows match the shipped text. The two accepted residuals are real and fail safe, granting nothing unauthorized:
  - **Switching a manual milestone to auto:** earlier manual work counts as a resume and goes local-only. Restating the choices fixes it ("Only a new owner instruction can expand the grant").
  - **A new chat without verifiable authorization** stays local-only.

## 3. What I could not check

- **The full local suite:** I didn't run it and make no claim about its exit; it is a separate close condition.
- **The focused pytest files:** I didn't run them, to stay read-only. `002` records their exit as 0.
- **How assistants actually behave under the new text:** not measured. Every scenario result above comes from reading.
- **Which chat holds the owner instruction:** I can't verify that `auto-intake.md`'s "this chat" is the session running this close. Under the new text, a different session would itself be held to local-only, the accepted cross-session residual.
- **The plan's "reach and staged gates":** I didn't rerun `reach_gate.py phase` or `check.py --staged`.

VERDICT: CHANGES_REQUESTED
