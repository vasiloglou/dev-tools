---
milestone: prove-experiments
station: phase-1-override
skill: process-milestone-phase
scope: phase-1-override
date: 2026-12-14
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 1
    output: |
      1 failed, 70 passed in 96.98s (0:01:36)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 82%]
      ...............                                                          [100%]
      87 passed in 79.27s (0:01:19)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=7bf601cb35aeff6b6156772ce07a98cbaea203d1027f19bc0803f4c6ab58410d
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k claim_controls -q"
    exit: 0
    output: |
      2 passed, 143 deselected in 14.03s
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      0.2.23 is ready: after the merge, run `release_plugins.py tag` on main
  - command: "phase_tool.py milestone attest --name prove-experiments --phase phase-1 --harness codex --format json --expect <token> --usage-stdin"
    exit: 1
    output: |
      BAD_REVIEW: the reviewed patch differs from the tested diff
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-1-spec.md
    sha256: 0ae642001d80d6b3de43e38d34ec1b22d022752481840cf9d142446a9be91173
  - path: .planning/milestones/prove-experiments/notes/phase-1-ruling.md
    sha256: 7a7a8552fa13bc00248ac94570f82d6486e1739130f5ae56d1f6806026435a0d
  - path: .planning/milestones/prove-experiments/notes/phase-1-approval.json
    sha256: 0d94b6d82c33d148bb7884e023bbf635245f134acd39c18c22fffd89691695c3
  - path: .planning/milestones/prove-experiments/notes/phase-1-progress.json
    sha256: 2b48a4cb80f5eaf78b1b1e87f3c4e180f21fa6452203b2f9684feebd1789f7c9
  - path: .planning/milestones/prove-experiments/notes/phase-1-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-1-REACH-START.json
    sha256: 0ddf46751b6569d02320323014d30b1218379c100f10bb8c6c8d125527ba298e
  - path: .planning/milestones/prove-experiments/notes/reviews/gemini/README.md
    sha256: be63b1bb0313a726a118cbcc49bd9d11b859515fb17ae665a16109778ad6b351
  - path: .planning/milestones/prove-experiments/evidence/phase-1/verification.json
    sha256: 0900a87f58679b9681b8a5995cefec46492c09f197ac4e6dfd5de3360fd610f4
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 559358d7a05e422b23539068810c295ffe537973809bb4a261f683aec67eb4e3
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: c0a8af57cdf0322203efa8392fb67f4a7732ee36c5c2d163ee542f27bba80508
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/brief.json
    sha256: 0808e7541018d61b23833dc89f77c0d2aa3d970779c396db2bfb710423b0c728
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/diff.patch
    sha256: 89d5647ac7549db1e65abc895d0425d05a1961fa8d9c6c86a79bcf61f9ee4308
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/review.md
    sha256: 960a0d1126e77c7c6d6d58a12abb3146af292fff0519d563c3e80a2322459f62
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r1/run.json
    sha256: 4b0833579a402dabf3be8c01bd6f2a34ca2545f3b1fffee706eb608c466eddac
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 5f61ab4824af8a3346599615fff002e89677b78eafb106d9fac91a3b16137697
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 2f68813ad0fced2be123f8b37fc7defefbd0b68268c63d5b2f9696e207e8ad53
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/brief.json
    sha256: bc78849486c5e0abf4dd76a095071e68332a4fea911fc3a552f10b316994ef07
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/diff.patch
    sha256: a7a55ce56eaf2dbfff63b2e6adcf81f8defad2fddfb0fb5db882b64e1b3eba6c
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/review.md
    sha256: d836a9a8471d9e5b67e8a08a25fce7d3b0b99eedbdbefb2995dc2ec8446f1685
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-1-r2/run.json
    sha256: df38ef196e4d8353d95fa0ccbe520fa736a14d5cdff0972ae07fa9fbb1b41af3
---

# Claim

The owner accepts C1 for progression to phase 2 under the evidence lane. Native attestation exited 1. This record preserves that distinction and leaves the native completion path available.

## Gate output (verbatim)

Owner messages on 2026-12-14, following the reported reviewer and review-base requirements of released dvtm 0.2.14

    the gemini is enough
    I override it

Native refusal at 8a87fc72

    "code": "BAD_REVIEW",
    "message": "the reviewed patch differs from the tested diff",

Final focused and parity results at f649e09f

    ........................................................................ [ 82%]
    ...............                                                          [100%]
    87 passed in 79.27s (0:01:19)
    plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=7bf601cb35aeff6b6156772ce07a98cbaea203d1027f19bc0803f4c6ab58410d

    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

## Decision and evidence

The owner overrides the phase 1 review impediment for sequencing. Preserve both rounds and the independent record of what they reviewed. Do not repeat Claude review. This decision grants no publication, extra spend, controller use or waiver of later verification. The technical result remains unavailable for replay as a native prerequisite. Use this decision and its digest for manual dependency checks. Keep future owner gates, admission, capture, focused verification, independent review and close separate.

Gemini 4 Neon High requested changes at d668165f and 0a316d6c. One reviewer is one reviewer. The base was 78ec64ec instead of the original 85dd74ec. Both packets had truncated tails. Five regressions reproduced the first finding and seven reproduced the next two. Repairs 76b7b7de and f649e09f addressed all three. The second ledger contains the repair evidence. The verification JSON describes the earlier reviewed head only. The replacement attempt produced no opinion. The final repair received no further independent review.

FOCUS covers T1–T6, including compatibility, paid-trial behavior and the synced clients. PARITY covers T7 in both installations. BUILD and INDEX exited 0 without output. The initial missing-home case exited 2 instead of 1 and was corrected before the first review. Staged checks, changed index, export parity and reachability exited 0 on the final repair. Release status exited 1 to signal a local version ready for release. The owner retains publication. The full matrix remains at milestone close.

Private usage_capture.py check for Codex phase-1 exited 0 at implementation entry. The matching check --completed exited 0 with 138 observations and no trace issues. Three subsequent completed checks exited 0 with 5, 16 and 5 observations. Two earlier prompts had no open run and made no implementation changes. Private identifiers and raw observations stay outside Git.

The phase tool gained 200 lines and removed 3. The two test files gained 227 lines. The parity runner gained 55 and removed 2. Generated copies are counted separately from those source totals.

## Boundary

Structural agreement on binary controls cannot prove authorship, execution order, measurement sensitivity or generalization. The Markdown reader supports the tested conventions. No synthesis, fault detection, acceptance promotion or automatic lock change is claimed. No attestation was created. This override does not change the installed verifier or its results.

## Open questions

At close, how will the milestone report the absence of native replay for phase 1 and its dependent phases?

## Refuted premises

The amendment parent did not become the activation base. Native status retained 85dd74ec and the recorded patch comparison refused the other base. Review helper support for Gemini did not establish support in native attestation.

## Refactoring review

None needed. Reuse the existing phase trial facts and keep optional Markdown handling separate from the legacy reader. The handed-off file inventory and hand-off rule judge do not implement trial binding. The changes preserve the existing rules and phase status surfaces.
