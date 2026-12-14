---
milestone: dependency-exposure
station: phase-2
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-13
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: numbered close merged into main
  reason: project close CI matrix
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation -q"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base f1b498de7c8d80d83f45ecbb13eaf9a70c10c516"
    exit: 0
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_sync.py -q"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'wave or plan_order or same_file' -q"
    exit: 0
  - command: "python3 INSTALL/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-exposure/notes/phase-2/reach-start.json --output .planning/milestones/dependency-exposure/notes/phase-2/reach.json"
    exit: 0
  - command: "python3 plugins/dvtm/skills/components/scripts/components_index.py changed --base 4fd34f6df0a09e9e152bbf049ab2b550dead7cc2 --strict"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/coders_tool.py check --base 4fd34f6df0a09e9e152bbf049ab2b550dead7cc2 --pending PRIVATE_MESSAGE"
    exit: 0
  - command: "python3 INSTALL/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "python3 INSTALL/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/dependency-exposure/notes/phase-2/reach-start.json"
    exit: 0
  - command: "python3 INSTALL/skills/process-phase/scripts/review_tool.py run .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1 --reviewer claude --wait"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py arm --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2 --harness codex --session REDACTED"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py arm --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2 --harness codex --session REDACTED"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 67254ac937d6f4a5418d165d56159e82772b12fca1e71028949c834d6b86f3b3
  - path: .devtools/components/modules/_root.md
    sha256: 5f84c14640ee5ace17f9edadd62b8e697ff4c41fe11f0c2a43641e5e6edba397
  - path: .devtools/components/modules/skills.md
    sha256: d7bac7ffccb2e7392db59166693499b8ed8360a4abfa0d4635e94576e6076d4a
  - path: README.md
    sha256: 4219bdc0affa6d1d6cdd421c6d0af970666dd1058e18472c757613374a82c321
  - path: devtools/PLUGIN_VERSION
    sha256: 83d303e6b26d4650921ff1388729c76bb1397419877ffcf30cb403e2a5501421
  - path: devtools/build_plugins.py
    sha256: d5583e8ebea4873c60775147733b596f8e9acf9e8db259b86ddfd235477ee1a9
  - path: devtools/ci_local.sh
    sha256: f9a208e5c6e2553f8902ccfc0623fd70040644fbc100fcdb8b0c1e626253ae71
  - path: devtools/plugin_inventory.json
    sha256: 1e117deac0808cc1714d371ad3794a11bfd7a52a23f5f3c84dec0604ed7ec893
  - path: devtools/plugin_parity.py
    sha256: ea49d8c3282725de2bbf61dbd4150637e0422bb99f951545efce220e48ef8c06
  - path: devtools/release_plugins.py
    sha256: 29113421dd62f9a6e3652ce8f4b173bde5a66cd6556046ff6c2d0a8adfe97dba
  - path: docs/adopt.html
    sha256: 07dee326df95681959c7ad6d1b0d42d0c1a0cd5d589cd8f1b3095c6c65e3efa5
  - path: docs/dependency-exposure.html
    sha256: 9d999621ceef121db69515e79777cdd785d87ce838b45a17caf0daadf435db7f
  - path: docs/index.html
    sha256: 6eba7b9b5c0146a0ce89a828d38171eed4aa7a12b49c578ad1ebdf5e4adba0a5
  - path: docs/milestone.html
    sha256: 8e478c54ab5b714a9cfe750f080a171195993af0279b5b5c4c374b3a3404a5a3
  - path: docs/phase.html
    sha256: ba2c32325b0c187624b7a38c4c820bd836bfc2c0ed4be70a7b28db2b55e382b4
  - path: examples/dependency-exposure/README.md
    sha256: 9a0d117643ff666089e33170fe440928b5ef250926896722110b40522bb3583f
  - path: examples/phase-project.devtools.toml
    sha256: 173ff88f566791d061ba096d14d660098b67de2207922d7526385b3c2a7b46f1
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 4e8a37bbc2fd85777e8646e8b0ab8aa37268e5650f72f599c1d468ef9187a3d3
  - path: plugins/dvtm/skills/commit-checks/references/phase_tool.sha256
    sha256: b904ca45b140b18127be62fd57d6810282e22e3f5858c30d5020d2c89bc33dee
  - path: plugins/dvtm/skills/dependency-exposure/SKILL.md
    sha256: f91e7aefe7326e84489e5646ecca419be6f2970312460430e3a627115f900d05
  - path: plugins/dvtm/skills/dependency-exposure/agents/openai.yaml
    sha256: a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94
  - path: plugins/dvtm/skills/process-phase/references/implement.md
    sha256: 9e4127ed6bab393ed2279f573d06a6a6e174f06f868a9081fae75df916489312
  - path: plugins/dvtm/skills/process-phase/scripts/milestone_state.py
    sha256: 5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392
  - path: plugins/dvtm/skills/process-phase/scripts/phase_tool.py
    sha256: d4ecd2e7fb2cb0106e11a687e9f7abfc231d1e9304865270e5ecf57a64774d5e
  - path: plugins/dvtm/skills/process-roadmap-phase/SKILL.md
    sha256: 0d446cb3c4e5a8b843e94c75a35b6771c13c7fae5919ce5352d2164a6170d340
  - path: plugins/dvtm/skills/process-roadmap-phase/references/implement.md
    sha256: 9e4127ed6bab393ed2279f573d06a6a6e174f06f868a9081fae75df916489312
  - path: plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py
    sha256: 5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392
  - path: plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py
    sha256: d4ecd2e7fb2cb0106e11a687e9f7abfc231d1e9304865270e5ecf57a64774d5e
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: 668475d9b7a14394c63b087b0095f1b432d536008f47d68e6933704455549c14
  - path: plugins/dvtp/skills/commit-checks/references/phase_tool.sha256
    sha256: b904ca45b140b18127be62fd57d6810282e22e3f5858c30d5020d2c89bc33dee
  - path: plugins/dvtp/skills/dependency-exposure/SKILL.md
    sha256: 50ba7de7189aaedf2fdb35002f3b4181f9446dbdaa73e4186c2d72c540f3e37e
  - path: plugins/dvtp/skills/dependency-exposure/agents/openai.yaml
    sha256: a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94
  - path: plugins/dvtp/skills/process-phase/references/implement.md
    sha256: e356225901da3ab24e0033e9509d3eccfcbb241d54127ee992e0eb4ab07bfcc2
  - path: plugins/dvtp/skills/process-phase/scripts/milestone_state.py
    sha256: 5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392
  - path: plugins/dvtp/skills/process-phase/scripts/phase_tool.py
    sha256: d4ecd2e7fb2cb0106e11a687e9f7abfc231d1e9304865270e5ecf57a64774d5e
  - path: plugins/dvtp/skills/process-roadmap-phase/SKILL.md
    sha256: 84b4dabb7264907cdfca345b8813ff26117c153e66b6391e35c11e053757f821
  - path: plugins/dvtp/skills/process-roadmap-phase/references/implement.md
    sha256: e356225901da3ab24e0033e9509d3eccfcbb241d54127ee992e0eb4ab07bfcc2
  - path: plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py
    sha256: 5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392
  - path: plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py
    sha256: d4ecd2e7fb2cb0106e11a687e9f7abfc231d1e9304865270e5ecf57a64774d5e
  - path: skills/dependency-exposure/SKILL.md
    sha256: be648e0c654543e9b5e737482999610686caeed5db354884a43cd62ce6e40930
  - path: skills/dependency-exposure/agents/openai.yaml
    sha256: a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94
  - path: skills/phase/process-phase/SKILL.md
    sha256: 9b7163bc36aa4fdd8969c2dfc5f05f2822e8094d6921f8775c92cf56deb2ffd3
  - path: skills/phase/process-phase/references/implement.md
    sha256: 400bff5b5bd7dcd1fa79126c226343461b151336fa49550ada45d2848c4080e8
  - path: skills/phase/process-phase/scripts/milestone_state.py
    sha256: 5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: d4ecd2e7fb2cb0106e11a687e9f7abfc231d1e9304865270e5ecf57a64774d5e
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 9ad9d0b11b274920cec1bf5e073a55ba8b2488339987fa61235d0b6967e099af
  - path: tests/test_dependency_exposure.py
    sha256: 2d9abf60670f1d96fad1b0d4e7e18ddc3e2e3fe4b3035fe3ab8b327f55fe59ca
  - path: tests/test_plugin_parity.py
    sha256: 81755ec5faf5e609d283e6c5ac5b9fa1363f41818900d0a610e7c12f59eb6bdd
  - path: tests/test_plugins.py
    sha256: 727523560cb0a0bc447d88bf0ed0eb835a7420e5affebec393fa830f9513270a
  - path: tests/test_release_plugins.py
    sha256: f9a2192851e99e27995afcd8bdb36645d4f613a24b1e36e64be15712b3cac554
  - path: .planning/milestones/dependency-exposure/notes/phase-2-spec.md
    sha256: c98df13e09aaa2fd9223b4fb6e70fa3aa81302c0f52dd542a57314e9c8b19ff0
  - path: .planning/milestones/dependency-exposure/notes/phase-2-ruling.md
    sha256: 206b743d77cc5588da33873fe11dbcdc7d8749108373a345ff481c2bd147fb12
  - path: .planning/milestones/dependency-exposure/notes/phase-2/layout-1280.png
    sha256: 6d72c1d7540961389d9d3ed0fc0b827a90f5292e53ec199dc97218ad0e0aa38c
  - path: .planning/milestones/dependency-exposure/notes/phase-2/layout-375.png
    sha256: 5cecf6029ef3bfe52879b184c392d1cd36e6201151e940e852f9aa08df79f631
  - path: .planning/milestones/dependency-exposure/notes/phase-2/layout.json
    sha256: 2285e107158a189ecff0e01ca542e0592a114b7f87352ec71000efdf080fa380
  - path: .planning/milestones/dependency-exposure/notes/phase-2/layout.md
    sha256: c508db47ba9940ad6c34fa89283cb5b27bfe4aae0f86aae99048579e8bc37c1b
  - path: .planning/milestones/dependency-exposure/notes/phase-2/measurements.json
    sha256: cd84ae6626f784414f29471e7f92837ee3e8c7ce022572dde1076e7392d1c12a
  - path: .planning/milestones/dependency-exposure/notes/phase-2/reach-initial.json
    sha256: 8dca1e27a26f009b716d0f23b7a09fa055450fd185cf00f023e273805c32a204
  - path: .planning/milestones/dependency-exposure/notes/phase-2/reach-start.json
    sha256: 0bde88837c7c9ecc3cbc2ddb3ce579cd4290ba583022da9329e00b1528d09e09
  - path: .planning/milestones/dependency-exposure/notes/phase-2/reach.json
    sha256: 562d770015a3a0305c2313ce27c3d1fec62636efa95770163d274418a56d7689
  - path: .planning/milestones/dependency-exposure/notes/phase-2/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 091f11493eb2773c5ba3b18f3c4476ec8856841e365e1ac0af69be016b48a039
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/brief.json
    sha256: ea67f7fd5e9f010cc91a369353bb033d1d3c1c905c93506e99bebfe640262ce9
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/review.md
    sha256: 4d063d2a365701f4c8d378bee47bb87a11ec83522a73a042d485ff5e9d79ee56
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/run.json
    sha256: 77513753ecd5826f175081d635876f38be08ae432b76871e424830500cefb579
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 32f37949fad7f836c87801e49ede82c543838b039e4709560babfb9045cfb842
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/diff.patch
    sha256: 512e9327f9f3b9490370997cb954be001a0d79e6c4cfb8406195e56c3bef9609
