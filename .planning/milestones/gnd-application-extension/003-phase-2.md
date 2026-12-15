---
milestone: gnd-application-extension
station: phase-2
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-15
gates:
  - command: "ruling: delegated (auto=true) approved .planning/milestones/gnd-application-extension/notes/phase-2-spec.md sha256 6241ab65ac42f6b82f3ad335b5c12ddc819bfc8e7aa50a8528124520371e5b02"
    exit: "n/a -- ruling"
    output: "Delegated approval under auto=true of phase-2-spec.md at SHA-256 `6241ab65ac42f6b82f3ad335b5c12ddc819bfc8e7aa50a8528124520371e5b02`. Scope includes the additive trial, paired delivery and the offline cases in the table. The owner authorized local commits only and local branch integration for adoption."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-2 --harness codex --session <private> (extensionP2)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-2 --harness codex --session <private> --completed <private> (extensionP2)"
    exit: 0
    output: "Phase completion check exited 0 with 64 observed usage row(s)."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-2 --harness codex --session <private> (extensionFix2)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-extension --phase phase-2 --harness codex --session <private> --completed <private> (extensionFix2)"
    exit: 0
    output: "Phase completion check exited 0 with 37 observed usage row(s)."
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-extension/notes/phase-2/reach-start.json --output .planning/milestones/gnd-application-extension/notes/phase-2/reach-result.json --summary"
    exit: 0
    output: "enforced cumulative: 7 obligations, 0 missing\nenforced local: 7 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base b12f8aeb --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found\nsearch rules: no new findings\ncapability: devtools/build_plugins.py:union_controls matches routing.setup / skills/workflow-routing/scripts/setup.py:check_prior_guidance (canonical, entry, original). Record reuse/adapt/reject.\ncapability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.\nchanged against b12f8aeb (b12f8ae): 48 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q"
    exit: 0
    output: ".                                                                        [100%]\n1 passed in 62.48s (0:01:02)"
  - command: "DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q"
    exit: 0
    output: ".                                                                        [100%]\n1 passed in 62.17s (0:01:02)"
  - command: "DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q"
    exit: 0
    output: "........................................................................ [ 64%]\n.......................................                                  [100%]\n111 passed in 294.36s (0:04:54)"
  - command: "git diff --exit-code e9858f79 542d9656 -- devtools plugins .claude-plugin skills examples docs tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py tests/fixtures/plugin-parity"
    exit: 0
    output: "(no output)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q"
    exit: 0
    output: "bringing up nodes...\nbringing up nodes...\n\n........................................................................ [  9%]\n........................................................................ [ 19%]\n........................................................................ [ 28%]\n........................................................................ [ 38%]\n........................................................................ [ 47%]\n........................................................................ [ 57%]\n........................................................................ [ 67%]\n........................................................................ [ 76%]\n........................................................................ [ 86%]\n........................................................................ [ 95%]\n...............................                                          [100%]\n751 passed in 1065.12s (0:17:45)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "(no output)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=5ce656aad2f13ae78f0f007b0ef9e570e3527a1da1b29d975bb7a12715e29041"
  - command: "review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2"
    exit: 0
    output: "reviewed: tests/test_gnd_existing_applications.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2)"
  - command: "review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2"
    exit: 0
    output: "reviewed: tests/test_sync.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1)"
  - command: "review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/plan-r4 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2"
    exit: 0
    output: "reviewed: tests/test_sync.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1)"
  - command: "coders_tool.py check --base b12f8aebd9df0e23bce310cc9b26710e90ff6c10 --pending <private-message>"
    exit: 0
    output: "check: 3 commit(s) checked after b12f8aebd9df0e23bce310cc9b26710e90ff6c10, 0 refused"
