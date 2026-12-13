---
milestone: plugin-feature-parity
station: "phase-7"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-7
date: 2026-12-13
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_usage_capture.py tests/test_python_safety_workflow.py tests/test_plugins.py tests/test_tools.py tests/test_toolchain.py -k 'verified_native or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short"
    exit: 1
    output: "17 failed, 3 passed, 949 deselected in 10.51s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 1
    output: "1 failed, 9 passed in 7.16s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 -q tests/test_review_tool.py tests/test_tools.py -k 'verified_native and (forward_retry or raw_patch or declarations or private_log or product_links or public_replay or repair_history or review_policy_introduction or record_blocks or collection_aliases or roadmap_historical_findings)' --tb=short"
    exit: 1
    output: "40 failed in 36.49s"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-7-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-7-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1: phase review by claude (claude-fable-5-2), done, 10 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 183 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 11 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 116 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "195 passed in 95.73s (0:01:35)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 7 -q tests/test_tools.py"
    exit: 0
    output: "612 passed, 3 skipped in 758.49s (0:12:38)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_usage_capture.py tests/test_python_safety_workflow.py"
    exit: 0
    output: "170 passed, 1 skipped in 553.00s (0:09:12)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 38.69s"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-7/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 20 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "195 passed in 104.26s (0:01:44)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 7 -q tests/test_tools.py"
    exit: 0
    output: "622 passed, 3 skipped in 792.90s (0:13:12)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_usage_capture.py tests/test_python_safety_workflow.py"
    exit: 0
    output: "203 passed, 1 skipped in 847.30s (0:14:07)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 12.31s"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-7/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 71 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base d421fc3a --strict"
    exit: 0
    output: "changed against d421fc3a (d421fc3): 95 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base d421fc3a --pending \"$D/p7.msg\""
    exit: 0
    output: "check: 2 commit(s) checked after d421fc3a, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/007-phase-6.md
    sha256: 1280b5746994255b14410cba70b42d635a8213c8b671a61f4077122a35baf024
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .devtools/components/COMPONENTS.md
    sha256: 041aeaa4c683bc206be7b348de7e175f8a6ea2f8c453259d4d6df4fdbb711828
  - path: .devtools/components/decisions/11de6feb63c1424b87f89ca4a2b18d80.json
    sha256: 6de3d36c7113168d74268deede63a8550b9a62cb284ff4be89041b8671529c64
  - path: .devtools/components/decisions/59a7b6e587eb4ca4a92f84f3023245ce.json
    sha256: c0a8b8f4d0a5bd2522ec3f3ce2a355bea9aa68a72739f4f6976d7bfa9b4040ab
  - path: .devtools/components/decisions/9f5ace618f3d415b89a050eda49e7e06.json
    sha256: 3273734eae70c7a9566b9e9561715ec97c17ec6a230a4d5e80f8cb7e064d03d8
  - path: .devtools/components/decisions/bc4c9a4e0d224905aa0f5aa0e9fecf57.json
    sha256: 77bfe2be5644642bf20b76bc5db43d8f4590c5497ed2ad5be43b1868cf27350f
  - path: .devtools/components/graph.md
    sha256: 4d59e27ec3da2a8974758e68735fc83be4283441c72e657fa6b38c82a5f20e5c
  - path: .devtools/components/modules/skills.md
    sha256: 9db060094c7432f9b3f9a961f039c24c5ef6ef2c97aa9f3694c01fcc6ca68b52
  - path: .devtools/components/receipts/21b79425ed0b4360929828f5bc249dba.json
    sha256: 5836b7556175332eb46845b99e20a796f2626b2b35fbae475e2de83c6a97fb91
  - path: .devtools/components/receipts/638fbcb84a1849f4902b7de348384d5a.json
    sha256: 80b09721388ce13957a897215a2a91387a3a0de8ab3944573eb1306e555a8504
  - path: .devtools/components/receipts/90019a5ae304433caf894e48a9b5a66c.json
    sha256: 04a25f94ca21f4be67cdc4d98d466c3a7972587f5274f276cc3c4476f427aeb9
  - path: .devtools/components/receipts/a4a8fac2801d44b183682378a2629c42.json
    sha256: 2f4a02ebbe4ab2f0cbcc9454e34313382b6d9e938889cd597c9bfa5f924625b5
  - path: .devtools/components/receipts/a56876109b6d4fe4b8a2501f2d663fc7.json
    sha256: 82380ee658901eeb6a69265b1f4b06f9fd9ab699c8dac1af3e66f48f847236dd
  - path: .devtools/components/receipts/aadc26c2393e47bf8486677c7f7f6b59.json
    sha256: a6b7fc155cec9f29abf3aa3850afa88187f1a06591802dfa189eec32da567d59
  - path: .devtools/components/receipts/b019c6ead2bb4c4185c3c232955ad3c6.json
    sha256: b39dc945c55931d6014b3ee8d2b18f91e5c7b0c93de0199bdd2ca803708d5a44
  - path: .devtools/components/receipts/b446ce95e66943c0b7ce5769df83f4ba.json
    sha256: 5c7e5bfd0ba29a7a762a08187a8d7f2abc82e3b5601467a82e58e47ca83078d0
  - path: .devtools/reach-evidence.json
    sha256: db80474ffaf43d2df4551b15d3c54486b67c9a52a07bc86cdd6dbfbb7238e3bf
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: 97de09324f8e7e00e7670d37239d56d56845942c854990f0d811c53ee85dc364
  - path: .planning/milestones/plugin-feature-parity/notes/phase-7-ruling.md
    sha256: d845a8d7739fed63808ea8d5485fc3856f95bdb9ac37de50c31af255eac48f45
  - path: .planning/milestones/plugin-feature-parity/notes/phase-7-spec.md
    sha256: f935a86b2286c4e0747a20c7d4c16520c2b8baf1058ea8b1c333933ac557046d
  - path: .planning/milestones/plugin-feature-parity/notes/phase-7/component-review.md
    sha256: a6c18f9e390615550183ca64e0bd1541b6c563511e1c818c6eb489ac22da4ed3
  - path: .planning/milestones/plugin-feature-parity/notes/phase-7/initial-tests.md
    sha256: cf1094ea5697ca6d479938eb554f1d7ec7a3aeb9c35a2a840811ca3aebbc34a0
  - path: .planning/milestones/plugin-feature-parity/notes/phase-7/reach-start.json
    sha256: 7d0eb74c180af08213548e9abd52a492c975aa5615c5ae668ff95f3847996b90
  - path: .planning/milestones/plugin-feature-parity/notes/phase-7/readiness-initial.json
    sha256: dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1/BRIEF.md
    sha256: ee1e8e48baaefd8272ec18804467794eaa23378d914aa73fef9b8d6ed6971288
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1/FINDINGS.md
    sha256: 4e2eb4f810c8254ae9366ddf0b4c1eae6d901ea204247c2e4f47e5314e3a8f1c
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1/brief.json
    sha256: e569a1a332034369608521c5852f1d1db4c917042412060a6cc7d3cd78f8d2b1
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1/diff.patch
    sha256: cb6b88b0b552b52d4a462920c12b05a55f83c191837422ae86f488a87b1215dd
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1/review.md
    sha256: 5a67acfe731e614720af6a8c2cb202a9bdf4b45da7349808ad0fb602c96600bf
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1/run.json
    sha256: 56e475eef9fa6b2959535059626a9fb4772dfe004cce8ce2ba02f00c4ca72f2d
  - path: devtools/PLUGIN_VERSION
    sha256: b1d246bf58dfe9d621c372fbca4fdda71a56ddd79c641b9e3b7dde08ca4d7512
  - path: devtools/plugin_inventory.json
    sha256: 20a1ba206b01df496c7a1cf157b9b8e524f7b7e46e6d585d90c02e90e8955bbd
  - path: docs/coders.html
    sha256: 865e36133c63b92172cea4ac68fe342702c55590ebdeaf026f40c4d957a4f9cc
  - path: docs/milestone.html
    sha256: 3acd91096b60f4f2a5cfdfc2020fd0ba6a9fa69171904ec0ef9e5b0f02251a6a
  - path: docs/phase.html
    sha256: ccb6ea78f9cd0f5a32962c6810fca986782ef09ae8503b7f15182a43a8d0bd9a
  - path: skills/handle-issue/SKILL.md
    sha256: b3dd6a632c69ceb2e2a9a4bd562ba470d2692a60a5c6f574a3b29503a7fa13bc
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: e3292028038be680d73cec99a4a7b613e683eb048c28bfa204dc80fecaaeb5a8
  - path: skills/milestone/process-phase/SKILL.md
    sha256: fac36179e939f5dbb7eef35dd99fd7b9a2f2b4b6c1da13c03c63473769498150
  - path: skills/milestone/process-phase/references/review-tool.md
    sha256: 152ce72b0a2891209ccc1ef5b3785d09c5420d8c5467a2c2c90df70f257990c3
  - path: skills/milestone/process-phase/references/verification-selection.md
    sha256: 4d4ad180af1b8dd57626c85a4c066ee02b040ece5ccd7a49e2f70bfcc7bd1ee0
  - path: skills/milestone/process-phase/scripts/review_tool.py
    sha256: 14b64d286fc7f96f1c9a0367333f67de5cd34b416cad30a0d1b002bed74fff3b
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: f39e523aafe9f857f2821ab509057eddf4fd16b78f4aad29516103795e3f117f
  - path: skills/phase/process-phase/SKILL.md
    sha256: 928ceb63b5bd31bce12d2351e5e1664ef358c641cd6bc6a9f0ace67a4727d026
  - path: skills/phase/process-phase/references/verify.md
    sha256: 271f2269101611dddeb042dc29bede4fd2490a915660edabb8ccc3fabb7aef01
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: 5966c814b8de8f31ef0d8f58076c1b440245ef728b14268ebeedf9ce26e24f83
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: cb130a84aa1fdee1ffed3cc67b78615e05761353a8afd879ae40af9f8440a79c
  - path: skills/phase/process-phase/scripts/phase_verification.py
    sha256: c9065aa640746f6a1c8f2a7dca76950c74dab7e0be88f0f4f3605f7120547e5c
  - path: tests/test_own_index.py
    sha256: f30e0bfd0330bc6d58cd37992a23f005d24aeb1d1275be6e3c8a7dca41be7e3a
  - path: tests/test_plugins.py
    sha256: 1026d1c7b85c55311573fb40dcda1df39a1a9798e07bc9a37cf52500baa06552
  - path: tests/test_python_safety_workflow.py
    sha256: c7682553df77e12fb9c7ce98e461807c04797deb3e41b8c1e42c2a9a9b4e4b87
  - path: tests/test_review_tool.py
    sha256: ab6ed451e2cd68401950c66a7ef6040bd27144d8e2ef70211b5aa35a63a1c9c4
  - path: tests/test_toolchain.py
    sha256: 3eefd704a2168b53f44325f41362eed814aabf05bcf550e9defaea9f8590274b
  - path: tests/test_tools.py
    sha256: 9938752184538d1d1263c6d20ebae1742c7e3281fdd32607ef238bf51d62f3fc
  - path: tests/test_usage_capture.py
    sha256: e527c8e41b80e5ca73f47d9b89bc6d342556baa3e6508508a9a156fc89832916
