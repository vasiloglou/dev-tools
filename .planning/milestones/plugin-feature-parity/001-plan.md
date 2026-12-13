---
milestone: plugin-feature-parity
station: plan
skill: process-milestone
scope: plan
date: 2026-12-12
gate:
  command: "ruling: owner approved .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md sha256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a"
  exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/comparison.md
    sha256: 8f52b016e2eb5ab6f975f48b13c5afb21a629343afcf3e41f15a269fb2ef9a7e
  - path: .planning/milestones/plugin-feature-parity/notes/file-inventory.csv
    sha256: 12705b51a211cd76b55bdcf7100b49dc799f70419f94a9ee6cd7b308c479c8de
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/plan-r1/BRIEF.md
    sha256: 85fa63fc9eb9de771aa79f22b90e82ff86fd90697ff796b542cbcd50ada3d009
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/plan-r1/brief.json
    sha256: 9adf9b4b0dadb947a6e71532f08af311590625534fe0cd7b16a82efda0cc56d8
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/plan-r1/run.json
    sha256: 98529e7b0cd15f96383bbd0c00572965fe5ea7c2d483ffc36b56d08e81f7716e
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/plan-r1/review.md
    sha256: 805f6d48592d65667715d06bc8b0c72ac94ad7e1d7aa00875cbb43d98684c3b3
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/plan-r1/plan-to-reviewed.patch
    sha256: bcc1195e298efa1dc1d7fb8a90f45e4189929e4aa617d3658e3d6d02f57a7fd2
---

# Claim

The owner approved the revised nine-phase plugin feature parity plan on December 12, 2026. This record establishes the plan gate for the exact bytes above and supersedes the draft status in those bytes.

## Gate output (verbatim)

    approvd

The owner replied in this conversation on December 12, 2026 after the request for a ruling on plan 186b1ba8. The approval is personal and applies to the plan only. Manual owner gates continue.

## Independent plan review

The released review helper ran Claude Code with claude-fable-5-2 at high effort once. The reviewer returned CHANGES_REQUESTED on 968a60881b4b65a2e3016c63b445b0362b7a6d17ea73a6c72e9ba7686bd5b201. The reverse diff reconstructs that artifact. The owner approved the revised plan without a second independent review. The review opinion applies only to the earlier bytes.

| Finding | Class | Response in the approved plan and remaining verification |
|---|---|---|
| F1 | Blocking | D7 separates canonical commands and restricts legacy aliases. Exercise phase 2 invocation controls. |
| F2 | Blocking | §3 puts workflow selection before distributing both sets of files. Test the old and combined layouts in phase 2. |
| F3 | Blocking | §5 assigns the PR, local and release checks to phases 1 and 9. Exercise every caller. |
| F4 | Hardening | §9 separates builder exit 1 from release refusal 2. Confirm D6 at the phase 1 gate. |
| F5 | Hardening | §5 requires an independent base comparison. Phase 1 must detect coordinated deletion. |
| F6 | Hardening | §9 gives phase 9 its own matrix and preserves the earlier rehearsal. |
| F7 | Hardening | D8 requires one selected provider. Phases 2 and 3 cover ambiguous installations. |
| F8 | Completeness | The milestone README and phase 1 draft exist. Phase 1 owns subsequent spec changes. |

The findings ledger remains open for commit-backed dispositions. The plan ruling accepts the design responses. It establishes no test outcome.

## Boundary -- what this result did NOT establish

The plan gate authorizes phase preparation. It grants no phase spec approval, paid calls, delegated approvals, client changes, publication or Git actions. The artifacts and this record are local and uncommitted. Their hashes are verifiable in this checkout until an authorized commit records them.

## Open questions

- Phase 1 owns D2, D4 and D6 at its spec gate, including the approval instrument and selection of any optional spec review.
- Check changes since 34a21502 at phase entry and at close, preserving the approved baseline.
