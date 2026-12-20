---
milestone: ci-scope-approval
station: "phase-1"
skill: "process-milestone-phase (dvtm 0.2.95), auto=true"
scope: phase-1
date: 2026-12-19
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval"
    exit: 1
    output: "5 failed, 13 passed, 261 deselected (red run at the spec commit, first fixture)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_approval"
    exit: 0
    output: "18 passed, 261 deselected in 59.36s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py tests/test_tools.py -k 'scope_approval or ambiguous_scope or regex_review_trusted_workflow'"
    exit: 0
    output: "34 passed, 1467 deselected in 80.56s (0:01:20)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py tests/test_plugins.py"
    exit: 1
    output: "13 failed, 357 passed, 7 skipped; the same 13 fail on origin/main on beast-3 (known red)"
  - command: "python3 plugins/dvtm/skills/components/scripts/components_index.py changed --base cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4 --strict"
    exit: 2
    output: "changed against cedf1800 (cedf180): 44 file(s) differ; 0 to fix, 0 warning(s), 0 to reread -- exit 2 from rules_check: require_search needs GND (not installed on beast-3)"
  - command: "python3 skills/commit-checks/scripts/check.py --root . --staged"
    exit: 2
    output: "regex review exited 0; component index exited 0; component search exited 2 (GND unavailable on beast-3)"
  - command: "coders_tool.py check --base cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4"
    exit: 1
    output: "check: 2 commit(s) checked after cedf1800, 2 refused (no Coded-By trailer)"
  - command: "coders_tool.py check --base cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4"
    exit: 0
    output: "check: 2 commit(s) checked after cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job"
  trigger: "separately selected CI"
  reason: "the fresh-clone CI job is the plan's slow proof; it ran green inside the focused selection above"
evidence:
  - path: .planning/milestones/ci-scope-approval/notes/phase-1-spec.md
    sha256: 1abfb06da296e4a48bf08d47eae1dd57329a66bbbd41ba42bb706380091a5923
  - path: .planning/milestones/ci-scope-approval/notes/phase-1-ruling.md
    sha256: 779bc88108c1891335d02cc325ab5d5c678032d2198a368f96d2ab1b5d904bba
  - path: .planning/milestones/ci-scope-approval/notes/auto-intake.md
    sha256: d13c3cc101e4482abb15dd199658b5811dce29698c54e6821701008644a18cbe
  - path: .planning/milestones/ci-scope-approval/notes/phase-1-owner-waivers.md
    sha256: b8021ee63e9af46ffc645c752922ef43e5937059ad16a2e38d9ee3896ba45f49
  - path: .planning/milestones/ci-scope-approval/notes/phase-1-findings.md
    sha256: 57b2ecd98437a9c474e2ef6e5b854c030350805f35b5c0dd47cb109b0a61d43b
  - path: .planning/milestones/ci-scope-approval/notes/reviews/phase-1-r1/review.md
    sha256: 2c9cd446db08b8876bebfb2fa37c23dcd27ba970565b3f4a8fd1caa790d78395
  - path: .planning/milestones/ci-scope-approval/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 365ed3dca0cfbe3bf1052c382406f5506dbc22e682b1b768217af9b8f43b1d43
---

# Phase 1: an owner-approved scope in CI and the staged hook

## What landed

- `check.py`: a range check adds `DEVTOOLS_COMPONENT_SCOPE_APPROVAL` to the
  isolated clone's approvals unless the clone holds the same bytes; a staged
  check never reads it. A staged judgment passes `--scope-from-index` when the
  reader offers it.
- `components_index.py`: `--scope-from-index` on `changed`, `facts` and
  `workflow-check` (IF-2) compares `scope.json` and its rulings with the index;
  `--staged` implies it; with `--range` it exits 2 (F3). An approval names one
  digest or a nonempty list of unique lowercase digests.
- `gates.yml` and both `components-check.yml` copies pass the variable; the
  reference and examples copies pin the delivered checker (F2).
- `build.md` "Scope exclusions and their approval", a sentence in each skill,
  the components page and the release steps in `CONTRIBUTING.md`.
- Plugins 0.2.96; scope, parity, catalog and runner pins refreshed; index
  entries reread; index proof verified again.

Commits: 7a908af0 (phase), 7cd375e6 (review repairs), 41d9e177 (review round).

## Gates

Listed above with their exits as run, on beast-3. The phase tests fail on the
base code (18 of 18) and pass at the branch. The F2 and F3 regression tests
fail on the pre-fix code. In a disposable copy with the old and new scope
digests approved, the branch's own staged check gives component index exit 0.

Not run to exit 0, and why:
- The strict component check and the staged search need GND, which beast-3
  does not have; installing it needs the owner's approval of the download.
  Locally, GND is present but the shared clone approval names another
  branch's digest, so the scope holds there instead.
- `tests/test_plugin_parity.py` was started on beast-3 and had not reported
  when this record was written.

## Review

One reviewer is one reviewer: agy (gemini-4-neon-high), phase-1-r1,
CHANGES_REQUESTED. F1 rejected (not reproduced on git 2.54); F2 blocking and
F3 hardening, fixed at 7cd375e6. The repaired bytes are unreviewed.

## Boundary

- Owner waivers (notes/phase-1-owner-waivers.md): usage capture is unmeasured
  for this phase (gap), and the missing-hook readiness exit 1 is excepted for
  phase 1 only.
- All three phase commits were made with the hook skipped, each on the owner's
  approval: the released hook judges `scope.json` against HEAD (IF-6).
- No `phase-1-approval.json` receipt was written at the spec ruling, so native
  `milestone status` reports MISSING_APPROVAL. One was not written afterwards,
  since it would misstate the order.
- The pre-merge hosted proof stays the residual the plan names: the manual
  commits job runs the merge base's `check.py`.
- The branch's scope digest is
  e296431891fe2cb02bfe5fadcd4eca0df726d323afc8ecde6cfa06d09a27133a; checks on
  this branch need the owner's approval to list it.

## Refactoring review

None needed, argued from what the phase touched: the approval is read in one
place (`authorized_exclusions`) and installed in one place (`snapshot`); the
view switch is one module-level flag now reset at every `main` exit. The
`--scope-from-index` help probe reuses the existing `--index-only` probe
instead of adding a second. The duplicated delivered template
(`examples/` beside `references/`) is the one structural smell, and its
drift is now caught by a test; merging the two is left to the open question
below.

## Open questions

- Q-1 (ruled 2026-12-19, owner: "Add Coded-By trailers"): the two counted
  commits had no Coded-By trailers. The unpublished history was rebuilt with
  identical trees: 7a908af0 and 7cd375e6 carry the trailer, 7cd375e6 also its
  Repairs trailers. The original commits (f92d7b5f, cd0b7b51, 7bd5e6e0 and the
  first record commit 28dda70b) stay reachable at
  refs/devtools/original/ci-scope-approval-phase-1; the review brief cites
  f92d7b5f, whose tree is 7a908af0's.
- Q-2: should `examples/components-check.yml` be generated from the reference
  template so their pins cannot drift (IF-5)? Target: milestone close.
- Q-3: a second review round over 7cd375e6's repaired bytes, or accept them
  unreviewed. Owner's call.

## Refuted premises

- The spec assumed a synced index fixture would reach the workflow scope; it
  does not (IF-1). The scope applies only to a routed, plugin-delivered index.
- The spec named `changed` and `facts` for the index view; proving a staged
  scope also needs it on `workflow-check` (IF-2).
