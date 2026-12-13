---
milestone: plugin-feature-parity
station: "phase-4"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-4
date: 2026-12-13
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'test_progress_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short"
    exit: 1
    output: "19 failed, 5 passed, 548 deselected in 15.92s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 1
    output: "1 failed, 9 passed in 7.45s"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-4-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-4-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1: phase review by claude (claude-fable-5-2), done, 9 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 93 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 11 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 101 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py"
    exit: 0
    output: "388 passed, 3 skipped in 1107.10s (0:18:27)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_branches.py tests/test_ontology_admission.py"
    exit: 0
    output: "117 passed in 88.99s (0:01:28)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "193 passed in 122.56s (0:02:02)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 11.79s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'test_progress_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short"
    exit: 0
    output: "36 passed, 548 deselected in 129.17s (0:02:09)"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-4/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 10 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 5 -q tests/test_tools.py"
    exit: 0
    output: "430 passed, 3 skipped in 401.26s (0:06:41)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_branches.py tests/test_ontology_admission.py"
    exit: 0
    output: "117 passed in 106.51s (0:01:46)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py tests/test_own_index.py"
    exit: 0
    output: "203 passed in 160.76s (0:02:40)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-4/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 10 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 9eae0ed7 --strict"
    exit: 0
    output: "changed against 9eae0ed7 (9eae0ed): 57 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base 9eae0ed7 --pending \"$D/p4.msg\""
    exit: 0
    output: "check: 2 commit(s) checked after 9eae0ed7, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/004-phase-3.md
    sha256: f2e18edee88ddade8e13afcff094ddb68340b927b969cf3f6acadc0d83c70b96
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .devtools/components/COMPONENTS.md
    sha256: df6df7b4a33eba1aeeedf46a1881b822816bd79e4f8398091a90157f4dce1076
  - path: .devtools/components/decisions/a3540ce63175436485d2f5de014a41a2.json
    sha256: e2fda908866282aab9bf2fb818858a6ceba66e4e322cf2ab3019d9ae7eed4dde
  - path: .devtools/components/decisions/dd20f6608fa8456f8b1296f12b5b8246.json
    sha256: a3b899a8335f4784ebe6b86d33c99a84a05b6efb2f9db335067c320bd868633f
  - path: .devtools/components/decisions/e3c844d27bf24e628910320b1fe6c2b1.json
    sha256: 23b6e2ed88fdada8de32c35ec59b01397e652bd942a594788220a8e941515863
  - path: .devtools/components/graph.md
    sha256: ffc2874960d241b9372b54edd7da1ca73f6a96da59c43ef574a281b11771ab27
  - path: .devtools/components/modules/skills.md
    sha256: 6679ddb942e82455f4e5549abeceefc76e2e6a2241a7a1acfac3e1add798e234
  - path: .devtools/components/receipts/11d6d875f66941b79020bc0742636d9e.json
    sha256: d671891bd40c7ae45bf45a20fb64ffde7b55d5dcd34e271674b9aa5970aae33c
  - path: .devtools/components/receipts/45f76376cea04850acd390ecd8d027c8.json
    sha256: a3f5d2fb1e509bef97541fdf38aab0b9cb81b94f5c5af04ac01591c53ae8f4c7
  - path: .devtools/components/receipts/65d07a6ceb464889919afbcac1ff3288.json
    sha256: ff4345570079b3031d2308afeca7781f8171f7e9d72666b34a6d985dcbc8676c
  - path: .devtools/components/receipts/8f61e1a2365f46ce8f0013be1b4bb6fd.json
    sha256: b75b97650cb42d97ab064da2fa7897722a8bc1cb17a76c492cda1ab4f631a8fb
  - path: .devtools/components/receipts/9ae077ab80ba4345a728430cdab68cd0.json
    sha256: 70181284f4f1c97ce8d385ef513ab49efe7ce766dddf17d82a8131d0554fe350
  - path: .devtools/components/receipts/b86f8d6aeeda468da0bb3b10f10d4323.json
    sha256: dcd322f5146ac2b6f70208273d98650975f9346f279275684b07e5a6aec92a28
  - path: .devtools/reach-evidence.json
    sha256: e30e72059568cb387ecbd64aa85af1ca18add74bc1a91ea2508b5f94e2d6a4c6
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: e47bb3d92ec4adf9d8f58c6841a5d39e2bc249e316984baf84b471485255b8af
  - path: .planning/milestones/plugin-feature-parity/notes/phase-4-ruling.md
    sha256: 2a85619b2cc060256e40ea9ccd77a82e8a3c390e90da2fe088d8bb8cad5dc1a9
  - path: .planning/milestones/plugin-feature-parity/notes/phase-4-spec.md
    sha256: b9297b59f2be180bc27fffdf15442cc2e11be33a0c865b70f1efc88e127690f1
  - path: .planning/milestones/plugin-feature-parity/notes/phase-4/component-review.md
    sha256: 82394e78d6971e154af8588347f718226b103ebc25d0b48d590207385b4bb46d
  - path: .planning/milestones/plugin-feature-parity/notes/phase-4/initial-tests.md
    sha256: 0ebc13b8adb62f9a2c276d29021fad52afb9933ea078e5b24acbd17fbf472385
  - path: .planning/milestones/plugin-feature-parity/notes/phase-4/reach-start.json
    sha256: 06eb98f051cd475b7f6b7059db1baa7a3986a15107bb27cd465ff45fe37d0929
  - path: .planning/milestones/plugin-feature-parity/notes/phase-4/readiness-initial.json
    sha256: dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 62f6707537edb3ea0e90e4c52f87459a5eea8d810847c1e337656a62ae388f2b
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 85c5481e0aaefd378011dba09dbeeeaabcf8f7c06e191c5d450691158d786a72
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1/brief.json
    sha256: 8221cd6159743945359ba0c0ec0ed6e5da827561c7bba17ad9af6e08fcacb963
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1/diff.patch
    sha256: 2b5b7951d88279409810d8799312e956591e59f1c0251f336359e686332e06d5
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1/review.md
    sha256: b02968845891aa65f1856e01bb2e0333349313311e58f94ceb265d3cec60f407
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1/run.json
    sha256: e6b663c5fcd2c3506ba57c3a20850039f7617a47ec4e0a500c46fa046dc742eb
  - path: devtools/PLUGIN_VERSION
    sha256: be3c6d2c6c406a64d44f0b6464a887e290416dd90c524094485b1be00936d6d7
  - path: devtools/plugin_inventory.json
    sha256: 2c8af26cca7d2d6000e9d58af41c986a6d2a56bb6abb67605dd93563fd6f501b
  - path: docs/milestone.html
    sha256: ed635436f742f326f2e1ee834bd8f565854afba5a015c3d2d9e91175368de105
  - path: docs/phase.html
    sha256: 01b9cd016d6431323b35824e4aeeb1571a82b36e8e4a2b9d2bbecb92dcc75c66
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: 0540929d6f4a9fc651b9daa1c25fc1d4d03cffb76f4cdf2a6459f620879f4c6a
  - path: skills/milestone/process-phase/SKILL.md
    sha256: 6d084a07fd0494450866c0a4369a06aafdef5fe9c519401465e4fa2bdfc3387a
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: cd512db2c8cd7949b6ec348fb2ec3ba65f7aa1d0a16eafec9051739a78b061df
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: 32ff93d8078106991ae7233319e2bee04c519e6678e99f94981a9dbb779d90f2
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: e40c5cf70dd078c8307b8a33bac00276020cc4330248039c838d53572933de23
  - path: tests/test_own_index.py
    sha256: 594ac73a48aff68246caf3cfc2d7b58feb178cb4f6545f4a02ffc759a97727e6
  - path: tests/test_plugins.py
    sha256: bb70b4cd4e62992c19f1f3f861927a33555487a7dac0818b3f41759c030d52d5
  - path: tests/test_toolchain.py
    sha256: b6d7dcf8b4dd8b4be8cc1dad6250b12af9e151de6c9df45038d40e6b8e71accf
  - path: tests/test_tools.py
    sha256: d67c08c04d16d8336f991ceb26e770e2cfa6f04d9e480c9ae3a701b21fb524ba
