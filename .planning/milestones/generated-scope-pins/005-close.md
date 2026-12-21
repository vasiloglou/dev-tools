---
milestone: generated-scope-pins
station: "close"
skill: "process-milestone (dvtm 0.2.104), auto=true"
scope: close
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin"
    exit: 0
    output: "15 passed, 297 deselected in 56.71s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_refresh"
    exit: 0
    output: "12 passed, 300 deselected in 25.75s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval"
    exit: 0
    output: "24 passed, 288 deselected in 68.48s (0:01:08)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"workflow_index_verification or workflow_directory_alias_guard or scope_check\""
    exit: 0
    output: "42 passed, 1177 deselected in 27.28s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=6bdef9ef0ea72f055602c9173fdfcbe969dc63a96fa92b9031aebe928160cec3"
  - command: "gh workflow run gates.yml --ref milestone/247-phase-3 -f pr_number=251 (run 50872916036, head 9fef2998)"
    exit: 1
    output: "Plugin checks success; Commit checks failure on c64395ef only (ambiguous_scope: main's 73c2577d missing from the repository variable; added after the run)"
slow_gate:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job"
  exit: 0
  output: "1 passed, 311 deselected in 17.45s"
evidence:
  - path: .planning/milestones/generated-scope-pins/notes/generated-scope-pins-plan.md
    sha256: d196b5a8d7da0b0233194727bf88c75b6f3aa6ac9b51f5144b536b2d39b3d1c7
  - path: .planning/milestones/generated-scope-pins/001-plan.md
    sha256: 75d4f53238e6fed6ef5af62ee5be122e718d196157486f892731719cdc1901fc
  - path: .planning/milestones/generated-scope-pins/002-phase-1.md
    sha256: 142d729edf14afc0cffc53d7724e18127f6210b92b67809ca5c65d48817e14e8
  - path: .planning/milestones/generated-scope-pins/003-phase-2.md
    sha256: 444578591cefc5aec47149d9b52750f42e481aa016dbcdf33f10398af396ae40
  - path: .planning/milestones/generated-scope-pins/004-phase-3.md
    sha256: 75183c2f7784337da5822b0a75a9198dc02a951cdd4472c40ab842bc0488d517
  - path: .planning/milestones/generated-scope-pins/evidence/close/verification.md
    sha256: 23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0
  - path: .planning/milestones/generated-scope-pins/notes/reviews/close-r1/review.md
    sha256: 2550ccb3abbbcfcbebebc2335e652e8be8af12ce5a916b010a294a66e20a76c2
  - path: .planning/milestones/generated-scope-pins/notes/reviews/close-r1/FINDINGS.md
    sha256: 8d3018703c205e4f931d315ee9cd38347055eaed8ad2877db49edf675bdbe5bc
  - path: .planning/milestones/generated-scope-pins/notes/close-delegation.md
    sha256: f45f1df2c2d8d9efb6afc186e4127f845d8bf8feede94720b8c4cd5a7a281db5
  - path: .planning/milestones/generated-scope-pins/notes/close-ruling.md
    sha256: 9ac95137c6c8feb29955bf295f75565d3b8bef39724f6b4b8e398395fea02571
---

# Close: generated-scope-pins

## Result

#247 is resolved in code and in dev-tools' own tree.
- A scope exclusion can be pinned by its file list (phase 1, PR 250, released as plugins-v0.2.104).
- `scope-refresh` rewrites stale pins (phase 2, PR 250).
- dev-tools' generated plugin rows use the paths pin (phase 3, PR 251). A version bump or a skill edit no longer needs a scope approval; a skill edit still regenerates the index proof.

Phase records: [002-phase-1.md](002-phase-1.md), [003-phase-2.md](003-phase-2.md), [004-phase-3.md](004-phase-3.md). Plan gate: [001-plan.md](001-plan.md).

## Exit gates

The plan's `dvt-close` requirements, all exit 0 on beast-3, with the slow fresh-clone check. Hosted: Phase checks passed. The first manual dispatch failed commit checks on one commit, for the reason above. Its fix is a configuration change, so a re-dispatch on the final head must pass before the merge. This is the ruling's one condition.

## Review

close-r1, agy (gemini-4-neon-high). One reviewer is one reviewer. CHANGES_REQUESTED, three hardening findings in the close evidence, all reproduced and fixed at 756b27c4. The packet was truncated after `004-phase-3.md`, so the driver checked obligations O1–O7 against the records ([the obligations table](evidence/close/verification.md)).

## Question sweep

Ten questions, in [the close evidence](evidence/close/verification.md#question-sweep).
- Answered: 1, 2, 3, 5, 8. Number 10 is answered pending the hosted re-dispatch.
- Residual (owner): 4 (#246's digest, outside this milestone) and 9 (pruning old digests).
- Deferred to a later milestone (owner): 6 (derive the parity pins) and 7 (a shared staged-replace writer).

## Plan repair

Two amendments, each with its prior wording retained (plan SHA-256 `d196b5a8d7da0b0233194727bf88c75b6f3aa6ac9b51f5144b536b2d39b3d1c7`):
- the phase 3 criterion (from 004);
- §9's consumers (from 002).

## Boundary

- **Usage capture:** driver usage was not captured in any phase (owner waivers for phases 1–3).
- **R-1 residual, inherited:** a manual dispatch on `main` after the merge has not run yet. Owner: owner.
- **Repository variable:** the owner's 73c2577d was added to it during this close, under "run the 5 steps".

## Refuted premises

None new at close beyond those the phase records list. Both are repaired in the plan.

## Open questions

- None outside the sweep.

## Close ruling

Delegated approval (auto=true): [notes/close-ruling.md](notes/close-ruling.md).
