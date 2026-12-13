---
milestone: plugin-feature-parity
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-13
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py -k paired --tb=short"
    exit: 1
    output: "52 failed, 6 passed, 344 deselected in 16.31s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 1
    output: "1 failed, 9 passed in 9.94s"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-3-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-3-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1: phase review by claude (claude-fable-5-2), done, 5 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 86 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 15 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 9 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 83 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py"
    exit: 0
    output: "272 passed in 201.07s (0:03:21)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py"
    exit: 0
    output: "140 passed in 150.79s (0:02:30)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 11.07s"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-3/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 55 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py"
    exit: 0
    output: "308 passed in 228.92s (0:03:48)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py"
    exit: 0
    output: "151 passed in 141.08s (0:02:21)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_own_index.py"
    exit: 0
    output: "195 passed in 182.62s (0:03:02)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py"
    exit: 0
    output: "38 passed in 101.95s (0:01:41)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_coders.py tests/test_reach_upgrade.py -k paired"
    exit: 0
    output: "8 passed, 148 deselected in 7.76s"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-3/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 55 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 1d41164f --strict"
    exit: 0
    output: "changed against 1d41164f (1d41164): 59 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base 1d41164f --pending \"$D/p3.msg\""
    exit: 0
    output: "check: 2 commit(s) checked after 1d41164f, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/003-phase-2.md
    sha256: 209d63e1fc8212ed5c46eeb519116008d34f183a101fc7b1c0e639efe48a9216
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .devtools/components/COMPONENTS.md
    sha256: 49317d882e45dcfa37fd5497a800abf3b78c5f52d41804ab4c55f3f31f376371
  - path: .devtools/components/decisions/171582ad32934de4b1060d4fdcd00339.json
    sha256: 4ae283a4d21947e3406b89b7467ff58ef291ccaee675551df8c7b3f41663b31c
  - path: .devtools/components/decisions/6cc7528d550946adaa10ddda03e3952e.json
    sha256: b798a12f85ad13ea25b564cd15c39765ac7613bb045069e3981292cb4e1573d0
  - path: .devtools/components/decisions/d47c2dcc8da84263940426694b2b0d6a.json
    sha256: e8d24fc697c28001dc4997a4bd823ee81c7541b6b4d83960fbeb8f3712e1b25f
  - path: .devtools/components/decisions/d6cfdaf403864f9c837ca3da5d9cc2d2.json
    sha256: 0e344a9c6d3f10f68dcf028f940ed4d92d8c9c39b3e447825d87c133a52b4f2f
  - path: .devtools/components/graph.md
    sha256: 0e3c8c55530243d5be4c0f1f388c41da6fd6257d9e0978ec859dadaad7398935
  - path: .devtools/components/modules/_root.md
    sha256: 4715a7ebde31732c227e5666e9a481fec01185af6a6bd51c81f5e7faf55becfc
  - path: .devtools/components/modules/skills.md
    sha256: 1b725ca6edafb56821fd74d931a21ade9e8c970cda7a08df78245a189d901f22
  - path: .devtools/components/receipts/32f4b5a185914091ab0531530163e090.json
    sha256: ef33c00614777df5c6e89b271e1dc08598e4fba20723816fd5c450c653940529
  - path: .devtools/components/receipts/33696fd3f1f148fbb267558f7860431b.json
    sha256: 7f551ea5eb3244abdac04439f2b28eb34a5d6e7c85a369ebcfcfd95d628d703b
  - path: .devtools/components/receipts/33c6278a0a1f487888037860ea2c24a9.json
    sha256: c742eafa834405cd0540a72c80f64c5b012760ad79324f44b253f8cc986c635a
  - path: .devtools/components/receipts/5fbed31f2943478a8a6843300aab41ad.json
    sha256: df59b20e8df6e14cbaaac471e8f5393183ab937a7100a3910f2cd9533abf3a81
  - path: .devtools/components/receipts/68d498d243b5493cbdf57726ddc19ef7.json
    sha256: 901fa7c0b4c5b4cc12063688780ff69fe51e55b7bd5fdd7699dd62b34ba454c3
  - path: .devtools/components/receipts/70843c6088774846b8d6073bf47e1594.json
    sha256: 5b086be4a41de373a0db6d14821ddb33b17bfc2997fcb37f1cc8773ce6b4b73c
  - path: .devtools/components/receipts/9c5256caf2514ceb8e58911ced4390c5.json
    sha256: c4dc4b2351c889e7ccbf828f1ccae403e7a5cd3a42864d0f8f14297e420a34ba
  - path: .devtools/components/receipts/f9f503aefb1741d0a5ad3e3d77a43851.json
    sha256: 6e7d34bad06014d7747a146822a15bf6dfd11450992e61f44ff28a84e45f5127
  - path: .devtools/reach-evidence.json
    sha256: 96748be0dbaa9f9bdbffd5b23a5038ac9d30c64d549642dbf98582400378e835
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: 15e1f79ca5670e2767837f03fb2118e7a066e47797e4076e03152f16c1d9b57c
  - path: .planning/milestones/plugin-feature-parity/notes/phase-3-ruling.md
    sha256: 6fca71f41861e8ef24384b41bb9dfe0b7ffe4616c957a2c91aed5bbb33de5adc
  - path: .planning/milestones/plugin-feature-parity/notes/phase-3-spec.md
    sha256: 44d60498378198a8fb7a4b0c37012617f0c6e48525abffa2a1e5104ca11e863e
  - path: .planning/milestones/plugin-feature-parity/notes/phase-3/component-review.md
    sha256: 9fa26b92f17225a74cf9b394bd60634031cb9a8eb093dcc72f5ef190c82205a0
  - path: .planning/milestones/plugin-feature-parity/notes/phase-3/initial-tests.md
    sha256: 2e6f9346fd2041055bc4fdd08904c7b8966c74e2cf1335270147b80ba850585e
  - path: .planning/milestones/plugin-feature-parity/notes/phase-3/reach-start.json
    sha256: 3ce27bde4533df0cbd6fafb4f558e9f489d18a208ff37779fb2c19f6e9a0b56f
  - path: .planning/milestones/plugin-feature-parity/notes/phase-3/readiness-initial.json
    sha256: dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b
  - path: .planning/milestones/plugin-feature-parity/notes/phase-3/reproduction.md
    sha256: aecd364e4d7538494d32c16dadfe09ebba3ea2ef77786b25f4dc650ac576eaff
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1/BRIEF.md
    sha256: eb6746b59b5a8a2e6dac298ca051f1ff83bddf54b54cbdd5d4933f485cfaeb2d
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: a388b791a80c3eeaff43b4cb358342cb8d0bdd6558c1e3a2968ff0b809e10ab5
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1/brief.json
    sha256: 373c15b3957a17a2ca5d68278ba8c62272103e915e9d02f914fc9c97a72ff643
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1/diff.patch
    sha256: 45a774e323394049b239ef067c90b6bdec3c4b8b4c8d419ee88488363d6c5929
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1/review.md
    sha256: 791b00d1dcd5c475f3ed0806d49c8c64be5c148d30c80741938e5d9b2241d135
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1/run.json
    sha256: 5d85c174c502e6fa68737a4f6984d5f4f0f908c3e5d31bf15cc31376fbfd8026
  - path: README.md
    sha256: 592436ff16cedd92ddbacceeed6314c922a7da07c5ca13c2c60c15f8fd40db1b
  - path: devtools/PLUGIN_VERSION
    sha256: 1725bfa6524c5265e7c171cf06568417d39b947fff49c242f03859479c82334b
  - path: devtools/plugin_parity.py
    sha256: 65b9d296d94c3c543cb21f9d5fd61b8b906f50b312172c30ba0552a950d2daed
  - path: docs/adopt.html
    sha256: 254656c0462d07794b4b0c674ba3bfa369a0c76de3b4629436e64fe2182007d0
  - path: docs/index.html
    sha256: 032f8a26e9f6071d3c5b8b12b1b04a13677f0177c67f149c15c7bcf64275bbb5
  - path: skills/route-roadmap-phase/SKILL.md
    sha256: 4a84495a98b99b9e92e3745058f3f1508a63cd387dbd617015bee10e5ab55318
  - path: skills/workflow-routing/SKILL.md
    sha256: 47589f803f64e2e6e18d93f98ab304205adf86ca289585752e736deb1ff71d49
  - path: skills/workflow-routing/scripts/hook_setup.py
    sha256: e13ddba65d721afd0caf61c00def919dab6072aae6fcd1743f4aaf62ec2debc8
  - path: skills/workflow-routing/scripts/prompt.py
    sha256: 8a7749277ca9e119a74a49b67b80c7d7364d456476969ff335bf854f899cf03d
  - path: skills/workflow-routing/scripts/setup.py
    sha256: 4fe3b39ae41367f7fc15d2ef0a60e3b4082fe7abcdf3e42cf540185bd64fcc8a
  - path: tests/test_commit_checks.py
    sha256: a04490b0513b36c98743e52304f7b66b53ec5876af42146f7587f82320c508e1
  - path: tests/test_own_index.py
    sha256: b500fc33ee41505cb39cb5899700bac7da202a799c38594f59b184b7f77d3b7e
  - path: tests/test_plugins.py
    sha256: 9b71a93d0b3a4ddb94dfbc4628e4599ec492e5302d1d973d423c620591980ce8
  - path: tests/test_workflow_routing_guard.py
    sha256: f7cf959152d7503a23708b2b5f3b67f4423ed61b3cef6c11edcfccde3b973db4
  - path: tests/test_workflow_routing_hooks.py
    sha256: fb384698430913da2cc4d2357e7c22040b849e5e9816d486d337e2ff2f931a1f
  - path: tests/test_workflow_routing_setup.py
    sha256: 8f6afa0dab0af03416ba66ed72baab65d3f89c7570f4a4eceb6855cf156d2b86
