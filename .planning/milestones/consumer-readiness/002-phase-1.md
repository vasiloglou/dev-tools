---
milestone: consumer-readiness
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-13
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_install.py tests/test_commit_checks.py -q"
    exit: 0
    output: |
      260 passed in 884.29s (0:14:44)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_handoff.py tests/test_reach_upgrade.py tests/test_tools.py -k 'phase_entry_uses_custom_commit_checks_destination or example_hook or example_sync or commit_doctor or synced_takeover or sync_noop or synced_mapped or paired_mode_reach' -q"
    exit: 0
    output: |
      17 passed, 981 deselected in 195.84s (0:03:15)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'test_plugin_parity or feature_instructions or scripts_are_copied or no_text_points or paired_mode or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q"
    exit: 0
    output: |
      168 passed, 195 deselected in 1873.11s (0:31:13)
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
      plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=54794c1c52380a96bf88a5ae6cb85df6a1d72756325a9f15a893863f1704c324
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      WARN `--no-project` was provided, but no project was found
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
    output: |
      changed against origin/main (f1b498d): 126 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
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
      check: 6 commit(s) checked after origin/main, 0 refused
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 --strict"
    exit: 0
    output: |
      changed against bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 (bb213be): 113 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "$X \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$M/notes/phase-1/reach-start.json\" --summary --output \"$C/reach-final.json\""
    exit: 0
    output: |
      enforced cumulative: 140 obligations, 0 missing
      enforced local: 17 obligations, 0 missing
  - command: "$X \"$COD\" check --base bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 --pending \"$C/record-msg\""
    exit: 0
    output: |
      check: 6 commit(s) checked after bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67, 0 refused
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "Hosted Linux and macOS matrix on merge of the numbered close record or workflow changes into main"
  reason: "The focused selection covers this phase. The workflow did not change."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: ac73c02bfdabdfa0c68750f6200f41cd2142210e01222dc535a3c2f7bdbdbdbd
  - path: .devtools/components/decisions/2377927a4a8a4785b9a8984cfc28120d.json
    sha256: ff5764433a8705bb6f2e52dbc7bea6af976ba283eb0fe5380808e9c8651ab0d3
  - path: .devtools/components/decisions/32579077cebd4a79ad5733650821adf2.json
    sha256: 1af00d6f25033ab3ff7b79b707b5f9aef4565338714dc062b5116ba07b893f2a
  - path: .devtools/components/decisions/49792aa2e16049d8b7c0296aedc7ca3f.json
    sha256: 564e5ad5cf985412f3dd9b55767367f3477b79b44ec9a6f93ad138bccc58b306
  - path: .devtools/components/decisions/76514e0aae564926aa940a886c3f4e2b.json
    sha256: 8599f7d25193f59d4c1b82f63ce887dfd3d9d3382796d02164c64a792d57f419
  - path: .devtools/components/decisions/a368b9d510a74e839def53dc96bb5b3f.json
    sha256: 72e0d572fd5abd293e8fabe2b08be5ae6ce856353befc5abbbbc49921c284f78
  - path: .devtools/components/decisions/ae58a172fc274fcc8d8b286b11491977.json
    sha256: f4bbb79f9711682babb7a9aac7fb7bd4cc386049b8878850fb4ac0b5360a9fd0
  - path: .devtools/components/decisions/d1bf6b46f9d348a3820095ec81152ed9.json
    sha256: 60ace982d012a877ef2fdbf079fff94c5273542ce0038760586f5ea29c9edf4a
  - path: .devtools/components/decisions/d5b84689f7f34a2e94fd22fadfabfab6.json
    sha256: 321a512105a4c0672ce0e616de26e7075c5b6686c94d5e908ca8fa8e66495507
  - path: .devtools/components/decisions/d8e8135bfbcc4525ad0bd6da179b69ea.json
    sha256: 329dbea3878b1f829da33cedd9744a260e6be9362f523d9db67e053569518521
  - path: .devtools/components/decisions/e4fc6d7bfc45423a89e92587605bc1a6.json
    sha256: 09049fd43e44b57fb4e0349a794d8d9e14355ca37c40151376d72a56b6d10fdc
  - path: .devtools/components/decisions/f5efc876e4f6448593793015cfd09c81.json
    sha256: 99139f11bd395cb946b12c003ec5d9308b206dbcde70121cba43a242eea4f0ad
  - path: .devtools/components/modules/_root.md
    sha256: eeada87c28b1bcc5f3618fb54b69927e9cb39a931b026fbb3e5cab1f7ac38ecd
  - path: .devtools/components/modules/skills.md
    sha256: bb5642759c58df2a97932e3970f58eb9c5f9b3cfc84b844d2ff73be3898b92f4
  - path: .devtools/reach-evidence.json
    sha256: e3fa124c3911b2e4ff246f81ade7fd173bd1da2d746bffc0962cadb6db1e2811
  - path: .planning/milestones/consumer-readiness/001-plan.md
    sha256: 29e0a812bf8434a71b9639b8e292c98525d689e4eae7f8523b7564e423e14670
  - path: .planning/milestones/consumer-readiness/README.md
    sha256: 3f6baafb5c3c6e485a8d81711d845c107c741a76dc161d3eb2a0170b1800e156
  - path: .planning/milestones/consumer-readiness/evidence/capture-entry-baseline.json
    sha256: 8f44892ec0f6d173978edc5e5c2109cf91228be6c9dcee907046a29e6c8ff220
  - path: .planning/milestones/consumer-readiness/evidence/phase-1/reach.json
    sha256: b4c93dd4befab1f3da5190b6a54de6088b56a21041d1179721d3aa5b07ffc10a
  - path: .planning/milestones/consumer-readiness/evidence/phase-1/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/consumer-readiness/notes/auto-intake.md
    sha256: 4d6312e87935106015989962c34e29d557f304d574a0c60d14ca32a51e4c5e4e
  - path: .planning/milestones/consumer-readiness/notes/consumer-readiness-plan.md
    sha256: c5986fa6389c8b32bf0274d3bcc4d4d175edf617ca10a3ddb10f99607d2a0a99
  - path: .planning/milestones/consumer-readiness/notes/phase-1-answers.json
    sha256: 62d01b1c387e8786997abdbbb287139230d4933b03f57e2a375d85609a83cbfa
  - path: .planning/milestones/consumer-readiness/notes/phase-1-corpus/README.md
    sha256: 8b8ea207746ce188288cec976850c8a22a47f581daeba54388ce3c50aa5bac97
  - path: .planning/milestones/consumer-readiness/notes/phase-1-ruling.md
    sha256: 9017b694e1ca2deef00668f01cd06f0b9733a155cb689e8204a53ef64f7b390c
  - path: .planning/milestones/consumer-readiness/notes/phase-1-spec.md
    sha256: 6b349ce24b3216e730161dc046973710e5abf913e4d4b8548f916b300e0a579d
  - path: .planning/milestones/consumer-readiness/notes/phase-1/reach-start.json
    sha256: 56112324aea54be010a46a0d0f0782a4b004dff9d109c6291efbd10a4fdbfd84
  - path: .planning/milestones/consumer-readiness/notes/phase-4-capture-regressions.md
    sha256: 3b4ff730b9dc80deec507da6fae451f930939c173c2c26d7dd3e84e51508e263
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 156f20ad4ad9e187c34b5895a9850ec2bf57f2c4144d4eabe2753f993ba77a16
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 1e149ad811f1fb5e481abf76259660b35211e32934cfdda46413fb99f44a5c5d
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/brief.json
    sha256: 0834ffde94f17bf6c732a4d4082886f6534047f708b3c56755c37191bc520cec
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/review.md
    sha256: b93bd8c079767853404a36d8cb0ec677bcac2237cf776cc36e297976c6b32a37
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r1/run.json
    sha256: 99047f795a84da3f66888b84878c2da3debf644082bdb335128d01826093e69a
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 3d96a51b0e6dc480dd9ef4c6cebb6b13ce8840a4bd208f8d10bc6b678a51be89
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 986e4ed624db6c6a71ad7d3d835d48ffcc845f8c66907ac1f380e0c4caf0bb5b
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r2/brief.json
    sha256: 9c67c7f22b1db9b261e7248c3643114fcf299b9503d734b5916f21958d9b5cbe
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r2/review.md
    sha256: 3d5d52a3eddf6aa5f68c9569c1bfd4026fe7398f4e2bd0e792b65abacf288c43
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-1-r2/run.json
    sha256: fa75311a1ca1189a9b6ed1fbfd0c0fb617f9631858072a76e0f1d611cddae586
  - path: devtools/PLUGIN_VERSION
    sha256: bb3db68c7005dee2ba048079b9eb034320aaeef59a16196d7b5b3b22f559d2c6
  - path: devtools/ci_local.sh
    sha256: ba66a344dbd21ac692e0ec595780d5d58478b11b37542aba7f8b950bc5b11a04
  - path: devtools/plugin_parity.py
    sha256: aab3bce1be13ddcaf7df2c24dc44027970663467171d4dc53f323c33d817c970
  - path: devtools/release_plugins.py
    sha256: 6315097f7b23902f775ac9410ffc1fa3f66f7c53a9f6777331ff0a016c2280c0
  - path: docs/adopt.html
    sha256: 78543bdd65fa9872f62755e4f0af734b57336c90c0e3dda959a1941e03f61573
  - path: docs/coders.html
    sha256: 2e6ef755e3b96a684d08c1fe09cb86cc5ac3a6b8e40478cdb0ffa199a15b39cd
  - path: skills/commit-checks/SKILL.md
    sha256: ee98cb8445ea27d1c4831ec4dc011e5c8224ec56de5ced9ca10b4b8aa6893686
  - path: skills/commit-checks/scripts/check.py
    sha256: 223a894e7e408b098cf0f5f1d17962720a8fb7619e00af039ca305ff86a4a869
  - path: skills/commit-checks/scripts/install.py
    sha256: 7219336ff166f86b814136cc056879cf9c749d9e26ac6e6c578c65dcb32ca1cd
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: c839bffe9c85fbf3695417fb6d06bf691b13972cbf9cf3f3ac4c09a64c87ca44
  - path: tests/test_commit_checks.py
    sha256: 2bc81f35a2506a60180846935e0a22ea3cf9a2d271eeeba27af68c356df14bea
  - path: tests/test_commit_install.py
    sha256: b0bf64a90e13b9a2f8d7eab5b6e0f06e69b4d92ef98e0e80b2d31453b88cf5ff
  - path: tests/test_plugin_parity.py
    sha256: a3002412b9db227604ce5cb9690c8df1f238e533ac5ef0cb4464a63c8d909038
  - path: tests/test_plugins.py
    sha256: 6bb33628ebba8d35b9ebeb4d05264184df0a5e9072f13e50f512809500759c6e
