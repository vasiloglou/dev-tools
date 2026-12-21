---
milestone: parallel-roadmap-phases
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_preview"
    exit: 1
    output: "4 failed in 1.52s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_review_compat tests/test_plugins.py::test_roadmap_preview_invocations --tb=short"
    exit: 1
    output: "11 failed in 8.67s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_review_history tests/test_process_roadmap.py::test_selected_phase_model --tb=short"
    exit: 1
    output: "5 failed, 3 passed in 8.64s"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/process-phase/scripts/phase_tool.py reader-audit --source skills/milestone/process-roadmap/scripts/roadmap.py --reader read_phase_inputs --consumer phase_eligibility --body-parameter body --format json"
    exit: 1
    output: "skills/milestone/process-roadmap/scripts/roadmap.py:1038 (phase_records): regex call in structured reader"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_review_round tests/test_process_roadmap.py::test_selected_phase_model --tb=short"
    exit: 1
    output: "6 failed, 3 passed in 13.23s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_review_round or selected_phase_model or selected_phase_graph_headers or selected_phase_review_history or selected_phase_review_compat' --tb=short"
    exit: 0
    output: "29 passed, 368 deselected in 42.32s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_review_residual --tb=short"
    exit: 1
    output: "3 failed in 3.88s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_preview"
    exit: 0
    output: "4 passed in 14.63s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_graph"
    exit: 0
    output: "5 passed in 9.52s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_readiness"
    exit: 0
    output: "12 passed in 43.45s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_effects"
    exit: 0
    output: "11 passed in 9.52s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_model"
    exit: 0
    output: "2 passed in 14.63s"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/process-phase/scripts/phase_tool.py reader-audit --source skills/milestone/process-roadmap/scripts/roadmap.py --reader read_phase_inputs --consumer phase_eligibility --body-parameter body --format json"
    exit: 0
    output: "\"sha256\": \"13d6ce8fc2def7233525b9fd2ab43f855de45c6977196ca59a543b4f874113a6\""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_dispatch_delivery.py -k 'roadmap_preview_invocations or (paired_workflow_guard and process-roadmap) or (paired_explicit_permissions and process-roadmap) or synced_phase_preview'"
    exit: 0
    output: "20 passed, 261 deselected in 9.19s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'roadmap_probe_rejects_missing_refusal or selected_phase_probe'"
    exit: 0
    output: "6 passed, 363 deselected in 105.03s (0:01:45)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py tests/test_tools.py -k 'early_duckdb_preview or resume_journey or another_phase_can_be_activated_once_the_roadmap_was_finished or progress_roadmap_restart_and_complete'"
    exit: 0
    output: "7 passed, 1612 deselected in 226.77s (0:03:46)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base origin/main"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_graph_headers tests/test_process_roadmap.py::test_selected_phase_review_compat tests/test_process_roadmap.py::test_selected_phase_review_history tests/test_process_roadmap.py::test_selected_phase_review_round tests/test_process_roadmap.py::test_selected_phase_review_residual"
    exit: 0
    output: "30 passed in 45.18s"
  - command: "\"$P/bin/dvt-python\" \"$C\" changed --base 585e0b33109fbdab6b7a760a3d0ee7d2cffec896 --strict"
    exit: 0
    output: "changed against 585e0b33109fbdab6b7a760a3d0ee7d2cffec896 (585e0b3): 59 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-1-REACH-START.json\""
    exit: 0
    output: "enforced cumulative: 5 obligations, 0 missing"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 585e0b33109fbdab6b7a760a3d0ee7d2cffec896 --pending ../record-message"
    exit: 0
    output: "check: 4 commit(s) checked after 585e0b33109fbdab6b7a760a3d0ee7d2cffec896, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
  trigger: "After each plugin rebuild and at close on beast-3"
  reason: "Verify generated delivery outside the first preview check"
