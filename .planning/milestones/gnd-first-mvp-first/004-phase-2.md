---
milestone: gnd-first-mvp-first
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-15
gates:
  - command: "\"$P/bin/dvt-python\" \"$P/skills/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/ontology_admission.py\" --root . start --kind phase --target gnd-first-mvp-first/phase-02"
    exit: 0
    output: "admitted"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: "phase ready"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-2/reach-start.json\""
    exit: 0
    output: "start 50d00b10"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "merge-base exports retained"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "current"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "strict index current"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 50d00b10 --strict"
    exit: 1
    output: "8 to reread"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 50d00b10 --strict"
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
    output: "0.2.47 ready after merge"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-2/reach-start.json"
    exit: 1
    output: "22 cumulative and 21 local dispositions needed"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-2/reach-start.json"
    exit: 0
    output: "22 cumulative and 21 local obligations"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-2/reach-start.json"
    exit: 1
    output: "22 cumulative and 24 local dispositions needed"
  - command: "python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/gnd-first-mvp-first/notes/phase-2/reach-start.json"
    exit: 0
    output: "22 cumulative and 24 local obligations"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "component search exited 0"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "component search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/phase-2-r1\" --reviewer agy --wait"
    exit: 0
    output: "CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-2-r1\""
    exit: 1
    output: "empty ledger before disposition"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-2-r1\""
    exit: 0
    output: "4 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" status --planning --milestone gnd-first-mvp-first --phase phase-2 --base a853fa6759e3f8f582b6ce6f7e9a46dfb18f421e --candidate e84e08fedf4dcd1ce6aacff07cf5b34af8d049cc --format json"
    exit: 0
    output: "2287 source, 450 tests, 29 fixtures, 1114 generated"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 50d00b10 --pending \"$MESSAGE\""
    exit: 0
    output: "check: 2 commit(s) checked after 50d00b10, 0 refused"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py -k 'test_a1_fresh_preview_apply_and_repeat or test_a2_preserves_existing_instructions_hooks_and_planning or test_a6_doctor_is_read_only or test_upgrade_preserves_custom_copied_gnd_pin_workflow or test_both_examples_deliver or test_paired_invocation'"
    exit: 0
    output: "43 passed at entry and on candidate"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_selection --tb=short"
    exit: 1
    output: "28 failed before selection implementation"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_selection --tb=short"
    exit: 1
    output: "4 failed, 24 passed before admission assertion correction"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py -k gnd_first_selection --tb=short"
    exit: 1
    output: "16 failed before delivery changes"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py -k gnd_first_selection --tb=short"
    exit: 0
    output: "16 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_sync.py tests/test_workflow_routing_setup.py tests/test_plugins.py tests/test_plugin_parity.py -k 'test_parity_upgrade_sync or test_sync_noop_reports_both_omitted or test_a9 or test_paired_workflow_guard or test_startup_paired_controls' --tb=short"
    exit: 0
    output: "21 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py -k gnd_first_selection"
    exit: 0
    output: "44 passed on candidate"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_selection_review --tb=short"
    exit: 1
    output: "4 failed, 12 passed on candidate with regression tests"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_selection_review and (pre_catalog or no_approval_for_this_phase or settings_loop)' --tb=short"
    exit: 0
    output: "4 passed after repair"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_plugin_parity.py -k gnd_first_selection"
    exit: 0
    output: "60 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'gnd_first_core and (T1_edges or T1-edges or T4 or gap_amendment) or test_estimate_actual_roadmap or test_planning_growth_advisory_dispatch'"
    exit: 0
    output: "22 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'test_mvp_roadmap_replay_adoption or test_mvp_roadmap_compatibility or test_mvp_roadmap_replay_gap or test_gate_premise_mvp_roadmap_gap_survivors or test_mvp_roadmap_snapshot_links_and_legacy_layout or test_mvp_roadmap_listing or test_mvp_roadmap_coverage_unclaimed' --tb=short"
    exit: 0
    output: "16 passed"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "197 paths, 56 executable pairs, 0 skipped"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "Once at milestone close on beast-3"
  reason: "Keep the first result and each addition focused"