---

# Claim

Under the [delegated ruling](notes/phase-3-ruling.md), either plugin at local build 0.2.4 can route either workflow through both offline client fixtures. At repair 9e95cd50 the 700 selected tests and both enforced reach scopes exited 0. The owner's approved plan is unchanged.

## What shipped

- 3A. Setup binds a provider separately for each client. All eight installed combinations preview, apply, repeat and diagnose with qualified continuations. Four previews formerly refused the other workflow. See [initial checks](notes/phase-3/initial-tests.md).
- 3B. Invalid manifests, roots, permissions, stale settings, incompatible companions and ownership changes stop before writing. Retire different installations individually under their current owners.
- 3C. Roadmap intake retains read-only inspection. Installation checks, receipt comparisons and the managed companion preserve explicit guard choices through retry. A saved provider can remain enabled when only the other one appears in project settings.
- 3D. The twelve two-provider controls require the selected owner or an explicit choice. The [independent reproduction](notes/phase-3/reproduction.md) includes both split ownership orders.

The first implementation and the preview fixture are in c9434811. Verification groups before the repair refer to that candidate. The final groups cover 308 setup, 151 hook and guard, 195 plugin and index, 38 commit-check and eight paired upgrade and coder cases. The red output lines are summaries. Documentation-only commits carry the [spec](notes/phase-3-spec.md), [component review](notes/phase-3/component-review.md) and independent review.

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py -k paired --tb=short
    52 failed, 6 passed, 344 deselected in 16.31s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    1 failed, 9 passed in 9.94s
    exit 1

    $ python3.13 "$RT" run "$N/reviews/phase-3-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-3-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-3-r1: phase review by claude (claude-fable-5-2), done, 5 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 86 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 15 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 9 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-3 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 83 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 26%]
    ........................................................................ [ 52%]
    ........................................................................ [ 79%]
    ........................................................                 [100%]
    272 passed in 201.07s (0:03:21)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 51%]
    ....................................................................     [100%]
    140 passed in 150.79s (0:02:30)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 11.07s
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base f3dc89f3c7e646129ba1ecf1e7dc2f337723bb95 --strict --index-only
    capability: skills/workflow-routing/scripts/hook_setup.py:plan matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (ordinary, plan, receipt). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/prompt.py:provider_active matches routing.setup / skills/workflow-routing/scripts/setup.py:provider_settings (enablement, project, provider). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:provider_settings matches components.index / skills/components/scripts/components_index.py:run_loads (nothing, read, say, setting). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:project_route matches commits.check / skills/commit-checks/scripts/check.py:project_route (project, route, selected). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:project_workflow matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (project, saved, workflow). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:check_plugin_skill matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider). Record reuse/adapt/reject.
    changed against f3dc89f3c7e646129ba1ecf1e7dc2f337723bb95 (f3dc89f): 43 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-3/reach-start.json" --summary
    enforced cumulative: 119 obligations, 0 missing
    enforced local: 55 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ....................                                                     [100%]
    308 passed in 228.92s (0:03:48)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 141.08s (0:02:21)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 182.62s (0:03:02)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py
    WARN `--no-project` was provided, but no project was found
    ......................................                                   [100%]
    38 passed in 101.95s (0:01:41)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_coders.py tests/test_reach_upgrade.py -k paired
    WARN `--no-project` was provided, but no project was found
    ........                                                                 [100%]
    8 passed, 148 deselected in 7.76s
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 9086d6b5905a7e0196c8e135d2a6121b0dce8ea5 --strict --index-only
    capability: skills/workflow-routing/scripts/prompt.py:provider_active matches routing.setup / skills/workflow-routing/scripts/setup.py:provider_settings (enablement, project, provider). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:plugin_owner matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (provider, route, workflow). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:project_route matches commits.check / skills/commit-checks/scripts/check.py:project_route (project, route, selected). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:header_scalar matches plugins.build / devtools/build_plugins.py:header_scalar (comment, header, outside, quote, scalar). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:routing_fields matches components.index / skills/components/scripts/components_index.py:entry_commits (entry, field, read). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:check_plugin_skill matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:plugin_route matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (provider, route, selected). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:check_retirement matches routing.setup / skills/workflow-routing/scripts/setup.py:saved_route (route, target, verify). Record reuse/adapt/reject.
    changed against 9086d6b5905a7e0196c8e135d2a6121b0dce8ea5 (9086d6b): 26 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: skills/workflow-routing/scripts/setup.py adds header_scalar; see plugins.build
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-3/reach-start.json" --summary
    enforced cumulative: 103 obligations, 0 missing
    enforced local: 55 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 1d41164f --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: skills/workflow-routing/scripts/hook_setup.py:plan matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (ordinary, plan, receipt). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/prompt.py:provider_active matches routing.setup / skills/workflow-routing/scripts/setup.py:provider_settings (enablement, project, provider). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:provider_settings matches components.index / skills/components/scripts/components_index.py:run_loads (nothing, read, say, setting). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:plugin_owner matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (provider, route, workflow). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:project_route matches commits.check / skills/commit-checks/scripts/check.py:project_route (project, route, selected). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:project_workflow matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (project, saved, workflow). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:header_scalar matches plugins.build / devtools/build_plugins.py:header_scalar (comment, header, outside, quote, scalar). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:routing_fields matches components.index / skills/components/scripts/components_index.py:entry_commits (entry, field, read). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:check_plugin_skill matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:plugin_route matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (provider, route, selected). Record reuse/adapt/reject.
    changed against 1d41164f (1d41164): 59 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base 1d41164f --pending "$D/p3.msg"
    check: 2 commit(s) checked after 1d41164f, 0 refused
    exit 0

