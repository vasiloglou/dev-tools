---
milestone: plugin-feature-parity
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-12
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k parity --tb=short"
    exit: 1
    output: "82 failed, 9 passed, 43 deselected in 77.34s (0:01:17)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'bootstrap_history or migration_history or metadata_schema or tracked_cache or skill_header or closed_policy or union_permissions or historical_release or untrusted_bootstrap_runner or release_migration' --tb=short"
    exit: 1
    output: "30 failed, 13 passed, 134 deselected in 68.08s (0:01:08)"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-1-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-1-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1: phase review by claude (claude-fable-5-2), done, 8 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 61 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 82 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 13 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 86 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 34a215028cf9b008d1c143000f123f1d19031f8d"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 12 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py"
    exit: 0
    output: "124 passed in 105.66s (0:01:45)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py"
    exit: 0
    output: "10 passed in 10.51s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py"
    exit: 0
    output: "164 passed in 173.88s (0:02:53)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py"
    exit: 0
    output: "14 passed in 27.98s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 34a215028cf9b008d1c143000f123f1d19031f8d"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 1
    output: "skip: phase branch checker not installed"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 12 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'bootstrap_history or migration_history or metadata_schema or tracked_cache or skill_header or closed_policy or union_permissions or historical_release or untrusted_bootstrap_runner or release_migration' --tb=short"
    exit: 0
    output: "44 passed, 134 deselected in 64.39s (0:01:04)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 12 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 10decd40 --strict"
    exit: 0
    output: "changed against 10decd40 (10decd4): 40 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base 10decd40 --pending \"$D/p1.msg\""
    exit: 0
    output: "check: 3 commit(s) checked after 10decd40, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/001-plan.md
    sha256: 235a2ff380b5b4bfdce002a8a8c05b1305dd8c2b91f0fe6958f7e897a96f8d66
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1-answers.json
    sha256: 58f286dcfce20bdaba5ffc047fab051ba778fa7eac6d90f0e22cc22ede80eb76
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1-corpus/README.md
    sha256: 944a48ba5c8c28573198b1a84ac66355da5175f348255ac46b2d6376b28f1079
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1/readiness-initial.json
    sha256: 5e64b0f8eaf60583cadea0770bae43baaab264d0263a3cc1724405ee4d2c5b05
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1/reach-start.json
    sha256: 69a1f69a0624287d83b3a4159a8c7a481e22264539cbeeefc40d874411b66d4c
  - path: .planning/milestones/plugin-feature-parity/notes/file-inventory.csv
    sha256: 12705b51a211cd76b55bdcf7100b49dc799f70419f94a9ee6cd7b308c479c8de
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .devtools/components/COMPONENTS.md
    sha256: 14259fa9420674b1631ae422bc58018ace489bff6458d041cf494694c0c7e334
  - path: .devtools/components/decisions/0142ec1265d1407aab5b111b22ad9491.json
    sha256: 5aeb4ca300e70541aa0a2936d44e80bda561e6729fa1914df58d4815b2001ade
  - path: .devtools/components/decisions/21118ab2bb264244b6d3ac19c4a0f8f9.json
    sha256: 64273d7febc77098bf75012b0597ebd63ed51bd209d72962d212111d35f305af
  - path: .devtools/components/decisions/5f0fa552e0d3423a9e59e4886c35dbf1.json
    sha256: 272b226ab453dd72a53b85e229362bdb9058c306c35089f1198c7c9e6839a616
  - path: .devtools/components/decisions/ca9dc73596fb4f9998256641c3310e81.json
    sha256: 804d3bb7a2a1b0ba6871d2cf3f98979cfdbf155e67e9e1a93b84b60c51ed20f4
  - path: .devtools/components/modules/_root.md
    sha256: 01d741e6af9f38d5532e5d764ebb0315016468e3b0be3cb4097371751fb72936
  - path: .devtools/components/receipts/148e00046b25440a8f6d54e3fa667481.json
    sha256: a1f6c8e47b36b217973d27f7cd9b9bd343fcfa987b86298718d84648e4e0edc9
  - path: .devtools/components/receipts/4849e921c79441cbb2b95604425ec925.json
    sha256: 52156f0224631c6e0794d8e4e554bf7174b4a5124797f6d5d23abfd9b722b14a
  - path: .devtools/components/receipts/5f9f1f3268994d5d8faa36ad2dd1e8b8.json
    sha256: 79bdc68e80574b88c85413e6ab3bee33c48b7dde784d14eba0c485a8b592ea11
  - path: .devtools/components/receipts/7d7bbb5942dd4a48be1e52abd5c50bb3.json
    sha256: 88c67dfecbb1b2024abed89ce0d207e767b0466f41f44050ad4523239a7dc0c2
  - path: .devtools/components/receipts/92d77e6fefa14de1880df62b0a89f03e.json
    sha256: 0a7a52956db3223983a6ac2485ebc16d53547dd8214adace1c504a37f2725725
  - path: .devtools/components/receipts/95f619fc8b434c96ac2ec27fe6502cac.json
    sha256: 616d4da58a00eba98ad1423cd2f52f68594fc9f65496a0a607a19cec3eb7141f
  - path: .devtools/components/receipts/a9e196e6c5194920848f9726153547e4.json
    sha256: 91f477551990feb7d1000604e1bc3df3c156495a3bf152ca00546f01990a6bdf
  - path: .devtools/components/receipts/c3ab02b6d293498aa6829b85c70e90ec.json
    sha256: a5e99ea8817ab7e450b3a22ed20f836dada1677469e1631da42c899ff568888a
  - path: .devtools/components/receipts/e23c2a690bad41e1ab993435bac27ac5.json
    sha256: a06eaf0872e5a3761e9ab4e6c3eb0ca1f78d492d1e128826a920bdb9d9986c85
  - path: .devtools/project.md
    sha256: 9f09dbe913ab87cb58133d5b2377f06b031f1783d5111382c83976a246a38fa1
  - path: .devtools/reach-evidence.json
    sha256: ef56fcfa6b59a778bc243dec3888eff63b2735b93d4f31f27b96e24c6586b589
  - path: .devtools/reachability.json
    sha256: e0813f7df3521421ac1f0da881b8d4ab86ba1969439e5088fadae602bbdf3247
  - path: .github/workflows/gates.yml
    sha256: 9b3644d07f6c90c173bd2f7dbf163826d5abd6181b5a5bf433093008f11f1713
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: a771761608c024e9cdb0a1e420ffcb37fa21380582e75af1ac7ff220d0a2901f
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1-ruling.md
    sha256: 0f6efcbb7a58841d5a9ce34ff4778eadc72276dce1817849e9f6593861780071
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1-spec.md
    sha256: dfd692dd212ab3641699ca44f17532f07209ffb8af18157501c167973f645c18
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1/component-review.md
    sha256: 91686b86c32942acebb5f3d1a0f6992b435e706cdb3211c2ab5f0449745643a3
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1/migration-replay.md
    sha256: 469d44b60b16ecbfbfe81e2ed03838e2cedb07c97427349be8b50674558685f5
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1/review-red.md
    sha256: 64e9065c76661d745352c71c7fed27af45683b80963cd3963dd2428c0768fc15
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1/BRIEF.md
    sha256: d4e5e2f113268cd37d0bb3213b3f4888436b845d23f6bffaac3d8cbe078fb366
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 70b9c23631b6f638286dc710f90d08fbc45038c91708f716e84cd5e0de850edc
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1/brief.json
    sha256: cf112eee4856790603b980683fd9444005481a986f63ac6ef41b27107cd3dbf7
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1/diff.patch
    sha256: 41a0d909b7e39106cdc89ca5e12fc4e3e3cab99c4f3815da8afbd2d1f642461e
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1/review.md
    sha256: d9a286212709eaef044964c2c54067d9ee8186c5bd1b4d89d340abbf2f45c2ed
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1/run.json
    sha256: 00ecc5798438377ef9958416dc640dbc9874d94b83f0e37f98b1cf6d2f4fad05
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/plan-r1/FINDINGS.md
    sha256: ae8d92aee05f116f2d7c0ad67975cb51c2f58ff0cb1ca1c734d53a07b8f57e02
  - path: CONTRIBUTING.md
    sha256: 8eea2878b32226c48ce95235c507b093babbc2393b9a82b4c020e699c26e4f81
  - path: README.md
    sha256: e37af38119a37a51d3de620cc09574cfd8b818efc99280e35493df34df170ee8
  - path: devtools/build_plugins.py
    sha256: 00449693c2f962864f10e21fc708f16b399d0feadb9216a7a52497887ed7b81e
  - path: devtools/plugin_inventory.json
    sha256: 11ec645c3a0fec87c2d5308703758eb05a4b6024d425a0d32c8e48038f31e82b
  - path: devtools/release_plugins.py
    sha256: ee947d366eec1448ef25e7dca266d54289ead50d32e7ae67d3e220dc1d29e261
  - path: tests/test_ci_local.py
    sha256: 4eff65f52de3d344658989964de8bb789e41206e9dcb155e5dbe8f688bdc68fa
  - path: tests/test_plugins.py
    sha256: 0ca3cf4d850fd411267a52519c7b1b4cbb962764dc66d2bba8b234b565b53f16
  - path: tests/test_release_plugins.py
    sha256: b6587fe1f1b14dbb2b1b91f4bfde913a24765023342e6319fc5feacb31858212
