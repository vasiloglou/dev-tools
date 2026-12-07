# Review: the Phase 6 amendment (plan-r5)

Both files match the SHA-256 values in the brief: the plan is `7e8650360f44…b648` and `002-plan.md` is `45fdf3f08faf…2cc`. HEAD is `0dd174e50b1c`.

I compared the amended plan with `notes/python-safety-contracts-plan-approved-baseline.md` (sha256 `85cd7e9d…ba8f`). The amendment touches only §0 lead text, the goal paragraph, the Phase 6 row in §4, the ordering sentence, §5, §8, the Phase 6 row in §9 and the "phases 2–6" sentence. Phases 1–5 are byte-identical to the approved baseline.

## 1. Findings

**F1. The hosted-page check cannot happen before close.** Blocking.
- **Where:** `notes/python-safety-contracts-plan.md:99`, against `:64` and `:66`.
- **What is wrong:** the Phase 6 verification row ends with "After an owner-authorized merge, check the hosted guide at `/dev-tools/python-safety-contracts.html`". C6 at line 64 says the guide is verified "before close", and line 66 says "Milestone close follows Phase 6". In this repository a milestone reaches `main` as one pull request, with every phase and the close record in it.
- **Observable consequence:** the Phase 6 record cannot hold the hosted check, and neither can the close record. The page is live only after the close PR merges. So C6, or the close's exit-predicate evaluation, either cites a check that has not run or records it as pending.
- **Reproduce** (read and git only):
  - `git log --oneline 1cc5f18^1..1cc5f18^2` shows PR #79 carrying `feat(phase-1)` through `docs(close): accept the reachability-evidence milestone`. PR #82 shows the same pattern.
  - `CONTRIBUTING.md` says the site "is served from `docs/` on `main`".
- **Fix:** move the hosted check to a post-merge observation that the close names as a residual or boundary. The alternative is to say Phase 6 merges in its own PR before close.

**F2. The default reviewer for Phase 6 would be the same tool that wrote it.** Blocking.
- **Where:** `notes/python-safety-contracts-plan.md:88`.
- **What is wrong:** §8 has Claude Code Fable 5.2 author Phase 6, then says to "use the project's independent review workflow for the resulting diff". This milestone is driven from Codex: the branch is `codex/python-safety-contracts`, the worktree is under `.codex/worktrees`, and `plan-r5/run.json` shows `"reviewer": "claude"`. With `reviewer = "auto"`, `review_tool.py` `pick_reviewer` (`skills/milestone/process-phase/scripts/review_tool.py:511-522`) gives a Codex-driven run the Claude reviewer.
- **Rule broken:** `skills/milestone/process-phase/references/review-tool.md:77` says "A fresh session of the same tool is not independent".
- **Observable consequence:** the Phase 6 diff review would have `run.json` `reviewer: claude` judging commits attributed to `claude/claude-fable-5-2`. That is not an independent review under the project's own rule.
- **Reproduce:** read `pick_reviewer`. Running `python3 skills/milestone/process-phase/scripts/review_tool.py reviewer` under Codex would print `"tool": "claude"`. I did not run it, because this session is Claude Code.
- **Fix:** §8 should require `--reviewer codex` for the Phase 6 diff. Another option is to name a different tool for the review, since the author is Claude.

**F3. The shared-navigation test is not named as a Phase 6 gate.** Hardening.
- **Where:** `notes/python-safety-contracts-plan.md:70` and `:99`.
- **What is wrong:** §5 asks for a new page that matches the navigation of the existing guides and is linked from the documentation index. `tests/test_disk_cleanup.py:1821` (`test_t83_every_page_has_the_same_navigation`) asserts that every `docs/*.html` has an identical nav link list. Adding the guide to the nav on only some pages fails it. The project runs only focused tests during a phase, and a disk-cleanup test file is not an obvious "affected" file for a docs page.
- **Observable consequence:** the failure first shows up in the full CI matrix when the close record reaches `main`.
- **Reproduce:** read the test, then `grep -n 'href=' docs/index.html | sed -n 1,10p` to see the nav block repeated on every page.
- **Fix:** name `tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation` as a Phase 6 focused gate, or let the spec name it.

