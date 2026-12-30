---
milestone: objective-coverage
station: "phase-2"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-30
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_stage_evidence"
    exit: 0
    output: "1 passed in 362.15s (0:06:02)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_governed_completion.py -vvv --tb=short -k 'test_closing_out_of_order or test_a_phase_added_after or test_wave_adopt_recovers_phase_13 or test_selected_close_and_resume or test_progress_roadmap_restart or test_driver_handoff or test_verified_native_roadmap or test_r1_roadmap_command_contract or test_r1_native_review_and_capture or test_r1_native_replay_policy or test_native_companion_replay'"
    exit: 0
    output: "20 passed, 915 deselected in 272.53s (0:04:32)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_governed_completion.py -vvv --tb=short -k 'test_verified_native_lock or test_verified_native_evidence'"
    exit: 0
    output: "2 passed, 933 deselected in 70.32s (0:01:10)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q -k \"test_gnd_first_repair_installed_observations or test_offline_parity or test_parity_prerequisite_refusal_in_one_installation\""
    exit: 0
    output: "4 passed, 85 deselected in 110.34s (0:01:50)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_objective_repairs.py -vvv --tb=short -k 'test_progress_r1_crlf or test_roadmap_evidence_ or test_legacy_gap_completion'"
    exit: 0
    output: "11 passed, 1022 deselected in 134.49s (0:02:14)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_objective_repairs.py -vvv --tb=short -k 'r2_binding or test_legacy_gap_completion'"
    exit: 0
    output: "16 passed, 166 deselected in 115.28s (0:01:55)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_objective_repairs.py -vvv --tb=short -k 'r3_binding or test_r2_binding_context_append or test_legacy_gap_completion'"
    exit: 0
    output: "20 passed, 174 deselected in 132.97s (0:02:12)"
slow_cadence:
  command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
  trigger: "After regeneration and at close on beast-3"
  reason: "Verify generated plugin contents against shared source"
