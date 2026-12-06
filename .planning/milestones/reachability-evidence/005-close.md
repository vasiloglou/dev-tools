---
milestone: reachability-evidence
station: close
scope: close
skill: process-milestone
date: 2026-12-05
gates:
  - command: uv run --offline --no-project --with pytest python -m pytest tests -q -rs
    exit: 0
  - command: python3 devtools/build_plugins.py --check
    exit: 0
  - command: python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    exit: 0
  - command: python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base origin/main
    exit: 0
  - command: python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require
    exit: 0
  - command: python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require
    exit: 0
  - command: python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require
    exit: 0
  - command: python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require
    exit: 0
  - command: python3 skills/commit-checks/scripts/check.py --staged
    exit: 0
  - command: python3 skills/commit-checks/scripts/check.py --range origin/main..HEAD
    exit: 0
evidence:
  - path: .planning/milestones/reachability-evidence/001-plan.md
    sha256: 15a85a1803712925ae2b774fcc946b8173f15537e9a957758ead1226d39159ec
  - path: .planning/milestones/reachability-evidence/002-phase-1.md
    sha256: 2c67bbbf9063f542f131aeb2cb058783e6cd32f5e8fec4ad1311f4925bda70d4
  - path: .planning/milestones/reachability-evidence/003-phase-2.md
    sha256: af8308c3a9f210e1fb2fbd66fe99f44213ee5a62bac161aa2981366e096578ff
  - path: .planning/milestones/reachability-evidence/004-phase-3.md
    sha256: 22b10cb091a14f1eeefe2797839f4ba05dade260a73ab0175aae899d5c510584
  - path: .planning/milestones/reachability-evidence/notes/reachability-evidence-plan.md
    sha256: 0c756abb4a368ef1f999eaafb21f3d75402abe0153c18a80c0ab835f34d2dabf
  - path: .planning/milestones/reachability-evidence/notes/close-sweep.md
    sha256: b3a027e40901a95072aeda8f22c3a36e0bd6e3ca42006e22ab5e4953de3b3138
  - path: .planning/milestones/reachability-evidence/notes/close-adoption.json
    sha256: 9f7fab7ddb7d67f07d4c161d98ffa7c0248877059e89debfd19e1e86ba28f9c3
  - path: .planning/milestones/reachability-evidence/notes/reviews/close-r1/review.md
    sha256: 31f9bd33fa34adea1b972c81b1a2b61d3730d692b77da516a32f536ce5f1c1a5
  - path: .planning/milestones/reachability-evidence/notes/reviews/close-r2/review.md
    sha256: 7aa5f1900f4b5db268cad077801cbfeeb6c0689df691fb78d0d971bb8b41b3a1
  - path: .planning/milestones/reachability-evidence/notes/reviews/close-r2/FINDINGS.md
    sha256: 55fdd1064029840ee1ae3bd6f5a85353674840e1245e1e547e53f882749b1d37
---

# Delegated close ruling

The delegated owner gate accepts the three completed phases under the owner's auto=true instruction. The project opts into a configurable 30-line threshold, a base-side investigation for triggered deletions, and a shared proof and replay policy for phase and PR verification. Dead-code findings remain advisory. The implementation under review was 3c77ac8. The main-branch CI matrix runs when the close record merges through PR #79.

## Exit evidence

The local full-suite command, using the pinned GND revision 391db8d with its synth extra, returned:

    1208 passed, 3 skipped in 2223.10s (0:37:03)

The generated plugins, strict index and all four shipped rule-example commands exited 0. The component comparison identified two subsystem entries to reread, with zero warnings and zero fixes. The range check at 3c77ac8 retained each per-commit check and printed:

    adoption-trial cumulative: 3 obligations, 0 missing
    cumulative reachability exited 0

The adoption negative control found three missing rows in 2.072 seconds. Three verified receipts took 3.820 seconds in one GND policy proof batch. The build root returned the expected outcome on both revisions. The old arms had controlled non-hits. These observations apply to that root and scenario.

An independent repository at the default threshold produced no obligation at +15, then one at +30 across two changes. Both phase and PR exited 1 with missing evidence, 0 with the completed receipt, and 1 after the source changed again. A phase-local deletion remained observable after renaming its branch. The five previously published positive rows reproduced at the original dev-tools and packaging snapshot digests; the shipped reverse query still returned zero paths.

## Review, question sweep and residuals

The plan gate was the owner's recorded approval in 001-plan. The three phase records are 002-phase-1, 003-phase-2 and 004-phase-3. Each cites the review of its own inputs. Historical plan ledgers preserve the findings as raised. The adopted amendments, phase records and notes/close-sweep.md supply their subsequent dispositions.

Claude's first independent close review reproduced two blockers. The re-begin regression failed on ccb0fd3. Commit 3c77ac8 fixed both that case and the adopters' workflow test. The second close review approved these exact repair files, and its status check confirmed their digests. The close ledger records three follow-ups: a permanent fresh-clone regression, clearer diagnostics for reusing an abandoned phase path, and a permanent enabled-base shell-workflow test. The driver exercised all three cases. No blocking finding remains.

A committed anchor alone cannot establish a phase's original start after hand-off. Retire that implementation premise from phase 3. The final phase-path ref survives branch renames; hand-off transfers it and retains the underlying start commit. Unavailable historical Git objects refuse the gate. The plan's acceptance conditions stand. Other accepted limits and named targets are in the question sweep. The build-only root bounds the self-adoption findings. Protected CI and repository review govern changes to the workflow itself.

The plugin version in the tree is 0.1.45. Release publication is a separate owner decision.
