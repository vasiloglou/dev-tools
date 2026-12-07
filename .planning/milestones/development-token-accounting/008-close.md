---
milestone: development-token-accounting
station: documentation-close
skill: process-milestone
scope: close
date: 2026-12-06
gates:
  - command: 'python3.12 /private/tmp/devtools-verify-token-docs.py'
    exit: 0
  - command: 'node /private/tmp/devtools-check-token-page.mjs docs/token-accounting.html'
    exit: 0
  - command: 'uv run --offline --no-project --python /opt/homebrew/bin/python3.12 --with pytest python -m pytest tests/test_usage_reporting.py tests/test_disk_cleanup.py -k "UsageReportTest or test_t82 or test_t83" -q -p no:cacheprovider'
    exit: 0
  - command: 'python3.12 devtools/build_plugins.py --check'
    exit: 0
  - command: 'python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict'
    exit: 0
  - command: 'python3.12 skills/commit-checks/scripts/check.py --staged'
    exit: 0
  - command: 'installed coders_tool.py check --base 263f6fd --pending <documentation close commit message>'
    exit: 0
evidence:
  - path: docs/token-accounting.html
    sha256: 5b80c8b54f31d86b0e7d7edf66064376ea51acfb8dab6ef4a290497c8e7b1a4b
  - path: docs/index.html
    sha256: 4445f61c501aa6b2f45d28d99062e30eeea8eb2874afd210063ac0486c24e6fa
  - path: docs/coders.html
    sha256: 10fd32e59b8bd38e93f819e063c00f3c5081265b6d6ae0aff39f9863b48b97b5
  - path: .planning/milestones/development-token-accounting/007-close.md
    sha256: 8e08c3f9f36e7966d993af42614fbaf9b5bc2cd9730c3d17d04b0de9d4ff65a5
  - path: .planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.json
    sha256: e49621b38765a73bc25c454b017fb14499986371de94b58ef439d9a76dfed4fe
  - path: .planning/milestones/development-token-accounting/notes/phase-4-report-evidence.json
    sha256: 68cdc6d3cb416ab0049167b76a050adf75f20490265868c7a8dcad3b58c58b53
---

# Claim

The [GitHub Pages overview](../../../docs/token-accounting.html) explains how a maintainer imports, captures and replays token usage. Its examples reproduce the saved historical aggregate and the synthetic report. The four implementation phases and the original close decision are recorded in [007-close.md](007-close.md).

## Gate output (verbatim excerpts)

    Local documentation links and anchors verified
    All five published example rows match CLI fixture replay
    Published bounded historical counts match the retained aggregate
    Published command options match each installed entry point
    desktop 1440px: shared stylesheet loaded, one main heading, no page overflow
    mobile 390px: shared stylesheet loaded, one main heading, no page overflow
    9 passed, 141 deselected in 17.12s

## Authorship and review scope

The owner requested the page from Claude Fable 5.2. The Claude Code response reported `claude-fable-5-2` for the draft. The draft HTML had SHA-256 `5e225c2c0b869a6e2e1edf3ae42f10652e80343c9549530cea7c5942b238bc6a`. Codex checked the figures and made small factual edits to the explanations of unassigned usage, pricing eligibility and the installed command examples. The original milestone close reviews apply to their recorded inputs. The earlier review helper status exits 1 for changed inputs. This page has local verification and carries its author attribution.

## Boundary and question sweep

The page extends the published documentation surface. It uses a bounded historical aggregate and a separate synthetic rate scenario. Historical pricing, native adapter limits and previously recorded residuals remain accounted for in the [original question sweep](notes/close-question-sweep.md).

The original main workflow's two Linux jobs exited 0. The macOS job and retry reproduced a test-fixture race. The repair reached main via [PR #95](https://github.com/vasiloglou/dev-tools/pull/95) at `263f6fd`. With that fixture repair, the full local macOS Python 3.14 suite recorded 1,270 passed and 3 skipped. This documentation follow-up receives the normal PR gates. The hosted close matrix and GitHub Pages publication run when the record reaches main.

## Owner direction

The owner requested Fable-authored documentation followed by closure and authorized a draft PR for this follow-up. Four implementation phases remain closed. The numbered record and the page are ready for that draft.
