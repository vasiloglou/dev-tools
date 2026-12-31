---
milestone: objective-coverage
station: "phase-4"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-4
date: 2026-12-30
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_repairs.py::test_completed_version_one_replay"
    exit: 0
    output: "10 passed in 72.52s (0:01:12)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_case_runner"
    exit: 0
    output: "1 passed in 2.30s"
slow_cadence:
  command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
  trigger: "After regeneration and at close on beast-3"
  reason: "Verify generated plugin contents against shared source"
evidence:
  - path: .planning/milestones/objective-coverage/evidence/phase-4/attestation.json
    sha256: 2ecedb013608db0205a4ac6e09ff2d824546f8727370db25cc07a64e5e0a55c2
  - path: .planning/milestones/objective-coverage/evidence/phase-4/verification.json
    sha256: 93f5d9af83d670040df8a9271ee928815f331cd6d8e0d7ba1ce0f8a5ebf58415
  - path: .planning/milestones/objective-coverage/notes/phase-4-REACH-START.json
    sha256: d155adf4f086f75c493be781d1be5ae1f4d7535f72ea6d9fc3ec8d4b1d831325
  - path: .planning/milestones/objective-coverage/notes/phase-4-approval.json
    sha256: 2ec5217ab457a8da0e13cb569c5106d966f10b47b31095bbeb5a864ebd3fc25d
  - path: .planning/milestones/objective-coverage/notes/phase-4-progress.json
    sha256: 867bec5a3304d832f061d77a85ca58b85d413453a84c980fddc6b0ad020e748c
  - path: .planning/milestones/objective-coverage/notes/phase-4-readiness.json
    sha256: f57bc7b976845ca101df7ec302dcd8fb5bfb107117bade028f72705920713351
  - path: .planning/milestones/objective-coverage/notes/phase-4-ruling.md
    sha256: bc3639b62d3507a36ac80357efa91a5b61c90fb3d43f8d9424c189f4040dd0f9
  - path: .planning/milestones/objective-coverage/notes/phase-4-spec.md
    sha256: b116c10205420a655665b9f72fc4effc297de3ecd664ec9db7f18608ff2d7b47
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 02ab848573f16c3a32a2340a7f24b54b6b692da1ce3f491eadeba2d4a4e47282
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 62e2809562478fcce3d5bbe0d64684fd132e055454fe050f7909bcd70483cd4f
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r1/brief.json
    sha256: 800d9ee648fb6d08d5259a735280ec58451bc878e539707c7045580120fcbb72
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r1/diff.patch
    sha256: 6cfdd9a9b5296adf4a5bcdd66013d159f285be02089b1baa34eca484cb559aa4
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r1/review.md
    sha256: 9987473b5c3994299e28a936d365fd5c4a67354d9acb8c5daba4bf14b404595f
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r1/run.json
    sha256: b966a2b5e050c4335ffd26505b964e4304295bdae6c93e39240f0ae8ab4518c5
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r2/BRIEF.md
    sha256: ce2e2f7d58e55c7d96eaf7fd2946b1f9491261e7fc0350e58f9126ce00703839
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r2/FINDINGS.md
    sha256: 541525136d0addc5bc49417c72aab83104ede71776d83251a39c66359e560061
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r2/brief.json
    sha256: a46f084f8554d4c739e49e5a3afd740b746956312bef9a6c4e7941a4dd29ce6d
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r2/diff.patch
    sha256: d1be5b83da4dd969430ed9629c153d61324e0bb54b6770aabf66c5211824ea70
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r2/review.md
    sha256: 6090af146525ae122e4fc20dc8a7b8140c5ae5ca3b6572074dcc05d42b8b5b39
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r2/run.json
    sha256: cf928597f486aff7b8a6a5c34d092cece135776d9aaa8e6217ba054af8a3a820
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r3/BRIEF.md
    sha256: f6d37fde81c8f6788dec641321e1346d7a90aa2bfe23c237f6410696deb8b46e
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r3/FINDINGS.md
    sha256: 51f9050cbdcb54b65f968985c26f03c43b19aa16919519e2b0c55f288241f136
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r3/brief.json
    sha256: 1021c4b405944e547f078ffd3a24349df259df03ff9c29f2b109b20cf3113550
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r3/diff.patch
    sha256: b83b9bd0e787fdeeced73585a523376f0b499089bfc4cc6cb75b81dbb87aa617
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r3/review.md
    sha256: e64a01c0108c4877034ae64f5929d17624004f44e96021a636aadb443eb03e91
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-4-r3/run.json
    sha256: b26eccdedfc392e19444de537675725d219a27f8cab4545f107f0925dc0b6afb
---

# Claim

The new release reports phases completed under releases 0.3.21 to 0.3.26 as complete again. The three close tests run their independent cases at the same time.

## What shipped

A phase completed under those releases has a version 1 proof and no objective report. The new tool read the missing report as missing evidence and called the phase pending. It now accepts the missing report when it replays a completed phase and every assigned proof is version 1. New starts and attestations, version 2 proofs and an invalid report are refused as before. Milestone completion and close and the roadmap evidence check now list these outcomes as unjudged_outcomes. The attestation bytes do not change.

The three close tests now start each case in its own process with its own folder. At most eight run at once. A failed case fails the test and names itself. The case lists are the same as before.

## Verification history

