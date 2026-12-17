---
milestone: desktop-usage-capture
station: repair
skill: process-milestone-phase
scope: repair
date: 2026-12-16
gates:
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_from_gsd.py::test_a_converted_project_passes_the_phase_tools_check -vvv -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "1 passed in 4.68s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_from_gsd.py::test_a_converted_project_passes_the_phase_tools_check -vvv -q --tb=short -rfs -p no:cacheprovider"
    exit: 1
    output: "1 failed in 1.98s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_from_gsd.py tests/test_tools.py::test_a_new_project_is_clean_after_sync_and_setup tests/test_tools.py::test_the_skill_check_can_be_limited_to_what_the_sync_delivered tests/test_usage_progress.py::test_desktop_route_guide tests/test_usage_journey.py::test_standalone_support_and_reviewed_deletion -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "59 passed in 59.56s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_tools.py::test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "1 passed in 4.99s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_tools.py::test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch -vvv -q --tb=short -rfs -p no:cacheprovider"
    exit: 1
    output: "1 failed in 3.73s"
  - command: "uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_tools.py::test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch tests/test_tools.py::test_desktop_usage_status tests/test_tools.py::test_desktop_usage_selected tests/test_tools.py::test_desktop_usage_synced tests/test_usage_progress.py::test_desktop_route_guide_example tests/test_usage_capture.py::test_desktop_counts_restart -q --tb=short -rfs -p no:cacheprovider"
    exit: 0
    output: "11 passed in 111.55s (0:01:51)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check && python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=03249242596b01d3e7d8473f285b00415f14171299c36067a7abdae4fc07b816"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/repair-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "plugins/dvtm/skills/components/scripts/components_index.py changed --base 06802686 --strict"
    exit: 0
    output: "search rules: no new findings\ncapability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.\nchanged against 06802686 (0680268): 18 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/repair-r1 --reviewer agy --wait"
    exit: 0
    output: ""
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
  - path: .planning/milestones/desktop-usage-capture/notes/desktop-usage-capture-plan.md
    sha256: 941546569572ac8ee6031695579b45843a94e78b5b58f8dc3411c0267fcfb932
  - path: .planning/milestones/desktop-usage-capture/notes/repair-REACH-START.json
    sha256: 43ffc6eab9932ddf0ff72678b9a06308e9325789014b31d83f1e76966eba7eed
  - path: .planning/milestones/desktop-usage-capture/notes/repair-gate.md
    sha256: ddde941a9108a8629cba27c41773ed3dfda3fe4ae06a7ddc5ca0f878bc924e9e
  - path: .planning/milestones/desktop-usage-capture/notes/repair-readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/repair-r1/BRIEF.md
    sha256: c5fe48b0d0b2668ac7dfd36af47c7b2b1ed12d086c73ebda168f0b1298ec3e6d
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/repair-r1/FINDINGS.md
    sha256: da9efab1fe7650fd99f3ed0303840175f47a5216e48a331473261f565c06ac57
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/repair-r1/brief.json
    sha256: 33d82f0c5e4ebd05acf0cb29d20e1009979eedda0c01bb16558052b73457039e
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/repair-r1/diff.patch
    sha256: b42546b2fe3027546f09ee3586eb8d2689708c6fc288df7bd4fa069957ac22da
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/repair-r1/review.md
    sha256: 868e9bdc0c726adf90e0b57921875ea009f3d1d44376d4d8762fe2043025540b
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/repair-r1/run.json
    sha256: aebb190b90858c5397300143049b0bc0a70957516b39e80c10a00292889e5d73
  - path: .planning/milestones/desktop-usage-capture/evidence/repair/capture.json
    sha256: 3323112c8f9b67cc7f6f712a8b212058a1532ff28781270b0edd2c8f15a7b1f4
---

# Claim

The macOS close run at a29cffd0 identified two integration defects beyond the focused checks in 002-phase-1.md and 003-phase-2.md. The corrected reference and legacy comparison exited 0 on beast-3.

