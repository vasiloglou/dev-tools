---
milestone: codex-usage-compatibility
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'runtime_guide or probe_runtime_prefix' --tb=short"
    exit: 0
    output: "5 passed, 275 deselected in 0.77s"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 1
    output: "component index exited 1"
  - command: "\"$HOOK/bin/dvt-python\" -I \"$HOOK/skills/commit-checks/scripts/check.py\" --root \"$PWD\" --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k inspect_codex_protocol"
    exit: 0
    output: "85 passed, 195 deselected in 46.81s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py"
    exit: 0
    output: "280 passed in 244.25s (0:04:04)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py"
    exit: 0
    output: "266 passed in 274.81s (0:04:34)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)"
    exit: 0
    output: "No output"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 1 obligations, 0 missing / 24 commits checked"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_route_identity"
    exit: 0
    output: "9 passed in 8.17s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_usage_evidence"
    exit: 0
    output: "29 passed in 38.14s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_codex_compatibility_diagnostics"
    exit: 0
    output: "7 passed in 15.85s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py::test_codex_protocol_exports"
    exit: 0
    output: "2 passed in 3.21s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'controller or progress or opposite_provider'"
    exit: 0
    output: "21 passed, 348 deselected in 84.80s (0:01:24)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py::test_parity_behavior_before_tag"
    exit: 0
    output: "12 passed in 147.99s (0:02:27)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_protocol --consumer probe_codex --format json --body-parameter directory"
    exit: 0
    output: "ok=True"
  - command: "cd ../recovery && \"$DVT_PYTHON\" challenge_close.py ../final"
    exit: 0
    output: "codex_usage_evidence verified"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (b5a9093): 112 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/codex-usage-compatibility/notes/reach-start.json"
    exit: 0
    output: "evidence_ok=True"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.112 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k 'issue_246 and (observer or journal_is_read_only or plugin_cache_read)'"
    exit: 0
    output: "11 passed, 83 deselected in 10.12s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py -k 'inspect_codex_protocol_close or probe_runtime_prefix or runtime_guide' --tb=short"
    exit: 0
    output: "38 passed, 242 deselected in 12.31s"
  - command: "PYTHONPATH=\"$PWD/tests\" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../r4extra/test_dispatch.py --tb=short"
    exit: 0
    output: "3 passed in 1.09s"
  - command: "PYTHONPATH=\"$PWD/tests\" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../r4extra/test_categories.py --tb=short"
    exit: 0
    output: "2 passed in 0.48s"
  - command: "python3 -E -s -B plugins/dvtp/skills/coders/scripts/usage_controller.py inspect --repo \"$PWD\" --client codex --executable \"$codex_01774\""
    exit: 0
    output: "Codex CLI 0.177.4 protocol checked. Account, effective features, native header and usage unverified. Qualification pending."
  - command: "python3 -E -s -B plugins/dvtp/skills/coders/scripts/usage_controller.py inspect --repo \"$PWD\" --client codex --executable \"$codex_01790\""
    exit: 0
    output: "Codex CLI 0.179.0 protocol checked. Account, effective features, native header and usage unverified. Qualification pending."
  - command: "python3 -E -s -B plugins/dvtm/skills/coders/scripts/usage_controller.py inspect --repo \"$PWD\" --client codex --executable \"$codex_01774\""
    exit: 0
    output: "Codex CLI 0.177.4 protocol checked. Account, effective features, native header and usage unverified. Qualification pending."
  - command: "python3 -E -s -B plugins/dvtm/skills/coders/scripts/usage_controller.py inspect --repo \"$PWD\" --client codex --executable \"$codex_01790\""
    exit: 0
    output: "Codex CLI 0.179.0 protocol checked. Account, effective features, native header and usage unverified. Qualification pending."
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status .planning/milestones/codex-usage-compatibility/notes/reviews"
    exit: 1
    output: "  problem: F2: still open"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status .planning/milestones/codex-usage-compatibility/notes/reviews"
    exit: 1
    output: ".planning/milestones/codex-usage-compatibility/notes/reviews/close-r2: close review by claude (claude-fable-5-2), done, 3 finding(s) in the ledger"
  - command: "ruling: owner approved .planning/milestones/codex-usage-compatibility/notes/codex-usage-compatibility-plan.md sha256 4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7"
    exit: "n/a -- ruling"
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=b140b1c771fa78b03ce8e43603a19274ddd436418f791c984f8c8e9367065496"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: b3450913d95a0ec57db03fd61f92f22b4b51a82349e1a31bd6b2d47b5cd08f28
  - path: .devtools/components/scope-rulings/ci-local.json
    sha256: 792c85133021a1171bdd903f7e8787f80881a5037b349356c845c3975f0d9e74
  - path: .devtools/components/scope.json
    sha256: 1cf3b4e2d42d1ab9a1ef8f4ec464c91fdc575feef5694e0181d406ddf34c8a31
  - path: .devtools/components/verification.json
    sha256: 898e7c6b16de8bfd790a1237d8ee4c379f56fd22516c9ee6035d222de1a0a101
  - path: .devtools/reach-evidence.json
    sha256: 97e0deab8a914d781e46879991acc65ae40bf3d654dbc834451c3b5933bd315e
  - path: .planning/milestones/codex-usage-compatibility/001-plan.md
    sha256: 8033c7c5fbd4f6f4d4c90ffa6cb422b336f34de0d9af444411774ce88ff320dc
  - path: .planning/milestones/codex-usage-compatibility/002-phase-1.md
    sha256: 696346f095ba4573896f015b4694c58cd9c5a0e251b87f5d8eeaed66f35b92e8
  - path: .planning/milestones/codex-usage-compatibility/003-repairs.md
    sha256: 371a4d9532ffb76f0725446b0ddeccca0801e3ff529f80e833b784dabc860f5a
  - path: .planning/milestones/codex-usage-compatibility/004-close-repairs.md
    sha256: 9a7cb0da558e3cef4251a4318a55fbed96903ce467c6efdd05827f2976976f3e
  - path: .planning/milestones/codex-usage-compatibility/README.md
    sha256: 3502ce80392c5d7957368b66209653b23191b9557ebacb571a6abfc0c680b4d2
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/after-r2/README.md
    sha256: 7a850dcecb1fc1d5e3881f9db24091c6a4053c8342fa2ff95c8874446bfef429
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/after-r2/challenges.json
    sha256: 7dd9a8fe23b2518a166561bdf6b33885436d61486d8ebbb8318d256c16a1c117
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/controls.json
    sha256: e56b01b3a9e88e03cc2807ceacc18ff1d8f0092a32aa52b0bf08b0f0bda6cca3
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/final/observations.json
    sha256: 36562b7ef48f5a471814532de840a873d665ebf3a1e67f8f0b9337d016c31735
  - path: .planning/milestones/codex-usage-compatibility/evidence/close/final/verification.json
    sha256: 6db327fa4636d3ab3446fc360d9596f2993840a2cc0cd81a7a5bac1849daa0f6
  - path: .planning/milestones/codex-usage-compatibility/evidence/phase-1/cost.json
    sha256: 40e562a57846bfe324837be4df0e2a312e92ef51979f569e480efa215945364a
  - path: .planning/milestones/codex-usage-compatibility/notes/close-question-sweep.md
    sha256: 7e61bd0862c705dd2a781e3a07cb3827df9190e9b82164e3409ed4fd097da96c
  - path: .planning/milestones/codex-usage-compatibility/notes/close-ruling.md
    sha256: 2e003d205cfd4c3ce7c8aa041de73b34d62c1b96ec20a3ebd4bdacf0f2bd1853
  - path: .planning/milestones/codex-usage-compatibility/notes/codex-usage-compatibility-plan.md
    sha256: 4636ecc0581e15ce9346e29a3140b4dea94631845a5de93b4295a21a0c6766e7
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-capture.md
    sha256: 10bd2b93f8590e295ab9271869f2c58c84d53709d98f530988c1d996c67ab223
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-checkpoint.md
    sha256: 094781b61283ebe1cc3e22695e02c559c943f609d72d993f4c0930771520e4f9
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-gate.md
    sha256: 9e21e4938a8dd3344596a5f5931287719ebe2a671e906cf6940ff66a60331735
  - path: .planning/milestones/codex-usage-compatibility/notes/phase-1-spec.md
    sha256: d25b9747179169edd75112ef390325d97832d94291b678645b21e7f184a57308
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/BRIEF.md
    sha256: 4c6de1dde49f597d24dec3b927e4106688412c4f1e5774253dd5a30378e7ab99
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/FINDINGS.md
    sha256: acb4e7e74f5904509bcb72327220cc292d5122beefa0964496ba5ca711d7d535
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/brief.json
    sha256: acbc4dddd04f24da31f010f6ba7284ddb3ae9118fbd618833c403a0ee6c6c89f
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/review.md
    sha256: 70596e009bb1b2613a467800b38bccc04075508ba25878d5b01c4d78a5a474e1
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r1/run.json
    sha256: 5ec66081f8f93cf46ee045f03f426239e254a56298f6bfe2201a5271b77a0f21
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/BRIEF.md
    sha256: 8dd470ce70d51be47f7597d5adc8ea31255706bcf6e1ec0ae982400f1933b293
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/FINDINGS.md
    sha256: 22d60bfda0e5579e0bbca690d256ffb3636cece3a9b24441aa004a6f8efe513d
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/brief.json
    sha256: b71980c5c6f22d89452f225b68ce76e47216de8a4a5a3a09baf46a5f94d9ee51
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/review.md
    sha256: f97813369c012465aabb713b99e4b24f92ee30f2f9cc403a32401be736dd2b49
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2/run.json
    sha256: ffd00899fa4490435fcd7e1a3f7e5fcf67fab82736403ca2835a677b8c855b6b
  - path: .planning/milestones/codex-usage-compatibility/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 1b698e7847e5ac00bfa7b7c3d1c37e463ddf3050e56dfaa8405b1978fed0407f
  - path: devtools/PLUGIN_VERSION
    sha256: 47ca808260033c904afecf92f4f5e48668c9624c2b2e8d3e9b98aead0c3e7d8a
  - path: devtools/ci_local.sh
    sha256: 1976ea474352639f4ce770cf45255cac66305b7eb746daad205a7a8ed0dc02f5
  - path: devtools/plugin_parity.py
    sha256: b14160a31c835c5a2a7d648aab27d2d44e51b844594e14ff828e9202257f813d
  - path: devtools/release_plugins.py
    sha256: 1707f35cc04c7f62eb85322b4adbf2fa36e1085fa8c4de175682957a7fd194fe
  - path: docs/coders.html
    sha256: 618e880f1ea3b6f6a559cf81d8dcece7c7d257cdcf6d013b936be6887227bb06
  - path: docs/milestone.html
    sha256: 9379d4cb7b33a608499b946b424bab083fe75a551c87dee3b55856db5dab7288
  - path: docs/phase.html
    sha256: 6375ae3915fbe5eb687acfcfb7e9803f223e7d7767bb27b8ae2f263ed1c44f6b
  - path: docs/token-accounting.html
    sha256: d95070e2466e91240dcacd9d27bcca16a845c00bbab4ada4d4fab56a0d890719
  - path: plugins/dvtm/skills/coders/SKILL.md
    sha256: 1fe31bc40fdaa0936aceafcadf43be6d7dfe61c1b07042da71da1774fd391c8e
  - path: plugins/dvtm/skills/coders/scripts/usage_controller.py
    sha256: ee75deb7ef07615f5221317ac68f10e1c7a31e415986b53c13359ba96e527015
  - path: plugins/dvtp/skills/coders/SKILL.md
    sha256: bebec36bdfae1d1e77fc46cf5830fffc378ba0e070d5a12b4cf17ef05c82e518
  - path: plugins/dvtp/skills/coders/scripts/usage_controller.py
    sha256: ee75deb7ef07615f5221317ac68f10e1c7a31e415986b53c13359ba96e527015
  - path: skills/coders/SKILL.md
    sha256: e0cb7359ba274570557fb6e23a752213d12dabeba51e482c8b47548bcf8203e0
  - path: skills/coders/scripts/usage_controller.py
    sha256: ee75deb7ef07615f5221317ac68f10e1c7a31e415986b53c13359ba96e527015
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: e3c4ca9c3b4d6bbc2c7c0e6bdc65c6fb820d0e48fb86934d4737047ce5111d6c
  - path: tests/test_usage_controller.py
    sha256: 32fe3554332ae1b0a2731a1c3f852e07a638eafb231d5e9fa594df4c8b04854d
