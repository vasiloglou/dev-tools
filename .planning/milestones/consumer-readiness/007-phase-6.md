---
milestone: consumer-readiness
station: phase-6
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-6
date: 2026-12-14
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_trial_comparison.py -q"
    exit: 0
    output: |
      66 passed in 110.26s (0:01:50)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_coders.py tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_usage_reporting.py -q"
    exit: 0
    output: |
      143 passed in 94.47s (0:01:34)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'trial or comparison or coder or usage or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q"
    exit: 0
    output: |
      81 passed, 333 deselected in 236.97s (0:03:56)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      (no output)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: |
      (no output)
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 46 executable pairs, 0 skipped, sha256=eefa77e9afd95566f327b335940953412c7f7fa48bd24dc7c0f1f88312229002
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      (no output)
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
    output: |
      changed against origin/main (f1b498d): 467 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      search rules: no new findings
      component search exited 0
      skip: project rules are not configured (project_rules is unset or false)
      skip: phase branch checker not installed
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: |
      search rules: no new findings
      component search exited 0
      skip: project rules are not configured (project_rules is unset or false)
      skip: phase branch checker not installed
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main"
    exit: 0
    output: |
      check: 26 commit(s) checked after origin/main, 0 refused
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_usage_accounting.py tests/test_sync.py -k 'execution_trial_and_rehearsal or execution_same_number_and_shared_pool or coder_pool or sync_noop or summarize' -q"
    exit: 0
    output: |
      16 passed, 806 deselected in 113.33s (0:01:53)
  - command: "python -B -m pytest -q -s -p no:cacheprovider tests/test_trial_comparison.py -k 'matched_implementations or failed_trial_and_partial_coverage or trial_import_comparison'"
    exit: 0
    output: |
      4 passed, 62 deselected in 19.45s
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 --strict"
    exit: 0
    output: |
      changed against 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 (6abb8da): 78 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state \"$M/notes/phase-6/reach-start.json\" --summary --output \"$B/p6reach-final.json\""
    exit: 0
    output: |
      enforced cumulative: 170 obligations, 0 missing
      enforced local: 4 obligations, 0 missing
  - command: "$X \"$COD\" check --base 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 --pending \"$C/record-msg\""
    exit: 0
    output: |
      check: 4 commit(s) checked after 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8, 0 refused
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "Hosted Linux and macOS matrix on merge of the numbered close record or workflow changes into main"
  reason: "Focused checks cover this phase. Hosted CI runs at close on main."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: f9da690e77a7a6394e55adc6dcfb9018841c401d522a9c892cc084f0c0dca680
  - path: .devtools/components/decisions/06a3006397864b20979dfc403bea3cdb.json
    sha256: 4a9cc90bc0c6823b31301f0b1f65a9fde105a592f56d37ed4d7b0ecc827d0438
  - path: .devtools/components/decisions/12bb2639e080401ca03f23a77110ddb3.json
    sha256: 89fc049b97b4711468bd1dcc5f64d7ee7db4ca9c6d4ef1016aa807ec41c2a328
  - path: .devtools/components/decisions/3157b5e319c647aba4e9df32dd6f5330.json
    sha256: 70fb459ba3eb2edd61a4f3f59bf2074e6aa0ac7c1282f71360e95b8c889ea92c
  - path: .devtools/components/decisions/5ae2a6424dc848219499c604b999f1ed.json
    sha256: 8abc2725b68e83c166e047a1382ea3532d9a2194558e2d5a4aef817e20359d6e
  - path: .devtools/components/decisions/710f4e87ef4e4684afab8a903786ec0f.json
    sha256: 5500621737c061420e89565cb8deaf2c578d22ee7a79f88e310dda65bf422df2
  - path: .devtools/components/decisions/7440eb6f4f17455f87eb5271ee778881.json
    sha256: c09aa666ce1ba5f21e88d3aed8c13ae8ffbaa065d7b6e217d2373148c87183cc
  - path: .devtools/components/decisions/7e0931348e794a83bd47d68d316ca692.json
    sha256: e803489c68e6d9708398ff6371cc8a9c281f1b6bc1262205619ba4649da8099f
  - path: .devtools/components/decisions/886096b12f4c4857a21632edd22f5366.json
    sha256: 80fc49adab0e5222b2a56f13e1e3b8a450b18ba8e62ebe1cfa9795e5f5398ca1
  - path: .devtools/components/decisions/906e085b573142d4a0ac8d4f46a97b0b.json
    sha256: 252ea9859b69314ac5e71b7e5b161669591f1eaeac44b200f52428e9e2cf73a0
  - path: .devtools/components/decisions/d200076906d343dd945b360bc93326e3.json
    sha256: cc80dd0d117e2525fdfbfc03ce280715209089ef1869cb7c536e844ef11521d8
  - path: .devtools/components/decisions/da350e9b06a54caabacd33bd8cbcf97f.json
    sha256: 800388db0421c56378a164bf08d3bd41e93cf676c19d351fb80153282db0353e
  - path: .devtools/components/decisions/ed4b0ac07c764c5eaacb107a0bdf8001.json
    sha256: 2591170c25f7e311e8e2032bbe70f23223455a9bf07cb8bb101489e3c0ea67a9
  - path: .devtools/components/decisions/f4379c8cbf8d4167aa09d7b96f5f6f7a.json
    sha256: b7a007c2cf794ea867306689a5b6dc4d6f9e4b02c8ddadd72734f72899a1bc19
  - path: .devtools/components/graph.md
    sha256: 9fe5f746744427cbd27d54237a2ce1e5f3556b60131a1d710b733923c7fecd81
  - path: .devtools/components/modules/_root.md
    sha256: e767170b7e6818567a840db4f20163b2d843296da86e934a01cbd7a09827efb5
  - path: .devtools/components/modules/skills.md
    sha256: 6ab28d6ff5a7716fc717fff9117783b1d807129ccfe8fb092352c1061f55d230
  - path: .devtools/reach-evidence.json
    sha256: d54746c13286fc4a87c3170e29e31d5fedd3c09888d8aacef6a15e6ef0bfda8a
  - path: .planning/milestones/consumer-readiness/001-plan.md
    sha256: 29e0a812bf8434a71b9639b8e292c98525d689e4eae7f8523b7564e423e14670
  - path: .planning/milestones/consumer-readiness/evidence/phase-6/admission.json
    sha256: 5ee32b0cb7cb66e3eb9e5e853ffc159d4533b3f5f9ee8c2e7de9f71c4f0fbf68
  - path: .planning/milestones/consumer-readiness/evidence/phase-6/example.json
    sha256: 67afe5b193b8a9478e4a3ca578f81fd7f787308a3b295b19fd99faa0878c3190
  - path: .planning/milestones/consumer-readiness/evidence/phase-6/reach.json
    sha256: 0ac804e7f7ddf8f2a6538fd4ed062fb04f798cb56211e4d13322d878395753d8
  - path: .planning/milestones/consumer-readiness/evidence/phase-6/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/consumer-readiness/notes/consumer-readiness-plan.md
    sha256: c5986fa6389c8b32bf0274d3bcc4d4d175edf617ca10a3ddb10f99607d2a0a99
  - path: .planning/milestones/consumer-readiness/notes/phase-6-r1-source.patch
    sha256: ee19dd18b51eee7a78ea51d7fabbe08bbb9c6ea564782cca6294358a49ad6b38
  - path: .planning/milestones/consumer-readiness/notes/phase-6-ruling.md
    sha256: f4327cd803f7e26a2d452e052334cf23e0466e71535776aa5d5f8b6060bc48ae
  - path: .planning/milestones/consumer-readiness/notes/phase-6-spec.md
    sha256: 648e8ea5909367df5854983ccc75db1e6a1f4bcd3b58b9c21e847fcd21b5ffbb
  - path: .planning/milestones/consumer-readiness/notes/phase-6/reach-start.json
    sha256: d43aa905818f10a9e9890b5319293a06838149ca3c0a909a366d53fb9ed85b2c
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-6-r1/BRIEF.md
    sha256: 02ef01b3c7af278f75ab3f3d8f969437c74be096db5c48f2e4f96182342bb5bc
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-6-r1/FINDINGS.md
    sha256: abc74eed4298fd8e9fab2c4dbb4e88c0a4fe581920b5d03c194559a1c3dceed1
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-6-r1/brief.json
    sha256: c8ca308ed750356aedc1bba12b320feb99065b867246eaea936c17131cf0d334
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-6-r1/review.md
    sha256: d708ef19b3975208fbe59c0bacdf5baeef09e87d7389e393a7ac12aa7281f7c5
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-6-r1/run.json
    sha256: 4660c11328286f1e8e55728f9c3b4486399246a6aa6cd7b7392839c450150476
  - path: devtools/PLUGIN_VERSION
    sha256: 636418acc9d222c5da1706a876f2052fcc1f1f8599fb131cbeb514344a0dbe93
  - path: devtools/ci_local.sh
    sha256: faa66668fcb49d76b8db16b48aea79b9d02edc89d3b5c156897e60bcba2079c6
  - path: devtools/plugin_inventory.json
    sha256: c338eba50b6ae114af9343fb513152ce085ab4db38c3375a6081d023c9a5064b
  - path: devtools/plugin_parity.py
    sha256: 7716e2fe577b73d248e31d3f91ff11fc43a2384a4407775dff8312ca78ea3448
  - path: devtools/release_plugins.py
    sha256: 4d1de8c86450a97db3572d2c1188c3a0c51152716ba9c92771c8b74c83c51746
  - path: docs/coders.html
    sha256: c571a802381ac6ad1a3466c4d88b6f1df9720d3f9310c764ba81c43d89ba4481
  - path: docs/milestone.html
    sha256: 5d610d78601e6a51b5c337224cea8abdfd27e240ca1fd7d5790b79d7d55c8822
  - path: examples/trial-comparison.md
    sha256: 6e703d13da7f54e020fff59b9cb4263d38c5546a499ab632c5ef7c99543c9a59
  - path: skills/coders/SKILL.md
    sha256: 966f5056aa1f52aa4f9625267e8786c1121466e1c248c3867118b181af854363
  - path: skills/coders/scripts/coders_tool.py
    sha256: 37ad98b96039db7f196c8688839a8cc25e2c915f888a96493132f711dc3fad2f
  - path: skills/coders/scripts/trial_comparison.py
    sha256: 6091ddc56f1026a6f217f5ef5d7b23630d19623f2c8173ed89dcc7789517e504
  - path: skills/milestone/process-phase/SKILL.md
    sha256: c5f17790829158c328af27b27e9cdb7ba21e7793b252ba876ff35d92ef22e0e2
  - path: skills/phase/process-phase/references/implement.md
    sha256: 8a0110b7be175877b299f2df23c2c73c3cf8d7f354e6a95b10eee504f2048ab2
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 9f2e3a7dd1fa14bca62e485dc8667df34f17e83797167254748a656955919036
  - path: tests/test_plugin_parity.py
    sha256: d9b2ca4bc7441321b026f924cbc5df68ee7a4681df1432b5ef46e2ba7b3371ee
  - path: tests/test_plugins.py
    sha256: 1db562b279646b0deffd65a02a78cb64e298a0278fab92bdb23ac70c2d08842a
  - path: tests/test_release_plugins.py
    sha256: 0f04e3108505e109a2aae77396695449e9b30d836e20e838027f5d73edf072a4
  - path: tests/test_trial_comparison.py
    sha256: 800ac25b6284579c4dd927b152ca998955b63a921a4a53b628af21364c3a9f5b
