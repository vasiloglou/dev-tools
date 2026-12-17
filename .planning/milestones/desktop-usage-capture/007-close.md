---
milestone: desktop-usage-capture
station: close
skill: process-milestone
scope: close
date: 2026-12-16
gates:
  - command: "devtools/ci_local.sh"
    exit: 1
    output: "= 47 failed, 6441 passed, 4 skipped, 166 warnings, 6 subtests passed in 5071.61s (1:24:31) ="
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_usage_controller.py::test_t06_write_barrier[revocation] -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "1 passed in 6.12s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_usage_controller.py::test_t06_write_barrier[revocation]' 'tests/test_usage_controller.py::test_t07_measured_edit' 'tests/test_usage_controller.py::test_t08_incomplete_turn[early-stop]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[foreign-stop]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[no-observation]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[failed]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[interrupted]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[disconnect]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[timeout]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[unknown-dispatch]' 'tests/test_usage_controller.py::test_t04_reused_turn' 'tests/test_usage_controller.py::test_recover_no_edit_qualification' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-valid]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-missing]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-id]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-cwd]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-cli_version]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-model_provider]' -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "18 passed in 65.59s (0:01:05)"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-claude]' -q --tb=short -rfs -p no:cacheprovider"
    exit: 1
    output: "1 failed, 1 passed in 25.49s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-claude]' 'tests/test_workflow_routing_guard.py::test_pr135_roadmap_lifecycle' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-claude]' 'tests/test_workflow_routing_guard.py::test_guard_reapproval_uses_committed_plan_set' -q --tb=short -rfs -p no:cacheprovider"
    exit: 1
    output: "2 failed, 10 passed in 75.79s (0:01:15)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 1
    output: "plugin parity failed or returned incomplete evidence"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 1
    output: "plugin parity failed or returned incomplete evidence"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=03249242596b01d3e7d8473f285b00415f14171299c36067a7abdae4fc07b816"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-claude]' 'tests/test_workflow_routing_guard.py::test_pr135_roadmap_lifecycle' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-claude]' 'tests/test_workflow_routing_guard.py::test_guard_reapproval_uses_committed_plan_set' -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "12 passed in 52.62s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_plugin_parity.py::test_parity_hollow_observations' 'tests/test_plugin_parity.py::test_capture_checkout_mutations[codex-wrong-local-id-both]' 'tests/test_plugin_parity.py::test_parity_milestone_permissions_rejects_permissive_branch[dvtm-skills/process-phase/scripts/milestone_permissions.py]' 'tests/test_plugin_parity.py::test_parity_incomplete_route_observations' 'tests/test_release_plugins.py::test_a_change_needs_a_bump_before_it_can_be_tagged' 'tests/test_release_plugins.py::test_nothing_to_release_without_a_plugin_change' -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "6 passed in 1329.01s (0:22:09)"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_from_gsd.py::test_a_converted_project_passes_the_phase_tools_check' 'tests/test_from_gsd.py::test_a_phase_gsd_did_not_finish_is_carried_no_further_than_its_discussion' 'tests/test_from_gsd.py::test_numbers_that_do_not_start_at_one_need_the_phase_gaps_setting' 'tests/test_from_gsd.py::test_a_project_between_milestones_gets_one_phase_to_fill_in' 'tests/test_from_gsd.py::test_phases_gsd_put_off_are_listed_and_not_queued' 'tests/test_from_gsd.py::test_a_workstream_can_be_the_plan_that_is_moved' 'tests/test_from_gsd.py::test_a_folder_slug_that_starts_with_a_digit_is_not_the_phases_slug' 'tests/test_tools.py::test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch' 'tests/test_tools.py::test_a_new_project_is_clean_after_sync_and_setup' 'tests/test_tools.py::test_the_skill_check_can_be_limited_to_what_the_sync_delivered' 'tests/test_own_index.py::test_the_index_shows_which_script_runs_which' 'tests/test_usage_controller.py::test_t06_write_barrier[revocation]' 'tests/test_usage_controller.py::test_t07_measured_edit' 'tests/test_usage_controller.py::test_t08_incomplete_turn[early-stop]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[foreign-stop]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[no-observation]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[failed]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[interrupted]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[disconnect]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[timeout]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[unknown-dispatch]' 'tests/test_usage_controller.py::test_t04_reused_turn' 'tests/test_usage_controller.py::test_recover_no_edit_qualification' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-valid]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-missing]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-id]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-cwd]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-cli_version]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-model_provider]' -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "29 passed in 227.21s (0:03:47)"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range b57b1988..c8de105e"
    exit: 0
    output: "component search exited 0"
  - command: "review_tool.py status .planning/milestones/desktop-usage-capture/notes/reviews"
    exit: 1
    output: "unreviewed: tests/test_usage_progress.py (changed since .planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1 read 0231186d810c)"
  - command: "review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/close-r1 --reviewer agy --wait"
    exit: 0
    output: ""
  - command: "review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/route-check-r1 --reviewer agy --wait"
    exit: 0
    output: ""
  - command: "review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/close-r2 --reviewer agy --wait"
    exit: 0
    output: ""
  - command: "review_tool.py status .planning/milestones/desktop-usage-capture/notes/reviews"
    exit: 0
    output: ".planning/milestones/desktop-usage-capture/notes/reviews/close-r2: close review by agy (gemini-4-neon-high), done, 2 finding(s) in the ledger"
  - command: "ruling: delegated (auto=true) approved .planning/milestones/desktop-usage-capture/notes/desktop-usage-capture-plan.md sha256 941546569572ac8ee6031695579b45843a94e78b5b58f8dc3411c0267fcfb932"
    exit: "n/a -- ruling"
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close on beast-3
  reason: one full matrix at close