slow_cadence:
  command: uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
  trigger: milestone close
  reason: Focused application and delivery gates cover each phase.
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 9460ac7b1f696bba71a8e0b2a04a708260f51a2a5849ffe183cfd5ab0eb2fdb8
  - path: .devtools/components/modules/_root.md
    sha256: d9e854f4c0a11ab9e2014aba6e5013919249b9f7cc06478aba10ce3469f66297
  - path: .devtools/reach-evidence.json
    sha256: 6bf506b71bb8157de3c69ea0a06387f2eb3056cb7c1ccf6dafc4897241933d87
  - path: .planning/milestones/gnd-application-extension/notes/auto-intake.md
    sha256: 7514e8d0f1868c86c6490dbebb270a978785dd1281ce4a3ee96af15630465b5a
  - path: .planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md
    sha256: 6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/admission.json
    sha256: edbd557e3d4a9c54d622e678dc0d1215956c6eeda3157939001887618cdde8cf
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/dvtm.json
    sha256: d51232a6f9579d1faa00344b93df6e589325e065cb62aa2deaa0d3484d18b994
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/dvtp.json
    sha256: 041ee66db9fb433fb9fc9b1fa7d94823efbf0f45769f1a44b21f58159cc2504b
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/executed.txt
    sha256: e20b29bb6b06d37d201bc85607938004387700664345989eb1efd99ae615d995
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/hook.json
    sha256: 0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/preview-ruling.md
    sha256: 87735152d114afe2f35d75bbfc2468d8678a56868007dff20f56de5055f40fd3
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/reach-start.json
    sha256: 2fd5ce23166b766a1efb1e7470e3aeb19ef70aba61f04e1c92f698dfc911ade9
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/review-controls.md
    sha256: 48ea1ce0c3d3679c3880abd55e4730b26edc983c246e5da553268863400b9989
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/trials.md
    sha256: e51401cddbd3f4898e31e8bca045036cf89c89f72d3db86843bda18690b7b091
  - path: .planning/milestones/gnd-application-extension/notes/phase-2/verification.md
    sha256: 1657be9fa61a065f4d22bb2a48a40f917d5b819087530a916999d58086dd97ab
  - path: .planning/milestones/gnd-application-extension/notes/phase-2-spec.md
    sha256: 6241ab65ac42f6b82f3ad335b5c12ddc819bfc8e7aa50a8528124520371e5b02
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 39132688c2e634484637aa992b333394076dcccc407819cd3854a18141f28114
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 17ecab14714ff8179087bc46d05b7fb596e7f3c9ab7a6659ef6dd73a2deccd13
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/brief.json
    sha256: 65ed36a9bfe9ed6f97e30638ed22b41aa1f9f5692ecf9aded14f7ce4edf4651b
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/diff.patch
    sha256: b76c527143de67758746e80ce8035cd95d043aa1fa16ba14195ad3c03602b616
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/review.md
    sha256: aba375edc67acd15a0a94f82a291927f07f485579b1c0950d717fae5987114e8
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/run.json
    sha256: 32a181acbf910f6e03d97c380f81604f4c8fcad247c7354aa21c0e7502d21e53
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2/BRIEF.md
    sha256: f4ea576fd43643721ae8bdfc4b33ce41f094361eda04b79f4155a9bd7e62ec14
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: bc69fec0c9db21445f8b6da3634e0c4e4e4918ab47ea61b79062c14cfdb73160
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2/brief.json
    sha256: b58eb290b5ab8c60d5c3526233190e2bfe6774dea5caeb6a1cd4a2db0d8e248b
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2/diff.patch
    sha256: dede8c49e2d8dbbc9bfa763dd5fbb8e8eb602cf49ad25fef8d2315143bd5e9e3
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2/review.md
    sha256: 52b63b272d3b3d12ef3bde53f9f5892245518009fdd3d8ff0b093a1011eb7e9b
  - path: .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2/run.json
    sha256: fdf4bc4b5d1cb37cf02fefbf06c4ed3d9cfbd70c3f33324899bdd05ff27a026f
  - path: devtools/PLUGIN_VERSION
    sha256: da7ef2c650bd6d201778dd5b825d7e98dac63ed5b00c00bf127b03a1372e99e6
  - path: devtools/build_plugins.py
    sha256: d57cf1dcf42ff0a49865aaa9106178148eeacaaecd816491323b5fe7071fa4c1
  - path: devtools/ci_local.sh
    sha256: a330bafc06e964af8622ef5c6553b5108c6494c152f86fcd55820dbe481e8541
  - path: devtools/plugin_inventory.json
    sha256: 3980557d1f8eaa61ac8be0654f56af43794a2ffa3a60bcaa9987c49416541ccb
  - path: devtools/plugin_parity.py
    sha256: 234f0155f2c3fc0a55922eb4c0cdbfae138ed094dfe880210567e69d031dd55e
  - path: devtools/release_plugins.py
    sha256: fe3265677ab7c91e340b8f990e42dda3c472384067207915b8827a3bbb9eed2e
  - path: docs/adopt.html
    sha256: ef26bd98b4498ae762fd26730d0d14c1d39085588d0f5b8640409810da7aa714
  - path: docs/gnd-application.html
    sha256: 03b1899c050abb134aa8675286c935b52789465e1396d32a10960a5b2f644bad
  - path: docs/index.html
    sha256: 7af5b483727abce1babe3a2c9d686780ba0552ee02d0b5d10d4d1e1744caf673
  - path: examples/milestone-project.devtools.toml
    sha256: 2b4f20f9cb0067e267358517303dd8e05ac46b407c72f9377795e80cb3e6787a
  - path: examples/phase-project.devtools.toml
    sha256: 07f2221a613123364c141c129d14ab4e91a7dc8bd7c959e75fb02c40d1bbabc2
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: b1a50865f25c6d7c852deac771d3f7d06c43563279baa75f39a54f2fc62de818
  - path: plugins/dvtm/skills/gnd-existing-applications/SKILL.md
    sha256: f7d0fc018b41f070c91d78c0502453ab2c486839ef505014aafe9cafb17fdd85
  - path: plugins/dvtm/skills/gnd-existing-applications/agents/openai.yaml
    sha256: a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 49af45f3081076c0b34d38fa64face2763c831b68b798cbd25aef6823d3e028a
  - path: plugins/dvtp/skills/gnd-existing-applications/SKILL.md
    sha256: c82583c565e2f99f81e2bed23e65bc9d32a7cc516db15dac8ba44341e71a1302
  - path: plugins/dvtp/skills/gnd-existing-applications/agents/openai.yaml
    sha256: a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94
  - path: skills/gnd-existing-applications/SKILL.md
    sha256: 807cf164a18b64e647e038f7e47aefc944e8dd18534e6e58a43db87cf7c650c9
  - path: skills/gnd-existing-applications/agents/openai.yaml
    sha256: a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94
  - path: tests/fixtures/gnd-existing-applications/extension/README.md
    sha256: e875eefc073c55d04274d0148c41796a22436353692ceb21e15988a7f88f79c7
  - path: tests/fixtures/gnd-existing-applications/extension/check_out.json
    sha256: b0125fe495740140bf436035c4afcbbf31611294719d0c0e3ed01d3b8b7a1c95
  - path: tests/fixtures/gnd-existing-applications/extension/checkout.py
    sha256: d2000bb54c6b204036dd69031477ec753c600b5f5018d4f0e9380186a94358bf
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: bd7f72e60ede824e42103948e7cc0a59047b06dc793fa4ea2ef235fe11728ee5
  - path: tests/test_gnd_existing_applications.py
    sha256: 13c7868e60e26e98fe432ba0c4796549597d1c1933a60c1fef9e10149ac83ae3
  - path: tests/test_plugin_parity.py
    sha256: 6863f9eb7f543b379ce7168bfebf892f4bb0dcbaf377e8e86adf0b5c7193dbfd
  - path: tests/test_plugins.py
    sha256: 02fc071fea62ddb4c9588d83f720ead79a5198da199c5a3d38ae9dce095d4593
  - path: tests/test_release_plugins.py
    sha256: cd470ffb70269c6132cc70b00dd1df7b0c51ee80b2f2b70177653e1ebe27111e
  - path: tests/test_sync.py
    sha256: c956f82845bc36cb4a5dc6ee6db683f9638dfc7f5f8275595368b1f38be7dfbc
