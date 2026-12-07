---
milestone: development-token-accounting
station: phase-2
skill: process-phase
scope: phase-2
date: 2026-12-06
gates:
  - command: 'python3.12 -m unittest discover -s tests -p test_usage_accounting.py -v'
    exit: 0
  - command: 'uv run --offline --no-project --python /opt/homebrew/bin/python3.12 --with pytest python -m pytest tests/test_usage_accounting.py tests/test_plugins.py tests/test_release_plugins.py tests/test_own_index.py -q'
    exit: 0
  - command: 'python3.12 devtools/build_plugins.py --check'
    exit: 0
  - command: 'python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict'
    exit: 0
  - command: 'python3.12 skills/commit-checks/scripts/check.py --staged'
    exit: 0
  - command: 'installed reach_gate.py phase --target origin/main --state .planning/milestones/development-token-accounting/notes/phase-2-reach-start.json'
    exit: 0
  - command: 'installed coders_tool.py check --base 8db9645 --pending /private/tmp/devtools-accounting-phase2-message.k1IAtS'
    exit: 0
evidence:
  - path: skills/coders/scripts/usage_accounting.py
    sha256: 34b02446733e8c46ca283371443a516b3ac80de143e5a8313cfa1f35f0a84c63
  - path: tests/test_usage_accounting.py
    sha256: d98a848519289b9cdbd7b52a5e63f3d6d95ec2d799ba5439df1c6cc334b533a5
  - path: devtools/PLUGIN_VERSION
    sha256: f9053f799affbb63b8aee3aae069e12943ea1e19d0d952a4449eea43c56ec94b
  - path: .planning/milestones/development-token-accounting/notes/phase-2-spec.md
    sha256: de33985c09fccce32b19eebbb5ced51a8d62462094ebbab4fa294dc4de4fe7ed
  - path: .planning/milestones/development-token-accounting/notes/phase-2-gate.md
    sha256: 7b69dedd7637cfbbe58e8d6e9265c5e77be90ee0b13268d44d901c8ff7719943
  - path: .planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.json
    sha256: e49621b38765a73bc25c454b017fb14499986371de94b58ef439d9a76dfed4fe
  - path: .planning/milestones/development-token-accounting/notes/reviews/phase-2-r1/review.md
    sha256: f62e8e0a88d0afa515b807fd0351be9ed0658a1ae8f0e6d8d237fca5f5931a54
  - path: .planning/milestones/development-token-accounting/notes/reviews/phase-2-r2/review.md
    sha256: e23cf192d87282455b9c2eb6da1d3e835eb9655c981ad1dcf3622363f73b8256
---

# Claim

C2 established bounded historical normalization and a replayable, coverage-labeled dev-tools subtotal.

## Gate output (verbatim)

    Historical holdout: 905 observations, exact replay, scoped totals unchanged
    52 passed in 30.59s

The initial corpus exited 1 because the importer was absent. Ten focused fixture cases now exit 0. The post-review deleted-cwd and routed-model cases each exited 1 before repair. Both plugin copies compare byte-for-byte with the source. The build, strict component, staged, reachability and pending coder gates exited 0. The full matrix stays on the close cadence.

The [holdout report](notes/phase-2-historical-holdout.md) documents the December 6 UTC interval, local machine and source classes. Its aggregate pins the private normalized snapshot by SHA-256. Repeating the import over the same raw inputs and review inventory produced byte-identical output and preserved the private snapshot.

## Independent review

One reviewer is one reviewer. Claude Code Opus returned CHANGES_REQUESTED in [round 1](notes/reviews/phase-2-r1/review.md) and [round 2](notes/reviews/phase-2-r2/review.md). The round-1 ledger dispositions cover the five reproduced findings. Round 2 verified all packet digests and eight tests, then found two neighboring defects. The final source changes have no independent review opinion. New failing-then-green regression cases verify both repairs. The authorized two-round budget is exhausted. The review packet selected the product source, synthetic corpus, public documentation and sanitized milestone material. Generated copies and private pilot reproduction were verified at the operator gates.

| Round | Seat | Findings | Self-inflicted findings | Blocking | Verdict |
|---|---|---:|---:|---:|---|
| 1 | Claude Code Opus | 5 | n/a | 3 | CHANGES_REQUESTED |
| 2 | Claude Code Opus | 2 | 2 of 2 | 1 | CHANGES_REQUESTED |

## Boundary

The importer supports the pinned source versions and reports additional evidence as unsupported. Claude transcript output is unknown in this adapter, and actual review usage joins remain unmeasured. Historical worktree mapping is demonstrated with separate synthetic repositories. The dev-tools machine holdout remains partial. No tagged release results from the local 0.1.55 build.

## Open questions

- Phase 3 owns live phase, role, model and review bindings and overlap with historical records.
- Phase 4 owns the public replay CLI, rollups and dated pricing.
- Close reviews the residual effect of nonstandard Claude history folder encodings and native Codex changes to cwd after session start.

## Refactoring review

No additional refactor needed in existing product modules. The new importer localizes worktree scope, source adapters, reconciliation, snapshots and report construction. It reuses native Git and the existing review metadata contract while the coders line-attribution tool stays on its established path.
