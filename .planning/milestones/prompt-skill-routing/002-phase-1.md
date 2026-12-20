---
milestone: prompt-skill-routing
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-20
gates:
  - command: "bash devtools/ci_local.sh parity"
    exit: 1
    output: "plugin parity: dvtp/skills/workflow-routing/SKILL.md: unreviewed content"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger"
    exit: 0
    output: "1 passed in 1.81s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k \"turn_route_ledger or verdict_table or declare_refusals\""
    exit: 0
    output: "21 passed, 12 deselected in 13.85s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k \"holds_no_prompt or observer_latency\""
    exit: 0
    output: "2 passed, 31 deselected in 5.57s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k \"no_journal or not_opted_in\""
    exit: 0
    output: "2 passed, 31 deselected in 1.00s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k skill_observer"
    exit: 0
    output: "6 passed, 386 deselected in 5.47s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 596696d352dc69d54ab8174e481869fa4bf6bf97"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k r1_"
    exit: 0
    output: "8 passed, 25 deselected in 5.43s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py"
    exit: 0
    output: "33 passed in 25.50s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q -n 4 tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_consumer_startup.py tests/test_plugin_parity.py"
    exit: 1
    output: "2 failed, 1150 passed in 1845.37s (0:30:45)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/components_index.py\" changed --base 596696d352dc69d54ab8174e481869fa4bf6bf97 --strict"
    exit: 0
    output: "changed against 596696d352dc69d54ab8174e481869fa4bf6bf97 (596696d): 56 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/prompt-skill-routing/notes/phase-1-REACH-START.json --summary"
    exit: 0
    output: "enforced local: 26 obligations, 0 missing"
  - command: "python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 1
    output: "component index exited 1"
  - command: "python skills/commit-checks/scripts/check.py --range d2a6e2d2..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k r2_"
    exit: 1
    output: "2 failed, 1 passed, 33 deselected in 1.76s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py"
    exit: 0
    output: "36 passed in 28.72s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q -n 4 tests/test_workflow_routing_setup.py tests/test_workflow_routing_guard.py"
    exit: 0
    output: "487 passed in 155.10s (0:02:35)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 596696d352dc69d54ab8174e481869fa4bf6bf97"
    exit: 0
    output: "No output."
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=374c7d00453997b3a79e22a3c6201034f4daa2f488fc4c165bb128fdf2142ad8"
evidence:
  - path: skills/workflow-routing/scripts/prompt.py
    sha256: 97f2005e4c34c64fb49edaa7a7f7929d337435cf7fd0b1a781234772e85dc4cf
  - path: skills/workflow-routing/scripts/hook_setup.py
    sha256: 68156385b189d4567641810fa8ee0a36128ee3eb65a5571c023e79ad2f327ffa
  - path: skills/workflow-routing/scripts/setup.py
    sha256: 05bfa03712c0ea5dc5930bac13cc9b822afb59ed4c574febe8e6882947e49ae9
  - path: skills/workflow-routing/SKILL.md
    sha256: 96e5459640a776069c43dd87f846a01d29fdb206b1e47b9c916bddfe4e51fb2a
  - path: docs/adopt.html
    sha256: 1b138ad106cb3860c2a4df54e7ad7eaea3c7c8503926a10ad33f2be566924bbc
  - path: tests/test_workflow_routing_turns.py
    sha256: 6103730feffbd9905857c0908d4075281bee3a3c7878d4c4df368720f7e80587
  - path: tests/test_workflow_routing_setup.py
    sha256: a1042ae85ae26f7075949a2674c0a307255623066e51015c95c99b2f2cd3c75c
  - path: tests/test_consumer_startup.py
    sha256: 73076de882c375295ca77dc4e7520d7f482a15af419c9ff1191f283c402b8210
  - path: devtools/plugin_parity.py
    sha256: 1476f29fbb52fbfadf36a460865835dbc03f790b4a5ab869636859c721d719f1
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: b75dc7b5bb33f27c493a8ab87a997765005dd629f7de77f509b6acdc7dccf08f
  - path: .devtools/reach-evidence.json
    sha256: a83c0b8982bb34ac3ffb575bb728620db6f59111ee00b474481382a0bc16bc71
  - path: .planning/milestones/prompt-skill-routing/notes/phase-1-spec.md
    sha256: 5409b217de75a9ed6fffc9d093bd14f8b80076244a3eebd39b417efbe02668a8
  - path: .planning/milestones/prompt-skill-routing/notes/phase-1-ruling.md
    sha256: 8ed35e24ce468ac498479aed3d5c5697f242768b6c94b7265058df1603bce99b
  - path: .planning/milestones/prompt-skill-routing/notes/phase-1-approval.json
    sha256: ae56d93a01afd8bb26507b46e85169ad48ecd394b0c7440e7918934b1f79b726
  - path: .planning/milestones/prompt-skill-routing/notes/phase-1-progress.json
    sha256: fb45e676e9755ff27632c0750de6f0527c867c2cc9b42c3ebb7b7247a7b7b2f3
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/review.md
    sha256: 61fd6a945374714f7ce5b720a4f60d8c37248d6da092bb180da826e382336c08
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: bc67bd3543d30ca6943040d2bfa0b4951bc862fe1ef96982f5810b131dae2090
  - path: .planning/milestones/prompt-skill-routing/notes/phase-1-REACH-START.json
    sha256: 21b585c8fdf25a3aa4357ccc82229d99ef9546d37a8b32785afeda13048deb8e
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r2/review.md
    sha256: d79e5c01bb35712deff5b2e62c832e2b6ba772a43527edf94054cab2152b493c
  - path: .planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: befae8a85ab31754f32016ef3d6c338d68fc175800b90f39bd3f0df005362a7d
  - path: .planning/milestones/prompt-skill-routing/notes/auto-intake.md
    sha256: fa5441fb556a9515304576a52bc2e3a5d45f00231d7095f0cfc04a52b9c84a0f