---

# Claim

The phase 1 inventory, build and release gates exited 0 on the repaired tree at 538e435a. The owner approved the plan and delegated phase decisions under auto=true. The phase ruling names the original spec in 10decd40 and its later runtime input amendment. Subsequent observations are appended to that spec. The one independent review of 1eab0828 requested changes. Review status exited 1 after the repairs.

## What shipped

- 1A. devtools/plugin_inventory.json freezes 60 shared entries, 50 dvtp and seven dvtm protocol or side-specific entries. The union counts 117 paths including the manifest and counts the two different process-phase bodies at one location. No shipped payload or version changed.
- 1B. devtools/build_plugins.py checks rendered ownership, invocation policy, metadata, modes, membership and tracked cache entries. Its Git comparison preserves the previous tree and requires the complete transition before later paired edits. The PR workflow checks the merge base and pins the bootstrap comparator by object and digest.
- 1C. devtools/release_plugins.py checks the proposed render before writing the version or making a tag. The project rules, contributor guidance, README, component entries and runtime inputs now cover the guard. The original trusted reachability snapshot has no inventory. Its replay verifies the stable refusal. The ordinary build exercises the success case with that file present.

The initial test commit 83bf388f reproduced 82 failures. The first implementation brought 134 tests to exit 0. Review repairs increased the focused count to 178 across three modules. The final selection of 44 review cases includes an extra indentation control. Two earlier failing selections below give verbatim summary lines. Full diagnostics with private paths are outside history, bound in the spec and review-red note. One driver Git setup failure was transient. Its isolated and grouped reruns exited 0. The first staged check of the repairs exited 1 for an incomplete plugins.release entry. The updated component entry and repeated gate are recorded below.

