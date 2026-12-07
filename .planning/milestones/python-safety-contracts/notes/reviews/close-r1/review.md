# Close review close-r1: the Python safety contracts milestone, local close

**The target moved during the review.** All 13 files in the brief matched their SHA-256 when I started, with HEAD at `6b9c214`. While I was reviewing, another process rewrote the branch. `6b9c214` became `5257df0` and `19725b6` became `2e5c016`. The trees differ only by 3 lines in `.devtools/components/COMPONENTS.md`, which are component descriptions of the upstream token-backfill work. The same process also changed three product files without committing them (see F1). Everything below was read against the brief's bytes, which are unchanged at the new HEAD apart from that index file and the uncommitted edits.

## 1. Findings

**F1 (blocks the close record): `notes/close-sweep.md:22` and `notes/close-reach-report.json` point at commits the branch no longer contains.**
- The sweep names the integration as `19725b6` and the refreshed report as `6b9c214`.
- The report's `head` and `comparison` are `6b9c214`.
- Neither commit is an ancestor of the branch any more.
- The working tree also now holds uncommitted product edits to `skills/commit-checks/references/upgrade-prior.json` and its two generated copies under `plugins/dvtm` and `plugins/dvtp`, modified at 01:26:16. No review or reach report covers them.
- **What someone would see:** a fresh clone of the pushed branch cannot find either cited commit, and the "two obligations, zero missing" result does not describe the head being closed.
- **Reproduce:** `git merge-base --is-ancestor 6b9c214 HEAD` (exits 1), `git diff 6b9c214 HEAD --stat`, `git status --short`.
- **Fix:** finish the in-progress work, rerun the cumulative report at the final head, and rebind line 22 and the report before writing the close record.

**F2 (hardening): the Phase 6 gates in `015-phase-6.md` (lines 8, 16, 18 and 22) run scripts that exist only in `/private/tmp`.**
- These are `python-safety-guide-adopter.py`, `python-safety-pages-links.py`, `python-safety-preview.mjs` and `python-safety-refresh-reach.py`.
- None of them is committed, and the record gives no digest for any of them.
- Round 3's two repairs (`f3f9139`) were never read by a reviewer. The convergence rule moved their verification to running code, and that code is the adopter script.
- **What someone would see:** in a fresh checkout or on another machine, the evidence for the final guide text cannot be rerun. This cuts against plan §0, "Keep decisions and evidence recoverable".
- I did reproduce the result, so the claim itself holds. I ran the script from a clean `git archive` export of `6b9c214` in `/tmp` and it exited 0: `disabled 0, trial satisfied 0, staged enforced violation 1, staged corrected replay 0` and `missing ref 2, inspection 2, live violation 1, staged correction selected and satisfied 0`. The script takes its commands from the guide's own `<pre>` blocks.
- **Fix:** keep the script, or its digest plus a committed copy, under `notes/` before close.

**F3 (completeness): an uncommitted, tool-made edit to an earlier review round is not mentioned in the sweep.**
- `notes/reviews/phase-5-r1/review.md` and `run.json` are modified. `review_tool.py sanitize` replaced an absolute home path.
- `run.json` keeps the original digest (`95f16c9a…`, which matches HEAD) and adds `sanitized_sha256`.
- `013-phase-5.md` does not cite the r1 `review.md`, so no record's evidence breaks.
- The close-sweep audit should still say this happened, and the edit should be committed with the close.

## 2. What I checked and found true

- **C1:** Phase 1 records 191 passed, plus the build, index, staged and reach gates. The deferred schema, depth and journal cases are carried forward as residuals in the sweep.
- **C2:**
  - The tuning set scored 10/10 in all three evaluation files.
  - The first holdback (checker tree `7f56f77`) had 2/2 defects found and 0/2 controls flagged. One control came back `unresolved` rather than `clear`, which is why the sweep reports it as 3/4.
  - The fresh holdback scored 4/4 on checker trees `d6a9368`, `ff15ead` and `c687b4`.
  - The sealed corpus review was restored to `phase-2-corpus-r2/review.md` at `79e5750`, with the same digest `0763227e…` that 006 names.
- **C3/C4:** `tests/test_python_contracts.py` and the three `test_python_safety_*` files cover every listed outcome:
  - unrelated edit selects zero;
  - a one-line helper regression is detected;
  - a missing interpreter, a missing case and a stale report each give an unverified result;
  - a changed fixture or configuration invalidates earlier evidence;
  - an expired waiver does not hide a regression;
  - a base amendment authorizes only the exact new test, and an older fork or candidate imitation is refused;
  - a missing checkpoint is unverified.
  - I ran them with the navigation test: 56 tests in about 35 s, exit 0. I disabled the pytest cache and bytecode writes, and the tree was unchanged afterwards.
- **C5:** The pilot summary, the 013 record and the guide's table agree: 0.032 / 1.629 / 0.028 / 0.343 s, trial runs exit 0 and enforced runs exit 1. Field precision and triage time are stated as unavailable, as plan §9 allows.
- **C6 and the Phase 6 review stop:**
  - Round 3 had 2 self-inflicted findings out of 2, which exceeds the one-half limit in `review-convergence.md`. The three-round budget was declared in plan §8 before round 2.
  - Five guides link to the new page.
  - The live walkthrough reproduced (F2).
- **Delegated rulings:** `.devtools/project.md:110` lets `auto=true` cover plan, spec and close rulings. `notes/auto-intake.md` records the owner's invocation.
- **Pages integration claim:** between `379557c` and HEAD, the only change to the six Phase 6 pages is one line in `adopt.html`. The 015 digest for `adopt.html` is preserved at `379557c`, as the sweep says.
- **Local close versus post-merge:** the hosted page and the full CI matrix are consistently assigned to after the merge, in the plan (§8 and §9), 004, 014, 015 and the sweep.
- **Build:** `build_plugins.py --check` exited 0 on a clean export of `6b9c214` and on the current tree. One earlier run exited 1 with "stale", and it lined up in time with the concurrent edit landing.

## 3. What I could not check

- The full test suite and the focused reruns against the new main, because they were still in progress per the brief.
- The final head, because it is still moving.
- `pages-links.py`, `preview.mjs` and the viewport screenshots: I did not run them.
- The phase-gate reachability runs: I did not rerun them.
- Whether the C5 pilot JSON matches the raw timings. I trusted the summary that phase-5-r2 reviewed.

VERDICT: CHANGES_REQUESTED
