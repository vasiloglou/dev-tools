---
milestone: generated-scope-pins
station: "phase-3"
skill: "process-milestone-phase (dvtm 0.2.104), auto=true"
scope: phase-3
date: 2026-12-21
gates:
  - command: "install.py --phase-readiness --root . --target origin/main"
    exit: 1
    output: "hook state missing; phase-scoped owner exception (notes/phase-3-owner-waivers.md)"
  - command: "components_index.py --root . workflow-check --workflow milestone --target generated-scope-pins/phase-03"
    exit: 2
    output: "ambiguous_scope after the row change, before the owner approved 773ab97e (expected)"
  - command: "components_index.py --root . workflow-check --verify-stdin --scope-from-index --workflow milestone --target generated-scope-pins/phase-03"
    exit: 0
    output: "Ready, verified (with 773ab97e approved and the scope staged)"
  - command: "components_index.py --root . workflow-check --workflow milestone --target generated-scope-pins/phase-03 (C1, after a skill edit, before the proof regeneration)"
    exit: 3
    output: "stale_proof; see evidence/phase-3/scope-digest.md"
  - command: "components_index.py --root . workflow-check --workflow milestone --target generated-scope-pins/phase-03 (C1, after the proof regeneration, and after a bump alone)"
    exit: 0
    output: "Ready, verified; scope.json sha256 773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e at every point"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k \"scope_pin or scope_refresh or scope_approval\""
    exit: 0
    output: "51 passed, 261 deselected in 96.45s (0:01:36)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=6bdef9ef0ea72f055602c9173fdfcbe969dc63a96fa92b9031aebe928160cec3"
  - command: "components_index.py --root . --check --strict"
    exit: 0
    output: "search rules: no new findings"
  - command: "components_index.py --root . changed --base 34e4d29a --strict"
    exit: 0
    output: "changed against 34e4d29a (34e4d29): 12 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/generated-scope-pins/notes/phase-3-reach-start.json"
    exit: 0
    output: "ok true, evidence_ok true, status enforced, no obligations"
  - command: "coders_tool.py check --base 34e4d29a"
    exit: 0
    output: "check: 1 commit(s) checked after 34e4d29a, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job"
  trigger: "At milestone close on beast-3 with focused tests only"
  reason: "inside the scope_approval selection above; ran green"
evidence:
  - path: .planning/milestones/generated-scope-pins/notes/phase-3-spec.md
    sha256: a62f210f57f5114e65c815c4321b70e3ea12f62c68958ede4255048d52a2275d
  - path: .planning/milestones/generated-scope-pins/notes/phase-3-ruling.md
    sha256: e9e310319078bb2f849bcbc4580750be77f6cbf61b072a10f4bbf822fb4b9c72
  - path: .planning/milestones/generated-scope-pins/notes/phase-3-owner-waivers.md
    sha256: 6d7d48222e95ccd8da38ee731bdc45a238e941f0caf4eb50e5bf32531b001ef8
  - path: .planning/milestones/generated-scope-pins/evidence/phase-3/scope-digest.md
    sha256: f19997ef114f0ad5f4e392e79ec0f3fae94ac4e3a034e292518176acfbd3c89e
  - path: .planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/review.md
    sha256: 184d8dec15ee0c89ac7e73fa0074bbfa48fb0002e0defe213471681073b9e1b4
  - path: .planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 9b126a23745dc0bda44e950de9e5ca4875ac263363130109d5ad7e33557d64f0
---

# Phase 3: dev-tools' plugin rows on the paths pin

## What landed

- `plugins/dvtm` and `plugins/dvtp` in `.devtools/components/scope.json` and their rulings now carry `"pin": "paths"`, with 58 members each. The pins were computed independently and accepted by the installed 0.2.104 reader, and `scope-refresh` reports nothing to refresh. The other 19 exclusions stay content-pinned (O6, Q2 (a)).
- The new scope.json digest is 773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e. The owner approved it in the clone, typed into the owner's Terminal tab at the owner's direction after two "Added; continue" answers had not reached the config.
- `CONTRIBUTING.md` "A release changes the component scope only when its file list changes" and `docs/components.html#scope-approval` describe the paths pin, `scope-refresh`, the order of approval and commit, and the proof regeneration a skill edit still needs (O3).
- The index proof was regenerated (ba167d51).

## Criterion C1

`evidence/phase-3/scope-digest.md`. The scope.json digest stayed at 773ab97e…8b7e at the head, after a skill-script edit with its rebuild, and after `release_plugins.py bump`, with the approval unchanged.
- A bump alone: `workflow-check` exited 0.
- A skill edit: it exited 3 (`stale_proof`) until the index proof was regenerated under the same approval, then exited 0.

## Review

One reviewer is one reviewer. agy (gemini-4-neon-high), phase-3-r1, returned CHANGES_REQUESTED with three findings. All were reproduced, all are hardening, and all were fixed at 7bfbb824:
- F1: a digest suffix mistranscribed in the evidence.
- F2: CONTRIBUTING omitted the proof regeneration.
- F3: CONTRIBUTING ordered commit before approval and named only `ci_local.sh` as content-pinned.

The repaired bytes carry no review opinion. Per the one-round rule, none was sought.

## Boundary

- **Usage capture:** an unmeasured driver run, waived by the owner for phase 3. The capture gap stands.
- **Commit hook:** `--phase-readiness` exited 1 (hook state missing), under the owner's phase-scoped exception. The global hook ran the regex review, index and search on every commit (all exited 0).
- **R-1, inherited from ci-scope-approval:** the first hosted run of the manual checks after merge has still not happened. PR 250's manual checks were never dispatched.
- **Repository variable:** whether `DEVTOOLS_COMPONENT_SCOPE_APPROVAL` lists 773ab97e is the owner's to confirm before the manual checks.
- **Older readers:** dvtm older than 0.2.104 refuse the new rows. Both installations here are at 0.2.104.

## Refactoring review

None needed. The phase changed two data rows, two rulings and two documents, and no code. Nothing it touched showed duplicated or tangled structure.

## Open questions

| Question | Owner | Target |
|---|---|---|
| Should old digests be pruned from the clone approval and the repository variable after merge (19 now)? | owner | after this PR merges |

## Refuted premises

- **Plan §4, phase 3 criterion: "every exit is 0" at the skill-edit point.** A skill edit makes the index proof stale (exit 3) whatever the pins, so a proof regeneration comes first. The intent, "no new approval", holds. Repair the criterion wording at close.
- **Spec §6 D-B and D2: the `#scope-approval` paragraph appears twice.** It appeared once. The earlier read printed line 169 through both `grep -n` and `sed`. D2 was moot, and the edit extended the one paragraph.
