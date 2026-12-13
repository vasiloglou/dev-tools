---
milestone: plugin-feature-parity
station: close
skill: process-milestone
scope: close
date: 2026-12-13
gates:
  - command: "git merge-base --is-ancestor b868fec5302b09b28fb86f7f4a1c5caff0f74604 HEAD && git rev-parse HEAD && git merge-base origin/main HEAD"
    exit: 0
    output: "166725738f8ccb14381760555aeb06475b8f4da9"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408"
  - command: "uv run --no-project --python 3.14 python -I -S -B devtools/plugin_parity.py"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.14 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py tag --dry-run --any-branch"
    exit: 0
    output: "- feat(phase-1): Guard both plugin inventories before writes (1eab0828)"
  - command: "git status --porcelain && git tag --list 'plugins-v0.2*'"
    exit: 0
    output: "plugins-v0.2.0"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "python3.13 \"$CT\" check --base origin/main"
    exit: 0
    output: "check: 19 commit(s) checked after origin/main, 0 refused"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "waiver_names_listed: passes example judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "cited_receipt_exists: passes example judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
    output: "rehearsal_matching_receipt: passes example judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
    output: "phase_work_branch_registered: passes example judged"
  - command: "uv run --no-project --python 3.11 python \"$D/trusted/skills/commit-checks/scripts/check.py\" --range origin/main..HEAD"
    exit: 0
    output: "See notes/close-range.txt for the 55-commit output."
  - command: "python3.13 \"$RT\" status \"$N/reviews\" --format json"
    exit: 1
    output: "10 completed reviews. 341 reviewed paths, 132 unreviewed."
  - command: "python3.13 \"$RT\" run \"$N/reviews/close-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py -k parity_wiring_reviewed_workflow --tb=short"
    exit: 1
    output: "4 failed, 28 deselected in 0.17s"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 21 observed usage row(s)."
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-9/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 2 obligations, 0 missing"
  - command: "TMPDIR=\"$D/temp\" uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 -q tests/test_ci_local.py tests/test_plugin_parity.py tests/test_release_plugins.py"
    exit: 1
    output: "1 failed, 153 passed in 261.32s (0:04:21)"
  - command: "TMPDIR=\"$D/temp\" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py -k 'test_parity_release_migration or test_parity_behavior_before_tag'"
    exit: 0
    output: "18 passed, 21 deselected in 95.82s (0:01:35)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 25.53s"
  - command: "python3.13 \"$RT\" status \"$N/reviews/close-r1\""
    exit: 1
    output: "See notes/reviews/close-r1/FINDINGS.md for the five dispositions."
  - command: "python3.13 \"$RT\" status \"$N/reviews\" --format json"
    exit: 1
    output: "11 completed reviews. 364 reviewed paths, 130 unreviewed."
  - command: "git merge-base --is-ancestor b868fec5302b09b28fb86f7f4a1c5caff0f74604 HEAD && git rev-parse HEAD && git merge-base origin/main HEAD"
    exit: 0
    output: "166725738f8ccb14381760555aeb06475b8f4da9"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2ae939d2b758ef4c14ebb850d4fd5182db8e7c0ab82836ac58c0647ead5dd36b"
  - command: "uv run --no-project --python 3.14 python -I -S -B devtools/plugin_parity.py"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2ae939d2b758ef4c14ebb850d4fd5182db8e7c0ab82836ac58c0647ead5dd36b"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.14 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py tag --dry-run --any-branch"
    exit: 0
    output: "- feat(phase-1): Guard both plugin inventories before writes (1eab0828)"
  - command: "git status --porcelain && git tag --list 'plugins-v0.2*'"
    exit: 0
    output: "plugins-v0.2.0"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "python3.13 \"$CT\" check --base origin/main"
    exit: 0
    output: "check: 20 commit(s) checked after origin/main, 0 refused"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
    output: "changed against origin/main (1667257): 559 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$D/verify-history.py\""
    exit: 0
    output: "local version 0.2.14"
  - command: "uv run --no-project --python 3.11 python \"$D/trusted/skills/commit-checks/scripts/check.py\" --range c888d6d3..HEAD"
    exit: 0
    output: "skip: project rules are not configured (project_rules is unset or false)"
  - command: "ruling: delegated (auto=true) approved .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md sha256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a"
    exit: "n/a -- ruling"
    output: "The close reviewer approved the earlier evidence and found no blocking defect. The later hardening is covered by measured implementation, targeted refusals, paired behavior, range checks and release dry run. Accept the single-round review limitation and the assigned residuals. No external action, platform acceptance, publication or new paid authority follows from this ruling."
