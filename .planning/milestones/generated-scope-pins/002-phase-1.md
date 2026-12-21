---
milestone: generated-scope-pins
station: "phase-1"
skill: "process-milestone-phase (dvtm 0.2.103), auto=true"
scope: phase-1
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k scope_pin"
    exit: 1
    output: "red run with the phase-1 tests against the base reader (HEAD copies of both plugins): 1 failed, 13 errors"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'scope_pin or scope_approval'"
    exit: 0
    output: "38 passed, 261 deselected in 92.87s (first green, before phase 2)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'scope_pin or scope_refresh or scope_approval'"
    exit: 0
    output: "51 passed, 261 deselected in 113.90s (at the review repairs, 50753153)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'workflow_index_verification or workflow_directory_alias_guard or scope_check'"
    exit: 0
    output: "42 passed, 1177 deselected in 41.09s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 1
    output: "plugin parity: dvtp/skills/components/references/build.md: unreviewed content (before the catalog and runner pins were renewed)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=c984eeeddc961b160a787d1971af54d8bf55450b204f1cbad7a796eac641c6f0"
  - command: "python3 plugins/dvtm/skills/components/scripts/components_index.py --root . changed --base b312457fa2974be89566363a3ee6a4d71a7d236a --strict"
    exit: 0
    output: "changed against b312457fa2974be89566363a3ee6a4d71a7d236a (b312457): 27 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "python3 plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/generated-scope-pins/notes/phase-1-reach-start.json"
    exit: 1
    output: "ok false: five removed-arm obligations in authorized_exclusions and main need a disposition and replay scenario"
  - command: "python3 plugins/dvtm/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/generated-scope-pins/notes/phase-1-reach-start.json"
    exit: 0
    output: "ok true, evidence_ok true, no local or cumulative errors (with dd88c226's dispositions staged)"
  - command: "python3 plugins/dvtm/skills/coders/scripts/coders_tool.py check --base b312457fa2974be89566363a3ee6a4d71a7d236a"
    exit: 0
    output: "check: 2 commit(s) checked after b312457fa2974be89566363a3ee6a4d71a7d236a, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job"
  trigger: "At milestone close on beast-3 with focused tests only"
  reason: "test_scope_approval_fresh_clone_ci_job is inside the scope_approval selection above and ran green there over the fixture's six-key row"
evidence:
  - path: .planning/milestones/generated-scope-pins/notes/phase-1-spec.md
    sha256: 2a90a8d94d796487c41b770d931a2421b49a88d52a8ff6af2cb5640f2087fa99
  - path: .planning/milestones/generated-scope-pins/notes/phase-1-ruling.md
    sha256: 16a92dfcc7d2f113c4a85a8735a73343a0c4608ce969699f234a715325ab3798
  - path: .planning/milestones/generated-scope-pins/notes/auto-intake.md
    sha256: 6200b5880a752b95dd9fd494a86f0393e993af07b9c3287543acdc8efa242531
  - path: .planning/milestones/generated-scope-pins/notes/phase-1-owner-waivers.md
    sha256: c01dbdad8958225f7d39a859c45855d2d62787086f2be4ee77d10acedfac9a0f
  - path: .planning/milestones/generated-scope-pins/notes/phase-1-reach-start.json
    sha256: ef375b4ed6d0efc1d8ec2cebb8b7dfdccb274ca42afff57e0863a74fdfbadae9
  - path: .planning/milestones/generated-scope-pins/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 5098f8b9bbd8abdbc163184a42ca1ddce127ea622ac9a75909bb1e5def4fb571
  - path: .planning/milestones/generated-scope-pins/notes/reviews/phase-1-r1/review.md
    sha256: 3022362af5122825a6f114529cf6be4d10f2502283c6441cd7ce8c04fca149ce
  - path: .planning/milestones/generated-scope-pins/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: e3f18f2f1c83b7f55f2ad20e613316470c404b237e869bf0661bb343f270950e
---

# Phase 1: an exclusion pinned by its file list

## What landed

- `components_index.py` `authorized_exclusions`: a row may carry a sixth key,
  `pin`, whose only accepted value is `paths`. The ruling must repeat it
  exactly. Any other value, or a pin on one side only, is `ambiguous_scope`.
- `exclusion_inventory`: under a paths pin the inventory is the digest of the
  sorted member paths; otherwise it is unchanged (paths with SHA-256).
- `build.md`: the pin, its limit (a hand edit inside a paths-pinned folder
  passes), and the older-reader refusal.
- Plugins 0.2.104; parity catalog and runner pins renewed for `build.md`;
  index entries reread; index proof verified again.
- Tests (all on the `scoped` fixture, which now holds a paths-pinned
  `vendor/paths` beside the content-pinned `vendor/gen` control):
  byte edit keeps scope and proof; hand edit passes; add, remove, rename
  refused; six forged pins refused; content control refused; staged hook
  accepts a member byte change; a symlinked member refused; both plugins ship
  the same reader bytes.

Commits: db938cbe (phases 1 and 2), 50753153 (review repairs),
23b22904 (review round), dd88c226 (reachability dispositions).

## Gates

Listed above with their exits as run, on beast-3 (git-based checks in a clone
made from a bundle of this branch, with the owner's approval value copied into
that clone's local config). Parity needs Python 3.11 first on PATH on beast-3.
The strict component check and the commit hook judged `scope.json` under the
owner's approvals of dd03819e (db938cbe) and 7510a302 (50753153); every hook
run at those commits printed regex review, component index and component
search exited 0.

## Review

One reviewer is one reviewer: agy (gemini-4-neon-high), phase-1-r1, one round
over both phases at db938cbe, CHANGES_REQUESTED. It confirmed both claims for
this phase (the refusal rules and the inventory). Its four findings concern
phase 2's writer and are recorded in 003-phase-2.md. Its unchecked question,
whether a paths pin keeps the path refusals now that it reads no bytes, is
answered by test_scope_pin_symlinked_member_is_refused, which passes on the
pre-repair reader: the source census refuses it first.

## Boundary

- Owner waivers (notes/phase-1-owner-waivers.md): the driver run is
  unmeasured (capture gap), and readiness exit 1 (hook state missing) is
  excepted for phases 1 and 2 only.
- No `phase-1-approval.json` receipt was written at the spec ruling, so native
  milestone status reports it missing; one was not written afterwards.
- dev-tools' own rows still pin content; switching them is phase 3, after an
  owner-tagged release carrying this reader is installed here and on beast-3.
  Until then readers older than 0.2.104, including the installed 0.2.103,
  refuse a six-key row.
- Spec departures: the paths pin is tested on a new `vendor/paths` folder,
  with `vendor/gen` as the unchanged control; T2 is folded into T1; the
  per-plugin parametrization of D4 is one identity test, since both plugins
  ship identical reader bytes.

## Refactoring review

None executed. The phase added one predicate arm and one helper; the format
check and the ruling comparison stay where they were, in
`authorized_exclusions`. Seen and deferred: Q-2 below.

## Open questions

- Q-1: the branch is based on 016de540; origin/main is now 449fcf88 (PR 249).
  Rebase before the pull request. Owner's call.
- Q-2: editing `build.md` forced new pins in `cells.json`, then in
  `plugin_parity.py`, `release_plugins.py` and `ci_local.sh`, and so a new
  content pin for `ci_local.sh`. Could the parity pins be derived instead of
  hand-renewed? Target: a later milestone.

## Refuted premises

- The spec's verification note said nothing else consumes the changed files
  beyond the plugins. The parity harness pins `build.md`'s digest, which
  cascades into four files and the `ci_local.sh` scope row.