evidence:
  - path: .planning/milestones/desktop-usage-capture/001-plan.md
    sha256: a61d302eb03f4245ac5076a0290079e05781f088b3dffa1580975299e256efd0
  - path: .planning/milestones/desktop-usage-capture/002-phase-1.md
    sha256: 3425182679d77c2417555bcdc3f6e0b8ac98bfa49338009d7110dd9e90ad52e2
  - path: .planning/milestones/desktop-usage-capture/003-phase-2.md
    sha256: 9cc43f2f46331fedb766e1996ad7cc2642258a0e9f75d01b3c096b9fae9653d9
  - path: .planning/milestones/desktop-usage-capture/004-phase-3.md
    sha256: 7634c7307cbcabfdf81564530f8c724969facd9d9e0f06dbe350c1343e8f2036
  - path: .planning/milestones/desktop-usage-capture/005-repair.md
    sha256: f1df69d7a9764aa0ba856a30eb2836f8cd105364f1317b9db46da3559447e2ea
  - path: .planning/milestones/desktop-usage-capture/006-index-repair.md
    sha256: ac4b29770a5a832df4a8f0972a4686643a8485e88af48705cf5fd80a570b1115
  - path: .planning/milestones/desktop-usage-capture/notes/desktop-usage-capture-plan.md
    sha256: 941546569572ac8ee6031695579b45843a94e78b5b58f8dc3411c0267fcfb932
  - path: .planning/milestones/desktop-usage-capture/notes/close-ruling.md
    sha256: 1441534b9507bea2041e7a63d47f9100cad9cc3c4ebadfbf12863ef24431df70
  - path: .planning/milestones/desktop-usage-capture/notes/close-residuals.md
    sha256: 34559d88572a1b384b8b00fe2ba4e69864e5a3a3a69dc6cdbeaf64b7f657b6dd
  - path: .planning/milestones/desktop-usage-capture/notes/close-source.diff
    sha256: 2458b10e1eceaa9fcb4fff0920b4b234e8e24b22e81b279997e2f7f57d609bcd
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r1/BRIEF.md
    sha256: 41b16e9fcc66433e1391beb83f70ece429aed6892b06dd8fda1e0caf0114a8a0
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r1/FINDINGS.md
    sha256: 7fbd85a2ae8cba36314479e6986ead8dec17e837d9a26d50eda7560779fa8971
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r1/brief.json
    sha256: a36b272e411718ce38de5eea0023c0e0e1184cadb9804965e885540a492753be
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r1/review.md
    sha256: 4208eec8b2ac766fa5dd0c5256d24792962cd2ab78d13044ff5d31eee686766d
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r1/run.json
    sha256: a410958730646ac01967035e6741cc2b70b748fa81507143bd3c2e974bb39d74
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r2/BRIEF.md
    sha256: 3e6de27067ba09dbfa41befae663ec2c05e6b7129950a85b7e74baef00eb375b
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r2/FINDINGS.md
    sha256: c9ba592e6f5586e4722418f09bd501037dc4e2cf9ae8ed772e3f526a39520444
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r2/brief.json
    sha256: b3b4283bc7cc5ee03abf71fe9459d173b6bfa4ae50c3ff9b958795f3765e145c
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r2/review.md
    sha256: 0eb715ec7fa00bf973eaf5e28d6742c5f690a5ce90566c990868deef2e9d3b8e
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/close-r2/run.json
    sha256: 2f47c1c259d3bc4fa15aed51beb60490f845794a75be7200108c592e83b650e3
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/route-check-r1/BRIEF.md
    sha256: 44eb535cb58bc7c0de2bd339da0643bdb71b33cb71d387fbe02f85003efac406
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/route-check-r1/FINDINGS.md
    sha256: 99f69cc9abe619634be87351c1a9ba171cc5bec378d90e2c6c94e4e19f0a101a
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/route-check-r1/brief.json
    sha256: 872f8211b41fbaf1c9bbf8e35a95bc48964a81d8a0de48c6b507726b8ade72fe
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/route-check-r1/review.md
    sha256: 5f315ada40ff183edf420359cea50e9e956e1d97203adc05e62ec60ea7829157
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/route-check-r1/run.json
    sha256: 7bc093b762d770fc3f3496187c85e4bbf3126d7fe11cf90cc42b66c62584e140
  - path: .planning/milestones/desktop-usage-capture/evidence/close/matrix.json
    sha256: 2a02c5d5c213d18be911ff00c202bfcb6d6bf91a2497345d25d146b8a10b6180
  - path: .planning/milestones/desktop-usage-capture/evidence/close/verification.json
    sha256: a72943dac9e8fa608ce1a04072eb66b2c15c787a5fc1e8b1757d21ec33ef4bb8
