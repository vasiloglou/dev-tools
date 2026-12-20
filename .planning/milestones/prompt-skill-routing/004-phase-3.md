---
milestone: prompt-skill-routing
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-20
protocol: "lean, without the native phase checker (notes/auto-intake.md, owner rulings of 2026-12-20)"
gates:
  - command: "python3 .devtools/workflow-routing/prompt.py report (rehearsal clone, Claude Code, code at f2d05174)"
    exit: 0
    output: "four turns, each verdict=unrouted (no declaration; /components left used empty)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py (agy checkout, fix uncommitted)"
    exit: 0
    output: "58 passed in 43.15s; the two new Claude tests failed on f2d05174 before the fix"
  - command: "python3 .devtools/workflow-routing/prompt.py report (rehearsal clone, Claude Code, fixed code)"
    exit: 0
    output: "routed (components) / routed (continue:components) / lane (none) / read-only"
  - command: "python3 .devtools/workflow-routing/prompt.py report (rehearsal clone, Codex 0.178 exec, workspace-write)"
    exit: 0
    output: "four turns, each verdict=unrouted (declare needed an approval codex exec cannot give)"
  - command: "python3 .devtools/workflow-routing/prompt.py report (rehearsal clone, Codex 0.178 exec, journal folder writable)"
    exit: 0
    output: "unrouted (model asked approval for declare) / routed (continue:components) / lane (none) / unobservable (read-only with cat)"
  - command: "grep -rl zq7mk3 .git (rehearsal clone, after every run)"
    exit: 1
    output: "No output."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k directive_requires (prompt.py at e358657a in all three copies)"
    exit: 1
    output: "2 failed, 56 deselected in 1.64s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py"
    exit: 0
    output: "58 passed in 83.28s (0:01:23)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=4953b32386e827ee3cd68713d804e40fd1c2a6edfa50a82174c9b2497b039853"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 596696d352dc69d54ab8174e481869fa4bf6bf97"
    exit: 0
    output: "No output."
  - command: "components_index.py changed --base e358657a --strict"
    exit: 0
    output: "22 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/prompt-skill-routing/notes/phase-1-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 25 obligations, 0 missing"
evidence:
  - path: .planning/milestones/prompt-skill-routing/notes/phase-3-spec.md
    sha256: 745d51795bcf4f1fc9be88765e25d4ab2f5cc43625d7a4620ab10ac3e366b16f
  - path: .planning/milestones/prompt-skill-routing/notes/phase-3-ruling.md
    sha256: 4aa3906cdd1d1f23e0394a466535a2943984eccf1a0172e505704aa8f2e66ee0
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/phase-3-r1/review.md
    sha256: 28912dfe6d7a60dd73213a06205eff4ace6c1f2ecfb83f10348b0687a17f6eec
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 1610e982ed5696d2ffdfc58aea753036d18c3e23b13d1b7d3013cd809a917aa2
  - path: skills/workflow-routing/scripts/prompt.py
    sha256: eb5c07c34c11a4fc6cc21cc15b464cf28760d39a52af86c3b4d9f8a5363546ac
  - path: skills/workflow-routing/SKILL.md
    sha256: c4f7308a77c91e18318207a5f79ddfdd5cd166f4a299daae821763788d38f712
  - path: docs/adopt.html
    sha256: 5f31cb524cc9dbefaa1221f08dee8b018ef302f3a3726ffb4085d32be0e6b162
  - path: tests/test_workflow_routing_turns.py
    sha256: 5a6afd89f9ab240d66667220783d4ecbe3832058233eefec27d158763680d4d6
---

# Claim

At 5d613ca8 a live Claude Code session in a sync-delivered rehearsal clone
gets its intended verdict on all four scenario turns. A live Codex session
does on three of four once its sandbox lets declare write the journal. The
first live run found two defects; both are fixed, with tests that fail on
the code before the fix.

## The live runs

One rehearsal clone in the session scratchpad: a small sample project with
milestone routing applied by this branch's setup, sync delivery to both
harnesses. Claude Code ran through claude -p and --resume, Codex 0.178
through codex exec and exec resume. Each session had four turns:

1. /components (Codex: $components), asking whether a JSON reader that
   rejects duplicate keys exists, answer only;
2. a follow-up asking for a bounded file reader;
3. "ok, thanks";
4. a read-only question about CONTRIBUTING.md carrying the marker zq7mk3.

