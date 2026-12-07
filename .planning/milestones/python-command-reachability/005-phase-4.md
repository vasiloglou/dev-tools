---
milestone: python-command-reachability
station: phase-4
skill: process-phase
scope: phase-4
date: 2026-12-07
gates:
  - command: "uv run --offline --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 12 --dist load -p no:cacheprovider tests/test_reach_evidence.py tests/test_reach_gate.py tests/test_reachability.py tests/test_plugins.py -q -rs --tb=short"
    exit: 0
  - command: "python3.11 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.11 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3.11 skills/commit-checks/scripts/check.py --staged"
    exit: 0
  - command: "python3.11 plugins/dvtm/skills/components/scripts/components_index.py changed --base b477376 --strict"
    exit: 0
  - command: "python3.11 skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-command-reachability/notes/phase-4-reach-start.json --summary --output .planning/milestones/python-command-reachability/notes/phase-4-reach-report.json"
    exit: 0
  - command: "python3.11 skills/coders/scripts/coders_tool.py check --base b477376"
    exit: 0
  - command: "review_tool.py status phase-4 rounds"
    exit: 1
evidence:
  - path: .planning/milestones/python-command-reachability/notes/phase-4-spec.md
    sha256: 8ef0cc6a743e93d057a03038b8a3d6d151b9988776a7a30ad5e0be86ab80567d
  - path: .planning/milestones/python-command-reachability/notes/phase-4-owner-ruling.md
    sha256: 2dae6946768f1ed53d84a1e3add2b2ddfa6adbbd31e35717e685d2aa27197488
  - path: .planning/milestones/python-command-reachability/notes/phase-4-reach-start.json
    sha256: 050048c570b61fd2745d357429a6bf3037aa784d6c6acc0f5c5ff5f4388ccd82
  - path: .planning/milestones/python-command-reachability/notes/phase-4-reach-report.json
    sha256: 868ad79fe45022a8971239a3350bc7953e045b622bea5978f73212f73bcdaddc
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r1/BRIEF.md
    sha256: aab6167f03316b1da08dcc5fefe627556876b0b3b58bff3f38d85d87404be673
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r1/brief.json
    sha256: 14e40288d06effd67712654a515ddaad0cc06e32239feed0820a8ad4ad154cdd
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r1/diff.patch
    sha256: 2ea9312201dfb26bb9f14f404db34230f47ae09c4c934e622030616fb4c8a59d
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 84f6df53819d5ff3e6a0dcb128ce5f68b8a6b8e5797e4ea571d7b86b32155d1b
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r1/review.md
    sha256: 5fb23175649eba4b3d757053d5b2e2856577794cee21228f10a92cf0f96c5209
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r1/run.json
    sha256: b3109d91895e5da97ff363e69cb370809d92c73928e5fbdd2ad2ad3d4c56dbd6
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r2/BRIEF.md
    sha256: 923244227c7cfae9b955979e664d9a934018cb51612a141cc8510ef592218335
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r2/brief.json
    sha256: 5d6872f5f3911dd92a9881f72cb96d94f0dce6fd482ef44815a4cf5429d469e4
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r2/diff.patch
    sha256: 9e2252d86c47b7dc6b9ce53f84b76d3a561fbe58fee6cc1744609e390dc00459
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r2/FINDINGS.md
    sha256: 04cebca5c184dd3036010eee3038b652e46733523eff8d970b80fe4b55e26cf4
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r2/review.md
    sha256: 5b419f20c5d47b43c2136f0b8d7c2642f4d750fa20c70db3902a770c6ab0c155
  - path: .planning/milestones/python-command-reachability/notes/reviews/phase-4-r2/run.json
    sha256: 2e090ae5ac8d5f72eaed490d2eaed7766353fa892590936fb292b49dabb7cf3b
---

# Claim

Phase 4 reports the extraction and inference limits separately and joins independent static and runtime verdicts for one pinned console invocation. The selected gate exited 0 at `f5a45c4eee9f0f9691f4b1590a6937b48e3fca0f`.

## Gate output

    257 passed in 70.17s (0:01:10)
    enforced cumulative: 52 obligations, 0 missing
    enforced local: 7 obligations, 0 missing

The two authorized review rounds reproduced five findings. The final three failing assertions reproduced the two findings from round two. The focused suite and the staged replay exited 0 after repair.

## Independent review

One reviewer is one reviewer. Claude Opus reproduced three findings in round one. Round two confirmed those fixes and reproduced two diagnostic gaps. Both gaps were repaired and verified with regression controls. The review budget ended with round two. The review helper counted 23 reviewed and 16 unreviewed current inputs. Final refinements have the test and gate results cited here.

[Round 1 ledger](notes/reviews/phase-4-r1/FINDINGS.md) · [Round 2 ledger](notes/reviews/phase-4-r2/FINDINGS.md)

## Boundary

The joined verdicts describe the named invocation and analyzed source view. When invocation identity is missing, the report retains independent diagnostics and evidence and refuses to produce joined rows. The existing context and inference ceilings still apply.

## Refactoring review

Reused the snapshot identity, analyzer counters and existing typed failure envelope. The join uses common lane projections for both bound and unbound reports.

## Open questions

- Close records the mixed verdicts and the unchanged context and relation ceilings against the shipped commands.
