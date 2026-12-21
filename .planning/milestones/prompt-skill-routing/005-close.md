---
milestone: prompt-skill-routing
station: "close"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: close
date: 2026-12-20
protocol: "lean, without the native close checker or attestation (notes/auto-intake.md, owner rulings of 2026-12-20)"
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger (beast-3)"
    exit: 0
    output: "1 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py (beast-3)"
    exit: 0
    output: "62 passed in 43.82s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k 'skill_observer or delivered_and_installed' (beast-3)"
    exit: 0
    output: "8 passed, 390 deselected"
  - command: "bash devtools/ci_local.sh parity (beast-3)"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=0488c3469ddf169390dcd66e9ac0b4eb3fddbd7ef8b0395bb44ce31fd49a04d6"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 596696d352dc69d54ab8174e481869fa4bf6bf97 (beast-3)"
    exit: 0
    output: "No output."
  - command: "components_index.py changed --base 4ebaa98b --strict"
    exit: 0
    output: "13 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "reach_gate.py phase --target origin/main --state notes/phase-1-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 25 obligations, 0 missing"
  - command: "local link check over the 37 changed .md and .html files (relative links resolve)"
    exit: 0
    output: "37 files, 0 broken"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 1
    output: "at eb701fa9: component index exited 1 on 47 commits: 41 ambiguous_scope (every commit that changes scope.json, issue 239), 6 stale_proof (index proofs refreshed by later commits; the close commit refreshes the proof for eb701fa9); regex review, component search and cumulative reachability exited 0"
  - command: "claude -p live check of the directive (rehearsal clone; evidence/close/)"
    exit: 0
    output: "quoted and unquoted allow rules: 5 turns, all unrouted; Claude Code refused the declare command in both forms"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k directive (prompt.py at 4ebaa98b in all three copies, beast-3)"
    exit: 1
    output: "2 failed, 4 passed, 56 deselected in 16.48s"
  - command: "claude -p live check after the F2 fix, allow rule Bash(.devtools/bin/dvt-python .devtools/workflow-routing/prompt.py:*) (evidence/close/report-launcher.txt)"
    exit: 0
    output: "routed (components) / routed (continue:components) / routed (continue:components); no declare command refused"
---

# Close: prompt-skill-routing

Issue 233 asked that every prompt be routed through the right dvt skill,
follow-ups and read-only questions included. The milestone delivers the
turn-route journal and report (phase 1), the Codex adapter and routing
policy (phase 2) and a live rehearsal in both harnesses (phase 3). In
Claude Code with sync delivery, a live session routed a /components
question, a short reply and a follow-up under one allow rule for the synced
launcher (F2, fixed at eb701fa9). In Codex the default sandbox stops the
declaration, so every turn reports unrouted (residual).

## Phase records

| Record | SHA-256 |
|---|---|
| [001-plan.md](001-plan.md) | c80080f1181b6edab49e65b3ee87419d4dd2c67f13c931be192d1d3aab6614c8 |
| [002-phase-1.md](002-phase-1.md) | 7f7264e472e480702b45141bcd154ace9de3087c2ac21cfa08dfcc42a4fe5a3c |
| [003-phase-2.md](003-phase-2.md) | 96d7a829f96da3111039cfd60ec4b3a5dd08cb74552688b5f4ce1000e4347d0c |
| [004-phase-3.md](004-phase-3.md) | 5064fe0fce8d047e1e75ba5e75215be4020ed1f5453df29dcc856d136eed8883 |

Plan, as amended at this close: `notes/prompt-skill-routing-plan.md`,
SHA-256 83913bfdfe89a0fb86050b6356060ff6eb7c26cfa4beb8b0d8ed41b068276265.
The amendment rewrites the §9 row for O8, O9 and C1 to the owner's
four-scenario, no-grader rehearsal and keeps the prior wording.

## Close review

One round, [close-r1](notes/reviews/close-r1/review.md) (SHA-256
d8768e694b7060ec96e2f97ac4bcef37f0d17c1a3f949adbb6bcd2a6fe95b69b), Claude Code
in print mode at 8da45d41: CHANGES_REQUESTED, 12 findings. The reviewer noted
it runs in the same tool as the driver. Ledger:
[FINDINGS.md](notes/reviews/close-r1/FINDINGS.md).