---

# Claim

E4 extends the badge through both installed packages. The application gate at 542d9656 executed 111 cases without skips and compared both new captures against fresh executions. The review ledger and the trial table record the counterexamples and results.

## What shipped

The explicit-only gnd-existing-applications skill is in both plugins at local version 0.2.32. The two sync examples, docs, inventory, parity cases and callers agree. The original gnd-application skill is unchanged. The provider changed only roster.py, using a bound String person and a Boolean answer because there is no native roster. U1 and the deliberately regressed adapter remained incomplete. Model, ownership, link and stale refusals made no writer calls. The new check-out operation removes only the person's entries. The caller distinguishes success, evaluated denial and unavailable input. Both captures bind a hidden-file refusal for the original workflow.

## Failed controls and recovery

Before delivery, 14 plugin and three application controls failed as expected. Initial probes exposed an invalid population, a mode assumption and a disposable copy missing its provider. None counted as acceptance. With required replay and no retained input, test_installed_extension exited 1 naming the missing dvtp.json. The installed checks also reject changed metadata, stale revisions, missing and skipped cases and changed effects.

The first commit check requested component rereads. After rereading the entries and updating the index, the managed hook exited 0. Reach initially lacked seven dispositions. Both comparisons now report seven obligations and none missing. The replay proves the build result. It does not by itself prove that every arm ran. The changed-index suggestions were checked and rejected. Prior guidance discovery in workflow routing does not validate paired invocation metadata. The hand-off inventory of ignored files does not check offline installed plugin behavior. No optional custom rules file is configured.

The first review led to six failing tests before the caller and mode repairs. The authored contract is counted separately from the two derived artifacts and manifest. See notes/phase-2/review-controls.md. The delivery gate used six pytest workers on beast-3 at e9858f79. I stopped two redundant serial runs after 496 completed cases each. Neither interruption counts as a gate result. The recorded Git comparison shows every delivery input unchanged across the fixture repairs. The build, parity, application and trial gates ran again at 542d9656.

Gemini approved the three repairs in round 2. The independent delivery run executed all 751 tests without skips. The final application run covers the input matrix, full baseline, changes, refusals, regression, incompleteness and original workflow in the spec. The two plan review follow-ups are resolved by the required replay and the installed missing, conflicting and escaping path controls.

## Attribution correction