---

# A pre-dispatch preview exposes one shared interface

## What shipped

The frozen bookshop roster has three plans and six possible directions. The preview reports 01-01 → 01-02 once, supported by a read and an existing import. The unrelated cover plan stays separate. There is no ordered pair for the solo writer. The two new frozen cases recover one exact declaration without a read or import, and one different path where a unit test imports the producer through a pattern.

- Regression commit 764dbe01 preceded implementation. The focused command and missing-evidence mutation both failed. All 30 original preview cases in isolation also failed. Implementation 5bb5a4e9 and review repairs bac0f40c retain the original cases.
- The phase.state command in phase_tool.py reads frozen Git blobs. The route in milestone_state.py checks delivery without calling the wave transition. The final source change there and in the command adds 419 lines and deletes 14. No default scan. The operator checks the actual admission and records a distinct attempt.
- The 64-line explicit skill, invocation policy and roadmap pointers ship through both generated plugins at 0.2.15. The build, inventory, required cells, probes, local and release pins and sync example move together. Declining the preview leaves the existing flow. A saved milestone receives guidance. No native roadmap is fabricated.
- The example README and workflow pages link to a real JSON projection. [Local visual checks](notes/phase-2/layout.md) cover the new content and both disclosures. The two main regression files add 525 lines including review controls above the estimate. The phase.state, plugins.build, plugins.parity and plugins.release entries and affected callers were checked against the refreshed index. Project rules are unconfigured and the optional phase branch checker was absent.