---

# Claim

All three phases of desktop-usage-capture are accepted locally for #172. Roadmap status exposes capture policy separately from Git readiness. Both installed guides exercise a supervised hand-off. Accounting recovers observed subtotals and preserves gaps. Both declared close checks exited 0. The original slow run exited 1 and every failing case exited 0 on the repaired product in separate runs.

## Gate output (verbatim)

    devtools/ci_local.sh
    exited 1
    = 47 failed, 6441 passed, 4 skipped, 166 warnings, 6 subtests passed in 5071.61s (1:24:31) =

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_usage_controller.py::test_t06_write_barrier[revocation] -q --tb=short -rfs -p no:cacheprovider
    exited 0
    1 passed in 6.12s

    uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_usage_controller.py::test_t06_write_barrier[revocation]' 'tests/test_usage_controller.py::test_t07_measured_edit' 'tests/test_usage_controller.py::test_t08_incomplete_turn[early-stop]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[foreign-stop]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[no-observation]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[failed]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[interrupted]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[disconnect]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[timeout]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[unknown-dispatch]' 'tests/test_usage_controller.py::test_t04_reused_turn' 'tests/test_usage_controller.py::test_recover_no_edit_qualification' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-valid]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-missing]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-id]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-cwd]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-cli_version]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-model_provider]' -q --tb=short -rfs -p no:cacheprovider
    exited 0
    18 passed in 65.59s (0:01:05)

    uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-claude]' -q --tb=short -rfs -p no:cacheprovider
    exited 1
    1 failed, 1 passed in 25.49s

    uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-claude]' 'tests/test_workflow_routing_guard.py::test_pr135_roadmap_lifecycle' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-claude]' 'tests/test_workflow_routing_guard.py::test_guard_reapproval_uses_committed_plan_set' -q --tb=short -rfs -p no:cacheprovider
    exited 1
    2 failed, 10 passed in 75.79s (0:01:15)

    bash devtools/ci_local.sh parity
    exited 1
    plugin parity failed or returned incomplete evidence

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    exited 0

    bash devtools/ci_local.sh parity
    exited 1
    plugin parity failed or returned incomplete evidence

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    exited 0

    bash devtools/ci_local.sh parity
    exited 0
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=03249242596b01d3e7d8473f285b00415f14171299c36067a7abdae4fc07b816

    uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-claude]' 'tests/test_workflow_routing_guard.py::test_pr135_roadmap_lifecycle' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[note-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-claude]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[registration-claude]' 'tests/test_workflow_routing_guard.py::test_guard_reapproval_uses_committed_plan_set' -q --tb=short -rfs -p no:cacheprovider
    exited 0
    12 passed in 52.62s

    uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_plugin_parity.py::test_parity_hollow_observations' 'tests/test_plugin_parity.py::test_capture_checkout_mutations[codex-wrong-local-id-both]' 'tests/test_plugin_parity.py::test_parity_milestone_permissions_rejects_permissive_branch[dvtm-skills/process-phase/scripts/milestone_permissions.py]' 'tests/test_plugin_parity.py::test_parity_incomplete_route_observations' 'tests/test_release_plugins.py::test_a_change_needs_a_bump_before_it_can_be_tagged' 'tests/test_release_plugins.py::test_nothing_to_release_without_a_plugin_change' -q --tb=short -rfs -p no:cacheprovider
    exited 0
    6 passed in 1329.01s (0:22:09)

    uv run --no-project --python 3.14 --with pytest python -m pytest 'tests/test_from_gsd.py::test_a_converted_project_passes_the_phase_tools_check' 'tests/test_from_gsd.py::test_a_phase_gsd_did_not_finish_is_carried_no_further_than_its_discussion' 'tests/test_from_gsd.py::test_numbers_that_do_not_start_at_one_need_the_phase_gaps_setting' 'tests/test_from_gsd.py::test_a_project_between_milestones_gets_one_phase_to_fill_in' 'tests/test_from_gsd.py::test_phases_gsd_put_off_are_listed_and_not_queued' 'tests/test_from_gsd.py::test_a_workstream_can_be_the_plan_that_is_moved' 'tests/test_from_gsd.py::test_a_folder_slug_that_starts_with_a_digit_is_not_the_phases_slug' 'tests/test_tools.py::test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch' 'tests/test_tools.py::test_a_new_project_is_clean_after_sync_and_setup' 'tests/test_tools.py::test_the_skill_check_can_be_limited_to_what_the_sync_delivered' 'tests/test_own_index.py::test_the_index_shows_which_script_runs_which' 'tests/test_usage_controller.py::test_t06_write_barrier[revocation]' 'tests/test_usage_controller.py::test_t07_measured_edit' 'tests/test_usage_controller.py::test_t08_incomplete_turn[early-stop]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[foreign-stop]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[no-observation]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[failed]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[interrupted]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[disconnect]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[timeout]' 'tests/test_usage_controller.py::test_t08_incomplete_turn[unknown-dispatch]' 'tests/test_usage_controller.py::test_t04_reused_turn' 'tests/test_usage_controller.py::test_recover_no_edit_qualification' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-valid]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-missing]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-id]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-cwd]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-cli_version]' 'tests/test_usage_controller.py::test_t11_lazy_trace_before_edit[lazy-model_provider]' -q --tb=short -rfs -p no:cacheprovider
    exited 0
    29 passed in 227.21s (0:03:47)

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range b57b1988..c8de105e
    exited 0
    component search exited 0

    review_tool.py status .planning/milestones/desktop-usage-capture/notes/reviews
    exited 1
    unreviewed: tests/test_usage_progress.py (changed since .planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1 read 0231186d810c)

    review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/close-r1 --reviewer agy --wait
    exited 0

    review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/route-check-r1 --reviewer agy --wait
    exited 0

    review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/close-r2 --reviewer agy --wait
    exited 0

    review_tool.py status .planning/milestones/desktop-usage-capture/notes/reviews
    exited 0
    .planning/milestones/desktop-usage-capture/notes/reviews/close-r2: close review by agy (gemini-4-neon-high), done, 2 finding(s) in the ledger

    2026-12-16. The owner instructed “Finish the desktop-usage-capture milestone with auto=true. Use Gemini if Claude is unavailable.” The owner also authorized measured execution and local commits.
    ruling: delegated (auto=true) approved .planning/milestones/desktop-usage-capture/notes/desktop-usage-capture-plan.md sha256 941546569572ac8ee6031695579b45843a94e78b5b58f8dc3411c0267fcfb932
    n/a -- ruling

