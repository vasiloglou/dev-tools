---
milestone: reachability-upgrade
station: close
scope: close
skill: process-milestone
date: 2026-12-06
gates:
  - command: uv run --offline --no-project --with pytest python -m pytest tests -q -rs
    exit: 0
  - command: python devtools/build_plugins.py --check
    exit: 0
  - command: python plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    exit: 0
  - command: python plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base origin/main
    exit: 0
  - command: python plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require
    exit: 0
  - command: python plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require
    exit: 0
  - command: python plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require
    exit: 0
  - command: python plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require
    exit: 0
  - command: python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    exit: 0
  - command: python skills/commit-checks/scripts/check.py --staged
    exit: 0
  - command: python .planning/milestones/reachability-upgrade/notes/replay-witness.py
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
  - path: .planning/milestones/reachability-upgrade/005-phase-gates.md
    sha256: 0c9a4c1fecf4ac867d0912e963483eb039536e699fb843438564cf41da859f6a
  - path: .planning/milestones/reachability-upgrade/notes/reachability-upgrade-plan.md
    sha256: bd7c9785a44aab7bce018cde9caf9aac7bb7579bfb7260a8ad4f6b29fb1c13dc
  - path: .planning/milestones/reachability-upgrade/notes/close-sweep.md
    sha256: d7abd7f2ac2539304542faf292123ec04d204d845e74ec756566e48a664e59d5
  - path: .planning/milestones/reachability-upgrade/notes/replay-witness.py
    sha256: 430ee97b6b31d35824ffbc76e75850727dd8aea16ff26d2d27adedcb7e79ea16
  - path: .planning/milestones/reachability-upgrade/notes/close-witness.json
    sha256: b401ab89734731e63711f3c98cadd1de58b7bbfcc1ce33e5ced004903da0c46a
  - path: .planning/milestones/reachability-upgrade/notes/reviews/close-r1/FINDINGS.md
    sha256: 4adbb5fdd798bba6722f12ee0010d165afa6475a862ca52b4401808b7ce965ed
  - path: .planning/milestones/reachability-upgrade/notes/reviews/close-r2/review.md
    sha256: 645fef333f481b164960f9c997f4f1e3b0c938c04cd7eb18aa721f6ba98f645a
  - path: .planning/milestones/reachability-upgrade/notes/reviews/close-r2/FINDINGS.md
    sha256: ab61905a6b70513b48a59ffbb655c880539dd9352935a01318b97b404e44fc73
---

# Delegated close ruling

The owner approved the four rulings in 001-plan and delegated the milestone gates with auto=true. The delegated close accepts the three phase records, their gate supplement and the final repair at d1eb89c. The plugin version in the tree is 0.1.50.

## Gate output

    1230 passed, 3 skipped in 757.70s (0:12:37)
    enforced cumulative: 8 obligations, 0 missing

The full suite ran on macOS with pinned GND 0.7.1. The generated plugins, strict index, branch range, staged checks and the four shipped rule-example commands exited 0. The green range checked the proposed branch from origin/main. The deliberately negative first-adoption witness completed with one missing obligation. Two fresh executions produced identical JSON.

## Review and refuted premises

The plan and each phase received an independent Claude review. Local reproductions and the findings ledgers distinguish the original opinions from the repairs. The first close review established that the phase capture needed its own recipe, and that automated callers needed a separate action-required result. The final close round reviewed the repaired artifact. A controlled project virtual environment exercised behavior requiring a dependency available only to its interpreter.

The initial full run exposed a stale component-index inventory assertion. The new runtime edge is the configured index writer. Its named edge and exact unread-call expectation were corrected in be4614b. The final full run above includes that correction.

## Boundaries and open questions

The question sweep records manual integration for custom range jobs and runner locations, static limits on root discovery, procedural milestone phase wiring and the lifetime of unreferenced Git objects. Existing policy thresholds and root choices survive upgrades. Dead-code findings remain advisory. GitHub main-only CI requires the numbered close record to reach main via a pull request; release publication is a separate owner decision.
