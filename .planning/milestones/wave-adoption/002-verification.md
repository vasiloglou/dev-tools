---
milestone: wave-adoption
station: "phase-1"
skill: dvtm:process-phase
scope: verification
date: 2026-12-10
gates:
  - command: "pytest tests/test_tools.py -q -k wave_adopt_recovers"
    exit: 0
  - command: "pytest tests/test_tools.py -q -k 'wave_adopt_recovers or approved_phase_can_register or gap_wave_then_legacy_wave or solo_wave'"
    exit: 0
  - command: "pytest tests/test_ontology_admission.py tests/test_plugins.py tests/test_ontology_snapshot.py -q"
    exit: 0
  - command: "pytest tests/test_toolchain.py tests/test_own_index.py tests/test_phase_branches.py -q"
    exit: 0
  - command: "phase and cumulative reachability checks against origin/main"
    exit: 0
evidence:
  - path: .planning/milestones/wave-adoption/notes/phase-1-spec.md
    sha256: 621fd7fec8666f9f9511c931f43e23adc51b476f35cce50a215a30f2fa849968
  - path: .planning/milestones/wave-adoption/notes/reviews/phase-1-r1/review.md
    sha256: 974d3f4cbb65718ce14b872de8bc2646475758fb9c2e62a06215f089a4c48556
  - path: .planning/milestones/wave-adoption/notes/reviews/phase-1-r2/review.md
    sha256: e126a3161a9c84f04a7446c29be30201381c5511060d4468c7ef6a8ca99917e7
  - path: .planning/milestones/wave-adoption/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: d6e7529156eaba0493e63c002096bb9b559fd42c08ddf3f51c20b3a542391972
  - path: tests/test_tools.py
    sha256: 5507301ca8857ed56b96078b7e4605c421d5823c72124273bdf458ded9f2f358
---

# Verification

The repaired 13.5 fixture exited 0. It began with fourteen approved plans in
seven waves, one admission and zero acceptances, and reached implemented,
verified and complete after the committed DEC and adoption receipt.

## Gate output

    1 passed, 323 deselected in 19.38s
    4 passed, 320 deselected in 50.01s
    34 passed in 47.82s
    36 passed in 35.05s
    enforced cumulative: 9 obligations, 0 missing

## Boundary

The fixture was not the consumer's live repository. No claim was made about
the quality of the consumer's implementation. This record captures the
observed product gates and does not claim native implementation-turn capture,
the full milestone-close matrix, or a milestone close.

## Open questions

- A later gap replan does not transition earlier adopted waves back into
  ordinary wave auditing. The owner deferred automatic auditing for that case.

## Refactoring review

No separate refactor was needed. The feature reused the plan-set, DEC and
immutable evidence checks, and the follow-up confined the new persistence
behavior to the adoption receipt.