evidence:
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/attestation.json
    sha256: 38c5e7b0e348529f4e25289a298d57ede70db9e0f708b7b32ed561060397c81b
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/BRIEF.md
    sha256: d3977c2064496d4b5c7a8491c345575e4def2545f2c7dfd5d1af03a2c8db0c56
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/FINDINGS.md
    sha256: 95f1483280894a62dd97a7c8bec92734bb8962748e1334273caccd862819ba4e
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/brief.json
    sha256: 2c926f5664063f27853957a77178fa03c87d908ffd48ae1005286c7a4a0633be
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/review.md
    sha256: 7a7f47eacf6dee9a6835489e2c4b036786fdc0f85ad155f4fb808fc7abf11b89
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/run.json
    sha256: db38b8f59819350971e816a72d00d1eff2de104acbb604ec3ca0d5c13367b999
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/model-comparison.md
    sha256: 12df82429d402861a4202bd212712daa36ed93fb7056428c45d45768618b31c6
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/model-results.json
    sha256: 21ca79de85dbfb3e746b2d5cb757e42d35bdff402f8348adaba22a3219f30763
  - path: .planning/milestones/parallel-roadmap-phases/evidence/phase-1/verification.json
    sha256: a1de3196d39f20bacd49739957ce4688c56eb2f75c5ab9a546e0e70d94d0c209
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-1-REACH-START.json
    sha256: 5678e8cf3adeec757290b603d10b9bcf005b5d5ac25513c11e6fcfc539cfcf46
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-1-approval.json
    sha256: cbef9a1dc0ad8df393ed8a45fd887b1654529a04da5fbc88d49b86255dc5627a
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-1-cases/answers.md
    sha256: c9427ecc949ed6058f59837e9ffba4d2589b5e67134c3e8dbcd2aa4b180099fa
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-1-cases/ordinary.txt
    sha256: 067ddfff16c4dcef30b38b6ca8378a58991afdd98fdcbdcd9999e780f435555b
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-1-progress.json
    sha256: 5cd5c9b43ae0da9131d8c5f784606ae4d4dc7d4f6a9c157adbcad9ea48ff27bc
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-1-ruling.md
    sha256: fdf489ee5feeb91d2b7c6b0c23abc5a315384a2e54c483fbf841328f36c0d696
  - path: .planning/milestones/parallel-roadmap-phases/notes/phase-1-spec.md
    sha256: 263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 95e7301713d50b7f6fd4f07dab486ab369ab95281363b7a3728bb1aaa294bf29
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 5ba64cbe02d82644ff3353c8bd090cd87b53a773fa95a57bbd64f7902914e092
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/brief.json
    sha256: 2e822860be361cb4481a6d76a699f3978fa22e71b143c4480ada3a254c79f7e1
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/diff.patch
    sha256: e2366ae6faaa13b21d675c97ef797b76d767affac494952f0f6f4540ac2d2a01
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/review.md
    sha256: 8d2b133487556e9a9c164a7a9b4cf713225ed89c8234f6d86d0dd5a7847f0609
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/run.json
    sha256: 752fc5bda667c56c3ff60d0500b54607c123f16460ccc0174b4db811687232d2
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/BRIEF.md
    sha256: af892c7b68c6195b9ccc598775b510422bf6a4ffe2e91c9708f553eb1079dba2
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 23cf42489ddf8815c56ee4c15cba722c4dfcf77bc449ac9891d4361ea4077e24
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/brief.json
    sha256: fa712e2186acd3885fb703e3470f6e0fb4e98c791d8dfb1273a4303c0efbe7fb
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/diff.patch
    sha256: ce164492dba0095069be7b6ff3e18754a4335a6c0d3ec2ae7183e37915be3a02
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/review.md
    sha256: b3bc7d3eee46e83c493577e24d55117473790f6cf918563cf8b5a2b800c9004a
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/run.json
    sha256: 871b24ab0b5f3e54d2692d4947ba3fb8938db5b4a41e66d7f999d409366bc1e3
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r3/BRIEF.md
    sha256: e6dcdf10f88399842f6baeea5a96cf4da3db8d82cdc8b6bd1161326fdef68f0d
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r3/FINDINGS.md
    sha256: 2b7578ec8fc23fc5078a435bc5f7da4719e7fe6b28cf99f7ddf6fb2764060c88
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r3/brief.json
    sha256: eabece1c61d1c70e7fc4eea2bb11310039dc6ea18e495756319b3110b3454d0c
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r3/diff.patch
    sha256: 2d169a44b391d17351e61fb33d0c3c60aa276e56febc8072945259db7103f8fc
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r3/review.md
    sha256: 65bfffed611a6a7733a3679d643f0344d9ab7e41676f8a1e8084b83bd76fe7a9
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r3/run.json
    sha256: 9abe8a504f6b022dd3d7266b78c73a49ab386d7999cc326bab834ad559a43db0
