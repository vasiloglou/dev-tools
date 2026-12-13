---
milestone: plugin-feature-parity
station: "phase-8"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-8
date: 2026-12-13
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k 'test_parity_upgrade' --tb=short"
    exit: 1
    output: "35 failed, 14 passed, 308 deselected in 30.79s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 2 -q tests/test_commit_checks.py tests/test_reach_upgrade.py"
    exit: 1
    output: "5 failed, 84 passed in 99.98s (0:01:39)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-8/reach-start.json\" --summary"
    exit: 2
    output: "Another git process seems to be running in this repository, or the lock file may be stale"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_reach_upgrade.py tests/test_workflow_routing_setup.py -k 'test_parity_upgrade_reach or test_parity_upgrade_restore_interrupted_delivery' --tb=short"
    exit: 1
    output: "12 failed, 8 passed in 12.57s"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 1
    output: "reread: commits.install (entry not edited): skills/commit-checks/scripts/reach_adopt.py"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-8-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-8-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1: phase review by claude (claude-fable-5-2), done, 3 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 114 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 29 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 49 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "195 passed in 97.86s (0:01:37)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_workflow_routing_setup.py"
    exit: 0
    output: "359 passed in 98.02s (0:01:38)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_handoff.py tests/test_sync.py"
    exit: 0
    output: "308 passed in 59.13s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py"
    exit: 0
    output: "151 passed in 116.37s (0:01:56)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 2 -q tests/test_commit_checks.py tests/test_reach_upgrade.py"
    exit: 0
    output: "91 passed in 94.72s (0:01:34)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 40.03s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-8/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 1 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "195 passed in 96.80s (0:01:36)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_workflow_routing_setup.py"
    exit: 0
    output: "363 passed in 103.36s (0:01:43)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_handoff.py tests/test_sync.py"
    exit: 0
    output: "308 passed in 61.33s (0:01:01)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py"
    exit: 0
    output: "151 passed in 120.37s (0:02:00)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 2 -q tests/test_commit_checks.py tests/test_reach_upgrade.py"
    exit: 0
    output: "103 passed in 119.21s (0:01:59)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 44.56s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-8/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 1 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 1997b87f --strict"
    exit: 0
    output: "changed against 1997b87f (1997b87): 55 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base 1997b87f --pending \"$D/p8.msg\""
    exit: 0
    output: "check: 2 commit(s) checked after 1997b87f, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/008-phase-7.md
    sha256: a29d4840be7af047859c4d2d230f26050850a700ea16037e005e6c74aadcab6b
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .devtools/components/COMPONENTS.md
    sha256: 293412b882b2896c6a7aa1d06279dbe6aae630795e526d8041852f4fae22e550
  - path: .devtools/components/decisions/60c3b2d73af3481bac2c45ffb65e69cb.json
    sha256: 1a37c43649a72907ec1ed2fd1829be5831bbb75045ed276d11b598b0f129fe71
  - path: .devtools/components/decisions/8bb16ac25c8f465bb55ec2df33d92024.json
    sha256: 357767fb3c577fdbcfb858c778cf65b6b03007daa992def0311c3af9fe0264e3
  - path: .devtools/components/decisions/91af5c5d7d5a40ed9cc7192337803408.json
    sha256: 694efa535a0157f4a56cadf84d558f4ed4ac23f884f215f2d1db94ac6bf5a35a
  - path: .devtools/components/decisions/d78cbde37c18419ea7e5fa6136b55bbd.json
    sha256: 1321770b6fd7697c05f9ceebb1bbebb2108c534a8dff26c49ad395f49b271a2a
  - path: .devtools/components/modules/skills.md
    sha256: ff1ce8e125400e28bc3f8c3e2c0a671735108bbbb1387dd64cf69162f909a9e1
  - path: .devtools/components/receipts/157df1b9459a4da7b86d744e8014d691.json
    sha256: 710f5ab7f7257e70dd544c172404157db0dcd66f47db1c21b617f4c10f3d4fc9
  - path: .devtools/components/receipts/31e3b0520ee54aa2a4441d3fc9076b00.json
    sha256: c3c5590b2d69131c0a910789a82ac8ddf0e063bf52f816210d91dd25803077d1
  - path: .devtools/components/receipts/3b78d2ecd5304edbbfc5dce9ee761229.json
    sha256: 26a3b20c5ff4ffccb1952a2f033791af5a9a3570ed722c4df260cf5ad582d65b
  - path: .devtools/components/receipts/5b96280094584fafb09b5d5234a45239.json
    sha256: 1e7fb8f81514edcecddaf9d1e26a9293524d05c323bec1ee2e784df62636a43c
  - path: .devtools/components/receipts/657ea3a773a04e6e8b6b4ad1fe988c33.json
    sha256: a28196035a19799f718c0b0a07ca037b9fa63e5ad9c0f9f95bc124685211f8ee
  - path: .devtools/components/receipts/67749a0081664021bf03cbbf673845d7.json
    sha256: 01aaaadc435cb9e01ae02e2e02470227553f3e24e950501b2369ef85c9b390e4
  - path: .devtools/components/receipts/6a4be5aa44a74b69a51c3dcb0fafca03.json
    sha256: 865278fd7771585335600922582d2b9ee91bed2dc3f30a249451ffa37deafe5b
  - path: .devtools/components/receipts/7b9866f9cd6e45b9baf8a9e395773d37.json
    sha256: bef6d88d7e39b6e7e090a9ea6656509160de2dcfb9fecf7aa06aa8fb7e4ccdda
  - path: .devtools/reach-evidence.json
    sha256: 8136c84650c745ff19d4f898aec9682d4ffb731136d0f5582db1ee45e5148b3a
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: 7a6647aae856a5a1cc7bd3b35e56b7fdc8c4f64469dd77f51e99058d717ea093
  - path: .planning/milestones/plugin-feature-parity/notes/phase-8-ruling.md
    sha256: f15ec063050111d37c1301a2b282fd8fbc5bf27c962c3f7fc5940c400c0be799
  - path: .planning/milestones/plugin-feature-parity/notes/phase-8-spec.md
    sha256: 661387aa8941680de9e4d2f8e0a68ac1eb7fc5223f4e67145a6f6144354a195a
  - path: .planning/milestones/plugin-feature-parity/notes/phase-8/component-review.md
    sha256: e0553099925a48ebd12a7f244f320e1d7e0d997c75b501371460225ed1da377d
  - path: .planning/milestones/plugin-feature-parity/notes/phase-8/initial-tests.md
    sha256: 5684628287620325257b6858208a1960312eee53bd92a128ec1676b05e3f690c
  - path: .planning/milestones/plugin-feature-parity/notes/phase-8/reach-start.json
    sha256: ab627611b6c6c668052690215a200183ac8320f59d15f0327b03d898d05e12ec
  - path: .planning/milestones/plugin-feature-parity/notes/phase-8/readiness-initial.json
    sha256: dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1/BRIEF.md
    sha256: 023761fbf9cdad434276a8a4443dcfe7b28960cfc6a0542b8024f703ef327a80
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1/FINDINGS.md
    sha256: 06f59bfee3ea44d6790bc09ebd982417ef6adf933f80f8fc83b51704d506e21a
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1/brief.json
    sha256: 47e6efd6d529d04b6e2f5469d047935474edf3b6c5f7b125c211f113c2fac712
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1/diff.patch
    sha256: eb7bfb47ff187996e7eac15f2a3c8d606957b76c535b89a20b7da10fa76428eb
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1/review.md
    sha256: 17d7efce1c081b413b686b000069d1a77db7ba0ade59eecd29054f98690c04d4
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1/run.json
    sha256: 97a9a797c1b3fc30db6861a520430a8ff055ddfe37ad0ef1d078598582ba1d3e
  - path: README.md
    sha256: 164402e395d9a97614163d19f114614ecf5ad476dd78448592d906300766c33e
  - path: devtools/PLUGIN_VERSION
    sha256: 26e6ebd4b069ddb03df79ec9a299ee4a39c60bf8d34a2b6a3ff059d4f2e21b88
  - path: docs/adopt.html
    sha256: 5bb9ef0178eed91aa7a10762c92fae3dad72314ff37a37596fd70e896edfb7e6
  - path: docs/handoff.html
    sha256: a5a98cb3461d05d275fe21a177262d027000afa8828b4618bba41f7ceb683b94
  - path: examples/milestone-project.devtools.toml
    sha256: bdfe703700b90e15bf24bb218ec7e14a727f22b75b1023fe7f7fbd22745a0347
  - path: examples/phase-project.devtools.toml
    sha256: ff5d4841110ef3c4aa1cf878f73c7cec360cb2ab6020b0592d6237b97af9ba20
  - path: skills/commit-checks/SKILL.md
    sha256: 283e2ed83e8256fa8b56710e7489495076120b2c272ff220138e80f061bd07d0
  - path: skills/commit-checks/references/upgrade-prior.json
    sha256: b86f21135d6e9f39506a35a263906994e7e3e120420d9096acb48b1d0c4af693
  - path: skills/commit-checks/scripts/reach_adopt.py
    sha256: 21e9bdfc418334c6f1bd9125930a8870a969db8cf36224a216e440e111a7ddaa
  - path: skills/workflow-routing/SKILL.md
    sha256: 0658f715720214c78d52df82130c1f9a714f95dfe6dd4dae545891cb8e10616a
  - path: skills/workflow-routing/scripts/setup.py
    sha256: dd07b5bb52a98737f5c066eb4e88265cb4ea8f347ddd6c295bca140078d43bf4
  - path: tests/test_handoff.py
    sha256: c65baca17f03d97a29d42ef8ae295f76f69a29137205bd0c699c3e8471ace9db
  - path: tests/test_reach_upgrade.py
    sha256: ead9975309c3c2eb961f18a4c84f4c2a6dda6ef405b171ac14fefb549da2f3fa
  - path: tests/test_sync.py
    sha256: 2c4198fb6abd2074886ea5f346cb4e7e5ebe6eef4f85450e9a6b69181bac8ffa
  - path: tests/test_workflow_routing_setup.py
    sha256: cbe2012975105d3baa443b476abf4cfdfb3ffb09a7b14df10bd9cd63d995c4bd
