---
milestone: consumer-readiness
station: phase-2
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-14
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit.py -q"
    exit: 0
    output: |
      63 passed in 67.93s (0:01:07)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_usage_accounting.py -k 'survey or replay' -q"
    exit: 0
    output: |
      12 passed, 176 deselected in 6.30s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'audit or feature_mutations or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q"
    exit: 0
    output: |
      74 passed, 296 deselected in 1561.52s (0:26:01)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      WARN `--no-project` was provided, but no project was found
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: |
      WARN `--no-project` was provided, but no project was found
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=2c9240423adc2cb208ad69d9830c8a498a459425a67c04aa8586731fdb5749d1
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      WARN `--no-project` was provided, but no project was found
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
    output: |
      changed against origin/main (f1b498d): 184 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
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
      check: 10 commit(s) checked after origin/main, 0 refused
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit_bounds.py -q"
    exit: 0
    output: |
      61 passed in 100.93s (0:01:40)
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 --strict"
    exit: 0
    output: |
      changed against 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 (49d7b0c): 74 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state \"$M/notes/phase-2/reach-start.json\" --summary --output \"$B/p2reach-final.json\""
    exit: 0
    output: |
      enforced cumulative: 143 obligations, 0 missing
      enforced local: 3 obligations, 0 missing
  - command: "$X \"$COD\" check --base 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 --pending \"$C/record-msg\""
    exit: 0
    output: |
      check: 4 commit(s) checked after 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6, 0 refused
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "Hosted Linux and macOS matrix on merge of the numbered close record or workflow changes into main"
  reason: "The focused selection covers this phase. The workflow did not change."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 0102bf98e75e99648bc5f2e44ce8c853c6600139f3c31ffee8bd61d78f56fd7b
  - path: .devtools/components/decisions/0ce30d16d37f4739acd13f2172854942.json
    sha256: 75d20719be9de92c1c166e4c7a108e14d98e00e305b494e7930f989b23519e9a
  - path: .devtools/components/decisions/3b266a187e0a4000a7e6db186a502947.json
    sha256: f6cd713cf62173f884da512465efe3ae10706d99e6a0a7502a5f8a7fe7f4ae22
  - path: .devtools/components/decisions/7c8076c0904c47aaaaa743d14cd3e49a.json
    sha256: 21d7d3912747a1034d866e12f0e906926c8fe7bdb99cec7f22d161f7a7bf276e
  - path: .devtools/components/decisions/82b9e15ab9aa4861a5b1418de0fb12d2.json
    sha256: 07304e1a60805c0ac2be10e6d4ffdf0f65db85eb91e89b1c3270f2d0bef478dc
  - path: .devtools/components/decisions/edba1cc7357949bf95153340b9f8deed.json
    sha256: fd8805e6985fda3018a4c3e314cf050e87c6f241a394ac3dae5abe7ac35e7ea2
  - path: .devtools/components/graph.md
    sha256: d88f158c04dbd828305ad52f59f6ee6d2fe889757048f2265db58be2d4009b66
  - path: .devtools/components/modules/_root.md
    sha256: 33cb24186e8bb3e6bed9fced31fe0c281ca668660ed18cb76cc88ed9c485ea3d
  - path: .devtools/components/modules/skills.md
    sha256: 99fb92da191aebb998e1b2960b1df0084cab5c9ddb03c7c3959f5c895a04b90d
  - path: .devtools/reach-evidence.json
    sha256: 879130d3b9b9c062190399ed1a678ec032d0af8e08611db80834c3b69918f652
  - path: .planning/milestones/consumer-readiness/001-plan.md
    sha256: 29e0a812bf8434a71b9639b8e292c98525d689e4eae7f8523b7564e423e14670
  - path: .planning/milestones/consumer-readiness/evidence/phase-2/admission.json
    sha256: f870262206a0ba5ee67830fc44c87b7c417dc7588f18fa98472d1450c0fb2956
  - path: .planning/milestones/consumer-readiness/evidence/phase-2/issue-attachment.md
    sha256: 474fea16a1448e71fe47fe567fa1776cec66ab196e615c87a5d1773f24a87ffe
  - path: .planning/milestones/consumer-readiness/evidence/phase-2/public.json
    sha256: dd275d35870a6ab5314a02249ee01291bc6985914a53133f936be8f3ad989984
  - path: .planning/milestones/consumer-readiness/evidence/phase-2/reach.json
    sha256: 9de9f812353ec67a31f348a41085c6f8e915351e5e84c94ad4ca3990bf373d40
  - path: .planning/milestones/consumer-readiness/evidence/phase-2/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/consumer-readiness/notes/auto-intake.md
    sha256: 125ae746ad68bd3c213a278aac5d3d01ce766b945e6080cfca82e6c7862828fa
  - path: .planning/milestones/consumer-readiness/notes/consumer-readiness-plan.md
    sha256: c5986fa6389c8b32bf0274d3bcc4d4d175edf617ca10a3ddb10f99607d2a0a99
  - path: .planning/milestones/consumer-readiness/notes/phase-2-ruling.md
    sha256: 91d1f228a294ab68b91308bbdfc59117bf440419483e2addd70fe78a40d04628
  - path: .planning/milestones/consumer-readiness/notes/phase-2-source.patch
    sha256: d3e7398c2882cae94f96139247c38b5ed541d69d948e428f75d6be0556810849
  - path: .planning/milestones/consumer-readiness/notes/phase-2-spec.md
    sha256: dd10d6963ac604a84861e57b5a914aaa5489b2fc13ddecc40277640deae34759
  - path: .planning/milestones/consumer-readiness/notes/phase-2/reach-start.json
    sha256: 9971cf488b2d5962ac47b1939f8a445e5c696fd12240d062ff5205bc5d33d8a3
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 80b83d7a3ad8f97b185b3d54304a16e072c04ee0da49779a8102e09bad87a409
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 2c4f6f5e8b010c71a78940c7cfd74a8bbf4a1c3c5c8d4b8d3b8ae1e1b5d6fa96
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r1/brief.json
    sha256: 9bdcd32355763cb7833e38779aebe5ccadb71c6027241dd8c9aa0a3325f7b791
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r1/review.md
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r1/run.json
    sha256: 5915b9c4de2f8d3cf68c3d0879e36529b8290c3e393f65e9fe2c3d7cef8b43d1
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 467c3b66997b7daaf3dc53a77b2172f0de8944bb761694dbc451ee3fb7f8cdea
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: cbfea3e737af0c704ffd583f7bac65f654e4f960b405cc419ca63d5751c8ad27
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r2/brief.json
    sha256: a2ec389336dddc91089e6dafe9d3ac8e8484073dd5f13ec9b20dda4239d85e49
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r2/review.md
    sha256: 4f214067461e10939cbc863f1e7beebd4a11357c2cae502bc11bc3dbe25f8557
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r2/run.json
    sha256: 6ec9fbc4c5c34cf0a2b0d08cd25c1f818e78108425e8a3324a1cd91fe7b0b578
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r3/BRIEF.md
    sha256: 1e00943f0fdc6894aaa84e77c572b7c8103a3e61e2d82fa4fdcdb95ed090874f
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r3/FINDINGS.md
    sha256: a0785e4057dd5e441266f975283bb0afda0152ce1a4c7975818630a4b1f3ac00
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r3/brief.json
    sha256: 58c44eba41f8573645be061efb9ab07da68a5213852355b8dbad580f57781a35
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r3/review.md
    sha256: 5619171814edd987e731db1e733fbcd1e0a4e243a54f6cf50c421beb08b82ac2
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-2-r3/run.json
    sha256: 97a63483b18b9da7492302797b52147a23e13650db2fbdcdd0cccb2a848bc2ba
  - path: devtools/PLUGIN_VERSION
    sha256: d8f3e6b0f7817c4ad634608dc673833c04c255c7ad2ef87ece9a443579553d25
  - path: devtools/ci_local.sh
    sha256: 1f54b68860a92cebaf92f8abec81e14b0623045f6178172b10b63808e3067923
  - path: devtools/plugin_inventory.json
    sha256: 06035dce3fbd5e1bd87a80cb2086602b7844cbc84eda35fab8a841c7691d20cc
  - path: devtools/plugin_parity.py
    sha256: 93a39244aa1753fbd3c695ecec28c5031a543d7e15d02969d149b984b9b6032f
  - path: devtools/release_plugins.py
    sha256: 22119fbf9241277168711eb4fbe661e929bc9d5d225b4056574a1a655d56d20e
  - path: docs/adopt.html
    sha256: 9caca3da9c8abafee60b7f5e155f2ffe0820a28588144db7ee6c3e4055b2c0f6
  - path: docs/token-accounting.html
    sha256: 4fc1dd9fe6b82ef5cbc87c260e5e7af7f5522434f76cd2c83f9206bb47b991cd
  - path: skills/commit-checks/SKILL.md
    sha256: 9b5431bc51e735e4d391e02567bd0a0141999757ce20f894b4d4c7129477a7c9
  - path: skills/commit-checks/scripts/audit.py
    sha256: e5daa9517a38c7ef8aa2619180fe38bdbe1a19d34c9d9dae58320709f56713c6
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: be1b96d4f5832726f0280375272827441648f38b9a6d799cd758c2a4e7a8b0c7
  - path: tests/test_consumer_audit.py
    sha256: 38cec8525c56b2eb94f454ba90adc64cc4f600f1bbbe570bdacf4ff314f00174
  - path: tests/test_consumer_audit_bounds.py
    sha256: 15071f6e46b1c2210aa5bdc0e1e81b7ed615784e2aa518463b285babe05c8314
  - path: tests/test_plugin_parity.py
    sha256: cd72593c73a551c81b7e425f39e7cdfbb60887bbfd41d4dcddc71c540ec0e698
  - path: tests/test_plugins.py
    sha256: db80eb9616e3ba4ad15351522def252962cf6f30de3d73d9e5b959ba728ca8bc
  - path: tests/test_release_plugins.py
    sha256: 9a16f6d3bf2add40b5bb67ecbfdb3954ec9edce40a8fa2af37a121d40658bd90
