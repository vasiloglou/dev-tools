---
milestone: plugin-feature-parity
station: "phase-5"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-5
date: 2026-12-13
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_selection.py tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'installed_milestone_selection or test_acceptance_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short"
    exit: 1
    output: "21 failed, 3 passed, 637 deselected in 11.99s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 1
    output: "1 failed, 192 passed in 160.53s (0:02:40)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 1
    output: "1 failed, 192 passed in 183.49s (0:03:03)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py"
    exit: 1
    output: "42 failed, 446 passed, 3 skipped in 378.09s (0:06:18)"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-5-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-5-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1: phase review by claude (claude-fable-5-2), done, 8 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 93 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 100 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 47 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py"
    exit: 0
    output: "452 passed, 3 skipped in 421.95s (0:07:01)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_selection.py"
    exit: 0
    output: "19 passed in 9.65s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 13.32s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "193 passed in 112.74s (0:01:52)"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-5/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 15 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py"
    exit: 0
    output: "490 passed, 3 skipped in 412.29s (0:06:52)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_selection.py tests/test_own_index.py"
    exit: 0
    output: "29 passed in 38.85s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "193 passed in 112.31s (0:01:52)"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-5/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 17 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base be85f789 --strict"
    exit: 0
    output: "changed against be85f789 (be85f78): 64 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base be85f789 --pending \"$D/p5.msg\""
    exit: 0
    output: "check: 2 commit(s) checked after be85f789, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/005-phase-4.md
    sha256: b2405779eabf57a906df124bc0a260a987aa6f3d18a3e3ccd49ced7e783e5b1b
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .devtools/components/COMPONENTS.md
    sha256: 1bc77b131e1c1d6f3427f2f25dd7f5651e43d8fd1354aafcbcc4bbca55069ae4
  - path: .devtools/components/decisions/829778efb9644730ae18b7619b5b427a.json
    sha256: 9c09dbe9fe8bcf42de8e5e81872af1620b37921ae43d3098262581c32da23628
  - path: .devtools/components/decisions/b615a621660d49228ab7e016232c0bba.json
    sha256: 2f6dedeb72e4c9ac7ee7c0df2f4be1080fa771692013d34c83925ef210396d73
  - path: .devtools/components/decisions/fd89e931bf0d4a8a8eace7de935e30ec.json
    sha256: c30e27c694af68b50483d9c8cb58635d3d0287e39b58e5ac27fcbf680d0b4baa
  - path: .devtools/components/modules/skills.md
    sha256: 159a4f6a6797bae6c554ba6bf5af6d0179b753dbffba6e945861090583914082
  - path: .devtools/components/receipts/0326494250f1447496726381d1545d45.json
    sha256: 2ca4d3f54889fe3c3807f5c7e4578adfb39546a22bb8a5e34c78f731347f3fab
  - path: .devtools/components/receipts/32569d2623f44abbb8631705bf49da0e.json
    sha256: 2fc0408dd8a6cea126b3f1bc85a003c1fbab4fa4acf426a23644ffb567a48e52
  - path: .devtools/components/receipts/6e0d4d0077de4eff94bd9bf849eed93b.json
    sha256: 4356a147c76c6a75f64e1e6f6b5e14c3e69858656fc8b0fa894ed902b49900b3
  - path: .devtools/components/receipts/a1475d817ede4ed7a11ba50abe37f881.json
    sha256: 7092fd743f21b905c53ace292639c0f1aeb30aa81bbb620e43fc1667faf0fa80
  - path: .devtools/components/receipts/e46b985de8404041a7714a72f0fe6fbb.json
    sha256: 6ece683c9e0f126139876296c02fd8e0c54c118c753c55400d977067a2df4bee
  - path: .devtools/components/receipts/e9c9c6c287d545fc8b5b51b28ebbb475.json
    sha256: c62b173cfd5df5bee1e009ffd328d79266e29591db37812589e6040220d0904b
  - path: .devtools/reach-evidence.json
    sha256: c0b1431e0a9afd190f64e8b8e8ac7c86a8430397d2f74c73687121b255be06da
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: e6eb632ea3e1d34478d9423e25ae00a08df142eb2363a5f9a97f9b2e0b883af0
  - path: .planning/milestones/plugin-feature-parity/notes/phase-5-ruling.md
    sha256: 505c957434926af74e105fff9051ac50b75101f7baf34c7c93703ab9b7d1d99f
  - path: .planning/milestones/plugin-feature-parity/notes/phase-5-spec.md
    sha256: 7dd610cfad8b4182dc59472e4b24b7b9aa8175c675c4caa12e3ac771fdf08264
  - path: .planning/milestones/plugin-feature-parity/notes/phase-5/component-review.md
    sha256: 2dbdb417e4624e159c817f5e47de935a0636da7d92cb9084d21dac34b313f138
  - path: .planning/milestones/plugin-feature-parity/notes/phase-5/initial-tests.md
    sha256: 5464bd12226c80767cac01c91ac5dd6670ba2437b2ad041263677572b72d6173
  - path: .planning/milestones/plugin-feature-parity/notes/phase-5/reach-start.json
    sha256: 64821c236a493adae59275c0cd6be1a0f23fc068bcef79876989c22011c15e1d
  - path: .planning/milestones/plugin-feature-parity/notes/phase-5/readiness-initial.json
    sha256: dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1/BRIEF.md
    sha256: 18eabefc84d1983167a2219f051faae732055092850d478d3c426ad1cbd41199
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 36eefff3cf8453c0d7d21bbfd406e74aa5bf93c4aabfe6a5c9b2115c960ccc69
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1/brief.json
    sha256: 0e7b5ed46ee7cb0de53352e4f2e2fc940b28a81423e9d17f4f3f7daf23081e71
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1/diff.patch
    sha256: b44c4d8a46476d642a008b39643216f21ecfbac4dd3284b8b26bee32d7acc6d3
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1/review.md
    sha256: 2cacd40d6be36975e067e6791d4e86e133e11cabd247334e04336a5f162cf313
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1/run.json
    sha256: b15951f3f0549f9568f26bb9e7663ccf4377409d92f3a19622b52bcc5f2ededf
  - path: agents/phase-test-writer.md
    sha256: 29528b22adbb226c2528d46fb627c23effb0290bf0e817812d8bdb8a1fd8fef2
  - path: devtools/PLUGIN_VERSION
    sha256: 283571d2642fc7b3befd294f45d53b896a1d54d34c86235b13151192b380606a
  - path: devtools/plugin_inventory.json
    sha256: 328f53f2c87614ea44c52ca1f978cbb88aa28335c2d2acdc70eec0d9be62fcc2
  - path: docs/milestone.html
    sha256: 9bed53e40685295ad68046282cde9389dfc61c52a2a18b3ce3307a48577890d0
  - path: docs/phase.html
    sha256: 113cb85d7a0f14865d465a4ec4febba56378d3558029eaacd3644cd02c32599c
  - path: skills/milestone/process-phase/SKILL.md
    sha256: 7cd8f84b682cd89876abe1e99db2076712ef320eb6243015cde23f13cc13ea97
  - path: skills/phase/phase-tests/SKILL.md
    sha256: 17e44713b98119d6a3ba45bdd8e933131e9306ece191d8e41d77f9cc6f869b22
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: 0a80d5240c0be66a451686840af4107d1de1f19a432fd5ccb3c1a3f3fe106378
  - path: skills/phase/process-phase/scripts/milestone_tests.py
    sha256: b71034dcfc4db799c6f4845f50c17c0ff7832c6e280865ff0628e94d9750daa0
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: 4d18ecdf0d4ee4b518d837a735d2ca8b38037a1c968b0f2c803140be4d07449e
  - path: skills/phase/pytest/phase_selection.py
    sha256: e303aa71e97edc32c12e3703031c5b5ac8f2803f95762869605ab72ababb5413
  - path: tests/test_phase_selection.py
    sha256: 8f44fc6023957adbf3d09706b35923c5f1b80c8af61908e06facbc7bfe72263f
  - path: tests/test_plugins.py
    sha256: f718bb1850af8f199aeddd9e2233df1975b5a34d3086a99af26b866c431183c0
  - path: tests/test_toolchain.py
    sha256: a349e189d981f25a210005cc2308a69c5907a11e2dc27bffaf058826613b1f1b
  - path: tests/test_tools.py
    sha256: 5c719b3cff3876ae4e5a9dc27aa85b8783e50c35ab56696987281e5a4b85edf9
