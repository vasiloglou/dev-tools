---
milestone: gnd-first-mvp-first
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-15
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target gnd-first-mvp-first/phase-03"
    exit: 0
    output: "admitted"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: "phase ready"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-3/reach-start.json\""
    exit: 0
    output: "start 6746c007"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "merge-base exports retained"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "current"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "strict index current"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 6746c007 --strict"
    exit: 0
    output: "0 to reread"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "0 to reread"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
    output: "examples judged"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.48 ready after merge"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-3/reach-start.json"
    exit: 1
    output: "31 cumulative and 9 local dispositions needed"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-3/reach-start.json"
    exit: 0
    output: "31 cumulative and 9 local obligations"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-3/reach-start.json"
    exit: 1
    output: "31 cumulative and 9 local dispositions needed for the repair"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-3/reach-start.json"
    exit: 0
    output: "31 cumulative and 9 local obligations"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-3-r1\" --reviewer agy --wait"
    exit: 0
    output: "CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-3-r1\""
    exit: 0
    output: "5 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" status --planning --milestone gnd-first-mvp-first --phase phase-3 --base 91ff7040d5ade3b841414c09dfe9f2cf3b6fb820 --candidate f32a60fc2fe39e94c0a4aae9dd311e012a4e8bfc --format json"
    exit: 0
    output: "2239 source, 363 tests, 32 fixtures, 1700 generated"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 6746c007 --pending \"$MESSAGE\""
    exit: 0
    output: "check: 2 commit(s) checked after 6746c007, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k 'test_progress_record_integrity or test_progress_record_sections or test_progress_r1_record_format or test_verified_native_record_blocks or test_prove_parser_contract'"
    exit: 0
    output: "16 passed at entry"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k gnd_first_reader --tb=short"
    exit: 1
    output: "9 failed, 8 passed before implementation"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k gnd_first_reader --tb=short"
    exit: 1
    output: "2 failed, 15 passed before fixture correction"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k gnd_first_reader --tb=short"
    exit: 0
    output: "17 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k gnd_first_reader --tb=short"
    exit: 1
    output: "2 failed before extending the probe"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py tests/test_plugin_parity.py -k gnd_first_reader"
    exit: 0
    output: "19 passed on candidate"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'test_parity_mvp_first_missing_proof or test_parity_gate_premise_unmeasured' --tb=short"
    exit: 0
    output: "2 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_reader_review --tb=short"
    exit: 1
    output: "45 failed, 7 passed before repair"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py tests/test_plugin_parity.py -k gnd_first_reader"
    exit: 0
    output: "71 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_phase_trials.py -k 'test_progress_record_integrity or test_progress_record_sections or test_progress_r1_record_format or test_verified_native_record_blocks or test_prove_parser_contract'"
    exit: 0
    output: "16 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py tests/test_tools.py -k 'test_paired_invocation or test_paired_workflow_guard or test_planning_growth_r1_regression_sections or test_gnd_first_selection_review_settings_loop or test_gnd_first_core_T4_milestone'"
    exit: 0
    output: "20 passed"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "197 paths, 56 executable pairs, 0 skipped"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Once at milestone close on beast-3"
  reason: "Keep the first result and each addition focused"
evidence:
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3-spec.md
    sha256: d614ee5dc47e4341cd33ccf6d128bd0fc455ca487e89daa30a07c2d457d1c3d8
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3-gate.md
    sha256: f73816c4fe86cb58c9a25d77113745349782dd4b6953860f64bcd6ae4e2029f3
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/admission.json
    sha256: 52a768eb599f7ecba46ebf22553d851c540dffb93e482b6940f66da9ada3c869
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/authored.patch
    sha256: 7dbcab389b53b3887516e536a1929c879a2f87ffaa33a9da4eba99d75e651ed2
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/baseline.txt
    sha256: 4fc7036d98e4151d0da3274ea12b2b6bfbc404a458ae4a0e407ea39a479cbd3a
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/cases.ids
    sha256: 4ea96788c6dd916bf1307e913563b389976371cab98004a82156df73b970e54c
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/corpus.md
    sha256: 12bd1866905e4ed40b6484cec78160a98f72c08dad69e11fdadab3d98a74e7d9
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/entry.md
    sha256: b43f54ce62578880a76561814ca90970b841d04fe13a30067a4573f6df68e432
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/generated.sha256
    sha256: 1f26d343a99c145596720c1ea6b7930593fe01650954851898c8427697d6f66a
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/history.json
    sha256: 3b6d273cd2452d25b9c879f1fb282883bfe388c317d07228d7c4fa5a14080b83
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/hook.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/project-evidence.patch
    sha256: 951c17adc702adf40edd78de670c09e45890560f785ec5e2f9375e1f090cb901
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/reach-repaired.json
    sha256: 22a46411d8d0ff3370360f8adbcf45bb08a31766d0f5b4eef01f463a1f3b82c6
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/reach-result.json
    sha256: d185f1d18edbb3055e74c13198282ea113c358f56428575f929444f2711094fd
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/reach-start.json
    sha256: 6398387a37b702c8eb612b6bb3a8e619de2d7b7809eb6f871ba183fdbd74237c
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/repaired.ids
    sha256: 7cf001f28b36ec782534442ff70440b6d0d583947a342f641f5c87da54a036bb
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/reproduction.md
    sha256: 51eb03226f0422aeb86e64eafde555792d482a4ba525e9954084d2b2a50f9275
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-3/results.md
    sha256: f0ed22accd81c6c290bc03ce2ce560ba83b2cc56afaa7aba42e5f58854735bc2
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 15202a5dfeaec6fb92cfad45d359ec886f7b0941b3db5ee061a5dfe4a248a156
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 541b60b0225ede093585a03cb0b6c3277e037a2279327272adebf9517c9cd30a
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-3-r1/brief.json
    sha256: 1a5d6ae30d14b323d1e8b04d6222517bb018cd27b49009a11c5a2c2d15c9ac14
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-3-r1/review.md
    sha256: a954f226aeb36e371e15bc46416f348544c1cbf3be64f129c5133622c9de6df0
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-3-r1/run.json
    sha256: 48fdacc260c746227d456d01c1961e8cab86151f19b682afd8a50d17442af44d
