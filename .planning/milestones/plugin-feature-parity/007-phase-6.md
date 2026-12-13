---
milestone: plugin-feature-parity
station: "phase-6"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-6
date: 2026-12-13
gates:
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 -q tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'test_execution_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short"
    exit: 1
    output: "43 failed, 3 passed in 7.83s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 1
    output: "1 failed, 9 passed in 13.50s"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-6/reach-start.json\" --summary"
    exit: 2
    output: "Another git process seems to be running in this repository, or the lock file may be stale"
  - command: "python3.13 \"$RT\" run \"$N/reviews/phase-6-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "python3.13 \"$RT\" status \"$N/reviews/phase-6-r1\""
    exit: 1
    output: ".planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1: phase review by claude (claude-fable-5-2), done, 8 finding(s) in the ledger"
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 154 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 16 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 122 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py"
    exit: 0
    output: "544 passed, 3 skipped in 544.40s (0:09:04)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_round_checks.py tests/test_phase_trials.py tests/test_phase_rehearsal.py tests/test_coders.py"
    exit: 0
    output: "151 passed in 138.63s (0:02:18)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "193 passed in 117.29s (0:01:57)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 14.02s"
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
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-6/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 6 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py"
    exit: 0
    output: "596 passed, 3 skipped in 899.76s (0:14:59)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_round_checks.py tests/test_phase_trials.py tests/test_phase_rehearsal.py tests/test_coders.py"
    exit: 0
    output: "151 passed in 252.99s (0:04:12)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py"
    exit: 0
    output: "10 passed in 20.99s"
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
    exit: 2
    output: "fatal: unable to read tree (af2393cea572bcdb6daf1bc01824e743b0b65daf)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-6/reach-start.json\" --summary"
    exit: 0
    output: "enforced local: 7 obligations, 0 missing"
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
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py"
    exit: 0
    output: "193 passed in 113.35s (0:01:53)"
  - command: "set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 0c2bbf7e --strict"
    exit: 0
    output: "changed against 0c2bbf7e (0c2bbf7): 98 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3.13 \"$CT\" check --base 0c2bbf7e --pending \"$D/p6.msg\""
    exit: 0
    output: "check: 2 commit(s) checked after 0c2bbf7e, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI on main after a numbered close or a change to gates.yml"
  reason: "Phase verification covers the selected consumers. The cross-platform suite runs on its project cadence."
