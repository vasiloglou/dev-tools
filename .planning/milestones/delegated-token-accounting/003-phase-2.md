---
milestone: delegated-token-accounting
station: phase-2
skill: process-milestone-phase
scope: phase-2
date: 2026-12-17
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py -q"
    exit: 0
    output: "387 passed in 738.40s (0:12:18)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_governed_completion.py tests/test_review_tool.py -q"
    exit: 0
    output: "469 passed, 1 skipped in 2187.77s (0:36:27)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k parity -q"
    exit: 0
    output: "389 passed, 73 deselected in 4023.94s (1:07:03)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=62d1476aff51b0e6ec59712b58c6d747a31f19d6d4865da6a53a80ba2b714672"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py::test_delegated_launch_family -q"
    exit: 0
    output: "2 passed in 28.60s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_reporting.py::test_delegated_legacy_readers -q"
    exit: 0
    output: "2 passed in 10.86s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
    output: "changed against origin/main (0d47df7): 77 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base d3b539d9 --strict"
    exit: 0
    output: "changed against d3b539d9 (d3b539d): 46 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.49 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/delegated-token-accounting/notes/phase-2/reach-start.json --summary"
    exit: 0
    output: "enforced cumulative: 105 obligations, 0 missing\nenforced local: 78 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "review_tool.py status .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1"
    exit: 1
    output: "  problem: the review failed (agy did not return a usable single-review stream)"
  - command: "review_tool.py status .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2"
    exit: 1
    output: "  problem: the review failed (agy did not return a usable single-review stream)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py::test_delegated_launch_family -q"
    exit: 1
    output: "2 failed in 2.99s"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/delegated-token-accounting/notes/phase-2/reach-start.json --summary"
    exit: 1
    output: "enforced cumulative: 105 obligations, 105 missing"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Once at milestone close on beast-3 and the hosted matrix on merge of the numbered close record"
  reason: "Focused gates cover each phase during development"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 5b5a701f96f2a1b97a807139ec81ba6f16424888bdd5c1a1d758ec99d9d4d86e
  - path: .devtools/components/modules/_root.md
    sha256: ffbe62f768c195052c2c1d2701ff8f95417c85b9216e6388e3d6ba868d2c7fa1
  - path: .devtools/components/modules/skills.md
    sha256: b427abcef2027f5e025530306fe8cd6b32d03c95e57fe6b67d65f134d1df89f7
  - path: .devtools/reach-evidence.json
    sha256: 91e2011f3f1ede55d066c3dc8e4ebc5cff4c0972c9b8b7880022dbafde805e6d
  - path: .planning/milestones/delegated-token-accounting/002-phase-1.md
    sha256: cee32dd136787917aef83889f14242d9a730009f0530cd47ba953c5ac8277c52
  - path: .planning/milestones/delegated-token-accounting/notes/auto-intake.md
    sha256: e331a30b18033d8f45c56db8aefbb84592398e338d7e9ef45e3867fdf4d040c2
  - path: .planning/milestones/delegated-token-accounting/notes/delegated-token-accounting-plan.md
    sha256: 73a7325a9e62c57d826d5cb31c20f82c8a076afd7bbdd2a6be0926740e544d50
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2-gate.md
    sha256: 9860dc794fd6e1ac5d6bc81c5ef3f44e38103b42b8a8dfb48bbe626dce634302
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2-self-review.md
    sha256: b97c7b990f54382ec89b115fa8ea18fbfae71c833e28ac28c992c6aa0816369f
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2-spec.md
    sha256: 19146acdd37691b2045c8bfe857d509dc4cb9c8112c9d9efb878c758853be334
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/README.md
    sha256: 139d5be9e24b81aa0e32221352b9f4e51b37bbbcfb66edc1ad062d4fcfc4b5e6
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/actuals.json
    sha256: 0ac9584025a98c89a8923e882e8db2c69e9315c721d825180bddcc1135795060
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/answers.md
    sha256: 310816df9d34727ee814c5737bc9d73070828dc2a04e4d263dacea696404992b
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/baseline.txt
    sha256: 06161479dccbb8f10006a6178c6262d8eb1ae90ab628f8ca649d1dfdbd010d7e
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/cases.json
    sha256: 3756c306646edd7d6424a9b87b7aabd7f4c1729abbfcac7a2a9eb8d2952d9b96
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/measurements.json
    sha256: ed227353f8077abec11c6591b44cba89fc355e008de2b7a46f883e905b028b10
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/reach-evidence.patch
    sha256: 77d8d997183470374c9ce2a220244ab858a20f0241a66b239bbac68a6bd639af
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/reach-start.json
    sha256: 641deb6b2151411483c186231055e9240394a03b5b75827acf44ee474728f166
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/readiness.json
    sha256: 00c1a9758debc9296ccc639923313b4c69537bcd0b2b587f7b008e10914d3b0f
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/verification.json
    sha256: 3e18afba1d3e126685a4ceaf45993424d08909c8dda4dd91e0d2144add89bfc3
  - path: .planning/milestones/delegated-token-accounting/notes/phase-2/verification.md
    sha256: 20d3b41b403864d74f72c47d5aac235cdb0f94c4e9ddb0b3c47f8399162859fa
  - path: .planning/milestones/delegated-token-accounting/notes/replay-evidence.md
    sha256: 45ddf55198980bfe65f83f5f5f40000c90ff6d7d7d814461b3f9503440175c58
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 86bd38afbf54a6511c21ef0c4f473f07ad38660fadee1fde228be0100ed40aa5
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 1e6260134a7ed2001c0f6d02a01ff21bf0b0fcf14201d3a55ed34d122aca51fb
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1/brief.json
    sha256: b006626dcde8c34713bbaee2ed903079d61408bb8e2a0b7bebafa88fcd94fb87
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1/diff.patch
    sha256: 7c39f263a9399447560000e2e0db5be6bba9b7b6c7e80769e29e687d33e7cd3f
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1/run.json
    sha256: 29f5d483104f6ca61b76a5b5fa6164f37f3d1325c3d0203d428230e84649504f
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 9768374d2535ed41d3d4cdb6d3bf34d4633621f99652bce473643bba006938c2
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: b99c141eb7bfa81ac38a66c29e5534c9d8d363d0d04edb2a9c7c3af3ad1616d5
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2/brief.json
    sha256: 2847bdf861730a22be9504292eae583a6a235df95104bd6357118a6aaeb55008
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2/diff.patch
    sha256: 6342e60d4cb63070431908a0f9851371124f9713b6fbae9682c80e8f567c9a6d
  - path: .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2/run.json
    sha256: 52d23ae9aebe10168bc6b604d1c68fc0bf2b93770c74fb0b50b2fa6207f9535f
  - path: devtools/PLUGIN_VERSION
    sha256: 90425c7dcc6b4dbf2497828cf9990b0843428c6114a5b72c23eaabd324abfb0e
  - path: devtools/ci_local.sh
    sha256: 2066f8a8c7130454bcfd168ce9e5f1c1545f6c0bcf65241705e0b1ff1d7f420f
  - path: devtools/plugin_parity.py
    sha256: b15c3eda21c7cb7b0dc6286669a524fb9e0947702713022653d546a317ea903d
  - path: devtools/release_plugins.py
    sha256: 0b9753c0062428254639737e25c6a0d8140b445a6601cf4800464d68bef90b1c
  - path: docs/coders.html
    sha256: 674bd17d5a6ec3f80ecfadf3684e02dea30348c2cdfe832cfde07877eb5284e3
  - path: docs/phase.html
    sha256: 78994a3f4a9cb6faf979ea019f91d2ff1829f5deb840c77656bc9d8ee8515d72
  - path: docs/token-accounting.html
    sha256: 0079314a82f95ffb94c121487228efeccaa7c7657c2149a7d634a42a9d775303
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 76834d792f1cccbaaf06a6f04839f85f6728b6a9f41894590ac95d586afc702a
  - path: plugins/dvtm/skills/coders/SKILL.md
    sha256: 97113b41c5cf02eb70f14fd7daf642da2d5637a7b21740f13854d94ed43f0f1b
  - path: plugins/dvtm/skills/coders/scripts/usage_accounting.py
    sha256: 93b1db7f837556e9680a6713af4791a52ffa85a95f869255ed205204eccfa8a4
  - path: plugins/dvtm/skills/coders/scripts/usage_capture.py
    sha256: 25487df772f08a32a5887b6402c5f94564f99ecc4e1e58865a5a9423b7199350
  - path: plugins/dvtm/skills/process-milestone-phase/references/review-tool.md
    sha256: 17f23c929aa6122df903097f81218d2dd412b4e4629ba9840a90f6b0c4cdd642
  - path: plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py
    sha256: 43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8
  - path: plugins/dvtm/skills/process-phase/references/review-tool.md
    sha256: 17f23c929aa6122df903097f81218d2dd412b4e4629ba9840a90f6b0c4cdd642
  - path: plugins/dvtm/skills/process-phase/scripts/review_tool.py
    sha256: 43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: ddfd17060c8ad18d79dd25a2ccafc2c24f23e74665428c130acdfcbbc2ec0eee
  - path: plugins/dvtp/skills/coders/SKILL.md
    sha256: b950b53fa423670891156ccbc39b033e59bc0bf766402ba3078ee931ccee8b9f
  - path: plugins/dvtp/skills/coders/scripts/usage_accounting.py
    sha256: 93b1db7f837556e9680a6713af4791a52ffa85a95f869255ed205204eccfa8a4
  - path: plugins/dvtp/skills/coders/scripts/usage_capture.py
    sha256: 25487df772f08a32a5887b6402c5f94564f99ecc4e1e58865a5a9423b7199350
  - path: plugins/dvtp/skills/process-milestone-phase/references/review-tool.md
    sha256: 17f23c929aa6122df903097f81218d2dd412b4e4629ba9840a90f6b0c4cdd642
  - path: plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py
    sha256: 43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8
  - path: plugins/dvtp/skills/process-phase/references/review-tool.md
    sha256: 17f23c929aa6122df903097f81218d2dd412b4e4629ba9840a90f6b0c4cdd642
  - path: plugins/dvtp/skills/process-phase/scripts/review_tool.py
    sha256: 43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8
  - path: skills/coders/SKILL.md
    sha256: b1b48e47a55e7ff092e7a5ed7ac8564cdeb21f370487c6bff606d1ff3879e9b8
  - path: skills/coders/scripts/usage_accounting.py
    sha256: 93b1db7f837556e9680a6713af4791a52ffa85a95f869255ed205204eccfa8a4
  - path: skills/coders/scripts/usage_capture.py
    sha256: 25487df772f08a32a5887b6402c5f94564f99ecc4e1e58865a5a9423b7199350
  - path: skills/milestone/process-phase/references/review-tool.md
    sha256: 4f3f21c821c3f2623759ccc00c01f8437b5a3432e81a1f24b83418a1cb829981
  - path: skills/milestone/process-phase/scripts/review_tool.py
    sha256: 43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 66a91e2f72a27767f72e38913745e878a51c9e819bfb689b59375ceae3b0375d
  - path: tests/test_plugin_parity.py
    sha256: f3b0ae9c547a05575d90d3d420ae53bba47f9b624786886dc3f530fc98b5999a
  - path: tests/test_review_tool.py
    sha256: 28c49585e42cac5ba4acd7ad96cc5537d31e1f069ba2d1f24e9d6be26702657d
  - path: tests/test_usage_accounting.py
    sha256: 327aefe268a2d8c306f3568ab050be7ee19b74b058d785a3fe77e8990cdca026
  - path: tests/test_usage_capture.py
    sha256: d948eb182448c0e514924636fd33fd8bd9ce175e19ace8b105a46941f787bf7f
  - path: tests/test_usage_reporting.py
    sha256: a6080fc78316fadd004a632d8ee299416a1299b1f856712093ed1ad99162d711
