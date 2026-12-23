---
milestone: reliable-delivery
station: phase-1
skill: dvtm:process-milestone-phase
scope: phase-1
date: 2026-12-23
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_claude_delivery_diagnostic"
    exit: 1
    output: "2 failed in 8.50s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_claude_delivery_diagnostic"
    exit: 0
    output: "2 passed in 9.23s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 6 tests/test_usage_capture.py"
    exit: 0
    output: "332 passed, 2 subtests passed in 112.95s (0:01:52)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 6 tests/test_release_plugins.py"
    exit: 0
    output: "40 passed in 267.26s (0:04:27)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 4 tests/test_plugin_parity.py -k usage_capture"
    exit: 0
    output: "5 passed in 9.34s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q -n 6 tests/test_codex_hooks.py tests/test_usage_journey.py"
    exit: 0
    output: "138 passed in 7.90s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_ci_local.py"
    exit: 1
    output: "1 failed, 106 passed in 283.73s (0:04:43)"
  - command: "gnd validate .planning/milestones/reliable-delivery/notes/phase-1-model/model.orm.yaml --format json"
    exit: 0
    output: ""
  - command: "gnd conformance .planning/milestones/reliable-delivery/notes/phase-1-model/model.orm.yaml ../rd-conf-1 --format json"
    exit: 0
    output: "integrity, currency, structural and architecture ran with 0 findings"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "regex review exited 0, cumulative reachability exited 0, component index exited 0, component search exited 0"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-delivery/notes/reach-start.json"
    exit: 0
    output: ""
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --repo . --milestone reliable-delivery --phase phase-1 --harness claude --session REDACTED --completed REDACTED"
    exit: 0
    output: "59 observations"
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=db0f2cdabd9c81cbbb2d3109e71e99bae2d7382ba5838b0e958f7a8bbd4f7f2f"
evidence:
  - path: .planning/milestones/reliable-delivery/evidence/phase-1/conformance.json
    sha256: 97fbe0d57fba862e5dfd9c4030905e4333bea02e78dc148d22a9a01e108e183b
  - path: .planning/milestones/reliable-delivery/evidence/phase-1/reach.json
    sha256: 031cd150d83678bc0278c6eb827cdd87b4aec0b4bb5966ee369b20c37cf437b0
  - path: .planning/milestones/reliable-delivery/notes/phase-1-spec.md
    sha256: 9c44c7a7d2d73ccb5c3d36c377505a80278f6ef34840f36af3cbe1d047b0d564
  - path: .planning/milestones/reliable-delivery/notes/phase-1-gate.md
    sha256: 774e017229fb8192e8ff51857ca9aa3bc8a31d135cfa812688d61a4605d6acb1
  - path: .planning/milestones/reliable-delivery/notes/auto-intake.md
    sha256: 70800c2be59b2fb6fe6fb51a013e47705d76b93b9339a8d742e38e1d2fb62112
  - path: .planning/milestones/reliable-delivery/notes/scope-approvals.md
    sha256: fed03b5a37737afaa9c3ca486b4374b45b7058f1b9e5c48fd126e2f0f47d8e94
  - path: .planning/milestones/reliable-delivery/notes/phase-1-model/model.orm.yaml
    sha256: 3237352e4c61b647257c81165e0f8bb5427f4c87b7bf5b11c49ae6d5be90cf4e
  - path: .planning/milestones/reliable-delivery/notes/reach-start.json
    sha256: eab1114d70ba227dd7d9098bd5d6fbf83fad65718c60824c11ff60f9787f02e8
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-1-r1/run.json
    sha256: f9496d4447c35a91654a30f0f3a3bc29329db46463cd89f22b8f1e4d1dbe3fe5
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 090c4aa1aeb3ea33198c17be5398e5596919c7a835e3578e75b9b141585e6230
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-1-r2/brief.json
    sha256: 44b1e3aa152bbd61fbca74bc6065c8b01c5be6757d7d8945dd2a23ddb67c1e00
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-1-r2/diff.patch
    sha256: d06b610d679126fa5d80bac2fe22b1d079eaec0863f752da46bf70f3d35634e6
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-1-r2/review.md
    sha256: fa3b8061e45c47fdb6d868cdd4d65a4760c957e547d9368d5a23e175b0a88d06
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-1-r2/run.json
    sha256: 1253f457e65ca04baf775908a472ecfe01f9ed3f6d572fc41b20da7f7a2084db
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 567c4ed939f21ec00dc7d5dce3c3622dc06ee91ce3fb3fa9f49fd700071cf9a3
---
# Claim

