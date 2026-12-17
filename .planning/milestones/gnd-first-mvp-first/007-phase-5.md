---
milestone: gnd-first-mvp-first
station: "phase-5"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-5
date: 2026-12-15
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target gnd-first-mvp-first/phase-05"
    exit: 0
    output: "admitted"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: "phase ready"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-5/reach-start.json\""
    exit: 0
    output: "start 6da7b717"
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
    output: "0.2.50 ready after merge"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-5-r1\" --reviewer agy --wait"
    exit: 0
    output: "APPROVE"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-5-r1\""
    exit: 0
    output: "0 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" status --planning --milestone gnd-first-mvp-first --phase phase-5 --base 95e959b407ac4e10c1cbca3c8f482441382c4640 --candidate 74c6656da9fe7a9f25cac9f71c67719678987b54 --format json"
    exit: 0
    output: "551 source, 281 tests, 28 fixtures, 26 generated"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 6da7b717 --pending \"$MESSAGE\""
    exit: 0
    output: "check: 1 commit(s) checked after 6da7b717, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or test_policy_model_owns_decision'"
    exit: 0
    output: "6 passed at c62a5edd"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k gnd_first_adoption --tb=short"
    exit: 1
    output: "3 failed before guidance"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k gnd_first_adoption"
    exit: 0
    output: "3 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or test_policy_model_owns_decision'"
    exit: 0
    output: "6 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_plugin_parity.py -k 'gnd_first_selection_T4 or gnd_first_selection_independent_adoption'"
    exit: 0
    output: "10 passed"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "197 paths, 56 executable pairs, 0 skipped"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Once at milestone close on beast-3"
  reason: "Keep the first result and each addition focused"
evidence:
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5-spec.md
    sha256: 51ad2855a3953a793d6176aef9a80474e4d101a519c2e360696624df8b20dbae
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5-gate.md
    sha256: 0615eb687e5ea707c6f0d028a078b1fb88e86e97eb565cb0e45708d535518daf
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/admission.json
    sha256: 9b09b94bcdf3d22d3256f09ccde6cf8899e9ef1507ddd7eb1694f4fee9f6e44a
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/authored.patch
    sha256: f4fda84c33a447ca83381d606d4bbef21fe14b8a22c286e9a5308657c9b41941
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/baseline.txt
    sha256: 3a50ab07687c19740e3b7041f4629417abdac819012b719ee70c87fe6f9f7590
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/cases.ids
    sha256: 49a4fe24dd81c26e9040f6571058ae81979dd46c99ca65c13e818c95c77c845a
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/corpus.md
    sha256: f9106f03297e3f250acc2abb25d87dd1dcf80d6e084f1ed9ef5e812148b94f6c
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/entry.md
    sha256: bb61489f06dfc51e6362521ba3e50e32c164266b7a4df580e38d9929dc2ba575
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/generated.sha256
    sha256: 37f5d82f83e4233a9df8de0666f8e7ed0ec4e6409d516ff130566201368cfcf5
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/hook.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/project-evidence.patch
    sha256: f17f196a4fa7a2a9c14dd1e6a5d4cc8ef689df356cd4c63ef5352669c2c2d355
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/reach-result.json
    sha256: 45e007c14117f0363704634ee3252a75b8b1df53ae4a3faf93ee4c75e9922127
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/reach-start.json
    sha256: 3be8f9bc7e17c6bbe5cd8f07dbbb2770131a18d41281310376cd9a386bda9097
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-5/results.md
    sha256: 5a5d9853f900f56a2bb56189743c083e29edc36ce7a48172d79e14967c2d4f14
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-5-r1/BRIEF.md
    sha256: 7f833a87feeae31b7c61b3d428ec89ce90eea72e1cdccdcafefbe5e3390e92c4
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 5713a1e7222d67d2836bb76416e69ca678002b4672cc2e5a3b44af1fce486781
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-5-r1/brief.json
    sha256: 7690f6045db47388995781ff325efcfcb8e73d3cbb3fbbca7a9ca300e1ea0b51
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-5-r1/review.md
    sha256: f34a4a001f5db4ea6c1d3832c04b5862f94ca3eba2e0346c20de9c37f2b641d2
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-5-r1/run.json
    sha256: 3f73a66833dc5428327f33ce52a8444e80a549fef5d4b2695008f650920972ed