---

# Accounting for helpers and reviews

## What shipped

O4 registers opted-in Codex JSON helpers and persists evidence before disposal. O5 binds the reviewer to one writer in both workflow paths and keeps unsupported agy usage separate. O7 ships both plugins, paired probes, guidance, rollback controls and digest replay. The driver gate stays independent. The owner approved D1–D4 and estimates in [the gate](notes/phase-2-gate.md) at 66d3b4a3. Phase 1 O2 remains the native control.

## First useful result

The combined family initially failed in both installations at 85e45b9a. The same selection exited 0 in 14.34s after the first capture, watcher and accounting edits. Both delivery orders reproduce 158 fresh input, 42 cached reads and 28 output. Four of seven attempts contributed. See [replay evidence](notes/replay-evidence.md) for gaps and the offline replay.

## Review and implementation findings

The first targeted launch selection had 26 failures. Six expanded cases subsequently exposed an identity collision and fixture reuse of immutable snapshot paths. The corrections distinguish provider identity from local ordinals and allocate separate snapshots. Eight mutation failures preceded the new paired probes. The broader commands below cover these regressions. The reach comparison initially lacked 105 cumulative and 78 local obligations. f4fb0816 adds their evidence.

The owner replaced independent review with [driver self-review](notes/phase-2-self-review.md) after both agy attempts failed. No finding was returned by either attempt. No blocking defect was reproduced by the driver. [Intake](notes/auto-intake.md) retains the amendment. No external review is credited.

