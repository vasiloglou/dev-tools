---
milestone: codex-hook-updates
station: phase-1
skill: dvtm:process-milestone-phase
scope: phase-1
date: 2026-12-17
gates:
  - command: "python -m pytest -q tests/test_codex_hooks.py"
    exit: 0
  - command: "python -m pytest -q tests/test_codex_hooks.py tests/test_commit_install.py::test_r1_capture_commands tests/test_commit_install.py::test_r1_capture_sources tests/test_workflow_routing_hooks.py::test_b2_preserves_existing_and_disabled_handlers tests/test_usage_capture.py::CaptureTest::test_phase_gate_binds_the_exact_driver_turn_and_activation tests/test_plugin_parity.py::test_codex_hooks_pair_rejects_unapproved_writes tests/test_plugin_parity.py::test_independent_cases_cover_the_verified_union 'tests/test_release_plugins.py::test_parity_behavior_before_tag[skipped]' 'tests/test_release_plugins.py::test_parity_behavior_before_tag[incomplete]' --tb=short"
    exit: 0
  - command: "python devtools/release_plugins.py bump"
    exit: 0
  - command: "python devtools/build_plugins.py --check --parity-base origin/main"
    exit: 0
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
  - command: "python -B plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python -B plugins/dvtm/skills/components/scripts/components_index.py changed --base cd80874a --strict"
    exit: 0
  - command: "python -B plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/codex-hook-updates/notes/phase-1-reach-start.json --summary --output ../reach.json"
    exit: 0
  - command: "python skills/commit-checks/scripts/check.py --staged"
    exit: 1
  - command: "python skills/commit-checks/scripts/check.py --range origin/main..736e6e14"
    exit: 1
  - command: "python skills/commit-checks/scripts/check.py --range origin/main..78d59783"
    exit: 0
  - command: "python skills/commit-checks/scripts/check.py --range 78d59783..736e6e14"
    exit: 0
  - command: "python skills/commit-checks/scripts/check.py --range 736e6e14..1c303434"
    exit: 0
  - command: "review_tool.py status .planning/milestones/codex-hook-updates/notes/reviews/phase-1-r1 .planning/milestones/codex-hook-updates/notes/reviews/phase-1-r2"
    exit: 0
  - command: "review_tool.py status .planning/milestones/codex-hook-updates/notes/reviews/plan-r1"
    exit: 1
evidence:
  - path: .planning/milestones/codex-hook-updates/notes/codex-hook-updates-plan.md
    sha256: b5b883cac1e6fe366457fd52cbe9059884ae6055c849cdacc530233277acf5e9
  - path: .planning/milestones/codex-hook-updates/notes/phase-1-spec.md
    sha256: 4b71bcb422f6430fca07fd082ccc25809fd3f163b117d77fe98117e01ce3f426
  - path: .planning/milestones/codex-hook-updates/notes/auto-intake.md
    sha256: 93ec08fe13436543b649cb1211fa0d46b167d870766c11ef039fc67374ea2a17
  - path: .planning/milestones/codex-hook-updates/notes/phase-1-ruling.md
    sha256: 049bfab9595dad7d2a78e03719a6f6ee2c3a5672605e36513c248b4021d572fb
  - path: skills/coders/scripts/codex_hooks.py
    sha256: ed0a10596f08e32bcdf8c29761e95d01349281988a26488f712e0453e1d98164
  - path: tests/test_codex_hooks.py
    sha256: ed775bce1f8d21a81b953e1b1a6d7f7f93ec3b39c651e3a3a2dfdc6ed60cf674
  - path: skills/commit-checks/scripts/install.py
    sha256: baf28ef78d0192aaf2658a85e0d32ea42bb195b163008f1258e5cc138038fed4
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: 692dd5efa4a92abb4b0a7a38ee3dfecefa80c3fcd0c0b2cd2c92498c4ec5c9ff
  - path: .devtools/components/scope.json
    sha256: 6864be3814e6406fbf0b96b5b703baa5f6d187a085d30b8e58b57b4effa69996
  - path: .planning/milestones/codex-hook-updates/notes/phase-1-source.diff
    sha256: 522b8a8bde1e7899f39f531cb43e328f562a6fd9c95136eabe10eecfa7bc00f4
  - path: .planning/milestones/codex-hook-updates/notes/phase-1-repairs.diff
    sha256: fc0dd60c400858da888027cfb2fe49fbd39ea75700d71ccd6d7cde47c1c009ee
  - path: .planning/milestones/codex-hook-updates/notes/reviews/phase-1-r1/review.md
    sha256: fbd4227d7f6bfce3d0af222927292d55374934364464be7ea5783aeb2372b987
  - path: .planning/milestones/codex-hook-updates/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 434f81c6c28ea2144f19841bdb6ec5468e73cebe97916d3a57a091589a896e07
  - path: .planning/milestones/codex-hook-updates/notes/reviews/phase-1-r2/review.md
    sha256: 9580dddb25ca6003c94a0e53fba336f15ffbee2c7fcd9c5a3560851908e49a4e
  - path: .planning/milestones/codex-hook-updates/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: 3072ecf93ed2b6740b6db9ce3bc30e81b40a3829816eaa611d16c666a5955718
---

# Claim

The rebuilt dvtp and dvtm packages recorded one synthetic turn before and one
after cache replacement without changing either configured command. The final
focused selection exited 0. Scope-specific replay exited 0. A single approval
cannot replay the different historical inventory states together.