The replay test began with eight cases. Against the code without the fix the two completed cases failed and the other six exited clean. With the fix all eight exited clean at 9e2077ed.

Review round 1 then asked for a real released history and for a visible mark. The test now has ten cases. The real 0.3.26 release starts, attests and completes a phase in the milestone and roadmap workflows of both plugins, and the candidate replays it. The check for unjudged_outcomes failed at 9e2077ed with a missing key and exits 0 at the recorded revision.

The rest of test_objective_repairs.py exited 0 at 9e2077ed on beast-3 with 212 cases in 160.18s. A smoke run of 26 short project cases through the new runner exited 0 in 22s. Four larger cases, one with a full close, exited 0 in 72s after round 1 and in 76s after round 2.

After round 2 the roadmap case failed without its change, with a missing key. The completed case failed when the line that passes the list to close was removed. Both exit 0 at the recorded revision.

The candidate tool now reports phase 3 of this milestone as complete and lists all six outcomes as unjudged. Before the fix it reported missing evidence for them.

The three long close tests did not run in this phase. The owner asked for no more long runs, so they run once at close.

The build check exited 0. The strict component check against the phase base exited 0. The reachability gate exited 0 with 60 cumulative obligations and none missing.

The first close review stored a patch of 115 MB that the close check does not use and GitHub cannot store. The unpublished commits that held it were rebuilt without it, and the phase start was captured again on the new history. The first measured turn ran under the earlier start with the same specification. The earlier commits are kept under refs/dvt-backup/before-trim. The review keeps its answer and findings as close-attempt-1.

The three measured driver turns completed with observed usage.

## Cost

The planning comparison from 3590931c to 5ed49dec measured 320 source lines against 5 to 60, 269 tests against 60 to 260, 0 fixtures against 0 to 20 and 106 generated lines against 10 to 200. Handwritten source is 27 lines. The other 293 are component index and reachability files.

## Review

Three rounds ran. The budget was two and the owner approved the third on 2026-12-30. One reviewer is one reviewer.

Round 1 found that a phase still open at the upgrade can finish on its original release and then replay without a report. That limit is accepted and stated in the boundary. It also asked for the real released writer and for a visible mark. Both were added.

Round 2 confirmed that the new tool refuses to start or attest a version 1 phase in both workflows. It found that the roadmap evidence check omitted the list and that no test showed it in close output. Both are repaired at 99dcb790.

An attestation at 8ed17418 was refused. The round 1 ledger marked two confirmed findings as rejected, which the tool reserves for findings that do not reproduce. They are now deferred.

Round 3 approved. It noted that the output of a dependent phase does not name the unjudged outcomes of its prerequisite. The prerequisite and the close name them, so this is deferred.

## First close review

The first close review, kept as notes/reviews/close-attempt-1, requested changes. Its ledger stays as written then. These are the dispositions now.

- F1, the sweep overstated the proof. The close answer will say that the outcomes were read by hand and that no tool judged them.
- F2, the new release refused this milestone's own completed phase. Fixed from 9e2077ed on with test_completed_version_one_replay.
- F3, the observed values were not in the branch. They are now in notes/phase-3-observations.json and match the digests in 006-phase-3.md.
- F4, the close reviewer is the same tool as the session that wrote the close evidence. It stays open for the maintainer below.
- F5, the order of the phase 3 runs was unclear. The 1462.44s run came first and is the attested one. The 924.94s run came second. The 973.14s run came third and gave the observed outcomes. All three used Python 3.11. The record, ledger and sweep named different versions for the witness file, so it ran again at 9e2077ed. Each version had 16 cases and exited 0. Python 3.11 took 2.21s, 3.12 took 3.12s, 3.13 took 2.96s and 3.14 took 2.93s.

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_repairs.py::test_completed_version_one_replay
10 passed in 72.52s (0:01:12)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_case_runner
1 passed in 2.30s
```

## Refactoring review

None needed. None needed. The replay rule sits in the one function both workflows already use to judge a report. The three close tests now share one case runner instead of three nested loops. The test helpers for a version 1 proof and for stage verification and for roadmap verification are shared by old and new cases.

## Boundary

The replay rule covers a phase that an earlier release started and attested. It cannot tell when that happened, so a phase still open at the upgrade can finish on its original release and then replay. A receipt written by hand can also reach it. This limit is accepted under the delegated ruling. It adds no evidence that an outcome was observed. The outcomes of this milestone were read from one real run by hand and are listed in 006-phase-3.md. No released tool judged them.

The time saved by the parallel runner is measured at close.

The scope variable on GitHub still needs the current digest before delivery. Nothing was pushed, published or posted.

## Refuted premises

The phase 3 specification said that committed version 1 history replays on its original protocol. The delivered tool did not do that for a phase without a report.

## Open questions

- A review brief for a milestone close accepts a base revision and then stores a full patch that the close check refuses. Refuse the base earlier.
- Close-attempt-1 F4. Codex wrote the product code. Claude Code supervised, wrote the close evidence and supplies the reviewer in a separate session. The maintainer decides whether that separation is enough before delivery.
- Phase-4-r1 F4. Report values from failed bare assertions in the parallel cases.
- State in the upgrade guide that a version 1 phase finished on its original release replays with unjudged outcomes.
- Phase-4-r2 F3. Mention unjudged_outcomes in the guides.
- Phase-4-r3 F1. Name the unjudged outcomes of a prerequisite in the output of a dependent phase.
