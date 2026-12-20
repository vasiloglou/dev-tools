---
milestone: ci-scope-approval
station: "close"
skill: "process-milestone (dvtm 0.2.95), auto=true"
scope: close
date: 2026-12-19
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'scope_approval or regex_review_trusted_workflow'"
    exit: 0
    output: "35 passed, 249 deselected in 100.93s (beast-3, reopen tree = ba9cb3e8)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k ambiguous_scope"
    exit: 5
    output: "1219 deselected (the planned index requirement selected no test; repaired at close)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'workflow_index_verification or workflow_directory_alias_guard or scope_check'"
    exit: 0
    output: "42 passed, 1177 deselected in 38.00s (beast-3, reopen tree)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python -I skills/commit-checks/scripts/reach_gate.py pr --target cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4"
    exit: 0
    output: "ok true, 0 missing, 0 errors (10 obligations)"
  - command: "DEVTOOLS_COMPONENT_SCOPE_APPROVAL='{4 digests}' python skills/commit-checks/scripts/check.py --root . --range cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4..<reopen plan commit>"
    exit: 0
    output: "regex review, cumulative reachability, component index and search exited 0 for all 7 commits"
  - command: "close ruling"
    exit: 0
    output: "owner: 'accept and go for closing' (notes/close-ruling.md sha256 808b921f3aac84b394acbcab0bd30a7d6e06687e4e2349387c9f88c87a99ac42)"
slow_gate:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q -rf tests/test_plugin_parity.py"
  exit: 1
  output: "1 failed, 364 passed at ec308e15; FAILED test_parity_pool_overlaps_and_validates_in_canonical_order[None], which also fails alone on origin/main (1 failed, 8 passed)"
---

# Claim

Milestone ci-scope-approval is closed by the owner's ruling. CI's commits job
reads an owner-set repository variable `DEVTOOLS_COMPONENT_SCOPE_APPROVAL` in
range mode only, the staged hook judges a changed `scope.json` against the
index, and an approval may list several digests. The exit gates above exited 0
except the planned `index` selection (exit 5, repaired) and the parity file,
whose one failure also fails on main.

## Records

- 001-plan.md sha256 `5d77968242fc48bf46ee6338e331bc6eb4f160aadb2592f81e1b7d80a8b40e55`; plan `notes/ci-scope-approval-plan.md` sha256 `e265e78c3b7148e552df9148c3e6dc4e7c62a1ed593d3361b93d0d1915e1e1c6`.
- 002-phase-1.md sha256 `503319e51db24754c7accaca3d92d2203554953e2ae53fcbe34463a1a54d158d`.
- 003-phase-1-reopen.md sha256 `5669b144f4f646abfcbd26db37d64bd8a4b7d2cea97189fe9799d99916376299`. Its commit IDs aba90395, 5a9482f2 and
  fbae8294 were rebuilt with identical trees to add a Coded-By trailer:
  b81d805c, b148fc67, 29c3b194. The originals stay at
  refs/devtools/original/ci-scope-approval-phase-1-reopen.
- Close notes `notes/close-gates.md` sha256 `0da7a2bea2897e88a31b9297e53233ff25672283067d30854b3c67b00a51973c`.

## Review

close-r1 (agy, `--subject close`, read ec308e15 and the close notes):
CHANGES_REQUESTED, six findings. F1-F4 fixed in the reopen; F5 (reopen bytes
unreviewed) accepted by the owner; F6 deferred. Ledger sha256 `e479adb42efb720b5468c3e3e8a59173827b17bf21610b071241604097ade6e8`. No review
round has read ba9cb3e8 or later.

## Boundary -- what this close did NOT establish

- No hosted run: the commits job runs the merge base's `check.py`, so the
  change is proven only by local and beast-3 runs until it is on main.
- Native progress: no phase-1 approval receipt; `attest-close` and
  `milestone close` were not run.
- Usage capture was waived for phase 1; the hook readiness exception covered
  phase 1 only. Every branch commit was made with the hook skipped on the
  owner's per-commit approval (IF-6).
- Repository variables on fork pull requests are unverified (F6).
- The reopen bytes carry no independent review opinion.

## Open questions -- sweep

| Question | Source | Disposition |
|---|---|---|
| Q-1 Coded-By trailers | 002-phase-1.md | Closed: trailers added; `coders_tool.py check --base cedf1800` 0 refused after the reopen rewrite. |
| Q-2 generate the examples template from the reference | 002-phase-1.md | Carried. Owner: maintainer. Target: next milestone touching delivered templates. |
| Q-3 review the repaired bytes | 002-phase-1.md, 003-phase-1-reopen.md | Closed: owner accepted them unreviewed ("accept and go for closing"). |
| Q-4 the unnamed parity failure | 003-phase-1-reopen.md | Closed: test_parity_pool_overlaps_and_validates_in_canonical_order[None], fails on origin/main too. |
| Q-5 repository variables on fork pull requests | 003-phase-1-reopen.md, close-r1 F6 | Carried. Owner: maintainer. Target: a fork-PR probe workflow. |
| The planned approval-sources question | plan dvt-close | Closed: notes/close-gates.md answer row. |
| Growing excluded folders (#235) | plan §7, §10 | Carried. Owner: maintainer. Target: successor milestone. |
| Plugin version 0.2.96 also used by PR 232 | 002-phase-1.md | Residual. Owner: maintainer. Whichever lands second bumps. |
| Approval must list 529b3574…, a5c168aa…, e2964318…, 61d7fc4c… | 003-phase-1-reopen.md | Residual. Owner: maintainer sets the variable and clone approval before the PR's commits job. |
| No native approval receipt | 002-phase-1.md | Residual, accepted with the close. |
| Plan repairs (index, dvt-mvp, --scope-from-index) | close-r1 F3, F4 | Closed: plan §10 close repair, under this ruling. |

## Refuted premises

- IF-1, IF-2 (002-phase-1.md); IF-7 (003-phase-1-reopen.md). The planned
  `index` selection `-k ambiguous_scope` selected no test (repaired).

## Refactoring review

No refactor was deferred: phase 1 recorded none needed, and the reopen removed
the one it had added (`run_command`).