---

# Claim

The [delegated ruling](notes/phase-5-ruling.md) selected native acceptance locks and authorized the [spec](notes/phase-5-spec.md) amendments. The final 0.2.8 packages at 90b43f28 exited 0 on the selected modules with 712 successes and three local filename skips. No approval to change an actual locked test was exercised.

## What shipped

- 5A. Both plugins include the pytest selector, writer instructions and native acceptance checks. pytest --milestone NAME/phase-N selects one unit even where phase numbers coincide. The two real pytest journeys cover executed red, initial lock, focused green and completion.
- 5B. Refuse wrong selections, stale inputs, collection and setup errors, unexpected reports, missing imports, undeclared golden changes and unapproved drift. The isolated child reads committed files. A computed expectation alone cannot establish execution.
- 5C. Changing an existing lock requires a committed human decision, DEC and fresh proof. Keep unrelated units separate. Later shared project configuration does not revoke historical completion. An active unit consuming genuinely changed shared data needs new evidence.

Initial groups refer to 77f4974c. Red entries quote outcome summaries. See [initial observations](notes/phase-5/initial-tests.md) for reproductions and sequence. The final groups cover 490 tools, 29 selection and index, and 193 package and toolchain tests. The same three unsupported filename cases skipped as in phase 4.

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_selection.py tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'installed_milestone_selection or test_acceptance_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short
    21 failed, 3 passed, 637 deselected in 11.99s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    1 failed, 192 passed in 160.53s (0:02:40)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    1 failed, 192 passed in 183.49s (0:03:03)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py
    42 failed, 446 passed, 3 skipped in 378.09s (0:06:18)
    exit 1

    $ python3.13 "$RT" run "$N/reviews/phase-5-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-5-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1: phase review by claude (claude-fable-5-2), done, 8 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 93 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 100 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-5 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 47 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 15%]
    ................................s...s..s................................ [ 31%]
    ........................................................................ [ 47%]
    ........................................................................ [ 63%]
    ........................................................................ [ 79%]
    ........................................................................ [ 94%]
    .......................                                                  [100%]
    452 passed, 3 skipped in 421.95s (0:07:01)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_selection.py
    WARN `--no-project` was provided, but no project was found
    ...................                                                      [100%]
    19 passed in 9.65s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 13.32s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    .................................................                        [100%]
    193 passed in 112.74s (0:01:52)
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base b8490744926ebb771700ba50539f4f20c91339bf --strict --index-only
    capability: skills/phase/process-phase/scripts/milestone_state.py:safe matches sync.copies / devtools/sync.py:ignored_by_git (git, path, repository). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.tests matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:tool_env (git, helper, run). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:snapshot matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:rehearsal_snapshot (git, including, mode, snapshot). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.check_proof matches commits.check / skills/commit-checks/scripts/python_contracts.py:replay (product, replay, test). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.history matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (dec, history, lock, new). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:fixture_files matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_scope (declared, file, fixture). Record reuse/adapt/reject.
    capability: skills/phase/pytest/phase_selection.py:pytest_ignore_collect matches sync.copies / devtools/sync.py:walk_project (ignore, keep, run). Record reuse/adapt/reject.
    changed against b8490744926ebb771700ba50539f4f20c91339bf (b849074): 51 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: skills/phase/process-phase/scripts/milestone_tests.py adds covered; see sync.copies
    lead: skills/phase/process-phase/scripts/milestone_tests.py adds execute; see commits.check
    lead: skills/phase/process-phase/scripts/milestone_tests.py adds snapshot; see commits.check
    lead: skills/phase/process-phase/scripts/milestone_tests.py adds snapshot; see commits.install
    lead: skills/phase/process-phase/scripts/milestone_tests.py adds snapshot; see components.ontology
    lead: skills/phase/process-phase/scripts/milestone_tests.py adds snapshot; see components.reach
    lead: skills/phase/process-phase/scripts/milestone_tests.py adds snapshot; see handoff.notes
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-5/reach-start.json" --summary
    enforced cumulative: 117 obligations, 0 missing
    enforced local: 15 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........s.....s......s.................................................. [ 43%]
    ........................................................................ [ 58%]
    ........................................................................ [ 73%]
    ........................................................................ [ 87%]
    .............................................................            [100%]
    490 passed, 3 skipped in 412.29s (0:06:52)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_selection.py tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    .............................                                            [100%]
    29 passed in 38.85s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    .................................................                        [100%]
    193 passed in 112.31s (0:01:52)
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 306b3541ad0fa946446d5e7a10be4fc7bd4b5a57 --strict --index-only
    reread: subsystem.rule_check (entry not edited): its members changed: phase.state
    reread: subsystem.phase_status (entry not edited): its members changed: phase.state
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.inventory matches components.index / skills/components/scripts/components_index.py:resolve_base (base, merge, order). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:materialize matches plugins.release / devtools/release_plugins.py:check_exports (blob, copy, export). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:interpreter_libraries matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:remove_rows (keep, order, without). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:check_reports matches components.rules / skills/components/scripts/rules_check.py:judge (against, check, report). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:snapshot matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:rehearsal_snapshot (git, including, mode, snapshot). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:check_live matches components.index / skills/components/scripts/components_index.py:changed (check, file, index). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.frozen_files matches sync.copies / devtools/sync.py:walk_project (data, file, project). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.complete matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.check_proof (later, product, replay). Record reuse/adapt/reject.
    capability: skills/phase/pytest/phase_selection.py:pytest_ignore_collect matches sync.copies / devtools/sync.py:walk_project (ignore, keep, run). Record reuse/adapt/reject.
    changed against 306b3541ad0fa946446d5e7a10be4fc7bd4b5a57 (306b354): 39 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-5/reach-start.json" --summary
    enforced cumulative: 117 obligations, 0 missing
    enforced local: 17 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base be85f789 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: skills/phase/process-phase/scripts/milestone_state.py:safe matches sync.copies / devtools/sync.py:ignored_by_git (git, path, repository). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.tests matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:tool_env (git, helper, run). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.inventory matches components.index / skills/components/scripts/components_index.py:resolve_base (base, merge, order). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:materialize matches plugins.release / devtools/release_plugins.py:check_exports (blob, copy, export). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:interpreter_libraries matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:remove_rows (keep, order, without). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:check_reports matches components.rules / skills/components/scripts/rules_check.py:judge (against, check, report). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:snapshot matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:rehearsal_snapshot (git, including, mode, snapshot). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:check_live matches components.index / skills/components/scripts/components_index.py:changed (check, file, index). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.frozen_files matches sync.copies / devtools/sync.py:walk_project (data, file, project). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.history matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (dec, history, lock, new). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:fixture_files matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_scope (declared, file, fixture). Record reuse/adapt/reject.
    capability: skills/phase/pytest/phase_selection.py:pytest_ignore_collect matches sync.copies / devtools/sync.py:walk_project (ignore, keep, run). Record reuse/adapt/reject.
    changed against be85f789 (be85f78): 64 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base be85f789 --pending "$D/p5.msg"
    check: 2 commit(s) checked after be85f789, 0 refused
    exit 0