---

# Claim

G6 exited 0 on the isolated roadmap and milestone cases at 482f65ce. Two implementations of a locked brief have explicit outcome, size, elapsed time, reproduced findings and observed token coverage. A comparison cannot authorize spending, selection or patch adoption.

## What shipped

The delegated ruling at 3eae3f67 approved T1–T7 before implementation. trial_comparison.py binds the existing trial and import path to committed inputs and private run evidence. Milestone replay follows approved trial_of assignments through the original wave admission and candidate commits. Both use the same matched-pair summary. The command preserves older unmeasured evidence, checks local consent and reservations and reports exclusions. The ledger, private evidence directory and commit attribution retain separate authority. See examples/trial-comparison.md and the coders and milestone guides. Both local plugin candidates are 0.2.28.

## Measurements

At 9ec13717 the old CLI counted a task match without the locked result. The legacy control exited 0 and three comparison assertions failed. The 97719e2f implementation also ran a 170-case additional execution, usage and sync selection on beast-3, exit 0. After review, V1–V11, the applicable caller selection and the public example ran again on the repaired product. The example in evidence/phase-6/example.json preserves two synthetic reports. Git independently counted +2/-1 and +1/-2. Both test exits were 0 in the first pair. In the second the trial exited 1. Both pairs have outcome coverage one. A missing review and unknown cache writes reduce only those denominators to zero for the second pair. Zero seconds is the observed integer duration of the local double. No speed or cost conclusion follows.