---

# Claim

Both 0.2.14 builds support explicit changes of provider while retaining the selected workflow. The [ruling](notes/phase-8-ruling.md) delegates approval of the [spec](notes/phase-8-spec.md), historical catalog amendment and review repairs.

## What shipped

- 8A. The 16 transitions from 0.1.96 and 34a21502 cover both protocols, both client configurations and both target providers. Use first setup on 0.1.96 and an explicit transfer of an existing binding where applicable. Each journey verifies preview, apply, doctor and repeat preview.
- 8B. Preserve committed history, approvals, pending work, settings, hook policy and unrelated bytes. Upgrade checks now include direct reach enable from the legacy names with the prior external release and same-provider upgrades from 0.1.96 and 0.2.0 without it. A one-byte edit is still refused.
- 8C. The mixed sync and plugin directions retain pending takeover instructions. Invalid inventory, stale bindings, delivery drift and changes during validation refuse. Four interrupted delivery cases restore the original target or peer and complete forward.

The first groups cover 7c6f8a59. The final groups cover 66765593 with 195 package and toolchain, 363 setup, 308 hand-off and sync, 151 hooks and guard, 103 commit and reach and ten index successes. No skips in these modules. See [pre-change controls](notes/phase-8/initial-tests.md).

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k 'test_parity_upgrade' --tb=short
    35 failed, 14 passed, 308 deselected in 30.79s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 2 -q tests/test_commit_checks.py tests/test_reach_upgrade.py
    5 failed, 84 passed in 99.98s (0:01:39)
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-8/reach-start.json" --summary
    Another git process seems to be running in this repository, or the lock file may be stale
    exit 2

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_reach_upgrade.py tests/test_workflow_routing_setup.py -k 'test_parity_upgrade_reach or test_parity_upgrade_restore_interrupted_delivery' --tb=short
    12 failed, 8 passed in 12.57s
    exit 1

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    reread: commits.install (entry not edited): skills/commit-checks/scripts/reach_adopt.py
    exit 1

    $ python3.13 "$RT" run "$N/reviews/phase-8-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-8-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-8-r1: phase review by claude (claude-fable-5-2), done, 3 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 114 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 29 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-8 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 49 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 97.86s (0:01:37)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_workflow_routing_setup.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 20%]
    ........................................................................ [ 40%]
    ........................................................................ [ 60%]
    ........................................................................ [ 80%]
    .......................................................................  [100%]
    359 passed in 98.02s (0:01:38)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_handoff.py tests/test_sync.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ....................                                                     [100%]
    308 passed in 59.13s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 116.37s (0:01:56)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 2 -q tests/test_commit_checks.py tests/test_reach_upgrade.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 79%]
    ...................                                                      [100%]
    91 passed in 94.72s (0:01:34)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 40.03s
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    WARN `--no-project` was provided, but no project was found
    checking staged tree
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 6294f73b7072021d00717b2a1fba0c4fab0f0621 --strict --index-only
    capability: skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls matches components.ontology / skills/components/scripts/ontology_snapshot.py:selected_checkout (checkout, index, selected). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:plugin_route matches routing.setup / skills/workflow-routing/scripts/setup.py:plugin_owner (binding, plugin, provider, route). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:remember_inputs matches sync.copies / devtools/sync.py:open_source (keep, read, remember). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:check_prior_guidance matches plugins.build / devtools/build_plugins.py:workflow_guard (check, entry, workflow). Record reuse/adapt/reject.
    changed against 6294f73b7072021d00717b2a1fba0c4fab0f0621 (6294f73): 42 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-8/reach-start.json" --summary
    enforced cumulative: 175 obligations, 0 missing
    enforced local: 1 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 96.80s (0:01:36)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_workflow_routing_setup.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 59%]
    ........................................................................ [ 79%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    363 passed in 103.36s (0:01:43)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_handoff.py tests/test_sync.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ....................                                                     [100%]
    308 passed in 61.33s (0:01:01)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 120.37s (0:02:00)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 2 -q tests/test_commit_checks.py tests/test_reach_upgrade.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 69%]
    ...............................                                          [100%]
    103 passed in 119.21s (0:01:59)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 44.56s
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    WARN `--no-project` was provided, but no project was found
    checking staged tree
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 3ace0a6969babc2907ecd6c9988fbbe15d4d7353 --strict --index-only
    capability: skills/commit-checks/scripts/reach_adopt.py:prepare matches commits.install / skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls (checkout, disposable, file, index, prepare). Record reuse/adapt/reject.
    changed against 3ace0a6969babc2907ecd6c9988fbbe15d4d7353 (3ace0a6): 22 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-8/reach-start.json" --summary
    enforced cumulative: 175 obligations, 0 missing
    enforced local: 1 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 1997b87f --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: skills/commit-checks/scripts/reach_adopt.py:prepare matches components.index / skills/components/scripts/components_index.py:resolve_loads (checkout, file, index). Record reuse/adapt/reject.
    capability: skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls matches components.ontology / skills/components/scripts/ontology_snapshot.py:selected_checkout (checkout, index, selected). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:plugin_route matches routing.setup / skills/workflow-routing/scripts/setup.py:plugin_owner (binding, plugin, provider, route). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:remember_inputs matches sync.copies / devtools/sync.py:open_source (keep, read, remember). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:check_prior_guidance matches plugins.build / devtools/build_plugins.py:workflow_guard (check, entry, workflow). Record reuse/adapt/reject.
    changed against 1997b87f (1997b87): 55 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base 1997b87f --pending "$D/p8.msg"
    check: 2 commit(s) checked after 1997b87f, 0 refused
    exit 0