## Verification

G1–G8 results below concern the repaired version. Both driver turns had successful entry and completion checks without trace issues. The first packaging run was interrupted after 82 successes to repair the reviewed bytes. It exited 2 and earns no completion credit. A scratch wave run exited 1 at fixture setup inside a nested project and the sandbox restricted fetching. The formal recheck uses isolated temporary projects outside the checkout. Before repairs the additional CI and toolchain selection exited 0 on 28 checks. The selection covers parity callers and the shipped entry inventory.

The initial reach check exited 1 for five missing replay dispositions. See notes/phase-2/reach-initial.json. The dispositions in .devtools/reach-evidence.json bind three guidance branches, the release summary and the plan reader. The configured build root exited 0 at both ends. Direct behavior is covered by G1, G6, G7 and G8. G8 exited 0 on 66 cases after the isolation issue.

## Independent review

[Fable 5.2 high](notes/reviews/phase-2-r1/review.md) requested changes. The reviewer verified the 53 hashes, bookshop output, untouched corpus, milestone refusals, pin agreement, explicit invocation and several syntax cases. It did not execute G1–G8, the browser, success through the installed CLI or dirty checkout tests. It read the index and cells selectively. I reproduced false positives for boilerplate, a missed directory, refusal of a numeric phase, noisy coverage, flat layout refusal, different Git paths and a second-line coding cookie. [All seven findings](notes/reviews/phase-2-r1/FINDINGS.md) have repairs and direct regression controls. No second opinion is claimed on the fixes.

