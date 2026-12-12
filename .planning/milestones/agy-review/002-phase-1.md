---
milestone: agy-review
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_coders.py -q"
    exit: 0
    output: "247 passed, 1 skipped in 523.24s (0:08:43)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (365052c): 81 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "$PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/components/scripts/components_index.py changed --base 69804696264e4e8f74585e9a3de4c989921569c5 --strict"
    exit: 0
    output: "changed against 69804696264e4e8f74585e9a3de4c989921569c5 (6980469): 29 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "git diff --cached --check -- . :(exclude)**/diff.patch"
    exit: 0
    output: ""
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/agy-review/notes/phase-1/reach-start.json --output <private-report> --summary"
    exit: 0
    output: "enforced local: 13 obligations, 0 missing"
  - command: "Replay plan-r1 with the exact phase-1-spec.md section 8 Stream command"
    exit: 0
    output: ""
  - command: "Replay plan-r2 with the exact phase-1-spec.md section 8 Stream command"
    exit: 0
    output: ""
  - command: "coders_tool.py check --base 69804696264e4e8f74585e9a3de4c989921569c5 --pending <private-message>"
    exit: 0
    output: "check: 1 commit(s) checked after 69804696264e4e8f74585e9a3de4c989921569c5, 0 refused"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.1.94 is ready: after the merge, run `release_plugins.py tag` on main"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "milestone close record merged into main"
  reason: "Project policy selects focused controls here and the full suite in close CI."
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 75109a712a1787b8bcb3d59dde66479aeb93481ecc1deace908680def75fb67f
  - path: .devtools/components/modules/skills.md
    sha256: a82e882bed55843f5d3968910240877612674f7df45602277260750ecd12cd71
  - path: .devtools/ontology/mappings.json
    sha256: 7aa5507696a467ce048c5d0960a3cbecbdcad138dd846190eed3a933679e068c
  - path: .devtools/ontology/reviews/review.rounds.json
    sha256: e6074aadec172b02a95cb57c9efb458b91e5480fed176f27f59f9944a935cb9b
  - path: .devtools/reach-evidence.json
    sha256: 740c6abdc4ebe7ae982735640e9ae048c1f38065a735808f9bc73df2a37efaf7
  - path: .devtools/review_tool.settings.json
    sha256: e966594dcac7c0c25489eb185ee16db4b001078eaa40e4e4abb4a0ab8602ce7a
  - path: .planning/milestones/agy-review/notes/agy-review-plan.md
    sha256: 600071c7a772c94970b92c5f4d1cff187d8ee2dd71ac3b876683898a1bf53d5c
  - path: .planning/milestones/agy-review/notes/phase-1/admission.json
    sha256: 433fabca2c17ce9d548de0aa0309fe31a0a1d2775b466e033c7d220364fe6265
  - path: .planning/milestones/agy-review/notes/phase-1/close-excerpts.md
    sha256: 0a0c93c689dce782a89c356bffb402506abf6209620ecc98e67c6c1365028af3
  - path: .planning/milestones/agy-review/notes/phase-1/gate.md
    sha256: 416ec71312c9499937b513b1cde4f71026782b0eb29730cb5e9a1a114a2e67fe
  - path: .planning/milestones/agy-review/notes/phase-1/reach-report.json
    sha256: 7b07166c59b73160b4c904f20409f0521b6814cb140569ee4dace4e618990d7c
  - path: .planning/milestones/agy-review/notes/phase-1/reach-start.json
    sha256: 4ab049f8ace3305951265b1ae92363051d9804001b5eea01bd00aaf0845e06c6
  - path: .planning/milestones/agy-review/notes/phase-1/readiness.json
    sha256: 99602a5823e97b7e968d151445ba3ec5fa5c33f28129868a8465076786d6ac63
  - path: .planning/milestones/agy-review/notes/phase-1/stream-amendment.md
    sha256: 2133abd8feb756b10768876584533eb9a6e338659525562e2d186b8b42dd801b
  - path: .planning/milestones/agy-review/notes/phase-1-spec.md
    sha256: f2e266bfa4eb32d07cc14ec8b124ffe4f820c4fce3fd124a06e97d271955e224
  - path: .planning/milestones/agy-review/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 7e4cbbb743f25c029e96ba3f03694efb3d29c178c07fb829525e0dbce843b589
  - path: .planning/milestones/agy-review/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 0c16846c280c3f81ce987967e0e8b2eb9329f1885a4f51d1012ad14c53f84059
  - path: .planning/milestones/agy-review/notes/reviews/phase-1-r1/brief.json
    sha256: 0208a41ae4b1f5776b23b39216a6f3e552284bd17f6cce4e2f289991f7241703
  - path: .planning/milestones/agy-review/notes/reviews/phase-1-r1/diff.patch
    sha256: ae3f52f385859dfe48e1352d6183ac0eea29a011496578029daf243e9697386e
  - path: .planning/milestones/agy-review/notes/reviews/phase-1-r1/review.md
    sha256: 0007c1b3d08690807d9a45203e890d19ca701dcf2f5c63900d88ed3df1ff0488
  - path: .planning/milestones/agy-review/notes/reviews/phase-1-r1/run.json
    sha256: d9335371bd6a640f67e68687fd6afc4a917b5bcccc93427e4d46c3217c69049a
  - path: devtools/PLUGIN_VERSION
    sha256: bda37a294cf6b5691fa6f5eab6bb196c90f153b0952ecad56ed7030fcf4da661
  - path: docs/phase.html
    sha256: d2d1de286e2610b4870915a2f822840d1a5258705f2666151a51275042df5a0a
  - path: plugins/dvtm/.claude-plugin/plugin.json
    sha256: 0ff0fabe6eb788b02224ad9303b0c2cc87bde74d11fad779612cf82e70b3458a
  - path: plugins/dvtm/skills/process-phase/references/review-tool.md
    sha256: 82104f5c8ac722e2323a453ff9f4139ffca82db3c9fd5023c6edafb5c462d198
  - path: plugins/dvtm/skills/process-phase/scripts/review_tool.py
    sha256: 8993c70bed7f8d22848d07d28326dde4f3433de801d85b54433905be49580a0a
  - path: plugins/dvtm/skills/review-panel/SKILL.md
    sha256: 83dd916f1a19864647ae89ab8e6a7dbd443660ac3c2a9e1947f2f32e44194c80
  - path: plugins/dvtp/.claude-plugin/plugin.json
    sha256: ff07b902ea8ae3c699b22f4e9d069cd326799e6371f8f2c8f81289c4e0810c4c
  - path: plugins/dvtp/skills/process-phase/references/review-tool.md
    sha256: 82104f5c8ac722e2323a453ff9f4139ffca82db3c9fd5023c6edafb5c462d198
  - path: plugins/dvtp/skills/process-phase/scripts/review_tool.py
    sha256: 8993c70bed7f8d22848d07d28326dde4f3433de801d85b54433905be49580a0a
  - path: plugins/dvtp/skills/review-panel/SKILL.md
    sha256: bc39ccb80097c6a4389cc91e274cb6c256bffc96754852b305bedafbf21e0d03
  - path: skills/milestone/process-phase/references/review-tool.md
    sha256: 3c50b806596e405ee97cd308b7697b29937a6d60878530982f1e7210cb0c09db
  - path: skills/milestone/process-phase/scripts/review_tool.py
    sha256: 8993c70bed7f8d22848d07d28326dde4f3433de801d85b54433905be49580a0a
  - path: skills/review-panel/SKILL.md
    sha256: 633dd17779eb92084b1ce379e5e6146100b7152827c68a4fb3c58688be8395c1
  - path: tests/test_review_tool.py
    sha256: 3aa9ea8e20d2f90fa633374e528b1b55f75fde68bb88047664b7f44d393f83eb