## Refuted premises

An ordinal within a stream does not identify a provider response across histories. Equal counters can represent distinct calls. The history collision and response proof controls now exercise this distinction.

## Refactoring review

Refactors EXECUTED. Shared atomic journal persistence and terminal receipt settlement. Kept legacy decoding separate. See the self-review for the three component suggestions and reasons for declining them.

## Measured cost

[Actuals](notes/phase-2/actuals.json) compare 66d3b4a3 to f4fb0816 on the original approved spec. Added lines against approved ranges were 5019 source (1290–2570), 1200 tests (650–1150), 20 fixtures (45–160) and 3350 generated (1400–3200). Source includes 2770 reach evidence lines. No category exceeded twice the high estimate. Verification records follow that measurement.

## Measured implementation

One qualification and eight implementation turns used the approved controller. All nine completion rechecks exited 0. The [redacted measurements](notes/phase-2/measurements.json) contain 215 implementation observations and no trace issues. The supervisor applied the measured edits, rebuilt plugins, synchronized pins, maintained the component index and recorded verification.

    dvt-python usage_capture.py check --journal JOURNAL --repo REPO --milestone delegated-token-accounting --phase phase-2 --harness codex --session SESSION --completed RUN_ID

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. Here the reviewer was the driver. The original independent review requirement was changed by the owner. Synthetic checks cannot establish live provider coverage. One opt-in test was skipped. The release status exit of 1 indicates readiness at the tested base. The checks used beast-3 at 2167cfd7 and f4fb0816 with origin/main pinned to 0d47df77. The range also exited 0 at 588c771c. No integration claim against a newer main, publication or hosted checks.