---

# Claim

G2 reconciled three repositories, two public checkouts, four admitted client pairs and one excluded private repository. The runner at c49ca267 reproduced all four individual reports. All selected gates below exited 0.

## What shipped

The delegated approval at dce821f6 binds T1–T7 and the owner-confirmed roster. The shipped audit.py validates explicit roots and separates passive setup from bounded probes. It evaluates manifest and receipt evidence without importing history. The shared skill and both guides cover the private and public views. Both rebuilt plugins carry candidate 0.2.19. The inspector remains the Phase 1 dvtm archive at 175b8a44, version 0.2.17. The ruling records its paired package digest. No consumer version was inferred from either candidate.

The new source file has 770 lines against 450–800 estimated. Tests and fixtures added 1,193 lines against 350–650 estimated. This includes independent subprocess controls and linked-worktree, replay and parity cases from the review. Generated copies add 1,730 lines. The public export is in evidence/phase-2/public.json. The issue attachment stays local.

## Measurements

With the approved T1–T5 and T7 controls in 3aed44f9 the absent runner produced 59 failures and four successful controls. Before the catalog update V3 exited 1 on two installed assets. Setting the shared file mode to 0644, rebuilding and adding the 177th expected file restored exact comparisons. The extra boundary selection covers worker isolation, public code near sensitive directory names, redirected metadata and substituted readers.