---

# Claim

Under the [delegated ruling](notes/phase-4-ruling.md), both local 0.2.6 packages support explicit native milestone progression. On d82a4cab the selected modules exited 0 with 750 successful tests and three local filename skips. The [spec](notes/phase-4-spec.md) preserves the existing roadmap workflow. No change to the owner's plan approval.

## What shipped

- 4A. The existing phase_tool.py milestone entry now checks the native plan, spec, approval, obligation coverage, branch and start eligibility. It can checkpoint a start, pause, resume or approved amendment. Completion checks a committed numbered record. The installed start and process guidance in each namespace describes adoption. Existing roadmap and partial sync usage is retained.
- 4B. Each receipt and checkpoint includes the project, planning root, milestone and phase identity. The paired cases use separate named milestones and the same phase number.
- 4C. The adapter refuses stale or repeated transitions, foreign branches, negative rulings, tampering and incomplete dependency chains. It verifies earlier phases at their original commits and checks their landed evidence. Later amendments do not overwrite completed approvals.

The first implementation was f37f20ef. The [initial observations](notes/phase-4/initial-tests.md) distinguish first red, candidate and revised cases. Red entries quote summaries. The final groups cover 430 state cases, 117 branch and admission cases and 203 plugin, toolchain and index cases. The initial and repaired selections overlap.

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'test_progress_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short
    19 failed, 5 passed, 548 deselected in 15.92s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    1 failed, 9 passed in 7.45s
    exit 1

    $ python3.13 "$RT" run "$N/reviews/phase-4-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-4-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1: phase review by claude (claude-fable-5-2), done, 9 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 93 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 11 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-4 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 101 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 18%]
    ........................................................................ [ 36%]
    ................s.ss.................................................... [ 55%]
    ........................................................................ [ 73%]
    ........................................................................ [ 92%]
    ...............................                                          [100%]
    388 passed, 3 skipped in 1107.10s (0:18:27)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_branches.py tests/test_ontology_admission.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 61%]
    .............................................                            [100%]
    117 passed in 88.99s (0:01:28)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    .................................................                        [100%]
    193 passed in 122.56s (0:02:02)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 11.79s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'test_progress_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short
    WARN `--no-project` was provided, but no project was found
    ....................................                                     [100%]
    36 passed, 548 deselected in 129.17s (0:02:09)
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base e2188fc56ae83489c1882026447ffe4e5060a531 --strict --index-only
    capability: skills/phase/process-phase/scripts/milestone_state.py:safe matches sync.copies / devtools/sync.py:ignored_by_git (git, path, repository). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:route matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider, workflow). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_fields matches plugins.build / devtools/build_plugins.py:implicit_invocation (field, subset, yaml). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.phase_record matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_scope (check, phase, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:branch_facts matches components.index / skills/components/scripts/components_index.py:resolve_base (base, branch, commit, local). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:scan_branch_paths matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_scope (branch, path, planning, unit). Record reuse/adapt/reject.
    changed against e2188fc56ae83489c1882026447ffe4e5060a531 (e2188fc): 44 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see coders.attribution
    lead: skills/phase/process-phase/scripts/milestone_state.py adds digest; see coders.usage
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see coders.usage
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see plugins.release
    lead: skills/phase/process-phase/scripts/milestone_state.py adds digest; see sync.copies
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see migrate.from_gsd
    lead: skills/phase/process-phase/scripts/milestone_state.py adds document; see routing.setup
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see routing.prompt
    lead: skills/phase/process-phase/scripts/milestone_state.py adds digest; see commits.check
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see commits.check
    lead: skills/phase/process-phase/scripts/milestone_state.py adds run; see commits.check
    lead: skills/phase/process-phase/scripts/milestone_state.py adds safe; see commits.check
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see commits.install
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see components.index
    lead: skills/phase/process-phase/scripts/milestone_state.py adds digest; see components.ontology
    lead: skills/phase/process-phase/scripts/milestone_state.py adds encode; see components.ontology
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see components.ontology
    lead: skills/phase/process-phase/scripts/milestone_state.py adds digest; see components.reach
    lead: skills/phase/process-phase/scripts/milestone_state.py adds run; see components.rules
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see cleanup.scan
    lead: skills/phase/process-phase/scripts/milestone_state.py adds unique; see cleanup.scan
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see review.rounds
    lead: skills/phase/process-phase/scripts/milestone_state.py adds git; see phase.codex_gate
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-4/reach-start.json" --summary
    enforced cumulative: 113 obligations, 0 missing
    enforced local: 10 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 5 -q tests/test_tools.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 33%]
    ...........................................................s....s..s.... [ 49%]
    ........................................................................ [ 66%]
    ........................................................................ [ 83%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    430 passed, 3 skipped in 401.26s (0:06:41)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_branches.py tests/test_ontology_admission.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 61%]
    .............................................                            [100%]
    117 passed in 106.51s (0:01:46)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 35%]
    ........................................................................ [ 70%]
    ...........................................................              [100%]
    203 passed in 160.76s (0:02:40)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base e48ea3a9c9c8f7be667857fbc42129a285c4301a --strict --index-only
    reread: subsystem.rule_check (entry not edited): its members changed: phase.state
    reread: subsystem.phase_status (entry not edited): its members changed: phase.state
    capability: skills/phase/process-phase/scripts/milestone_state.py:safe matches sync.copies / devtools/sync.py:ignored_by_git (git, path, repository). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:route matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider, workflow). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Checkout.history matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (file, follow, history). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Checkout.crlf_checkout matches plugins.build / devtools/build_plugins.py:git_packages (checkout, filter, git, without). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:scalar matches migrate.from_gsd / devtools/from_gsd.py:gsd_entries (json, read, string). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_header matches phase.state / skills/phase/process-phase/scripts/milestone_state.py:record_fields (coercion, record, yaml). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_fields matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (md, phase, recognize). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.inventory matches components.index / skills/components/scripts/components_index.py:resolve_base (base, merge, order). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.original matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (but, byte, require). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    changed against e48ea3a9c9c8f7be667857fbc42129a285c4301a (e48ea3a): 16 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-4/reach-start.json" --summary
    enforced cumulative: 113 obligations, 0 missing
    enforced local: 10 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 9eae0ed7 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: skills/phase/process-phase/scripts/milestone_state.py:safe matches sync.copies / devtools/sync.py:ignored_by_git (git, path, repository). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:route matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider, workflow). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Checkout.history matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (file, follow, history). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Checkout.crlf_checkout matches plugins.build / devtools/build_plugins.py:git_packages (checkout, filter, git, without). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:scalar matches migrate.from_gsd / devtools/from_gsd.py:gsd_entries (json, read, string). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_header matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:parse_plan (block, list, parse). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_fields matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (md, phase, recognize). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.inventory matches components.index / skills/components/scripts/components_index.py:resolve_base (base, merge, order). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.original matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (but, byte, require). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:branch_facts matches components.index / skills/components/scripts/components_index.py:resolve_base (base, branch, commit, local). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:scan_branch_paths matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_scope (branch, path, planning, unit). Record reuse/adapt/reject.
    changed against 9eae0ed7 (9eae0ed): 57 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base 9eae0ed7 --pending "$D/p4.msg"
    check: 2 commit(s) checked after 9eae0ed7, 0 refused
    exit 0

