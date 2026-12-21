---
milestone: generated-scope-pins
station: "phase-2"
skill: "process-milestone-phase (dvtm 0.2.103), auto=true"
scope: phase-2
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'scope_refresh or scope_pin'"
    exit: 1
    output: "1 failed, 21 passed: test_scope_refresh_rewrites_a_stale_pin[content] expected the wrong folder name (vendor/content for vendor/gen); test corrected"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_refresh"
    exit: 0
    output: "8 passed, 299 deselected in 13.98s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'reports_a_file or read_failure or keeps_file_modes or repeated_exclusion'"
    exit: 1
    output: "4 failed against db938cbe: every review-finding regression fails on the pre-repair writer"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'scope_pin or scope_refresh or scope_approval'"
    exit: 1
    output: "1 failed, 49 passed: a failed restore left its own temporary file (first repair)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'scope_pin or scope_refresh or scope_approval'"
    exit: 0
    output: "51 passed, 261 deselected in 113.90s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=c984eeeddc961b160a787d1971af54d8bf55450b204f1cbad7a796eac641c6f0"
  - command: "python3 plugins/dvtm/skills/components/scripts/components_index.py --root . scope-refresh"
    exit: 0
    output: "refreshed plugins/dvtm and plugins/dvtp; scope.json sha256 7510a3020969d8203aa1cface0df0b8778d3fb787960a742335dfdffc6d9fc81 (the real consumer; matches an independent recompute)"
  - command: "python3 plugins/dvtm/skills/components/scripts/components_index.py --root . changed --base b312457fa2974be89566363a3ee6a4d71a7d236a --strict"
    exit: 0
    output: "changed against b312457fa2974be89566363a3ee6a4d71a7d236a (b312457): 27 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3 plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/generated-scope-pins/notes/phase-1-reach-start.json"
    exit: 0
    output: "ok true, evidence_ok true, no local or cumulative errors"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job"
  trigger: "At milestone close on beast-3 with focused tests only"
  reason: "inside the scope_approval selection above; ran green"
evidence:
  - path: .planning/milestones/generated-scope-pins/notes/phase-1-spec.md
    sha256: 2a90a8d94d796487c41b770d931a2421b49a88d52a8ff6af2cb5640f2087fa99
  - path: .planning/milestones/generated-scope-pins/notes/phase-1-ruling.md
    sha256: 16a92dfcc7d2f113c4a85a8735a73343a0c4608ce969699f234a715325ab3798
  - path: .planning/milestones/generated-scope-pins/notes/phase-1-owner-waivers.md
    sha256: c01dbdad8958225f7d39a859c45855d2d62787086f2be4ee77d10acedfac9a0f
  - path: .planning/milestones/generated-scope-pins/notes/reviews/phase-1-r1/review.md
    sha256: 3022362af5122825a6f114529cf6be4d10f2502283c6441cd7ce8c04fca149ce
  - path: .planning/milestones/generated-scope-pins/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: e3f18f2f1c83b7f55f2ad20e613316470c404b237e869bf0661bb343f270950e
---

# Phase 2: scope-refresh

## What landed

- `components_index.py scope-refresh [--exclusion ROOT ...]`: runs the
  reader's scope checks with stale inventories collected instead of held, so
  it needs a committed `scope.json` that the clone's approval names, and every
  other check (ruling digests, row and ruling agreement, pins, overlaps,
  aliases) still refuses with exit 2 and nothing written. It rewrites each
  stale ruling's inventory and the row's two digests, in two-space JSON in
  insertion order, rulings first and `scope.json` last, all or none through
  `replace_all`, and prints the new digest with the approval it needs. It
  approves nothing.
- `build.md`: the command and its limits. Plugins 0.2.104 (shared with phase 1).
- Tests: paths and content rows refreshed and then proved under the printed
  digest with the approval otherwise unchanged; nothing stale writes nothing;
  unknown root, tampered ruling, pin mismatch and unapproved scope write
  nothing; rollback after a failed replace; a restore failure is named; a
  read failure leaves no temporary file; file modes kept; a repeated
  exclusion refreshed once.
- The real consumer: this branch's own `scope.json` was refreshed twice by the
  command (ci_local.sh and both plugin rows, then both plugin rows), each
  result matching an independent recompute, then approved by the owner.

Commits: db938cbe, 50753153 (review repairs), 23b22904 (review round).

## Gates

Listed above with their exits as run, on beast-3, except the two
`scope-refresh` runs, which write the checkout and ran here.

## Review

One reviewer is one reviewer: agy (gemini-4-neon-high), phase-1-r1 over both
phases at db938cbe, CHANGES_REQUESTED. F1 to F4, all on this phase's writer,
were reproduced, classed hardening and fixed at 50753153, each with a
regression test that fails on db938cbe (ledger:
notes/reviews/phase-1-r1/FINDINGS.md). The repaired bytes are unreviewed:
the owner's standing rule is at most one review round per PR.

## Boundary

- The owner waivers of 002-phase-1.md cover this phase too.
- `ci_local.sh` keeps its content pin (Q2 ruling); O6 stays deferred.
- A double failure is reported, not prevented: if a restore cannot be made,
  the command names the file and exits 2, and the owner restores it from Git.
- Spec departure: the rollback test patches `os.replace` in a child process
  rather than in process; R7 expects exit 2, which the command now returns.

## Refactoring review

None executed. `replace_all` and `workflow_index`'s write of
`verification.json` are two staged-replace writers; merging them would change
the proof writer's failure behavior outside this milestone's scope. Deferred
as Q-1.

## Open questions

- Q-1: share one staged-replace writer between `replace_all` and the
  `verification.json` write. Target: a later milestone.
- Q-2: this milestone needed two owner approvals of `scope.json` before
  phase 3, one per reader change, which is the cost #247 removes once
  phase 3 switches dev-tools' rows. No action; recorded as the measured cost.

## Refuted premises

- None.