---

# Claim

The selected phases in issue #248 can be previewed without running them. The tested commit is 64e25a08eeb863e07bf90d2bae35cfc01a2de280. The owner approved D1–D4 for O1 and O6. The approval, implementation checkpoint, seven initial findings, repairs, clean review and separate verification are bound above.

Four rows are dependency-eligible in the fixture. 17.3 waits for 17.2. All five feed 17.6. The ordinary result withholds slots. Verified evidence, disjoint paths, current gates and four free slots produce four provisional offers. The installed guards select the saved phase workflow explicitly. The original milestone and single-phase calls remain available.

## Gate output (verbatim)

The header retains each selected command and summary. P denotes released dvtm 0.2.103, C its components_index.py and N the milestone notes. Tests and reachability ran on beast-3. The local attestation kept journal inspection local and forwarded the checked reachability scripts and index check to that matching checkout.

~~~text
4 passed in 14.63s
5 passed in 9.52s
12 passed in 43.45s
11 passed in 9.52s
2 passed in 14.63s
"sha256": "13d6ce8fc2def7233525b9fd2ab43f855de45c6977196ca59a543b4f874113a6"
20 passed, 261 deselected in 9.19s
6 passed, 363 deselected in 105.03s (0:01:45)
7 passed, 1612 deselected in 226.77s (0:03:46)
No output.
No output.
30 passed in 45.18s
changed against 585e0b33109fbdab6b7a760a3d0ee7d2cffec896 (585e0b3): 59 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
enforced cumulative: 5 obligations, 0 missing
enforced local: 5 obligations, 0 missing
check: 4 commit(s) checked after 585e0b33109fbdab6b7a760a3d0ee7d2cffec896, 0 refused
~~~

The reach report SHA-256 is 75c262540407392b07f91536f5efabb292749c6086663ba0e85591f5bcfdff66. The report is retained outside Git in the isolated beast-3 run folder and local supervisor files. The five removals concern workflow rendering, parity guidance, the release count and two synced delivery arms. The configured build replay checks packaging. The focused installed and synced examples separately check the runtime decisions.

## Review and repairs

An early reading covered the uncommitted files subsequently recorded at 477f98f0. The [initial ledger](evidence/phase-1/initial-reading/FINDINGS.md) and its two failing test selections explain the changes in c90673af. That reading cannot certify a clean head. The independent committed review used Claude Code at high effort. See the [answer](notes/reviews/phase-1-r1/review.md) and [ledger](notes/reviews/phase-1-r1/FINDINGS.md). The four r1 findings were repaired at ef1f3e27. [Round 2](notes/reviews/phase-1-r2/FINDINGS.md) confirmed the repairs. Its three new cases were reproduced and fixed at 24e4cd3c. The previous verification remained in place until its replacement. [Round 3](notes/reviews/phase-1-r3/review.md) approved 64e25a08. Its [two conservative refusals](notes/reviews/phase-1-r3/FINDINGS.md) were reproduced on beast-3 and assigned to Phase 2 P37.

## Refactoring review

Extracted preview_numbered_phases from the milestone probe so the two installed workflows can be replayed independently. The shared Snapshot already provides Git reads and the model owns readiness. Keep single-phase activation and milestone ordering separate because they have different dependency and write rules.

The component comparison suggested four similarities. The catalog lookup cannot render a workflow guard. The installed accounting fixture supplies a probe pattern but has no phase graph. The hand-off inventory cannot check committed exports. Reuse the snapshot and adapt Milestone.completion checks to numbered-phase evidence. The repaired catalog also records the changed authority for path attribution and the updated delivery pins.

