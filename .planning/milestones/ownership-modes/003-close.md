---
milestone: ownership-modes
station: close
skill: "dvtm:process-milestone"
scope: close
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests -q -n 10 --dist=worksteal --junitxml=../close.xml"
    exit: 0
    output: "1959 passed, 4 skipped in 272.97s (0:04:32)"
  - command: "python devtools/build_plugins.py --check"
    exit: 0
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict"
    exit: 0
  - command: "python plugins/dvtm/skills/components/scripts/ontology_admission.py start --kind milestone --target ci-ownership-check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
  - command: "python coders_tool.py check --base origin/main"
    exit: 0
  - command: "python review_tool.py status .planning/milestones/ownership-modes/notes/reviews"
    exit: 0
  - command: "python coders_tool.py check --base HEAD --pending <close-message>"
    exit: 0
  - command: "ruling: delegated (auto=true) approved .planning/milestones/ownership-modes/notes/close-evidence.md sha256 f3389cc5a777db8a8cb32cfcfcec0fd02b4dcd457fe7020b2891f7b56c622221"
    exit: "n/a -- ruling"
evidence:
  - path: .planning/milestones/ownership-modes/001-plan.md
    sha256: 22894015e864a238e22d835b6f8527fa455423fb150b13edb59e64ae1bc2c5f5
  - path: .planning/milestones/ownership-modes/002-phase-1.md
    sha256: e0947681ab2c6b9682c274923794a1bc59a15df4943f44686d8055eb594953b9
  - path: .planning/milestones/ownership-modes/notes/ownership-modes-plan.md
    sha256: 91cd6c6591726b3aaf2d2d1c058568e4e224605f3683ff6c1cf41341514f6829
  - path: .planning/milestones/ownership-modes/notes/phase-1-spec.md
    sha256: 1cea35a24f8e9fe892baab657b437b21e1659420691783d407281d28c2a878b6
  - path: .planning/milestones/ownership-modes/notes/phase-1-gate.md
    sha256: 4509ef6c6233d676660a65c7ca7b3a68b6a32ad0a9917e0d163e22351588f64c
  - path: .planning/milestones/ownership-modes/notes/auto-intake.md
    sha256: 35b75fdb129b292ec99d0a0c664aa327c92979ef52a83526e35ad15b98764f08
  - path: .planning/milestones/ownership-modes/notes/close-evidence.md
    sha256: f3389cc5a777db8a8cb32cfcfcec0fd02b4dcd457fe7020b2891f7b56c622221
  - path: .planning/milestones/ownership-modes/notes/reviews/close-r1/BRIEF.md
    sha256: 61516b557d0b736380dc3dc9867814f226ca31cdc8978b61caf4fd98e9781362
  - path: .planning/milestones/ownership-modes/notes/reviews/close-r1/brief.json
    sha256: df280d128479aaaf5c1ed580de729bd7e71b9d68e4afb5caccd5329952319e5c
  - path: .planning/milestones/ownership-modes/notes/reviews/close-r1/review.md
    sha256: 5ceac42adc78c1f78b71cf8e3e0d05551bcd69bc7dcb675f45ebf43efab61b4e
  - path: .planning/milestones/ownership-modes/notes/reviews/close-r1/run.json
    sha256: bd5f05c8774e307ba7d3e39483c805325a78bd0695dd1a052eed1ee3b4b0d7b4
  - path: .planning/milestones/ownership-modes/notes/reviews/close-r1/FINDINGS.md
    sha256: 123d1f65f3cf887a4db9d93a044a5c750aa90ad17a56a9553081eaf889e3a180
  - path: .planning/milestones/ownership-modes/README.md
    sha256: 9e68a54bc03abf82fa2e36ac30985c1afef659d90950475dc619abb8d455a1d2
  - path: .devtools/ontology-policy.json
    sha256: cd9bf8a0a6106f7866820b50b7cf2d03e1e5c54c13d6654176e889b618915a99
  - path: .devtools/ontology/mappings.json
    sha256: 537c6658aa1fe7c392930f0d63e47141e66c357c0560ce952e842345af63d0e5
  - path: .devtools/ontology/reviews/components.ontology.json
    sha256: 9656411df5748de4a7f402829e646588348d754ce4fb3ee3e0162149509c9f6f
  - path: .devtools/ontology/reviews/phase.state.json
    sha256: 493b99a87ea21105e58c35554a5466ebab55fad94e1e71a8201948de8b4deb61
  - path: devtools/PLUGIN_VERSION
    sha256: bda37a294cf6b5691fa6f5eab6bb196c90f153b0952ecad56ed7030fcf4da661
  - path: skills/components/scripts/ontology_admission.py
    sha256: fa1139ecff9f9e1cbc6ef11bff5631e8eaf667006e9f7787e6b6a6a0c2fcec15
  - path: skills/phase/process-phase/scripts/phase_tool.py
    sha256: ae76710de234ac81a631ca4efe8113cf6ed1f8032dc36ddc57938c52ebba6e2a
  - path: tests/test_ontology_admission.py
    sha256: ad271e7e51421bd0ccde10223b9b31fa464c88ed6d36f8d73a4d7f5d95ad32b3
