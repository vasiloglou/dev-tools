---
milestone: prove-experiments
station: phase-6
skill: process-milestone
scope: phase-6-ci
date: 2026-12-14
gates:
  - command: "devtools/ci_local.sh macos-3.14"
    exit: 1
    output: |
      macos-3.14: exit 1, 19 failed, 4531 passed, 4 skipped, 162 warnings, 16 errors in 9106.85s (2:31:46)
  - command: "devtools/ci_local.sh linux-3.11 linux-3.14"
    exit: 1
    output: |
      linux-3.11: exit 1, 27 failed, 4512 passed, 15 skipped, 16 errors in 3945.13s (1:05:45)
      linux-3.14: exit 1, 27 failed, 4512 passed, 15 skipped, 162 warnings, 16 errors in 4364.14s (1:12:44)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_handoff.py tests/test_reach_upgrade.py tests/test_workflow_routing_rehearsal.py tests/test_plugin_parity.py tests/test_review_tool.py -k \"test_handoff or test_reach_upgrade or test_workflow_routing_rehearsal or agy or parity_claim_controls or test_parity_challenge[\" -q -rs -p no:cacheprovider"
    exit: 0
    output: |
      Linux 3.11
      324 passed, 1 skipped, 314 deselected in 131.85s (0:02:11)
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_handoff.py tests/test_reach_upgrade.py tests/test_workflow_routing_rehearsal.py tests/test_plugin_parity.py tests/test_review_tool.py -k \"test_handoff or test_reach_upgrade or test_workflow_routing_rehearsal or agy or parity_claim_controls or test_parity_challenge[\" -q -rs -p no:cacheprovider"
    exit: 0
    output: |
      Linux 3.14
      324 passed, 1 skipped, 314 deselected in 149.50s (0:02:29)
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_handoff.py tests/test_reach_upgrade.py tests/test_workflow_routing_rehearsal.py tests/test_plugin_parity.py tests/test_review_tool.py -k \"test_handoff or test_reach_upgrade or test_workflow_routing_rehearsal or agy or parity_claim_controls or test_parity_challenge[\" -q -rs -p no:cacheprovider"
    exit: 0
    output: |
      macOS 3.14
      325 passed, 314 deselected in 347.65s (0:05:47)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py tests/test_ci_local.py -k parity -q"
    exit: 0
    output: |
      60 passed, 11 deselected in 605.40s (0:10:05)
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=913204d4cf7eae7b03488a6e89b34f9f88d33809313bc8f769ae193fb6f341d6
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 72013c13 --strict"
    exit: 0
    output: |
      changed against 72013c13 (72013c1): 14 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-6-REACH-START.json --output ../ci8reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 6 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 72013c13..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.29
      released: 0.2.21 (plugins-v0.2.21)
      42 plugin file(s) changed since plugins-v0.2.21
      0.2.29 is ready: after the merge, run `release_plugins.py tag` on main
  - command: "python ../released214/coders/scripts/coders_tool.py check --base 72013c13"
    exit: 0
    output: |
      check: 1 commit(s) checked after 72013c13, 0 refused
evidence:
  - path: .planning/milestones/prove-experiments/007-phase-6.md
    sha256: 88a7772bc5635a718413912aa3c9e42345203fa8fae612a9f6f5fa0481979f71
  - path: .planning/milestones/prove-experiments/notes/phase-6-spec.md
    sha256: 9bcd6f74b0e4a22b36178c1082014e03e96df9f5f9de7264b8939171e0d91a21
  - path: .planning/milestones/prove-experiments/notes/phase-1-spec.md
    sha256: 0ae642001d80d6b3de43e38d34ec1b22d022752481840cf9d142446a9be91173
  - path: .planning/milestones/prove-experiments/evidence/close/matrix.json
    sha256: a3412592726c293507b7b9fa35f8a246092d234b836ee46c64b5c4e5a0d83aec
  - path: .planning/milestones/prove-experiments/evidence/close/verification.json
    sha256: 39f2729b186cd412144f647ea77a7c45906a9fed3822feb9c5d443575bf9209d
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-ci-r1/BRIEF.md
    sha256: dc7eab99ad30b638b7e491d0e8555d5ccddad6eb4921eae807def0ff00e62ab4
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-ci-r1/FINDINGS.md
    sha256: d64e5981031527ad52d275cc69a3ff5b900b8f972780026f1a755006bb53e6cc
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-ci-r1/brief.json
    sha256: 23aeaaf3d39204fb9a8a3490a879c0393ba1f67df138696ecee403fce3a86351
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-ci-r1/diff.patch
    sha256: 81a5846a36a2ca33fae8569e1d8936e040b80b5eb49ad544d00eca958da90a22
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-ci-r1/review.md
    sha256: fd2fd2f11c9770df95340c730e0a2ad856411379c8db886a86f67a7ef45b8c45
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-6-ci-r1/run.json
    sha256: 9d187c7bc35a745f0dc3a62091665a7550a80baab1a9d782432103493fae013d
  - path: .devtools/components/COMPONENTS.md
    sha256: bd1bc09f0a1ba9a346f4970a58564b58c624403a54564dd80dd760d80f2520a1
  - path: .devtools/reach-evidence.json
    sha256: dce2ee036c95485d9747b787d7fd87fc423786e3fa557fb9dbebdc2c82e2ff1f
  - path: devtools/PLUGIN_VERSION
    sha256: 54d41562d736496499b3132f249565fd614136017239227ba521b854fb5925a4
  - path: devtools/ci_local.sh
    sha256: ee4c87aa79eaa300d57b3ed40706bb7c082c89162964657c0cdb6a157d7a3e68
  - path: devtools/plugin_parity.py
    sha256: d40ebad932e703e9e75b2fa73bc565561896bba3f54a56bd1aaf2a4f81b47b8e
  - path: devtools/release_plugins.py
    sha256: e52bcf476aad338077c1a34df89d67a137e665150e540d8de07e31ed8b13b435
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 39cc6049cb502e000a95e572cca437581d054aaa578d820eda4a64dad75bdfe5
  - path: plugins/dvtm/skills/commit-checks/references/upgrade-prior.json
    sha256: 02d4edc5c0193bd9dd8f69b60eda6fd4d32775d366bc920db35d8defb40e5805
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 1d8c6646e8b353943fddf9f5ac0e863b7523ee7c7de9300564e9f77f1db4c965
  - path: plugins/dvtp/skills/commit-checks/references/upgrade-prior.json
    sha256: 02d4edc5c0193bd9dd8f69b60eda6fd4d32775d366bc920db35d8defb40e5805
  - path: skills/commit-checks/references/upgrade-prior.json
    sha256: 02d4edc5c0193bd9dd8f69b60eda6fd4d32775d366bc920db35d8defb40e5805
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 3f4084ce130f42173fbe0473f4a5fe6b49193c3da64d911c807c73e7ac4c093b
  - path: tests/test_plugin_parity.py
    sha256: b3223504e07e655738278de12103bf86f17f11ab59c49648a7e4fd70319027b4
  - path: tests/test_reach_upgrade.py
    sha256: 01c2ea6b91c0ae52e105247e6d10887c681b27e3c094cfa9fa86e228786cea51