---

# Claim

At 6389d14f every requirement command of the approved phase 1 spec (O1,
VERDICTS, PRIVACY, DELIVERY, SETUP, PACKAGE) exited 0 on beast-3, and so did
the slow installed-parity run, the strict component check against 596696d3
and reach_gate.py phase (26 obligations, 0 missing). After review round
phase-1-r2, at edced280, the whole turns file (36 passed), the setup and
guard files (487 passed), the build check and the parity run exited 0 again,
and reach_gate.py phase exited 0 with 26 obligations, 0 missing.
check.py --range origin/main..HEAD exited 1; see the gate output and the
boundary. The phase is not attested: see the boundary.

## What shipped

- skills/workflow-routing/scripts/prompt.py: the turn-route ledger for Claude
  Code. UserPromptSubmit issues a turn token where the observer is bound;
  prompt.py declare binds one route per token (session-checked through
  CLAUDE_CODE_SESSION_ID, plugin-qualified names accepted, bare name
  recorded); the PostToolUse and Stop observer records tool order and Skill
  use with names limited to the installed vocabulary; verdict owns the verdict
  table and its precedence; prompt.py report prints it, and with no journal
  prints "no journal for this worktree". The journal holds tokens, hashes and
  tool names only, under the Git common directory, compacted to the last 1,000
  receipts per worktree.
- skills/workflow-routing/scripts/hook_setup.py and setup.py: the Claude
  observer groups bound to the companion digest; skills.json written only
  when Claude is routed, from the plugin's skills or, under sync, the skills
  the sync receipt delivered, names checked against the tool-name characters
  and bound by skills_sha256 in the receipt; doctor reports a missing or
  tampered observer.
- SKILL.md, docs/adopt.html: the observer, declare, report and doctor.
- Installed parity: catalog digests for both SKILL.md copies, the runner's
  Claude expectations, and the runner and catalog pins (finding F4).
- Plugins 0.2.96, rebuilt for dvtm and dvtp.

Design decisions that survived: D3 reading (b), all route code in prompt.py
(finding F1); D7 as amended, agy (gemini-4-neon-high) the coder in rounds 1-7,
Claude Code the driver and supervisor; review round phase-1-r1 by Claude Code
in print mode.

