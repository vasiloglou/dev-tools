---
milestone: reliable-delivery
station: phase-3
skill: dvtm:process-milestone-phase
scope: phase-3
date: 2026-12-23
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=line tests/test_plugins.py -k decision_manifest"
    exit: 1
    output: "2 failed, 277 deselected in 11.95s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short tests/test_plugins.py::test_decision_manifest_parity"
    exit: 0
    output: "1 passed in 12.27s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 4 tests/test_plugins.py"
    exit: 1
    output: "9 failed, 270 passed in 115.09s (0:01:55)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 2 tests/test_usage_capture.py -k claude"
    exit: 0
    output: "82 passed, 2 subtests passed in 44.78s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 2 tests/test_usage_accounting.py"
    exit: 0
    output: "108 passed in 69.19s (0:01:09)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 8 tests/test_release_plugins.py"
    exit: 0
    output: "40 passed in 314.20s (0:05:14)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q --tb=short -n 2 tests/test_plugin_parity.py -k usage"
    exit: 0
    output: "10 passed in 32.86s"
  - command: "gnd validate .planning/milestones/reliable-delivery/notes/phase-3-model/model.orm.yaml --format json"
    exit: 0
    output: ""
  - command: "gnd conformance .planning/milestones/reliable-delivery/notes/phase-3-model/model.orm.yaml ../rd-conf-3 --format json"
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
  - command: "$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reliable-delivery/notes/reach-start-phase-3.json"
    exit: 0
    output: ""
  - command: "$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --repo . --milestone reliable-delivery --phase phase-3 --harness claude --session REDACTED --completed REDACTED"
    exit: 0
    output: "25 observations"
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=fbd9ca308156236a33b2e9a7989ba8672c6beab0db605766484eabd3be1e06dc"
evidence:
  - path: .planning/milestones/reliable-delivery/evidence/phase-3/conformance.json
    sha256: 3937397d803742d222ca1e13bc0540b9e51a6d001a11c38cf6e7e62c128f9bcb
  - path: .planning/milestones/reliable-delivery/evidence/phase-3/reach.json
    sha256: 02408e3da987e41f483da794de3414fba0eedda1850f189837599656b70d47b6
  - path: .planning/milestones/reliable-delivery/evidence/phase-3/reader-comparison.json
    sha256: bfe37d0d3dffa7e2fad1a4d2169ce28d203cc8e222bbf546d8309e6a3a4931fc
  - path: .planning/milestones/reliable-delivery/evidence/phase-3/main-failures.txt
    sha256: 92e026f39654dafb3f03947d7ca7fd1e1e3a91923f661f68d192f7c803bb2780
  - path: .planning/milestones/reliable-delivery/notes/phase-3-spec.md
    sha256: 4d49210cfbdb53517c42fc0d09888eec224f7ac5ae0d5e8ca4bbc8f5410b1829
  - path: .planning/milestones/reliable-delivery/notes/phase-3-gate.md
    sha256: 731d1bd413c41ae3df26c9017e9ca0b64aee4b98a8eb9f7ffdd28a9ea922cfe1
  - path: .planning/milestones/reliable-delivery/notes/phase-3-model/model.orm.yaml
    sha256: 5b64fb0abf430004bf1df7de3644048613212c182e6e9f96cafcf1ed652f32e4
  - path: .planning/milestones/reliable-delivery/notes/reach-start-phase-3.json
    sha256: 57b998808fca1154ea1542f5f145bce814e92332a08ae8cdc086c4a9ede7a76f
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 9ecd259cf798e2b494ab31a3e49d5f943dabfedb61416e4d7799c106624da3c5
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-3-r1/brief.json
    sha256: 1e7a1cf15ca5980673ab3d4362cbe3052a4a3e178792cecb4f8e36afdf633c7c
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-3-r1/diff.patch
    sha256: 437e71d1d1d165a68770bc3b85610ba4167936c7bdfd6b53176d11f594877f88
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-3-r1/review.md
    sha256: 7b5bddab1ac821040457c7c917fee7887208a6fd638bc1abf905cc093901bd01
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-3-r1/run.json
    sha256: 0f4b2f9463de3626d3b87c2d6c5928ac6adde83b97f1cc03dfa1ad8b830ac25d
  - path: .planning/milestones/reliable-delivery/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: c600cca76a679d33ad57a00e7a5e23fe08a02015ff6c92910a85fbf4feb4a2ec
