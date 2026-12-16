---
milestone: gnd-first-mvp-first
station: "phase-5"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-5
date: 2026-12-16
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target gnd-first-mvp-first/phase-05"
    exit: 0
    output: "admitted"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: "phase ready"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "merge-base exports retained"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "current"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "strict index current"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 6da7b717 --strict"
    exit: 0
    output: "0 to reread"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "0 to reread"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.51 ready after merge"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-5/reach-start.json"
    exit: 1
    output: "31 cumulative dispositions needed"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-5/reach-start.json"
    exit: 0
    output: "31 cumulative and 0 local obligations"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" status --planning --milestone gnd-first-mvp-first --phase phase-5 --base 95e959b407ac4e10c1cbca3c8f482441382c4640 --candidate 9dcd1faf5e44f1348d51b0f3534bdb26b3cb9e08 --format json"
    exit: 0
    output: "1341 source, 293 tests, 29 fixtures, 32 generated"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base cbe059ed --pending \"$MESSAGE\""
    exit: 0
    output: "check: 2 commit(s) checked after cbe059ed, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short 'tests/test_reach_upgrade.py::test_upgrade_from_supported_releases[plugins-v0.1.53-dvt-phase-dvtp]' 'tests/test_reach_upgrade.py::test_parity_upgrade_reach[plugins-v0.2.0-False-phase]'"
    exit: 1
    output: "2 failed before catalog repair"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_reach_upgrade.py::test_upgrade_prior_catalog"
    exit: 1
    output: "1 failed on the previous catalog"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_reach_upgrade.py"
    exit: 0
    output: "74 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py"
    exit: 2
    output: "stopped a redundant parity selection at 23 cases"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py tests/test_release_plugins.py"
    exit: 0
    output: "71 passed"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "197 paths, 56 executable pairs, 0 skipped"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_tools.py::test_acceptance_decision_parsed_once"
    exit: 1
    output: "2 failed at approval setup"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_tools.py::test_acceptance_decision_parsed_once"
    exit: 0
    output: "2 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"acceptance_decision_parsed_once or acceptance_expected_only_note or acceptance_observations_and_replay\""
    exit: 0
    output: "6 passed"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base origin/main"
    exit: 0
    output: "11 commits checked, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Once at milestone close on beast-3"
  reason: "Keep the first result and each addition focused"
evidence:
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5-spec.md
    sha256: 51ad2855a3953a793d6176aef9a80474e4d101a519c2e360696624df8b20dbae
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5-gate.md
    sha256: 0615eb687e5ea707c6f0d028a078b1fb88e86e97eb565cb0e45708d535518daf
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5-upgrade.md
    sha256: aa46e624d19b4c8142b8061070a8788ab66446b6571250d256d2f66c08541c09
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5-acceptance.md
    sha256: a3dad3214f495649a92a3ad9297a50fb12352e1e9911e086e972e725f1fc759f
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/compatibility.patch
    sha256: 1dfa53a9542dd4843be2f333577c37a7e330d0301f00497a21b66a4e1d252669
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/compatibility.ids
    sha256: acf85920f715bb7ed2c654952493b94920b5f017857ea020d53902f3a52c7f17
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/compatibility.sha256
    sha256: 5e5cdbf151e5cfc72533dc78d21faf24b999bba4288f18190e75726f7f356368
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/reach-upgrade.json
    sha256: b55d80d97fe423b6f6f11aa8f801f2946993f77d1a48541db884a3261e2bc233
---

# Claim

Supplement to [record 007](007-phase-5.md). O6 required two corrections exposed by the full close run. On beast-3 the 74 upgrade cases, 71 CI and release cases, six acceptance cases and installed parity exited 0 after the respective repairs.

## What shipped

At 3670d1e5 the [upgrade amendment](notes/phase-5-upgrade.md) added one released SHA-256 to the prior catalog for the exact standing rules path. It matched both providers at each of the seven supported revisions. Two additional one-byte mutations verify refusal and preservation of the working tree. Version 0.2.51 is local only. At 9dcd1faf the [acceptance fixture amendment](notes/phase-5-acceptance.md) used the copied phase tool to load the approval instead of an unconfigured mock. Both ruling digest and single-read assertions remain intact. Only tests and administrative evidence changed after 3670d1e5.

## Gate output (verbatim)

```text
74 passed in 322.97s (0:05:22)
71 passed in 2826.05s (0:47:06)
2 passed in 24.84s
6 passed, 1104 deselected in 242.04s (0:04:02)
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=2e7226fa31d8e67ede4136a6f2f4e8c7a49813d57fb7e500352ab091ec5020dc
```

The staged trees 0a6dd638568ca80ade1fb3c9ebb44f656fc0e083 and 5a30b7e5d15dbe15de41fe2942e214907df565a9 matched locally and on beast-3. Both staged and branch checks exited 0 for both repairs. The [phase replay](notes/phase-5/reach-upgrade.json) required 31 cumulative dispositions and none local. The configured root cannot prove deleted arms ran. The first broad repeat of parity and caller tests was interrupted to reduce competing load. Credit the separate complete caller tests and installed parity. See the [151 cases](notes/phase-5/compatibility.ids). Release status exited 1 with 0.2.51 ready after merge.

## Review and dispositions

The [original independent review](notes/reviews/phase-5-r1/review.md) covered 74c6656d. The subsequent [authored diff](notes/phase-5/compatibility.patch) and [rendered manifest](notes/phase-5/compatibility.sha256) go to the separately authorized close review. No additional phase round. Both defects were reproduced on the preceding bytes and corrected. Neither change supplies acceptance on its own.

## Refactoring review

Executed. Retain the release matcher's existing path-specific data contract and the released-blob helper. Reuse the installed approval reader to prevent drift in the acceptance fixture. The hand-off inventory of ignored files cannot verify a committed release. No deferred refactor.

## Boundary -- what this result did NOT establish

The earlier full-suite run targets cbe059ed. Preserve its actual exit at close. These focused reruns cover the affected cases. There is no claim of a second full run. P denotes installed dvtm 0.2.45, N these notes and MESSAGE the pending commit message. Cumulative additions against 95e959b4 were 1,341 source, 293 tests, 29 fixtures and 32 generated. These are 89%, 56%, 21% and 2% of the approved maxima.

The measured catalog repair produced six observations. The original private ledger retained all 20 launches. After the owner extended the limit, the installed CLI had moved to 0.178.0. The released controller refused it before launch and retained the initial cap. The new three-launch authorization used a separate private journal under the same milestone, the approved 0.177.4 from the offline cache and the same account. A new qualification recorded one observation. The acceptance fixture turn recorded seven. Both edits had verified entry and completion. No client settings changed.

## Refuted premises

Companion files can stop an upgrade even when no installer code changed. A generic mock returned another mock where the new policy reader expected a pair. Both cases require real delivery evidence.

## Open questions

None for the supplement. Account for the full run and its recoveries at close.