---

# Claim

Phase 1 of 1 is complete. The ten declared commands and the selected
parity command exited 0 on beast-3 at f88d8312. The owner authorized
local close of #256 after the documentation repair.

## Outcome

The [approved plan](notes/codex-usage-compatibility-plan.md) and
[spec](notes/phase-1-spec.md) apply with the decisions in
[001](001-plan.md), the [phase gate](notes/phase-1-gate.md) and the
[development capture exception](notes/phase-1-capture.md).
[002](002-phase-1.md) records implementation, phase review and cost.
[003](003-repairs.md) and [004](004-close-repairs.md) retain the earlier
close evidence and the reasons for repair. The final [verification](evidence/close/final/verification.json)
and [observations](evidence/close/final/observations.json) cover the
integrated b5a90938 base and the updated guides. The four earlier records
account for 119 evidence references checked at their respective commits.

| Obligation | Evidence at close |
|---|---|
| O1 | 85 protocol cases. Both installed providers inspected real 0.177.4 and 0.179.0 exports. All four reported qualification pending. Incompatible consumed shapes refused before dispatch. |
| O2 | Nine route cases checked version agreement, executable changes and stale qualification. |
| O3 | 29 usage cases exercised synthetic measured turns, identity, malformed events and write barriers. The repeated model challenges detected all three reversals and bypasses. |
| O4 | Seven diagnostic cases and the consumer checks distinguish protocol refusal from effective inventory drift. Reordering alone preserves qualification. |
| O5 | Both generated guides identify registered worktrees and Node links. The paired check exercised 208 paths and 61 executable pairs with no skips. The build, strict index, reach, range, release tests and #259 selection exited 0. |