evidence:
  - path: .planning/milestones/objective-coverage/evidence/phase-2/attestation.json
    sha256: a854c4fc26238430cb2a53f8273bb5fee2f9429d5cbad29c34fe1eb73615902a
  - path: .planning/milestones/objective-coverage/evidence/phase-2/verification.json
    sha256: d8010cf226241cbf1979b55707cb7e2ea2e7c78fb79537b590eca67bfbc3e24e
  - path: .planning/milestones/objective-coverage/notes/phase-2-REACH-START.json
    sha256: fe0a09b5ca4295fa0c1f7bd101b041e19be86cc177bfe4bc345ce10f6bf28594
  - path: .planning/milestones/objective-coverage/notes/phase-2-approval.json
    sha256: 1971d1000ee2cdc94824376f2ab1947e475fdb4a5327d6d5e113f772eb88b028
  - path: .planning/milestones/objective-coverage/notes/phase-2-cases.md
    sha256: 3b2083db72a4da53aaf3afa6aeca7ece8b4af6b0e36af25ed57374ae065eef0b
  - path: .planning/milestones/objective-coverage/notes/phase-2-progress.json
    sha256: eb458022d059dbd9d3d002bb9c9f0d3b9acf78f13d6b3d5047c0b0d815bbe9f8
  - path: .planning/milestones/objective-coverage/notes/phase-2-ruling.md
    sha256: f59e00a9bf5a7faae043437e291bea73911ccc423994639968318d2a9962b23c
  - path: .planning/milestones/objective-coverage/notes/phase-2-spec.md
    sha256: 167c734e1cf344dfb2543eecfc61e13fcc44791634a1860f708f3a63fefda835
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r1/BRIEF.md
    sha256: fda5ae9bbccdd40e814ce46d3191045569022335aaa1ffba92040981afd3b7d4
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 0d29f6f9bba9540a03708ed7a2dbbfaa035734d99998e03e8df4d544e642479b
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r1/brief.json
    sha256: c6f89ff0069b2eeb1050f04ff6af4b6454de8647e5a2432e734cb8abe830052b
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r1/diff.patch
    sha256: 3b4e31c98d1acbc83d797aa50154ac94b282833439c5f250d3518ee727f91ad3
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r1/review.md
    sha256: f4463afdc266baa729b9ad7f2ea46d573cd31eee701bd2e2712e344bd94f1d9c
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r1/run.json
    sha256: d2f3943680b10589c1d3f42345b90ad0735cc1c1fc7d8c327084e6a0723174f8
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r2/BRIEF.md
    sha256: ead6df345ba5eb9630d2a669aa0375f062566538af30c27e745b6b5a48b3d2aa
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r2/FINDINGS.md
    sha256: d82847324aa12e2ca3494d15e130047350384f01886dbdde1a40e84b5ac28481
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r2/brief.json
    sha256: ddc3050846ad031cc7d38f7c396470b3ff936079ab592a025ba918d958dd35fd
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r2/diff.patch
    sha256: 996c234ee779f983791336f4c871858febdbb3adc3159d8be2f8247ec1876d67
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r2/review.md
    sha256: 0b5ffba59339aeb8e28075339fd07a0176f95db5af16c203534b767dd04f458b
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r2/run.json
    sha256: 226b6bcb57a7a695fcaf171524b222675c975e483b2e695ee3a40cf39b4e7a18
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r3/BRIEF.md
    sha256: 9ec7d79a5fec25682c27426d78e9c6b70f6ab4620891027acb56508db3b9fd2e
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r3/FINDINGS.md
    sha256: f9854be005dd6d8f08aefc4f9ffc05e53f8241236f1f63d977136b2b9d3d02f6
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r3/brief.json
    sha256: e91b9d0e6cf50f750412eb5117769831df09dbadb00074ba68e7a69e4b2725bd
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r3/diff.patch
    sha256: 00ce877a618af851f09282f651b6e72b647fd71b389d5de3e3b96cf66168b43c
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r3/review.md
    sha256: a1545c515351dd8baaa03654868cdd1beb3249efcd9a98a33dcbc9b167a1af6e
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r3/run.json
    sha256: 194d66ad7f091d24c2987926dd569f3ab2b5f4169204c4e5ebabbd86713b7489
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r4/BRIEF.md
    sha256: 908a85c8b165a9fa8083e18842681652f2b6b3b5b57892e7d27a48ce643456c4
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r4/FINDINGS.md
    sha256: be19541060914802a6518f6ca72047ab937b5a00f35cf442efabfbfe6ae35aef
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r4/brief.json
    sha256: e32e1599de8f875ad6bd6b1bde564cad1c66d92d412a290491ae3ae23702f1ea
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r4/diff.patch
    sha256: a98d6f27979f53d865479edc05e7c8c7e200b7b3c0a37cefc63e82bf17fdd327
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r4/review.md
    sha256: f6094edbf60144811d1c4de5f4b77717b545ef496cce2500f9d30289dad74e9c
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-2-r4/run.json
    sha256: bb876e2920d7e953883ba1af79d912b4b4800cfb97f0a790af3e2c2a6677ad45
---

# Claim

The installed evidence reader compares results for each approved stage to the requested behavior, proof, implementation bytes, command and tested revision. The milestone attestation and roadmap completion require these observations. A live effect uses output readback. Eligible concurrent work needs overlapping intervals on the same clock. A constraint must show the first output becoming the second input in order.

## Reproduction and verification

The first installed command exited 2 because the check did not exist. The real GND guard rejected a missing comparison observation and accepted its presence. The live fixture uses two workers for each stage and a barrier, checks exact results, then changes one input at a time. A reversed rule rejected the previously valid case. Synthetic parity observations independently check installed delivery.

The initial completion selection had seven failures. The fixtures now retain committed historical state or supply results for new work. A separate check exposed an omitted review patch in the selected evidence. The native lock and stale verification controls confirmed the original diagnostic order after correction. The implementation, tests and generated copies use pending release 0.3.20.

## Cost

At cc2fb952 the measured additions were 1802 source lines, 401 test lines, 24 fixture lines and 2848 generated lines. All four were in the estimated ranges. Component and reachability files contribute to source cost. Reachability accounted for 33 cumulative and 13 local obligations. The replay scenarios check packaging only. The installed tests exercise behavior.

## Review repairs

The first review found six issues. The corrected reader shares exact checkout expansion with the milestone reader, honors ignore settings, follows each legacy gap approval and uses the approved filename selector. The roadmap guide restricts the objective command to active bindings. The prerequisite judge distinguishes live intersection from an ordered dependency. Both declaration and proof must permit the latter. The check reports constrained IDs. An unconditional overlap request still requires simultaneous work.

The initial repair controls reproduced nine failures. The first CRLF fixture setup left stale index metadata. Refreshing that metadata let the tests check the original blob, the expanded worktree, mixed endings and a staged change. The changed example also exposed a stale parity expectation. The focused cases exited 0 after correction. At e2da640a the counts were 2152 source, 529 tests, 24 fixtures and 3322 generated lines. Reachability accounted for 37 cumulative and 17 local obligations.

