---
milestone: reachability-upgrade
station: phase-gates
scope: phase-gates
skill: process-milestone
date: 2026-12-06
gates:
  - command: uv run --offline --no-project --with pytest python -m pytest tests/test_reach_upgrade.py tests/test_plugins.py tests/test_release_plugins.py -q
    exit: 0
  - command: uv run --offline --no-project --with pytest python -m pytest tests/test_reach_gate.py -q
    exit: 0
  - command: uv run --offline --no-project --with pytest python -m pytest tests/test_reach_upgrade.py tests/test_commit_install.py -q
    exit: 0
  - command: uv run --offline --no-project --with pytest python -m pytest tests/test_reach_upgrade.py tests/test_sync.py tests/test_commit_install.py -q
    exit: 0
  - command: python devtools/build_plugins.py --check
    exit: 0
  - command: python plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    exit: 0
  - command: python skills/commit-checks/scripts/check.py --staged
    exit: 0
  - command: python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reachability-upgrade/notes/phase-1-start.json --summary --output /private/tmp/dvt-upgrade-p1-verified.json
    exit: 0
  - command: python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reachability-upgrade/notes/phase-2-start.json --summary --output /private/tmp/dvt-upgrade-p2-verified.json
    exit: 0
  - command: python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/reachability-upgrade/notes/phase-3-start.json --summary --output /private/tmp/dvt-upgrade-p3-verified.json
    exit: 0
evidence:
  - path: .planning/milestones/reachability-upgrade/001-plan.md
    sha256: 4084b8a294897281cc4602ee17808498361eb6315c6b8d4cccd3a58af432e861
  - path: .planning/milestones/reachability-upgrade/002-phase-1.md
    sha256: 1746be210dee961a5838197159bbe7eee0e49f8022f4ea68379e3d9b81c7c1b6
  - path: .planning/milestones/reachability-upgrade/003-phase-2.md
    sha256: e26889506a2d4ff2a488f358ae5a2568edcfb73374b32fd8df7182f68a00f7d0
  - path: .planning/milestones/reachability-upgrade/004-phase-3.md
    sha256: 9c9603b473f74cd45d9dcd18d897cc9a71d8288141171a8ecb616e5fdee79cc4
  - path: .planning/milestones/reachability-upgrade/notes/phase-1-spec.md
    sha256: 13f8bb17cbd58b47a7796462d58dd69906865ca7c22e29d421f9936963b90737
  - path: .planning/milestones/reachability-upgrade/notes/phase-2-spec.md
    sha256: 5f52cdf7f39229c36bc1a01fd21881f18423fb5675254775fb046d65037fe868
  - path: .planning/milestones/reachability-upgrade/notes/phase-3-spec.md
    sha256: ac5016cf46c2b00a577e96f1e40bee57273b58db74e18ef7e36edaab8afb745a
  - path: .planning/milestones/reachability-upgrade/notes/reviews/phase-1-r1/review.md
    sha256: cad0dfe7c8ccd4003e41d2fde11591c4b45b1ce87351d94b5c8345a1b0a30f7c
  - path: .planning/milestones/reachability-upgrade/notes/reviews/phase-2-r1/review.md
    sha256: 4e50e35df0ec33eec9d6de78c966b3ded4758d87d069eb2ad2ebef7d8f1154a7
  - path: .planning/milestones/reachability-upgrade/notes/reviews/phase-3-r1/review.md
    sha256: 91ca05396f06f988db7edbfe2a0bfdd95eee81b2c8caff3646b614e938bcb1e0
  - path: .planning/milestones/reachability-upgrade/notes/upgrade-witness.json
    sha256: fdb7c2bb428eabd297e60153bd00c811105e47f50d64daabc99716408bd32714
---

# Phase gate evidence

This record supplements 002-phase-1, 003-phase-2 and 004-phase-3 with their exact commands and artifact identities. Each numbered record above retains its original bytes. The tested phase commits were da99d54, 2298db9 and 4a75cf1. Gates in the shared list ran from the dedicated checkout with pinned GND 0.7.1 on PATH.

## Gate output

    41 passed in 21.73s
    8 passed in 37.29s
    21 passed in 9.24s
    164 passed in 59.83s

The phase verifier summaries, in phase order:

    enforced cumulative: 3 obligations, 0 missing
    enforced local: 3 obligations, 0 missing
    enforced cumulative: 6 obligations, 0 missing
    enforced local: 4 obligations, 0 missing
    enforced cumulative: 8 obligations, 0 missing
    enforced local: 2 obligations, 0 missing

## Boundary and open questions

These focused gates concern their phase revisions. The close record owns the full-suite result, independent close review and question sweep. The GitHub matrix needs the close record on main.