## Independent review

Both Claude Code close rounds requested changes. The [first ledger](notes/reviews/close-r1/FINDINGS.md)
records six repairs, including integration of #259 and regeneration at
0.2.112. The [second ledger](notes/reviews/close-r2/FINDINGS.md) records
three. F1 and F3 were repaired at da68ac78. F2 was repaired at f88d8312,
including the two guide tests and the four site pages. The owner approved
the renewed scope locally and on beast-3. A staged check first exited 1
because the two component entries lacked a review note. The catalog now
records the unchanged parity and release behavior. The release subsystem
still calls the same build and parity code. The new pins change no
decision or call path. The handoff inventory match concerns a different
format, as in 003.

The first brief covered 21 files at 2419a866 with accompanying evidence
retained at 94acf018. The second covered 33 at bebde997. Their hashes,
the ledger references and repair ancestry were checked. The second
review attributed two of three findings at least partly to earlier
repairs. The convergence rule stopped further review. The released
status command exited 1 with 62 reviewed paths, 21 changed paths and no
ledger problems after F2. The nine close findings are fixed. The later
bytes have implementer checks and no further independent opinion.

## Open-questions sweep

The [sweep](notes/close-question-sweep.md) retains the mapping for all
seven question strings. The plan and 001 questions on real probes and
drift, repeated in 002, are answered by the installed runs and the O1–O4
controls above. The two cost questions are answered by the comparison in
002 and the final integrated counts in the sweep. Phase review F6 is
carried to the dev-tools owner before the next controller spec gate.
003 and 004 add no questions. The sweep retires the draft status and
retains the original approved plan without further amendment.