Round 2 found legitimate appends and late manifests blocked by a commit comparison. A public approval with expanded plans reproduced a catalog mismatch. The approval pointer now binds the catalog across checkouts and the reader permits planning appends before the tested commit. The evidence history still rejects unrelated changes after testing. Approval rejects unsupported observations and proof-only permission. Legacy eligibility requires committed history and explains how to recover it. The bound append fixture initially counted a fenced example and appended after testing. It now appends immediately after approval, before testing. All 16 focused cases exited 0.

At 7ad59ef0 the measured additions were 2216 source, 601 tests, 24 fixtures and 3498 generated lines. Source exceeded the estimate by 16 lines after the second round of compatibility repairs. The other categories stayed inside their ranges. The required test exited 0 in 352.59 seconds on beast-3. The controller installation advanced to 0.3.21 after phase start. Its native status still recognized the active checkpoint.

Round 3 traced a gap amendment that commits only the reapproval. The corrected reader follows the changed approved pointer without requiring an intermediate commit and leaves legacy context editing to the existing wave checks. Bound plans and original context remain protected. The 20 focused cases exited 0, including both direct reapprovals and changed-file refusal controls. At 90d23892 the counts were 2222 source, 660 tests, 24 fixtures and 3522 generated lines. Source exceeded the estimate by 22 lines.

Round 4 approved the tested revision. The phase gate exited 0 and the installed 0.3.21 attestation reported observed usage and reach exit 0. The owner added the uninterrupted auto intake journey and the standing PR and release check during phase 2. Include them in the phase 3 migration and final authorized plan review.

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_stage_evidence
1 passed in 362.15s (0:06:02)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_governed_completion.py -vvv --tb=short -k 'test_closing_out_of_order or test_a_phase_added_after or test_wave_adopt_recovers_phase_13 or test_selected_close_and_resume or test_progress_roadmap_restart or test_driver_handoff or test_verified_native_roadmap or test_r1_roadmap_command_contract or test_r1_native_review_and_capture or test_r1_native_replay_policy or test_native_companion_replay'
20 passed, 915 deselected in 272.53s (0:04:32)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_governed_completion.py -vvv --tb=short -k 'test_verified_native_lock or test_verified_native_evidence'
2 passed, 933 deselected in 70.32s (0:01:10)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q -k "test_gnd_first_repair_installed_observations or test_offline_parity or test_parity_prerequisite_refusal_in_one_installation"
4 passed, 85 deselected in 110.34s (0:01:50)
```

```text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check

```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py tests/test_objective_repairs.py -vvv --tb=short -k 'test_progress_r1_crlf or test_roadmap_evidence_ or test_legacy_gap_completion'
11 passed, 1022 deselected in 134.49s (0:02:14)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_objective_repairs.py -vvv --tb=short -k 'r2_binding or test_legacy_gap_completion'
16 passed, 166 deselected in 115.28s (0:01:55)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_objective_repairs.py -vvv --tb=short -k 'r3_binding or test_r2_binding_context_append or test_legacy_gap_completion'
20 passed, 174 deselected in 132.97s (0:02:12)
```

## Refactoring review

Refactors EXECUTED. Separated per-item observation extraction from the decision about complete evidence. Reused the prerequisite judge and the selected verification reader for replay. Extracted post-approval observations, checkpoint preparation and test lock setup from the installed parity probes. The existing verification and lock diagnostics retain precedence. Shared the configured checkout reader, separated legacy from bound context checks and aligned the approval and evidence observation vocabulary.

## Boundary

The tool validates the structure and consistency of reported observations. The existing trust model relies on the reporter for what occurred. It cannot independently authenticate the source of events. This work verifies a local fixture and makes no claim about the performance of an adopter's workload.

## Refuted premises

A command exiting 0 and two nonzero durations do not establish simultaneous execution. A file written during a dry run cannot stand in for a checked readback from the requested implementation.

## Open questions

- Phase 3 must keep missing results pending across changed rulings, deferral and close. Include the outstanding authority and reader findings from phase 1.
- At close compare the 22 additional source lines with the compatibility benefit. Resolve the pending release number against the new installed release before packaging phase 3.
- Phase 3 must resolve phase-2-r4 F1. The branch at approval may be absent or superseded by a valid branch registration.