evidence:
  - path: .planning/milestones/plugin-feature-parity/006-phase-5.md
    sha256: 2ab8b0706a10159d8753ec7141ac2e5e67dd358005ab3c7614d135fd2864d174
  - path: .planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md
    sha256: 186b1ba8e92b6c3d070d33b157d814490c788d3bd30f5ec44ee0aeec2a63a88a
  - path: .planning/milestones/plugin-feature-parity/notes/auto-intake.md
    sha256: 83731ec1ee62980830875cf5f6b784870d7f38c33e259ea595f6be728b2f3f5a
  - path: .devtools/components/COMPONENTS.md
    sha256: 243392a0356e5746129041946cc222c8d37547370710cc9ca3d642239dbb6620
  - path: .devtools/components/decisions/7a1e9c7342864d81a01128a32ff0d022.json
    sha256: 97d8d64324615ff523b917aa6ed525bafc012ef1071c73d5c9050031325c1517
  - path: .devtools/components/decisions/b43ceeee08674b28b504f8e15f1d9be6.json
    sha256: c9266f4c1f85f64367faba55e7b503da4baac212e5cc0e88a515e9d5094ab225
  - path: .devtools/components/decisions/e62efc845e1f4a03a93ef71ec6431aaa.json
    sha256: f8979f923dfb606f166adb5921537c5569ec18bd781e2a6c2df2f27ca9228d00
  - path: .devtools/components/graph.md
    sha256: 566d0dcdaea44fe87d0eac14a8f09cb69be0425a90e46a644c8bc71e8a419dd3
  - path: .devtools/components/modules/skills.md
    sha256: 69afc5d5348155fb0cef1411a249a3c483c39c5f080fa71b032bcf9bb5014cda
  - path: .devtools/components/receipts/65b9a5fd2b2c4853b54e66fe6043900e.json
    sha256: 241e0316977f5b4b1810246cf0087d03304b6413fff0b36a3cd461a32d04d439
  - path: .devtools/components/receipts/87ed6cf0ab544cc0bd81f60474853522.json
    sha256: 0487067ceaa9309ce172d33dbd24ddfad3f9dc3508da6fed152951762c8332bc
  - path: .devtools/components/receipts/8e5936411dbc4d3c8e679a3ccf932b52.json
    sha256: e5e104e534df958dbc05862fcdc856e381a35d36cc40113dfa811355cc71c802
  - path: .devtools/components/receipts/bd34bbdd8aa44a7cacfc5471624194ab.json
    sha256: fb5c3aedb2e3d365455863046d4488c9e7c68b7915fec41f37449302a179e2b4
  - path: .devtools/components/receipts/c85f9347ec824fd0b831f5a90024731a.json
    sha256: ff4ccf128be150c3eda387521aa0116fc0134bbba2f21ff569e52636b9f1ecf4
  - path: .devtools/components/receipts/dc1d807d3e25494e84c90ce1af6770af.json
    sha256: cc42116f56b5653fe370eb822059285a5b1b0bf94acda0c4aec5e708311b6f32
  - path: .devtools/reach-evidence.json
    sha256: 4378076ffe7011cecf366e275b3c86b5862089b743e79543c7f8db5a37b33eb2
  - path: .planning/milestones/plugin-feature-parity/README.md
    sha256: eb995b9f5c3425ad8b5b31f8565b8b1a547ce1c284adca269b58620d5426df6c
  - path: .planning/milestones/plugin-feature-parity/notes/phase-6-ruling.md
    sha256: 1d424b844b3b5b2721a13f42f82052cba487d38cdc4414cea1c15624ada8a078
  - path: .planning/milestones/plugin-feature-parity/notes/phase-6-spec.md
    sha256: fcc5f99a58067546014fb25239a892991d508070630c0bda8d13f7bc678cace3
  - path: .planning/milestones/plugin-feature-parity/notes/phase-6/component-review.md
    sha256: 85c2ec4dbd59f69ca7aa1c80abc07b904efb3fb5cdacf7278af219305e1c70dc
  - path: .planning/milestones/plugin-feature-parity/notes/phase-6/initial-tests.md
    sha256: c8e431f530cdf4eaa157abaa87673b780196e0db3ce8499d128a3b77a9f54125
  - path: .planning/milestones/plugin-feature-parity/notes/phase-6/reach-start.json
    sha256: cf15f7889fc5a6ef1abe683991c97440fef31c2fe05175afcfbf9b49afde45d6
  - path: .planning/milestones/plugin-feature-parity/notes/phase-6/readiness-initial.json
    sha256: dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1/BRIEF.md
    sha256: 48ab4919656f3a25d6506cbdc9a06fce1ad896e2fc67128a4322323a33d6ab33
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1/FINDINGS.md
    sha256: 2ec5ea1f55fa958e02735f4d5ec17ba14bc5377fe808947b21530a730e1915df
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1/brief.json
    sha256: e71637190c5d6eda5c63a940e5ff2b85d1f43a8ac799f983f959c6c7612444d4
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1/diff.patch
    sha256: 64a66239b3ef5dfc8b02e6723f8645b528d89488a00fa7430594fe241f680743
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1/review.md
    sha256: 16732b70fe9e52d832af0a5a86c369ca376aeef5c6d1655cfd645bad3eef7915
  - path: .planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1/run.json
    sha256: 57c7d43b1dad36fa0eebbc1a3b765e2420fc6db570e8b445f906e842460e6a9b
  - path: agents/phase-code-reviewer.md
    sha256: 0aabd6b10e76990e79dfc8fc62d3250f5c0d6dca971ac414023471526eab937e
  - path: agents/phase-implementer.md
    sha256: 4a91eee462b319c2e0209483eb3fd6b785ad325bc9fcdd270fca4e9fae910066
  - path: agents/phase-researcher.md
    sha256: 9ec3c66de0a4185411ace8805db25e2102dc847b929e341d9ea3216eed16d128
  - path: agents/phase-test-writer.md
    sha256: 62386f3a8686f6b372bc53011e0c1719842781ff6dc5b2b2375200bb7e9c761c
  - path: agents/phase-verifier.md
    sha256: ab962da29d1cd13b8b0994d32da457a1f32ca849f147c9405a35bf7231159b72
  - path: devtools/PLUGIN_VERSION
    sha256: 011cfdb24c667a75861adfffaabe68e66358d982f437b47270ef09d86c6c6cd7
  - path: devtools/plugin_inventory.json
    sha256: 3fc062c14d26073e6ee12efe6474e25734e63ce58eea3c953c3265e2efeb5ca1
  - path: docs/coders.html
    sha256: c30d78106474f2193d7516581c7db1a0a687ef14f145e99a27f0ec04c56645eb
  - path: docs/milestone.html
    sha256: 50c60f3dfb2ef072d7e65af1732d699e054e234cf3cfcffe6c158ef99dd62461
  - path: docs/phase.html
    sha256: 014598bbc3759b87ae480f170a713697e73d7713e88b4213e1f79d11f565bf9b
  - path: skills/coders/SKILL.md
    sha256: 4d12c7cdb028d5994963b0120f9fe68f72ea86160e556d3ee34187eb07adbd04
  - path: skills/milestone/process-phase/SKILL.md
    sha256: 9e8178acc11a214545ed42e09a1d7e2f5d9d830543a00f5809d9d5042ba37d15
  - path: skills/phase/process-phase/SKILL.md
    sha256: 616960660338c0ae96cc4d6dba198fa03011c8595eff7a4c5175954417e78dd1
  - path: skills/phase/process-phase/references/implement.md
    sha256: c4b3851f6318fc4f2f82c02e914d493a60b2898c46fcebb009b4d93bb0eb423f
  - path: skills/phase/process-phase/references/trials.md
    sha256: f587d397663771318bcab5de3c838020646e424b319058dbfc5edbe88b28c86f
  - path: skills/phase/process-phase/scripts/codex_gate.py
    sha256: c8ce9143b320c8530bd3cd192ab40db5492eca016d9757e6de7d6b8747e27446
  - path: skills/phase/process-phase/scripts/milestone_execution.py
    sha256: 18f445f657c3ce2a59cc04a0541a6afb562d93c185d1febcc6c147812a4ee8a0
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: ece8ecff3a95ea61602a5b3cf54bf97f80eb25c9e179bae21cc1691059f15255
  - path: skills/phase/process-phase/scripts/milestone_tests.py
    sha256: 21fe3c8fc337177e2a47ba62f1576c40995449f800370a4c1c6a6cbcc47d459b
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: ae90fbeb0529ffc66ef3aac06323b7a4d5d457e8287df03869d7aa675507bea5
  - path: tests/test_own_index.py
    sha256: 822efd8da93ff06c9f8b02fe9e079b7dfd7cb5e3017cb1648ad127531a946fe9
  - path: tests/test_plugins.py
    sha256: 4cba9629cb47e082e4eb0074856ab8fb2c685a1c34e8cf917619b0aa34798877
  - path: tests/test_toolchain.py
    sha256: cdb0b9a1e7b8ebd278276e3db6b9817f6b4d697b59e6769ca4357f568a597d60
  - path: tests/test_tools.py
    sha256: 9d1eeca9e4ea3c0952c78f9c6cdaa92b99ab5a84f8104d978663638b7b7e6213
