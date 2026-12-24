---
milestone: reliable-delivery
station: phase-4
skill: dvtm:process-milestone-phase
scope: phase-4
date: 2026-12-23
gates:
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=line -n 6 tests/test_review_tool.py -k panel_harness"
    exit: 1
    output: "11 failed in 1.07s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 2 tests/test_review_tool.py::test_panel_harness_routes"
    exit: 0
    output: "18 passed in 6.45s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 5 tests/test_review_tool.py"
    exit: 1
    output: "24 failed, 420 passed, 1 skipped in 571.16s (0:09:31)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 4 tests/test_plugins.py"
    exit: 1
    output: "9 failed, 270 passed in 239.15s (0:03:59)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 6 tests/test_release_plugins.py"
    exit: 0
    output: "40 passed in 357.97s (0:05:57)"
  - command: "gnd validate .planning/milestones/reliable-delivery/notes/phase-4-model/model.orm.yaml --format json"
    exit: 0
    output: ""
  - command: "gnd conformance .planning/milestones/reliable-delivery/notes/phase-4-model/model.orm.yaml ../rd-conf-4 --format json"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "regex review exited 0, cumulative reachability exited 0, component index exited 0, component search exited 0"
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-delivery/notes/reach-start-phase-4.json"
    exit: 0
    output: ""
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --repo . --milestone reliable-delivery --phase phase-4 --harness claude --session REDACTED --completed REDACTED"
    exit: 0
    output: "20 observations"
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=5636afbf34db249f2008f5583354c5c9dee2eead6231cd7426ff420e06679379"
evidence:
  - path: .planning/milestones/reliable-delivery/evidence/phase-4/conformance.json
    sha256: 7794594fe7039c08d08f737f57f10a67a2f2e73ff7ee230e8944ec6435202ccf
  - path: .planning/milestones/reliable-delivery/evidence/phase-4/reach.json
    sha256: 94db72acf6e9b8d28d026f38b40ff0150f531961bfae96b2aa3a6fe3f9f5003c
  - path: .planning/milestones/reliable-delivery/evidence/phase-2/main-failures.txt
    sha256: 5d6998f54bf5e8a0eecab1b792d958d24b139a23692c63a779cef995c70a13ac
  - path: .planning/milestones/reliable-delivery/evidence/phase-3/main-failures.txt
    sha256: 92e026f39654dafb3f03947d7ca7fd1e1e3a91923f661f68d192f7c803bb2780
  - path: .planning/milestones/reliable-delivery/notes/phase-4-spec.md
    sha256: 4274f0914a7f8163d6869cff2ea52bede2fe50d423db8397fa71bc003d687cd5
  - path: .planning/milestones/reliable-delivery/notes/phase-4-gate.md
    sha256: 02017bb88c4d8054f474825151a9d755c353dc9f1d426c39fe7e5d85e414d2fd
  - path: .planning/milestones/reliable-delivery/notes/phase-4-model/model.orm.yaml
    sha256: 98f84d5369c6f4e18d8124cc771a70c5ba0c51171447006558bd5a6a3ffb582e
  - path: .planning/milestones/reliable-delivery/notes/study-decisions.md
    sha256: 3ed01bfcbf34796e7250407cf9505dd5df4f8aca4f92fb5d39221cde183fa4fd
  - path: .planning/milestones/reliable-delivery/notes/reach-start-phase-4.json
    sha256: bca469a4eb32cb4e9ffb02dccfd9a87806288755ba1741d1d31ade4093b59738
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 91de30d29c04b3d018a3323326b76c87cf9179c2f724c95699e55171f8a13089
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-4-r1/brief.json
    sha256: c3b8951ef104f84d17a577efe21542af5da150193a8c91b658cf35654932fb6a
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-4-r1/diff.patch
    sha256: 651201c99e542c563d8348dc9016656615f35f2246dc2d2643896804c07fbb3e
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-4-r1/review.md
    sha256: f82cd0236f8acd06e33d676c5be56df807167188479b8b49e270c2a2454806a8
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-4-r1/run.json
    sha256: 1f7d9233e4583e985b7e25cb0a6fe8308a6b59a6970b8eb9a51c6e6ba82b4c78
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 5b9631a5074ad37e8c3aeea6f32781012eaad7db265a309c9d779caf5969c350
---
# Claim

