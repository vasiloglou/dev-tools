---
milestone: dependency-update-routing
station: close
skill: dvtm:process-milestone 0.1.91
scope: close
date: 2026-12-11
gates:
  - command: "review_tool.py status .planning/milestones/dependency-update-routing/notes/reviews/close-r1"
    exit: 0
  - command: "git diff --exit-code fa7dc530 -- skills agents devtools examples docs plugins .claude-plugin"
    exit: 0
  - command: "git diff --exit-code fb06f861 -- tests/fixtures/dependency_routing tests/test_dependency_routing.py"
    exit: 0
  - command: "coders_tool.py check --base 365052c6"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 365052c6..db1902ea"
    exit: 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range db1902ea..056f58bf"
    exit: 0
evidence:
  - path: .planning/milestones/dependency-update-routing/001-plan.md
    sha256: 54634dbf296a7a7e7f6d67a227dbb2018971347c9913aa468098b58a914f6530
  - path: .planning/milestones/dependency-update-routing/002-phase-1.md
    sha256: debacee6323cfbfbe3b81e143cdbfb89477e374312a851a06422b9ac14a1d590
  - path: .planning/milestones/dependency-update-routing/003-phase-2.md
    sha256: 968617a7401c20ff3091af1040274aa555427193486ff358a7514b6a38ccf684
  - path: .planning/milestones/dependency-update-routing/004-phase-3.md
    sha256: 4c0351cbf6b1f4400445e94a85a2766c03d68d67da4ca088b1ae80cefa60be11
  - path: .planning/milestones/dependency-update-routing/005-phase-4.md
    sha256: 65b502c5d89d61050c7ed26969bbecba79bc56d24115dea00285ee5222a6fdc9
  - path: .planning/milestones/dependency-update-routing/notes/dependency-update-routing-plan.md
    sha256: 2d418cfed768d1f9607e1a0a1f91d71467529cc48e999fc178a1b0c252604a51
  - path: .planning/milestones/dependency-update-routing/notes/auto-intake.md
    sha256: 5392d35e701f6d1234c464cfe11a1774485fdc8524e70efda842614861b941d0
  - path: .planning/milestones/dependency-update-routing/notes/close-audit.md
    sha256: 9cdcd92f429a0a0bdf75de4b7ee4f2527373d8aed9df6c7974a87d51abac7595
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/baseline.md
    sha256: a36bdf9daaafa00906c589f3f88c8ba90dffdd32c098c3a071433cd599f40f63
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/coordination.md
    sha256: 8066893df534d76dbbabfff317ab1ba362547224e16e1afc702cf91598016da1
  - path: .planning/milestones/dependency-update-routing/notes/trial/RESULTS.md
    sha256: e5614ecc8915346239ea52af86d625e245ba4a2fe48ff18b752d553eb6b68290
  - path: .planning/milestones/dependency-update-routing/notes/trial/attempts.jsonl
    sha256: 5a9e3adc38fbb154df1ee9739e161a70cf7617bf2e16c1b9b1fb2800bc23ffd9
  - path: .planning/milestones/dependency-update-routing/notes/trial/summary.json
    sha256: cd00ec2ae4b644be5af2fc71ceeff8ee979951bbcf93a969465e6c7579b7b56e
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/codex.json
    sha256: 1c53e7de11c5f6a5fa4802b4ccb53443ea3708ca9d0b10e9d74c50075db5ca20
  - path: .planning/milestones/dependency-update-routing/notes/phase-4/claude.json
    sha256: 9b341dd32c2840aadb8ac8fac44ccbb7c5bc810dd372d8fd24c92968a6ef5f90
  - path: .planning/milestones/dependency-update-routing/README.md
    sha256: 02b9c7c4c39ce307edb62f22960e0d3d5ffc7b4794b8c9f31f5caf3fcea9f319
  - path: .planning/milestones/dependency-update-routing/notes/reviews/close-r1/BRIEF.md
    sha256: 29835cb4710a96c2f6f4ecce437f80c7549908076d818ae758fbaae9d3e87681
  - path: .planning/milestones/dependency-update-routing/notes/reviews/close-r1/FINDINGS.md
    sha256: c28152644f60ddf4276e63a3d6887ea189b036753d4c296329d97980f1888d4d
  - path: .planning/milestones/dependency-update-routing/notes/reviews/close-r1/brief.json
    sha256: 78e712d612a1220134ca4c1627a4b91e3c4dc1f133187b79c745982da6d0536a
  - path: .planning/milestones/dependency-update-routing/notes/reviews/close-r1/review.md
    sha256: 1c458aaeb0e31e5edc5e0133ede6b3cf8124ef61ea5168aa41b328a4b0ac51f6
  - path: .planning/milestones/dependency-update-routing/notes/reviews/close-r1/run.json
    sha256: af3e8a16cc8f20060d5c22fb9e50c724f5a9a6f72faa9d154f7a7eaf00918161
