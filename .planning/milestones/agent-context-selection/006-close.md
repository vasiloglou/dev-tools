---
milestone: agent-context-selection
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-11
gates:
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews"
    exit: 1
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2"
    exit: 0
  - command: "git diff --check fa7dc53..HEAD -- . ':(exclude)*.patch'"
    exit: 0
  - command: "coders_tool.py check --base fa7dc5308443bc88264c4c340465f0d3b8dc01c7"
    exit: 1
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
  - command: "git merge-tree --write-tree --name-only HEAD c12b11d844866dd37a9eb0142b780b47e05b51f8"
    exit: 1
  - command: "git merge-tree --write-tree --name-only HEAD f8f8e822b85e9609641ab53a020d26c2d3291f89"
    exit: 1
  - command: "git merge-tree --write-tree --name-only HEAD f66fc3608a149753badc805d620c20c7630b8816"
    exit: 0
  - command: "git diff --exit-code bbf6f43a9a87eb276e14041c41d9bc595b44e915 439c8f3faa712aa4c505f873430b5553fc3bb7d1"
    exit: 0
  - command: "git diff --exit-code 8677665f3851bd13c47c3bda6402d48e5bfdb0a7 d3c678222f0f464d744b9a5c9c322ceca0bc5d0d"
    exit: 0
  - command: "git diff --exit-code f19603e1f5b6535a5267de1d95ed2c3fb677bd55 42b3875cd1faaa37b2ea7c70244af0304bba82c1"
    exit: 0
  - command: "git diff --exit-code 0c699968ae3a5d9bd064439c6133a183b77332b3 99360c58b38b30b2cf7be33e09bffdfb5dcbe22a"
    exit: 0
  - command: "git diff --exit-code 740fdde5d7099a3eded9a1654c54e26238fc717b 15ea8986d4a9c1361689ef1d5da461c71a384321"
    exit: 0
  - command: "git diff --exit-code a3ec75bca8bbeae00b9a3ca001f31b0773aa4b70 8d4bbb2d75033e61205df9406d74cf4035cb18ec"
    exit: 0
  - command: "coders_tool.py check --base fa7dc5308443bc88264c4c340465f0d3b8dc01c7"
    exit: 0
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
  - command: "git diff --exit-code 88f97e9f HEAD -- skills docs tests .devtools/ontology"
    exit: 0
  - command: "git diff --check fa7dc53..HEAD -- . ':(exclude)*.patch'"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "agy --input-format stream-json --mode plan --sandbox --effort high --model gemini-4-neon-high --output-format stream-json --print-timeout 1200s --log-file <private>/agy.log -p \"\""
    exit: 0
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews/close-r1"
    exit: 1
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "review_tool.py status .planning/milestones/agent-context-selection/notes/reviews/close-r1"
    exit: 0
  - command: "coders_tool.py check --base fa7dc5308443bc88264c4c340465f0d3b8dc01c7 --pending <message>"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "ruling: delegated (auto=true) approved .planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md sha256 7377e1ab3a6ee347915c73d85979549f1b378edc5914571532226e40acb8ce4b"
    exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/agent-context-selection/001-plan.md
    sha256: 4e19b53adfc4c6cc787ff384f72ae0e71323b916a957c35fe2f48efb790376f2
  - path: .planning/milestones/agent-context-selection/002-phase-1.md
    sha256: de9557e6b4e2ee21d74472c6a06e9bcc9c37789d3e43d5cdc6e7e68c8cb4dcbb
  - path: .planning/milestones/agent-context-selection/003-phase-2.md
    sha256: 15011618a9106bae8e479c6ea855e6d0f8bce05d93237683d173311fd5a6131e
  - path: .planning/milestones/agent-context-selection/004-plan.md
    sha256: 280893388a2603157a23c67a2e2f20a8c2291983cd60fb6919417024b0a00c15
  - path: .planning/milestones/agent-context-selection/005-phase-3.md
    sha256: 5871169ee019111ca5a3a837b30a01db9b9d349a9c02424bbad8ed6e529b2c07
  - path: .planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md
    sha256: 7377e1ab3a6ee347915c73d85979549f1b378edc5914571532226e40acb8ce4b
  - path: .planning/milestones/agent-context-selection/notes/auto-intake.md
    sha256: c1cd03db161d8e80b24c50fe2f9fd33e4e87e006b11da3106d13f98e9975210e
  - path: .planning/milestones/agent-context-selection/notes/close-sweep.md
    sha256: 1b02b316d6d3375b234c09943137712ac509e560396ad47ca69d74d140be5b89
  - path: .planning/milestones/agent-context-selection/notes/integration.md
    sha256: db208032c85f3b4553da41a70cda2946f6c46ec9b51ca7f8b18172bbbb820e28
  - path: .planning/milestones/agent-context-selection/README.md
    sha256: e63ca1fb4bd1633de8792c7b37fde41ff12a2ab3df2eb72446785be018088bab
  - path: .planning/milestones/agent-context-selection/notes/phase-3/reach-report.json
    sha256: 5594e486ef355027882e113bcc81f1a683a3a3f9b6fd0570792259a1d3a9df03
  - path: .planning/milestones/agent-context-selection/notes/phase-3/capture.md
    sha256: 48483b6d81b1d9d1ff85d0595c3eaf893a9b0f5f84168d5bf9e915cde67d999c
  - path: .planning/milestones/agent-context-selection/notes/trial/bindings.json
    sha256: fe6119c2e4e21b47c76c28ebc2ac966061e6ed3a4fdc050fec66abd67da2d710
  - path: .planning/milestones/agent-context-selection/notes/trial/decision.md
    sha256: d365b060eb75c8b93df735bb220c4ea414f77eac5d42fb118a5bdc470177bb6e
  - path: .planning/milestones/agent-context-selection/notes/trial/freeze.md
    sha256: d125a6b8afb7e485cc49c27a0e82921f24023b4d012497e3fb63d5ede06a819c
  - path: .planning/milestones/agent-context-selection/notes/trial/results.json
    sha256: 4bbf9bb44d0624b8b990a785f75b6643dc092f4bbbc70ad9bbaf02e92a6769ba
  - path: .planning/milestones/agent-context-selection/notes/trial/trial-inputs.json
    sha256: 608351bbf10012e4b31678cbd1b36a81f9a06e75a7d5f1035b060535baa46431
  - path: .planning/milestones/agent-context-selection/notes/reviews/close-r1/BRIEF.md
    sha256: 550b01973582fb66807a10655974a66ed1e5709f163d59b128c364e3eece543e
  - path: .planning/milestones/agent-context-selection/notes/reviews/close-r1/FINDINGS.md
    sha256: 76928054b53aaeca822e4816e9e0677f0e75757957d014dd1192868d01274215
  - path: .planning/milestones/agent-context-selection/notes/reviews/close-r1/brief.json
    sha256: e61506fa3baf7ea6b1a98f5956c479c128b17954182b3740aa60301f4b9185ac
  - path: .planning/milestones/agent-context-selection/notes/reviews/close-r1/review.md
    sha256: 2184765d5f5da93d44b491051b94acefdd4b89f1ab5cccef7f0fef6a0e6f5769
  - path: .planning/milestones/agent-context-selection/notes/reviews/close-r1/run.json
    sha256: 4cd7c4dbe84f9d3e83e6d84d07e4ad7ca06420f8aae7d9f6112ddaeb72c60ed4