---

# Claim

At 175b8a44 the passive checkout report met the Phase 1 G1 selection on the amended corpus and the additional regression cases. Each selected command below exited 0.

## What shipped

The owner delegated the gate under auto=true. The ruling, amended spec at 0263af10 and capture authorization in auto-intake bind this evidence-lane phase. The driver ran the released dvtm 0.2.14 workflow. The tested candidate is 0.2.17. Neither version identity nor a structural observation proves that a client fired an event.

- install.py reports nine ordered observations for one checkout, target and harness. Text and JSON share a report. Exit 0 denotes resolved structural setup, 1 a gap and 2 invalid or unsafe input. Every passive verification stays unverified.
- check.py resolves delivery, settings and policy paths. The project path reader admits validated shared skill links while the external delivery path stays strict. The older modes keep their separate contracts.
- plugin_parity.py exercises the installed clients, text, JSON, missing consent and refusal paths. The catalog and two callers bind the reviewed pins. Both plugin trees were regenerated. The adoption and coder guides distinguish configuration from live evidence.

## Measurements and changes

Before the feature existed, c52dcb83 exposed 106 failing variants across 38 cases. The override to the original 33-case gate is documented in the phase ruling. All variants now run in V1. Their assertions include unchanged state and specific refusal diagnostics. A Git packfile race affected a first V1 run at 158/159. Fixture creation now suppresses automatic maintenance. Fifteen repetitions exited 0 before the wider repeats. The baseline comparison used a clone for the four tests requiring Git metadata after an archive excluded it.