---

# Claim

The selected reviewer and attribution tests exited 0 with explicit agy selection and historical status support.

## Gate output (verbatim)

Selected summary lines follow. Private directory names use variables.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_coders.py -q
    247 passed, 1 skipped in 523.24s (0:08:43)
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
    changed against origin/main (365052c): 81 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    $PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/components/scripts/components_index.py changed --base 69804696264e4e8f74585e9a3de4c989921569c5 --strict
    changed against 69804696264e4e8f74585e9a3de4c989921569c5 (6980469): 29 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    skip: phase branch checker not installed
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    skip: phase branch checker not installed
    exited 0

    git diff --cached --check -- . :(exclude)**/diff.patch
    exited 0

    reach_gate.py phase --target origin/main --state .planning/milestones/agy-review/notes/phase-1/reach-start.json --output <private-report> --summary
    enforced local: 13 obligations, 0 missing
    exited 0

    Replay plan-r1 with the exact phase-1-spec.md section 8 Stream command
    exited 0

    Replay plan-r2 with the exact phase-1-spec.md section 8 Stream command
    exited 0

    coders_tool.py check --base 69804696264e4e8f74585e9a3de4c989921569c5 --pending <private-message>
    check: 1 commit(s) checked after 69804696264e4e8f74585e9a3de4c989921569c5, 0 refused
    exited 0

    uv run --no-project --python 3.11 python devtools/release_plugins.py status
    0.1.94 is ready: after the merge, run `release_plugins.py tag` on main
    exited 1