---

# Close the comparison and keep full history

The delegated close ruling accepts the conclusive threshold miss under §9 of the amended plan. All three phases are complete locally.

## Exit predicates

- 002-phase-1 records 75 focused tests, including loss of obligations, stale evidence and inaccessible references. The independent scorer and original histories remain.
- 003-phase-2 records the deterministic pilot, checked fallbacks, negative controls, repairs and 319 focused tests. C2 froze the inputs for later recovery.
- 004-plan records the owner substitution before dispatch. 005-phase-3 binds all 37 inputs to ordinary native steering and the qualified clients. The frozen controls ran 207 tests. All twelve one-turn submissions were correct, six per direction, with no replacement, reported extra lookup or repeated work. Counts cover both arms of each pair. Median time changes of −2.69% and −7.78% met the ceiling and both histories saved tokens at the median. The pooled median of 1.342047% missed 15%. The decision is reject_threshold. The restored hand-off ran 213 focused tests. All 44 local reach obligations have evidence.
- The post-retirement comparison with 88f97e9f exited 0 for skills, docs, tests and ontology. Plugin build and strict index checks exited 0. The numbered close record triggers full CI when merged into main under .devtools/project.md line 77. This ruling accepts the local checks on that basis.

## Review and gate exceptions

The historical aggregate status exited 1. Five patches from unsuccessful review attempts have no accepted verdict and C3 removed the two trial-only Python files reviewed in phase-3-r1. The per-phase records bind those reviews to their own inputs. The final disposition round phase-3-r2 exited 0 under status on both equivalent trees. No plan review is claimed for the amended bytes. See 001-plan and 004-plan for the plan rulings.