## Open questions

- At close verify the combined case, carry forward unsupported and unknown usage and disclose the review exception.

## Gate output (verbatim)

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py -q
    387 passed in 738.40s (0:12:18)
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_governed_completion.py tests/test_review_tool.py -q
    469 passed, 1 skipped in 2187.77s (0:36:27)
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k parity -q
    389 passed, 73 deselected in 4023.94s (1:07:03)
    exited 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=62d1476aff51b0e6ec59712b58c6d747a31f19d6d4865da6a53a80ba2b714672
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py::test_delegated_launch_family -q
    2 passed in 28.60s
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_reporting.py::test_delegated_legacy_readers -q
    2 passed in 10.86s
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (0d47df7): 77 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base d3b539d9 --strict
    changed against d3b539d9 (d3b539d): 46 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    uv run --no-project --python 3.11 python devtools/release_plugins.py status
    0.2.49 is ready: after the merge, run `release_plugins.py tag` on main
    exited 1

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    component search exited 0
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/delegated-token-accounting/notes/phase-2/reach-start.json --summary
    enforced cumulative: 105 obligations, 0 missing
    enforced local: 78 obligations, 0 missing
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    skip: phase branch checker not installed
    exited 0

    review_tool.py status .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r1
      problem: the review failed (agy did not return a usable single-review stream)
    exited 1

    review_tool.py status .planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2
      problem: the review failed (agy did not return a usable single-review stream)
    exited 1

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py::test_delegated_launch_family -q
    2 failed in 2.99s
    exited 1

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/delegated-token-accounting/notes/phase-2/reach-start.json --summary
    enforced cumulative: 105 obligations, 105 missing
    exited 1