## Review and criteria

The one [independent review](notes/reviews/phase-3-r1/review.md) of 9086d6b5 requested changes. Reproduced and fixed all five findings. See the [ledger](notes/reviews/phase-3-r1/FINDINGS.md). Status exited 1 because subsequent repairs have no independent review. No additional paid round was selected. The phase ruling accepts this boundary and the focused checks. No blocking finding remains open.

## Boundary

The staged checker reported its project-rule and branch skips. It checked the index and recorded searches. The original runtime snapshot lacks the new inventory and observes the builder's explicit refusal. The selected full-input builds and the frozen Git comparator exited 0 separately. No tag, release, publication, trial, installed-client change or historical 80-cell rerun. No live permission matcher, user-scope enablement inventory or hook execution is inferred. The full platform matrix follows the project close cadence.

## Refuted premises

Owning one selected installation did not authorize retiring a different provider. The two original attempts exited 0 and changed four files each. Both fixed attempts exited 1 with five unchanged hashes. An incomplete project settings list also failed to establish that a previously bound provider was disabled.

## Open questions

Phase 4 owns native progress and approval checks. Phase 8 must verify owner-controlled upgrades, including explicit retirement and recovery. Phase 9 owns the paired behavior floor and the empty-implementation control from phase 1. Live routing remains an external coverage limit.

## Refactoring review

Executed. Separate owner selection and retirement from route assembly. Keep the deployed field reader independent of the source tree and test its supported subset against the builder. The standalone callback cannot import another provider. Keep the preview expected names independent and its checks active under optimization. No further refactor deferred.