A project panel launches only when every seat has a coding assistant that serves its model and has a recorded
version, read-only isolation and capped effort. A direct chat API stops the panel before launch, and each round
records who answers.

## Gate output (verbatim)

Commands, exits and summaries are in the front matter. The first run is the tests before any implementation. The
final runs used the product files of 9afb4451 on beast-3. Two test files exit 1. Their
[24](evidence/phase-2/main-failures.txt) and [nine](evidence/phase-3/main-failures.txt) failures are the same tests
that fail on unchanged main 52127c17. 

An earlier run on the same bytes, started beside the other checks on an overloaded host, exited 1 for parity and for
five release tests with deadline and exit-code errors. Both exited 0 when rerun alone. An extra run of the whole
`tests/test_plugin_parity.py` was stopped before it finished, with failures already reported, and is no evidence. That
file also has nine failures on unchanged main. Its other cases remain unverified here.

## Boundary -- what this result did NOT establish

Every route was described or simulated offline. No live seat is qualified, no provider was called, and no panel has
run with these pins. Qualification and verification can still launch and activate an API pin. A project panel then
refuses it. The version, digests and billing route come from the pin and are not observed from the CLI. No reviewer
has read the repairs. The close review will.

## Obligations

| ID | Evidence |
|---|---|
| `harness` | `test_panel_harness_routes` runs both installed helpers: 16 offline CLI routes and 12 refusals with `raw_chat_route`. It also covers a substituted model, a truncated packet, failed authorization and a tool request in both profiles. |
| `panel_harness_eligible` | `test_panel_harness_controls`: each group refused and bypassed at a fixed input, equality with the [model](notes/phase-4-model/model.orm.yaml), and the consumer following a changed table for a panel and for an exception. |
| Decision report | [Study decisions](notes/study-decisions.md) for #288, #209 and #221. No study started. |

## What shipped

- `panel_harness_eligible` in the review helper, used by `panel_check` and `panel_cli_recipe`.
- `panel_route`, stored in each round and shown in the synthesis, with an action for each refusal.
- The panel skill, helper guide and milestone page, with the steps to replace a refused seat.

## Changes from the approved spec

- `panel_route` also takes the purpose, so a qualification round records the API that answered.
- The fixture for existing project-panel cases now pins CLIs. Their assertions did not change.
- The matrix is in the helper guide and the page describes it in prose.

## Decision

[The delegated ruling](notes/phase-4-gate.md) approved the spec under `auto=true`. A project whose accepted pins use
these APIs cannot run its panel until its owner accepts replacement pins. The owner was told on 2026-12-23.

## Independent review

Gemini, gemini-4-neon-high, returned CHANGES_REQUESTED on defdbc0a ([review](notes/reviews/phase-4-r1/review.md)).
All five [findings](notes/reviews/phase-4-r1/FINDINGS.md) reproduced and were repaired in 9afb4451. One reviewer is
one reviewer. Its packet was truncated. It read the product diff but not the unchanged helper code, the later part of
the test file or the claim that single reviews are unchanged. The existing single-review cases cover that claim.

## Refactoring review

The rule reuses `RoutePin`, the refusal type and the preflight report. The recipe's own transport check was removed
because the rule covers it. The fixture's adapter code moved to one helper used by every panel case.

## Measured cost

The helper gained about 50 lines and the tests about 160. One implementation turn completed with 20 observations.
Coder trials were skipped. This driver is not an eligible primary.

## Refuted premises

- The spec assumed a prefix is enough to recognise a model family. The review showed malformed names passing.
- The plan cites commits `aa1d0bb1` and `d0441bf6`. Neither is in this clone, on origin or on beast-3.

## Open questions

- Who repairs the 24 native review tests that fail on main on beast-3?
- Should the panel's activation also refuse an API pin, or is the refusal at launch enough?