Against bb213bef the installer, checker and parity runner add 1,227 lines and remove 49. The estimate was 350–530 additions. The increase covers explicit path isolation, generator scope, consent handling and independent installed probes. Tests and fixtures add 1,515 and remove 11 against a 500–750 test estimate, including both independent regression rounds. Skill and guide text add 171 against 70–120 estimated. Generated plugin changes add 2,236 and remove 96. Component changes add 4,649 and remove 81 including search evidence. Separate reach evidence adds 4,071 lines. Thresholds and the 38-case key stayed fixed.

V9 initially exited 1 after the last pin change. The release component and subsystem needed a fresh reread. Reviewing both callers confirmed matching digests and unchanged workflow checks. The corrected entries are in COMPONENTS.md. The staged repeat exited 0. The 17 phase-local base branches have explicit dispositions. A build replay does not prove those branches ran.

## Gate output (verbatim)

Selected commands in spec order, followed by the strict phase comparison, the phase reach report and the pending attribution check. Output excerpts retain the final lines. P is the released dvtm root, X its bin/dvt-python, S its skills directory and COD its coders/scripts/coders_tool.py. M is this milestone folder. C holds private run evidence outside history. The uv warning on commands with no other output is reproduced as emitted.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_install.py tests/test_commit_checks.py -q
    260 passed in 884.29s (0:14:44)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_handoff.py tests/test_reach_upgrade.py tests/test_tools.py -k 'phase_entry_uses_custom_commit_checks_destination or example_hook or example_sync or commit_doctor or synced_takeover or sync_noop or synced_mapped or paired_mode_reach' -q
    17 passed, 981 deselected in 195.84s (0:03:15)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'test_plugin_parity or feature_instructions or scripts_are_copied or no_text_points or paired_mode or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    168 passed, 195 deselected in 1873.11s (0:31:13)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=54794c1c52380a96bf88a5ae6cb85df6a1d72756325a9f15a893863f1704c324
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 126 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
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
    check: 6 commit(s) checked after origin/main, 0 refused
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 --strict
    changed against bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 (bb213be): 113 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $X "$S/commit-checks/scripts/reach_gate.py" phase --target origin/main --state "$M/notes/phase-1/reach-start.json" --summary --output "$C/reach-final.json"
    enforced cumulative: 140 obligations, 0 missing
    enforced local: 17 obligations, 0 missing
    exit 0

    $X "$COD" check --base bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67 --pending "$C/record-msg"
    check: 6 commit(s) checked after bb213befe8ee20de4ba8c75b064a5c4ac4ad2a67, 0 refused
    exit 0

