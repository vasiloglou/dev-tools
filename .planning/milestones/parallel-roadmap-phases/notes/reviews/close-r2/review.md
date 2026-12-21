All six SHA-256 digests match the brief, and HEAD is `b6298060`. I ran no project code, tests or SSH: everything below is from reading, plus `git` and `shasum`.

Paths under `probes/` are in `.planning/milestones/parallel-roadmap-phases/evidence/close/probes/`. `verification.json` is the close one in `evidence/close/`. `dispatch.py` is `skills/milestone/process-roadmap/scripts/dispatch.py`.

## Findings

None of these makes a statement in the packet false. Each is an observation the plan requires that is neither obtained nor among the four accepted limits.

F1. Dispatch, G3 "block 17.6 across restart": seen only on a 17.6 that had already completed.
- **Where:** `probes/test_close.py.txt:51-57`; `probes/events.json:121-128`.
- **What is wrong:** the probe replaces the 17.2 proof after all six phases finished, then resumes once in the same process. The trace shows `17.6 held stale completion`, not a start that was refused.
- **Committed test:** `tests/test_process_roadmap.py:3323-3364` selects only 17.2 and 17.3 and invalidates the 16.5 proof.
- **Consequence:** the phase 2 spec's decisive observation (§11, 17.6 staying blocked across restart if 17.2 changes) has no evidence for an unstarted 17.6.
- **Expected behaviour:** from `dispatch.py:743-746` and `:1894-1920` I expect a wait on 17.6 and exit 1. Read only, not run.
- **Verify:** in `test_close.py`, keep 17.6 from launching on the first run, replace the 17.2 proof, resume twice, and assert no 17.6 ticket and an unchanged integration tip.
- **Class suggested:** completeness.

F2. Dispatch, G2 "verify accepted … decisions, locks, catalog": no observation, and no owner.
- **Where:** `verification.json:36`; `probes/README.md:42`.
- **What is wrong:** the fixture's `verify_integration` compares the merge ID only (`tests/test_process_roadmap.py:2985`), and `dispatch.py:912-914` leaves the rest to the host. No numbered test touches DECISIONS.md, REQUIREMENTS.md or the catalog. The spec's P24–P28 "conflicting decisions" case is therefore untested.
- **How it is recorded:** honestly, as a host duty, but in an `answer` row and in prose below the README's table of four limits (`probes/README.md:9-14`). Governed replay has a follow-up there; this does not.
- **Consequence:** after close, nothing requires a real host to show it holds conflicting decisions or regenerates the catalog before live qualification.
- **Verify:** `sed -n 2664,4060p tests/test_process_roadmap.py | grep -i 'decision\|catalog\|REQUIREMENTS'` returns fixture markers only.
- **Class suggested:** completeness.

F3. Compatibility, "generated exports against origin/main, strict component coverage": measured against a tip that main has left.
- **Where:** `003-phase-2.md:56` and `:128` (parity base `34e4d29a`); `verification.json:61`.
- **What is wrong:** the local `origin/main` has been `fd0f2b66` since 14:43:29, before `3ed8d402` and `b6298060` were committed. The close's slow check ran without a parity base.
- **Overlap:** main and this branch both changed 15 files since `016de540`, including:
  - both `scope-rulings/generated-dvt*.json`, `scope.json` and `.devtools/components/verification.json`;
  - `reach-evidence.json` and `tests/fixtures/plugin-parity/cells.json`;
  - `PLUGIN_VERSION` (main 0.2.104, branch 0.2.105) and both `plugin.json`.
- **Also changed on main only:** `skills/components/scripts/components_index.py`, which the strict index check depends on.
- **Consequence:** "No product or test inputs changed" is true of the branch only. The parity and strict-index results do not cover current main, and the generated scope approvals will need renewing after the merge. The three close gates are unaffected.
- **Verify:** `git reflog show origin/main -3`; `comm -12 <(git diff --name-only 016de540 origin/main | sort) <(git diff --name-only 016de540 HEAD | sort)`.
- **Class suggested:** completeness, due before the pull request.

## Checked and found true

- **Gates:** the three commands equal the plan's `dvt-close` requirements, each recorded with exit 0. The counts are 98 + 336 and 4 + 430, both 434. The `runs.json` digest equals the one the sweep states.
- **Tree:** `git diff dc38eb2e HEAD` and `git diff c15f9dda HEAD` outside the milestone folder are both empty, so the measured results apply to the reviewed tree.
- **Sweep keys:** nine keys, equal to the three plan questions plus two from record 002 and four from record 003. There are four residuals, each with an owner and a target phrase.
- **C1, trace:** every revision, parent and event in sweep rows 1 and 2 matches `events.json` and `stop.json`. 17.3 starts from 17.2's merge with three siblings active, and 17.6 starts from the tip holding all five.
- **C1, wording:** the six identities are fixture bindings (`test_close.py.txt:43`) and the regressions are labels counted at integration (`:34`). The sweep says exactly that.
- **close-r1 F1 and F2:** the scripts, traces and both failing logs are retained. The two false sentences are gone, and the governed-merge row is now a residual with an owner. `first-stop.txt` differs from `test_stop.py.txt` only at line 14, the loader.
- **close-r1 F3 to F5:** the behaviour matches the code and the retained outputs.
  - Partial commit: `prefix.txt` shows exit 1 twice with no release (`dispatch.py:665-673`).
  - Squash: `squash.txt` shows exit 0 with `wait refresh` (`dispatch.py:1191`, `:1210`).
  - Stale status: exit 1 (`dispatch.py:2032-2033`; `test_stop.py.txt:36`).
- **Phase 2 dispositions:**
  - F1 is a residual, consistent with the squash probe.
  - F2 is an answer, consistent with `dispatch.py:883-892` and `tests/test_process_roadmap.py:3042-3050`.
  - F3 is a residual, consistent with the stale-status probe.
  - F4 is an answer, consistent with `test_stop.py.txt:38-42`.
- **Baseline merge control:** the README's cause agrees with `components_index.py:3519-3520` and `:320-323`. The variant differs from the original only in the file's path. The moved file still counts for attribution (`skills/coders/scripts/coders_tool.py:220-221`), so the variant is not empty. It is correctly labelled as no substitute.
- **Shipped guidance:** `references/dispatch.md` does not promise restart between commits ("Partial setup stays held").
- **C2:** holds, apart from F1 and F2.

## Impacts on the exit criteria

- **O1:** none.
- **Dispatch:**
  - A worker that stops after its tested commit keeps its slot, its reservation and its descendants held, and the guidance names no way out.
  - After a squash, a later run that overlaps an accepted path waits with `next=refresh-checkout`, which cannot clear it.
  - A stale bound status exits 1, which `SKILL.md` describes as unresolved effects.
  - No governed check has run on a numbered merge.
- **Ledger:** the "Impact: none" entries on close-r1 F3 to F5 hold only under the narrowed claim. That narrowing is quoted in `probes/README.md:5-7` and nowhere else, so the close ruling should restate it.
- **Compatibility:** F3.

## Could not check

- Any exit code or timing: nothing was run, and `runs.json` holds one-line summaries, not raw output.
- That `base.txt` ran on `016de540`: the log records no revision.
- Whether the `concurrent` and `credit` cases fail the same way: only `inherited` and `drop` were run.
- The byte comparison on beast-3, the state of main beyond the local ref, and whether the branch merges cleanly: no fetch and no merge.
- The owner's ruling itself: it is a quotation in the README, and no ruling record exists yet.

F1 to F3 can be discharged in the close ruling and the close record's boundary without changing the reviewed files.

VERDICT: APPROVE