## Review and criteria

The [independent review](notes/reviews/phase-5-r1/review.md) of 306b3541 requested changes. The [ledger](notes/reviews/phase-5-r1/FINDINGS.md) covers all eight findings, reproduced and fixed. The post-repair status exited 1 for changes outside that review. No additional round was authorized. No blocking finding remains open.

## Boundary

Trusted test execution requires explicit --run-pytest. The child processes use installed Python libraries and a snapshot of regular Git blobs. Symlinks, submodules and tests requiring the live checkout are unsupported by this optional execution path. Completed milestone tests remain explicitly selected. Existing roadmap defaults and unselected milestone records retain their own protocol. Ordinary verification checks the execution observations and inputs. Explicit verification or completion with the run flag can replay both revisions. Deliberate forgery of all artifacts and history is outside these local checks.

No actual project test lock, user settings, paid trial or publication changed. The staged gate reported its project-rule and phase-branch skips. The original reach snapshot observes the inventory refusal. The complete generated and frozen comparator checks ran separately. The full platform matrix retains the project cadence.

## Refuted premises

The invoking interpreter’s primary package directory did not contain every dependency under uv run. The overlay regression reproduced the missing pytest import and the repaired module exited 0. Untracked dependencies also let a checkout succeed when its committed tree failed. Run only the requested tests against the recorded Git tree.

## Open questions

Two concurrent disposable Git checkout failures did not recur in isolation. Their cause remains undetermined. Keep package checks isolated. Phases 6 and 7 must preserve evidence boundaries in execution, recovery and final gate selection. Keep the permanent paired checks for phase 9.

## Refactoring review

Executed. Use a canonical acceptance helper for both packages. Reuse the native approval reader and parse each decision once. Keep historical lock replay separate from the live drift check. See the [component review](notes/phase-5/component-review.md). No additional refactor deferred.