## Implementation coverage

Authorized supervised Codex session, native hooks disabled, private journal. The initial entry without a producer exited 1 before implementation. After authorization, usage_capture.py arm exited 0. Private session and run values are omitted. For each row the entry command was usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-1 --journal "$J" --harness codex --session "$SESSION". The completed command appended --completed "$RUN" using the entry result. Each completed ID matched its corresponding entry. Counts describe observed driver turns only. Reviewer and coordinator usage are outside this coverage.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 | None |
| 2 | 0 | 0 | 63 | None |
| 3 | 0 | 0 | 53 | None |
| 4 | 0 | 0 | 93 | None |
| 5 | 0 | 0 | 29 | None |
| 6 | 0 | 0 | 38 | None |
| 7 | 0 | 0 | 73 | None |
| 8 | 0 | 0 | 28 | None |
| 9 | 0 | 0 | 66 | None |
| 10 | 0 | 0 | 78 | None |
| 11 | 0 | 0 | 38 | None |

## Review and disposition

One reviewer is one reviewer. Both Claude Code rounds requested changes. Round 1 led to regression commit e122db2a and repairs in 43ccc302. Round 2 led to 926620bf and repairs in 175b8a44. See both findings ledgers for reproduction and convergence. The owner authorized two calls per gate. Final changes received executable verification only. The reviewer did not run the full selection, inspect real settings, verify Codex client enablement or exercise real hooks.

## Refactoring review

None needed beyond the changes already tested. The report has one row builder for both renderers. The installed parity checks intentionally construct independent expectations. Sharing their answer with the producer would hide mirrored failures. Module grouping adapts module_inventory using filenames only, avoiding imports of consumer code. The other search leads concern unrelated planning, cleanup, adoption and indexing readers. The checkout and routing helpers preserve the separate trust boundaries of legacy inspection, private reads and delivery selection. No new shared dependency is required.

## Boundary

No claim that an observed handler fired, that PR enforcement ran, or that project history is complete. A local manual hook without an explicit binding remains unknown because the doctor excludes global and system configuration. Private client settings require permission. No real consumer changes, live trials, release, PR, push or hosted matrix. The range checker skipped unconfigured project rules and the absent branch checker. The approved checkout inventory belongs to Phase 2.

## Refuted premises

The first parity check could accept identical incorrect results in both providers. The two review ledgers and mutation tests cited above show the counterexamples. The capture baseline also refutes the assumption that a matching open run establishes a fresh prompt. The approved Phase 4 regression note retains that case.

## Open questions

- Consumer-readiness Phase 2 must audit the two owner-selected repositories in disposable checkouts, preserve an unassessed private entry and keep private recovery unassessed without access.
- Consumer-readiness Phase 4 must bind the current turn independently and reject a stale open run after missed Stop and submit events. Phase 5 must distinguish actual client enablement from visible declarations.