| Finding | Disposition |
|---|---|
| F1 plan amended without ruling | fixed: falls under this close ruling |
| F2 shipped directive never ran live | fixed at eb701fa9: the directive names .devtools/bin/dvt-python; live, 3 turns routed |
| F3 Codex routing not shown | deferred: residual below |
| F4 C1 has no check | deferred: residual below |
| F5 Codex skills.read gives mismatch | fixed at 4ebaa98b |
| F6 missed later receipt invisible | deferred: residual |
| F7 Claude read-only with Bash gives mismatch | deferred: residual |
| F8 verdicts undocumented, O10 checks not run | fixed at 4ebaa98b; checks above |
| F9 live evidence not kept | fixed: evidence/phase-3/ |
| F10 continuation after a short reply | first half fixed at 4ebaa98b; second half residual |
| F11 phase-1-r2 ledger open | fixed |
| F12 corrupt journal line stops tokens | deferred: residual |

The repaired bytes at 4ebaa98b and eb701fa9 have no second review round, by the owner's
one-round rule.

## Question sweep

| Question | Source | Disposition |
|---|---|---|
| Can Codex observe skill use on the supported version, or is it unobservable? | plan dvt-close | Answered, partly: a repo skill read with cat is observed (phase 3, Codex run 1 used=components); a plugin skill through skills.read is unobservable, now reported so (F5). |
| Did any live turn act before declaring a route, or repeat completed work? | plan dvt-close | Answered: no Claude turn ran a non-read tool before declaring (evidence/phase-3 report-run2, no late-route); no scenario repeated a test, though none ran one. Codex cannot be judged, as Bash before a declaration is not classed. |
| cost-source | 002 | Answered in 002 and 004: product code was about 560 lines of 1284; the rest tests and pins. |
| refactor-tool-name-rule, refactor-sync-name-check, refactor-prompt-size | 002 | Deferred by the owner's ruling of 2026-12-20. Owner: maintainer. Target: a later milestone. |
| R6 bound the journal | 002 | Deferred by the owner's ruling. Owner: maintainer. Target: a later milestone. |
| codex-skills-read, codex-session-env, explicit-without-tool | 003 | Answered in 004. |
| claude-prompt-expansion (F1b, F1c) | 004 | Deferred. Owner: maintainer. Target: follow-up issue. |
| per-harness-skills (F1d) | 004 | Deferred. Owner: maintainer. Target: follow-up issue. |
| codex-plugin-skill-read | 004 | Answered for the verdict (unobservable, F5); how Codex loads a plugin skill stays deferred. Owner: maintainer. Target: follow-up issue. |
| codex-declare-approval (F3) | 004 | Deferred. Owner: maintainer. Target: follow-up issue. |
| directive-allow-rule (F2, new) | this close | Answered: fixed at eb701fa9 for sync delivery; plugin delivery without the synced launcher keeps the quoted form (residual). |

## Residuals

- **Claude Code under plugin delivery (F2 remainder).** Without the synced
  launcher the directive keeps the quoted DVT_PYTHON form, which a prefix
  allow rule does not admit, so each declaration needs an approval.
- **Codex (F3).** The default workspace-write sandbox keeps .git read-only;
  every turn is unrouted unless the journal folder is made writable.
- **C1 (F4).** Installed-plugin slots were not rehearsed; the rehearsal used
  sync delivery.
- **F6, F7, F10 second half, F12** as the ledger describes.

## Refuted premises

- **Quoting the interpreter made the directive work in Claude Code.** The
  close live check refused both forms (evidence/close/).
- **Phase 3's routed Claude turns used the directive's command.** Its turn 1
  denial shows the model fell back to python3.

## Open questions

- The follow-up issues named in the sweep are not filed; filing needs the
  owner's approval.

## Boundary

Nothing is pushed and no pull request is open. Issue 233 is met for Claude
Code with sync delivery; Codex and plugin delivery are residuals, so whether
the pull request closes the issue is the owner's call.
