Both files match the SHA-256 values in the brief: the plan is `5ee74dcf…8192` and `plan-r5/FINDINGS.md` is `e4de1d30…7530`. HEAD is `92c571750ad5`. The plan is the only uncommitted file among those named. `001-plan.md`, `002-plan.md` and the approved baseline (`85cd7e9d…ba8f`) were committed in `92c5717`.

I compared the plan with HEAD's version (`7e8650…b648`, the bytes plan-r5 reviewed) and with the approved baseline. Against HEAD, only four lines changed: 64 (C6), 70 (§5), 88 (§8) and 99 (§9 row 6). Against the baseline, Phases 1–5 in §4, §9 rows 1–5 and §10 are still byte-identical.

## 1. Findings

**F1. Nothing in the plan says who records the hosted observation, or where.** Hardening.
- **Where:** `notes/python-safety-contracts-plan.md:99`, read with `:7`.
- **What is wrong:** line 99 now puts the hosted check at `/dev-tools/python-safety-contracts.html` "outside the local Phase 6 and close gates". That settles the gate question. But the plan names no owner, record or residual for the check. The close record is the last numbered record, it is in the merged PR, and records are never edited after commit. So no artifact in the milestone can hold the result. Line 7 says "The milestone completes its GitHub Pages guide in Phase 6 before close". A reader can take "GitHub Pages guide" to mean the hosted page.
- **Observable consequence:** suppose Pages serving fails after the merge, for example because Pages is disabled or the file is excluded. The milestone would show as closed, and nothing would show the hosted guide was never observed.
  - `process-milestone/SKILL.md:155-158,171` does make the close list residuals and boundaries, and keep an external prerequisite pending. So a careful close would name the check anyway. The plan just doesn't require it.
- **Reproduce:** read only. Read lines 7 and 99, then search the plan for "residual": §7 is the only hit, and it doesn't mention the check.
- **Fix:** add one clause saying the close names the hosted check as a boundary, with its owner. Or leave it to the Phase 6 spec.

**F2. The plan-r5 ledger marks F6 and F7 `fixed`, but the record that would repair them doesn't exist yet.** Hardening.
- **Where:** `notes/reviews/plan-r5/FINDINGS.md:23-24`.
- **What is wrong:** the ledger's own rules (line 9) say "Repaired at" is the commit or tag that holds the repaired bytes. For F6 and F7 it says "Delegated plan ruling after follow-up" and "Preserved baseline and next plan record". Neither record exists: the folder ends at `003-phase-1-spec.md`.
  - `002-plan.md:8` is committed, so it can't be changed. It still reads `ruling: owner amended … sha256 7e8650…`, and those bytes are no longer the plan.
  - `001-plan.md:11-12` still cites the plan path with `85cd7e9d…`, but that path now hashes to `5ee74dcf…`.
- **Observable consequence:** run `shasum -a 256` on `001`'s evidence path and it won't match. A close audit that trusts the ledger would think F6 and F7 are repaired when they aren't. Writing the next plan record fixes this. Until then the honest disposition is `open`, or `deferred` to that record.
- **Reproduce:** `ls .planning/milestones/python-safety-contracts/`. Then hash `notes/python-safety-contracts-plan.md` and compare it with `001-plan.md:12` and `002-plan.md:8`.

**F3. Phase 4's seeded scenario has no retention requirement of its own.** Hardening, low confidence.
- **Where:** `:64` (C6), against `:97` and `:70`.
- **What is wrong:** C6 now walks the reader through "the reproduced, seeded Phase 4 cross-phase regression". Row 97 builds that scenario in "a disposable repo". The F5 repair (line 70) requires Phase 5 to keep a fixture or recipe, but nothing requires Phase 4 to keep its own.
  - Line 98 ("Run the same scenarios on both pilots") probably re-creates the Phase 4 scenario inside the retained Phase 5 fixture, which would cover this. But the plan doesn't say which scenarios "the same" means.
- **Observable consequence:** if both readings fail, the Phase 6 author has no way to regenerate the worked example's captures. That conflicts with the standing rule that captures on the site are real output. The Phase 5 or Phase 6 spec can settle it.

## 2. What I checked and found true

**plan-r5 F1 to F5:**
- **F1, resolved.** Line 99 moves the hosted check outside the local Phase 6 and close gates. C6's "before close" (line 64) now covers only local work: navigation, examples and visual parity. So the plan allows a local close before a separate post-merge observation. This is the same pattern the plan already uses for the full CI matrix, which runs "when that record reaches main" (line 88).
- **F2, resolved.**
  - Line 88 requires `--reviewer codex` for the Phase 6 diff, which Claude Code Fable writes.
  - `pick_reviewer` (`review_tool.py:511-514`) returns an explicit name before it looks at `auto`. The usage line (`:8`) lists `run DIR [--reviewer codex|claude]`.
  - Codex is a different tool from the author, which satisfies `review-tool.md`'s independence rule.
- **F3, resolved.** Line 99 names `tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation`. The test is at line 1821. I ran it on the current tree and it passed: `1 passed in 0.16s`.
- **F4, resolved.** C6 now says "reproduced, seeded Phase 4 cross-phase regression". That fits the line between seeded and natural findings drawn in §6 and line 98.
- **F5, resolved at plan level.** Line 70 says the Phase 5 spec "must retain a fixture or a deterministic reconstruction recipe for Phase 6". The text of Phase 5 in §4 and §9 is unchanged.

**Provenance and consistency:**
- **F6 and F7, provenance is correct.** The line 3 header now calls `002` owner *direction* and points to the preserved baseline copy. The baseline copy hashes to `85cd7e9d…`, matching `001`'s approved digest.
- **Phase order is consistent.** §4, line 66, `README.md` and `002-plan.md` all have Phase 6 after Phase 5 and before close.
- **Remaining blockers:** none in the plan text. The amendment's own ruling (the delegated record over `5ee74dcf…`) is still to be written. That is the normal next step, not a defect in the plan.

## 3. What I could not check, and why

- **The owner's delegated authorization:** no file in the repository holds it. §8 says `auto=false`, so the delegated record should quote the authorization word for word.
- **Running `--reviewer codex` from a Codex driver:** I read the code but did not run the review helper.
- **"Visual parity" in C6:** it still has no objective gate. I left it to the Phase 6 spec.
- **The full test suite, the site preview and the hosted site:** I didn't run them, to stay read-only.

VERDICT: APPROVE
