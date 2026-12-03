I found one blocking problem, so my verdict is **changes requested**. All 23 SHA-256 values match the brief, so I reviewed the exact bytes it names. I only read the code and ran tests; the working tree is unchanged. Re-running the parallel test left two scratch folders under `/tmp/p3rev.*`.

## Findings

**F1 — blocking. The parallel workflow can't reach `implemented` while its track branches still exist.**
- **Where:** `tests/test_tools.py:4394`, against `require_phase_branches` (`phase_tool.py:3222`, called from `advance_locked`) and the track instructions in `references/implement.md` (lines 21–22).
- **What happens:** `test_parallel_wave_needs_individual_and_combined_evidence` fails here (`assert 1 == 0`).
- **Cause:** I re-ran the test body and printed the final `advance`. It refuses with `UNREGISTERED_BRANCH` and names `track2`. The reference tells the supervisor to start a track branch per plan, then to "keep the candidate branch and reviewed commits available through Verify." The phase's branch ownership check treats those track branches as unregistered phase work.
- **Check:** after `git branch -D track1 track2`, the same `advance` exits 0.
- **Consequence:** every parallel wave that follows the documented flow is blocked at `implemented` until the tracks are deleted. Deleting them also leaves the track commits unreachable. `wave_previous` re-audits those commits, so after a `git gc` they'd be gone and `implemented` would refuse for good.
- **Fix:** either have `wave-start` register (or exempt) the integration and track branches, or have the reference say to keep the commits reachable some other way. Then make the test pass.
- **Reproduce:** run the brief's pytest command with `-k parallel_wave_needs`.

**F2 — blocking. Upgrading mid-implementation can lock a phase permanently.** (Found by reading; not run.)
- **Where:** `phase_tool.py:2679–2697` (`wave_previous`), `2769–2772` (the legacy path of `wave-start`) and `3004–3010` (the gate).
- **What happens:** `waves` only holds adopted plans, and the legacy path of `wave-start` records nothing. Take a legacy upgrade where plan 01-02 (wave 2) is edited through gap planning and adopted, while 01-03 (wave 3) is unchanged and stays legacy.
  - Wave 2 is accepted at candidate C.
  - The legacy wave 3 commits land on the phase branch under the old workflow.
  - `advance --to implemented` then calls `wave_previous(..., None, head)`. Because `wave_unchanged(C, head)` is false, it refuses with "phase branch moved after reviewed integration".
- **Consequence:** this is a hard problem, so a DEC can't override it, and the phase can never reach `implemented`. That contradicts the spec's "Preserve pre-upgrade approved work". The test only covers a legacy wave that comes after no adopted wave.

**F3 — hardening. Commits of other evidence after acceptance break the wave sequence.** (Found by reading.)
- **Where:** `phase_tool.py:2667–2676` (`wave_unchanged`).
- **What happens:** the only changes allowed between an accepted candidate and the next wave's base (or `implemented`) are files under `NN-EVIDENCE/dedup/**` and files named `NN-MM-SUMMARY.md`.
- **Input:** commit `.planning/phases/01-scan/01-EVIDENCE/briefs/01-02-T1-r1.md`, which `implement.md` §2.1 requires, to the phase branch after acceptance. That path isn't under `01-EVIDENCE/dedup`, and its folder isn't the phase folder, so the function returns `False`.
- **Consequence:** the next `wave-start` refuses ("broken wave admission sequence" or "phase branch moved after reviewed integration"). The reference only says "Commit the evidence and SUMMARY", so this is easy to trip.

**F4 — hardening. A refused acceptance can leave a record that blocks a later retry.**
- **Where:** `phase_tool.py:2808–2809`.
- **What happens:** `integration.json` is published before `wave_apply` checks that the command runs from the phase checkout and that the tree is clean. If `wave-accept` is run from the wrong checkout, the file is still written and the command then refuses.
- **Consequence:** a retry with a repaired candidate hits "conflicting immutable evidence" until someone deletes the untracked file by hand. A refused `wave-start` can likewise leave the integration branch it already created (line 2785) behind, for example when wave W is started again after it was accepted.