## Review and criteria

The [independent review](notes/reviews/phase-8-r1/review.md) approved 3ace0a69 and identified three improvements. All were reproduced and addressed in the [ledger](notes/reviews/phase-8-r1/FINDINGS.md). No blocking finding remains. Review status exited 1 because the repairs have no additional review opinion. Delegated approval accepts this boundary under the one-round limit.

## Boundary

Keep the original approved delivery bytes available for interrupted operations. Preserve the exact external previous release for a change in bundle ownership. No automatic rollback over edits. A takeover does not transfer a private usage journal, grant authority, recreate clone-local reservations or replace the need for candidate ancestry. The fixtures did not change real workspaces or activate clients.

A concurrent Git lock interrupted an early gate. No lock was removed. A repair required rereading commits.install against the immediate parent. Final staged checks exited 0, including 175 cumulative and one local reach obligation. The staged checker reported its project rule and phase branch skips. Trusted snapshot and full-input builds retain the separate checks. Full CI follows the project close cadence.

## Open questions

Phase 9 must enforce the two delivery contracts, including equally incomplete packages, in PR, local and release checks. The original deferred live exercises remain outside this milestone.

## Refuted premises

The earliest supported names were mapped during inspection but refused during adoption. Also an unmodified old bundle can differ from the current catalog. Check the pinned historical digests before assuming an edit.

## Refactoring review

Executed. Reuse the existing planner, delivery receipt, disposable adoption checkout and provider mapping. Keep sync and hand-off implementations. The [component review](notes/phase-8/component-review.md) records the component decisions. No additional refactor deferred.
