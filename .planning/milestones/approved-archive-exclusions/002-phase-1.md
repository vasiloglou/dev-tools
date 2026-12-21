---
milestone: approved-archive-exclusions
station: phase-1
skill: dvtm:process-milestone-phase
scope: phase-1
date: 2026-12-21
gates:
  - command: "python3 ../repro.py skills/components/scripts/components_index.py"
    exit: 0
    output: "True ['src/demo/__init__.py']"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k approved_planning_archive --tb=short"
    exit: 1
    output: "2 failed, 9 passed, 1219 deselected in 11.39s"
  - command: "../.venv/bin/python devtools/release_plugins.py bump"
    exit: 0
    output: "plugins: 0.2.104 -> 0.2.105; commit devtools/PLUGIN_VERSION and plugins/ with the change"
  - command: "bash devtools/ci_local.sh parity"
    exit: 1
    output: "plugin parity: dvtp/skills/components/references/build.md: unreviewed content"
  - command: "../.venv/bin/python ../released/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/approved-archive-exclusions/notes/reach-start.json"
    exit: 1
    output: "One removed arm initially lacked a disposition."
  - command: "../.venv/bin/python ../released/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/approved-archive-exclusions/notes/reach-start.json"
    exit: 0
    output: "One cumulative and one phase-local obligation, both resolved."
  - command: "../.venv/bin/python plugins/dvtm/skills/components/scripts/components_index.py workflow-check --workflow milestone --target approved-archive-exclusions --scope-from-index --verify-stdin < ../queries.json"
    exit: 0
    output: "Ready, verified"
  - command: "../.venv/bin/python ../released/skills/components/scripts/components_index.py changed --base b3d9e288 --strict"
    exit: 0
    output: "changed against b3d9e288 (b3d9e28): 26 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)"
  - command: "../.venv/bin/python ../released/skills/process-phase/scripts/review_tool.py status .planning/milestones/approved-archive-exclusions/notes/reviews"
    exit: 1
    output: "The amended plan, expanded tests and site differ from their reviewed versions."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k \"scope_pin or scope_refresh or scope_approval\""
    exit: 1
    output: "1 failed, 50 passed, 261 deselected in 383.92s (0:06:23)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q 'tests/test_commit_checks.py::test_scope_approval_range_refusals[number]' --tb=short -p no:cacheprovider"
    exit: 0
    output: "1 passed in 4.50s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k approved_planning_archive"
    exit: 0
    output: "24 passed, 1219 deselected in 80.86s (0:01:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"workflow_directory_alias or workflow_index_verification\""
    exit: 0
    output: "51 passed, 1192 deselected in 113.40s (0:01:53)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k \"scope_pin or scope_refresh or scope_approval\""
    exit: 0
    output: "51 passed, 261 deselected in 154.42s (0:02:34)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=7ba7907bd1fb2d6eed61ccfa353c52744d50177d790538803a3bec6752dbc681"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
evidence:
  - path: .planning/milestones/approved-archive-exclusions/notes/phase-1-spec.md
    sha256: 7e8e97e903e60265d47ca89d903a03b72a4273f7ddda28a8cb4616d25ab154e9
  - path: .planning/milestones/approved-archive-exclusions/notes/phase-1-gate.md
    sha256: 9f1d71efbc672517c09a84d3c0e7ff4233d60dbcf12100177828350ef71959f5
  - path: .planning/milestones/approved-archive-exclusions/notes/reach-start.json
    sha256: 9706fbc659ccb8ef36872ccb0bf1cd32b8567399ad6a7ab9e3700f082b1beeca
  - path: .planning/milestones/approved-archive-exclusions/evidence/phase-1/observations.md
    sha256: 77c8da297153178b2bfc5fba96e0ce73738a1ccd9c49b40f78d7c45f4d937dab
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 71dadc39996357e6012d063b96201f95dd893991fb4fbbb6d6d8a5974407bef6
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/phase-1-r1/brief.json
    sha256: 6e172587ccd02eb11556398c609deda63f5b18ed1004ba6f88d977909bebc9e7
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/phase-1-r1/diff.patch
    sha256: d9caa6e7392bf45e2c2bc3ceb2a3349aeafab4c3adb9aae1f775261eaec37b83
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/phase-1-r1/review.md
    sha256: 446cdf4f47969bca3f60e2bee6aceff081d67913a8c52389dea8751ddbc75b05
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/phase-1-r1/run.json
    sha256: b863c6bdaaa12289c5268efa405be70bf079bb9339f81f9fc20ab164a744d3c2
  - path: .planning/milestones/approved-archive-exclusions/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 91b4091df7781770d35ca3ee12dec3fbc9f19f5098d768210b8c8e08deb97b96
  - path: .devtools/components/verification.json
    sha256: 778b676548a17dfcad74945d60f78cf2443794f998ecd9b7aff8d1b2409a871c
  - path: .devtools/components/scope.json
    sha256: bc51ae8d089a2a79e13224cd9eee739fdab533d1f87a82cade5a25945d36b10a
  - path: .devtools/reach-evidence.json
    sha256: b12f09fd539d9763b5c15d813ad07c1ef7d2ae5dcfa125aa277e6ff1c3ef9e83
  - path: tests/test_tools.py
    sha256: 7e7facbbd00ffaad11cc460f237ea6e6b9d03969209d3c47bb98b2eb25bec1d9
  - path: skills/components/scripts/components_index.py
    sha256: 00546ae1ed8857df3f0694146d338b7b312dc070459443365979516c53866a47
