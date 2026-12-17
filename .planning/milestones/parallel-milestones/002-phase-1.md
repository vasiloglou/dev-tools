---
milestone: parallel-milestones
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-16
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py::test_early_duckdb_preview -q"
    exit: 1
    output: "2 failed in 2.50s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -k 'forward_ref or first_phase_at or new_topic or new_output_base or malformed_current or moving or observations and path' --tb=short -q"
    exit: 1
    output: "17 failed, 2 passed, 88 deselected in 58.97s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py -k 'forward_ref or first_phase_at or new_topic or new_output_base or malformed_current or moving or observations and path' --tb=short -q"
    exit: 0
    output: "19 passed, 88 deselected in 82.82s (0:01:22)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py::test_early_duckdb_preview --tb=short -q"
    exit: 0
    output: "2 passed in 16.07s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_process_roadmap.py --tb=short -q"
    exit: 0
    output: "107 passed in 444.54s (0:07:24)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_actions.py tests/test_workflow_routing_setup.py --tb=short -q"
    exit: 0
    output: "423 passed in 533.44s (0:08:53)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_sync.py tests/test_release_plugins.py tests/test_ci_local.py -q -n 4 --maxschedchunk=2 --tb=short"
    exit: 1
    output: "11 failed, 794 passed in 2917.60s (0:48:37)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests/test_plugin_parity.py::test_feature_mutations --lf --lfnf=none -n 2 -q --tb=short"
    exit: 0
    output: "11 passed in 417.66s (0:06:57)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 201 paths, 57 executable pairs, 0 skipped, sha256=c642ed84e13bf4f780085b63e9b8811ae88a6eca916ec7697512c89573e721cd"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/parallel-milestones/evidence/phase-1/reach-start.json --summary --output ../reach.json"
    exit: 0
    output: "enforced local: 13 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "version in the tree: 0.2.52"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base bee7427f5b2700cb680f87cb5271f88748b99b5f --strict"
    exit: 0
    output: "changed against bee7427f5b2700cb680f87cb5271f88748b99b5f (bee7427): 97 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/process-phase/scripts/phase_tool.py status --planning --milestone parallel-milestones --phase phase-1 --format json --base \"$(git rev-parse d40bc642)\" --candidate \"$(git rev-parse 87507e2d)\""
    exit: 0
  - command: "\"$PY\" \"$P/skills/coders/scripts/coders_tool.py\" check --base bee7427f --pending \"$msg\""
    exit: 0
    output: "check: 4 commit(s) checked after bee7427f, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered milestone close record reaches main"
  reason: "Focused tests and parity cover each increment."
evidence:
  - path: .planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md
    sha256: 90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973
  - path: .planning/milestones/parallel-milestones/notes/phase-1-spec.md
    sha256: a1ef41cf03d2a5e2efe722cf9601878861301ebcaf43a8e4e8643398535cc70e
  - path: .planning/milestones/parallel-milestones/notes/phase-1-gate.md
    sha256: 48c669b65efa9f84e97bf039b2a76216cbf608e8e4251657ee19b61ef450a92f
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-1-r4/BRIEF.md
    sha256: ad9253a18cbaca79c838652676e4ccd1eed4d21575857732c8b5ccbb82339ce7
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-1-r4/FINDINGS.md
    sha256: cd2a2ee741008dc8a2b67bc958d7fb96a79fe0aa49b79ee4451ec4d51980bf30
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-1-r4/brief.json
    sha256: 18fa74762171f2f364e34dd5180292fe6a7e6adab2150456a27c8ded0f6d22b4
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-1-r4/diff.patch
    sha256: 9a040e07246569ce2aaac5f3dd19adcd236ab1bef60c82112c38546da2a4113a
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-1-r4/review.md
    sha256: 2333385d1fbf4a6d38dab0242e290d689500ae3dc376972b4e94aa27c7bd6e06
  - path: .planning/milestones/parallel-milestones/notes/reviews/phase-1-r4/run.json
    sha256: d517256daeb2e9f8a62bcf47a9ac559d9566380bced3d3fa20d61e059be1e3a1
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/entry.md
    sha256: 75075210281210ecf07cac9558a08bc1d1db2693449f897997afb03fa3fa5cd2
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/estimate-actual.json
    sha256: 83dfbad91812362ddec7b30ad951e362be83b3c804c7d2bf58975f6c266f5a44
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/first-run.md
    sha256: 463a93337e739533323bf7ca22858557f27a75446d0f0ae8b0e7a913f18365ba
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/r4-verification.md
    sha256: 511c952d945e47b9caceffc869555c99dad6b7c6e3cc947911d621c4a462d0ef
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/reach-start.json
    sha256: 40ad43c9a9a477f83194485bb1efea75dcfbcd27e77ac1ebb5d7954d45b98312
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/runs/g1-native.txt
    sha256: 723bc18d9941a2a7f79338998fb5d9e9bb19cb38900bb6747471118bdb244205
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/runs/g1.txt
    sha256: 3f2be5e1b2ce940864cb84b2cab0730805bd3a4b569ead1df24b7a3eeef1ae32
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/runs/native-reach.json
    sha256: ae4d2713163b59f01c97f28607f7078f8549e9ebb922e248be1dcdbc2c86ba49
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/runs/preview-reach.json
    sha256: 3a936951ec3224650f5bedd3fa0ff01b00aa39e6ca5edb36a971aff0dc8ad5f3
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/runs/r4-checkpoint.txt
    sha256: 9eb70621f678dd5fafbf328c74b25cd851fbc139f508b2e561e6e41e3b513bfb
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/runs/r4-reach.json
    sha256: 464b1291734df17ad2ab1b03f616c052eb23046393b914e0cf145767052d6014
  - path: .planning/milestones/parallel-milestones/evidence/phase-1/verification.md
    sha256: 61279f3a559ade5d92f234a11c16d5a0c81161d54f1042bc42fcbe54de964c85