---

# Claim

Both 0.2.10 packages supply execution controls for a native milestone unit alongside existing roadmap waves. The final selection at 8cb3e787 exited 0 with 950 successes and the three unsupported filename skips. The [phase ruling](notes/phase-6-ruling.md) delegated approval of the [spec](notes/phase-6-spec.md) and review amendment. No authority for live trials or payment was used.

## What shipped

- 6A. The five roles, explicit coder and account checks, scoped diff gate, trial and rehearsal controls are available to both protocols. Synchronized fixtures observed a peak of one in serial and two in parallel per installation.
- 6B. Each installation showed ten pre-dispatch denials, one rejected competing admission and zero unauthorized launches or duplicate writes. Receipt, scope, budget, trial adoption and movement checks also exercise the actual committed candidates.
- 6C. Offline fixtures resumed without replay of an accepted wave. Verify original wording, candidate parents, scope and the independent audit decision across histories. The fresh-clone control removes access to the original worker directories.

The initial groups cover 2194087f. See the [observation sequence](notes/phase-6/initial-tests.md) for intermediate red summaries and Git retries. The final module groups report 596 tools, 151 round, trial, rehearsal and coder, ten index and 193 plugin and toolchain cases.

## Gate output (verbatim)

Gate text replaces personal paths and temporary checkouts with HOME and TEMP. Capture lines quote the supervisor. Commands use placeholders for private inputs. Execution used the installed dvtm 0.1.96 plugin as P and this milestone’s notes folder as N. The private journal and full traces remain outside Git.

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 -q tests/test_tools.py tests/test_plugins.py tests/test_toolchain.py -k 'test_execution_ or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short
    43 failed, 3 passed in 7.83s
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    1 failed, 9 passed in 13.50s
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-6/reach-start.json" --summary
    Another git process seems to be running in this repository, or the lock file may be stale
    exit 2

    $ python3.13 "$RT" run "$N/reviews/phase-6-r1" --reviewer claude --wait
    exit 0

    $ python3.13 "$RT" status "$N/reviews/phase-6-r1"
    .planning/milestones/plugin-feature-parity/notes/reviews/phase-6-r1: phase review by claude (claude-fable-5-2), done, 8 finding(s) in the ledger
    exit 1

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 154 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 16 observed usage row(s).
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED
    Phase entry check exited 0.
    exit 0

    $ usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone plugin-feature-parity --phase phase-6 --harness codex --session REDACTED --completed REDACTED
    Phase completion check exited 0 with 122 observed usage row(s).
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    .................s.......ss............................................. [ 52%]
    ........................................................................ [ 65%]
    ........................................................................ [ 78%]
    ........................................................................ [ 92%]
    ...........................................                              [100%]
    544 passed, 3 skipped in 544.40s (0:09:04)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_round_checks.py tests/test_phase_trials.py tests/test_phase_rehearsal.py tests/test_coders.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 138.63s (0:02:18)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    .................................................                        [100%]
    193 passed in 117.29s (0:01:57)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 14.02s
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base ee7f97d64211fa5861da1f1ee7df071f92b4001f --strict --index-only
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.pool matches components.index / skills/components/scripts/components_index.py:base_snapshot (override, path, resolve). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.inputs matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, bind, commit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.project_checks matches components.rules / skills/components/scripts/rules_check.py:index_script (index, project, script). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.review matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (answer, brief, review). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.integration matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:require_dec (decision, missing, require). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.tests matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:tool_env (git, helper, run). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    changed against ee7f97d64211fa5861da1f1ee7df071f92b4001f (ee7f97d): 80 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    lead: skills/phase/process-phase/scripts/milestone_execution.py adds names; see components.rules
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-6/reach-start.json" --summary
    enforced cumulative: 118 obligations, 0 missing
    enforced local: 6 obligations, 0 missing
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 -q tests/test_tools.py
    WARN `--no-project` was provided, but no project was found
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 24%]
    ........................................s.....s...s..................... [ 36%]
    ........................................................................ [ 48%]
    ........................................................................ [ 60%]
    ........................................................................ [ 72%]
    ........................................................................ [ 84%]
    ........................................................................ [ 96%]
    .......................                                                  [100%]
    596 passed, 3 skipped in 899.76s (0:14:59)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_phase_round_checks.py tests/test_phase_trials.py tests/test_phase_rehearsal.py tests/test_coders.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 47%]
    ........................................................................ [ 95%]
    .......                                                                  [100%]
    151 passed in 252.99s (0:04:12)
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_own_index.py
    WARN `--no-project` was provided, but no project was found
    ..........                                                               [100%]
    10 passed in 20.99s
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
    commit checks could not run: git read-tree: error: unable to open loose object af2393cea572bcdb6daf1bc01824e743b0b65daf: Operation not permitted
    fatal: unable to read tree (af2393cea572bcdb6daf1bc01824e743b0b65daf)
    exit 2

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$N/phase-6/reach-start.json" --summary
    enforced cumulative: 118 obligations, 0 missing
    enforced local: 7 obligations, 0 missing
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
    component index: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --base aed65b3cea9cf109d39c97ced2543286e8066186 --strict --index-only
    reread: subsystem.rule_check (entry not edited): its members changed: phase.state
    reread: subsystem.phase_status (entry not edited): its members changed: phase.state
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.review matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (answer, brief, review). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.decision_row matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (decision, lock, re, row). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    changed against aed65b3cea9cf109d39c97ced2543286e8066186 (aed65b3): 48 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)
    component index exited 0
    component search: HOME/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I TEMP/checkout/plugins/dvtm/skills/components/scripts/components_index.py --root TEMP/checkout changed --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_toolchain.py
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 37%]
    ........................................................................ [ 74%]
    .................................................                        [100%]
    193 passed in 113.35s (0:01:53)
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 0c2bbf7e --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.pool matches components.index / skills/components/scripts/components_index.py:base_snapshot (override, path, resolve). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.inputs matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, bind, commit). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.project_checks matches components.rules / skills/components/scripts/rules_check.py:index_script (index, project, script). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_execution.py:Execution.review matches review.rounds / skills/milestone/process-phase/scripts/review_tool.py:freeze_panel_packet (answer, brief, review). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.tests matches cleanup.scan / skills/disk-cleanup/scripts/disk_cleanup.py:tool_env (git, helper, run). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.decision_row matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_supervisor_relock (decision, lock, re, row). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:Milestone.approval_at matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:wave_searched_receipts (approval, plan, receipt). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:run matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:cmd_facts (check, run, unit). Record reuse/adapt/reject.
    changed against 0c2bbf7e (0c2bbf7): 98 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ python3.13 "$CT" check --base 0c2bbf7e --pending "$D/p6.msg"
    check: 2 commit(s) checked after 0c2bbf7e, 0 refused
    exit 0

