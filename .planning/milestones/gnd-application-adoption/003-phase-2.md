---
milestone: gnd-application-adoption
station: phase-2
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-15
gates:
  - command: "ruling: delegated (auto=true) approved .planning/milestones/gnd-application-adoption/notes/phase-2-spec.md sha256 d40d689d7829ed8a9c4c0c5d2db771be051c96582c1a4100e4269d86e99e62b7"
    exit: "n/a -- ruling"
    output: "Delegated approval under auto=true of phase-2-spec.md at SHA-256 `d40d689d7829ed8a9c4c0c5d2db771be051c96582c1a4100e4269d86e99e62b7`. Scope includes the additive trial, paired delivery and the offline cases in the table. The owner authorized local commits only and local branch integration for adoption."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-2 --harness codex --session <private> (adoptionP2)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-2 --harness codex --session <private> --completed <private> (adoptionP2)"
    exit: 0
    output: "Phase completion check exited 0 with 72 observed usage row(s)."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-2 --harness codex --session <private> (adoptionFix2)"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --milestone gnd-application-adoption --phase phase-2 --harness codex --session <private> --completed <private> (adoptionFix2)"
    exit: 0
    output: "Phase completion check exited 0 with 35 observed usage row(s)."
  - command: "review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/plan-r4 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2 .planning/milestones/gnd-application-adoption/notes/reviews/plan-r4 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3"
    exit: 0
    output: "reviewed: tests/test_sync.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q"
    exit: 0
    output: "........................................................................ [ 39%]\n........................................................................ [ 78%]\n........................................                                 [100%]\n184 passed in 189.62s (0:03:09)"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-adoption/notes/phase-2/reach-start.json --output .planning/milestones/gnd-application-adoption/notes/phase-2/reach-result.json --summary"
    exit: 0
    output: "enforced cumulative: 7 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3a422eb3 --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found\nsearch rules: no new findings\ncapability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.\nchanged against 3a422eb3 (3a422eb): 40 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py::test_installed_adoption -q"
    exit: 0
    output: ".                                                                        [100%]\n1 passed in 38.42s"
  - command: "DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py::test_installed_adoption -q"
    exit: 0
    output: ".                                                                        [100%]\n1 passed in 38.46s"
  - command: "DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q"
    exit: 0
    output: ".                                                                        [100%]\n1 passed in 43.84s"
  - command: "DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q"
    exit: 0
    output: ".                                                                        [100%]\n1 passed in 43.91s"
  - command: "DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q"
    exit: 0
    output: "........................................................................ [ 32%]\n........................................................................ [ 65%]\n........................................................................ [ 98%]\n....                                                                     [100%]\n220 passed in 191.12s (0:03:11)"
  - command: "git diff --exit-code 266b36a6 HEAD -- devtools plugins .claude-plugin skills examples docs tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py tests/fixtures/plugin-parity"
    exit: 0
    output: "(no output)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q"
    exit: 0
    output: "bringing up nodes...\nbringing up nodes...\n\n........................................................................ [  9%]\n........................................................................ [ 19%]\n........................................................................ [ 28%]\n........................................................................ [ 38%]\n........................................................................ [ 47%]\n........................................................................ [ 57%]\n........................................................................ [ 67%]\n........................................................................ [ 76%]\n........................................................................ [ 86%]\n........................................................................ [ 95%]\n................................                                         [100%]\n752 passed in 1206.67s (0:20:06)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "(no output)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=e99857a4de62d4f7667b3aa20745fc516808a8e62e62ffa7dabac8c4172ecb23"
  - command: "review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2"
    exit: 0
    output: "reviewed: tests/test_gnd_application_adoption.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2)"
  - command: "review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2"
    exit: 0
    output: "reviewed: tests/test_sync.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1)"
  - command: "review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/plan-r4 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2"
    exit: 0
    output: "reviewed: tests/test_sync.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1)"
  - command: "coders_tool.py check --base 3a422eb367c4c3f2613240d665e62405d13b95ab --pending <private-message>"
    exit: 0
    output: "check: 3 commit(s) checked after 3a422eb367c4c3f2613240d665e62405d13b95ab, 0 refused"