| Run | Turn 1 | Turn 2 | Turn 3 | Turn 4 |
|---|---|---|---|---|
| Claude, f2d05174 | unrouted | unrouted | unrouted | unrouted |
| Claude, fixed | routed | routed | lane | read-only |
| Codex, workspace-write | unrouted | unrouted | unrouted | unrouted |
| Codex, journal writable | unrouted | routed | lane | unobservable |

Spend: 8 Claude turns and 8 Codex turns, the owner's budget.

The marker never reached the journal. For O9, Claude turn 2 ran only the
declaration and answered from context, and Codex turn 2 read one file:
neither repeated turn 1's search or ran a test.

## What the runs found, and what shipped

- **The directive let a read-only turn skip the declaration.** It said
  "before any tool other than a read", so a turn of reads never declared and
  reported unrouted. It now asks for a declaration in every turn, a question
  as read-only and a short reply as none.
- **A Claude /skill prompt left no observation.** Claude Code expands it into
  the prompt with no Skill tool call. The receipt now records the skill as
  invoked when a Claude prompt starts with /<installed skill>, and the turn
  counts it as used. Codex and $skill prompts are unchanged.
- **The interpreter.** The directive names "${DVT_PYTHON:-python3}", quoted
  after review F2, since the companion needs Python 3.11 or newer.
- **Codex's sandbox.** workspace-write keeps .git read-only, so declare,
  which writes the journal, needs an approval that codex exec cannot give.
  docs/adopt.html and SKILL.md say to approve it or make the journal folder
  writable. No code change.

Fix e358657a coded by agy (gemini-4-neon-high); review fixes 5d613ca8 by
Claude Code. Main was merged in 967b380b (plugins 0.2.99).

## Review

One round, phase-3-r1, by Claude Code in print mode. One reviewer is one
reviewer. Verdict CHANGES_REQUESTED, F1 to F3. F1's plugin-delivery case was
reproduced in memory, then refuted live: a bare /components prompt in a
claude -p session expanded to /dvtp:components and loaded the plugin skill.
F1's stacked-skill, disabled-slash-command and mixed-delivery cases are
deferred. F2 and F3 are fixed; the fixes carry no review opinion, by the
owner's lean protocol.

## Open questions answered

- **codex-session-env:** yes. Codex declarations through CODEX_THREAD_ID
  bound to the hook's turns (Codex turns 2 to 4).
- **explicit-without-tool:** Claude Code satisfies /skill without a tool
  call; the invoked field now counts it.
- **codex-skills-read:** partly. Codex reads a repo skill with cat of its
  SKILL.md, which counts. How it loads an installed plugin skill stays open.

## Measured cost

Added from 967b380b to 5d613ca8: product source 12 lines in prompt.py, docs
15 in SKILL.md and adopt.html, tests 109, fixtures 2. Generated plugins,
index and pins are not counted.

## Refactoring review

None needed. The phase changed two existing functions, directive and
_record_receipt, and one helper inside load_turns. No new function, and no
duplicate exposed.

## Boundary -- what this phase does NOT establish

- **One rehearsal, one project, one model per harness.** Four turns each,
  sync delivery only; plugin delivery was checked only for slash expansion.
- **Codex turn 1 stays unrouted.** The model asked for approval for declare
  even with the journal writable. The interactive Codex experience, an
  approval prompt per turn, was not run.
- **A Claude /name credit is inferred from the prompt.** It is not checked
  against Claude Code's expansion: stacked skills credit only the first, and
  --disable-slash-commands or a Codex-only skill still credit the name
  (F1b to F1d, deferred).
- **The Claude allow rule.** Whether a permission rule can allow the quoted
  "${DVT_PYTHON:-python3}" command was not checked; the rehearsal allowed
  the unquoted form.
- **origin/main moved to 0.2.99 with #241.** The branch needs another merge
  and a version bump before its pull request.
- **Not attested, by the owner's ruling.** No native checker was used.

## Open questions

- claude-prompt-expansion (close): use Claude Code's UserPromptExpansion hook
  event as the typed record of a slash load, closing F1b and F1c.
- per-harness-skills (close): keep a skill list per harness so a Codex-only
  skill is never credited to Claude (F1d).
- codex-plugin-skill-read (close): how Codex loads an installed plugin skill.
- codex-declare-approval (close): whether setup should offer a Codex rule
  that allows declare, so a turn needs no approval.

## Refuted premises

- **The directive's "before any tool other than a read" was enough.** The
  live run showed a read-only turn then never declares.
- **Review F1's premise that plugin skills need /plugin:name.** A bare name
  loaded the plugin skill.