## Review and criteria

The [independent review](notes/reviews/phase-6-r1/review.md) of aed65b3c requested changes. All eight findings were reproduced and fixed in the [ledger](notes/reviews/phase-6-r1/FINDINGS.md). No blocking finding remains. The review status exited 1 because repairs have no second review. The delegated ruling accepts that boundary under the one-round limit.

## Boundary

Offline workers, no-cost rehearsals and fixture reviewers demonstrate the protocol. They supply no independent human approval, paid launch permission, live client proof or new review delegation. New milestone-wave/2 admissions require permission to retain reviewed candidates, including unchosen alternatives, and prohibit private material. Preserve their parent history. A squash that drops this evidence cannot establish completion. Pending recovery requires the original reservation. No external publication, live trial, worktree transfer or merge into main.

The staged checker reported its project-rule and phase-branch skips. A temporary index lock and a later Git read refusal are documented above. Fresh checks exited 0 without removing any lock. The original snapshot observes the explicit inventory refusal. Full-input and pinned build gates ran separately. The platform suite follows the project close cadence.

## Open questions

Phase 7 must connect final review, private capture, verification and close. Phase 8 must describe which pending work and evidence can move. Phase 9 owns permanent behavioral enforcement. Keep package and staged Git checks isolated from long concurrent worker runs.

## Refuted premises

Re-rendering an old brief with current instructions invalidated accepted work. Private refs also failed to supply history in an ordinary clone. The new proof binds the original question and preserves all reviewed candidate parents. A completed reservation can release capacity even after pruning its old local branch.

## Refactoring review

Executed. Reuse the pool, scoped diff, coverage and decision readers. Explicit audit wording replaces prompt substitution. The [component review](notes/phase-6/component-review.md) records the dynamic load edges and related functions. No further refactor deferred.