---

# Claim

G1 establishes read-only roadmap preview on the selected local histories. O1, O2 and O8 cover the graph, workflow evidence and delivery. Phase 2 can take up dispatch at its own owner gate.

## What shipped

The failing harness at 60fea9d9 preceded the reader, paired plugin builds and native proof checks. The first focused run reached the missing public entry within ten minutes. With 27 and DuckDB verified while Pyrel and Soufflé remain active, preview should admit only the first phase of 31 for authority checks. The observed row below matches that expectation. Later phases still need order and support evidence.

Gemini round 4 reviewed e0d49acf after incomplete attempts. One reviewer is one reviewer. F1–F3 reproduced before repair at 136dd6f6. F4 was rejected against the three-digit native inventory. Completed usage checks succeeded for four qualifications and six implementation turns. Three pre-entry refusals remained charged. Private traces live outside history and require their holder to verify.

## Gate output (verbatim)

Selected lines from beast-3 and the local attribution check. P denotes released dvtm 0.2.45, PY its bin/dvt-python and msg the pending record message in the worktree Git directory.

~~~text
2 failed in 2.50s
17 failed, 2 passed, 88 deselected in 58.97s
19 passed, 88 deselected in 82.82s (0:01:22)
2 passed in 16.07s
107 passed in 444.54s (0:07:24)
423 passed in 533.44s (0:08:53)
11 failed, 794 passed in 2917.60s (0:48:37)
11 passed in 417.66s (0:06:57)
plugin parity: 8 solo, 12 dual, 201 paths, 57 executable pairs, 0 skipped, sha256=c642ed84e13bf4f780085b63e9b8811ae88a6eca916ec7697512c89573e721cd
enforced local: 13 obligations, 0 missing
version in the tree: 0.2.52
component search exited 0
changed against bee7427f5b2700cb680f87cb5271f88748b99b5f (bee7427): 97 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)
check: 4 commit(s) checked after bee7427f, 0 refused
rule-backends selected current=phase-1 last=- worker=- phases=eligible,wait,wait verified=contract,duckdb waits=2:after-1,3:after-2,3:need-pyrel,3:need-souffle next=check-authority
~~~

The four-worker packaging selection exited 1 on eleven timeouts. All eleven succeeded on the same tree with two workers. The combined result covers 805 cases. Release status exited 1 for an unpublished build. The earlier failures and retry commands remain in the verification notes.

## Refactoring review

None needed. The reader separates snapshot checks from reporting and reuses native completion evidence. Keep scheduling outside this read-only entry. Rereading subsystem.release confirmed the same build and release sequence. Reject the suggested routing guidance and hand-off inventory matches for plugin union checks and release behavior. Neither decides paired plugin parity.

## Boundary -- what this result did NOT establish

No independent opinion covers the repairs. Preview trusts supplied host observations and grants no write or launch authority. No live concurrent workers, recovery, publication or full matrix were exercised. The phase attribution check starts at bee7427f and excludes earlier planning work.

From d40bc642a8ddab59376e476d09dab92a1e2e0eb0 to 87507e2da0a7fac1b4b07bdea015f67ab2b3f5ac the original bf8d1c5400d413dd71b47743e7c4755fa282d0f97e1c84f4c0cfe4206a066abb and applicable a1ef41cf03d2a5e2efe722cf9601878861301ebcaf43a8e4e8643398535cc70e approvals had identical ranges. Additions divided by upper bound follow.

| Category | Range | Added | Ratio |
|---|---|---:|---:|
| Source | 610–1150 | 4051 | 3.523 |
| Tests | 420–900 | 943 | 1.048 |
| Fixtures | 130–450 | 23 | 0.051 |
| Generated | 1150–2600 | 2178 | 0.838 |

No unknown paths. Reach evidence alone contributed 1326 source lines. Count receipts and the index explicitly next time. Keep phase 2 to dispatch and refuse changed or interrupted work until phases 3 and 4.

## Refuted premises

The digest-bound r4-verification.md above documents why a forward ref move invalidates a capacity sample, why literal phase-1 cannot identify every first phase and why malformed live paths cannot prove capacity. The estimate-actual.json evidence refutes the assumed source ceiling.

## Open questions

- cost-source · next planning decision or close · Why did source add 4051 lines against 1150, and how can we narrow the next addition?
- Phase 2 planning · How should dispatch handle apparent phase headings inside fenced plan examples?
- Close · Which event released milestone 31 and what held phase 3?
- Close · Which revisions, workers and effects were reconciled after interruption?
- Close · Which provider and client combinations have live evidence and which have offline evidence only?