## Review and criteria

The single authorized [review](notes/reviews/phase-4-r1/review.md) on e48ea3a9 requested changes. The [ledger](notes/reviews/phase-4-r1/FINDINGS.md) accounts for nine reproduced and fixed findings including the simulated interrupted link. No open blocking finding. Status exited 1 because subsequent repairs have no independent opinion. The delegated ruling accepts the one-round limit.

## Boundary

Local offline Git fixtures exercise installed commands and coordinator instructions. Existing projects need explicit committed approval bindings to use the optional native progression command. Prose alone supplies no authority. The command requires full single-root history, a registered branch and committed checkpoints. Squashes require preserved original evidence and an origin receipt. The three skipped tests exercise invalid UTF-8 filenames that the local filesystem refused. No required progress case skipped. No release, live clients, trial, publishing, historical rehearsal or user settings change.

The staged checker reported its project-rule and phase-branch skips. The focused branch and ontology tests ran separately. The trusted snapshot omits inventory and observes the explicit build refusal. Full-input checks and the frozen comparator exited 0 separately.

## Open questions

Phase 5 must bind the optional acceptance selection and lock to this same native unit. Phase 6 owns execution, isolation and recovery. Phase 7 owns review, capture and verification evidence. Keep the remaining compatibility and behavior gates for phases 8 and 9.

## Refuted premises

A numbered record alone did not establish valid completion. A successor could start despite a missing predecessor approval. Counting all recorded red outcomes as final failures also excluded valid records. The repaired checks validate original history and the latest selected gate outcomes.

## Refactoring review

Executed. Keep native milestone parsing separate from roadmap state. The two workflows share the branch history scan and admission procedure. Direct and transitive verification use the same historical checks. See the [component review](notes/phase-4/component-review.md). No additional refactor deferred.