## Gate output (verbatim)

    $ bash devtools/ci_local.sh parity
    plugin parity: dvtp/skills/workflow-routing/SKILL.md: unreviewed content
    exit 1

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py::test_turn_route_ledger
    1 passed in 1.81s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k "turn_route_ledger or verdict_table or declare_refusals"
    21 passed, 12 deselected in 13.85s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k "holds_no_prompt or observer_latency"
    2 passed, 31 deselected in 5.57s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k "no_journal or not_opted_in"
    2 passed, 31 deselected in 1.00s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k skill_observer
    6 passed, 386 deselected in 5.47s
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 596696d352dc69d54ab8174e481869fa4bf6bf97
    No output.
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py -k r1_
    8 passed, 25 deselected in 5.43s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_turns.py
    33 passed in 25.50s
    exit 0

    $ uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -q -n 4 tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_consumer_startup.py tests/test_plugin_parity.py
    2 failed, 1150 passed in 1845.37s (0:30:45)
    exit 1

    $ "$P/bin/dvt-python" "$P/skills/components/scripts/components_index.py" changed --base 596696d352dc69d54ab8174e481869fa4bf6bf97 --strict
    changed against 596696d352dc69d54ab8174e481869fa4bf6bf97 (596696d): 56 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

    $ "$P/bin/dvt-python" "$P/skills/commit-checks/scripts/reach_gate.py" phase --target origin/main --state .planning/milestones/prompt-skill-routing/notes/phase-1-REACH-START.json --summary
    enforced local: 26 obligations, 0 missing
    exit 0

    $ python skills/commit-checks/scripts/check.py --range origin/main..HEAD
    component index exited 1
    exit 1

    $ python skills/commit-checks/scripts/check.py --range d2a6e2d2..HEAD
    component search exited 0
    exit 0

    Segmented replay of check.py --range origin/main..HEAD, each segment with
    the approved scope digest of its own scope.json bytes:
    range origin/main..e96934a6^ scope=529b3574ed09 exit 0 checked=12 nonzero=0
    range e96934a6^..87f0c6c5^ scope=997a6fa2c81d exit 1 checked=1 nonzero=1
    range 87f0c6c5^..23aea64c^ scope=ff99caf0e628 exit 1 checked=5 nonzero=1
    range 23aea64c^..a473fea6^ scope=5664937905ce exit 1 checked=6 nonzero=2
    range a473fea6^..d2a6e2d2^ scope=0d1c7035ce1c exit 1 checked=1 nonzero=2
    range d2a6e2d2^..HEAD scope=5dfdae6e6af8 exit 1 checked=3 nonzero=1
    Each nonzero is the component index at a commit that changed scope.json
    (e96934a6, 87f0c6c5, 23aea64c, a473fea6, d2a6e2d2) or cumulative
    reachability at a segment head before the evidence rows were written.

    The two IMPACT failures, both red at base 596696d3 (verified there):
    tests/test_consumer_startup.py::test_t6_silence_never_arms_a_governed_turn
    tests/test_plugin_parity.py::test_parity_pool_overlaps_and_validates_in_canonical_order[None]


## Measured cost

base 961267c8155ffa496ebe28929df2ec8e14374949, candidate d9cd3cbfa0a5c613326c4f20e62c0ddfaa76ae53 (6389d14f adds tests only);
original_sha256 803a5bb3ba94d0ca0090e3b2d64b8395c4198703299bdaf8ae9d14f56c863eea,
estimate_sha256 bbbc958d81dd42532020cf1c72fcb1fb81739d37a68d496136bf66ab5713b3e3
(approvals at 523453cd and fee0a39f, same estimates).

| Category | Estimate | Added | Ratio |
| --- | --- | --- | --- |
| source | 380-620 | 1284 | 2.07 |
| tests | 350-650 | 589 | 0.91 |
| fixtures | 0-60 | 2 | 0.03 |
| generated | 800-1500 | 1144 | 0.76 |