## Measured cost

Base 585e0b33109fbdab6b7a760a3d0ee7d2cffec896, candidate 64e25a08eeb863e07bf90d2bae35cfc01a2de280. Original and applicable spec digests are 263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593 and 263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593. Approval history and ratios below come from phase_tool.py status --planning with those full revisions.

~~~json
{
  "base": "585e0b33109fbdab6b7a760a3d0ee7d2cffec896",
  "candidate": "64e25a08eeb863e07bf90d2bae35cfc01a2de280",
  "estimate_sha256": "263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593",
  "original_sha256": "263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593",
  "approvals": [
    {
      "revision": "585e0b33109fbdab6b7a760a3d0ee7d2cffec896",
      "sha256": "263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593",
      "estimates": {
        "source": [
          500,
          900
        ],
        "tests": [
          360,
          720
        ],
        "fixtures": [
          40,
          170
        ],
        "generated": [
          850,
          2100
        ]
      }
    }
  ],
  "categories": {
    "source": {
      "estimate": [
        500,
        900
      ],
      "original": [
        500,
        900
      ],
      "paths": {
        ".devtools/components/COMPONENTS.md": 11,
        ".devtools/components/modules/_root.md": 174,
        ".devtools/components/modules/skills.md": 25,
        ".devtools/components/scope-rulings/ci-local.json": 1,
        ".devtools/components/scope-rulings/generated-dvtm.json": 1,
        ".devtools/components/scope-rulings/generated-dvtp.json": 1,
        ".devtools/components/scope.json": 6,
        ".devtools/components/verification.json": 1,
        ".devtools/reach-evidence.json": 85,
        "devtools/PLUGIN_VERSION": 1,
        "devtools/build_plugins.py": 18,
        "devtools/ci_local.sh": 3,
        "devtools/plugin_inventory.json": 1,
        "devtools/plugin_parity.py": 53,
        "devtools/release_plugins.py": 3,
        "docs/milestone.html": 11,
        "docs/phase.html": 13,
        "skills/milestone/process-roadmap/SKILL.md": 27,
        "skills/milestone/process-roadmap/phase-preview/model.orm.json": 100,
        "skills/milestone/process-roadmap/references/preview.md": 80,
        "skills/milestone/process-roadmap/scripts/roadmap.py": 562
      },
      "added": 1177,
      "ratio": 1.3077777777777777,
      "status": "measured"
    },
    "tests": {
      "estimate": [
        360,
        720
      ],
      "original": [
        360,
        720
      ],
      "paths": {
        "tests/test_dispatch_delivery.py": 59,
        "tests/test_plugin_parity.py": 32,
        "tests/test_plugins.py": 45,
        "tests/test_process_roadmap.py": 705,
        "tests/test_release_plugins.py": 2
      },
      "added": 843,
      "ratio": 1.1708333333333334,
      "status": "measured"
    },
    "fixtures": {
      "estimate": [
        40,
        170
      ],
      "original": [
        40,
        170
      ],
      "paths": {
        "tests/fixtures/plugin-parity/cells.json": 10
      },
      "added": 10,
      "ratio": 0.058823529411764705,
      "status": "measured"
    },
    "generated": {
      "estimate": [
        850,
        2100
      ],
      "original": [
        850,
        2100
      ],
      "paths": {
        "plugins/dvtm/.claude-plugin/plugin.json": 1,
        "plugins/dvtm/skills/process-roadmap/SKILL.md": 41,
        "plugins/dvtm/skills/process-roadmap/phase-preview/model.orm.json": 100,
        "plugins/dvtm/skills/process-roadmap/references/preview.md": 80,
        "plugins/dvtm/skills/process-roadmap/scripts/roadmap.py": 562,
        "plugins/dvtp/.claude-plugin/plugin.json": 1,
        "plugins/dvtp/skills/process-roadmap/SKILL.md": 41,
        "plugins/dvtp/skills/process-roadmap/phase-preview/model.orm.json": 100,
        "plugins/dvtp/skills/process-roadmap/references/preview.md": 80,
        "plugins/dvtp/skills/process-roadmap/scripts/roadmap.py": 562
      },
      "added": 1568,
      "ratio": 0.7466666666666667,
      "status": "measured"
    }
  },
  "unknown": [],
  "planning": {
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/BRIEF.md": 140,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/FINDINGS.md": 27,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/brief.json": 197,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/review.md": 85,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-1/initial-reading/run.json": 37,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-1/model-comparison.md": 65,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-1/model-results.json": 43,
    ".planning/milestones/parallel-roadmap-phases/evidence/phase-1/verification.json": 71,
    ".planning/milestones/parallel-roadmap-phases/notes/phase-1-REACH-START.json": 1,
    ".planning/milestones/parallel-roadmap-phases/notes/phase-1-progress.json": 10,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/BRIEF.md": 142,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/FINDINGS.md": 18,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/brief.json": 213,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/diff.patch": 5040,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/review.md": 79,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/run.json": 37,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/BRIEF.md": 151,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/FINDINGS.md": 12,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/brief.json": 244,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/diff.patch": 5767,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/review.md": 71,
    ".planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r2/run.json": 37
  },
  "questions": [],
  "reason": null
}
~~~