---

# Claim

C3, O3 and phase 3 of O6 are satisfied at f32a60fc. A single physical-line reader handles record sections. The [frozen population](notes/phase-3/history.json) reproduced 244 of 244 outcomes with no unexplained differences in each of four installed copies.

## What shipped

The [entry](notes/phase-3/entry.md) and [corpus](notes/phase-3/corpus.md) at daca1969 froze the section boundary. The owner delegated the [ruling](notes/phase-3-gate.md) on the [spec](notes/phase-3-spec.md) at 91ff7040. The candidate cb7dfb2a replaced multiline matching and exposed reader-audit. The repair binds a named consumer to an executable call, follows body aliases and allows an explicit parameter. Both workflows carry the selection instructions and audit limits. The local plugin version is 0.2.48.

The result comparison covers 111 accepted bodies and 133 refusals. The latter had 80 Claim, 27 Gate output, 11 Open questions, 10 Boundary and 5 Refactoring review issues. The byte digest and section values or refusal arguments matched the original in every case. Fenced duplicates remain output. Visible duplicates refuse with BAD_RECORD.

## Gate output (verbatim)

```text
71 passed, 1730 deselected in 28.25s
16 passed, 1496 deselected in 84.59s (0:01:24)
20 passed, 1343 deselected in 121.73s (0:02:01)
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=bca96bbaf9eb90d0185b5d19b16e18cf3f2421c901a3d9e1b9cfffb3363de1d6
```

The [candidate evidence](notes/phase-3/results.md), [cases](notes/phase-3/cases.ids), [repaired cases](notes/phase-3/repaired.ids) and [reachability](notes/phase-3/reach-repaired.json) bind these results. All focused tests and local CI ran on beast-3. Local and remote staged trees matched at 6e40b25d7e0701963221f5cd474288fa96c67afb. The branch check exited 0 at f32a60fc. Each replay required 31 cumulative and 9 local dispositions. The build root cannot attest execution of a removed branch. Release status exited 1 with the version ready after merge. The optional project rules and branch checker were unconfigured in the staged hook. No required case was skipped.

## Review and dispositions

The owner selected one independent phase review via the explicit-file transport. Gemini at high effort confirmed GND3-244-19-56 and requested changes. See the [answer](notes/reviews/phase-3-r1/review.md), [ledger](notes/reviews/phase-3-r1/FINDINGS.md) and [eight reproductions](notes/phase-3/reproduction.md). F1–F4 were blocking. F5 was hardening. All five were fixed at f32a60fc. Regression checks cover the repair. The independent review covers cb7dfb2a.

## Refactoring review

Retain the section interface for record validation, verification and question sweep. Isolate physical fence handling and keep error ordering in check_sections. Reuse the phase tool's binding inspection for reader selection. Keep the syntax inspection apart from GND decisions. The Prove parser still has its stronger independent guard. Reuse the existing milestone_state installed probe for both aliases and preserve its prior observations. Reread phase.state, plugins.parity, plugins.release and their affected subsystems. Retain the earlier capability decisions on release inventory, phase approvals and reachability.

## Boundary -- what this result did NOT establish

Section equivalence does not validate every old record against the current header or retroactively approve its work. The named audit covers one Python module and selected direct dependencies. It requires owner review of scope, dynamic calls, omitted files and semantic duplication. No claim of live client use or full CI. P denotes the released dvtm 0.2.45 directory, N these notes and MESSAGE the pending commit message.

Three controller turns had verified entry and completion with 24, 22 and 24 observations. The approved [ordinary protocol](notes/auto-intake.md) retains delegated approval separately. Actual additions against 91ff7040 were 2,239 source, 363 tests, 32 fixtures and 1,700 generated. These are 53%, 70%, 18% and 71% of the respective upper bounds. All fit the estimates. Keep the private capture outside Git.

## Refuted premises

An imported method named split need not be a regex call. An annotation can contain a call that never reads a body. The first parameter can be metadata. Body identity changes during header extraction. The regression controls vary these independently.

## Open questions

None for this phase. Carry the plan's three close questions to close.