Planning folder additions are reported separately by the reader (the review
round's diff.patch alone is 3,442 lines). No unknown paths.

## Refactoring review

None executed in this phase, argued from what it touched. The phase added
one module's worth of behaviour to prompt.py and hook_setup.py and changed no
other component's structure; round 6 removed the two Boolean helpers round 5
had added, so no second copy of a decision ships. Three structural costs the
work exposed are deferred, each with a target, in the open questions:

- The tool-name character rule is stated twice, in prompt.py sanitize_tool
  and inline in hook_setup.delivery_skills. setup must not import the
  delivered companion, whose bytes the adopter holds, so sharing it needs a
  home both trust sides read.
- delivery_skills checks a sync name twice, at the receipt row and again in
  the final loop.
- prompt.py is now 1,493 lines, holding the harness hooks and the declare and
  report CLI, because the adopter index exempts only the verified prompt.py
  (finding F1).

## Boundary -- what this phase does NOT establish

- One reviewer is one reviewer. Round phase-1-r1 was Claude Code in print
  mode reading the diff at 0ba249fb under a read-only sandbox; it ran no
  tests. The fix commits after it (23aea64c, a473fea6, 6389d14f) carry no
  review opinion.
- Review round phase-1-r2 (Claude Code in print mode, fee0a39f..4e1b0ace)
  confirmed the round 1 repairs and raised R2-F1 to R2-F3, repaired at
  edced280 with regression tests test_r2_f1_missing_observer_leaves_turns_unsettled
  and test_r2_f2_slow_journal_binding_keeps_the_hook_answer (both F2 cases
  exited 1 before the fix). The R2 fixes carry no review opinion; by the
  owner's ruling of 2026-12-20 there is no round 3.
- Not attested. The native phase checker's attest refused (BAD_REVIEW, and
  no agy usage can be observed). Owner rulings 2026-12-20 (notes/auto-intake.md):
  native attestation is not pursued, and the native checker is dropped for
  the rest of the milestone. This record is the phase's plain record; the
  committed phase-1-approval.json and phase-1-progress.json stay as history.
- Codex is not covered: there is no Codex observer and no Codex verdict;
  phase 2 owns the Codex adapter and the directive policy.
- No live turn was observed; every verdict comes from synthetic hook events.
  Whether real turns act before declaring is a close question (phase 3).
- The latency criterion (p95 below 150 ms over 50 events) exited 0 serially,
  but under a load average near 50 it exited 1 once (160 ms); it is a
  machine-load-sensitive measurement, not a guarantee.
- The journal is bounded in receipts only, and each prompt re-parses it (R6,
  deferred).
- check.py --range origin/main..HEAD exited 1. Replayed in segments with each
  segment's own approved scope digest, every commit exited 0 except the five
  that changed scope.json (e96934a6, 87f0c6c5, 23aea64c, a473fea6, d2a6e2d2),
  each committed with the hook skipped on an owner ruling for the
  ambiguous_scope defect (ci-scope-approval O2), and cumulative reachability
  in segments that end before the evidence rows were written.
- Owner ruling 2026-12-20 ("Accept, proceed"): the impact run's exit 1 (the
  two base reds below) and check.py --range origin/main..HEAD's exit 1 (the
  segmented replay above) are accepted for this record; neither is a pass.
- Known reds at base 596696d3, verified there: test_t6_silence_never_arms_a_governed_turn
  and test_parity_pool_overlaps_and_validates_in_canonical_order.

## Open questions

- cost-source (next planning decision or close): source added 1284 lines against 620. Of them, 563 are product code (prompt.py 462, hook_setup.py 94, setup.py 7), inside the estimate; .devtools/reach-evidence.json (442) and the regenerated component modules (191) are index and evidence bytes the estimate did not count. Phase 2's estimate should count reachability evidence and index pages separately.
- refactor-tool-name-rule (a later milestone, owner ruling 2026-12-20): give the tool-name character rule one home that hook_setup and the companion both read.
- refactor-sync-name-check (a later milestone, owner ruling 2026-12-20): drop the second name check in delivery_skills.
- refactor-prompt-size (a later milestone owning components_index.py verified_routing_companion): let a second verified companion file carry the declare and report CLI.
- R6 (phase 2 if a few lines, else a later milestone): bound the journal beyond receipts and keep the prompt path under the alarm.

## Refuted premises

- D3 reading (a), a separate route.py companion: refuted by finding F1, the
  adopter index refuses an unverified companion (spec section 12).
- The spec's impact closure (findings F3 and F4): readiness through
  tests/test_consumer_startup.py and the installed-parity pins were missed.