The source category includes the generated component catalog and replay dispositions. The reader grew beyond the module estimate to handle history, conservative plan scopes and malformed inputs. Most extra test data lives in the test module, leaving the fixture category below estimate. The preview was demonstrated within the 90-minute first-result budget.

The authorized controller used Codex 0.177.4 with gpt-6.3-astra. One qualification and ten implementation turns completed. One launch was refused before a session or edit and consumed its reservation. The replacement completed under the original limit of twelve. For each completed implementation turn the released controller called usage_capture.check_phase with the current turn before editing and the observed run after stop. Both checks exited 0 for those ten turns. No completed implementation turn had an unresolved measurement gap. The installed attest --usage-stdin operation checked the latest completed driver turn privately. No private identifiers or account costs are included. The owner then authorized a separate bounded follow-up. Its qualification and one repair turn completed with the same measured checks and no gap. The latest private check covers the repair.


## Product at the tested revision

The owner authorized a replacement local branch to correct the evidence list. The original .planning/milestones/parallel-roadmap-phases/002-phase-1.md at bbd34bf7098af7723f57d13f485f5da62d88b698 has SHA-256 b37a0cfa97492ecab8ad4c9550fe637db64788548445e08147b93b7ae96c9484. That record treated product files as permanent evidence and prevented subsequent phases from updating them. The header retains the immutable evidence. These product digests refer to commit 64e25a08eeb863e07bf90d2bae35cfc01a2de280. The review, gates and attestation are unchanged.