---

# Claim

The single phase of [ownership-modes](notes/ownership-modes-plan.md) is complete locally. The owner can now decide how unresolved ownership affects admission. Recommendation for dev-tools after reader rollout is advisory. No active repository setting changed.

## Gate output (verbatim)

    1959 passed, 4 skipped in 272.97s (0:04:32)
    changed against origin/main (365052c): 83 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)
    component index exited 0
    component search exited 0
    cumulative reachability exited 0
    enforced cumulative: 30 obligations, 0 missing
    search rules: no new findings
    {"action": "start", "current_receipt_sha256": "a68c4608c0bc72cd91a2df6839273dd2cd1750da492ac1fae5dc00bfa345af17", "id": "70c4d6bafdf5a3ebe7c4815b671acc3e1e4d288fb46400cc239955e1309e70c5", "kind": "milestone", "receipt_sha256": "1daf4cfb6f2890c7990bbf2a44c84458d7f5b35aaeefcbf5c96a559a253510b8", "reuse": true, "status": "admitted", "target": "ci-ownership-check"}
    check: 0 commit(s) checked after HEAD, 0 refused
    VERDICT: APPROVE

The four skips comprise the opt-in live synthetic test and three non-UTF-8 filename tests unsupported by the filesystem. None concerns ownership admission.

## Acceptance and independent review

The owner authorized delegated rulings for this milestone with “approved” in the [intake](notes/auto-intake.md). The [plan gate](001-plan.md) and the [phase record](002-phase-1.md) bind the earlier decisions. The plan digest remains 91cd6c6591726b3aaf2d2d1c058568e4e224605f3683ff6c1cf41341514f6829. Its status at proposal time is historical. The final close decision is below.

A–D are evidenced in 002. Required kept omitted.py pending. Advisory reported it and disabled skipped ownership. Re-enabling required refused new and previously admitted targets under the incomplete census. The fixtures preserved historical records and verified snapshot bytes. The live legacy policy admitted the repaired commit. A disposable new-format policy refused the old reader and resumed under the new one. Both plugin families and sync were covered. The ordinary owner gates remain in force.

The full local test selection ran once at 574399d2 on beast-3 with ten workers, Python 3.11.18 and GND 391db8dea8f0fd488d1e07fce7fae34d3579bb52. The range check covered all six local commits through 002 against 365052c6. No project rule file or phase branch checker was configured for that check. The release status in 002 remains an unpublished candidate.

Gemini 4 Neon high via Antigravity returned APPROVE on [close round 1](notes/reviews/close-r1/review.md). The single seat reported zero findings and zero blockers. The review covered the final strict path resolution and committed settings lookup, including the four regression cases. The status helper found no changed input awaiting a later round. The reviewer could not see the tail of the component catalog or execute the commands. The phase tool, docs and skills were outside this close packet. Separate checks established the assignment hashes, plugin generation, staged index and consumer behavior. No second close review was needed.

## Open-questions sweep

| Source | Question | Disposition |
|---|---|---|
| 001 | Does the new implementation preserve admission on the live policy? | Closed by 002 gate D and the current CI admission command at 574399d2. |
| 002 | Does the full suite agree with the focused results? | Closed here by the full selection above. |
| 002 and plan §5 | When should dev-tools adopt advisory? | Carried to the owner after release and upgrade of every active reader. Recheck #135, scope and release numbering before integration. Keep the old policy available for rollback. |
| Plan §1 | Historical trial coverage, cold starts and cross-device recovery | Prior architecture-ontology residuals retained at their existing scope. No measurement claim here. |

## Refactoring review

002 extracted policy validation, runtime inputs and verification and kept a single snapshot verifier. The rules and status subsystems retain their existing responsibilities. No refactor was deferred.

## Refuted premises

002 records the local receipt and exporter path assumptions refuted by the review probes. Their corrections preserve the plan's requirements for compatibility and installation integrity. No plan amendment is needed.

## Boundary

One reviewer is one reviewer. Independent review covered the supplied material, with test execution checked separately. The hosted Linux and macOS matrix awaits a merge. No publication, live activation, merge or GitHub issue disposition was authorized. The owner owns those actions separately.

## Close ruling

Delegated approval under auto=true on December 11, 2026 for the [close evidence](notes/close-evidence.md) at SHA-256 f3389cc5a777db8a8cb32cfcfcec0fd02b4dcd457fe7020b2891f7b56c622221. Accept the local milestone with the boundaries and post-release carryover above. This ruling is separate from the test results, the independent review and the owner's assignment ruling.