**F5 — hardening. Nothing checks that the `--approved-rev` commit was actually approved.**
- **Where:** `phase_tool.py:1077`.
- **What happens:** at plan_approved, `dedup-init --approved-rev` accepts any reachable commit that has plan files. Committing an edited plan and passing HEAD makes that edit a "legacy" plan, which skips the gap planning the spec requires for edited plans.
- **Suggestion:** check that `STATE.md` at that revision shows the plans already approved. The trust model may intentionally rely on the supervisor here.

**F6 — completeness. Some of the spec's acceptance cases have no test.**
- No test reaches the earlier-producer check, `wave_producers` (lines 2710–2743), in either its Python or non-Python branch. The existing deferred-producer test (`test_tools.py:4050`) predates this phase and never calls `wave-start`.
- No test covers a successful gap re-entry: a new plan with its own base, reapproval and a new admission.
- Retry after an interrupted fast-forward isn't tested.

**F7 — completeness. The rehearsal is missing its resolving step and review count.**
- `gates.json` shows `check --dedup` exiting 1 and then 0 for the same candidate, but doesn't record what resolved it (presumably a `dedup-retain` line in the SUMMARY).
- The review count isn't stated; one `run.json` implies one review.

**F8 — style.**
- `wave_audits` (lines 2653–2657) reads the latest track packet before `audit_check`. A missing packet therefore reports the misleading "track contains another plan's product changes".
- `wave_context` throws a `TypeError` when neither `phase_branch` nor `base_branch` is set.
- `wave_producers` re-reads `review.md` without its hash check, which is safe only because `wave_previous` already ran.

## What I checked and found true

- **Tests:** `solo_wave_refuses` and `midimplementation_legacy` exit 0, and `parallel_wave_needs` fails (F1).
- **Solo wave:**
  - `wave-start 01 2` is refused before wave 1 is accepted, and is allowed after.
  - `wave-start` repeated with identical inputs succeeds, and a refusal publishes no admission record.
  - The phase branch stays at its base while acceptance is refused, then moves exactly to the candidate.
  - `implemented` is refused even with a DEC, because gate problems marked "dedup:" count as hard.
- **Integration CAS** (`wave_apply`):
  - A single `git update-ref --stdin` transaction checks that the integration branch is at the candidate and that the phase branch is still at its old value.
  - The fast-forward is checked first, and staged or unstaged tracked edits are refused.
  - `switch --detach` before the update guards untracked files, and the checkout is reattached in `finally`.
  - On retry, if the ref has already moved to the candidate, the same `integration.json` completes the acceptance.
- **Upgrade behaviour:**
  - The plan-set pointer and manifest written at plan_approved refuse a changed plan inventory.
  - An edited legacy plan loses its legacy status and needs a receipt.
- **Audit packet:** the component index is now read from the candidate tree, and is checked against the checkout only while the candidate is an ancestor of HEAD.
- **Rehearsal:**
  - The review is substantively right: `schedule` duplicates `enqueue` in `jobs.py`.
  - `run.json` hashes match `BRIEF.md` and `review.md`, and the reviewer was claude with the driver set to codex.
  - The phase branch went from `dc4c7e3` to `e553d7c`, which equals the candidate, and the refusal is shown before acceptance.
- **Standing check (code fitted to its examples):**
  - The SUMMARY filename regex in `wave_unchanged` is a flat token, so it's fine. I tried `01.1-02-SUMMARY.md`; `re.escape` handles it.
  - `--track` parsing with `partition("=")` is fine.
  - Parsing `git cherry` with `"- "` reads Git's own fixed output, which is fine.
  - Taking a plan's phase as the text before the first hyphen is fine for nested IDs such as `01.1-02`.
  - The reviewer-answer regex was moved out of `audit_check` unchanged into `audit_answer`; it isn't a new matcher.
  - None of these broke on an input outside the fixtures.
- **Copies:** the source and plugin copies of `phase_tool.py` are byte-identical. The plugin version is 0.1.28 in both manifests.

## What I could not check

- I didn't build fixtures for F2, F3 or F5, since the brief limits running to the three named tests; those findings come from reading the code.
- I didn't run `build_plugins.py --check` or the full suite, because the brief excludes broad runs.
- The rehearsal repository isn't present, so its tree identities can't be checked against Git.

VERDICT: CHANGES_REQUESTED
