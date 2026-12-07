---
milestone: development-token-accounting
station: close
skill: process-milestone
scope: close
date: 2026-12-06
gates:
  - command: 'uv run --offline --no-project --python 3.14 --with pytest python -m pytest tests -q -rs -p no:cacheprovider'
    exit: 0
  - command: 'python3 devtools/build_plugins.py --check'
    exit: 0
  - command: 'python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict'
    exit: 0
  - command: 'python3 plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require'
    exit: 0
  - command: 'python3 plugins/dvtp/skills/components/scripts/rules_check.py test --search --require'
    exit: 0
  - command: 'python3 plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require'
    exit: 0
  - command: 'python3 plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require'
    exit: 0
  - command: 'python3.12 skills/commit-checks/scripts/check.py --staged'
    exit: 0
  - command: 'uv run --offline --no-project --python 3.14 --with pytest python -m pytest tests/test_plugins.py -k "what_a_build_writes or skill_is_named or no_text_points or copied_byte_for_byte" -q -p no:cacheprovider (six focused build and delivery cases)'
    exit: 0
  - command: 'python3.12 skills/commit-checks/scripts/check.py --range origin/main..HEAD (through close follow-up dispositions)'
    exit: 0
  - command: 'installed reach_gate.py pr --target origin/main --head d4bfbf0'
    exit: 0
evidence:
  - path: .planning/milestones/development-token-accounting/001-plan.md
    sha256: 4caf37cd91c636e18d74595f2c71bbadfb5524ba8acd7d57cea2388b6a37e23c
  - path: .planning/milestones/development-token-accounting/002-phase-1.md
    sha256: c87665d37c9d5a363030c6d138dda69dedee82c67e004f1bd29f86931741e2ea
  - path: .planning/milestones/development-token-accounting/003-phase-2.md
    sha256: 7803043f29a417fa9681a655798745b8019effe639390018f5460a762ffb565f
  - path: .planning/milestones/development-token-accounting/004-phase-3.md
    sha256: 325e4c9078fbd16ad51fabead8f1fb25d8b646c11389637241d47e41620db74c
  - path: .planning/milestones/development-token-accounting/005-phase-4.md
    sha256: d3f739c012581e3a2a8a5690a5fad7f19fb0f358b3ca918ef4757d7c0537cb42
  - path: .planning/milestones/development-token-accounting/006-close-upgrade-repair.md
    sha256: 4f97e0800b596ffa2e1eed41e871b821be2e57e0781ea500415b297a739c903b
  - path: .planning/milestones/development-token-accounting/notes/development-token-accounting-plan.md
    sha256: 199ac8e24c30d12c6875b27ec2e05c4c7bf355165757f3b3c21305f9faa3d2f4
  - path: .planning/milestones/development-token-accounting/notes/close-question-sweep.md
    sha256: 6f55af6bfd2e711e1d8a3db605fa3766b4b62700df9d4aa0a8a46a91ed57805d
  - path: .planning/milestones/development-token-accounting/notes/rate-scenario-sources.md
    sha256: 0335e6dd3021d4283f75440e78d20ef83bfd77b1e10d61c0b0532d1ee524bfc1
  - path: .devtools/reach-evidence.json
    sha256: 0f5087a024eaec91bcdffd592812d6f339a586a7ea7a24756c3ca850d7d92809
  - path: .planning/milestones/development-token-accounting/notes/phase-1-pilot.json
    sha256: 9f9d677c689766f3caeb95218c7fe993e0ee90a9a2e95bcc2ccfc4a8717acd7e
  - path: .planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.json
    sha256: e49621b38765a73bc25c454b017fb14499986371de94b58ef439d9a76dfed4fe
  - path: .planning/milestones/development-token-accounting/notes/phase-3-live-evidence.json
    sha256: 31a81bb30b7c7049b603d4c16323b30414d0d3214b2c21255d062db743ec4dcf
  - path: .planning/milestones/development-token-accounting/notes/phase-4-report-evidence.json
    sha256: 68cdc6d3cb416ab0049167b76a050adf75f20490265868c7a8dcad3b58c58b53
  - path: examples/token-accounting-api-rates.json
    sha256: b5e54528a9d25eb9bddce50b06cd582c9354845bbad4c522866f7d24d38dba01
  - path: docs/coders.html
    sha256: f116035a117dbb2753419213257aa72943fcf1617ab09662fa76279530481da1
  - path: .planning/milestones/development-token-accounting/notes/reviews/close-r1/review.md
    sha256: 5cae481f75793134e47d8614c99ae39d88be3cec669e58ad8e02dfc949132b94
  - path: .planning/milestones/development-token-accounting/notes/reviews/close-r2/review.md
    sha256: 79a9baf9dc1ceae069c913349b363b6b2f0f1a7a4c9f5bf6f2eea42339503112