---
# Claim

The builder renders the usage reader's decision tables only from a manifest that matches its models, evaluator
and GND pin. A valid manifest needs no GND. A stale or damaged one is compiled only by the pinned GND, and every
refusal comes before a write.

## Gate output (verbatim)

Commands, exits and summaries are in the front matter. The first run is the plan's test before any
implementation. The final runs used the product files of a6cbff3b on beast-3. `tests/test_plugins.py` exits 1 with
nine failures. The [same nine](evidence/phase-3/main-failures.txt) fail on unchanged main 52127c17.

## Boundary -- what this result did NOT establish

The manifest digest is not a signature. Someone who edits a result and recomputes the digest passes an offline
build. The literal reader answers and a rebuild with GND catch that. No build ran with a newer GND pin: the pin
test stands in for one by re-signing the manifest. No reviewer has read the repairs. The close review will.

## Obligations

| ID | Evidence |
|---|---|
| `manifest` | `test_decision_manifest_parity`: repeated builds, regeneration, wrong and unknown GND, offline build, source-only export, edited tables. `test_decision_manifest_controls`: each fact refused and bypassed at a fixed input, irregular files, model equality. |
| `consumption` | The parity test runs both installed readers against literal answers with 40 local and 900 foreign tokens, delegated refusal and malformed rows, then readers that ignore each table. The [comparison](evidence/phase-3/reader-comparison.json) shows only the stamp line differs from 0.3.1. |

## What shipped

- `skills/coders/references/gnd-decisions.json` and the builder's manifest checks.
- One renderer for the checkout, a source-only export and the reachability replay.
- Contributor steps for a changed rule or pin, and for rollback.

## Changes from the approved spec

- D3 shipped the manifest in both plugins. That needed a new path count in `ci_local.sh`, which the owner's standing approval does not cover. Installed plugins never build, so the manifest is a build input only and the inventory is unchanged.
- A missing manifest is refused with a restore hint. The spec named only damaged and stale.

## Decision

[The delegated ruling](notes/phase-3-gate.md) approved the spec under `auto=true`. `MANIFEST_RULE` is generated
from `decision_manifest_valid` in the [model](notes/phase-3-model/model.orm.yaml), and the controls compare them.
`claude_file_scope` and `claude_import_diagnostics` keep their consumers and rules.

## Independent review

Gemini, gemini-4-neon-high, returned CHANGES_REQUESTED on 2e64a2ab ([review](notes/reviews/phase-3-r1/review.md)).
All four [findings](notes/reviews/phase-3-r1/FINDINGS.md) were repaired in a6cbff3b. One part of F2 did not
reproduce. One reviewer is one reviewer. Its packet was truncated. It read the whole diff but not the
unchanged builder, evaluator or revision probe.

## Refactoring review

The revision probe in `commits.check` and the evaluator in `rules_check` are reused. The old stamp parser is gone.
Support for creating a missing manifest was tried and removed because it changed unrelated ownership checks.

## Measured cost

The builder gained about 110 lines and the tests about 260. One implementation turn completed with 25
observations. Coder trials were skipped. This driver is not an eligible primary.

## Refuted premises

- The spec expected the packaged path count to move without the owner. Its limit covers pinned hashes only.
- The release test for a pin change assumed the old GND could answer for the new pin.

## Open questions

- Who repairs the nine plugin tests that fail on main on beast-3?
