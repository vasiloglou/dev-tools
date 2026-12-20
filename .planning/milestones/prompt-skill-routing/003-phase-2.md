---
milestone: prompt-skill-routing
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-20
protocol: "lean, without the native phase checker (notes/auto-intake.md, owner rulings of 2026-12-20)"
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k p2_r1"
    exit: 1
    output: "5 failed, 1 passed, 48 deselected in 9.01s (pre-fix code at f58dad6c, new tests)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py"
    exit: 0
    output: "54 passed in 37.35s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q -n 6 tests/test_workflow_routing_setup.py tests/test_workflow_routing_guard.py tests/test_workflow_routing_hooks.py"
    exit: 0
    output: "701 passed in 104.92s (0:01:44)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 596696d352dc69d54ab8174e481869fa4bf6bf97"
    exit: 0
    output: "No output."
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=ddefa7ffd2389f3d34fee01c706983560e9f8c058740c9472de8504cf63cfa52"
  - command: "components_index.py changed --base f58dad6c --strict"
    exit: 0
    output: "15 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/prompt-skill-routing/notes/phase-1-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 25 obligations, 0 missing"
evidence:
  - path: .planning/milestones/prompt-skill-routing/notes/phase-2-spec.md
    sha256: 0169ee438442d33f087baed72ffef961cd4b333a0a303c9271224460653db9b6
  - path: .planning/milestones/prompt-skill-routing/notes/phase-2-ruling.md
    sha256: b371b85bb4162a732622cf501a60b3e8b5b4ba8b86e37880a3928f0f196edc7f
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/phase-2-r1/review.md
    sha256: 0aa4880521c1b6d4e6d4ee7af847f63cc6335173682c73801557e097f4c50d8c
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 904385d73f2582a3b838da7bfab71d4974913c7cdc03942121bedd2671908564
  - path: skills/workflow-routing/scripts/prompt.py
    sha256: 659d74fd5f3d7c97824b28caedecf93dc4fd8b50267805317581ffb019fb6f98
  - path: skills/workflow-routing/scripts/hook_setup.py
    sha256: 7e556b89d3eac17ebab2a63e4c6ba5ad59c792d88595057e14c73ccb8f60fef1
  - path: tests/test_workflow_routing_turns.py
    sha256: 9953d8318d30b0f5713f84ac353dc31a4703bd39b2d8a2b0cbadd58e1fbbc318
---

# Claim

At c3862bd5 the Codex adapter and the routing policy of the phase 2 spec
are in both plugins. On beast-3 every phase 2 test and the end-of-phase
regression exited 0, as did the build check, parity, the strict component
check and reachability.

## What shipped

- **Codex observer.** Setup registers PostToolUse and Stop for Codex and
  writes skills.json for every routed harness. Doctor checks the Codex
  observer.
- **Codex skill use.** A skill counts as used only when a reader command
  (cat, head, tail, sed, nl, less, more, bat) reads an existing installed
  SKILL.md, found through shell punctuation, cd and one nested shell. The
  journal keeps the skill name, never the command.
- **Codex verdicts.** A read-only or clarify turn with other shell commands
  reports unobservable. Shell commands before the declaration also report
  unobservable rather than a pass. skills.read is journaled as other.
- **Explicit requests.** A prompt starting with /skill or $skill (bare,
  dvtm: or dvtp:) binds the turn to that installed skill. The prompt text is
  never stored.
- **Directive.** It names the previous turn's skill as continue:skill, the
  gate, and "Routing grants no approval", within the 2 KiB budget.
- **declare.** The session variable is chosen by the turn's harness:
  CLAUDE_CODE_SESSION_ID or CODEX_THREAD_ID.
- **Supporting changes.** SKILL.md, docs/adopt.html, plugins 0.2.97, the
  parity catalog (Codex observer hooks) and six phase 1 tests that assumed
  Codex had no observer.

Implementation f58dad6c and review fixes c3862bd5, coded by agy
(gemini-4-neon-high). Claude Code was the driver.

## Review

One round, phase-2-r1, by Claude Code in print mode. One reviewer is one
reviewer. Verdict CHANGES_REQUESTED with F1 to F6: three blocking, one
hardening, two completeness. All six were fixed under the delegated ruling,
each with a regression test. Five of the tests were red before the fix; F5
restores a control. The fixes carry no review opinion, by the owner's lean
protocol.

The fixes amend spec sections 5A, 5B and 5E without changing scope, paths or
requirements. Dated note 2026-12-20: skill use requires a reader command on
an existing installed file; Codex Bash before the declaration gives
unobservable; the session variable follows the harness.

## Measured cost

Estimate: source 120-220 and tests 150-300. Added from 2812dfd3 to c3862bd5:
- product source: 160 lines in prompt.py, hook_setup.py and setup.py, plus 4
  in the parity runner;
- tests: 630;
- fixtures: 4;
- generated plugins and index: 936.

Tests ran over the estimate, because the review fixes needed real installed
skill files in the fixtures.

## Refactoring review

None needed beyond the deferrals. The phase changed only the existing
observer, verdict, receipt and setup functions, and added one helper,
_codex_skill_command, with a single caller. The deferred refactors keep
their target milestone (auto-intake.md).

## Boundary -- what this phase does NOT establish

- **No live Claude Code or Codex routing turn.** Every verdict comes from
  synthetic events. The payload shapes come from one Codex 0.178 probe
  (premises codex-posttooluse and codex-skill-read).
- **codex-session-env is an assumption.** That CODEX_THREAD_ID equals the
  hook session_id has not been observed.
- **Plugin skills read through skills.read are recorded as other,** so such
  a turn cannot reach routed. Phase 3 observes this.
- **An explicitly requested skill loaded without a tool call reports
  mismatch.** Whether harnesses do that is a phase 3 question.
- **R6 and the three refactors are deferred.**
- **Not attested, by the owner's ruling.** No native checker was used.

## Open questions

- codex-skills-read (phase 3): how Codex loads an installed plugin skill.
- codex-session-env (phase 3): whether CODEX_THREAD_ID matches the hook
  session_id.
- explicit-without-tool (phase 3): the verdict for an explicit request the
  harness satisfies without a tool call.

## Refuted premises

- **Spec section 5A's rule refuted by review F2.** The rule was that any
  token ending in name/SKILL.md counts as a read; a mention or a write
  matched it too.
