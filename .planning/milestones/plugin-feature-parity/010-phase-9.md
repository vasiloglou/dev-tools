---
milestone: plugin-feature-parity
station: "phase-9"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-9
date: 2026-12-13
gates:
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py -k 'test_plugin_parity or test_parity_behavior' --tb=short"
    exit: 1
    output: "30 failed, 1 passed, 1 error in 19.74s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py -k 'test_plugin_parity or test_parity_behavior' --tb=short"
    exit: 1
    output: "30 failed, 1 passed, 38 deselected, 1 error in 40.84s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py -k 'test_parity_behavior_before_tag and missing-cases' --tb=short"
    exit: 1
    output: "1 failed, 28 deselected in 2.67s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 1
    output: "1 failed, 9 passed in 7.60s"
  - command: "TMPDIR=\"$D/temp\" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py -k 'parity_dead_cli or parity_dual_routes or parity_truncated_guidance or parity_unreviewed_controls or parity_missing_target or parity_workflow_guard or parity_hollow_observations or parity_wiring or (parity_behavior and (hollow or forged or skipped or fixture))' --tb=short"
    exit: 1
    output: "46 failed, 9 passed, 78 deselected in 282.73s (0:04:42)"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-9-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-9-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1: phase review by claude (claude-fable-5-2), done, 7 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 198 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 15 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 189 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "195 passed in 115.83s (0:01:55)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "python3.13 -I -S -B devtools/plugin_parity.py"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=f7d2f71107b35809a0f87009abe6f798f16001307359f1af8c62ab51bef93213"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=f7d2f71107b35809a0f87009abe6f798f16001307359f1af8c62ab51bef93213"
  - command: "TMPDIR=\"$D/temp\" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py tests/test_plugin_parity.py tests/test_release_plugins.py"
    exit: 0
    output: "77 passed in 274.98s (0:04:34)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 23.79s"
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
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "195 passed in 117.49s (0:01:57)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "python3.13 -I -S -B devtools/plugin_parity.py"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408"
  - command: "TMPDIR=\"$D/temp\" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py tests/test_plugin_parity.py tests/test_release_plugins.py"
    exit: 0
    output: "148 passed in 452.95s (0:07:32)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 18.75s"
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
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 300ca411 --strict"
    exit: 0
    output: "changed against 300ca411 (300ca41): 46 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base 300ca411 --pending \"$D/p9.msg\""
    exit: 0
    output: "check: 2 commit(s) checked after 300ca411, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/009-phase-8.md
    sha256: 4afc029826b291252ffbb17547feee4451a86554a2c4fbbe742b1e8a0b5295b5
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .devtools/components/COMPONENTS.md
    sha256: b83cd00d7c027b4ec5972f7b26d8f6a20c37c95447d2f4f7903cfba66f2f90b0
  - path: .devtools/components/decisions/14c9346b4aff465f979703c167b04bd3.json
    sha256: 48284c203f60f027ff184553c1de166bc2635711fe706c2177a6de06bc033ca7
  - path: .devtools/components/decisions/2e9184e85776466dbb883f86cb4f902d.json
    sha256: a622f204b04a22f806fec942110c5da82ca08dcc8053ac96e1d79de12a852083
  - path: .devtools/components/decisions/c22bb76b7a3a4a5a90136aa8533267c6.json
    sha256: 7dc1206772ebfe6107f2270e277760f17c746a5476fb42406417f97a18b81a0d
  - path: .devtools/components/decisions/c72d0a0a9b984bc99a111ba8eb41abf7.json
    sha256: 51406af5c327f5e5d5c23e931cb610a33faacfda67cbb0995f3ab666b2964161
  - path: .devtools/components/graph.md
    sha256: 6ff4b05bb6f3b697442e87e4a23892f1f265919f05b2630c965cb1c009f2c5a2
  - path: .devtools/components/modules/_root.md
    sha256: 51f0634b77a4c00cdbd87e364db1c2d15ea4cfb1b493d72d4a94c49854f583a9
  - path: .devtools/components/receipts/176567f34c454363adb7e7e7ae8f0caa.json
    sha256: d23f0dc1676f1b6f86cdebcb31cf1fea7376ab436c60c36f1ba1be8d5a19362b
  - path: .devtools/components/receipts/1968440d3d0849faa47393a8b9df326f.json
    sha256: 60c45d282d4bfbb5971cba2302ac856e5749904b3ef7b4b06f049d54b869bbe5
  - path: .devtools/components/receipts/39689691a0a94d2faab5bbef8f07b8f2.json
    sha256: 275667a4758eb785e62e4f693f35eb9fc71ee7a8ca4162d041affcc9ff1a3817
  - path: .devtools/components/receipts/bfd376e0f0ca41d6913d55931bb9cac6.json
    sha256: cd56bbee16e8cc7151c6b335504cb0e5a9e4044b71c09663af280ed7e11a8ad9
  - path: .devtools/components/receipts/cfcaac44aaf0427b803a4e77731fe74b.json
    sha256: d9cbd046bf1a8c48466bd87f7f313b98f0d52e064f88708a3743d4efed75369c
  - path: .devtools/components/receipts/d1298dd07d94424eb4eaa8b0187184b0.json
    sha256: e86c73c44f3cc984fa7090d2bbf15fdfdb96e6f9d9376d44bef761cb2d7786df
  - path: .devtools/components/receipts/d7e1c665a49f4c8499552f512bf07314.json
    sha256: fffa16ce85a3a8cb5a16b77b26b3e118f3d64cdcc136bd52d2db177bbecec790
  - path: .devtools/components/receipts/e3caa73b54724040a6ba81b582dfc10e.json
    sha256: 0ec7824cb01e3d2204ba1f68df56db77344545b7c821a8cd10f661fde7cff91b
  - path: .devtools/project.md
    sha256: 3e95c740006fba2940bc7ee5daa4744d3cee355565032ea95a0148b36ed2f241
  - path: .devtools/reach-evidence.json
    sha256: be9fa5b28676042445060d1aefcef098c8ad73f059061fc919ef0214023c890b
  - path: .github/workflows/gates.yml
    sha256: 9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: b88dde5a3f2a3c29ec563b2520d3ac62de0d243b13fa4f970ae14a0dcf7a58fe
  - path: .planning/milestones/plugin-feature-parity/notes/phase-9-ruling.md
    sha256: 99b88d450df8dd107931abdc4ee4ec9c271709d2c927efa933fc2ab5594bd386
  - path: .planning/milestones/plugin-feature-parity/notes/phase-9-spec.md
    sha256: db3791dd7218883c4a02be7d38e8713fae05122817a193b73ef631121a79fab1
  - path: .planning/milestones/plugin-feature-parity/notes/phase-9/component-review.md
    sha256: 75b1e8033c1c4c45e8d54d890983cc6f03da058d71f4c106355f3403a1bac7b6
  - path: .planning/milestones/plugin-feature-parity/notes/phase-9/initial-tests.md
    sha256: e7918fc4b37fa7058e5cc25a0759e9627d19e5a14e08c1ab3795cab6c3bdc06b
  - path: .planning/milestones/plugin-feature-parity/notes/phase-9/reach-start.json
    sha256: 186b459b215e2abdb1808fa3cac5311fb2bc8ee3529680b652edeaebe4b1eff6
  - path: .planning/milestones/plugin-feature-parity/notes/phase-9/readiness-initial.json
    sha256: dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1/BRIEF.md
    sha256: c5a4ee71b5bcfb69a5b9c68ab005134f503275ccae18cd701c875eb13efc25e0
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1/FINDINGS.md
    sha256: 46293483e27a2fc5a2ea37e9b50a595012bd084b627e24d88aa48458589a754c
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1/brief.json
    sha256: c453e20515552a15cf2e6119530dfb8f2f05e7bdb5461f7f068131a096549eec
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1/diff.patch
    sha256: 10d036b4d352ca5755d79d1a01d88d282ff5ad4a88e87d3115f6f90208557d33
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1/review.md
    sha256: 94c4e435fda95e8826136fdd573f1529db289f42003c61a87e30a76523b25459
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1/run.json
    sha256: 07e683fdcc72b6fa18773b61d3508a2ff8cdef1d86095e250d059072a06f0c8c
  - path: CONTRIBUTING.md
    sha256: de78651c3b37ca1bb11ea5b8078e22b537b8542293bc990f4cc7593cb5586897
  - path: README.md
    sha256: c4fad74f9df5e382d6032e647643a8f0d01973c4d6b5caf7ae2f23bc9f9ea305
  - path: devtools/ci_local.sh
    sha256: c6aa59463d511aac9cc80568500b341327baf7d85455683f51ecf0b5be48def9
  - path: devtools/plugin_parity.py
    sha256: c1984aec36dde5bcc95980078cf65b3fb5e90d3e50b7ff8b611a32958b9a01a9
  - path: devtools/release_plugins.py
    sha256: fb2df7c8c210f7ee943b3c4215119ea25fa29ee10917a07a7338e152ccd7c3ef
  - path: docs/adopt.html
    sha256: 333d7f13b62b68f745fa5820d55fac904e3a307250753cf741b3df7026a05070
  - path: docs/contribute.html
    sha256: a1aabb8d5f078e8f541ff966cdc200fe2422ce6a4ee917c43133fdc9bcf1b9ad
  - path: docs/index.html
    sha256: 17229d98fb8bd21c00515740ebad6adbf92c95d31a87db6ad2d50c2a4d956a24
  - path: examples/milestone-project.devtools.toml
    sha256: 0d9c7d019fc72977d8cf2c68aa6f6d5c1d7eeb352a8f0a01c0d04df157011729
  - path: examples/phase-project.devtools.toml
    sha256: 29b70aabd316fedc2645a6a24dc4fea49d221f8343998f68afaa60f4b36b1376
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 4d98625d6860dfa723794ad6fb70a22ba8c006e5e466d4b9e1d9ee551a26d762
  - path: tests/test_ci_local.py
    sha256: ff1247e3204985363ffd9413b937809a631a968e7dce65edb840678f7a0f8e07
  - path: tests/test_own_index.py
    sha256: a1bfe435765b7f5204b554f07f2bba00d0dd5860070b0ead46dbf3ef66951e97
  - path: tests/test_plugin_parity.py
    sha256: 3101516acd64d81a524fa1864b234efdf07adf49e00fed9c4297463bbdc9ef69
  - path: tests/test_release_plugins.py
    sha256: a815605f7b275e8494943025a03afcababce531a6176111a3ea888016ce7eb78