---

# Claim

The paired 0.2.12 builds check native verification and close evidence. The [phase ruling](notes/phase-7-ruling.md) records delegated approval of the [spec](notes/phase-7-spec.md) and its repair amendment.

## What shipped

- 7A. Both plugins supply scoped verification, independent review and findings checks, refactoring and public evidence replay. New milestone starts require milestone-phase/2. A roadmap can select the stronger verification gates and keep its native regression policy.
- 7B. Verify private usage at the live gate with an explicit driver. Bind review settings, required panels, focused results, slow cadence, applicable safety and reach gates to the approved unit. Preserve prior evidence and separate issue authority.
- 7C. Stale material, missing evidence, held review seats, open blocking findings, wrong repair ancestry and unresolved close questions refuse advancement. Forward recovery preserves earlier rounds. Git replay checks the public evidence, including recorded policy and safety starts.

The first groups cover cccd7ed6. The [pre-change observations](notes/phase-7/initial-tests.md) include the earlier 40-case repair selection. Final gates at 8aca9496 reported 195 package and toolchain, 622 state, 203 review, usage and safety, and ten index successes. Three platform filename cases and one opt-in live panel case were skipped. The final reach check covered 174 cumulative and 71 local obligations.

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_usage_capture.py tests/test_python_safety_workflow.py tests/test_plugins.py tests/test_tools.py tests/test_toolchain.py -k 'verified_native or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short
    17 failed, 3 passed, 949 deselected in 10.51s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    1 failed, 9 passed in 7.16s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 -q tests/test_review_tool.py tests/test_tools.py -k 'verified_native and (forward_retry or raw_patch or declarations or private_log or product_links or public_replay or repair_history or review_policy_introduction or record_blocks or collection_aliases or roadmap_historical_findings)' --tb=short
    40 failed in 36.49s
    exit 1

    $ python3.13 "$RT" run "$N/reviews/phase-7-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-7-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-7-r1: phase review by claude (claude-fable-5-2), done, 10 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 183 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 11 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-7 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 116 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 95.73s (0:01:35)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 7 -q tests/test_tools.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ..................................s....s..s............................. [ 35%]
    ........................................................................ [ 46%]
    ........................................................................ [ 58%]
    ........................................................................ [ 70%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    .......................................                                  [100%]
    612 passed, 3 skipped in 758.49s (0:12:38)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_usage_capture.py tests/test_python_safety_workflow.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 42%]
    ...............................................................s........ [ 84%]
    ...........................                                              [100%]
    170 passed, 1 skipped in 553.00s (0:09:12)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 38.69s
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base ee019375433d0ba9d7635c110b667d77026e2e3f --strict --index-only
    capability: skills/phase/process-phase/scripts/milestone_state.py:route matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider, workflow). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.decision_row matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (decision, lock, re, row). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:phase_safety_contracts matches commits.install / skills/commit-checks/scripts/install.py:report_hook (contract, entry, phase). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:phase_reach_evidence matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:measure (entry, phase, reach). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:cmd_evidence_check matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, cmd, evidence). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:native_adapter matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_milestone (native, partial, sync). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_verification.py:roadmap_replay matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.complete (change, later, replay). Record reuse/adapt/reject.
    changed against ee019375433d0ba9d7635c110b667d77026e2e3f (ee01937): 72 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: skills/phase/process-phase/scripts/phase_verification.py adds replay; see coders.usage
    lead: skills/phase/process-phase/scripts/phase_verification.py adds installed; see migrate.from_gsd
    lead: skills/phase/process-phase/scripts/phase_verification.py adds changes; see commits.check
    lead: skills/phase/process-phase/scripts/phase_verification.py adds replay; see commits.check
    lead: skills/phase/process-phase/scripts/phase_verification.py adds validate; see components.index
    lead: skills/phase/process-phase/scripts/phase_verification.py adds findings; see components.rules
    lead: skills/phase/process-phase/scripts/phase_verification.py adds command; see review.rounds
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-7/reach-start.json" --summary
    enforced cumulative: 123 obligations, 0 missing
    enforced local: 20 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 104.26s (0:01:44)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 7 -q tests/test_tools.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ......................................................................s. [ 23%]
    .....s....s............................................................. [ 34%]
    ........................................................................ [ 46%]
    ........................................................................ [ 57%]
    ........................................................................ [ 69%]
    ........................................................................ [ 80%]
    ........................................................................ [ 92%]
    .................................................                        [100%]
    622 passed, 3 skipped in 792.90s (0:13:12)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_usage_capture.py tests/test_python_safety_workflow.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 35%]
    ...............................................................s........ [ 70%]
    ............................................................             [100%]
    203 passed, 1 skipped in 847.30s (0:14:07)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 12.31s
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 0c56f40b6eeefe2210e160e9cdd85ab602464a34 --strict --index-only
    reread: subsystem.rule_check (entry not edited): its members changed: phase.state
    reread: subsystem.phase_status (entry not edited): its members changed: phase.state
    capability: skills/milestone/process-phase/scripts/review_tool.py:load_settings matches components.index / skills/components/scripts/components_index.py:run_loads (file, load, run, script, setting). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:review_diff matches components.index / skills/components/scripts/components_index.py:git_paths (byte, git, text). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:git_links matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:dedup_entry (git, link, submodule, target). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:split_diff matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:header_paths (diff, git, header, line, path). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:review_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (brief, packet, review). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:panel_caller_packet (brief, caller, packet, panel). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:panel_gate_evidence matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_admitted_plans (admitted, current, evidence). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:panel_caller_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (brief, caller, packet, panel). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:check_ledger matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:check_live (check, file, live). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:safe matches sync.copies / devtools/sync.py:ignored_by_git (git, path, repository). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_header matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:parse_plan (block, list, parse). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_fields matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (md, phase, recognize). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_verification.py:Verification.review_round matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:snapshot (actual, git, including). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_verification.py:Verification.policy_checks matches components.ontology / skills/components/scripts/ontology_admission.py:verify (committed, policy, start). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_verification.py:roadmap_replay matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.complete (change, later, replay). Record reuse/adapt/reject.
    changed against 0c56f40b6eeefe2210e160e9cdd85ab602464a34 (0c56f40): 37 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: skills/phase/process-phase/scripts/milestone_state.py adds literal_path; see plugins.build
    lead: skills/phase/process-phase/scripts/phase_verification.py adds declarations; see components.reach
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-7/reach-start.json" --summary
    enforced cumulative: 174 obligations, 0 missing
    enforced local: 71 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base d421fc3a --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: skills/milestone/process-phase/scripts/review_tool.py:load_settings matches components.index / skills/components/scripts/components_index.py:run_loads (file, load, run, script, setting). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:review_diff matches components.index / skills/components/scripts/components_index.py:git_paths (byte, git, text). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:git_links matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:dedup_entry (git, link, submodule, target). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:split_diff matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:header_paths (diff, git, header, line, path). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:review_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (brief, packet, review). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:panel_caller_packet (brief, caller, packet, panel). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:panel_gate_evidence matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_admitted_plans (admitted, current, evidence). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:panel_caller_packet matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (brief, caller, packet, panel). Record reuse/adapt/reject.
    capability: skills/milestone/process-phase/scripts/review_tool.py:check_ledger matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:check_live (check, file, live). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:safe matches sync.copies / devtools/sync.py:ignored_by_git (git, path, repository). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:route matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider, workflow). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_header matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:parse_plan (block, list, parse). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:record_fields matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (md, phase, recognize). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.decision_row matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (decision, lock, re, row). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:phase_safety_contracts matches commits.install / skills/commit-checks/scripts/install.py:report_hook (contract, entry, phase). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:phase_reach_evidence matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:measure (entry, phase, reach). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:cmd_evidence_check matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, cmd, evidence). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:native_adapter matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_milestone (native, partial, sync). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_verification.py:Verification.review_round matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:snapshot (actual, git, including). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_verification.py:Verification.policy_checks matches components.ontology / skills/components/scripts/ontology_admission.py:verify (committed, policy, start). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_verification.py:roadmap_replay matches phase.state / skills/phase/process-phase/scripts/milestone_tests.py:Acceptance.complete (change, later, replay). Record reuse/adapt/reject.
    changed against d421fc3a (d421fc3): 95 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base d421fc3a --pending "$D/p7.msg"
    check: 2 commit(s) checked after d421fc3a, 0 refused
    exit 0

