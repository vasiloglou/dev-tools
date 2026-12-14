---
milestone: consumer-readiness
station: phase-3
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-14
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_feature_choices.py -q"
    exit: 0
    output: |
      128 passed in 60.75s (0:01:00)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_reach_upgrade.py tests/test_workflow_routing_setup.py tests/test_commit_install.py -k 'sync_noop or survey or unit_report or declined or disabled or moved or upgrade_inspect or feature_corpus or r2_skill_links or planning_alias' -q"
    exit: 0
    output: |
      163 passed, 666 deselected in 85.49s (0:01:25)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'choice or feature_inventory or audit or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q"
    exit: 0
    output: |
      71 passed, 312 deselected in 229.71s (0:03:49)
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
      plugin parity: 8 solo, 12 dual, 179 paths, 44 executable pairs, 0 skipped, sha256=884cdc9f81f6702445b4d146f59b623a84ad1f271b32f3ed0a853cdb6f2fd1e2
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      (no output)
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
    output: |
      changed against origin/main (f1b498d): 232 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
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
      check: 14 commit(s) checked after origin/main, 0 refused
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_sync.py tests/test_plugins.py tests/test_from_gsd.py -k 'adopt or example or choice or upgrade or sync_noop' -q"
    exit: 0
    output: |
      61 passed, 990 deselected in 176.70s (0:02:56)
  - command: "$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 715b1423fc7cc63835808caca13b2201a5a6494d --strict"
    exit: 0
    output: |
      changed against 715b1423fc7cc63835808caca13b2201a5a6494d (715b142): 78 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state \"$M/notes/phase-3/reach-start.json\" --summary --output \"$B/p3reach-final.json\""
    exit: 0
    output: |
      enforced cumulative: 145 obligations, 0 missing
      enforced local: 5 obligations, 0 missing
  - command: "$X \"$COD\" check --base 715b1423fc7cc63835808caca13b2201a5a6494d --pending \"$C/record-msg\""
    exit: 0
    output: |
      check: 4 commit(s) checked after 715b1423fc7cc63835808caca13b2201a5a6494d, 0 refused