The two public clones were depth two, target origin/main at HEAD, on 2026-12-14 UTC. With the approved inspector each roster invocation and each of four individual invocations exited 0. Commands used the installed dvtm launcher with -I -B and audit.py --inspector PACKAGE --target origin/main, selecting --roster FILE or --root DIR --harness CLIENT. Redacted invocations appended --public. Single-checkout rows equaled the roster rows after positional renumbering. The public output of 0.2.18 and 0.2.19 was byte-identical. Checkout 1's doctor exited 1 twice. Checkout 2's doctor exited 2 twice on the internal planning alias. The independent index and graph probes reported working on all four rows. No consent for history means unassessed. The private roster, revision identities, original doctor observations and raw rows remain outside Git. Only the holder of those files can replay their identity checks.

## Gate output (verbatim)

The summaries below follow V1–V11, the additional boundary selection, the phase-base comparison, reach and pending attribution. V6, V10 and the final reach command ran on beast-3 against the identical Git tree with an isolated Python environment and the project's pinned GND revision. The phase anchor was restored from the originating checkout and the gate script matched the released SHA-256. B denotes that temporary workspace. P is released dvtm 0.2.14, S its skills root, X its launcher, COD the coders tool and M this milestone. C denotes the private evidence directory.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit.py -q
    63 passed in 67.93s (0:01:07)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_usage_accounting.py -k 'survey or replay' -q
    12 passed, 176 deselected in 6.30s
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'audit or feature_mutations or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    74 passed, 296 deselected in 1561.52s (0:26:01)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped, sha256=2c9240423adc2cb208ad69d9830c8a498a459425a67c04aa8586731fdb5749d1
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 184 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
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
    check: 10 commit(s) checked after origin/main, 0 refused
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit_bounds.py -q
    61 passed in 100.93s (0:01:40)
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 --strict
    changed against 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 (49d7b0c): 74 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state "$M/notes/phase-2/reach-start.json" --summary --output "$B/p2reach-final.json"
    enforced cumulative: 143 obligations, 0 missing
    enforced local: 3 obligations, 0 missing
    exit 0

    $X "$COD" check --base 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6 --pending "$C/record-msg"
    check: 4 commit(s) checked after 49d7b0c83acd7823e8b00eb91fbbe8a586968ba6, 0 refused
    exit 0