A one-use probe tells three states apart in both plugins: the next submit named this checkout, it named
another one, or none arrived. It opens no run and leaves the journal's bytes unchanged. These are synthetic
events. No live client was qualified.

## Gate output (verbatim)

Commands, exits and summaries are in the front matter. The first run is the plan's test before any
implementation. The final runs used a2376d26 on beast-3. Parity, the model checks and the hook suites
used ccf32757, which has the same product files. P is the installed dvtm 0.3.0 root.

`tests/test_ci_local.py` exits 1 on `test_only_minimal_macos_checks_run_automatically`. The same test fails
on unchanged main 52127c17. A wave and branch selection from `tests/test_tools.py`, run after merging PR 303, has
65 failures on beast-3. The same 65 tests fail on 52127c17. Neither result comes from this phase.

## Obligations

| ID | Evidence |
|---|---|
| `delivery` | `test_claude_delivery_diagnostic` runs the pinned fixture from main with only B armed on each installed copy. It adds stale, trace-root, session and ordinary pair controls. |
| `privacy` | The same test compares journal bytes and searches the output. `test_probe_state_private` searches the private file, which holds digests only. |

## What shipped

- `usage_capture.py probe` and `probe --result`, the hook's probe check, and one added sentence in the Claude Code entry refusal.
- The coders skill, the usage guide, the component entry, one match and one mismatch in the parity case, at plugins 0.3.2. PR 303 took 0.3.1 during this phase, so main was merged first.

## Changes from the approved spec

- The probe file nests the probe and keeps the last 16 probe turn digests. The spec kept one. Review F1 showed that a rejected probe's stop still reached the journal.
- `transaction` gave its lock body to `private_lock`. Nine moved arms have dispositions in the reach evidence.

## Decision

[The delegated ruling](notes/phase-1-gate.md) approved the spec under `auto=true`. `capture_probe_matches`
is generated from its [model](notes/phase-1-model/model.orm.yaml). `test_probe_decision_controls` changes each
group at a fixed input and sees the hook's result change, then restores it. The scope digest was approved by
the owner and is listed in [scope approvals](notes/scope-approvals.md).

## Independent review

Gemini, gemini-4-neon-high, returned CHANGES_REQUESTED on c658e013
([review](notes/reviews/phase-1-r2/review.md)). F1 and F3 were reproduced and repaired in ccf32757. F2 did not
reproduce. One reviewer is one reviewer. Its packet was truncated, so it did not see the source script in full or
the tests. No reviewer has read the repairs. The close review will. The [first attempt](notes/reviews/phase-1-r1/run.json)
failed because the driver edited a reviewed file during the run. The owner approved one replacement.

## Refactoring review

`private_lock` replaces a second copy of the lock checks. `probe_state` is the one place that treats an unusable
file as empty. No other duplication was found in the changed code. The suggested matches in `handoff.notes`,
`components.index` and `commits.install` do unrelated work and were rejected.

## Measured cost

The first failing run came within two minutes of measured entry, against a 60 minute checkpoint. The spec estimated
90 to 170 source, 130 to 230 test, 80 to 220 fixture and 180 to 420 generated lines. The script gained 131 lines,
its tests 304. The tests exceed the estimate because the close command had to cover every control on both copies
and the review added 32 cases. One measured run completed with 59 observations. Output tokens are unknown for all
59 rows, and the trace reported one malformed source. An idle wait of about five hours is not work time.

Coder trials were skipped. This driver is not an eligible primary.

## Refuted premises

- The spec said only an event without a turn ID could leave an orphan stop. A rejected probe could too.
- The spec expected one review launch. An edit during the run cost a second.

## Open questions

- Does a current Claude Code or Codex client deliver the prompt text unchanged in the `prompt` field of a submit?
- Who repairs the 65 wave and branch tests and the one workflow test that fail on main on beast-3?