---

# Claim

C5, O5 and paired delivery O6 hold at 74c6656d. Three offline trials verified equivalence before changing renewal, observed the new denial and restored the original library.

## What shipped

The [entry](notes/phase-5/entry.md) at 5478bf36 and [corpus](notes/phase-5/corpus.md) freeze the baseline. The delegated [ruling](notes/phase-5-gate.md) at 95e959b4 binds the [spec](notes/phase-5-spec.md). Both installed packages exercise milestone and roadmap planning with both harnesses. The synced roadmap copy uses both harness paths. All ten checks consume the routed library. The three deliveries each run recovery, equivalence, policy evolution and rollback once. The skill, site and fixture guidance distinguish reversing a project selection from restoring an application. Local plugin version 0.2.50.

L1–L5 agreed before evolution. Only current reserved changed to exit 1 with `denied reserved`. Overdue kept priority. The earlier caller and summary still work. The contrary model permitted renewal. Missing and broken models remained unavailable. A collision and a summary regression prevented writes. The rollback rejected drift and caught an incomplete inverse. The complete inventory and original tests and public observations agreed after restoration.

## Gate output (verbatim)

```text
3 passed, 109 deselected in 109.17s (0:01:49)
6 passed, 106 deselected in 78.10s (0:01:18)
10 passed, 1394 deselected in 88.98s (0:01:28)
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=4acf5e05c105e44510798080522c6b37876c60d2e0df3a8d2f9bcbd37cecb6d4
```

See [results](notes/phase-5/results.md), [cases](notes/phase-5/cases.ids) and [replay](notes/phase-5/reach-result.json). All tests ran on beast-3. Both staged trees matched at 49d3d703904a7573835822178fc3e379a48c53a3. The branch check exited 0. Build replay cannot establish that removed arms ran. Release status exited 1 with 0.2.50 ready after merge. Optional project rules and the phase branch checker were unconfigured. No required skips.

## Review and dispositions

The [independent answer](notes/reviews/phase-5-r1/review.md) confirmed GND5-19-197-56. Gemini at high effort approved the implementation diff with [no findings](notes/reviews/phase-5-r1/FINDINGS.md). The reviewer relied on reported commands. The supervisor checked the full adoption trial, the lstat inventory and the rendered hashes separately.

## Refactoring review

Executed. Copy the routed input through recovery instead of creating another pristine library. Share the trial and exact comparison with the installed driver. Keep the inverse limited to the two fixture paths. Retain the existing permission reader and paired document probes. Reread plugins.parity, plugins.release and subsystem.release. Reject the suggested handoff.notes ignored_inventory reuse. That helper catalogs ignored working files while the release check binds committed bytes. No deferred refactor.

## Boundary -- what this result did NOT establish

The sync resolver ran from a standalone source copy. The synced readers and application skill came from the consumer. The synced trial covers roadmap. No live application, client or general rollback tool was tested. Historical captures remain tied to earlier revisions. Full CI is due at close. P denotes installed dvtm 0.2.45, N these notes and MESSAGE the pending commit message.

One controller turn verified entry and completion with 39 observations under the [ordinary protocol](notes/auto-intake.md). Private capture stays outside Git. Against 95e959b4 the 551 source, 281 test, 28 fixture and 26 generated additions are 37%, 54%, 20% and 2% of the respective upper estimates. All fit.

## Refuted premises

The earlier guidance alone did not distinguish restoration of the original application from a prospective setting change. All three new delivery tests stopped there before the guidance change.

## Open questions

None for phase 5. Carry the three plan questions and cost-source to close.