## Review and criteria

The [independent review](notes/reviews/phase-7-r1/review.md) of 0c56f40b requested changes. The [ledger](notes/reviews/phase-7-r1/FINDINGS.md) records all ten reproduced and fixed findings. No blocking finding remains. Status exited 1 because the reviewer has no opinion on the changed bytes. The delegated ruling accepts this boundary within the single authorized round.

## Boundary

Fixture evidence uses no real launches or private journals. Git can establish public consistency only. A reader cannot authenticate private operations or an unsigned attestation from repository contents alone. Keep verification live where required. Preserve exact refactoring wording and one distinct close declaration. The released coordinator and historical units keep their existing protocol.

The staged checker reports skipped project rules and phase branch checks. The trusted snapshot omits the inventory and checks its explicit refusal. Full-input and pinned builder gates ran separately. The project matrix follows the close cadence. No posting, publication, live qualification or grant of further paid review.

## Open questions

Phase 8 must preserve native evidence and pending decisions during upgrades and hand-off. Phase 9 owns permanent behavioral enforcement including shared empty implementations.

## Refuted premises

A complete tested diff can contain a prior refusal. Requiring an unchanged earlier verification file blocked legitimate recovery. Comparing newline-normalized patch output to raw Git bytes also excluded valid changes. An attestation alone did not establish closed findings.

## Refactoring review

Executed. Share raw diff capture, declaration and ledger validation and historical proof checks. The [component review](notes/phase-7/component-review.md) records the index decisions. The two wording sensitivities are retained within the stated authoring boundary.