slow_cadence:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  trigger: "Hosted Linux and macOS matrix on merge of the numbered close record or workflow changes into main"
  reason: "The focused selection covers this phase. The workflow did not change."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: d6891d6f518ef92985e2f72e9e0edf67dffe40cc0743b8267c7096c0c7599f6a
  - path: .devtools/components/decisions/301791fe1e324a70a9dfc146d7151bac.json
    sha256: c46f1f692d9f3b7a079fdb9f26a92de3d28c44eef449f928b1940229eaa319ff
  - path: .devtools/components/decisions/657447c601d04974b77937eea45bdb21.json
    sha256: ca10ba1826585ad849cc49bbbb925c660cb9ca61ca053951c4e1b17fdd02275c
  - path: .devtools/components/decisions/7c83265d2d1f4512ba09240e59432a20.json
    sha256: e0d995d022aba3303907550d568e4aceb3a72285c3475f4006136d69ed8b0247
  - path: .devtools/components/decisions/7f622cce228844d8a69a258a011691ee.json
    sha256: 49a75780bbf9d12f0267942b3fee782abf3b1046d4fb967a866e78fdbf163546
  - path: .devtools/components/decisions/8960abec93c345ca969d38455b43922d.json
    sha256: ed862109b6dd930cbdad6c0785758ba31afd2c62646164379f34b7b964fcfff9
  - path: .devtools/components/decisions/8e9f7c038cf5499e8c7445533d2ff766.json
    sha256: 017a1c710193e7420fd4ec3b8f2f7937f7af3a76a59739632cf0b05c686edd1e
  - path: .devtools/components/graph.md
    sha256: f4474dc42eb70f3a90fa412904013548fe69f370b8f7c0156fd67466d2bd915d
  - path: .devtools/components/modules/_root.md
    sha256: abcf2b62f4bb7e7b835851325795f86b47159bc36b9f08fed86988ba797e122a
  - path: .devtools/components/modules/skills.md
    sha256: d4010e34e8e09b951286ecc7b3c0253af71f634ca8842e3fec7a87200eeca4fa
  - path: .devtools/reach-evidence.json
    sha256: adcee3908c47b18ac01c475e263f74a227233757dd9525b4aa0c1614cddee828
  - path: .planning/milestones/consumer-readiness/001-plan.md
    sha256: 29e0a812bf8434a71b9639b8e292c98525d689e4eae7f8523b7564e423e14670
  - path: .planning/milestones/consumer-readiness/evidence/phase-3/admission.json
    sha256: b4397216f0653aa7229a4f68c3943a5cb1c19258e05c29376462eaf29009e115
  - path: .planning/milestones/consumer-readiness/evidence/phase-3/reach.json
    sha256: c0ce8d4a41ba65d65c5d849c61be8a2286bca2d2a7aee24417952b4631ef5519
  - path: .planning/milestones/consumer-readiness/evidence/phase-3/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/consumer-readiness/notes/consumer-readiness-plan.md
    sha256: c5986fa6389c8b32bf0274d3bcc4d4d175edf617ca10a3ddb10f99607d2a0a99
  - path: .planning/milestones/consumer-readiness/notes/phase-3-r1-source.patch
    sha256: 611749d14c35660ecfec17431dec9e3a127ce0bd19033b7cc181fa6f0a9ad691
  - path: .planning/milestones/consumer-readiness/notes/phase-3-r2-source.patch
    sha256: f6c8b8f56d0c6719f69b2cade39b6fbee9fdd4f742b566467519940481c08238
  - path: .planning/milestones/consumer-readiness/notes/phase-3-ruling.md
    sha256: bfd03222d48c449d0a8f02621bf9b7716eb8aaf0aa7ead7d10b41cf106b9d10c
  - path: .planning/milestones/consumer-readiness/notes/phase-3-spec.md
    sha256: 53942c82bcd504470512f23b1b5abc4a5e97a5ea3c46abe373d31436aee9f902
  - path: .planning/milestones/consumer-readiness/notes/phase-3/reach-start.json
    sha256: 60d4bfe5e2fbc79b6dea87d4b820fe32715ff74d412c71771a502a458ff435dc
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r1/BRIEF.md
    sha256: d08dccc40fd7da58030c515b1146e24e84b3a688c78910f068ee29322461d178
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 0000700c42e20133444200614821cbddf50a4b98ad7ff1ae7d8ede65c302e48f
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r1/brief.json
    sha256: c9bf250a099b1b2d34ca4616b9fb704c5c97909e4b79925fe8c842f7de4f9f47
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r1/review.md
    sha256: e538ec2a23aee0afcfd3ff82f0f1a076950eb8540c1b298eb617521d3f8055fe
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r1/run.json
    sha256: 8e7b5703326e840e6070b0c51473724db84970b1c107c2fdcc907eaf8244be55
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 0eae7d5712df94e54ebaf768fe1927b20ce79b133403320093e360d3197c6791
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: 8ed151d50c20707b888faf289c7c8123da81cd7a145e5022a00144172112f511
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r2/brief.json
    sha256: 5e2dc30cff31c5dd03303e4c547086518e6c2bfd1f1004a2778623959f74b632
  - path: .planning/milestones/consumer-readiness/notes/reviews/phase-3-r2/run.json
    sha256: 1bf621911938a87339d3c717c356b10946aca649a6274a8f394affe059b6e891
  - path: README.md
    sha256: 0843bda1754d07de89fa9f94fdc2a90b348eade1d99afb73432e399ec0d3ae49
  - path: devtools/PLUGIN_VERSION
    sha256: d612e32bad3e982c0bff1240bd4d9f08fced471fe070dc54d15a669eb636909e
  - path: devtools/ci_local.sh
    sha256: f18f741d8c09f80b6584b1d611ccf26a517ed9a952da51a8960923fb4d9b986c
  - path: devtools/plugin_inventory.json
    sha256: cb022bb402e44a1f8942098bc3cd711401f6bd8dc4af6ace466fc4692877f1b1
  - path: devtools/plugin_parity.py
    sha256: 11e56b54a38b0ea4f9c2d8914c8b21b1ae30147bc978d867f5e89da4be9c2e28
  - path: devtools/release_plugins.py
    sha256: 2d832a679d53b62a97363a8e078e22dc43cd1af920289af3188ed4dcd4697c14
  - path: devtools/sync.py
    sha256: 7f0d3f55b3316e000bc12528974f2dd46c0a02fb494491fcfdebd1ef31fa1db4
  - path: docs/adopt.html
    sha256: 4e23efe743d9acce34eb1b716fff92c6b5275ec1d92a05d1209289cb4637e50b
  - path: docs/ontology.html
    sha256: 811330827fe473ed50feb33853ab111fbb6ec2255edf63e3491d466a8cabb73a
  - path: examples/milestone-project.devtools.toml
    sha256: 9efc672fcf044882e1383be8161bc6352ad9aa1b6e8a26cc64c71284380d2989
  - path: examples/phase-project.devtools.toml
    sha256: 1b248939f81eb6048c778847435f6c18eed253f8fde9939874904cf749e982a4
  - path: skills/adopt-devtools/SKILL.md
    sha256: 341557236d3600d2a25fe6ee7b09e68f820c88482afe773be4c10b870cba05c2
  - path: skills/commit-checks/SKILL.md
    sha256: 1e5f44f2fba87145a1c97bd771f96b5c0c594a9e199daca672927748e4921301
  - path: skills/commit-checks/references/feature-inventory.json
    sha256: 8b27875f16a1c619d85790611e8821631f0819e6f25c3a2f13c7eed2c0679ca7
  - path: skills/commit-checks/scripts/feature_choices.py
    sha256: d08e03c67db897ccb214747e7bd5436b1462cadb76b41e8cb545fcf9db7ba8fe
  - path: skills/commit-checks/scripts/reach_upgrade.py
    sha256: f11fc06c954ebdc11af4020fa7ad1c2630cd93c312c89389346ac39e143b4cda
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: f456c390b36c52e6365019ec8239ef311e058c212eb950446e98a4101eaab534
  - path: tests/test_feature_choices.py
    sha256: 0adcb599d703ba212e10f9ec84b9963173fabaae44af86fdf387d5c7ee27374a
  - path: tests/test_plugin_parity.py
    sha256: ee37611bff858826dc54400b0b2c510d28f2e6bf09189c14e7fff2d6783940f4
  - path: tests/test_plugins.py
    sha256: dbab4873fb010af871dc6d017d980db00f3fc720d7c109e33a0f16b0e0a6c3f2
  - path: tests/test_reach_upgrade.py
    sha256: 1c2f983ebe12a19d7228b4c12df5bbea3daab52a29bfe0ebc4cd5dd1f5a15ad4
  - path: tests/test_release_plugins.py
    sha256: cc30a9dd86b1e51698542768c7444dfc3379883d28b24d30eb64b90f5fb31576
  - path: tests/test_sync.py
    sha256: f1efdfd322fb74d991091295dd4029996d11a9938568bbaefb2f029b359ce053