evidence:
  - path: .planning/milestones/plugin-feature-parity/001-plan.md
    sha256: 235a2ff380b5b4bfdce002a8a8c05b1305dd8c2b91f0fe6958f7e897a96f8d66
  - path: .planning/milestones/plugin-feature-parity/002-phase-1.md
    sha256: d78d44b53b7e1f91e902691155edbb0cfd9538325d97209e5f333454ad47dda8
  - path: .planning/milestones/plugin-feature-parity/003-phase-2.md
    sha256: 209d63e1fc8212ed5c46eeb519116008d34f183a101fc7b1c0e639efe48a9216
  - path: .planning/milestones/plugin-feature-parity/004-phase-3.md
    sha256: f2e18edee88ddade8e13afcff094ddb68340b927b969cf3f6acadc0d83c70b96
  - path: .planning/milestones/plugin-feature-parity/005-phase-4.md
    sha256: b2405779eabf57a906df124bc0a260a987aa6f3d18a3e3ccd49ced7e783e5b1b
  - path: .planning/milestones/plugin-feature-parity/006-phase-5.md
    sha256: 2ab8b0706a10159d8753ec7141ac2e5e67dd358005ab3c7614d135fd2864d174
  - path: .planning/milestones/plugin-feature-parity/007-phase-6.md
    sha256: 1280b5746994255b14410cba70b42d635a8213c8b671a61f4077122a35baf024
  - path: .planning/milestones/plugin-feature-parity/008-phase-7.md
    sha256: a29d4840be7af047859c4d2d230f26050850a700ea16037e005e6c74aadcab6b
  - path: .planning/milestones/plugin-feature-parity/009-phase-8.md
    sha256: 4afc029826b291252ffbb17547feee4451a86554a2c4fbbe742b1e8a0b5295b5
  - path: .planning/milestones/plugin-feature-parity/010-phase-9.md
    sha256: 1fb9a6dee3fe42bd032f7b9fd24f669d111bd853fd4982ce1804cd694e87b8e3
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/close-sweep.md
    sha256: 2682efe1d7ec24901691c5904c084344254b1eeafa3d113356557f4ca7de979d
  - path: .planning/milestones/plugin-feature-parity/notes/close-ruling.md
    sha256: 25cf811163398ff91e7f2fc9acc8c41a8f281caa57dec1918fbfbbfe5dd53b86
  - path: .planning/milestones/plugin-feature-parity/notes/close-dispositions.md
    sha256: c8e67c3833ae98741dd5924dc8e608b7e43f0b6ec864ec45c3b9b6c1b00e277d
  - path: .planning/milestones/plugin-feature-parity/notes/close-range.txt
    sha256: faa64742d6e0308bccf1deec56c5b154cb69db83337cb5385650bf0d30d7fc1f
  - path: .planning/milestones/plugin-feature-parity/notes/close-repair.md
    sha256: c89e965c00028ca9726f71751ebe0711e5f13eaeeb837efc82998bf04ada12c7
  - path: .planning/milestones/plugin-feature-parity/notes/comparison.md
    sha256: 8f52b016e2eb5ab6f975f48b13c5afb21a629343afcf3e41f15a269fb2ef9a7e
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .planning/milestones/plugin-feature-parity/notes/file-inventory.csv
    sha256: 12705b51a211cd76b55bdcf7100b49dc799f70419f94a9ee6cd7b308c479c8de
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/close-r1/BRIEF.md
    sha256: 676acd7cbc8c04faf45056a86c560014814b4970ac5426f4043aca750033cfef
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/close-r1/brief.json
    sha256: d47b805859aa730da976adc9c00faadca0751c2a46c11e109a85e120285b1320
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/close-r1/review.md
    sha256: 7d9a21c7c08240af2daa1b1ac8862e82bfb1b189ef237a57fa62325f8cfce65d
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/close-r1/run.json
    sha256: 936a80ce3ea588d9b065069bf3a17e28c8d8d1d4295e1fe4f774d352b4514d2a
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/close-r1/FINDINGS.md
    sha256: fc8a35b13d8a8fc9d0803d02477a8ebc258eade435bfdf6a20c94246876c06dc
  - path: devtools/build_plugins.py
    sha256: 9e71fa10e25dc3689f81c0fe0fbddc3ebff1a2bcaf8d3977b8fb82cfcf0db5ca
  - path: devtools/plugin_inventory.json
    sha256: 20a1ba206b01df496c7a1cf157b9b8e524f7b7e46e6d585d90c02e90e8955bbd
  - path: devtools/PLUGIN_VERSION
    sha256: 26e6ebd4b069ddb03df79ec9a299ee4a39c60bf8d34a2b6a3ff059d4f2e21b88
  - path: devtools/plugin_parity.py
    sha256: 1b97bf905e786296abf58655db49aab0e744c1898ba34dbee78ce441fbad1f33
  - path: devtools/ci_local.sh
    sha256: 1bbf20c94158000a7f384323ff5f8c2aa7ecc3e194bdf74dbd7171fa8cc37964
  - path: devtools/release_plugins.py
    sha256: a580c28d690374a6afc1005c7a5cee94479f8d29706d806f2cbfcf0912301323
  - path: .github/workflows/gates.yml
    sha256: 9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 4d98625d6860dfa723794ad6fb70a22ba8c006e5e466d4b9e1d9ee551a26d762
  - path: tests/test_plugin_parity.py
    sha256: 3101516acd64d81a524fa1864b234efdf07adf49e00fed9c4297463bbdc9ef69
  - path: tests/test_ci_local.py
    sha256: 9fa144470fdf63c2904885db3a03c6c80f54e8dad9b9db2dd7dbeb470290d466
  - path: tests/test_release_plugins.py
    sha256: de207e1a82068912ce8c2fb6d598d1ef83d2b72a07e8472ea7d6d54d8f586acf
  - path: CONTRIBUTING.md
    sha256: ed36ce2d8b278dee23233be6599ba48bbaa330ae114363cca3db120de51404f2
  - path: .devtools/project.md
    sha256: 3e95c740006fba2940bc7ee5daa4744d3cee355565032ea95a0148b36ed2f241
  - path: .devtools/components/COMPONENTS.md
    sha256: 97483c84b0b9043ccacb3bad900d666c658b6fa6a012155570a3b5c3863542ce
  - path: .devtools/reach-evidence.json
    sha256: 865c275a5c4ff03c852ba2a574a864e66b1e3c0c27a80ff7df9ceb9522c36506
  - path: .planning/milestones/plugin-feature-parity/notes/phase-1-ruling.md
    sha256: 0f6efcbb7a58841d5a9ce34ff4778eadc72276dce1817849e9f6593861780071
  - path: .planning/milestones/plugin-feature-parity/notes/phase-2-ruling.md
    sha256: ffbe8e97174b1d685007487aa34af911c8b9e9a2506e83f2dca6120b5e13cd60
  - path: .planning/milestones/plugin-feature-parity/notes/phase-3-ruling.md
    sha256: 6fca71f41861e8ef24384b41bb9dfe0b7ffe4616c957a2c91aed5bbb33de5adc
  - path: .planning/milestones/plugin-feature-parity/notes/phase-4-ruling.md
    sha256: 2a85619b2cc060256e40ea9ccd77a82e8a3c390e90da2fe088d8bb8cad5dc1a9
  - path: .planning/milestones/plugin-feature-parity/notes/phase-5-ruling.md
    sha256: 505c957434926af74e105fff9051ac50b75101f7baf34c7c93703ab9b7d1d99f
  - path: .planning/milestones/plugin-feature-parity/notes/phase-6-ruling.md
    sha256: 1d424b844b3b5b2721a13f42f82052cba487d38cdc4414cea1c15624ada8a078
  - path: .planning/milestones/plugin-feature-parity/notes/phase-7-ruling.md
    sha256: d845a8d7739fed63808ea8d5485fc3856f95bdb9ac37de50c31af255eac48f45
  - path: .planning/milestones/plugin-feature-parity/notes/phase-8-ruling.md
    sha256: f15ec063050111d37c1301a2b282fd8fbc5bf27c962c3f7fc5940c400c0be799
  - path: .planning/milestones/plugin-feature-parity/notes/phase-9-ruling.md
    sha256: 99b88d450df8dd107931abdc4ee4ec9c271709d2c927efa933fc2ab5594bd386
