---
milestone: objective-coverage
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-29
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_spec_coverage"
    exit: 0
    output: "1 passed in 437.91s (0:07:17)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -v --tb=short tests/test_objective_repairs.py"
    exit: 0
    output: "160 passed in 971.96s (0:16:11)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_wave_index_proof.py tests/test_from_gsd.py tests/test_governed_completion.py -v --tb=short -k \"test_direct_plan_gate or test_empty_gap_inventory or test_legacy_unicode_phase or test_pinned_excerpt or test_approved_phase_can_register or test_gap_wave_then_legacy_wave or test_progress_roadmap_restart or test_legacy_roadmap_wave_refreshes or test_r1_roadmap_entry_and_wave or test_a_phase_gsd_did_not_finish\""
    exit: 0
    output: "15 passed, 987 deselected in 217.92s (0:03:37)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -v --tb=short -k \"test_gnd_first_selection_T3_amended_roadmap or test_gnd_first_selection_review_legacy_catalog or test_gnd_first_core_review_gap_amendment or test_mvp_roadmap_replay_gap or test_gate_premise_mvp_roadmap_gap_survivors or test_estimate_actual_partial_set_and_pointer or test_isolated_successor_preparation\""
    exit: 0
    output: "8 passed, 855 deselected in 229.94s (0:03:49)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -v --tb=short -k \"test_approved_phase_gap_wave_after_verification or test_deferred_consumer_requires_an_integrated_definition or test_ordinary_wave_refuses or test_owner_override_waives or test_parallel_wave_needs or test_plan_approved_before_fenced or test_product_fixture_requires or test_recorded_owner_override or test_repaired_audit_preserves or test_solo_wave_refuses or test_supervisor_relock or test_unadmitted_plan_can or test_wave_adopt_recovers or test_wave_refuses_moved or test_wave_replays_a_legacy\""
    exit: 0
    output: "35 passed, 828 deselected in 980.60s (0:16:20)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q -k \"test_gnd_first_repair_installed_observations or test_offline_parity or test_parity_prerequisite_refusal_in_one_installation\""
    exit: 0
    output: "4 passed, 85 deselected in 123.74s (0:02:03)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_tools.py::test_mvp_roadmap_coverage"
    exit: 0
    output: "1 passed in 41.04s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -q -k \"test_progress_cross_project_and_plan_gate or test_progress_r1_plan_delegation or test_progress_r1_crlf or test_mvp_first_pin_prose or test_mvp_first_compatibility or test_progress_r1_exact_command or test_execution_r1_portable_history or test_plan_triage\""
    exit: 0
    output: "48 passed, 815 deselected in 267.51s (0:04:27)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -q -k \"test_acceptance_contract_and_authority or test_acceptance_branch_and_delivery or test_acceptance_marker_syntax\""
    exit: 0
    output: "6 passed, 857 deselected in 41.64s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -q -k \"test_progress_duplicate_selector or test_verified_native_floor or test_execution_opt_in_and_delivery or test_progress_identity_and_routing or test_progress_stale_and_foreign_inputs or test_progress_ignored_checkpoint or test_execution_r1_json_separators or test_execution_denied_before_dispatch or test_execution_r1_rehearsal_overlap or test_plugin_activation\""
    exit: 0
    output: "24 passed, 839 deselected in 130.28s (0:02:10)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
slow_cadence:
  command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
  trigger: "After regeneration and at close on beast-3"
  reason: "Verify generated plugin contents against shared source"