slow_cadence:
  command: uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
  trigger: milestone close
  reason: Focused application and delivery gates cover each phase.
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: ae8d13ed676b57f3559ffa12bcf449fc7f671f4d31ad50cbbf1798983cab5415
  - path: .devtools/reach-evidence.json
    sha256: 7ec358655cf0258df4e2722f7161b4da1d96176ba034bfad693b5c67ac9bd0ce
  - path: .planning/milestones/gnd-application-adoption/notes/auto-intake.md
    sha256: dd6bc38c6e314400f5e8fd61c3633ca38df3858d0e9ac9b6be5524e06f6d409a
  - path: .planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md
    sha256: e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/admission.json
    sha256: 0f6b090dfdad8e207fbe5cadad2aa5568dd85288957e55cba37c24af1442471f
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/dvtm.json
    sha256: 63b036931074f67edf0aeb37c1c7f3d6a7995abd512ab15f6fadeb2422adbc1c
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/dvtp.json
    sha256: fbb7cdced870b23333dfe570a2aaec3e5b1a84495d9e7588808ad38b4717866b
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/executed.txt
    sha256: 28acdb655490e97ca2f64de5d509d59d832f1fabc54a2fd7d2341c6c1c22b818
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/extension/dvtm.json
    sha256: 85d860f7c695575b3daa3a94e478173eea640ec482e1c4bb7888c383289e9999
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/extension/dvtp.json
    sha256: 264b673281b22b8761fdece33dcdce2278421e3a701de24052034900e6fe9c77
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/hook.json
    sha256: 0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/integration.md
    sha256: 2fbe9481d87a81b83f4621ddab4d9b4e3a7ddba968f780b55d6348460736456a
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/preview-ruling.md
    sha256: 11ff19c2807b48b4d8f31dc7c3af0c1165d229691d8c49817d5363ccb81c76b4
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/reach-start.json
    sha256: 742d71de9a499f5f6c3d8799851267eba6c837d8d988dbf6c8693f1abb945b11
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/review-controls.md
    sha256: b5f7ec4d27ff02c2f9c8766b12b4283fe8194b9e42452faca70b510ad3fdc858
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/trials.md
    sha256: beff5d4fc51ae6776e3eb9b944ac4ec5370a4be15cbcf8447daada18e154af17
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2/verification.md
    sha256: 9f918e3b7dad824bd0beaeddd518e3d9ef5773348f55395631b985374d1df249
  - path: .planning/milestones/gnd-application-adoption/notes/phase-2-spec.md
    sha256: d40d689d7829ed8a9c4c0c5d2db771be051c96582c1a4100e4269d86e99e62b7
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 50ee0e52af39db0e26aadaad249947ab5ad846eec51b45791c8883f6178a495b
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: ae1091e5adacb9bbedcb46167ee873b7ba6bb473cf3642630bdda5172c9f5b8f
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/brief.json
    sha256: 3e7bd316766322678a6f7148207a4dceed4338d90a982715313d614bbc8eae9f
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/diff.patch
    sha256: 5bd07bb55dd659fd750ce2bc8bddaf2ce0f4e9dcc66f7b5e8e26b9a736a69576
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/review.md
    sha256: 5efc263d44cb279db89690fced867dc7d043f4363330c9526bb048cbe9ad1275
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/run.json
    sha256: cce99d10e44d32d418eb14f60478574f947d2fe8a131bcb26276894cb4c2ec30
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2/BRIEF.md
    sha256: 06009999fdf219c5f56d6408f0c2e0b33c7309618b51de47ffa70da88e060a6b
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: 3d85488c56e15b646ccb0b75ef56b9442f6891fcca2d34b88790a3d4c0df05e0
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2/brief.json
    sha256: 17a6a45a42c9d6d9c9c73a62d102b99a0f6df9d3171739da062155e69cffb4e9
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2/diff.patch
    sha256: 561d69f6f40e16b1c0558db49cde4e05930071d5caca6352895be1411ff34b22
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2/review.md
    sha256: 923828cb882e8cf1fa0c002fa588df93e7bb392df749f6d4b21be2ad567f236c
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2/run.json
    sha256: 7dfd56e8540d183ab3ca1dc029b8c9f3494bda3b8236ea21b79e90214bb5a0c9
  - path: devtools/PLUGIN_VERSION
    sha256: 32184eeb4002cad5b1e85217985dcd1f1af0e3719af2958b1b712cfd8a0a2554
  - path: devtools/ci_local.sh
    sha256: 21f65de9bbcd9bf2d596450fe350f0caaa9ce1a9c35c98e6cfe59ed0e327663a
  - path: devtools/plugin_parity.py
    sha256: 459b1679b370f2033f6ec2ff0da2031af5224d0b5f7f7ddf18a2473f3bb236ef
  - path: devtools/release_plugins.py
    sha256: 470910b5553b1cd1d4af2670fdc5517895f9634ea6bdb8e2d602f759f5f46bdb
  - path: docs/adopt.html
    sha256: cf111653e8aa5a6f41eece9658e0bd63858ab764dc81d0bb809afa3ae81ee711
  - path: docs/gnd-application.html
    sha256: 5a8dc7cf45cbe33d3f77392e3756f94bbb65e5482894330b3828cb96870dc68a
  - path: docs/index.html
    sha256: ec9dcf72f1e6d1f28d228b23d085cb6124cf1f3d91def6318e9765ae646ca869
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 8d2118311b61c3b483e2ef396ff98bcca3675094451a886257be574cc573be27
  - path: plugins/dvtm/skills/gnd-existing-applications/SKILL.md
    sha256: de05ad3f53f855397c9f85bef7447f048ca1154973b4671ca4f63a70888e1d8e
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: b7cfaec9d22ade312323c275b634b584cb578a234b0dd798f0ae0d08bdd37b36
  - path: plugins/dvtp/skills/gnd-existing-applications/SKILL.md
    sha256: 71764c6dc07788ffcc4dfc286bd610c39a84f9ea61faa84ff820b72af67672c8
  - path: skills/gnd-existing-applications/SKILL.md
    sha256: c878f77c92c28c14b1f2af0e5c72a036d860f5138b2f147b868d0cac2b6f6e47
  - path: tests/fixtures/gnd-existing-applications/extension/README.md
    sha256: 0ba9c9503c83a485494cb054b4bbc4ab3f84790115646c3690502dc71aec92ed
  - path: tests/fixtures/gnd-existing-applications/library/README.md
    sha256: d77918c007f73aa6aac614755a6657d118e75b840371534ce30cde92edee5d8d
  - path: tests/fixtures/gnd-existing-applications/library/policy/src/renewal.py
    sha256: df0a08fd2fc64851efe70ccf60e507dec836dddd191afe97a9348acf56f506c8
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 9d0eb9af6006bc0731bcc6545b92d0cf54dfebdfbd43c2e1188200f198f672c9
  - path: tests/test_gnd_application_adoption.py
    sha256: 3dc22e269484cad064bbfd0349f12c7e518af56f7f33f237effa171af1098960
  - path: tests/test_gnd_existing_applications.py
    sha256: 7cbcc37ee2053ab15b0156f9f5e513529b3e8f25884c751f2cd68cd5e774df62
  - path: tests/test_plugin_parity.py
    sha256: 0691dc0ecc1f3095f1c84749b36e9aadbbe800dc6dba988a1a5f8abf7a1f3d5b
  - path: tests/test_sync.py
    sha256: ec18456cf441249fca6b329a7f956655be751d95541690278865fdd30dc13cbc
