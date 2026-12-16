---
milestone: gnd-first-mvp-first
station: milestone close
skill: dvtm:process-milestone
scope: close
date: 2026-12-16
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core"
    exit: 0
    output: "cbe059ed, 71 passed in 690.45s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core"
    exit: 0
    output: "3670d1e5, 71 passed in 1267.53s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or gnd_first_adoption'"
    exit: 0
    output: "cbe059ed, 6 passed in 219.25s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or gnd_first_adoption'"
    exit: 0
    output: "3670d1e5, 6 passed in 344.51s"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "cbe059ed, 56 executable pairs, 0 skipped"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "3670d1e5, 56 executable pairs, 0 skipped"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -v --tb=short 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[not json]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[{\"path\":\"out25/\",\"kind\":[]}]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[{\"path\":\"out25/\",\"kind\":{}}]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[rest4]' 'tests/test_handoff.py::test_t10b_a_bullet_an_older_version_printed_over_two_lines_withholds_ready' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[/]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[.]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[out25/../..]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[./]' 'tests/test_handoff.py::test_t14b_a_bullet_whose_path_names_no_file_in_the_checkout_withholds_ready' 'tests/test_handoff.py::test_t15_a_path_the_file_system_refuses_to_look_up_is_missing_and_never_raises' 'tests/test_handoff.py::test_t19_a_rest_line_without_its_cut_line_withholds_ready' 'tests/test_handoff.py::test_released_reader_checks_new_inventory_display[3]' 'tests/test_handoff.py::test_released_reader_checks_new_inventory_display[30]'"
    exit: 0
    output: "16 passed in 12.63s after restoring existing refs"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_reach_upgrade.py"
    exit: 0
    output: "74 passed at the staged upgrade tree"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k \"acceptance_decision_parsed_once or acceptance_expected_only_note or acceptance_observations_and_replay\""
    exit: 0
    output: "6 passed on the corrected fixture"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_ci_local.py tests/test_release_plugins.py"
    exit: 0
    output: "71 passed"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-claude]'"
    exit: 1
    output: "2 failed"
  - command: "PATH=\"/Library/Developer/CommandLineTools/usr/bin:$PATH\" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short 'tests/test_workflow_routing_guard.py::test_c2_pending_and_approved_same_write[phase-codex]' 'tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan[comment-claude]'"
    exit: 0
    output: "2 passed"
  - command: "PATH=\"/Library/Developer/CommandLineTools/usr/bin:$PATH\" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_guard.py"
    exit: 1
    output: "1 failed, 91 passed"
  - command: "PATH=\"/Library/Developer/CommandLineTools/usr/bin:$PATH\" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_guard.py -k 'test_c2_pending_and_approved_same_write or test_pr135_roadmap_lifecycle or test_approval_survives_metadata_but_never_rebinds_a_changed_plan'"
    exit: 0
    output: "13 passed, 79 deselected"
  - command: "PATH=\"/Library/Developer/CommandLineTools/usr/bin:$PATH\" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_usage_controller.py"
    exit: 0
    output: "128 passed"
  - command: "PATH=\"/Applications/ChatGPT.app/Contents/Resources/codex-cli/codex-path:$PATH\" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_rehearsal.py::test_fresh_native_file_provenance"
    exit: 0
    output: "15 passed"
  - command: "gh pr checks 169"
    exit: 0
    output: "Phase checks succeeded on a9648259, hosted matrix skipped"
  - command: "git ls-remote origin refs/heads/main refs/heads/codex/gnd-first-mvp-first"
    exit: 0
    output: "main 0d47df77, PR head a9648259"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/plan-r1\""
    exit: 0
    output: "reviewed bytes retained"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-1-r1\""
    exit: 1
    output: "truncated round superseded, later edits unreviewed by this packet"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-1-r2\""
    exit: 0
    output: "reviewed bytes retained"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-2-r1\""
    exit: 0
    output: "reviewed bytes retained"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-3-r1\""
    exit: 0
    output: "reviewed bytes retained"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-4-r1\""
    exit: 0
    output: "reviewed bytes retained"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/phase-5-r1\""
    exit: 0
    output: "reviewed bytes retained"
  - command: "PATH=\"/Library/Developer/CommandLineTools/usr/bin:$PATH\" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_guard.py"
    exit: 0
    output: "9dcd1faf 92 passed in 76.59s (0:01:16)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -v --tb=short 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[not json]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[{\"path\":\"out25/\",\"kind\":[]}]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[[{\"path\":\"out25/\",\"kind\":{}}]]' 'tests/test_handoff.py::test_t7_t8_an_unreadable_or_short_rest_line_is_treated_as_absent[rest4]' 'tests/test_handoff.py::test_t10b_a_bullet_an_older_version_printed_over_two_lines_withholds_ready' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[/]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[.]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[out25/../..]' 'tests/test_handoff.py::test_t14_a_rest_path_that_names_no_file_in_the_checkout_is_treated_as_damaged[./]' 'tests/test_handoff.py::test_t14b_a_bullet_whose_path_names_no_file_in_the_checkout_withholds_ready' 'tests/test_handoff.py::test_t15_a_path_the_file_system_refuses_to_look_up_is_missing_and_never_raises' 'tests/test_handoff.py::test_t19_a_rest_line_without_its_cut_line_withholds_ready' 'tests/test_handoff.py::test_released_reader_checks_new_inventory_display[3]' 'tests/test_handoff.py::test_released_reader_checks_new_inventory_display[30]'"
    exit: 0
    output: "9dcd1faf ============================= 16 passed in 13.44s =============================="
  - command: "PATH=\"/Library/Developer/CommandLineTools/usr/bin:$PATH\" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core"
    exit: 0
    output: "9dcd1faf 71 passed, 1039 deselected in 498.64s (0:08:18)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" run \"$N/reviews/close-r1\" --reviewer agy --wait"
    exit: 0
    output: "CHANGES_REQUESTED"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$N/reviews/close-r1\""
    exit: 0
    output: "4 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 31a88c74"
    exit: 0
    output: "11 commits checked, 0 refused"
  - command: "ruling: delegated (auto=true) approved .planning/milestones/gnd-first-mvp-first/notes/close-ruling.md sha256 ac00322649c6aad1ddf0639c05ebfffe6dc8c34f0c04407bcc9db542cc8a7e7e"
    exit: "n/a -- ruling"
    output: "Local close with recorded recoveries and residuals"
slow_gate:
  command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests -n 8 -v -rfs --tb=short -p no:cacheprovider --junitxml=../gnd-first-close.xml"
  exit: 1
  output: "65 failed, 6576 passed, 4 skipped, 16 errors in 8003.96s (2:13:23)"
evidence:
  - path: .planning/milestones/gnd-first-mvp-first/notes/gnd-first-mvp-first-plan.md
    sha256: df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6
  - path: .planning/milestones/gnd-first-mvp-first/001-plan.md
    sha256: a7527e64ccae225edc496e9cc16658bb584702d68fc6ea59791d8add994bd9ed
  - path: .planning/milestones/gnd-first-mvp-first/002-plan.md
    sha256: 6d7c98b1d0c3721b0e745aa760c52e4e1b6115c5b5303d62457110f6e5684c68
  - path: .planning/milestones/gnd-first-mvp-first/003-phase-1.md
    sha256: d4e70091938f830b3267f3b1bf2bf8964b03fda2bd561070e1fbaa4bd70bb91a
  - path: .planning/milestones/gnd-first-mvp-first/004-phase-2.md
    sha256: 5c65387e0f09a6e0a0f222ef1ecc7848505fc049d87ac7b9232dcf48d3b9f852
  - path: .planning/milestones/gnd-first-mvp-first/005-phase-3.md
    sha256: 3c5c95d8443e69da537933b73a7b02b78fa2a74cc3435c822aee7413d75eb267
  - path: .planning/milestones/gnd-first-mvp-first/006-phase-4.md
    sha256: 84bdc48faa95efda2cd3434d592cb9636afc34b2a150d6ccdd3911be91b99366
  - path: .planning/milestones/gnd-first-mvp-first/007-phase-5.md
    sha256: f72cdd68104c80e4a3aa7e2feb7b6f37bc854624f346af35d7b4198473c02c60
  - path: .planning/milestones/gnd-first-mvp-first/008-phase-5.md
    sha256: f0ba5321333a6028f720570d19641dc85b7ac695d67184f9af55db2d1e0ade1e
  - path: .planning/milestones/gnd-first-mvp-first/notes/auto-intake.md
    sha256: 07c65f68b1b69d250bda35ef7705f21c6f492000b513425f26cf37fd6f8cee9a
  - path: .planning/milestones/gnd-first-mvp-first/notes/close-scheduling.md
    sha256: e70864defe71623957dffea08c08953955c1a9610d75326562dcbe65c67fe227
  - path: .planning/milestones/gnd-first-mvp-first/notes/close-verification.md
    sha256: fb30f5458862bb053ea9406b5e40ca1188082ab033f958428cb6b2b6f2259760
  - path: .planning/milestones/gnd-first-mvp-first/notes/close/affected.tsv
    sha256: 331cf54693d621c04601ca0f40956245ca5278a7d79395aa56fed2df2c5675cd
  - path: .planning/milestones/gnd-first-mvp-first/notes/close/exceptions.tsv
    sha256: 53fcc20ca0ae653bcb7c30a00ab242cdd1cbe5ce86813a927df33de9f228c3e6
  - path: .planning/milestones/gnd-first-mvp-first/notes/close/project-evidence.patch
    sha256: f4a848a9c332baa50d1dbc99a34a7e7d8114794c0f610fdb43e44809202db713
  - path: .planning/milestones/gnd-first-mvp-first/notes/close/recovery.md
    sha256: 3a1e943d76f4223ffe1b5104ee80b4a545d8843cd36d78964823b5efbc8907e5
  - path: .planning/milestones/gnd-first-mvp-first/notes/close/repair-inventory.tsv
    sha256: 3a56709cea6fb8b60bd3cea7fae453aa469a3689d0e38758f927030b231c505c
  - path: .planning/milestones/gnd-first-mvp-first/notes/close/selected.txt
    sha256: cb48fdb7349622c7b8751fd885bc7bd1b0f0d01dd999aad920022cde0261c577
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/BRIEF.md
    sha256: 115ca3cc1385b109f4f23334cfd58a11abdfd34b01037e2d002cfcde4e161fa8
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/FINDINGS.md
    sha256: 454ed2a3f45e48b238ca001b9e0a4fd0bd4d020e17d3a6612c1ec2213e06690f
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/brief.json
    sha256: 3f50ba6a8e36c02a3f5dffe0745a75cb40e121c1cf41a761c5dede83d2e3bcc5
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/review.md
    sha256: ff67f3f8056eeea717095cdf28e9cd98e5fc02c64ec32bd72c328fdce92d93ed
  - path: .planning/milestones/gnd-first-mvp-first/notes/reviews/close-r1/run.json
    sha256: ee25d6ccda407d5bd0727677492c5a6ccbce25b84af5ec15da1b12e44046c9e1
  - path: .planning/milestones/gnd-first-mvp-first/notes/close-delegation.md
    sha256: e125f9c6f39d02510c935e45d5172c4fd3008fd4263a9a281d21b689bae0a07d
  - path: .planning/milestones/gnd-first-mvp-first/notes/close-ruling.md
    sha256: ac00322649c6aad1ddf0639c05ebfffe6dc8c34f0c04407bcc9db542cc8a7e7e
---

# Claim

The delegated [ruling](notes/close-ruling.md) closes all five phases locally with focused recoveries. The full run exited 1 on cbe059ed. All 81 failing or errored items subsequently succeeded in focused runs. The final product is 3670d1e5 and the last test correction is 9dcd1faf.

## Milestone records

[Plan approval](001-plan.md) and [corrected station](002-plan.md) bind the [original plan](notes/gnd-first-mvp-first-plan.md). The owner delegated the subsequent rulings. See [scanner and prerequisites](003-phase-1.md), [selection and resume](004-phase-2.md), [record grammar](005-phase-3.md), [repair challenges](006-phase-4.md), [library adoption](007-phase-5.md) and [compatibility corrections](008-phase-5.md). The two records for phase 5 preserve the sequence of results.

## Gate output (verbatim)

```text
====== 65 failed, 6576 passed, 4 skipped, 16 errors in 8003.96s (2:13:23) ======
71 passed, 1039 deselected in 498.64s (0:08:18)
6 passed, 106 deselected in 344.51s (0:05:44)
plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=2e7226fa31d8e67ede4136a6f2f4e8c7a49813d57fb7e500352ab091ec5020dc
92 passed in 76.59s (0:01:16)
```

On 2026-12-16 under the [owner's intake](notes/auto-intake.md) and [close delegation](notes/close-delegation.md) the ruling was as follows.

> Delegated (auto=true) approved local close of gnd-first-mvp-first on the reviewed branch with the recorded focused recoveries and residuals.

All local CI ran on beast-3. The [schedule](notes/close-scheduling.md) kept one full run, using eight workers. The three commands from §9 exited 0 on cbe059ed and again on 3670d1e5. The later test-only change triggered a further core replay at 9dcd1faf. Read [the verification](notes/close-verification.md) together with [the supplemental evidence](notes/close/recovery.md), [affected cases](notes/close/affected.tsv) and [exceptions](notes/close/exceptions.tsv). All 354 original recorded IDs appeared among 807 selected successes. The supplemental 151 checks overlapped 45. All 913 distinct affected cases have successful observations. P denotes installed dvtm 0.2.45 and N this milestone's notes.

## Review and dispositions

Gemini at high effort confirmed the final marker of the 14-file [close brief](notes/reviews/close-r1/BRIEF.md). The [verdict](notes/reviews/close-r1/review.md) was CHANGES_REQUESTED. The [ledger](notes/reviews/close-r1/FINDINGS.md) records all four findings as fixed in 0062cb94. F1 retained the guard recurrence and obtained a clean 92-case module result. F2 accounted for all 790 cumulative source additions. F3 supplied exact commands and results, including the additional hand-off and core replays. F4 verified the 0.2.45 standing rules digest in both plugins. Recovery was verified by the supervisor. No further reviewer opinion was authorized. The owner-selected Gemini reviews are recorded under the ordinary protocol.

## Question sweep

| Source | Disposition and evidence |
|---|---|
| Plan Q1 · Which project selection and rollback boundaries were verified? | Closed by 004, 007 and 008. No setting defaults to Legacy. Preview does not write. Incremental selection identified the affected decisions. Native covered the new unit. Changing the default left approved work bound to its earlier selection and evidence. Explicit first, extend and new permissions remained separate. Reversing the setting did not undo an application. On disposable libraries the inverse restored every original path, mode and digest and the baseline calls. Drift and residuals blocked success. |
| Plan Q2 · Which decisions still require host logic and why? | Closed by 003–007. Pinned GND judges supported prerequisites, repair evidence and renewal. Git and filesystem identity, structured parsing, completeness of supplied observations, invocation and display remain with the host. The owner determines affected scope, evidence provenance and any unsupported external boundary. Missing proof or an unavailable required judgment holds. No second renewal policy runs in the adapter. |
| Plan Q3 · What historical inputs and consumer layouts remain unverified? | Closed as a bounded claim. Record 005 compared all 244 direct numbered records at 6746c007 with four installed readers. It did not assess arbitrary Markdown or retroactively validate old approvals. Records 004 and 007 cover isolated layouts. Both plugins ran both workflows with both harness paths. The library sync exercised roadmap with both harnesses and a standalone resolver. Live clients, independent consumer repositories, other historical releases, aliases beyond those tested and the hosted merge matrix remain outside local evidence. Record 008 covers only the supported upgrade population. |
| Records 001 and 002 | No open question. The corrected station preserved the ruling and original plan digest. |
| Record 003 · cost-source | Closed by 003 and 004. Of 1,678 source additions against 400, replay evidence used 612 and the component index 413. The remaining 653 included both approval adapters and paired delivery. Phase 2 narrowed the change to an existing selection reader and allowed for evidence separately. The 2,287 source additions included 1,513 replay lines and fit the revised estimate. |
| Records 004, 005, 006, 007 and 008 | No separate question. Their references to the plan and cost-source are answered above. |

## Refactoring review

The shared reader deferred in record 003 was delivered in 005. Moving unrelated commands is outside the approved scope. Records 004–008 document the selected readers, retained decision owners and executed refactors. No deferred refactor needs an additional owner.

## Refuted premises

Retire the assumed hook inheritance and transport completeness in 003. The owner selected a measured controller, then one replacement with confirmed end markers. The scanner required a changed-proof check. Record 004 corrected the first missing wave prerequisite and distinguished an old approval from missing current evidence. Record 005 corrected assumptions about annotations, split calls, argument order and body aliases. Record 006 showed why a denial alone cannot verify attribution and which fixture reads occur. Record 007 distinguished two rollbacks. Record 008 corrected prior-release recognition and the incomplete test double. Each correction has a recorded implementation or verification response. No change to the six rules or original plan text is required. The separate scheduling amendment preserves the original selection.

The original remote clone lacked a historical release tag and rg on PATH. Serial execution of one file does not isolate a host. The full run took over two hours and reported errors even though earlier focused checks succeeded.

## Boundary -- what this result did NOT establish

No second full run was made. Accept residual timing sensitivity in the controller and write guard. The exact guard exception was suppressed. The approved-case reruns showed no repeatable decision defect. Three macOS filename cases and one opt-in live panel case were skipped outside the required set. The local close does not attest a native Claude review, a live consumer, a clean hosted matrix or a published release.

## Integration boundary

The [published PR](https://github.com/vasiloglou/dev-tools/pull/169) remains at a9648259. Local gates used the original target and merge base 31a88c74. During the run [PR #170](https://github.com/vasiloglou/dev-tools/pull/170) moved main to 0d47df77. A read-only three-way comparison with git merge-file -p found overlaps requiring resolution in .devtools/components/COMPONENTS.md, .devtools/reach-evidence.json, devtools/PLUGIN_VERSION, devtools/ci_local.sh and devtools/release_plugins.py. Generated files need regeneration on integration. The owner retains branch integration and publication. Before publishing, reconcile the new CI and parity work, regenerate the paired packages and index, refresh the replay evidence and run the affected checks against the current target. No merge or change of target was performed here.

## Open questions

None.