---

# Claim

G3 exited 0 on the controlled choices, omission, stale approval and idempotence cases at ec53df1d. Decisions describe authority. They do not attest to live implementation.

## What shipped

Under the 3b45ec0f delegated ruling, feature_choices.py resolves dated per-client, per-workflow decisions using the shared inventory. Explicit application binds a proposal to the preview. Existing scoped authority survives reconciliation. A changed working policy, requirement or release invalidates stale approval. The new inspection path distinguishes an internal planning alias from an escape. The frozen Phase 2 inspector remains unchanged.

Sync reports omitted dependencies even on a keep-only update. Strict checking refuses unresolved required omissions. reach_upgrade.py exposes the selected client view. Shared guidance, examples and both plugin installations cover preview and application. Version 0.2.21 is a local candidate. No feature choices were activated for this repository.

## Measurements

In 0cb2f68b the absent interface exposed 70 failures alongside nine successful controls. Legacy keep-only runs reported zero receipt problems despite both omissions. In 57fa4500 the first review's tests exposed 20 failures with 28 controls. A changed reason also invalidates an earlier preview. V1 exercised 128 cases in the final selection. The 692-line resolver is within the estimate. Tests and fixtures added 1,482 lines against 450–850 estimated, primarily for the independent two-client matrix and 48 review cases. The packages added 1,640 lines. The reach ledger added 3,638.

The outer parity test wrapper now allows 240 seconds. A local 146-second complete gate exceeded its former 120-second ceiling. The wrapper exited 0 in 176 seconds with unchanged assertions and worker limits. The remote extra selection first exited 1 on ten historic cases because the disposable clone lacked plugins-v0.1.9. Copying the existing tag object e6c3336176601f3508dd10e89c9b3049b4aa81bb into that clone restored reproducibility. The 61-case repeat exited 0.

## Gate output (verbatim)