---

# Claim

All nine phases are recorded. The offline delivery and behavior gates exited 0 for both providers after close hardening. The [ruling](notes/close-ruling.md) closes plugin-feature-parity locally under the owner’s auto=true delegation.

## Review and evidence

The [independent close review](notes/reviews/close-r1/review.md) approved f2398ec6 with no blocking finding. The [ledger](notes/reviews/close-r1/FINDINGS.md) covers the five reproduced observations. The later hardening commit 6e242f44 has no second independent review. The phase and plan verdicts, carryovers, comparison and named residual owners are in [close dispositions](notes/close-dispositions.md). Status exited 1 because later changes lack a current review opinion. The release status command uses exit 1 to signal unreleased changes. Dry run exited 0.

## Gate output (verbatim)

The first gate group covers c888d6d3. The final group covers 4593f20b. P is the released dvtm 0.1.96 installation. CT and RT are its coders_tool.py and review_tool.py. N points to the milestone notes. D is a private temporary root. HOME, TEMP and PRIVATE replace local paths. The [range transcript](notes/close-range.txt) is separate. Review status lines summarize the coverage reports. Capture lines quote the supervisor. The independent history check reads each citation from the introducing commit and enumerates paths through git ls-tree.

    $ git merge-base --is-ancestor b868fec5302b09b28fb86f7f4a1c5caff0f74604 HEAD && git rev-parse HEAD && git merge-base origin/main HEAD
    c888d6d3364758905b75219601f2bae0a1d8a64d
    166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408
    exit 0

    $ uv run --no-project --python 3.14 python -I -S -B devtools/plugin_parity.py
    WARN `--no-project` was provided, but no project was found
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408
    exit 0

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py status
    WARN `--no-project` was provided, but no project was found
    version in the tree: 0.2.14
    released: 0.2.0 (plugins-v0.2.0)
    227 plugin file(s) changed since plugins-v0.2.0
    0.2.14 is ready: after the merge, run `release_plugins.py tag` on main
    exit 1

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py tag --dry-run --any-branch
    WARN `--no-project` was provided, but no project was found
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408
    would tag plugins-v0.2.14 at c888d6d3:

    dvt plugins 0.2.14

    - fix(phase-8): preserve legacy ownership and pin prior delivery hashes (66765593)
    - feat(phase-8): preserve workflow and history across explicit provider changes (7c6f8a59)
    - fix(phase-7): verify historical evidence and support forward recovery (8aca9496)
    - feat(phase-7): verify native review and completion evidence in both plugins (cccd7ed6)
    - fix(phase-6): Preserve reviewed candidates and admission through recovery (8cb3e787)
    - feat(phase-6): Admit and verify execution waves for milestone units (2194087f)
    - fix(phase-5): Bind executed acceptance evidence to committed inputs (90b43f28)
    - feat(phase-5): Bind acceptance cases and locks to approved units (77f4974c)
    - fix(phase-4): Verify original approvals and native record history (d82a4cab)
    - feat(phase-4): Check native milestone progress in both plugins (f37f20ef)
    - fix(phase-3): Keep route ownership through opt-out and recovery (9e95cd50)
    - feat(phase-3): Route either workflow from either plugin (c9434811)
    - fix(phase-2): Guard direct entry and preserve project settings (0b7cdd89)
    - feat(phase-2): Ship one catalog under both plugin names (b868fec5)
    - fix(phase-1): Verify migration history and bootstrap checks (538e435a)
    - feat(phase-1): Guard both plugin inventories before writes (1eab0828)
    exit 0

    $ git status --porcelain && git tag --list 'plugins-v0.2*'
    plugins-v0.2.0
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ python3.13 "$CT" check --base origin/main
    check: 19 commit(s) checked after origin/main, 0 refused
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require
    WARN `--no-project` was provided, but no project was found
    listed_present_or_waived: fails example judged
    listed_present_or_waived: passes example judged
    folder_count_matches: fails example judged
    folder_count_matches: passes example judged
    waiver_names_listed: fails example judged
    waiver_names_listed: passes example judged
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require
    WARN `--no-project` was provided, but no project was found
    module_search: fails example judged
    module_search: passes example judged
    growth_search: fails example judged
    growth_search: passes example judged
    prior_search_for_addition: fails example judged
    prior_search_for_addition: passes example judged
    added_assignment: fails example judged
    added_assignment: passes example judged
    grown_assignment: fails example judged
    grown_assignment: passes example judged
    brief_names_decision: fails example judged
    brief_names_decision: passes example judged
    brief_search: fails example judged
    brief_search: passes example judged
    brief_files: fails example judged
    brief_files: passes example judged
    cited_receipt_exists: fails example judged
    cited_receipt_exists: passes example judged
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require
    WARN `--no-project` was provided, but no project was found
    prove_trial_home: fails example judged
    prove_trial_home: passes example judged
    prove_trial_log: fails example judged
    prove_trial_log: passes example judged
    trial_rerunnable: fails example judged
    trial_rerunnable: passes example judged
    trial_folder_in_home: fails example judged
    trial_folder_in_home: passes example judged
    experiment_registered: fails example judged
    experiment_registered: passes example judged
    paid_trial_authorized: fails example judged
    paid_trial_authorized: passes example judged
    trial_branch_registered: fails example judged
    trial_branch_registered: passes example judged
    open_trial_branch: fails example judged
    open_trial_branch: passes example judged
    closed_trial_closable: fails example judged
    closed_trial_closable: passes example judged
    closed_trial_digest: fails example judged
    closed_trial_digest: passes example judged
    kept_trial_answered: fails example judged
    kept_trial_answered: passes example judged
    method_trial_registered: fails example judged
    method_trial_registered: passes example judged
    method_held_trial: fails example judged
    method_held_trial: passes example judged
    method_evidence_in_home: fails example judged
    method_evidence_in_home: passes example judged
    rehearsal_receipt: fails example judged
    rehearsal_receipt: passes example judged
    launch_step_authorized: fails example judged
    launch_step_authorized: passes example judged
    rehearsal_request: fails example judged
    rehearsal_request: passes example judged
    rehearsal_digest: fails example judged
    rehearsal_digest: passes example judged
    rehearsal_mode: fails example judged
    rehearsal_mode: passes example judged
    rehearsal_assets: fails example judged
    rehearsal_assets: passes example judged
    rehearsal_matching_receipt: fails example judged
    rehearsal_matching_receipt: passes example judged
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require
    WARN `--no-project` was provided, but no project was found
    phase_work_branch_registered: fails example judged
    phase_work_branch_registered: passes example judged
    exit 0

    $ uv run --no-project --python 3.11 python "$D/trusted/skills/commit-checks/scripts/check.py" --range origin/main..HEAD
    See notes/close-range.txt for the 55-commit output.
    exit 0

    $ python3.13 "$RT" status "$N/reviews" --format json
    10 completed reviews. 341 reviewed paths, 132 unreviewed.
    exit 1

    $ python3.13 "$RT" run "$N/reviews/close-r1" --reviewer claude --wait
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py -k parity_wiring_reviewed_workflow --tb=short
    WARN `--no-project` was provided, but no project was found
    FFFF                                                                     [100%]
    =================================== FAILURES ===================================
    _________________ test_parity_wiring_reviewed_workflow[needs] __________________
    tests/test_ci_local.py:241: in test_parity_wiring_reviewed_workflow
        with pytest.raises(ValueError, match="unreviewed PR workflow"):
    E   Failed: DID NOT RAISE ValueError
    _____________ test_parity_wiring_reviewed_workflow[workflow-shell] _____________
    tests/test_ci_local.py:241: in test_parity_wiring_reviewed_workflow
        with pytest.raises(ValueError, match="unreviewed PR workflow"):
    E   Failed: DID NOT RAISE ValueError
    _______________ test_parity_wiring_reviewed_workflow[job-shell] ________________
    tests/test_ci_local.py:241: in test_parity_wiring_reviewed_workflow
        with pytest.raises(ValueError, match="unreviewed PR workflow"):
    E   Failed: DID NOT RAISE ValueError
    _______________ test_parity_wiring_reviewed_workflow[overwrite] ________________
    tests/test_ci_local.py:241: in test_parity_wiring_reviewed_workflow
        with pytest.raises(ValueError, match="unreviewed PR workflow"):
    E   Failed: DID NOT RAISE ValueError
    =========================== short test summary info ============================
    FAILED tests/test_ci_local.py::test_parity_wiring_reviewed_workflow[needs] - ...
    FAILED tests/test_ci_local.py::test_parity_wiring_reviewed_workflow[workflow-shell]
    FAILED tests/test_ci_local.py::test_parity_wiring_reviewed_workflow[job-shell]
    FAILED tests/test_ci_local.py::test_parity_wiring_reviewed_workflow[overwrite]
    4 failed, 28 deselected in 0.17s
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 21 observed usage row(s).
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base f2398ec6f938f6ec2f8c67da41b7b75ead7def14 --strict --index-only
    capability: devtools/plugin_parity.py:catalog matches components.index / skills/components/scripts/components_index.py:facts (catalog, list, load). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against f2398ec6f938f6ec2f8c67da41b7b75ead7def14 (f2398ec): 9 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-9/reach-start.json" --summary
    enforced cumulative: 175 obligations, 0 missing
    enforced local: 2 obligations, 0 missing
    exit 0

    $ TMPDIR="$D/temp" uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 -q tests/test_ci_local.py tests/test_plugin_parity.py tests/test_release_plugins.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 46%]
    ...............................................................F........ [ 93%]
    ..........                                                               [100%]
    =================================== FAILURES ===================================
    _____________ test_parity_release_migration[deletion-False-False] ______________
    [gw0] darwin -- Python 3.11.15 HOME/.cache/uv/builds-v0/.tmpWzEQni/bin/python

    tmp_path = PosixPath('PRIVATE/temp/pytest-of-nikolaosvasiloglou/pytest-3/popen-gw0/test_parity_release_migration_2')
    case = 'deletion', merged = False, tagged = False

        @pytest.mark.parametrize("case, merged, tagged", [
            ("successor", False, True), ("successor", True, True), ("successor", True, False),
            ("fake", False, True), ("squash", True, True), ("deletion", False, False),
        ])
        def test_parity_release_migration(tmp_path, case, merged, tagged):
            from test_plugins import migration_history, run

    >       root, _, _ = migration_history(tmp_path, case)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    tests/test_release_plugins.py:457:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    tests/test_plugins.py:769: in migration_history
        root, base = parity_history(tmp_path)
                     ^^^^^^^^^^^^^^^^^^^^^^^^
    tests/test_plugins.py:637: in parity_history
        git(root, "checkout", "-q", "--detach", RELEASE)
    tests/test_release_plugins.py:105: in git
        return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout.strip()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    input = None, capture_output = True, timeout = None, check = True
    popenargs = (['git', 'checkout', '-q', '--detach', '166725738f8ccb14381760555aeb06475b8f4da9'],)
    kwargs = {'cwd': PosixPath('PRIVATE/temp/pytest-of-nikolaosvasiloglou/pytest-3/popen-gw0/test_parity_release_migration_2/head'), 'text': True, 'stdout': -1, 'stderr': -1}

        def run(*popenargs,
                input=None, capture_output=False, timeout=None, check=False, **kwargs):
            """Run command with arguments and return a CompletedProcess instance.

            The returned instance will have attributes args, returncode, stdout and
            stderr. By default, stdout and stderr are not captured, and those attributes
            will be None. Pass stdout=PIPE and/or stderr=PIPE in order to capture them,
            or pass capture_output=True to capture both.

            If check is True and the exit code was non-zero, it raises a
            CalledProcessError. The CalledProcessError object will have the return code
            in the returncode attribute, and output & stderr attributes if those streams
            were captured.

            If timeout is given, and the process takes too long, a TimeoutExpired
            exception will be raised.

            There is an optional argument "input", allowing you to
            pass bytes or a string to the subprocess's stdin.  If you use this argument
            you may not also use the Popen constructor's "stdin" argument, as
            it will be used internally.

            By default, all communication is in bytes, and therefore any "input" should
            be bytes, and the stdout and stderr will be bytes. If in text mode, any
            "input" should be a string, and stdout and stderr will be strings decoded
            according to locale encoding, or by "encoding" if set. Text mode is
            triggered by setting any of text, encoding, errors or universal_newlines.

            The other arguments are the same as for the Popen constructor.
            """
            if input is not None:
                if kwargs.get('stdin') is not None:
                    raise ValueError('stdin and input arguments may not both be used.')
                kwargs['stdin'] = PIPE

            if capture_output:
                if kwargs.get('stdout') is not None or kwargs.get('stderr') is not None:
                    raise ValueError('stdout and stderr arguments may not be used '
                                     'with capture_output.')
                kwargs['stdout'] = PIPE
                kwargs['stderr'] = PIPE

            with Popen(*popenargs, **kwargs) as process:
                try:
                    stdout, stderr = process.communicate(input, timeout=timeout)
                except TimeoutExpired as exc:
                    process.kill()
                    if _mswindows:
                        # Windows accumulates the output in a single blocking
                        # read() call run on child threads, with the timeout
                        # being done in a join() on those threads.  communicate()
                        # _after_ kill() is required to collect that and add it
                        # to the exception.
                        exc.stdout, exc.stderr = process.communicate()
                    else:
                        # POSIX _communicate already populated the output so
                        # far into the TimeoutExpired exception.
                        process.wait()
                    raise
                except:  # Including KeyboardInterrupt, communicate handled that.
                    process.kill()
                    # We don't call process.wait() as .__exit__ does that for us.
                    raise
                retcode = process.poll()
                if check and retcode:
    >               raise CalledProcessError(retcode, process.args,
                                             output=stdout, stderr=stderr)
    E               subprocess.CalledProcessError: Command '['git', 'checkout', '-q', '--detach', '166725738f8ccb14381760555aeb06475b8f4da9']' returned non-zero exit status 128.
    E               fatal: Cannot switch branch to a non-commit '166725738f8ccb14381760555aeb06475b8f4da9'

    ../../../../.local/share/uv/python/cpython-3.11.15-macos-aarch64-none/lib/python3.11/subprocess.py:571: CalledProcessError
    =========================== short test summary info ============================
    FAILED tests/test_release_plugins.py::test_parity_release_migration[deletion-False-False]
    1 failed, 153 passed in 261.32s (0:04:21)
    exit 1

    $ TMPDIR="$D/temp" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py -k 'test_parity_release_migration or test_parity_behavior_before_tag'
    WARN `--no-project` was provided, but no project was found
    ..................                                                       [100%]
    18 passed, 21 deselected in 95.82s (0:01:35)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 25.53s
    exit 0

    $ python3.13 "$RT" status "$N/reviews/close-r1"
    See notes/reviews/close-r1/FINDINGS.md for the five dispositions.
    exit 1

    $ python3.13 "$RT" status "$N/reviews" --format json
    11 completed reviews. 364 reviewed paths, 130 unreviewed.
    exit 1

    $ git merge-base --is-ancestor b868fec5302b09b28fb86f7f4a1c5caff0f74604 HEAD && git rev-parse HEAD && git merge-base origin/main HEAD
    4593f20b1e264a169ed562daf41b4819c0ce569f
    166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2ae939d2b758ef4c14ebb850d4fd5182db8e7c0ab82836ac58c0647ead5dd36b
    exit 0

    $ uv run --no-project --python 3.14 python -I -S -B devtools/plugin_parity.py
    WARN `--no-project` was provided, but no project was found
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2ae939d2b758ef4c14ebb850d4fd5182db8e7c0ab82836ac58c0647ead5dd36b
    exit 0

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py status
    WARN `--no-project` was provided, but no project was found
    version in the tree: 0.2.14
    released: 0.2.0 (plugins-v0.2.0)
    227 plugin file(s) changed since plugins-v0.2.0
    0.2.14 is ready: after the merge, run `release_plugins.py tag` on main
    exit 1

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py tag --dry-run --any-branch
    WARN `--no-project` was provided, but no project was found
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=2ae939d2b758ef4c14ebb850d4fd5182db8e7c0ab82836ac58c0647ead5dd36b
    would tag plugins-v0.2.14 at 4593f20b:

    dvt plugins 0.2.14

    - fix(phase-8): preserve legacy ownership and pin prior delivery hashes (66765593)
    - feat(phase-8): preserve workflow and history across explicit provider changes (7c6f8a59)
    - fix(phase-7): verify historical evidence and support forward recovery (8aca9496)
    - feat(phase-7): verify native review and completion evidence in both plugins (cccd7ed6)
    - fix(phase-6): Preserve reviewed candidates and admission through recovery (8cb3e787)
    - feat(phase-6): Admit and verify execution waves for milestone units (2194087f)
    - fix(phase-5): Bind executed acceptance evidence to committed inputs (90b43f28)
    - feat(phase-5): Bind acceptance cases and locks to approved units (77f4974c)
    - fix(phase-4): Verify original approvals and native record history (d82a4cab)
    - feat(phase-4): Check native milestone progress in both plugins (f37f20ef)
    - fix(phase-3): Keep route ownership through opt-out and recovery (9e95cd50)
    - feat(phase-3): Route either workflow from either plugin (c9434811)
    - fix(phase-2): Guard direct entry and preserve project settings (0b7cdd89)
    - feat(phase-2): Ship one catalog under both plugin names (b868fec5)
    - fix(phase-1): Verify migration history and bootstrap checks (538e435a)
    - feat(phase-1): Guard both plugin inventories before writes (1eab0828)
    exit 0

    $ git status --porcelain && git tag --list 'plugins-v0.2*'
    plugins-v0.2.0
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ python3.13 "$CT" check --base origin/main
    check: 20 commit(s) checked after origin/main, 0 refused
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    WARN `--no-project` was provided, but no project was found
    capability: devtools/build_plugins.py:source_errors matches sync.copies / devtools/sync.py:resolve_source (error, file, source). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:check_description matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_reuse_fields (check, field, new). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:header_scalar matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:scalar (comment, quote, scalar, trailing). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_fields matches components.index / skills/components/scripts/components_index.py:entry_commits (field, read, without). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:skill_parts matches plugins.build / devtools/build_plugins.py:note (note, read, skill). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:reject_tracked_caches matches sync.copies / devtools/sync.py:walk_project (cache, file, tracked, tree). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:git_packages matches sync.copies / devtools/sync.py:read_commit (archive, git, read). Record reuse/adapt/reject.
    capability: devtools/build_plugins.py:migration_floor matches components.index / skills/components/scripts/components_index.py:run_graph (code, first, run). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:catalog matches components.index / skills/components/scripts/components_index.py:facts (catalog, list, load). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:worker matches handoff.notes / skills/dev-handoff/scripts/handoff.py:carry (checkout, copy, path, run). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_floor matches plugins.release / devtools/release_plugins.py:changed_since (release, tree, working). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_exports matches components.index / skills/components/scripts/components_index.py:git (check, git, run). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:release_build matches plugins.release / devtools/release_plugins.py:changed_since (file, release, version). Record reuse/adapt/reject.
    capability: skills/commit-checks/scripts/check.py:locations matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:plan_index_settings (location, plugin, setting). Record reuse/adapt/reject.
    capability: skills/commit-checks/scripts/reach_adopt.py:prepare matches components.index / skills/components/scripts/components_index.py:resolve_loads (checkout, file, index). Record reuse/adapt/reject.
    capability: skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls matches components.ontology / skills/components/scripts/ontology_snapshot.py:selected_checkout (checkout, index, selected). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:load_settings matches components.index / skills/components/scripts/components_index.py:run_loads (file, load, run, script, setting). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:review_diff matches components.index / skills/components/scripts/components_index.py:git_paths (byte, git, text). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:git_links matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:dedup_entry (git, link, submodule, target). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:split_diff matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:header_paths (diff, git, header, line, path). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:review_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (brief, packet, review). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:panel_caller_packet (brief, caller, packet, panel). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:panel_gate_evidence matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_admitted_plans (admitted, current, evidence). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:panel_caller_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (brief, caller, packet, panel). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:check_ledger matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_rule_decs (check, file, git). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.pool matches components.index / skills/components/scripts/components_index.py:base_snapshot (override, path, resolve). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.inputs matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, bind, commit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.project_checks matches components.rules / skills/components/scripts/rules_check.py:index_script (index, project, script). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.review matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (answer, brief, review). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:safe matches sync.copies / devtools/sync.py:ignored_by_git (git, path, repository). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Checkout.history matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (file, follow, history). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Checkout.crlf_checkout matches commits.install / skills/commit-checks/scripts/install.py:readiness_report (git, running, without). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:scalar matches migrate.from_gsd / devtools/from_gsd.py:gsd_entries (json, read, string). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_header matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:parse_plan (block, list, parse). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_fields matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (md, phase, recognize). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.tests matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:tool_env (git, helper, run). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.decision_row matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (decision, lock, re, row). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.inventory matches components.index / skills/components/scripts/components_index.py:resolve_base (base, merge, order). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.original matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (but, byte, require). Record reuse/adapt/reject.search rules: no new findings

    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:materialize matches sync.copies / devtools/sync.py:walk_project (checkout, copy, regular). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:interpreter_libraries matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:remove_rows (keep, order, without). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:check_reports matches components.rules / skills/components/scripts/rules_check.py:judge (against, check, report). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:snapshot matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:rehearsal_snapshot (git, including, mode, snapshot). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:check_live matches components.index / skills/components/scripts/components_index.py:changed (check, file, index). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.frozen_files matches sync.copies / devtools/sync.py:walk_project (data, file, project). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.history matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (dec, history, lock, new). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:fixture_files matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_scope (declared, file, fixture). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:branch_facts matches components.index / skills/components/scripts/components_index.py:resolve_base (base, branch, commit, local). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:scan_branch_paths matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_scope (branch, path, planning, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:phase_safety_contracts matches commits.install / skills/commit-checks/scripts/install.py:report_hook (contract, entry, phase). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:phase_reach_evidence matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:measure (entry, phase, reach). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:cmd_evidence_check matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, cmd, evidence). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_verification.py:Verification.policy_checks matches components.ontology / skills/components/scripts/ontology_admission.py:verify (committed, policy, start). Record reuse/adapt/reject.
    capability: skills/phase/pytest/phase_selection.py:pytest_ignore_collect matches sync.copies / devtools/sync.py:walk_project (ignore, keep, run). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/hook_setup.py:plan matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (ordinary, plan, receipt). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:provider_settings matches components.index / skills/components/scripts/components_index.py:run_loads (nothing, read, say, setting). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:header_scalar matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:scalar (comment, quote, scalar). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:routing_fields matches components.index / skills/components/scripts/components_index.py:entry_commits (entry, field, read). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:check_plugin_skill matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (another, cannot, entry). Record reuse/adapt/reject.
    capability: skills/workflow-routing/scripts/setup.py:remember_inputs matches sync.copies / devtools/sync.py:open_source (keep, read, remember). Record reuse/adapt/reject.
    changed against origin/main (1667257): 559 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$D/verify-history.py"
    001-plan.md 10decd40 8 citations verified
    002-phase-1.md bdece9da 48 citations verified
    003-phase-2.md 1d41164f 63 citations verified
    004-phase-3.md 9eae0ed7 50 citations verified
    005-phase-4.md be85f789 42 citations verified
    006-phase-5.md 0c2bbf7e 43 citations verified
    007-phase-6.md d421fc3a 53 citations verified
    008-phase-7.md 1997b87f 56 citations verified
    009-phase-8.md 300ca411 46 citations verified
    010-phase-9.md c888d6d3 49 citations verified
    37 local release tags plus planning, integration and migration snapshots, zero dropped paths
    plugins-v0.1.96 files 104 63 P-only 46 M-only 5 skill counts 12 13
    34a21502 files 111 68 P-only 49 M-only 6 skill counts 14 14
    origin/main files 111 68 P-only 49 M-only 6 skill counts 14 14
    b868fec5 files 168 168 P-only 0 M-only 0 skill counts 18 18
    HEAD files 176 176 P-only 0 M-only 0 skill counts 18 18
    local version 0.2.14
    exit 0

    $ uv run --no-project --python 3.11 python "$D/trusted/skills/commit-checks/scripts/check.py" --range c888d6d3..HEAD
    WARN `--no-project` was provided, but no project was found
    cumulative reachability: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I PRIVATE/trusted/skills/commit-checks/scripts/reach_gate.py pr --target c888d6d3364758905b75219601f2bae0a1d8a64d --head 4593f20b1e264a169ed562daf41b4819c0ce569f --summary
    enforced cumulative: 0 obligations, 0 missing
    cumulative reachability exited 0
    checking f2398ec6f938f6ec2f8c67da41b7b75ead7def14
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base c888d6d3364758905b75219601f2bae0a1d8a64d --strict --index-only
    changed against c888d6d3364758905b75219601f2bae0a1d8a64d (c888d6d): 2 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --range c888d6d3364758905b75219601f2bae0a1d8a64d..f2398ec6f938f6ec2f8c67da41b7b75ead7def14
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    checking 6e242f4483353887477339f4cb09abf57c6ec228
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base f2398ec6f938f6ec2f8c67da41b7b75ead7def14 --strict --index-only
    capability: devtools/plugin_parity.py:catalog matches components.index / skills/components/scripts/components_index.py:facts (catalog, list, load). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against f2398ec6f938f6ec2f8c67da41b7b75ead7def14 (f2398ec): 9 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --range f2398ec6f938f6ec2f8c67da41b7b75ead7def14..6e242f4483353887477339f4cb09abf57c6ec228
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    checking 0b93d5bd46b31e98b1c5bfca6201154fe52045ab
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 6e242f4483353887477339f4cb09abf57c6ec228 --strict --index-only
    changed against 6e242f4483353887477339f4cb09abf57c6ec228 (6e242f4): 4 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --range 6e242f4483353887477339f4cb09abf57c6ec228..0b93d5bd46b31e98b1c5bfca6201154fe52045ab
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    checking 4593f20b1e264a169ed562daf41b4819c0ce569f
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 0b93d5bd46b31e98b1c5bfca6201154fe52045ab --strict --index-only
    changed against 0b93d5bd46b31e98b1c5bfca6201154fe52045ab (0b93d5b): 5 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --range 0b93d5bd46b31e98b1c5bfca6201154fe52045ab..4593f20b1e264a169ed562daf41b4819c0ce569f
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    exit 0

    $ ruling: delegated (auto=true) approved .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md sha256 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
    # Delegated close ruling · December 13, 2026

    Under the owner’s /dvt:process-milestone auto=true delegation for plugin-feature-parity and the approved scope recorded in notes/auto-intake.md, I approve local close of all nine phases. This is delegated approval, not a personal owner ruling. The original personal plan approval remains in 001-plan.md.

    The approved plan SHA-256 is 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a. Accept the candidate at 4593f20b1e264a169ed562daf41b4819c0ce569f, the original sweep 2682efe1d7ec24901691c5904c084344254b1eeafa3d113356557f4ca7de979d, the additional dispositions c8e67c3833ae98741dd5924dc8e608b7e43f0b6ec864ec45c3b9b6c1b00e277d and the close ledger fc8a35b13d8a8fc9d0803d02477a8ebc258eade435bfdf6a20c94246876c06dc. No plan changes are required.

    The close reviewer approved the earlier evidence and found no blocking defect. The later hardening is covered by measured implementation, targeted refusals, paired behavior, range checks and release dry run. Accept the single-round review limitation and the assigned residuals. No external action, platform acceptance, publication or new paid authority follows from this ruling.
    exit n/a -- ruling

