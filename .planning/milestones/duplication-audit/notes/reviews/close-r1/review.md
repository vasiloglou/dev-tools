# Close review (close-r1) of the duplication-audit milestone

**Short answer:** besides the pending matrix, the close has gaps in its records. None is a product defect I found. F1 is a blocking gap in the close's records: unreviewed product code that the sweep never mentions. F2–F4 are smaller record fixes. All are text fixes, but the close skill requires them before the close record.

**Integrity check:** HEAD is `94591ff31b9a`. All eight files named in the brief match their SHA-256. All 12 evidence files and the three phase records also match the digests in `005-verification.md`.

## 1. Findings

**F1: product code at HEAD has unreviewed changes, and the close never accepts that as a residual.** (completeness; blocks the close record)
- **Where:** `notes/question-sweep.md:3-14` and `notes/close-review.md:9`. The rule they miss is in `process-milestone/SKILL.md:143-150`.
- **What's wrong:** I ran `review_tool.py status` over `notes/reviews/`. It exited 1 and lists these as unreviewed (changed since the round that read them):
  - `skills/phase/process-phase/scripts/phase_tool.py` and its plugin copy (changed since phase-3-r2)
  - both copies of `implement.md` (since phase-3-r2)
  - three copies of `review_tool.py` (since phase-2-r2)
  - `tests/test_tools.py` (since phase-3-r2)
- `004-phase-3.md:9` says that after approval the command gained new behaviour: a restart for an unaccepted wave, and recovery of a detached checkout after the CAS. "No subsequent external phase round was run for them."
- The close review mentions this hardening in passing (line 9), but the sweep has no row that accepts it or names a target. This close round is limited to records, so it cannot cover those bytes either.
- **Consequence:** the close record would cite phase reviews for a product tree the review helper itself calls unreviewed. The skill says such files "carry no review opinion".
- **Fix:** either run a code review round on the post-approval changes, or add a sweep row that accepts them as an explicit residual under the delegated ruling.
- **Reproduce:** `python3 plugins/dvt-milestone/skills/process-phase/scripts/review_tool.py status .planning/milestones/duplication-audit/notes/reviews` (exit 1).

**F2: findings deferred "to close" are not disposed of in the sweep.** (completeness)
- **Where:**
  - `notes/reviews/phase-1-r2/FINDINGS.md`, F4: "Retain as optional regression tests at close". This covers unrelated history and committed receipt tampering.
  - `phase-2-r1` F9: "revisit at close".
  - `phase-3-r1` F8.
- **What's wrong:** sweep row 14 covers the refactoring in F9 and F8 in general terms. Nothing in the sweep or the close review mentions phase-1-r2 F4.
- **Consequence:** a deferred finding disappears without being resolved, carried or retired, which `SKILL.md:149-150` forbids.
- **Reproduce:** read only.

**F3: the plan's close criterion "actual review count recorded" is not met.** (completeness)
- **Where:** `notes/duplication-audit-plan.md:67` and `:69`, against `notes/close-review.md`.
- **What's wrong:** the close review gives no count of reviews per plan or per wave, overall or by subject. The rounds are plan ×3, phase ×6, one live rehearsal review, and close ×1.
- The platform results are honestly marked as pending with the matrix. The review count is not pending; it is simply missing.
- **Reproduce:** read only.

**F4: the delegated spec rulings for phases 2 and 3 are not bound to the bytes they approved, and the plan says something different.** (completeness)
- **Where:** `notes/phase-2-spec.md` (last line) and `notes/phase-3-spec.md:27`.
- **What's wrong:**
  - Both record "Owner ruling under auto mode" with no spec SHA-256.
  - `003-phase-2.md`, `004-phase-3.md` and `005-verification.md` do not cite either spec at all; `grep` finds no reference.
  - `SKILL.md:48-49` requires a delegated approval to carry the exact SHA-256 and its authorization source.
  - The approved plan says "No delegated approvals" (`plan.md:58`) and "The owner will rule separately on … each phase spec" (`:84`).
- **What is in order:** the authority exists. `phase-1-spec-gate.md:3` records the owner's "yes go in auto mode", and `.devtools/project.md:110` allows `auto=true`.
- **Consequence:** nothing records which spec bytes were approved, and the change from the plan's protocol appears neither as an amendment nor as a sweep row.

**F5: the "Repaired at" cells in seven ledgers are not commits.** (hardening)
- **Where:** the ledgers of plan-r1, phase-1-r1, phase-1-r2, phase-2-r1, phase-2-r2, phase-3-r1 and phase-3-r2. They use values like "Round 2 brief" and "Phase 1 record".
- **Consequence:** `review_tool.py status` reports about 40 problems and exits 1, so the close cannot cite a clean status run. The commits now exist (ddd211a, 0fa598c, 8dd8273), so filling the cells in is mechanical.

**F6 (style): two "gates" in `005-verification.md` are descriptions, not commands.**
- **Where:** `005-verification.md:10`, for example "phase-1 structural selection (12 cases…)", and line 8.
- **Consequence:** nobody can re-run them exactly. The evidence files do hold the outputs.

## 2. What I checked and found true

- `94591ff` changes only `tests/test_from_gsd.py` plus records and evidence. No product bytes changed.
- I ran `check.py --range origin/main..94591ff`, the full range including the verification commit. Every commit exited 0. The record only covered the range up to `8dd8273`.
- The close is honest about its limits: the matrix is pending, hosted CI is separate, and nothing was merged, tagged or published.
- The owner's plan ruling is in `001-plan.md` and binds the plan and amendment digests.
- The amendment's acceptance cases have tests:
  - `test_solo_wave_refuses_early_dispatch_and_fast_forwards_exact_candidate` checks the solo case, wave-2 refusal, an unchanged phase SHA and recovery after the CAS.
  - The absence of a wave-2 admission record is asserted in `test_midimplementation_legacy_admission_and_edited_plan` (`tests/test_tools.py:4477`).
- The rehearsal files support the live claim in `004-phase-3.md:8`: refusal, then a keyed disposition, then a fast-forward.
- The sweep covers the plan-r3 deferrals (F1–F5) and the open questions from the phase records (UTF-8, the trust boundary, local versus hosted CI).

## 3. What I could not check

- **The test matrix and full suite:** the brief told me not to run them.
- **Whether the unreviewed post-approval code is correct:** this round covers records only.
- **The external facts:** the owner's chat rulings and the live Claude rehearsal run are visible only through the records.

VERDICT: CHANGES_REQUESTED