## Refuted premises

The [first controls](evidence/close/controls.json) showed that passing
the initial checks did not prove the sent payloads were admissible.
All eight replay outcomes now match. The [later examples](evidence/close/after-r2/README.md)
showed how another branch can match the same object. The reader now
requires unique, mandatory string tags before projecting a branch.
The optional-tag refusal intentionally bounds the supported subset.
A runtime outside one checkout can also point into another worktree.
The revised instructions explain that exclusion.

## Refactoring review

Refactors EXECUTED. 002 shares the binary stability decision, 003
centralizes object and envelope checks and reuses worktree discovery,
and 004 selects tagged alternatives through a disjoint map. The final
guide and digest changes need no code refactor. The only deferred design
work is phase F6 in the sweep.

## Owner ruling

The [owner ruling](notes/close-ruling.md) is separate from the exit
commands and the two independent opinions. The instruction below was
received in the #256 conversation on 2026-12-21. It covers the named
local close following the documentation fix.

## Gate output (verbatim)

P is the released dvtm 0.2.110 installation on beast-3. HOOK is the
released 0.2.104 installation used for the staged checks. The two
codex variables denote the trusted binaries identified by digest in
the final observations. The first status read the retained open F2 row.
The second read the updated ledger. Selected output follows.

    5 passed, 275 deselected in 0.77s
    component index exited 1
    component search exited 0
    85 passed, 195 deselected in 46.81s
    280 passed in 244.25s (0:04:04)
    266 passed in 274.81s (0:04:34)
    38 passed, 242 deselected in 12.31s
    12 passed in 147.99s (0:02:27)
    plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=b140b1c771fa78b03ce8e43603a19274ddd436418f791c984f8c8e9367065496
    0.2.112 is ready: after the merge, run `release_plugins.py tag` on main
    .planning/milestones/codex-usage-compatibility/notes/reviews/close-r2: close review by claude (claude-fable-5-2), done, 3 finding(s) in the ledger

Owner in the #256 conversation on 2026-12-21

    I approve the updated scope locally and on beast-3. Go ahead and commit the documentation fix and finish the milestone close for #256.
    exit n/a -- ruling

## Boundary

This ordinary evidence-lane close has no native progress attestation.
The owner excepted phase 1 driver capture. Product qualification still
requires a measured no-edit turn on the approved route. Only the previous
0.177.4 pilot supplies cited live turn evidence. No live 0.179.0 turn,
account, inventory or billing check ran here. No general Codex or Claude
Code version guarantee follows. The launcher and its runtime must be
trusted. The release status diagnostic exited 1 for a ready, untagged
candidate. No full suite, hosted run, push, GitHub change, tag or
publication was authorized by this close.

## Open questions

None.