evidence:
  - path: .planning/milestones/objective-coverage/evidence/phase-1/attestation.json
    sha256: 6d69f7be326eb06e44035cf1d42a316e5951ffda3e0f8a64738a0b6a7171fb03
  - path: .planning/milestones/objective-coverage/evidence/phase-1/verification.json
    sha256: 5899cd8cfdf604ea77dd518c3063e51124a96fdfd7df6a4b19c52f6a22a88430
  - path: .planning/milestones/objective-coverage/notes/phase-1-REACH-START.json
    sha256: 932c6798dc275d18adbca1b28d5608eef712024dad54675dbc9bb35d0ce01b15
  - path: .planning/milestones/objective-coverage/notes/phase-1-approval.json
    sha256: 7e5fe6fdcb0b8e6f7a52c87abe953b69a55357800aa9a1378a3d316b00da4626
  - path: .planning/milestones/objective-coverage/notes/phase-1-cases.md
    sha256: bacd125957c225aed763def2c7086a3685083b47d69a721f7fc787c8d1340150
  - path: .planning/milestones/objective-coverage/notes/phase-1-progress.json
    sha256: f48c7b8dd9fdd0bd819647e52d21c86d920cc85e30b24920fd683bea4f55975b
  - path: .planning/milestones/objective-coverage/notes/phase-1-ruling.md
    sha256: 1ea5e858039067963389c21d23fb84ff8f7e60edaf3a6acfa79cbe8deb2f7d7f
  - path: .planning/milestones/objective-coverage/notes/phase-1-spec.md
    sha256: c75279560fb808364713e997e4fc5ff35347600bbe7b66bd7e1b4963877d2bb2
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r1/BRIEF.md
    sha256: c78bed3548d69f217f849232e6ca5b2761c8476b7e6046634f2e13e243a398d8
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 98921afa2fb87128acc49c74a1665605a93c1d41e05871ea25bc0a9e3c88b9a6
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r1/brief.json
    sha256: adcfe47fb844536c4520bb12696f40fa75572fc0e98055fed182d969690d807a
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r1/diff.patch
    sha256: 371815e75264d47917e2143e93076649d2350f84fa57e916238e2e835aa5ac86
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r1/review.md
    sha256: bd96e1be9ad7216b0bee5bdcf9def94246fcc67125595f69cef2d2e8290524dd
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r1/run.json
    sha256: d1b0e28838eda520756bcf94679a440390cd0ccfad51be9cdb1eac6790c90060
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r2/BRIEF.md
    sha256: 274b768bcefdf509c6ba6e28b0bfd1de37134c0930bd627c55cf94c000c077e8
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: a0e10a9060c99d487302da556bf5dc06e931a9c75a97a77fa45bec31702521d5
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r2/brief.json
    sha256: 2586cfb9d0595c3078f3579057fb986ad7336c3bc509179ce4b9782ef06a008d
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r2/diff.patch
    sha256: e6a832526e43e0a9119b5ff53fe01c62528da8b1dbec057270965dad45bfa9ef
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r2/review.md
    sha256: a15a71c2024078b2b40b953b1b3aa46f59b79abde0fd351a778962b0ccdce02d
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r2/run.json
    sha256: ba56af7d2c31f7a82ba36192136e83d2ef1d3e3a9d10d3def14a6282d4499302
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r3/BRIEF.md
    sha256: e446776333bf20cc658d385d7d9072beba166d9b99fb983555d176ae33a63d1a
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r3/FINDINGS.md
    sha256: e5497efded4a39d6f253cea53fc18680d2f5ea60df55231f23f6576d6c81d8c8
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r3/brief.json
    sha256: 785643e7837b607b5ed9b35121965222f9cad52e6eb717fdcf5324e88d478394
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r3/diff.patch
    sha256: b1a052741ef52872dd184b0a19e79ca288bb3f30e49ef5bb0e6e2b62a63769b1
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r3/review.md
    sha256: 34fa45f1586fe0876d89e6e3a664d062bc449a5bcb1adc15865e9189fdbae2e3
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-1-r3/run.json
    sha256: 121f7ef3e25ae6add285b05b9792752bc1a7956bdff9ac6d0d1065c619580cd2
---

# Claim

The installed milestone and roadmap approval paths in both plugins require a mapped outcome and an intended assertion for each requested stage. The spec cannot substitute an offline comparison timer for overlapping comparison work. New roadmap approvals under delegation require an independent comparison to the source. For a manual approval, the owner can instead confirm the exact source in a committed decision row and matching final discussion decision when no review is otherwise required.

## What shipped

The planning reader checks the revision, source clauses, phase assignment, observations, implementation path and command. The prerequisite model compares required evidence with planned evidence for the same outcome. The approval reader protects the first declaration and historical checkpoints. The reviewer receives the original clauses in its question. The governed hook and usage readers recognize the new receipt. The generated plugins and both workflow pages describe the change prompted by #323.

The initial red case admitted an offline substitute. Reversing the installed rule changed the decision. The first independent diff review found twelve issues. The owner ruled on F5. The 28 comparison cases went from 18 failures to zero. Historical fixtures now produce checkpoints with the prior writer before exercising the current reader. Both historical and current governed ruling controls exited 0. The first plan record needed a separate boundary correction. The initial phase checkpoint had an invalid verification base, so the approved spec and start were committed separately in the recovery checkout.

## Cost and scope