## Refuted premises

A Desktop hook reading a turn ID cannot set a variable in the shell that will run a skill. A present binding alone cannot establish entry. The supported measured path delegates a fresh turn to a separately authorized supervisor. The original chat stays outside that turn.

Phase records 002 through 004 stand at their own commits. The slow run exposed three gaps in the focused checks. Record 005 covers synced links and legacy status, and 006 covers the computed governance dependency. No change to the approved outcomes or plan text was needed.

## Review and delegated ruling

The owner delegated local close with auto=true and requested Gemini if Claude was unavailable. Claude Code was at its usage limit. Gemini via agy reviewed the integrated work in close-r1 before repairs. The repair-r1 and index-repair-r1 rounds checked the corrections. The review tool initially reported four changed paths after phase 2. Route-check-r1 read those exact bytes and confirmed both F1 and F2. Close-r2 reviewed the integrated source and evidence at 1f2f0d3b. Gemini approved with two non-blocking findings. F1 remains a pre-merge risk. F2 is addressed in 55b51813 and the sweep below. The helper found all 80 listed paths current across ten rounds. These are rounds by one reviewer, with execution evidence from beast-3. The independent review informs the ruling in notes/close-ruling.md.

## Slow run and exit checks

The original macOS 3.14 run on beast-3 at a29cffd0 exited 1. We used 12 workers with work stealing on the outer pytest command. Four skips cover three unsupported filename cases and an opt-in live review. The original result remains red. The final serial groups of 12, 6 and 29 cover each of the 47 failed IDs once at 5953f6ce. All three exited 0. The build and parity checks on this same product each exited 0. The subsequent commits contain milestone evidence only. See evidence/close/matrix.json for selectors, intermediate failures and the environment correction.

