---
milestone: architecture-ontology
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-09
gates:
  - command: 'GitHub full CI run 48465835663, Ubuntu Python 3.11 All tests'
    exit: 1
  - command: 'pytest -p no:cacheprovider tests/test_phase_branches.py tests/test_plugins.py::test_phase_tool_in_a_plugin_reads_the_projects_settings tests/test_plugins.py::test_a_rule_change_in_a_plugin_project_needs_a_decision tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation tests/test_from_gsd.py tests/test_tools.py::test_a_new_project_is_clean_after_sync_and_setup tests/test_tools.py::test_the_skill_check_can_be_limited_to_what_the_sync_delivered tests/test_tools.py::test_pre_trial_sync_upgrades_and_runs_a_plain_trial_without_gnd tests/test_ontology_admission.py -q'
    exit: 0
  - command: 'python devtools/build_plugins.py --check'
    exit: 0
  - command: 'python plugins/dvtm/skills/components/scripts/components_index.py --check --strict'
    exit: 0
evidence:
  - path: .planning/milestones/architecture-ontology/012-close.md
    sha256: 736a687fcf68326f294a53c543c1fc735a6a9c398b6ce9c9c68577ecb0a94ef8
  - path: devtools/PLUGIN_VERSION
    sha256: bc74cca742e82daa3d1d50088f097989b9a2ffb19c64886ec0c11ec0606ae7b4
  - path: docs/ontology.html
    sha256: c491cde18d69821870714d3a9765e3e2c40619a8142f5a69044dc0e9cec61199
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 0590c8738ff6cbf424a8eee882ceff681046cf1174092e9827dc287632a1d397
  - path: plugins/dvtm/skills/process-milestone/SKILL.md
    sha256: 195f05fced06adaf4f972bdcd802927d4ce94197542c14e3258025ba25d74fe2
  - path: plugins/dvtm/skills/process-phase/SKILL.md
    sha256: 375c8f7df33eb96ce927fc2efb1ed9c55a687caa014f7e66598f72527a96f3c4
  - path: plugins/dvtm/skills/start-milestone/SKILL.md
    sha256: 3dcca0555b5df136b02ec78b3be9611156d62add48b0e923c17ba5b0e05e6315
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: f80bff89a9cd7fdc1adfb64e64d422f3fee701c33d8a2d6b627deeb5d5f5da5f
  - path: plugins/dvtp/skills/process-phase/SKILL.md
    sha256: 58f5f105d3af520cef712b52d896c9fe3be96f478603ee364eb7986c1ecc322a
  - path: skills/milestone/process-milestone/SKILL.md
    sha256: 4a67c6ae54ba85150422b9cf1051e371a479b041505c7943c9505f3bbc28ceef
  - path: skills/milestone/process-phase/SKILL.md
    sha256: fee8730a449027866771868941a7384cfee13c6ffc6e513c5ae252210ea69921
  - path: skills/milestone/start-milestone/SKILL.md
    sha256: 48d3999c9e997643fa97fe8b065733a20b5b6e7cb9d95fa4ad08f60dc5bbbd08
  - path: skills/phase/process-phase/SKILL.md
    sha256: 7c6fc0f8f651ec08ae5d31c139e343ce258747b35f51f7a64c0f83b87866116e
  - path: tests/test_ontology_admission.py
    sha256: 079d9702d12ef4e13e097b0590e9c40779adc1876712ae3abc29ba10a18fd227
  - path: tests/test_phase_branches.py
    sha256: 14acd2ab00d49f56eea835434e758dd076f626948024a0c1c3f147a7b7649e99
  - path: tests/test_plugins.py
    sha256: 24fea14f8399911b0bb88e24faccb2b93d8d9aa359602971e2ed405b2278811e
---

# Architecture-ontology close CI repair

## Claim

The first full matrix found a shared-navigation discrepancy, a cross-skill reference that broke local skill lint, and plugin and branch fixtures that did not account for signed admission. The targeted regression run on the corrected tree exited 0.

## Gate output

    36 failed, 1753 passed, 9 skipped in 1521.29s (0:25:21)
    91 passed in 79.73s (0:01:19)

The first line is the Ubuntu Python 3.11 job in [run 48465835663](https://github.com/vasiloglou/dev-tools/actions/runs/48465835663) on merge `77a8ed2593e2f388bc8af86c7a9aff721cd0d44f`. The second is the targeted local result after repairing the failures. Both platform and commit identities remain available in the GitHub run.

The ontology guide now uses the shared navigation. The workflow skills describe the components skill's admission script without presenting it as a script in the current skill directory. Plugin setup fixtures use real signed zero-source policies, including the entire fixture metadata census. The branch-specific fixtures isolate the branch checks after admission. The existing real admission tests remain in the targeted run.

## Boundary

This record preserves the original [numbered close](012-close.md) and its owner-approved Phase 2 effort residual. The repair touches the guide, skill references, plugin delivery and test fixtures. The original matrix result remains historical. This new numbered close record triggers a fresh full matrix on main, which must succeed for administrative closure.

## Open questions

- Verify the new main push matrix and the guide after this correction reaches main.