## Driver capture

Released dvtm 0.1.91. Private journal and traces remain outside Git. The driver check used the controller's Codex session. Only the holder can recheck those observations.

    usage_capture.py arm --repo . --journal <private> --milestone agy-review --phase phase-1
    exited 0
    usage_capture.py check --repo . --journal <private> --milestone agy-review --phase phase-1 --harness codex --session <private>
    exited 0
    usage_capture.py check --repo . --journal <private> --milestone agy-review --phase phase-1 --harness codex --session <private> --completed <private>
    exited 0

## What shipped

The shared review_tool.py replaces the retired packet CLI with the Antigravity CLI. Both panel profiles require the new pin. Active legacy settings produce a migration hint. Historical status remains readable. The project settings select gemini-4-neon-high for explicit use. Auto still chooses the other harness. The phase symlink, generated dvtm and dvtp runner paths, reviewer references, review-panel instructions and docs/phase.html agree. Both generated plugin launchers returned the configured reviewer and stamped agy/gemini-4-neon-high with CLI 1.5.29. The 0.1.94 release status exited 1, the documented pending tag result. No release was published.

The driver measured 61 observations with no trace issues. Before the change 23 agy tests failed and the historical status case succeeded. The first private replay accepted plan-r1 and rejected plan-r2. The stream amendment records why. On the final parser both streams returned their exact retained review digests. All 27 agy cases exited 0. The driver's combined run had 241 successful cases and seven skips. The independent combined command above used the generated plugins and rechecked input digests.

The approved review.rounds locator moved to lines 2607–2619. All 13 cited lines matched byte for byte before updating the hash and range. The index's two capability suggestions were checked. Reject run_loads for configuration parsing because it reads ASTs for script calls. Reject handoff.snapshot for reviewer commands because it records checkout state. Reuse the existing review.rounds functions. The reach gate replayed the builder on each side for 14 cumulative and 13 local obligations. The focused tests cover the behavior outside the builder.

## Independent review

Phase-1-r1 returned APPROVE and no findings. The independent reviewer read the canonical diff and checked selection, migration, isolation, event validation and pin changes. Its context stopped partway through the complete files. It could not run tests or inspect the entire panel and status implementations. The close excerpts retain the later functions and affected tests for a separate read. The reviewed source excludes generated copies and catalog metadata. Those were verified locally. The saved pre-migration settings drove released brief and status functions, with only the explicitly migrated key differing from the reviewed project file.

## Refactoring review

Executed. Shared the duplicate JSON key check between packet and panel parsers, the verdict extractor between packet paths, and the profile writer and argv builder between agy recipes. Preserve the Kimi output and unrelated provider contracts. The existing panel wire tests and both private stream replays exercise these boundaries.

## Boundary

One reviewer read the packet. The CLI init establishes client-reported identity only. Effort is requested in argv. The private streams are outside Git, verifiable only by their holder. Configuration checks and tool denial are not proof of OS containment. New panel pins remain unqualified. No production panel activation, live synthetic qualification, paid fallback, publication or historical rewrite was attempted.

## Open questions

- The owner may authorize a separate panel qualification campaign before panel use. This phase supplies no such qualification.

## Refuted premises

The initial two-event description could not describe a real review stream. Both run digests and the stream amendment are cited in the evidence. There is no remaining change to the plan's contract.