The private supervisor verified four turns with 61, 82, 13 and 86 observed rows, respectively. These are row counts for those turns only. RT and CT refer to review_tool.py and coders_tool.py in the installed plugin. D refers to the private supervisor directory. The review status entry quotes its first output line.

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k parity --tb=short
    82 failed, 9 passed, 43 deselected in 77.34s (0:01:17)
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'bootstrap_history or migration_history or metadata_schema or tracked_cache or skill_header or closed_policy or union_permissions or historical_release or untrusted_bootstrap_runner or release_migration' --tb=short
    30 failed, 13 passed, 134 deselected in 68.08s (0:01:08)
    exit 1

    $ python3.13 "$RT" run "$N/reviews/phase-1-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-1-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-1-r1: phase review by claude (claude-fable-5-2), done, 8 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 61 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 82 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 13 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-1 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 86 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 34a215028cf9b008d1c143000f123f1d19031f8d
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    WARN `--no-project` was provided, but no project was found
    checking staged tree
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 83bf388f83920ebfb784bcbece54f6928a0bb7f3 --strict --index-only
    capability: devtools/build_plugins.py:source_errors matches sync.copies / devtools/sync.py:resolve_source (error, file, source). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_parts matches plugins.build / devtools/build_plugins.py:note (note, read, skill). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:union_controls matches migrate.from_gsd / devtools/from_gsd.py:tool_folders (keep, name, tool). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:git_packages matches sync.copies / devtools/sync.py:read_commit (archive, git, read). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_floor matches plugins.release / devtools/release_plugins.py:changed_since (release, tree, working). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_exports matches components.index / skills/components/scripts/components_index.py:git (check, git, run). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:merged_union matches plugins.release / devtools/release_plugins.py:released (first, release, tag). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_build matches plugins.release / devtools/release_plugins.py:changed_since (file, release, version). Record reuse/adapt/reject.
    changed against 83bf388f83920ebfb784bcbece54f6928a0bb7f3 (83bf388): 25 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: devtools/build_plugins.py adds git_bytes; see components.index
    lead: devtools/build_plugins.py adds read_inventory; see handoff.notes
    lead: devtools/build_plugins.py adds render; see cleanup.scan
    lead: devtools/build_plugins.py adds render; see phase.coder_pool
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --summary
    enforced cumulative: 12 obligations, 0 missing
    enforced local: 12 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 58%]
    ....................................................                     [100%]
    124 passed in 105.66s (0:01:45)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 10.51s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 43%]
    ........................................................................ [ 87%]
    ....................                                                     [100%]
    164 passed in 173.88s (0:02:53)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py
    WARN `--no-project` was provided, but no project was found
    ..............                                                           [100%]
    14 passed in 27.98s
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 34a215028cf9b008d1c143000f123f1d19031f8d
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    WARN `--no-project` was provided, but no project was found
    checking staged tree
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 1eab082899ce272c7f18a8a3ddf6a0986179dfd5 --strict --index-only
    reread: plugins.release (only notes edited): devtools/release_plugins.py
    note: --strict fails while a component's reread: line is unanswered: edit the entry's does or verbs, or add or update its reread: line
    capability: devtools/build_plugins.py:check_description matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields (check, field, new). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:header_scalar matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:scalar (comment, quote, scalar, trailing). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_fields matches plugins.build / devtools/build_plugins.py:implicit_invocation (field, read, subset). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_parts matches plugins.build / devtools/build_plugins.py:note (note, read, skill). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:reject_tracked_caches matches sync.copies / devtools/sync.py:walk_project (cache, file, tracked, tree). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:git_packages matches plugins.release / devtools/release_plugins.py:check_exports (blob, git, package). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:migration_floor matches plugins.release / devtools/release_plugins.py:merged_union (first, migration, union). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_floor matches plugins.release / devtools/release_plugins.py:changed_since (release, tree, working). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_build matches plugins.release / devtools/release_plugins.py:changed_since (file, release, version). Record reuse/adapt/reject.
    changed against 1eab082899ce272c7f18a8a3ddf6a0986179dfd5 (1eab082): 10 file(s) differ; 0 to fix, 0 warning(s), 1 to reread
    component index exited 1
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --summary
    enforced cumulative: 12 obligations, 0 missing
    enforced local: 12 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'bootstrap_history or migration_history or metadata_schema or tracked_cache or skill_header or closed_policy or union_permissions or historical_release or untrusted_bootstrap_runner or release_migration' --tb=short
    WARN `--no-project` was provided, but no project was found
    ............................................                             [100%]
    44 passed, 134 deselected in 64.39s (0:01:04)
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    WARN `--no-project` was provided, but no project was found
    checking staged tree
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 1eab082899ce272c7f18a8a3ddf6a0986179dfd5 --strict --index-only
    capability: devtools/build_plugins.py:check_description matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields (check, field, new). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:header_scalar matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:scalar (comment, quote, scalar, trailing). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_fields matches plugins.build / devtools/build_plugins.py:implicit_invocation (field, read, subset). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_parts matches plugins.build / devtools/build_plugins.py:note (note, read, skill). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:reject_tracked_caches matches sync.copies / devtools/sync.py:walk_project (cache, file, tracked, tree). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:git_packages matches plugins.release / devtools/release_plugins.py:check_exports (blob, git, package). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:migration_floor matches plugins.release / devtools/release_plugins.py:merged_union (first, migration, union). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_floor matches plugins.release / devtools/release_plugins.py:changed_since (release, tree, working). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_build matches plugins.release / devtools/release_plugins.py:changed_since (file, release, version). Record reuse/adapt/reject.
    changed against 1eab082899ce272c7f18a8a3ddf6a0986179dfd5 (1eab082): 10 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-1/reach-start.json" --summary
    enforced cumulative: 12 obligations, 0 missing
    enforced local: 12 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 10decd40 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/build_plugins.py:source_errors matches sync.copies / devtools/sync.py:resolve_source (error, file, source). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:check_description matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields (check, field, new). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:header_scalar matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:scalar (comment, quote, scalar, trailing). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_fields matches components.index / skills/components/scripts/components_index.py:entry_commits (field, read, without). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_parts matches plugins.build / devtools/build_plugins.py:note (note, read, skill). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:reject_tracked_caches matches sync.copies / devtools/sync.py:walk_project (cache, file, tracked, tree). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:git_packages matches sync.copies / devtools/sync.py:read_commit (archive, git, read). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:migration_floor matches components.index / skills/components/scripts/components_index.py:run_graph (code, first, run). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_floor matches plugins.release / devtools/release_plugins.py:changed_since (release, tree, working). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_exports matches components.index / skills/components/scripts/components_index.py:git (check, git, run). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_build matches plugins.release / devtools/release_plugins.py:changed_since (file, release, version). Record reuse/adapt/reject.
    changed against 10decd40 (10decd4): 40 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base 10decd40 --pending "$D/p1.msg"
    check: 3 commit(s) checked after 10decd40, 0 refused
    exit 0