| Path | SHA-256 |
|---|---|
| .devtools/reach-evidence.json | f98cf5073f69e7052496c2bd78f00d2da3a0888519bf8dbad6ec5eb9a29d58eb |
| devtools/PLUGIN_VERSION | 5c4a143e5b3305de27e0a1415e559b392899dedb99bc2f0d12286ac8e45b1a48 |
| devtools/build_plugins.py | 611cd4e2fc124bdcf90a901f8d6d46a09c2ba879a869a3b73b0c3953e3a93596 |
| devtools/ci_local.sh | 4ae80cc82f3d6d4bfc5cacbbc6a5ad1e69f1ed407cd3777f0caf8444fc82ae9f |
| devtools/plugin_inventory.json | 4f092deb2012d1194caf2d723fa9e9004c69cf758802b3309bb5c56268c9585d |
| devtools/plugin_parity.py | b5684f4a352859018aa3e8304883e038f2efba83ffc6844f06e35bb619ba6364 |
| devtools/release_plugins.py | e34257575e35fd1c6b4ed455ffa3784cb30840126c75bb412233c9b5c473890d |
| docs/milestone.html | c7822083308b4199c02afd1186d42a2c46b20aff2a56277c8b12eea6fd0a2738 |
| docs/phase.html | 5bac45c59388c976e07b81c229e43edfe611f60c37ad500a6db53b4b85906470 |
| plugins/dvtm/.claude-plugin/plugin.json | 343fc0bf38da3cff260ebcfad710a0264f5583852d0717ef405751b8d72cec72 |
| plugins/dvtm/skills/process-roadmap/SKILL.md | 7aac39f622d475e7803cff0a9a696efe0b6ff120c26ce1b10405e746f2a88681 |
| plugins/dvtm/skills/process-roadmap/phase-preview/model.orm.json | c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66 |
| plugins/dvtm/skills/process-roadmap/references/preview.md | 9e56a52a6f6bfac918697642fa6f9934150a4c29287fd2c98b582bb97be175e0 |
| plugins/dvtm/skills/process-roadmap/scripts/roadmap.py | 13d6ce8fc2def7233525b9fd2ab43f855de45c6977196ca59a543b4f874113a6 |
| plugins/dvtp/.claude-plugin/plugin.json | f8027d74c874ac0766d475f680b3ff67af7a41b1a3245ee9a4f88e485bc978ae |
| plugins/dvtp/skills/process-roadmap/SKILL.md | f06041e26a1a3f02e22b6ab94f780b7bc584a6201e997770306354e7d6499428 |
| plugins/dvtp/skills/process-roadmap/phase-preview/model.orm.json | c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66 |
| plugins/dvtp/skills/process-roadmap/references/preview.md | 9e56a52a6f6bfac918697642fa6f9934150a4c29287fd2c98b582bb97be175e0 |
| plugins/dvtp/skills/process-roadmap/scripts/roadmap.py | 13d6ce8fc2def7233525b9fd2ab43f855de45c6977196ca59a543b4f874113a6 |
| skills/milestone/process-roadmap/SKILL.md | 1d7928bb860a4f9671a4bade5cb3a3bc01b6f5303ddbc595891d0267739d413e |
| skills/milestone/process-roadmap/phase-preview/model.orm.json | c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66 |
| skills/milestone/process-roadmap/references/preview.md | 9e56a52a6f6bfac918697642fa6f9934150a4c29287fd2c98b582bb97be175e0 |
| skills/milestone/process-roadmap/scripts/roadmap.py | 13d6ce8fc2def7233525b9fd2ab43f855de45c6977196ca59a543b4f874113a6 |
| tests/fixtures/plugin-parity/cells.json | 73f0074f417dc95ca940aa22e8a3517c282b2bfca40a2e3130ec84d9e3808d69 |
| tests/test_dispatch_delivery.py | 95457917a6c74596d0d88d8aea1c0bb31aceecf293bf69b06a7ac746a1143438 |
| tests/test_plugin_parity.py | 80f4ce195b3ed8351dad6613e4270875a2710cac7300f16521647e50a0926415 |
| tests/test_plugins.py | a1da071418b8a0925740dcde5d9b4f25073c74c550e86d405a671264de96cf58 |
| tests/test_process_roadmap.py | ba6d8837859089669446f2adf3d26f837ec4678839a5791697f7cf5d3c69fdd4 |
| tests/test_release_plugins.py | 26e8ac955633c66be677d0b54911d0b8e52587b72dba881dd76bce7528b78708 |

## Boundary

The review limit applies here. In the workflow’s words, one reviewer is one reviewer. The examples exercised installed copies, synchronized projects and a controlled observer. No live worker, durable reservation, regression schedule, integration publication, tag, GitHub action, full suite or deployment was tested or authorized here. The 144 combinations cover the model's declared input vocabulary. A glob without a safe literal parent holds. An ambiguous owner still blocks conflicting paths. An ordinary transition needs a trusted decision and native evidence requires replay.

## Open questions

Phase 2 P37 carries phase-1-r3 F1 and F2. Check no-space headings and unrelated state keys containing nonbreaking spaces against the shared reader.

Phase 2 must demonstrate the dispatch and recovery obligations O2–O5, including the early refill and verified join, and preserve O6. Preserve first failures and investigate the intermittent dispatch results from #171 when running that harness.

## Refuted premises

A flat busy-path list does not identify owners by position. Requiring one parent for every ordinary completion incorrectly held root and merged histories. Generated guidance can change working sync paths even when its source example is correct.