## Boundary

This is local completion. No push, hosted CI run, live client qualification, actual tag, publication or merge was performed. The release command was exercised without writes in this repository. Only disposable release tests used test refs. CI still owns the full matrix on main. The project rule and phase branch checker skips are explicit in the logs. Existing owner permissions, workflow defaults and planning formats remain distinct.

The initial parallel close selection exited 1 on a disposable Git checkout before one assertion. All 18 migration and release-preflight cases, including that case, exited 0 in isolation. The [residuals and owners](notes/close-dispositions.md) describe platform, historical evidence, private usage and single-round review limits. No further external review is authorized under this intake.

## Open-questions sweep

The [sweep](notes/close-sweep.md) covers 001-plan and 002–010, one row per originating record. The [supplement](notes/close-dispositions.md) covers every inherited source, shared-skill row and capability. Adopt both with the following clarification to row 010. The first dry run established success only. The fresh mutation and release checks above establish refusal on the repaired candidate. The maintainer retains all listed integration and release decisions.

## Open questions

No open local blocker. The owner retains the deferred native Claude slots and any additional paid acceptance or review. The maintainer retains pre-merge review of changed bytes and the hosted matrix.

## Refuted premises

Checking the text of one required PR step left other ways to disable it. The [close review](notes/reviews/close-r1/review.md) identified changed prerequisites, shell defaults and earlier commands. The original checker accepted four mutations. The updated gate also requires the exact reviewed workflow digest. The review and repair files are bound by the hashes above.

## Refactoring review

Executed in records 002–010. The [sweep](notes/close-sweep.md) confirms no deferred structural work. Reuse the existing preflight and diagnostics for the close hardening. No new framework or outstanding refactor.