## Review and coverage

One reviewer is one reviewer. Claude Code read all 34 reviewed files and used in-memory checks on the Git trees. It confirmed the inventory, baseline comparisons, original migration, write order and unchanged delivered content. It did not run the three test modules, hosted CI, a real integration or the reachability replay. The [findings ledger](notes/reviews/phase-1-r1/FINDINGS.md) records F1 through F8. The authorized round is spent. The later changes have no independent review opinion and twelve files are reported as unreviewed. The owner delegated disposition of these repairs within the approved phase. The coordinator accepts the focused regression evidence under that delegation.

A through G exercise the frozen snapshot, membership, payload and permissions, inventory and metadata schemas, stale output, release preflight and trusted Git caller. Negative cases check both the reason and absence of writes. Phase 9 owns F5. It must prove behavior with a broken route and equal inventories.

## Boundary

These results cover local repositories and simulated package migrations. They establish neither full feature parity nor live client behavior, externally enforced branch protection, future merge strategy, remote CI, publication or historical suite results. Earlier release checks require the pinned Git blob. Preserve the exact migration commit in history if later edits change its payloads. The staged tool reported project rules disabled and no phase branch checker installed. No extra authority was inferred.

## Open questions

- Phase 2 must supply the real catalog, preserve both contracts and verify mode selection before the union. Keep the intermediate transition reachable. Phase 3 owns routing. Phase 9 must reject missing execution evidence and inventory-preserving loss under F5.

## Refuted premises

A single integration of the migration and subsequent changes can hide the original migration on a merge's second parent. The separate migration reproduction and review controls cited above refute the assumption that the first-parent inventory always shows the initial split.

## Refactoring review

Executed. The builder now separates rendering, validation and writing, so the release preflight can validate the very bytes it will write. The shared migration comparison replaces a separate release-only history walk. The component review records rejected overlaps. No further phase 1 refactoring is deferred.