evidence:
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2-spec.md
    sha256: 45fe846fd7e68780207d43208d66fa68a8b0e39549029048db010a7805aadb7d
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2-gate.md
    sha256: 5144c3155e7961c4703e37f485de218fe78bd1c203c51f53cb4c0767c67fe1cb
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/admission.json
    sha256: bb780e7804f2335c38e9f82685317637b311f813f29de1d5e9491b849a41e14a
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/authored.patch
    sha256: 35f613e6a5997e44a957ca42a454f05cc1e2a55f8e0dc42bc0c0c0d243e5a104
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/baseline.txt
    sha256: 3950591c3f7d6cd4fd082b3ae64114d2886b72ae450a6eada9f5247e02dcaba3
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/cases.ids
    sha256: 3639e0bd35f1ab8b4b7ba21f816566b24e43826fd1080c80f7ed640cf585da62
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/corpus.md
    sha256: f2ad57f44482be0bda219588761088014f4c7d7cc26d0d452ce6241b83cbcfef
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/entry.md
    sha256: 5f289de8f6b6946275251350eea5100540a5c504b3626f753cb06a0444b7abaa
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/generated.sha256
    sha256: 1e5c47625cd8f31847214ff2bc5030d090ff3777f5a8a25f69f30818c7ed3dd4
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/hook.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/project-evidence.patch
    sha256: b6397dde8ba7c645e1cb507f72c12db1343c0cc88ace2244b54f80214d3dbcb3
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/reach-repaired.json
    sha256: 9afabf98c7d86f140820a98e8f85fd7b309f3a116fd851db78817891e6014251
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/reach-result.json
    sha256: f56357660d9fa98a2ae47d277f7b29c08f17c7a4a610e9b145ac86267a044e95
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/reach-start.json
    sha256: ff16e795e469d050289a6becf675e6a8b2df0a4aff52b420aabc62ab215ce1df
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/repaired.ids
    sha256: 3c38cc96c250e67f8d653c8febd9a83eb614a92005a8d485df5f9c69868c7e24
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/reproduction.md
    sha256: b9aa17b6e7c773199776f3375cb16da36749bb660ff14afe6aa66f3f7387c5c2
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/results.md
    sha256: ea23124214373785537b4b579d650cfc1d6c01c69a86feead77b67349435d313
  - path: .planning/milestones/gnd-first-mvp-first/notes/phase-2/verification.md
    sha256: 291d631c65abfa17cd1bd934870c04d26ad03f39c802b4a5f2ce8f1bad94f640
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-2-r1/BRIEF.md
    sha256: ff8d7e5f80829d936bd49d6126ca37b819d692c1e58ff1a129c9f2cd02a771f7
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 581cc40dd9294ccb9dc397790e26a792ec95267e3fa4eb04b852fdab00b3ede8
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-2-r1/brief.json
    sha256: 7ee8b7443d68749f1fe53467f60ca8f1adaca684d5418248525d1ce7caa0c077
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-2-r1/review.md
    sha256: c344bf4503120d6c84174b33912f141a9695b07756d9c0615dd2a1fa5d750680
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/phase-2-r1/run.json
    sha256: dda278a6442ae45b922f1ff0d98b14335045f7460d8aa0e3f0753e29cbfbb6bc
---

# Claim

At e84e08fe a prospective default governs new work. Changing it leaves an approved milestone or roadmap unit bound to its original scope. C2, O2 and phase 2 of O6 are discharged for the tested layouts.

## What shipped

The owner approved the [plan](002-plan.md) and delegated phase rulings. [Entry](notes/phase-2/entry.md) records the earlier cost question and 43 baseline cases. The [spec](notes/phase-2-spec.md) and [delegated ruling](notes/phase-2-gate.md) at a853fa67 cover the [corpus](notes/phase-2/corpus.md). The initial candidate is 742566d4 and the final product tree is 2f381157833f56955e2d9dfe9da972aa1a08af29.

Preview Legacy, Incremental or Native through the delivered phase tool. The preview returns the exact rollback. A selected unit names the decisions and consumer, uses the existing input evidence and requests an application only with explicit permission. The scanner selected two changes from 50 validators. Incremental scope excluded the other 48. Both packages and the copied reader expose the same selection. Setup and sync preserve existing approvals and the project default. Version 0.2.47 is local.

## Gate output (verbatim)

```text
60 passed, 2077 deselected in 330.56s (0:05:30)
22 passed, 1020 deselected in 268.89s (0:04:28)
16 passed, 1026 deselected in 158.96s (0:02:38)
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=589e0f898de9457473686f078aa7ac77049c157216e6b7e05628a2b375dbaf63
```

See [verification](notes/phase-2/verification.md), [initial selection](notes/phase-2/cases.ids), [final selection](notes/phase-2/repaired.ids) and [final reachability](notes/phase-2/reach-repaired.json). The new rows cover 22 cumulative and 24 local obligations. Recheck the original phase identity at transitions and on amendment. The staged and origin/main branch checks exited 0 at e84e08fe. Release status exited 1 as expected with the local version ready. The component search found no new findings. The staged hook omitted unconfigured project rules and the optional branch checker. No required test was skipped.

## Review and dispositions

The [review](notes/reviews/phase-2-r1/review.md) under the owner's compact authorization used the released helper's explicit-file transport. Gemini at high effort confirmed GND2-44-197-56 and requested changes. The [ledger](notes/reviews/phase-2-r1/FINDINGS.md) and [reproductions](notes/phase-2/reproduction.md) preserve all four findings. F1 blocking, F3 completeness and F4 hardening were fixed. The dated history experiment and supported directory reader refuted F2. The helper reported the five packet inputs intact after ledger completion. This was one opinion on 742566d4. The repaired bytes have no second opinion.

## Refactoring review

Keep policy validation next to the existing prerequisite reader. Approval lookup differs between plan records and roadmap manifests. Converge on the same policy and evidence check. Retain the pre-catalog history reader for a documented compatibility case. It inspects earlier phase statuses with Git and can cost more in long histories. Setup, sync and the route display have no application write authority. The parity probes test public commands. They do not judge selection.

## Boundary -- what this result did NOT establish

Results cover isolated harness layouts on beast-3. No live client, consumer deployment or release was attempted. The owner judges scope completeness. The build replay does not prove removed arms executed. No broad CI claim precedes close. P denotes the installed dvtm 0.2.45 directory, N these notes and MESSAGE the pending record commit message.

The installed controller verified entry and completion for all four turns with 45, 35, 13 and 32 observations. The [ordinary delegated protocol](notes/auto-intake.md) supplies approval separately from native status. Against a853fa67, additions are 2,287 source, 450 tests, 29 fixtures and 1,114 generated. These are 82%, 82%, 18% and 43% of their approved upper bounds, all within the ranges. Replay rows account for 1,513 source additions. Keep private trace references outside Git.

## Refuted premises

A missing acceptance was not the first barrier to a second wave. Before admission, the command requires admission evidence. Also, absence of a plan-set pointer cannot distinguish new work from a phase approved before plan sets. The review regressions cover both boundaries.

## Open questions

None for phase 2. Keep the three close questions in the milestone plan.