Four approval amendments account for nineteen additional paths and retain the original spec estimate. The planning comparison used spec c75279560fb808364713e997e4fc5ff35347600bbe7b66bd7e1b4963877d2bb2. Measured at f2e457c6, source added 2932 lines against 180–620, tests 1490 against 170–540, fixtures 40 against 5–100 and generated files 3758 against 420–2600. The source category includes 979 component index lines and 527 replay evidence lines. Compatibility repairs and additional tests accounted for much of the rest. Reuse the readers and existing verification artifacts in phase 2. Avoid adding another evidence store.

## Verification history

Only focused cases ran on beast-3. Earlier attempts exposed stale fixtures, unavailable GND in an isolated environment, a full temporary volume and competing pytest cleanup. Later attempts used separate roots. The standalone parity reader exposed a missing tool dependency. The attribution gate refused a missing trailer on the marketplace pin, corrected by replaying the exact pin and its attribution from main. No full suite, publication or remote review post.


## Corrected review base

The review of the superseded 2792b1eb tip identified unstarted historical fixtures, delegation inferred from prose, incorrect command parsing and three unregistered paths. The attribution correction changed branch ancestry. Preserve that review separately with its dispositions and use only the independent review of the corrected tip for verification. The owner authorized one review of this correction and a stop if blocked. The second path amendment in f38419c6 covers both review references and the separately authorized marketplace pin. The implementation in bb1bd101 includes the explicit owner log entry in the positive roadmap fixture. The required test node, original outcomes and negative controls remain in place. The second review covered checkpoint 8493b773.

The focused rerun of 20 source and command cases exited 0 after 14 failures before the repair. The broader 100 repair cases, 24 progress and execution cases, six acceptance cases and installed phase probes exited 0 on beast-3. The reachability replay accounted for all 31 obligations in both scopes. It checks packaging. The focused tests exercise behavior.


## Repairs after the second review

The owner requested repairs to all seven findings and one additional independent review. The legacy fixture selection reproduced 13 failures on the second reviewed revision. The expanded selection of 48 cases exited 0 after the historical setup corrections. Twelve new brief, template and supersession cases failed before the implementation. The 116 repair cases exited 0 afterward. The roadmap reversal control first rejected the name of a correctly reversed evidence item. It now excludes missing comparisons and plan review setup failures, requires the affected rule and report and checks approval before and after reversal.

The third amendment includes the context, discussion and plan templates. The private test checkout on beast-3 used an isolated build cache after the shared cache timed out. Both build checks and the required coverage command exited 0 on a86951ac. Six counted commits were checked and none refused. The changed component check identified no outstanding entries.


## Repairs after the third review

The owner requested five repairs and one further independent Claude Code review. The third review found roadmap fixtures missed by the earlier milestone compatibility work. Its selection initially had 14 failures. All 15 cases now exit 0 on beast-3. The converted project checks the default prerequisite refusal and the original missing-plan refusal under explicit Legacy adoption. Reflowing two synced guides preserved the 500-line limit.

Manual reapproval requires confirmation of the exact plan files. The tests reject an old or uncommitted decision and a prior delegation, and accept a fresh decision covering the registered plans. Twenty new controls failed before the initial repairs. Two more reproduced the missing observation correction in both plugins. The expanded 140-case run exited 0. Both installed probes, build checks, component comparison and attribution exited 0. The reachability replay reported no missing obligations.

## Repairs after the fourth review

The owner authorized all in-scope repairs and required phases through close under auto=true. The missing-GND diagnostic now omits the temporary command path. The offline milestone route uses the same fixture judge as the approval probes. The real GND consumer runs in the focused phase case. The updated catalog and installed observations agree.

Of 20 cases against rejected rulings, 14 initially failed. Each earlier ruling is evaluated at its own introduction. The reader retains source clauses and revision while allowing a later reviewed correction of a defective mapping, close, assignment or review. First manual approvals now require the digest of every plan. The 70-case manual selection had 14 failures before the change. Both sets of cases are in the expanded 160-case run.

One roadmap fixture among 25 cases committed its contract before the mutation test and obscured the traceability diagnostic. The other 24 exited 0. After delaying confirmation to the completed set, the original assertions exited 0 separately. The cumulative and local reachability checks each accounted for 31 obligations. Replay verifies packaging. The focused cases exercise behavior.

## Review recovery