**F4. C6 asks for a "real" cross-phase failure that no earlier phase must produce.** Hardening.
- **Where:** `notes/python-safety-contracts-plan.md:64` (C6) and `:99`.
- **What is wrong:** C6 requires that a reader can "follow a real cross-phase failure through correction and replay". The cross-phase failure in phases 1–5 is planted in a disposable repo by Phase 4 (line 97). Phase 5 separates seeded from naturally observed findings, and natural findings can be zero (line 98: "Zero reviewed natural findings…").
- **Observable consequence:** if "real" means naturally observed, nothing in phases 1–5 guarantees one exists, and C6 cannot be judged. If it means the Phase 4 seeded scenario, the wording conflicts with §6's line between seeded and natural findings.
- **Fix:** amend C6 to say "the Phase 4 seeded cross-phase scenario", or "a reproduced cross-phase scenario". No change to phases 1–5 is needed.

**F5. Phase 6 depends on a Phase 5 fixture that Phase 5 does not have to keep.** Completeness.
- **Where:** `notes/python-safety-contracts-plan.md:99`, against `:63` and `:98`.
- **What is wrong:** Phase 6 runs "the guide's commands against the disposable adopter fixture". Phase 5 trials "an independent disposable Python project" and never says that project is kept or can be rebuilt. §5 does give Phase 5 "the adoption example", which may be the same thing, but neither text says so.
- **Observable consequence:** if Phase 5 throws its project away, Phase 6 has nothing to run its commands against.
- **Fix:** have the Phase 5 spec retain or script the adopter fixture. This is the one place where an earlier phase gains an obligation, and its spec can take it: the Phase 5 plan text does not need to change.

**F6. The amendment record's gate line claims more than the owner said.** Hardening.
- **Where:** `002-plan.md:8`.
- **What is wrong:** the gate line reads `ruling: owner amended … sha256 7e8650…`. The verbatim owner output at line 23 gives a direction, not a ruling on those bytes. Line 27 itself says the Phase 6 wording "has yet to receive independent review".
- **Observable consequence:** a close audit that reads `gate.command` would treat `7e86…` as owner-ruled bytes, while the body says they are unreviewed. The owner still has to rule on the amended bytes after this round.

**F7. `001-plan.md` cites a digest its listed path no longer holds.** Hardening, outside the strict scope.
- **Where:** `001-plan.md:11-12`.
- **What is wrong:** the evidence lists `notes/python-safety-contracts-plan.md` with `85cd7e9d…`, but that path now hashes to `7e8650…`. `002-plan.md` makes up for it by citing the baseline copy, and `001` is still uncommitted.
- **Observable consequence:** the close review's digest check of `001`'s evidence fails at the cited path, unless the close names the baseline copy.

## 2. What I checked and found true

- Phases 1–5, their criteria, the §9 rows 1–5 and §10 are unchanged from the approved baseline. Line 101 widens "phases 2–5" to "phases 2–6", and nothing else changed.
- `docs/` is plain HTML with no build step, served from `main` at `https://vasiloglou.github.io/dev-tools/`. The path `/dev-tools/python-safety-contracts.html` is correct.
- The three reference pages exist: `docs/milestone.html`, `docs/components.html` and `docs/adopt.html`.
- `.devtools/coders_tool.settings.json` excludes only `docs/components/` under `docs/`, so the new page is a counted file. Its `coauthor_map` already maps "Claude Fable 5.2" to `claude/claude-fable-5-2`. Attribution under the existing rules works.
- A docs-only Phase 6 changes no skill. It needs no `release_plugins.py bump`. `build_plugins.py --check` still applies.
- The standing design rules "Captures on the site are real output" and "The page that describes it is updated too" fit the plan. §5 keeps per-phase documentation with each behaviour change, and Phase 6 adds a consolidated guide on top.
- The ordering is consistent across §4, line 66, the README roadmap table and `002-plan.md`: Phase 6 comes after Phase 5 and before close.
- Answer to the question: no change to the text of phases 1–5 is required. F5 is best handled in the Phase 5 spec. F1 through F4 are repairs to the Phase 6 and §8 wording.

## 3. What I could not check, and why

- **The effective reviewer under a Codex driver:** I did not run `review_tool.py reviewer`. F2 rests on reading `pick_reviewer` and `run.json`.
- **Whether the owner means Phase 6 to merge separately:** nothing in the files says so. F1 assumes the established pattern of one PR per milestone.
- **The visual-parity criterion:** it has no gate I could find, so I cannot judge whether it can be decided objectively.
- **The full test suite and live site:** I ran neither, to stay within the read-only scope.

VERDICT: CHANGES_REQUESTED
