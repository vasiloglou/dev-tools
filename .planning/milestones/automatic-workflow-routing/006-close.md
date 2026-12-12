---
milestone: automatic-workflow-routing
station: close
skill: process-milestone
scope: close
date: 2026-12-11
gates:
  - command: uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
    exit: 1
    output: "1 failed, 2084 passed, 4 skipped in 2161.65s (0:36:01)"
  - command: uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_toolchain.py -q
    exit: 0
  - command: uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests -q -n 6 --dist worksteal -o cache_dir="$r/recheck-cache"
    exit: 1
    output: "4 failed, 2081 passed, 4 skipped in 451.65s (0:07:31)"
  - command: uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests -q -n 8 --dist worksteal --basetemp="$r/short" -o cache_dir="$r/final-cache" -rs
    exit: 0
    output: "2085 passed, 4 skipped in 393.05s (0:06:33)"
  - command: uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    exit: 0
  - command: uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    exit: 0
  - command: uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    exit: 0
artifacts:
  - path: .planning/milestones/automatic-workflow-routing/001-plan.md
    sha256: 08e1c6f3bd52c0525eadc607658796afcb8d7d5125ea82c05b436f9ed42d4b4a
  - path: .planning/milestones/automatic-workflow-routing/002-phase-1.md
    sha256: 2430f2108faf2ed4c8c583b5c8c8580670fc2f65bfd7de26dfc2d7a40ad4a124
  - path: .planning/milestones/automatic-workflow-routing/003-phase-2.md
    sha256: e6f4488c10208dbd10f6d8dc4e75e49ebaae6219a53dfa20e51de57ee4efd077
  - path: .planning/milestones/automatic-workflow-routing/004-phase-3.md
    sha256: 807aa35f7d135b50f589d8530560f902c92ba3fbad4540bdd9cad52ecd8069a5
  - path: .planning/milestones/automatic-workflow-routing/005-phase-4.md
    sha256: 84714921cf9af94eb2ab79bb342c971bb53fb88906e49765f743f59a81079bfe
  - path: .planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md
    sha256: 36d7c733ca8fad2d998969e8e3e9472c14a9ed4f565442f5893165971d2579ea
  - path: .planning/milestones/automatic-workflow-routing/evidence/phase-4/final-codex/codex-results.json
    sha256: c160c320f6b40267ef4bff72885e6ddb805f7c8bd5082b41a73bf60f81034c11
  - path: .planning/milestones/automatic-workflow-routing/evidence/phase-4/final-codex/observations.json
    sha256: 3ac76d9dbc4b36719ff8bbbb1b7eccc34077ff7b8423a9316b53013f4ad32c11
  - path: .planning/milestones/automatic-workflow-routing/notes/reviews/close-r1/run.json
    sha256: b8ec2a686522d7d159720b055f9e41b31421f9b29198f4eab22fde7e7490b7f7
  - path: .planning/milestones/automatic-workflow-routing/notes/reviews/close-r1/review.md
    sha256: ef32b8201fb83a9251d5fb6d2814f36aa9a93d00fa7744db2d1150d6fafebac7
  - path: .planning/milestones/automatic-workflow-routing/notes/reviews/close-r1/FINDINGS.md
    sha256: 7569d46d1a0a96d6c3f3af8189c58cc4636cb051afabf92f49b3a39eee46a1d7
  - path: .planning/milestones/automatic-workflow-routing/notes/close-sweep.md
    sha256: c263316f15675ba46ffbef347ad5624005920f1826a24d85f83c22a88d617ac4
---

# Automatic workflow routing close

## Delegated close ruling

Under the owner's auto=true authorization, close the milestone at the approved scope. All 40 native Codex Gate D slots verified on a08531c4's 0.1.94 artifacts. The original full harness grade exited 1 with 40 deferred Claude slots. The scoped Codex grade exited 0. The independent close review returned APPROVE. The local close suite exited 0.

## Phase and review evidence

[001](001-plan.md) records the plan. [002](002-phase-1.md) covers setup and the 32-trace routing corpus. [003](003-phase-2.md) covers native submit hooks. [004](004-phase-3.md) covers write enforcement, the owner-authorized Neon substitute and commit-range controls. [005](005-phase-4.md) covers the installed rehearsal including plugin, sync and mixed upgrades. The four rule examples for handoff, search, trials and branches each exited 0. The phase attribution check against 43b1e978 exited 0. The local range check covers HEAD through a08531c4.

The [independent Neon review](notes/reviews/close-r1/review.md) considered the approved scope, evidence and grader, including all 40 Codex observations. The reviewer identified two non-blocking issues. The phase ledger now cites the actual revision. The [findings ledger](notes/reviews/close-r1/FINDINGS.md) assigns the unfinished-heading parser issue to workflow-routing maintenance.

## Refuted premises and question sweep

The initial local suite exited 1. The shipped-entry inventory sent --help to the routing hook, which accepts a harness argument and a JSON event on stdin. The close changes only the inventory test and records. It exercises both harnesses in the source and generated copies outside an opted-in worktree and requires silent success. The eight toolchain tests exited 0.

A six-worker rerun exited 1 in four pre-trial upgrade fixtures during git clone --local. Inspection of one incomplete clone found missing objects and a temporary pack. The same tests succeeded serially. The full eight-worker rerun in a fresh short temporary directory exited 0 without further source changes. The exact cause of the transient clone failures remains uncertain. In the commands above, r is a fresh temporary directory. Three filename cases were skipped because the host refuses non-UTF-8 names. The live synthetic review panel requires explicit selection and was skipped. No reviewed product or measured artifact changed.

Shell command completion alone cannot identify the source of a particular output. The repaired reader checks source bytes and event order. The [question sweep](notes/close-sweep.md) dispositions the earlier questions, including the optional manual entry point.

## Residuals and boundaries

The maintainer owns native Claude guard and installed-artifact follow-up, including the routine-fix and ambiguous-write cells. The close makes no release or merge decision. The repository's multi-platform CI runs when the numbered close record reaches main.