## Gate output (verbatim)

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_from_gsd.py::test_a_converted_project_passes_the_phase_tools_check -vvv -q --tb=short -rfs -p no:cacheprovider
    exited 0
    1 passed in 4.68s

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_from_gsd.py::test_a_converted_project_passes_the_phase_tools_check -vvv -q --tb=short -rfs -p no:cacheprovider
    exited 1
    1 failed in 1.98s

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_from_gsd.py tests/test_tools.py::test_a_new_project_is_clean_after_sync_and_setup tests/test_tools.py::test_the_skill_check_can_be_limited_to_what_the_sync_delivered tests/test_usage_progress.py::test_desktop_route_guide tests/test_usage_journey.py::test_standalone_support_and_reviewed_deletion -q --tb=short -rfs -p no:cacheprovider
    exited 0
    59 passed in 59.56s

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_tools.py::test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch -q --tb=short -rfs -p no:cacheprovider
    exited 0
    1 passed in 4.99s

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_tools.py::test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch -vvv -q --tb=short -rfs -p no:cacheprovider
    exited 1
    1 failed in 3.73s

    uv run --no-project --python 3.14 --with pytest python -m pytest tests/test_tools.py::test_off_mode_matches_pre_milestone_phase_commands_with_a_side_branch tests/test_tools.py::test_desktop_usage_status tests/test_tools.py::test_desktop_usage_selected tests/test_tools.py::test_desktop_usage_synced tests/test_usage_progress.py::test_desktop_route_guide_example tests/test_usage_capture.py::test_desktop_counts_restart -q --tb=short -rfs -p no:cacheprovider
    exited 0
    11 passed in 111.55s (0:01:51)

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check && python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    exited 0

    bash devtools/ci_local.sh parity
    exited 0
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=03249242596b01d3e7d8473f285b00415f14171299c36067a7abdae4fc07b816

    reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/repair-REACH-START.json --summary
    exited 0
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

    plugins/dvtm/skills/components/scripts/components_index.py changed --base 06802686 --strict
    exited 0
    search rules: no new findings
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 06802686 (0680268): 18 file(s) differ; 0 to fix, 0 warning(s), 0 to reread

    review_tool.py run .planning/milestones/desktop-usage-capture/notes/reviews/repair-r1 --reviewer agy --wait
    exited 0

## Refuted premises

A link that resolves from GitHub and both installed guides can still fail after sync. The separate inline reference in the same sentence pointed the synced checker at a file under coders. The GSD conversion case exited 0 on 31a88c74 and 1 on a29cffd0. The 59 cases at 73b0008e exercise conversion, sync and the installed guidance after removing that inline reference. The canonical link and decision requirements remain intact.

The old status comparison did not allow the new object. It exited 0 on 31a88c74 and 1 on 73b0008e. Its complete diff contained only the four usage fields. At 0352f330 the test asserts all four fields for an unsynced legacy checkout, then compares the previous envelope and transitions exactly as before. Eleven checks including that test exited 0. The package version is 0.2.49 locally.

## Measured repair and review

The controller verified fresh entry and the matching observed stop for each repair. The separate private completion checks exited 0 for attempts 14 and 15 with four and five observations respectively. A redundant recheck of attempt 14 after switching phases refused stale scope. Its successful check was already retained before the switch. No prior binding was reused. The owner delegated the scope in notes/repair-gate.md. The runtime was unchanged.

One reviewer is one reviewer. Gemini via agy approved the repair diff through 0352f330 with no findings. The tool had truncated surrounding files. The paired offline probes, sync tests and legacy comparison establish the execution results. The digest-only change in check_behavior does not reuse ignored_inventory. Rechecked plugins.parity, plugins.release and subsystem.release.

## Boundary

This supplements the two earlier records without replacing them. Their focused results stand at their original commits. The first close review predates the repairs. The slow run remains on its original head and its failures require separate accounting at close.

## Open questions

None.

## Refactoring review

None needed. The canonical link already points to the exact section. The existing compatibility fixture now checks the added object and retains its full previous comparison.