## Refuted premises

A whole-document word boundary is insufficient to establish that another plan names an addition. The title mutation in F1 linked every plan. A tree can identify a directory that a lexical scope comparison misses. The F2 mutation lost the only read witness despite complete coverage. Both errors were corrected here.

## Refactoring review

Refactors EXECUTED. Preview and admission share the existing plan and declaration readers. Their strict parsing option retains the old defaults. The delivery check shares the existing route. Separating explicit preview helpers from live wave transitions keeps the old setup and write behavior independently testable. The committed tree and import functions are ready for comparison in phase 3. No remaining structural obligation.

## Boundary

The report is advisory. Only task action, acceptance and verification values can supply symbol mentions. A matching identifier may still be incidental. Absolute Python from imports do not cover dynamic calls, other languages or reader contracts. A partial result loses coverage, and even a complete report cannot certify independence. No accuracy, efficiency or prospective savings are established. For this phase one reviewer is one reviewer. The review predates the corrections. No deployment or release tag.

## Open questions

Which warnings match new links in the first integration belongs to phase 3. Whether predictions add verified events beyond this union belongs to phase 4 and the close.

## Review coverage at the record

The review runner exited 0. I verified all original brief hashes against the retained patch and commit `5bb5a4e988e6769b10cf5d6199f497566fdc7d09`. The separate coverage report (`review_tool.py status .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1 --format json`) exited 1. The ledger has no validation problems. The following current files changed after review and carry no independent opinion on the new bytes.