Gemini 4 Neon high reviewed a separate 14-file close packet, verified its end marker, recomputed the ratios and returned APPROVE. Its three observations concern main CI timing, the amendment review limit and close sequencing. The ledger explains why none requires changing a reviewed artifact. An initial status check rejected a filename in a commit field. The corrected ledger treats sequencing as a reminder. Status then exited 0. The reviewer could inspect only the supplied text. Private counters and answers, file digests, policy, Git history and the subsequent attribution and integration checks rely on coordinator verification.

## Open-questions sweep

- 001-plan to 002-phase-1 resolved D1–D3 with inaccessible references, retained history and the independent key. Budget, R3 and counters are closed by 004-plan and 005-phase-3.
- 002-phase-1 to 003-phase-2 closed ambiguous successors, both informational flags and mixed path spellings. The external route and funding were settled before C3 dispatch.
- 003-phase-2 to 005-phase-3 closed input binding and retired extraction, parsing, event size and forced ASCII concerns with the pilot. Forced ASCII remains untested for the removed implementation.
- 004-plan to 005-phase-3 closed both directions, the original attempt denominator and §9. This separate review and ruling close the remaining procedural question.
- 005-phase-3 carries integration and the release hold to the owner for #112. No further experiment is delegated. The detailed sweep is in notes/close-sweep.md.

## Refuted premises

A successful CLI exit did not guarantee full packet delivery. Encoded evidence required its own refusal controls. A stable source span did not keep the full-file evidence digest current. The C3 qualification corrected client assumptions before dispatch. The amended plan already covers the client substitution. The remaining premises were repaired or retired with their paths. No further plan amendment.

Checking only the phase range missed the coordinator's earlier ownership refresh. Branch-wide attribution exited 1. Correcting the missing trailer preserved all six Git trees and the original local history. The corrected range exited 0. See notes/integration.md for exact commit pairs and diagnostics.

## Refactoring review

C1 needed none because its scorer is independent. C2 shared readiness, safety, inventory and JSON handling. C3 removed the pilot and restored the original behavior after the negative result. No deferred production refactor remains.

## Boundary

One reviewer is one reviewer. Fixed producer snapshots and two synthetic histories establish limited receiver compatibility. There is no evidence here about live producers, Claude, longer sessions or interactive retrieval. Dry merges against c12b11d8 and f8f8e822 each found four conflicts. The routing dry merge exited 0. Verify a future combined tree separately. Local 0.1.95 remains unpublished. No PR, merge, issue closure, tag or release is authorized by this ruling.

## Gate output (verbatim)

Delegated on 2026-12-11 under the owner's request recorded in notes/auto-intake.md.

    @dvtm:process-milestone `agent-context-selection` auto=true
    ruling: delegated (auto=true) approved .planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md sha256 7377e1ab3a6ee347915c73d85979549f1b378edc5914571532226e40acb8ce4b

Selected command output follows in gate order. Released dvtm 0.1.91 helpers use bin/dvt-python. Private paths are withheld.

    fail: bbf6f43a9a87 docs(phase-3): refresh owner-approved hand-off evidence — no Coded-By trailer ('.devtools/ontology/mappings.json')
    check: 5 commit(s) checked after fa7dc5308443bc88264c4c340465f0d3b8dc01c7, 1 refused

    check: 5 commit(s) checked after fa7dc5308443bc88264c4c340465f0d3b8dc01c7, 0 refused

    .planning/milestones/agent-context-selection/notes/reviews/phase-3-r2: phase review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger

    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed

    .planning/milestones/agent-context-selection/notes/reviews/close-r1: close review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger
      problem: F3: Repaired at '006-close.md' is not a commit or tag here

    .planning/milestones/agent-context-selection/notes/reviews/close-r1: close review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger

    check: 5 commit(s) checked after fa7dc5308443bc88264c4c340465f0d3b8dc01c7, 0 refused

    search rules: no new findings
    component search exited 0
    skip: project rules are not configured (project_rules is unset or false)
    skip: phase branch checker not installed

    VERDICT: APPROVE