The implementation added 628 Python lines and tests and fixtures added 967. Documentation, example, inventory and parity changes added 297, above the 250 estimate because the installed checks now distinguish measured zero from missing evidence. The reach ledger retained 6173 rows.

## Gate output (verbatim)

The selected tests, package checks, staged and committed views and reach replay used the isolated beast-3 checkout. The product tree matched locally. The integration target advanced to 43e824be with merge base f1b498de unchanged. The released strict comparison against phase start ran locally.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_trial_comparison.py -q
    66 passed in 110.26s (0:01:50)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_coders.py tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_usage_reporting.py -q
    143 passed in 94.47s (0:01:34)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'trial or comparison or coder or usage or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    81 passed, 333 deselected in 236.97s (0:03:56)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 181 paths, 46 executable pairs, 0 skipped, sha256=eefa77e9afd95566f327b335940953412c7f7fa48bd24dc7c0f1f88312229002
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    (no output)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 467 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
    check: 26 commit(s) checked after origin/main, 0 refused
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_usage_accounting.py tests/test_sync.py -k 'execution_trial_and_rehearsal or execution_same_number_and_shared_pool or coder_pool or sync_noop or summarize' -q
    16 passed, 806 deselected in 113.33s (0:01:53)
    exit 0

    python -B -m pytest -q -s -p no:cacheprovider tests/test_trial_comparison.py -k 'matched_implementations or failed_trial_and_partial_coverage or trial_import_comparison'
    4 passed, 62 deselected in 19.45s
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 --strict
    changed against 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 (6abb8da): 78 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state "$M/notes/phase-6/reach-start.json" --summary --output "$B/p6reach-final.json"
    enforced cumulative: 170 obligations, 0 missing
    enforced local: 4 obligations, 0 missing
    exit 0

    $X "$COD" check --base 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8 --pending "$C/record-msg"
    check: 4 commit(s) checked after 6abb8daab3e3cfd5f371a7c174f76dd53ed98cb8, 0 refused
    exit 0