## Gate output (verbatim)

    ............                                                             [100%]
    12 passed in 10.20s
    ..................................                                       [100%]
    34 passed in 28.42s
    plugins: 0.2.76 -> 0.2.77; commit devtools/PLUGIN_VERSION and plugins/ with the change
    plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=832d9a832ec15c7c340ecb1c84b3855569e7a63b83ba006bfa994b3de4bad997
    changed against cd80874a (cd80874): 47 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    enforced cumulative: 3 obligations, 0 missing
    enforced local: 3 obligations, 0 missing

### Verification selection

All repository gates ran on beast-3 under Python 3.11. The 34 include the 12 installer
cases. No full suite. The first run before implementation exited 1 because
the installed script was missing. After rendering both packages the original
eight cases exited 0 within the 30 minute checkpoint. Cases A and B followed
both real event scripts through an armed synthetic turn. Each journal had
one observation before and one after cache deletion. Hook bytes did not change.
C and D exercised collision, simultaneous updates, private fallback, altered
files and a damaged active pair. E covered local declarations and owner
confirmation. An extra test first exposed an accepted stale token after a
configuration edit. Bind the input configurations and fail before writing.
F checked package membership, positive and refused effects, mutation,
summary rejection, document pins and index membership independently.

The original declarations and approval scope remain in the plan and spec.
The owner amended only measured implementation in the intake. No trial ran.
The implementation at 736e6e14 adds 470 lines in product scripts and skills,
302 in test and fixture files, 31 on the site, 830 generated and 374 in
repository proof and catalog files relative to 78d59783. The approved
scope set no line ranges. Driver usage and resulting cost ratios are unknown.
No further additions are budgeted outside review repairs.

The main checkout's active scope changed independently during this work.
The candidate approval was provisioned in the isolated beast-3 repositories.
The three inventories have the same roots, reasons and owner. The new digest is
`cc1609453a61ef32b9af80b865af42a923902eb82ceb52662d599bb4973106a6`.
The index requires its scope and rulings to agree in HEAD, index and worktree
and accepts one local approval. The first staged comparison exited 1 at
`ambiguous_scope`. Verify the proposed tree in a disposable committed view.
Use the original approval through 78d59783 and the refreshed approval after it.
No exclusions, checks or standing rules were relaxed.

The single range run at 736e6e14 exited 1 on the nine historical approvals.
The two contiguous ranges checked all ten commits successfully with their
matching approvals. Reachability covers the configured builder and three
removed branches. The separate fixtures execute the command paths.
Reject the two lexical reuse suggestions. The hand-off file inventory
does not validate release summaries, and a sync reader opening a source
cannot implement passive command inspection without violating its contract.

## Review and repair

The review helper submitted the spec and the exact source diff of the 17
edited source, site, package-control and test files. The explicit-file
`spec` mode let Gemini review the implementation diff within the authorized
packet, excluding generated and unrelated full-file contents. The packet
hash matches the Git diff from 78d59783 to 736e6e14 over those paths. This
is a procedural diff opinion, without native phase attestation.

Gemini returned CHANGES_REQUESTED. The ledger maps the ten findings to
1c303434. New examples exited 1 before repair on each provider. In a
disposable copy of tree ea54be5a the doctor reported a deleted launcher
as configured, preview accepted an unsafe journal ancestor and duplicate
origin URLs, and a matching detached branch was refused. Cases also exposed
a leaked draft after a failed flush, a settings change during lock acquisition,
an accepted runtime state path for the journal and a false linked-checkout
result for a project name containing “worktree ”. The strengthened fallback
test verified a completed observation on the previous pair and four simultaneous
sessions with one observation each. No second delivery was needed.

The updated inventory approval is
`6864be3814e6406fbf0b96b5b703baa5f6d187a085d30b8e58b57b4effa69996`.
The repair only changed the two provider hashes within the same scope.
The net change at 1c303434 includes 502 product lines, 417 test and fixture
lines, 31 site lines, 894 generated lines and 442 repository evidence and
index lines added since 78d59783. The separate scope-specific range from
736e6e14 to 1c303434 checks the repair.

    ....................                                                     [100%]
    20 passed in 17.74s
    ..........................................                               [100%]
    42 passed in 38.40s
    plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=b5dfa1b3521ac6a6af079d517f61572add2726704d33439c288253f88d6acfdd

The final 42 include all 20 direct cases. Remaining selectors were unchanged.
Both package checks, the strict catalog, phase and cumulative reach checks
were repeated on the repaired tree. Both reach comparisons cover all three
builder obligations. The repair delta also covers its own removed branch.

Gemini approved the second review packet with no further findings. The
source delta SHA-256 matches the diff of the four hand-edited repair files.
Review status for both phase rounds exited 0. The separate status command
for plan-r1 exited 1 because the parser reported competing lists. The
original plan opinion says APPROVE and the five numbered titles correspond
in order to F1–F5. The delegated spec covered all five. Preserve this
manual reconciliation and the original answer. No automated plan ledger
acceptance is claimed.

## Boundary -- what this result did NOT establish

Driver usage is unknown. The owner allowed implementation in the coordinating
chat after the approved two qualifications and two refused starts. Neither
qualification measured this phase. No live client trust, effective-source
visibility, account usage, real update delivery, publication or protected
enforcement is inferred. No production settings were written by these tests.

## Open questions

- How should the owner qualify a real client after enabling capture?
- How can historical commits with different approved inventories be checked together?

## Refuted premises

The two approved controller qualifications did not establish measured
implementation eligibility. See notes/auto-intake.md and its SHA-256 in
the evidence list for both refusals and the owner's procedural amendment.

## Refactoring review

Reused the existing event observer and accounting reader without modifying
their protocol. Factored the fixture's arm operation out of the single
upgrade example for reuse by concurrent and fallback turns. Kept the
installation logic independent of routing, signature handling and the
passive parser. Normalized settings comparisons use the same reader before
and after lock acquisition. No further refactor is needed for this scope.