The first round 3 answer repeated finding IDs while reporting the preceding round. Native attestation refused that ambiguity. The original round 3 and its dependent rounds 4 and 5 remain intact under notes/reviews/phase-1-attempt-1. A replacement round 3 reviewed the full diff at 3493198f. Claude Code approved. The prior repair references above refer to the archived sequence. The product tree matches the earlier approved f2e457c6.

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_spec_coverage
1 passed in 437.91s (0:07:17)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -v --tb=short tests/test_objective_repairs.py
160 passed in 971.96s (0:16:11)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_wave_index_proof.py tests/test_from_gsd.py tests/test_governed_completion.py -v --tb=short -k "test_direct_plan_gate or test_empty_gap_inventory or test_legacy_unicode_phase or test_pinned_excerpt or test_approved_phase_can_register or test_gap_wave_then_legacy_wave or test_progress_roadmap_restart or test_legacy_roadmap_wave_refreshes or test_r1_roadmap_entry_and_wave or test_a_phase_gsd_did_not_finish"
15 passed, 987 deselected in 217.92s (0:03:37)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -v --tb=short -k "test_gnd_first_selection_T3_amended_roadmap or test_gnd_first_selection_review_legacy_catalog or test_gnd_first_core_review_gap_amendment or test_mvp_roadmap_replay_gap or test_gate_premise_mvp_roadmap_gap_survivors or test_estimate_actual_partial_set_and_pointer or test_isolated_successor_preparation"
8 passed, 855 deselected in 229.94s (0:03:49)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -v --tb=short -k "test_approved_phase_gap_wave_after_verification or test_deferred_consumer_requires_an_integrated_definition or test_ordinary_wave_refuses or test_owner_override_waives or test_parallel_wave_needs or test_plan_approved_before_fenced or test_product_fixture_requires or test_recorded_owner_override or test_repaired_audit_preserves or test_solo_wave_refuses or test_supervisor_relock or test_unadmitted_plan_can or test_wave_adopt_recovers or test_wave_refuses_moved or test_wave_replays_a_legacy"
35 passed, 828 deselected in 980.60s (0:16:20)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q -k "test_gnd_first_repair_installed_observations or test_offline_parity or test_parity_prerequisite_refusal_in_one_installation"
4 passed, 85 deselected in 123.74s (0:02:03)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_tools.py::test_mvp_roadmap_coverage
1 passed in 41.04s
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -q -k "test_progress_cross_project_and_plan_gate or test_progress_r1_plan_delegation or test_progress_r1_crlf or test_mvp_first_pin_prose or test_mvp_first_compatibility or test_progress_r1_exact_command or test_execution_r1_portable_history or test_plan_triage"
48 passed, 815 deselected in 267.51s (0:04:27)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -q -k "test_acceptance_contract_and_authority or test_acceptance_branch_and_delivery or test_acceptance_marker_syntax"
6 passed, 857 deselected in 41.64s
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -q -k "test_progress_duplicate_selector or test_verified_native_floor or test_execution_opt_in_and_delivery or test_progress_identity_and_routing or test_progress_stale_and_foreign_inputs or test_progress_ignored_checkpoint or test_execution_r1_json_separators or test_execution_denied_before_dispatch or test_execution_r1_rehearsal_overlap or test_plugin_activation"
24 passed, 839 deselected in 130.28s (0:02:10)
```

```text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check

```

```text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"

```

## Refactoring review

Refactors EXECUTED. Extracted the roadmap source comparison fixture from the plan approval exercise so that the refusal and confirmation share one committed plan and a single test lock. Kept the historical command parser available to standalone readers and exercised both installed entry points. Separated historical eligibility, source retention and assignment checks. Use one six-field manual confirmation format. Phase 3 will distinguish missing review evidence from replay failures and consolidate attempted declaration handling when it implements scope history.

## Boundary

These checks establish declared intent and consistency. They cannot establish that a live workload ran, that its events were truthful, that an excerpt transcribes the original request accurately, or that every downstream consumer has migrated. The owner decision register uses the existing label-based trust model. One reviewer is one reviewer.

## Refuted premises

A successful command can measure a simulation while omitting the requested comparison implementation. The original consumer admitted that case. An approval receipt alone cannot distinguish an old unstarted phase from work already under way. The historical fixtures distinguish them using committed checkpoints.

## Open questions

- Phase 2 must verify separate live traces and checked outputs for each eligible stage.
- Phase 3 must reconcile original outcomes, explicit owner scope changes and any remaining gaps at close.
- cost-source. At close, compare the source estimate with measured additions and account separately for index and reachability changes when sizing subsequent work.
- Phase 3 inherits phase-1-r5 F1 and F2. Preserve the original source when review replay fails or a rejected declaration has recoverable malformed text.
- Replacement phase-1-r3 F1 and F2 assign delegation scope and reader consolidation to phase 3 and observation consistency to phase 2.