## Implementation coverage

The authorized supervised session used the released 0.2.14 observer with native hooks off. Arming exited 0. usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-6 --journal "$J" --harness codex --session "$SESSION" returned the live ID. The same check with --completed "$RUN" matched each entry. Private IDs and reviewer and coordinator use are excluded.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 42 | 0 | 0 | 26 | None |
| 43 | 0 | 0 | 146 | None |
| 44 | 0 | 0 | 28 | None |
| 45 | 0 | 0 | 82 | None |
| 46 | 0 | 0 | 65 | None |
| 47 | 0 | 0 | 28 | None |

## Review and disposition

One reviewer is one reviewer. Gemini 4 Neon high requested changes on the authored diff at 97719e2f in the named-file spec transport. The static review excluded generated copies, component metadata, reach evidence and unchanged dependencies. The seven-row ledger covers two findings and five uncertainties. At 1991726e, eleven failures with 55 controls and one separate failure showed the zero-line, contract and tool-policy defects. Six further mirrored mutations exposed parity gaps. The repaired bytes at 482f65ce have executable evidence only. Twelve calls used through Phase 6, with a separate close review still due.

## Refactoring review

Refactors EXECUTED. One file reader returns mode and bytes for full-index replay, and the existing blob reader delegates to it. Both workflows share scoring and coverage while preserving different admission and ownership checks. The focused suite and paired probes exercise the resulting behavior.

## Boundary

The roadmap comparison requires a committed contract with a single locked Python test driver. A verified zero-byte roadmap patch can describe measured work. The native wave gate requires an actual changed path. Private assignment evidence cannot replace attribution on counted history. Retained observations cannot prove supervisor authenticity. No paid trials, consumer writes, live activation, publishing or automatic adoption. The range checker skipped unconfigured project rules and an absent phase branch checker.

## Refuted premises

A common task identifier cannot prove matching inputs. Zero lines can be a measured failure. Unrelated application JSON could previously trigger comparison admission. The pool alone did not enforce the effective set of project tools. Regression cases and the first review ledger show the counterexamples.

## Open questions

Close owns reconciliation of the four frozen keys and the one exclusion. The owner retains native client qualification as the explicit Phase 5 residual. No comparison result authorizes a winner or a cost claim.