- `.devtools/components/COMPONENTS.md`
- `.devtools/components/modules/skills.md`
- `.planning/milestones/dependency-exposure/notes/phase-2-spec.md`
- `devtools/ci_local.sh`
- `devtools/plugin_parity.py`
- `devtools/release_plugins.py`
- `docs/dependency-exposure.html`
- `examples/dependency-exposure/README.md`
- `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256`
- `plugins/dvtm/skills/dependency-exposure/SKILL.md`
- `plugins/dvtm/skills/process-phase/scripts/phase_tool.py`
- `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py`
- `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256`
- `plugins/dvtp/skills/dependency-exposure/SKILL.md`
- `plugins/dvtp/skills/process-phase/scripts/phase_tool.py`
- `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py`
- `skills/dependency-exposure/SKILL.md`
- `skills/phase/process-phase/scripts/phase_tool.py`
- `tests/fixtures/plugin-parity/cells.json`
- `tests/test_dependency_exposure.py`



## Measurement and command scope

The attached measurement summary retains observed counters and coverage issues for 2 completed driver turn(s). INSTALL denotes the released dvtm 0.2.14 plugin, python3 the selected supported interpreter and PRIVATE the private journal. Session and run IDs stay private. Detailed local outputs identified only by hash are outside Git and checkable only with the retained originals. The pending check precedes staging this record. The coordinator checks the resulting commit separately.