The first eleven gates and extra caller selection ran in an isolated environment on beast-3, with matching tree IDs before and after commit. No output is indicated for silent commands. The strict phase-base comparison used released dvtm locally. The phase gate used the same reach script on beast-3 after restoring the original phase anchor. P is the release root, X its launcher, COD its coders tool, M this milestone, B the private remote workspace and C the local private evidence directory.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_feature_choices.py -q
    128 passed in 60.75s (0:01:00)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_reach_upgrade.py tests/test_workflow_routing_setup.py tests/test_commit_install.py -k 'sync_noop or survey or unit_report or declined or disabled or moved or upgrade_inspect or feature_corpus or r2_skill_links or planning_alias' -q
    163 passed, 666 deselected in 85.49s (0:01:25)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'choice or feature_inventory or audit or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
    71 passed, 312 deselected in 229.71s (0:03:49)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 179 paths, 44 executable pairs, 0 skipped, sha256=884cdc9f81f6702445b4d146f59b623a84ad1f271b32f3ed0a853cdb6f2fd1e2
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    (no output)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
    changed against origin/main (f1b498d): 232 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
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
    check: 14 commit(s) checked after origin/main, 0 refused
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_sync.py tests/test_plugins.py tests/test_from_gsd.py -k 'adopt or example or choice or upgrade or sync_noop' -q
    61 passed, 990 deselected in 176.70s (0:02:56)
    exit 0

    $P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 715b1423fc7cc63835808caca13b2201a5a6494d --strict
    changed against 715b1423fc7cc63835808caca13b2201a5a6494d (715b142): 78 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state "$M/notes/phase-3/reach-start.json" --summary --output "$B/p3reach-final.json"
    enforced cumulative: 145 obligations, 0 missing
    enforced local: 5 obligations, 0 missing
    exit 0

    $X "$COD" check --base 715b1423fc7cc63835808caca13b2201a5a6494d --pending "$C/record-msg"
    check: 4 commit(s) checked after 715b1423fc7cc63835808caca13b2201a5a6494d, 0 refused
    exit 0

## Implementation coverage

The existing supervised session resumed with hooks off. Phase arming exited 0. The command usage_capture.py check --repo "$PWD" --milestone consumer-readiness --phase phase-3 --journal "$J" --harness codex --session "$SESSION" returned each live ID. The corresponding command with --completed "$RUN" matched each entry. Identifiers are private. Reviewer and coordinator usage are excluded.

| Turn | Entry exit | Completed exit | Observations | Trace issues |
|---|---|---|---|---|
| 19 | 0 | 0 | 71 | None |
| 20 | 0 | 0 | 100 | None |
| 21 | 0 | 0 | 41 | None |
| 22 | 0 | 0 | 51 | None |
| 23 | 0 | 0 | 73 | None |
| 24 | 0 | 0 | 13 | None |

## Review and disposition

One reviewer is one reviewer. The first Gemini 4 Neon High response requested changes on 0c52a9fb. It covered the authored patch and approved spec in the helper's named-file spec transport. No generated copies or unchanged dependencies were supplied. See the first ledger for fourteen dispositions. Repairs in ec53df1d were verified by tests. The second invocation exited 1 with no usable stream. No finding count, model observation, trend or endorsement is inferred from that attempt. Nine calls used across the milestone. Seven remain at the existing ceilings.

## Refactoring review

None needed beyond the changes tested here. The reusable resolver owns the effective decision and freshness checks. Sync's advisory path reports omissions without applying a proposal or importing a checkout's code. The upgrade reader delegates inspection. The inventory and independent parity expectations deliberately serve different purposes. Component suggestions about route and preview helpers do not supply equivalent scoped decisions.

## Boundary

No real consumer writes, automatic adoption, live capture proof or startup qualification. Inspection via HEAD alone cannot establish enforcement on an integration target. The schema refuses unknown feature identifiers. Existing disabled clients cannot acknowledge a release. Full hosted CI stays on close cadence. The local range checker skipped unconfigured rules and the absent phase branch checker.

## Refuted premises

An empty file-action list does not establish dependency coverage. A saved positive hook choice did not necessarily preserve an explicit scoped exception. The test_feature_choices.py controls and the phase-3-r1 ledger cited in the header demonstrate both errors.

## Open questions

Phase 4 must enforce these decisions and independently bind the current turn in both workflows. Phase 5 owns activation, scoped permission and latency. G7 must reconcile the unchanged Phase 2 roster.
