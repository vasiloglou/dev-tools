---
milestone: delegated-token-accounting
station: close
skill: process-milestone
scope: close
date: 2026-12-17
gates:
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_reporting.py::test_delegated_legacy_readers -q"
    exit: 0
    output: "2 passed in 7.52s"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=62d1476aff51b0e6ec59712b58c6d747a31f19d6d4865da6a53a80ba2b714672"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py -q"
    exit: 0
    output: "387 passed in 274.17s (0:04:34)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_governed_completion.py tests/test_review_tool.py -q"
    exit: 0
    output: "469 passed, 1 skipped in 1093.23s (0:18:13)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
    exit: 2
    output: "1935 passed, 16 errors in 1828.89s (0:30:28)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_handoff.py -k 'test_t7_t8_an_unreadable or test_t10b_a_bullet or test_t14_a_rest or test_t14b_a_bullet or test_t15_a_path or test_t19_a_rest or test_released_reader_checks_new_inventory_display' -q"
    exit: 0
    output: "16 passed, 121 deselected in 7.51s"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Only on an explicit owner request for that run"
  reason: "The owner replaced the original local close cadence with focused checks during verification."
evidence:
  - path: .planning/milestones/delegated-token-accounting/001-plan.md
    sha256: 43839f3390a0825884b2389e62fe24a060db3cff3341edd13ab94e0556f5f1dc
  - path: .planning/milestones/delegated-token-accounting/002-phase-1.md
    sha256: cee32dd136787917aef83889f14242d9a730009f0530cd47ba953c5ac8277c52
  - path: .planning/milestones/delegated-token-accounting/003-phase-2.md
    sha256: 618a63c15ce0e17a6461e05910b42377110b91fbc5fdd03fd453ee394901ed26
  - path: .planning/milestones/delegated-token-accounting/notes/auto-intake.md
    sha256: e331a30b18033d8f45c56db8aefbb84592398e338d7e9ef45e3867fdf4d040c2
  - path: .planning/milestones/delegated-token-accounting/notes/close-question-sweep.md
    sha256: 598e3d5d0651f2f5ba2e8150d2bbfb6ba6e01d04df1bdcac11f6e55c4d7bd608
  - path: .planning/milestones/delegated-token-accounting/notes/close-ruling.md
    sha256: e5a67212a58b04a71cb6a59bd96fc1a9eb775d925fc4c46cd045068882430a37
  - path: .planning/milestones/delegated-token-accounting/notes/close-self-review.md
    sha256: 600985c5ea006781a654fa39c8760f1a9da8c443bb1be885276fe5179ebfddc6
  - path: .planning/milestones/delegated-token-accounting/notes/close-verification.json
    sha256: 6aee68badd9148f05437ed1af341713eb030c9bf4eb6a7d6d6a2de668dda9dc6
  - path: .planning/milestones/delegated-token-accounting/notes/delegated-token-accounting-plan.md
    sha256: 73a7325a9e62c57d826d5cb31c20f82c8a076afd7bbdd2a6be0926740e544d50
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2-self-review.md
    sha256: b97c7b990f54382ec89b115fa8ea18fbfae71c833e28ac28c992c6aa0816369f
  - path: .planning/milestones/delegated-token-accounting/notes/replay-evidence.md
    sha256: 45ddf55198980bfe65f83f5f5f40000c90ff6d7d7d814461b3f9503440175c58
---

# Delegated token accounting closed locally

Both phases are complete under the [delegated ruling](notes/close-ruling.md). The [plan gate](001-plan.md) governs the original plan. The owner subsequently selected self-review and restricted the slow suite. All seven focused close requirements exited 0 on beast-3 at 1bbb1bd1.

## Exit evidence

[Phase 1](002-phase-1.md) established 140 inclusive input, 30 cached and 17 output for the native example. [Phase 2](003-phase-2.md) extended the observed subtotal to 200 inclusive input, 42 cached and 28 output. The [replay](notes/replay-evidence.md) accounts for four measured attempts of seven. Missing, unsupported and interrupted attempts leave coverage partial. The separate completion check still requires driver evidence.

## Review and ruling

The owner authorized the driver to review the remaining work. [Phase review](notes/phase-2-self-review.md) and [close review](notes/close-self-review.md) found no unresolved blocking discrepancy within their scope. Both agy phase attempts failed. Neither self-review is independent. The [question sweep](notes/close-question-sweep.md) resolves all plan and record questions. The ruling is delegated approval (auto=true), 2026-12-17, on plan SHA-256 73a7325a9e62c57d826d5cb31c20f82c8a076afd7bbdd2a6be0926740e544d50 and ruling SHA-256 e5a67212a58b04a71cb6a59bd96fc1a9eb775d925fc4c46cd045068882430a37.

## Refuted premises

The disposable repository did not carry every historical tag. The interrupted run had 16 fixture errors from the absent plugins-v0.1.9 tag. Restoring the reference and running only those cases exited 0. No product change was needed.

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. The owner-selected self-review supplies no independent opinion. Live hook firing, unknown Claude output and inventory outside registered launches remain residuals. The owner changed the local cadence during the run. The full suite was interrupted and exited 2. One opt-in isolation case was skipped. The commit checker skipped unconfigured project rules and the absent phase branch checker.

The comparison base on beast-3 was 0d47df77. No claim of integration with the subsequently advanced main, hosted matrix result, PR, release, issue closure or publication.

## Open questions

None.

## Gate output (verbatim)

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_reporting.py::test_delegated_legacy_readers -q
    2 passed in 7.52s
    exited 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=62d1476aff51b0e6ec59712b58c6d747a31f19d6d4865da6a53a80ba2b714672
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    skip: phase branch checker not installed
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py -q
    387 passed in 274.17s (0:04:34)
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_governed_completion.py tests/test_review_tool.py -q
    469 passed, 1 skipped in 1093.23s (0:18:13)
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
    1935 passed, 16 errors in 1828.89s (0:30:28)
    exited 2

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_handoff.py -k 'test_t7_t8_an_unreadable or test_t10b_a_bullet or test_t14_a_rest or test_t14b_a_bullet or test_t15_a_path or test_t19_a_rest or test_released_reader_checks_new_inventory_display' -q
    16 passed, 121 deselected in 7.51s
    exited 0