## Gate output (verbatim)

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 66%]
    .....................................                                    [100%]
    109 passed in 45.11s
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation -q
    WARN `--no-project` was provided, but no project was found
    .                                                                        [100%]
    1 passed in 0.06s
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base f1b498de7c8d80d83f45ecbb13eaf9a70c10c516
    WARN `--no-project` was provided, but no project was found
    exited 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 178 paths, 42 executable pairs, 0 skipped, sha256=e5536ef7a0d1d6303d4584fdd583afeb21614bb2ac172104c162201bb21d7180
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_sync.py -q
    WARN `--no-project` was provided, but no project was found
    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........................................................................ [ 44%]
    ........................................................................ [ 58%]
    ........................................................................ [ 73%]
    ........................................................................ [ 88%]
    .........................................................                [100%]
    489 passed in 698.19s (0:11:38)
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k 'wave or plan_order or same_file' -q
    WARN `--no-project` was provided, but no project was found
    ..................................................................       [100%]
    66 passed, 559 deselected in 544.59s (0:09:04)
    exited 0

    python3 INSTALL/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-exposure/notes/phase-2/reach-start.json --output .planning/milestones/dependency-exposure/notes/phase-2/reach.json
    {"cumulative": {"diagnostic": null, "errors": [], "missing": [], "obligations": [{"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [251, 261], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "plugin_parity:guidance", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "guidance", "new_blob": "0c175fde0affad954bf84d6f1384ff25cb340b1f", "old_blob": "dac74e3ca4420f356dccc58bfc119b843d92cb65", "path": "devtools/plugin_parity.py", "removed": 0, "side": "base", "span": [251, 261]}, "target": "plugin_parity:guidance"}, {"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [254, 254], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "plugin_parity:guidance", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "guidance", "new_blob": "0c175fde0affad954bf84d6f1384ff25cb340b1f", "old_blob": "dac74e3ca4420f356dccc58bfc119b843d92cb65", "path": "devtools/plugin_parity.py", "removed": 0, "side": "base", "span": [254, 254]}, "target": "plugin_parity:guidance"}, {"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [260, 261], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "plugin_parity:guidance", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "guidance", "new_blob": "0c175fde0affad954bf84d6f1384ff25cb340b1f", "old_blob": "dac74e3ca4420f356dccc58bfc119b843d92cb65", "path": "devtools/plugin_parity.py", "removed": 0, "side": "base", "span": [260, 261]}, "target": "plugin_parity:guidance"}, {"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/release_plugins.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/release_plugins.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [222, 222], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "release_plugins:check_behavior", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "check_behavior", "new_blob": "2b682fe80afaba498b4c265cf9656779565908a2", "old_blob": "6b92f484ab854fa06a2bdb8e0ebf2b0d9a06d6c2", "path": "devtools/release_plugins.py", "removed": 0, "side": "base", "span": [222, 222]}, "target": "release_plugins:check_behavior"}, {"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "skills/phase/process-phase/scripts/phase_tool.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "skills/phase/process-phase/scripts/phase_tool.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [1612, 1620], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "phase.process-phase.scripts.phase_tool:parse_plan", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "parse_plan", "new_blob": "9507b7da175175e030c9fef305fb4b3e5dd10860", "old_blob": "b63a8a52792401346d89b5302ec7f7e2c9fde783", "path": "skills/phase/process-phase/scripts/phase_tool.py", "removed": 0, "side": "base", "span": [1612, 1620]}, "target": "phase.process-phase.scripts.phase_tool:parse_plan"}], "ok": true, "policy_proofs": [{"binding": {"candidate_digest": "sha256:4db3034643d095b6c6de05a45c7b82ed89d13cb334f0c453709ef9e7510bb761", "model_digest": "sha256:3c8e1abecbde07a1efa42e82a8e11d6e5c25f21ee2209b49fdba4f7c187ad26f", "references": []}, "kind": "derivation-witness", "nodes": [{"fact_type": "obligation", "id": 0, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 1, "kind": "rule", "premises": [0], "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "obligation", "id": 2, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 3, "kind": "rule", "premises": [2], "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "obligation", "id": 4, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 5, "kind": "rule", "premises": [4], "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "obligation", "id": 6, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 7, "kind": "rule", "premises": [6], "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "obligation", "id": 8, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 9, "kind": "rule", "premises": [8], "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 10, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 11, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 12, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 13, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 14, "kind": "rule", "premises": [1, 10, 11, 12, 13], "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 15, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 16, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 17, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 18, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 19, "kind": "rule", "premises": [9, 15, 16, 17, 18], "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 20, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 21, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 22, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 23, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 24, "kind": "rule", "premises": [7, 20, 21, 22, 23], "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 25, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 26, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 27, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 28, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 29, "kind": "rule", "premises": [3, 25, 26, 27, 28], "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 30, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 31, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 32, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 33, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 34, "kind": "rule", "premises": [5, 30, 31, 32, 33], "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}], "results": [{"reason": null, "request_index": 0, "root": 14, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}}, {"reason": null, "request_index": 1, "root": 19, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}}, {"reason": null, "request_index": 2, "root": 24, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}}, {"reason": null, "request_index": 3, "root": 29, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}}, {"reason": null, "request_index": 4, "root": 34, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}}], "version": 1}], "version": 1}, "evidence_ok": true, "head": "743ca8865c4aed4cbb5df9a51d3d520fe6879c51", "head_ref": "refs/devtools/reach-report/04a67772aec6c29c359257baaec19cc2622de7e0548f0e472aec9bca876879d3", "head_tree": "adc661cc902d25a5e36db431224508e5373f8d72", "local": {"diagnostic": null, "errors": [], "missing": [], "obligations": [{"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["4fd34f6df0a09e9e152bbf049ab2b550dead7cc2", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [251, 261], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "plugin_parity:guidance", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "guidance", "new_blob": "0c175fde0affad954bf84d6f1384ff25cb340b1f", "old_blob": "dac74e3ca4420f356dccc58bfc119b843d92cb65", "path": "devtools/plugin_parity.py", "removed": 0, "side": "base", "span": [251, 261]}, "target": "plugin_parity:guidance"}, {"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["4fd34f6df0a09e9e152bbf049ab2b550dead7cc2", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [254, 254], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "plugin_parity:guidance", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "guidance", "new_blob": "0c175fde0affad954bf84d6f1384ff25cb340b1f", "old_blob": "dac74e3ca4420f356dccc58bfc119b843d92cb65", "path": "devtools/plugin_parity.py", "removed": 0, "side": "base", "span": [254, 254]}, "target": "plugin_parity:guidance"}, {"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["4fd34f6df0a09e9e152bbf049ab2b550dead7cc2", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/plugin_parity.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [260, 261], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "plugin_parity:guidance", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "guidance", "new_blob": "0c175fde0affad954bf84d6f1384ff25cb340b1f", "old_blob": "dac74e3ca4420f356dccc58bfc119b843d92cb65", "path": "devtools/plugin_parity.py", "removed": 0, "side": "base", "span": [260, 261]}, "target": "plugin_parity:guidance"}, {"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/release_plugins.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["4fd34f6df0a09e9e152bbf049ab2b550dead7cc2", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "devtools/release_plugins.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [222, 222], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "release_plugins:check_behavior", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "check_behavior", "new_blob": "2b682fe80afaba498b4c265cf9656779565908a2", "old_blob": "6b92f484ab854fa06a2bdb8e0ebf2b0d9a06d6c2", "path": "devtools/release_plugins.py", "removed": 0, "side": "base", "span": [222, 222]}, "target": "release_plugins:check_behavior"}, {"base": {"entered": true, "hits": {"devtools/build_plugins.py": [], "skills/phase/process-phase/scripts/phase_tool.py": []}, "observation": {"stdout": "", "value": 0}}, "base_span_observed": false, "comparison": ["4fd34f6df0a09e9e152bbf049ab2b550dead7cc2", "743ca8865c4aed4cbb5df9a51d3d520fe6879c51"], "head": {"entered": true, "hits": {"devtools/build_plugins.py": [], "skills/phase/process-phase/scripts/phase_tool.py": []}, "observation": {"stdout": "", "value": 0}}, "id": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8", "logical_root": "build", "relationship": "subject", "scope": "e1662fc41011f74d14ed6dab010ccea3a8f0b8fbb8e5f67351c13d0a6c2d3cfc", "source_span": [1612, 1620], "static": {"code": "unproved", "gaps": [{"gap_count": 1635, "reason": "only general gaps", "root": "script:devtools/build_plugins.py", "target": "phase.process-phase.scripts.phase_tool:parse_plan", "target_gaps": []}], "proofs": [{"certificates": [], "population": "09000c8e1e6153383382e0a9a556dfd2b8c97e8278c95306cfcc419e7f1cfd5e", "targets": []}], "rows": []}, "subject": {"added": 0, "anchors": [], "kind": "removed_arm", "name": "parse_plan", "new_blob": "9507b7da175175e030c9fef305fb4b3e5dd10860", "old_blob": "b63a8a52792401346d89b5302ec7f7e2c9fde783", "path": "skills/phase/process-phase/scripts/phase_tool.py", "removed": 0, "side": "base", "span": [1612, 1620]}, "target": "phase.process-phase.scripts.phase_tool:parse_plan"}], "ok": true, "policy_proofs": [{"binding": {"candidate_digest": "sha256:4db3034643d095b6c6de05a45c7b82ed89d13cb334f0c453709ef9e7510bb761", "model_digest": "sha256:3c8e1abecbde07a1efa42e82a8e11d6e5c25f21ee2209b49fdba4f7c187ad26f", "references": []}, "kind": "derivation-witness", "nodes": [{"fact_type": "obligation", "id": 0, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 1, "kind": "rule", "premises": [0], "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "obligation", "id": 2, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 3, "kind": "rule", "premises": [2], "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "obligation", "id": 4, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 5, "kind": "rule", "premises": [4], "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "obligation", "id": 6, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 7, "kind": "rule", "premises": [6], "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "obligation", "id": 8, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 0, "fact_type": "required", "id": 9, "kind": "rule", "premises": [8], "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 10, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 11, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 12, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 13, "kind": "base", "origin": {"fact_index": 0, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 14, "kind": "rule", "premises": [1, 10, 11, 12, 13], "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 15, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 16, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 17, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 18, "kind": "base", "origin": {"fact_index": 4, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 19, "kind": "rule", "premises": [9, 15, 16, 17, 18], "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 20, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 21, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 22, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 23, "kind": "base", "origin": {"fact_index": 3, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 24, "kind": "rule", "premises": [7, 20, 21, 22, 23], "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 25, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 26, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 27, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 28, "kind": "base", "origin": {"fact_index": 1, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 29, "kind": "rule", "premises": [3, 25, 26, 27, 28], "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "disposition", "id": 30, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "fallback", "id": 31, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "observed", "id": 32, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"fact_type": "covered", "id": 33, "kind": "base", "origin": {"fact_index": 2, "kind": "candidate", "reference_id": null}, "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}, {"bindings": {"id": {"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, "root": {"primitive": "String", "value": "build"}}, "clause_index": 1, "fact_type": "satisfied", "id": 34, "kind": "rule", "premises": [5, 30, 31, 32, 33], "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}], "results": [{"reason": null, "request_index": 0, "root": 14, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "17a6c6d8a8978cfa99c8e69b0e3098e7ebd3633e7552f2f8234a2717d77f03f4"}, {"primitive": "String", "value": "build"}]}}, {"reason": null, "request_index": 1, "root": 19, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "689edd124d5125660b1e7c8b4d9897205a59769db0b585a50e2ec3e022922bc8"}, {"primitive": "String", "value": "build"}]}}, {"reason": null, "request_index": 2, "root": 24, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "7e3caae3b2c0b0ee44c7eb0adc32068f11b1a4f9840e16931538dfd0c00e24b4"}, {"primitive": "String", "value": "build"}]}}, {"reason": null, "request_index": 3, "root": 29, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "9851b40aeac62cc60691baaa91506145df80feacd0ab0913c3b075cfbdc51f1e"}, {"primitive": "String", "value": "build"}]}}, {"reason": null, "request_index": 4, "root": 34, "status": "proved", "target": {"fact_type": "satisfied", "tuple": [{"primitive": "String", "value": "cc1f2e1401749ab45d5d33c2a84eee63ccb6eff28bd7ab2758935d26f66921d3"}, {"primitive": "String", "value": "build"}]}}], "version": 1}], "version": 1}, "local_base": "4fd34f6df0a09e9e152bbf049ab2b550dead7cc2", "merge_base": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "ok": true, "phase_start": "4fd34f6df0a09e9e152bbf049ab2b550dead7cc2", "policy_change": false, "status": "enforced", "target": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516"}
    exited 0

    python3 plugins/dvtm/skills/components/scripts/components_index.py changed --base 4fd34f6df0a09e9e152bbf049ab2b550dead7cc2 --strict
    search rules: no new findings
    capability: devtools/build_plugins.py:union_controls matches routing.setup / skills/workflow-routing/scripts/setup.py:check_prior_guidance (canonical, entry, original). Record reuse/adapt/reject.
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/milestone_state.py:route matches routing.setup / skills/workflow-routing/scripts/setup.py:verified_provider (check, installation, provider, workflow). Record reuse/adapt/reject.
    capability: skills/phase/process-phase/scripts/phase_tool.py:parse_plan matches phase.state / skills/phase/process-phase/scripts/phase_tool.py:check_plans (check, command, file, frontmatter, green, id, list, locked, name, plan, require, requirement, task, test, verify). Record reuse/adapt/reject.
    changed against 4fd34f6df0a09e9e152bbf049ab2b550dead7cc2 (4fd34f6): 80 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    python3 INSTALL/skills/coders/scripts/coders_tool.py check --base 4fd34f6df0a09e9e152bbf049ab2b550dead7cc2 --pending PRIVATE_MESSAGE
    check: 5 commit(s) checked after 4fd34f6df0a09e9e152bbf049ab2b550dead7cc2, 0 refused
    exited 0

    python3 INSTALL/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main
    {"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "detail": "reachability: enabled in f1b498de7c8d80d83f45ecbb13eaf9a70c10c516"}}
    exited 0

    python3 INSTALL/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/dependency-exposure/notes/phase-2/reach-start.json
    {"base": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "start": "4fd34f6df0a09e9e152bbf049ab2b550dead7cc2", "target": "origin/main", "target_sha": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "version": 1}
    exited 0

    python3 INSTALL/skills/process-phase/scripts/review_tool.py run .planning/milestones/dependency-exposure/notes/reviews/phase-2-r1 --reviewer claude --wait
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py arm --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2 --harness codex --session REDACTED
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2 --harness codex --session REDACTED --completed REDACTED
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py arm --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2 --harness codex --session REDACTED
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-2 --harness codex --session REDACTED --completed REDACTED
    exited 0