---

# Claim

The PR job, local CI and release preflight enforce the paired installed contract. The [ruling](notes/phase-9-ruling.md) covers the [spec](notes/phase-9-spec.md) and verification repairs. No shipped skill or agent changed in phase 9. The local version stays at 0.2.14.

## What shipped

- 9A. Keep the 168-path verified union, eight later helper paths and an independent required selection across 18 feature groups. Both distributions have 176 paths and no temporary differences. The trusted comparison against the original release still runs.
- 9B. The final offline command and local caller returned identical evidence for eight isolated cells, twelve dual controls, 42 executable pairs and zero skips. Command entry points, required document content, replacement and dual inspection are checked. The two providers must agree on normalized effects. See tests/fixtures/plugin-parity/cells.json for the case definitions and expectations.
- 9C. A one-route failure with equal inventories refused in PR and local fixtures with exit 1 and before publication with exit 2. Clearing shared implementation, tolerating a workflow error, disabling the PR check, substituting output and omitting controls all have refusal tests. Phase 1 F5 is closed by this evidence.

Initial groups cover 48022f63. The final groups cover ba420efb with 195 package and toolchain, 148 behavior and caller, and ten index successes, zero skips. D names a temporary private directory used for Git fixture creation. See the [initial tests](notes/phase-9/initial-tests.md) for the red controls. The final staged reach check found no missing obligations among 175 cumulative and two local.

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py -k 'test_plugin_parity or test_parity_behavior' --tb=short
    30 failed, 1 passed, 1 error in 19.74s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py -k 'test_plugin_parity or test_parity_behavior' --tb=short
    30 failed, 1 passed, 38 deselected, 1 error in 40.84s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py -k 'test_parity_behavior_before_tag and missing-cases' --tb=short
    1 failed, 28 deselected in 2.67s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    1 failed, 9 passed in 7.60s
    exit 1

    $ TMPDIR="$D/temp" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py -k 'parity_dead_cli or parity_dual_routes or parity_truncated_guidance or parity_unreviewed_controls or parity_missing_target or parity_workflow_guard or parity_hollow_observations or parity_wiring or (parity_behavior and (hollow or forged or skipped or fixture))' --tb=short
    46 failed, 9 passed, 78 deselected in 282.73s (0:04:42)
    exit 1

    $ python3.13 "$RT" run "$N/reviews/phase-9-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-9-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1: phase review by claude (claude-fable-5-2), done, 7 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 198 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 15 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-9 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 189 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 115.83s (0:01:55)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ python3.13 -I -S -B devtools/plugin_parity.py
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=f7d2f71107b35809a0f87009abe6f798f16001307359f1af8c62ab51bef93213
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=f7d2f71107b35809a0f87009abe6f798f16001307359f1af8c62ab51bef93213
    exit 0

    $ TMPDIR="$D/temp" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py tests/test_plugin_parity.py tests/test_release_plugins.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 93%]
    .....                                                                    [100%]
    77 passed in 274.98s (0:04:34)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 23.79s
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base af43a3f5765a15ac8bd1247596001cd59810a528 --strict --index-only
    capability: devtools/plugin_parity.py:catalog matches components.index / skills/components/scripts/components_index.py:facts (catalog, list, load). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:guidance matches plugins.build / devtools/build_plugins.py:skill_parts (installation, read, remove). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:worker matches commits.install / skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls (checkout, disposable, path, run). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_exports matches commits.install / skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls (check, disposable, proposed, run). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against af43a3f5765a15ac8bd1247596001cd59810a528 (af43a3f): 33 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: devtools/plugin_parity.py adds main; see coders.attribution
    lead: devtools/plugin_parity.py adds digest; see coders.usage
    lead: devtools/plugin_parity.py adds main; see coders.usage
    lead: devtools/plugin_parity.py adds main; see coders.capture
    lead: devtools/plugin_parity.py adds main; see plugins.build
    lead: devtools/plugin_parity.py adds main; see plugins.release
    lead: devtools/plugin_parity.py adds digest; see sync.copies
    lead: devtools/plugin_parity.py adds main; see sync.copies
    lead: devtools/plugin_parity.py adds main; see migrate.from_gsd
    lead: devtools/plugin_parity.py adds main; see routing.setup
    lead: devtools/plugin_parity.py adds main; see routing.prompt
    lead: devtools/plugin_parity.py adds digest; see commits.check
    lead: devtools/plugin_parity.py adds main; see commits.check
    lead: devtools/plugin_parity.py adds install; see commits.install
    lead: devtools/plugin_parity.py adds main; see commits.install
    lead: devtools/plugin_parity.py adds catalog; see components.index
    lead: devtools/plugin_parity.py adds main; see components.index
    lead: devtools/plugin_parity.py adds digest; see components.ontology
    lead: devtools/plugin_parity.py adds main; see components.ontology
    lead: devtools/plugin_parity.py adds digest; see components.reach
    lead: devtools/plugin_parity.py adds check; see components.rules
    lead: devtools/plugin_parity.py adds main; see components.rules
    lead: devtools/plugin_parity.py adds main; see handoff.notes
    lead: devtools/plugin_parity.py adds main; see cleanup.scan
    lead: devtools/plugin_parity.py adds command; see review.rounds
    lead: devtools/plugin_parity.py adds main; see review.rounds
    lead: devtools/plugin_parity.py adds command; see phase.state
    lead: devtools/plugin_parity.py adds digest; see phase.state
    lead: devtools/plugin_parity.py adds main; see phase.state
    lead: devtools/plugin_parity.py adds require; see phase.state
    lead: devtools/plugin_parity.py adds main; see phase.coder_pool
    lead: devtools/plugin_parity.py adds main; see phase.codex_gate
    lead: devtools/release_plugins.py adds materialize; see phase.state
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-9/reach-start.json" --summary
    enforced cumulative: 175 obligations, 0 missing
    enforced local: 2 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 117.49s (0:01:57)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ python3.13 -I -S -B devtools/plugin_parity.py
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408
    exit 0

    $ TMPDIR="$D/temp" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py tests/test_plugin_parity.py tests/test_release_plugins.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 48%]
    ........................................................................ [ 97%]
    ....                                                                     [100%]
    148 passed in 452.95s (0:07:32)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 18.75s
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base 5b8fff101bf131420bc087d3b36b0f83ed4f2146 --strict --index-only
    capability: devtools/plugin_parity.py:catalog matches components.index / skills/components/scripts/components_index.py:facts (catalog, list, load). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:worker matches commits.install / skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls (checkout, disposable, path, run). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:route_observations matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (route, selected, workflow). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 5b8fff101bf131420bc087d3b36b0f83ed4f2146 (5b8fff1): 14 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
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

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 300ca411 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/plugin_parity.py:catalog matches components.index / skills/components/scripts/components_index.py:facts (catalog, list, load). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:worker matches commits.install / skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls (checkout, disposable, path, run). Record reuse/adapt/reject.
    capability: devtools/plugin_parity.py:route_observations matches routing.setup / skills/workflow-routing/scripts/setup.py:project_route (route, selected, workflow). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_exports matches commits.install / skills/commit-checks/scripts/reach_adopt.py:proposed_index_controls (check, disposable, proposed, run). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 300ca411 (300ca41): 46 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base 300ca411 --pending "$D/p9.msg"
    check: 2 commit(s) checked after 300ca411, 0 refused
    exit 0