---

# Claim

Close the four-phase routing investigation locally. Keep native steering for C3. The trial did not qualify coordinator routing. The [phase 4 record](005-phase-4.md) removes both executable entry points. Product bytes remain unchanged.

## Delegated close ruling

On 2026-12-11 under the owner's [auto intake](notes/auto-intake.md), approve the [plan](notes/dependency-update-routing-plan.md) SHA-256 2d418cfed768d1f9607e1a0a1f91d71467529cc48e999fc178a1b0c252604a51 and the four phase records listed above through 056f58bf. Accept the two original failures and the missing observation under §9. No further trial, model substitution, publication or release authority follows. The owner retains the release decision.

## Gate output (verbatim)

    .planning/milestones/dependency-update-routing/notes/reviews/close-r1: close review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger
    check: 8 commit(s) checked after 365052c6, 0 refused
    historical digests verified 120
    component search exited 0

The two Git comparisons emitted no output. The two consecutive range checks covered the first 21 commits and the phase 4 implementation. The historical audit read each record at its introduction commit, then hashed the corresponding blobs. The [plan gate](001-plan.md), [replay](002-phase-1.md), [pilot](003-phase-2.md), [comparison](004-phase-3.md) and [retirement](005-phase-4.md) give the individual commands, exits and boundaries. The final focused gates exercised 111 routing and compatibility cases and 118 legacy review cases. The live panel campaign was skipped. The main-branch close CI remains pending.

## Independent close review

Neon High through agy returned APPROVE with no findings on the frozen plan, records, comparison, compatibility observations and question sweep. The reviewer checked the inconclusive branch and the release hold. It did not have the complete raw trial data, private traces, source tree, actual command execution or this later ruling. The local gates and the recorded hashes supply the separate implementation evidence.

The [closure audit](notes/close-audit.md) distinguishes the earlier review snapshots from the final bytes and records each status outcome. The initial Claude quota refusal supplied no opinion. The two negative trial verdicts describe immutable failed submissions. They preclude adoption.

## Refuted premises and question sweep

The [decision](notes/phase-3/baseline.md) and [comparison](notes/trial/RESULTS.md) resolve the inherited steering question. Both complete dependent pairs tied at zero stale edits. All 18 slots were attempted once. A pre-dispatch stop and an identity failure without tokens left token overhead unknown. Wall time included early termination and cannot establish a speedup. Neither measurable relay share justified another trial. The missing third share is unmeasurable. The close audit disposes the remaining questions. No phase requires a further plan amendment.

## Residuals and boundaries

Two real CLIs exercised local scripted responses, same-session continuation and tamper refusal. Hosted model quality, a production routing rollout and a new review panel were outside this comparison. The original interruption's exact cause is unknown. No replacement runs.

Keep tags and publication on hold until #112 can close and the owner decides to release. Context selection owns its remaining work under separate authority. The [coordination note](notes/phase-3/coordination.md) compared 117627ad. At the later context revision f19603e1, git merge-tree --write-tree --name-only 056f58bf f19603e1 exited 0. The same calculation for f8f8e822 and f19603e1 exited 1. In addition to the five previously listed conflicts, reconcile .devtools/ontology/mappings.json and .devtools/ontology/reviews/handoff.notes.json against the integrated bytes. This does not block the routing record. No merge was performed.

## Open questions

None remain for this milestone. The integration and release decisions remain with the owner.