---

# Claim

A3 and A4 deliver first adoption and extension through the same explicit-only procedure in both plugins at local version 0.2.33. The integration replay of 184 cases preceded the spec. The final application gate executed all 220 cases and replayed four fresh recordings. The five-file delivery gate ran 752 tests with five workers on beast-3 at 266b36a6. The Git comparison verified unchanged delivery inputs after repairs. The updated application, build, ancestry-based compatibility and parity checks ran on 613b31db.

## What shipped

The installed trial recovers the original library behavior before changing it. Native loan facts drive the new operation. Only the current reserved case changes from renewal to denial. Both overdue cases retain the overdue reason in either report order. The public caller emits no effect on denial. Summary and invalid-input diagnostics stay intact. The model and adapter are bound independently of the frozen recovery evidence. The applied files remain inside the fresh subtree and renewal adapter. Complete models route to extension. Incomplete, ambiguous or unsupported cases stop without writes. The original new-app guard and all eleven badge controls still work with both updated procedures.

## Failed controls and recovery

Three plugin controls and three application controls failed before the change. The preview-only and digest probes stopped deliberately before acceptance. The initial commit check required rereading the parity, release and release subsystem entries. The recorded update and managed check then exited 0. The changed-index hand-off inventory suggestion handles ignored files, a different concern from checking packaged release behavior. No new module or optional custom rules file was needed.

Cumulative reach needed seven refreshed dispositions for inherited builder and release behavior under the new package inputs. Local reach had no new obligations. The base and head build replays are bounded to their command results. Separate mutation tests exercise policy refusals. Eighteen failures reproduced Gemini's two findings before the fixture and test repairs. The 37 focused repair cases exited 0. The actual pin disproved the premise that denied transitions always lack a computed post-state. Every recorded denial withheld the hypothetical effect.