---

# Claim

All four mandatory phases closed. The project can recover bounded historical token evidence, capture opted-in work by milestone and phase, and replay both with visible coverage and optional dated direct-vendor estimates.

| Predicate | Evidence |
|---|---|
| C1 | [002](002-phase-1.md) records independent synthetic answer keys, negative controls and a local pilot with 15 Codex and 16 Claude Code session identities. |
| C2 | [003](003-phase-2.md) records 905 distinct observations under the December 6 UTC holdout, with historical mapping, deduplication, safe coverage and review census. |
| C3 | [004](004-phase-3.md) records phase crossings and resume on both installed streaming paths, successful usage and text-digest proofs for the two automated reviewers, and fixture evidence for failures, children and concurrent worktrees. |
| C4 | [005](005-phase-4.md) records exact private snapshot replay, explicit unknown and unassigned coverage, and synthetic USD estimates of $0.000429 and $0.0005825. The 905 historical observations have an unavailable estimate. |
| C5 | [005](005-phase-4.md) verifies actual generated plugin copies in a disposable directory, documented migration and commands, strict component indexing, and local build 0.1.57. |

## Gate output (verbatim excerpts)

    Tested commit 45bbf53d023cae3c5f0d3a42d41c5cb52c09016d, target 7a3b194a9386903ecfbd4d3e97ba9d4b29da4c15
    Darwin arm64
    Python 3.14.7
    1266 passed, 3 skipped in 938.77s (0:15:38)

The local macOS gate ran against a fresh clone of the repaired candidate at 45bbf53, with the pinned rule judge and the configured macOS Python major/minor. The initial macOS run on the Phase 4 candidate exited 1. Its summary was `2 failed, 1264 passed, 3 skipped in 825.15s (0:13:45)`. The [repair record](006-close-upgrade-repair.md) records the baseline comparison, exact released-helper digest and targeted regression result. The fresh clone includes that repair. The later skill and site wording was checked by the build, six focused plugin tests and the staged gate. No runtime or compatibility fixture changed after the repaired clone. Generated plugins, strict component index and all four rule-example runs exited 0. The configured hosted Linux 3.11, Linux 3.14 and macOS 3.14 close matrix is pending the close record reaching main. Focused Phase 4 tests also exited 0 on macOS Python 3.11.

## Independent close review

Claude Code Opus completed the independent [close review](notes/reviews/close-r1/review.md) and [follow-up](notes/reviews/close-r2/review.md), each with CHANGES_REQUESTED. Both ran the synthetic packet. The follow-up independently verified 27 lifecycle, historical and reporting tests and eight Phase 1 cases. It recomputed the two price amounts and confirmed the synthetic Q6 condition. The [first](notes/reviews/close-r1/FINDINGS.md) and [second](notes/reviews/close-r2/FINDINGS.md) ledgers bind each repair to its Git commit and name the remaining evidence limits. The final skill and documentation amendments distinguish the live version 0.1.56 stream witnesses from 0.1.57 synthetic fixture coverage. The terminal hook path remains unverified. The dated rate note records the sources and figures at the time of checking.

The final documentation, ledger and manifest repairs have local verification. Their changed bytes do not carry a third independent opinion under the two-round budget. The first repository-wide run exposed a release upgrade regression after the follow-up packet had been pinned. The separate upgrade record verifies the exact published helper hash across both plugin variants, with the prior protection for locally edited files intact. Both reviewer packets contained only tracked milestone material and synthetic inputs.

## Question sweep and residuals

The [question sweep](notes/close-question-sweep.md) dispositions the inherited and new questions. The two independently verified synthetic amounts establish the dated API-equivalent USD calculation for agent-quality Q6. Comparison of actual observed development costs remains open. Current bundled data sources lack full pricing attestation. Actual bills and subscription consumption require attributable provider data. The bounded historical sample has unknown project completeness. Unsupported writer generations, historical review-to-usage joins, Claude transcript output in both history and live interactive capture, unknown Codex live interactive models, unusual trace folders, native post-start cwd changes, broader child variants and terminal hook trust retain the evidence boundaries recorded by the phases. The approved plan bytes are retained as a prefix in the amended plan. The original SHA-256 is 3dfc79deb1c90992dcfe1b6c230fdc47bfe62ab19d1e98984c7b45f6d934b4fc. The authorized private replay files remain outside Git. The independent reviewer had access to tracked sanitized evidence and synthetic fixtures.

## Delegated close ruling

Delegated approval under the owner's `auto=true` intake, 2026-12-06. Accept C1–C5 at their recorded limits and the amended plan and question sweep pinned above. The local completion and review records are committed to the milestone branch. Merge, release tagging and publication remain owner actions.