---

# Claim

The two installed readers at `5e809ce569963c55400df211f08ef05154cc122e`
verify the same catalog with and without the tracked root planning link.
See [the observed outputs](evidence/phase-1/observations.md) for the original
issue, paired searches, refusals and retarget.

## Obligations

| ID | Result |
|---|---|
| O1 | In the exact issue reproduction both cases returned only src/demo/__init__.py. In both plugin fixtures the same two greeting modules produced one positive hit and no negative hit. The first paired comparison succeeded within the one-hour checkpoint. |
| O2 | Both plugins refused the ten structural cases, including a nested link, second alias, paths pin and three directions of source overlap. An approved archive remained subject to the original inventory, ruling and source checks. Explicit refresh needed a new approval. |
| O3 | An unstaged retarget exited 2. Staging it changed the binding and produced stale_proof with exit 3. A fresh verification changed the proof and exited 0. |
| O4 | Both plugins were rebuilt as 0.2.105. The generated guide digest, release checks, component entries, search proof and scope match the implementation tree. Both approvals cover the corrected scope. |

## Decision and independent review

Incremental GND adoption selected planning-archive-overlap in
components_index.authorized_exclusions. It is a structural comparison of
already validated paths. The diff adds no model or external decision.
Rechecked the decision through the installed consumer and its opposite
inputs. No comparison trial was selected.

Claude Code reviewed the [phase diff](notes/reviews/phase-1-r1/diff.patch)
at high effort. It returned APPROVE. One reviewer is one reviewer.
[F2 and F3](notes/reviews/phase-1-r1/FINDINGS.md) led to paired guard and
refresh cases and exact link diagnostics. F1 retains the planned literal
link boundary. F4 clarified the site and leaves the short guide clarification
with the owner. Review status exited 1 because the plan amendment, expanded
tests and site differ from the reviewed files. The later search proof was
also outside the phase brief. The reviewed reader is unchanged.

## Gate output (verbatim)

    error: unable to create temporary file: Invalid argument
    error: vendor/gen/a.py: failed to insert into database
    error: unable to index file 'vendor/gen/a.py'
    fatal: updating files failed

The initial close rerun of the 51 scope cases stopped in one fixture at
git add with exit 128, before that case exercised its approval assertion.
The individual case exited 0. The repeated scope selection used a new
TMPDIR on beast-3 at 2718df4a. That commit added evidence only. The
product, tests and fixtures were identical to 5e809ce5. The range replay
covered 34e4d29a..5e809ce5. The staged check covered the evidence tree
59bb86b6 and the remote hook checked the implementation tree 2df980b4.

## Component review

Adapted components.index and reused its overlap helper and scope-refresh
reader. Reread plugins.release and plugins.parity for the renewed parity pins.
The release and rule-check subsystem notices reflect member changes only.
The suggested match between check_behavior and handoff.notes concerns
shared vocabulary about ignored files. Neither routine can replace the
other. Reachability identified the previous unconditional refusal at
line 3355. Both comparisons replayed the build after recording its disposition.

## Refactoring review

None needed. Passing the validated roots to the one exclusion reader
preserves a common decision for refresh, verification and search. No new
path traversal or separate validation layer was introduced.

## Measured cost

The approved spec at cece7182 retained its original estimates. The planning
reader compared that commit to 5e809ce5. Source added 78 lines against
8–35, tests 136 against 88–190, fixtures 1 against 0 and generated plugins
40 against 30–600. The fixture line pins the installed guide. The source
category includes the component index and reachability evidence.

## Refuted premises

The parity runner checks the rendered guide. Its initial source digest
was incorrect. The first phase-layout guard selected the wrong workflow.
Both corrections and their observations are recorded above and in the
linked evidence. No change to the approved product boundary was needed.

## Boundary

The owner allowed procedural completion without measured driver usage.
No native completion receipt, full suite, GitHub change, release or merge.
The checked base is 34e4d29a. Later main work in #251 is outside this tree.

## Open questions

Why did source add 78 lines against 35, and how can we narrow the next addition?
How should a renamed planning folder affect the literal link exception?
Where should the root and ancestor restrictions be clarified in the guide?