Gemini approved both repairs in the second round. All adjudicated phase findings are resolved. The four recordings cover the approved installation matrix. The separate baseline, compatible reference check, target drift and native reservation observations resolve the plan review carryover.

## Gate output (verbatim)

    ruling: delegated (auto=true) approved .planning/milestones/gnd-application-adoption/notes/phase-2-spec.md sha256 d40d689d7829ed8a9c4c0c5d2db771be051c96582c1a4100e4269d86e99e62b7
    Delegated approval under auto=true of phase-2-spec.md at SHA-256 `d40d689d7829ed8a9c4c0c5d2db771be051c96582c1a4100e4269d86e99e62b7`. Scope includes the additive trial, paired delivery and the offline cases in the table. The owner authorized local commits only and local branch integration for adoption.
    exit n/a -- ruling

    usage_capture.py check --milestone gnd-application-adoption --phase phase-2 --harness codex --session <private> (adoptionP2)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-adoption --phase phase-2 --harness codex --session <private> --completed <private> (adoptionP2)
    Phase completion check exited 0 with 72 observed usage row(s).
    exit 0

    usage_capture.py check --milestone gnd-application-adoption --phase phase-2 --harness codex --session <private> (adoptionFix2)
    Phase entry check exited 0.
    exit 0

    usage_capture.py check --milestone gnd-application-adoption --phase phase-2 --harness codex --session <private> --completed <private> (adoptionFix2)
    Phase completion check exited 0 with 35 observed usage row(s).
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/plan-r4 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2 .planning/milestones/gnd-application-adoption/notes/reviews/plan-r4 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3
    reviewed: tests/test_sync.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 39%]
    ........................................................................ [ 78%]
    ........................................                                 [100%]
    184 passed in 189.62s (0:03:09)
    exit 0

    reach_gate.py phase --target origin/main --state .planning/milestones/gnd-application-adoption/notes/phase-2/reach-start.json --output .planning/milestones/gnd-application-adoption/notes/phase-2/reach-result.json --summary
    enforced cumulative: 7 obligations, 0 missing
    enforced local: 0 obligations, 0 missing
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3a422eb3 --strict
    WARN `--no-project` was provided, but no project was found
    search rules: no new findings
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 3a422eb3 (3a422eb): 40 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py::test_installed_adoption -q
    .                                                                        [100%]
    1 passed in 38.42s
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py::test_installed_adoption -q
    .                                                                        [100%]
    1 passed in 38.46s
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtp uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q
    .                                                                        [100%]
    1 passed in 43.84s
    exit 0

    DVT_GND_CAPTURE=<external-directory> DVT_GND_PLUGIN=dvtm uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py::test_installed_extension -q
    .                                                                        [100%]
    1 passed in 43.91s
    exit 0

    DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 98%]
    ....                                                                     [100%]
    220 passed in 191.12s (0:03:11)
    exit 0

    git diff --exit-code 266b36a6 HEAD -- devtools plugins .claude-plugin skills examples docs tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py tests/test_ci_local.py tests/test_release_plugins.py tests/fixtures/plugin-parity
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
    ................................                                         [100%]
    752 passed in 1206.67s (0:20:06)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=e99857a4de62d4f7667b3aa20745fc516808a8e62e62ffa7dabac8c4172ecb23
    exit 0

    review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2
    reviewed: tests/test_gnd_application_adoption.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2)
    exit 0

    review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2
    reviewed: tests/test_sync.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1)
    exit 0

    review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/plan-r4 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2
    reviewed: tests/test_sync.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1)
    exit 0

    coders_tool.py check --base 3a422eb367c4c3f2613240d665e62405d13b95ab --pending <private-message>
    check: 3 commit(s) checked after 3a422eb367c4c3f2613240d665e62405d13b95ab, 0 refused
    exit 0

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. Gemini read the complete implementation diff and a separate repair packet. Later duplicate file bodies and the plan were truncated in the first packet. The reviewer did not run the trials or inspect the full JSON exports. The supervisor ran those checks offline. The example recognizes its two verified integrations. Other sources and arbitrary model versions require their own evidence. No live agent, production application, remote service, publication or migration is covered. The measured drivers reported no gaps. Spec approval was delegated under auto=true.

## Refactoring review

Refactors EXECUTED. The equivalent and evolved fixtures share recovery, validation, conformance, CLI observation and transition checks. Both trials reuse extension's installed-skill and evidence runner. Historical recordings retain their original bindings. The combined gate covered both workflows after the repairs.

## Open questions

- Close must reconcile the decision boundary, no-write repeat routing, prior evidence and final replay.