## Review and criteria

The [independent review](notes/reviews/phase-9-r1/review.md) of 5b8fff10 requested changes. The [ledger](notes/reviews/phase-9-r1/FINDINGS.md) records seven reproduced and fixed findings. No blocking finding remains. Review status exited 1 because repaired bytes have no additional review opinion. Delegated approval accepts this limit under the single-round authorization.

## Boundary

These observations are installed offline behavior and local checks of CI and release callers. No hosted run or live client qualification, real tag, push or publication. Human review is required for intended feature semantics, prose and coupled changes to the policy, catalog, runner and pins. The separate historical matrix remains untouched. Full CI follows the project close cadence.

A temporary Git allocation error recurred in the local fixtures. The test helper retries one idempotent fixture add only on that exact diagnostic. Persistent and unrelated errors refuse. The staged checker reports its project rule and phase branch skips. The trusted snapshot remains distinct from the full-input builds.

## Open questions

Close must verify the final candidate, including dry-run refusal boundaries and release coverage, and reconcile the original comparison with the integration base and all nine records.

## Refuted premises

Matching inventory and one function call per file did not establish that the installed command ran. The original gate also accepted shortened guidance and inadequate reports. The mutation evidence in the [initial tests](notes/phase-9/initial-tests.md) and the repaired command cases demonstrate the difference.

## Refactoring review

Executed. Reuse committed-file materialization in both release checks. Keep independent result validation and separate command, content and route checks. The [component review](notes/phase-9/component-review.md) records the graph and reuse decisions. No further refactor deferred.
