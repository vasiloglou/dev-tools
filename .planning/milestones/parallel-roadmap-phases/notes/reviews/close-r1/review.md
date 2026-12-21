All five SHA-256 digests match the brief, and HEAD is `2d1f7f27`. I ran no project code, tests or SSH: everything below is from reading, plus `git` and one standard-library script comparing the sweep keys with the records.

## Findings

F1. Missing evidence for G2 and G3 (the `dispatch` requirement, claim C1): the two close probes are not in the tree.
- **Where:** `evidence/close/verification.json:33` says "The local close record retains the event trace and probe"; `:36` says "The supplemental evidence retains the scripts in the close record".
- **What is wrong:** no close record exists, commit `2d1f7f27` adds only `verification.json`, and `test_close.py` and `test_stop.py` from `../close248.uTPaFJsF/` are nowhere in the repository.
- **What depends only on them:**
  - six real publications in one run, with the event order and the listed revisions;
  - six identities in one run;
  - both review ranges for 17.3 and 17.6;
  - the counted five focused and one full regression;
  - the 0.2.103 reader on active and held rows;
  - stopping 17.2 and taking over;
  - the hold on 17.2, 17.3 and 17.6 after replacing the 17.2 proof.
- **What the committed tests cover instead:**
  - six phases only with `launch` and `settle` replaced and no integration ref (`tests/test_process_roadmap.py:3514-3530`);
  - real publication for at most three phases (`:3001-3023`);
  - staleness for 17.2 and 17.3 only (`:3323-3364`).
- **Consequence:** none of the sweep's revisions, event order or takeover output can be reproduced or checked from the files.
- **Verify:** `git show --stat 2d1f7f27`; `git grep -n close248`.
- **Repair:** commit both scripts and their raw output, as Phase 2 did with `blocking.txt` and `edge.txt`, and correct the two sentences.

F2. G2 "run governed merge checks": the unmodified control exits 1, and the failure has no owner.
- **Where:** `verification.json:39`.
- **What is wrong:** `test_r1_merge_parents[inherited]` exited 1 on this branch and on `016de540`. The only exit 0 came from an edited copy (file moved to `product/tests/feature.py`) that is not retained.
- **Cause not established:** the test's own comment (`tests/test_governed_completion.py:660-661`) says `product/` paths are deliberately outside the indexed package, so a scope refusal there contradicts its premise.
- **No governed check on the numbered path:** the fixture's `verify_integration` compares the merge ID only (`tests/test_process_roadmap.py:2985`), and `dispatch.py:912-914` leaves it to the host.
- **Consequence:** G2's positive governed-merge observation was not obtained on unmodified bytes. The row is an `answer` "for the maintainer", so nobody holds it after close.
- **Reproduce:** the command quoted in that sweep row.
- **Repair:** record it as a residual or a deferral with owner and target, retain the failing output and the edited control, and state the G2 observation as not obtained.

F3. G3 "between each phase commit" and plan §2 "Resume at the next authorized stage after settlement": no observation, and the code does not appear to support it for a stopped worker.
- **Where:** `skills/milestone/process-roadmap/scripts/dispatch.py:665-673` and `:608`.
- **What is wrong:** a stopped, settled attempt with a committed prefix fails `audit_phase(...) == t["tip"]` and is held. A relaunch needs the topic at the start tip, so that is refused too. Only a live worker reattaches (`:703-715`), and `test_selected_phase_recovery[live]` makes no commits.
- **Consequence:** I predict every resume exits 1 with `phase-1 held uncertain worker effects`. That is safe, but it is not "the same final accepted work", and the sweep does not list it as a limitation.
- **Reproduce:** in `numbered_integration`, have `launch` commit only "tested revision", have `completion` return a settled wait, then run and resume.
- **Status:** read only, not run. Completeness class.

F4. Phase 2 F1 disposition (claim C2): the stated remedy is incomplete.
- **Where:** `verification.json:48`.
- **What is wrong:** "Restore the verified bytes" works only while the pinned merge is an ancestor of the new tip, because `dispatch.py:1191` runs before the byte comparison at `:1210`.
- **Consequence:**
  - After a squash or rebase of the integration branch into the base, identical bytes still give `wait refresh <path>`, exit 0, on every later phase whose scope overlaps.
  - "Never clear the book by hand" then leaves no supported exit, and the report's `next=refresh-checkout` (`:1629-1630`) cannot clear a phase pin.
  - It is recorded as an `answer`, with no owner or target.
- **Impact on G1–G3:** none; those use a single run on a fresh integration ref.
- **Reproduce:** the phase-2-r1 F1 script with `git merge --squash integration` and a commit in place of the fast-forward and edit.
- **Status:** read only, hardening.

F5. Phase 2 F3 residual: the published contract still contradicts the accepted behaviour.
- **Where:** `verification.json:53-56`; `skills/milestone/process-roadmap/SKILL.md:41-42`; `references/dispatch.md:272-273`.
- **What is wrong:** the guidance says waits exit 0 and exit 1 means unresolved effects. `dispatch.py:2022-2025` and `:2032-2033` return `1, "held stale phase observation"` for bound status and resume.
- **Consequence:** a host following the guidance treats a stale read as unresolved effects. This fails safe.
- **Gap in the record:** the residual has an owner but no target.
- **Status:** hardening.

## Checked and found true

- **Gates:** the three close commands equal the plan's `dvt-close` requirements, and each is recorded with exit 0.
- **Counts:** 98 + 336, 4 + 430, 27 + 407 and 15 + 419 all give 434, and my static count of the `selected_phase` cases is 98.
- **Sweep keys:** the nine keys equal the three plan questions plus the six open-question lines of records 002 and 003.
- **Product tree:** unchanged since `787f2220`, so Phase 2's compatibility, parity, build and strict index results apply to the closed tree.
- **Trace:** the publication order matches the start and release order, 17.3 starts from 17.2's merge, and 17.6 starts from the tip holding all five.
- **Phase 2 F2 disposition:** consistent with `dispatch.py:883-892` and `dispatch.md:76-77`; it fails safe.
- **Phase 2 F4 disposition:** consistent with `roadmap.py:1569-1571`; it exits 2 before any effect.
- **Synthetic host limits:** the sweep states that candidate generation, decisions, catalog refresh and receipt replay are host responsibilities and that regressions are labels. The fixture agrees, so G2's decisions and catalog observations rest on the host contract alone.

## Could not check

- Any gate result, the baseline failure on `016de540`, or F3 and F4 above: nothing was run.
- The close probes and their traces: they are absent (F1).
- Whether the slow build check ran at close: the file only restates the cadence.
- Whether `origin/main` has moved past `34e4d29a`, or whether the branch merges cleanly: no fetch.

F1 and F2 need repair before a ruling; F3 to F5 are for the ledger to class.

VERDICT: CHANGES_REQUESTED