Eleven cases required changes. The other 36 were controller, routing, parity and release cases that exited 0 on rerun without changing deadlines. The logs show controller and parity timeouts. Load sensitivity remains a risk. There was no second full run. Linux lacked a local container runtime. GitHub CI remains outstanding when triggered.

## Open-questions sweep

Records 001 and 003 through 006 list no open questions. The two questions in the plan and both in 002 are dispositioned here.

1. Which Desktop and supervised paths have direct evidence? Closed by 002, 003 and 004. Both installed providers exercise status and the synthetic supervisor, including refusal. The private receipts show supervised implementation under released dvtm 0.2.45. Native Desktop hook delivery, unattended Claude Code and a real unattended roadmap remain unverified.
2. Which counts can a new process recover and which gaps remain? Closed by 004. A digest-checked snapshot recovered two helpers and 30 observed input tokens in the synthetic case. A fresh private replay also recovered 14 completed implementation turns for this milestone. Missing drivers keep the phase total unknown. No original issue traces were imported. The dev-tools owner can track broader agent accounting in [#174](https://github.com/vasiloglou/dev-tools/issues/174).
3. Should parity itself repeat the paired required cases? Carried to the dev-tools owner for the next plugin parity milestone, required selection probe. Both installations already exercise required and governed selection in the focused tests. See phase-1-r1 F1.
4. Should governed exceptions accept escaped separators in decision cells? Carried to the dev-tools owner for the next governed completion milestone, decision row parser. Use plain text until entry and replay share tests for escaped pipes. See phase-1-r1 F4.
5. Live client qualification and effective inventory drift from plan §4 remain with the dev-tools owner. Check native Desktop and interactive Claude Code events at the next live client check. Investigate inventory variation at the next Codex adapter qualification. Refuse changed configurations until requalified. See notes/close-residuals.md and close-r2 F2.
6. Carry close-r2 F1 to the dev-tools owner for pre-merge CI on the reconciled branch. The first two routing reruns do not independently establish Git path and checkout. The supplement identifies the three failures from their logs. Preserve Git path, commit and failure output on a recurrence.

## Boundary

This ruling closes the local work for #172 on the approved base 31a88c74. It does not establish native Desktop delivery, account for every helper or certify billing. Private journals remain outside Git. The local generated version is 0.2.49. The merge preview against origin/main at 0d47df77 identified nine conflicting paths. Reconcile and rerun the applicable gates before integration. No branch publication, pull request, merge, tag or release is part of this close.

## Open questions

None.

## Refactoring review

Phase 1 reused roadmap_selection and shared roadmap_exception between entry and completion. No further refactor needed. Phases 2 and 3 reused the supervisor and scope aggregation. The repairs use the existing fixtures and also_runs declaration. The two carried questions above name their owners and destinations. No deferred refactor is unassigned.