---

# Claim

The full runs exposed a mutation that suppressed more behavior than intended and a missing historical template digest. Repair 8e153623 retains the original C1 refusal and restores C6 upgrades. It changes the test, catalog and associated pins. The phase reader is unchanged.

## Gate output (verbatim)

    macos-3.14: exit 1, 19 failed, 4531 passed, 4 skipped, 162 warnings, 16 errors in 9106.85s (2:31:46)
    linux-3.11: exit 1, 27 failed, 4512 passed, 15 skipped, 16 errors in 3945.13s (1:05:45)
    linux-3.14: exit 1, 27 failed, 4512 passed, 15 skipped, 162 warnings, 16 errors in 4364.14s (1:12:44)
    Linux 3.11
    324 passed, 1 skipped, 314 deselected in 131.85s (0:02:11)
    Linux 3.14
    324 passed, 1 skipped, 314 deselected in 149.50s (0:02:29)
    macOS 3.14
    325 passed, 314 deselected in 347.65s (0:05:47)
    60 passed, 11 deselected in 605.40s (0:10:05)

## Decision and evidence

Run the close matrix once on beast-3 at the commit introducing 007. The macOS job started while the disposable Linux runtime was being prepared. The two Linux jobs ran from the same committed tree and base. The warning about uncommitted changes refers to the pending verification JSON in the outer checkout. Both clones checked out 0c55a01f. The matrix itself exited 1. The affected selections ran separately on fresh copies of 8e153623 with Python 3.11 or 3.14 and the pinned GND. Keep these exits separate.

- Historical checkout. The CI bundle lacked tags. The hand-off reader could not load plugins-v0.1.9, causing 16 setup errors per job. Restored published refs in the disposable copies. All 137 hand-off cases exited 0 per platform.
- Claim mutation. Two failures per job reproduced with tests/test_plugin_parity.py -k parity_claim_controls. Replacing check_prove bypassed the challenge check before the missing negative. Mutate check_claim_controls alone and keep the exact diagnostic. The four claim and adjacent challenge checks exited 0 per platform.
- Supported upgrades. Seven failures per job reproduced on unedited dvtp templates. The independent catalog expectation exited 1 before correction, with one missing digest. All seven release objects provided 707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7 for that path. Admit only those exact bytes. The one-byte edit test still requires refusal and unchanged files, index and revision. All 66 upgrade cases exited 0 per platform.
- Test environment. The Linux images lacked /bin/zsh, causing 18 failures per Linux job. The macOS scratch directory inherited workspace settings and the default shell path lacked ripgrep. These accounted for eight review failures and two routing failures on macOS. Use zsh and ripgrep for routing and the system temporary directory for the isolated mock reviewers. No host configuration was changed. All 86 routing cases exited 0 per platform and 32 selected review cases exited 0 on macOS.

The combined rerun includes every affected group. The Linux skip in this selection is a macOS-only probe. The original matrix includes additional platform, permission, installed CLI and opt-in skips. The Python 3.14 jobs also reported 162 warnings each. The logs remain private. The matrix JSON includes their hashes. No green full rerun is claimed.

The gated changes belong to the installed controls and upgrade obligations of the phase 1 amendment and phase 6 spec. No new feature or experiment. The review at 03b6e38b retains Gemini 4 Neon High's approval of the integration diff by inspection, with packet truncation. Recomputed pins, rebuilt both deliveries and refreshed reach scenarios for all six phase-local obligations. The component search suggestion for ignored_inventory concerns hand-off files and cannot verify a release. The local version is 0.2.29. Release status exited 1 as expected for an unpublished local change.

## Boundary

This is a supplemental close CI record under the evidence lane in 002. No native checkpoint, backdated approval, release or extra numbered phase. Entry capture for this close prompt exited 0. Its Stop event follows the response. No completed usage claim for this prompt.

## Open questions

None.

## Refuted premises

The initial CI clone did not include every compatibility tag. A mutation at the dispatcher no longer isolates claim controls. A formerly identical template now needs its released digest to be recognized on upgrade.

## Refactoring review

None needed. Reuse the existing exact-match catalog and parameterize the existing edit refusal. Preserve the updater, role of the release fixtures, and current treatment of custom files.