## Implementation coverage

The supervised Codex session resumed with its original identity and native hooks off. The arm command exited 0. Each usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-2 --journal "$J" --harness codex --session "$SESSION" matched a completed check with --completed "$RUN". Identifiers remain private. The table covers implementation turns only.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 12 | 0 | 0 | 41 | None |
| 13 | 0 | 0 | 74 | None |
| 14 | 0 | 0 | 36 | None |
| 15 | 0 | 0 | 8 | None |
| 16 | 0 | 0 | 51 | None |
| 17 | 0 | 0 | 70 | None |
| 18 | 0 | 0 | 58 | None |

## Review and disposition

One reviewer is one reviewer. The owner switched providers during r1. Claude exited 143 with no response. The first Gemini response identified packet truncation and could not assess the implementation. The owner authorized a replacement within the sixteen-call ceiling. The released helper's spec transport carried the authored phase diff from 49d7b0c8 to e4bb9dd0 as a named patch, alongside the spec and public evidence. Gemini 4 Neon High confirmed the last changed test and found the attachment consistent with the redacted rows. Static review requested changes. The regression set in 74d95444 produced 27 failures and 20 successful controls. See the third ledger for all six dispositions. The later repair and attachment wording clarifications carry no independent review. Seven total calls used, including the interrupted and truncated attempts.

## Refactoring review

None needed beyond the changes tested here. Both interfaces share the same checkout probes. The static workflow parser and the public projection have distinct jobs. Isolating the worker retains the read boundary across trusted readers. General discovery, raw usage import and cleanup helpers would broaden the permissions and do not replace this explicit roster contract.

## Refuted premises

A parent process guard alone did not cover a reader in a child process. The worker positive control in tests/test_consumer_audit_bounds.py observed the caught read at exit 0 with the original trap and 97 with the independent child trap. A PR trigger and unrelated range text also did not establish a range check. The F1 cases in that same file disproved both directions.

## Boundary

Public clone observations cannot establish user installations, live hook execution or required PR enforcement. Static wiring stays bounded to recognized forms. Reread leads are shallow-history observations. The empty attribution range, external inventories, unsupported layouts and unavailable inputs cannot prove completeness. No private consumer was accessed. No posting, payment for trials, publication or hosted matrix. The developer repository's project rules and branch checker were skipped by the range checker.

## Open questions

- Phase 3 must distinguish safe internal planning aliases from unsupported paths while preserving the frozen refusal. Do not rewrite a consumer.
- Phase 4 owns fresh-turn proof and bypass tests. Phase 5 owns live setup. G7 must compare the same four keys and preserve the exclusion and recovery scope.