The initial pending check exited 1 because the reach-evidence commit needed a coder trailer. I added it locally. All four tree comparisons exited 0. The review inputs are unchanged. The original snapshots are retained locally at refs/devtools/reviews/gnd-application-extension/phase-2. The table maps reviewed revision, credited revision and shared tree.

    024e4855aade70a9e065c060bd1562d6696aa4b2 b1370cca8173045ad3dc2bd53584348c90d33eaf 9b491d971d4567df4b357a6195c0e11d09c948a2
    fc122109a7f6b4fca213afb2f6a36dc0bc844e02 e6a50378c572da2a2443873f4f708792ccf97225 9e684308b6db55948e642e628a1fee7b4bcd5625
    542d9656b7cb92d1aaed638cfdbe655c201e1086 80970e66dddec2ba027dc6610357ec337a97f62a cb22c2c3ee6b3bef8d8ba0a5056d332c468d1c84
    c76ad894cc7829746e71538d182240cdccf11654 708b1b5b2b7817fd7828c5943dd695ab85e85e7b b2aa700993606af226de044c604292fa7d7cf58e

## Gate output (verbatim)

    ruling: delegated (auto=true) approved .planning/milestones/gnd-application-extension/notes/phase-2-spec.md sha256 6241ab65ac42f6b82f3ad335b5c12ddc819bfc8e7aa50a8528124520371e5b02
    Delegated approval under auto=true of phase-2-spec.md at SHA-256 `6241ab65ac42f6b82f3ad335b5c12ddc819bfc8e7aa50a8528124520371e5b02`. Scope includes the additive trial, paired delivery and the offline cases in the table. The owner authorized local commits only and local branch integration for adoption.
    exit n/a -- ruling

    usage_capture.py check --milestone gnd-application-extension --phase phase-2 --harness codex --session <private> (extensionP2)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-extension --phase phase-2 --harness codex --session <private> --completed <private> (extensionP2)
    Phase completion check exited 0 with 64 observed usage row(s).
    exit 0

    usage_capture.py check --milestone gnd-application-extension --phase phase-2 --harness codex --session <private> (extensionFix2)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-extension --phase phase-2 --harness codex --session <private> --completed <private> (extensionFix2)
    Phase completion check exited 0 with 37 observed usage row(s).
    exit 0

    reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-extension/notes/phase-2/reach-start.json --output .planning/milestones/gnd-application-extension/notes/phase-2/reach-result.json --summary
    enforced cumulative: 7 obligations, 0 missing
    enforced local: 7 obligations, 0 missing
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base b12f8aeb --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/build_plugins.py:union_controls matches routing.setup / skills/workflow-routing/scripts/setup.py:check_prior_guidance (canonical, entry, original). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against b12f8aeb (b12f8ae): 48 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q
    .                                                                        [100%]
    1 passed in 62.48s (0:01:02)
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q
    .                                                                        [100%]
    1 passed in 62.17s (0:01:02)
    exit 0

    DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 294.36s (0:04:54)
    exit 0

    git diff --exit-code e9858f79 542d9656 -- devtools plugins .claude-plugin skills examples docs tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py tests/fixtures/plugin-parity
    (no output)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q
    bringing up nodes...
    bringing up nodes...
    
    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 47%]
    ........................................................................ [ 57%]
    ........................................................................ [ 67%]
    ........................................................................ [ 76%]
    ........................................................................ [ 86%]
    ........................................................................ [ 95%]
    ...............................                                          [100%]
    751 passed in 1065.12s (0:17:45)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=5ce656aad2f13ae78f0f007b0ef9e570e3527a1da1b29d975bb7a12715e29041
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2
    reviewed: tests/test_gnd_existing_applications.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2)
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2
    reviewed: tests/test_sync.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1)
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/plan-r4 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2
    reviewed: tests/test_sync.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1)
    exit 0

    coders_tool.py check --base b12f8aebd9df0e23bce310cc9b26710e90ff6c10 --pending <private-message>
    check: 3 commit(s) checked after b12f8aebd9df0e23bce310cc9b26710e90ff6c10, 0 refused
    exit 0

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. Gemini reviewed the complete change diff, then the repairs. The first packet truncated later whole-file copies. Gemini did not run the applications or audit the external raw exports. The operator followed the packaged procedures offline and compared the fresh captures. No live agent, service writes, concurrent edit guarantee, arbitrary migration, tag or remote publication is covered. The two measured drivers had no reported gaps. The owner delegated the spec ruling and allowed local commits only.

## Refactoring review

Refactors EXECUTED. The paired builder uses one explicit invocation check for both optional entries while preserving the forecast-specific checks. The installed trial runner separates capture from strict replay. Check-out cases share one observation function. Each change ran behind the affected gates.

## Open questions

- Close must reconcile the preserved cases and files and the limit of additive evolution at the pin.
