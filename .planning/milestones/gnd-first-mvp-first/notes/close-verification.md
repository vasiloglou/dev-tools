# Close verification · 2026-12-16

The local product ends at 3670d1e5, version 0.2.51. The acceptance test correction ends at 9dcd1faf and record 008 at 1604e175. The full suite exited 1 on cbe059ed. Every observed failure and error has a successful focused recovery. There is no full-suite exit 0 claim on this branch. The proposed delegated disposition accepts focused recovery under the once-at-close cadence. Keep uncertainty about clean full runs and machine load explicit.

## Gates and affected consumers

All local tests ran via SSH on beast-3, macOS arm64 with Python 3.11.18 and pinned GND a3d23770ee9cff395b18614345e26040d0ffb7bf. The full run used the [scheduling amendment](close-scheduling.md). The original serial command in plan §9 was not executed. The amended run used all tests, eight workers and verbose outcomes. No timeout or test expectation was relaxed.

```sh
uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest tests -n 8 -v -rfs --tb=short -p no:cacheprovider --junitxml=../gnd-first-close.xml
```

```text
====== 65 failed, 6576 passed, 4 skipped, 16 errors in 8003.96s (2:13:23) ======
```

The 6,661 unique item results agree with the counts in the private XML report, SHA-256 9c12f7cb11737ab0bbf6f7ba73b2b89e4f42437bc54fa208f4b89e2b5b1da6ad. See [exceptions and recoveries](close/exceptions.tsv). The three macOS filename limitations and one explicitly opt-in live panel test were skipped. None occurs in the required population.

| Original cases | Reproduction and disposition |
|---|---|
| 16 hand-off setup errors | The temporary clone lacked plugins-v0.1.9. Restored existing release refs from the original repository, verified the historical reader SHA-256 49836ced0ebfb9526c4c1f457f8e8c150f711ba0e738a64ed113883ce9703fd9 and reran those exact 16 tests at cbe059ed. All exited 0. |
| 17 upgrade failures | Record 008. The prior catalog omitted the released standing rules. All 74 upgrade cases exited 0 on the staged tree of 3670d1e5, including two added edited-companion controls. All 71 release and CI caller cases exited 0 with the same product. |
| 2 acceptance failures | Record 008. A bare mock could not return the adoption setting pair. The copied phase tool now supplies the actual reader. Two direct and six neighboring cases including those two exited 0 on the staged tree of 9dcd1faf. |
| 33 controller failures | 29 explicit deadline failures, three uncertain launch refusals and one empty event assertion in synthetic fixtures. All 128 tests exited 0 serially at 9dcd1faf with the same Apple Git 2.54.0 selected directly. No controller changes. The failures are consistent with load. Causality for each case is unproved. |
| 11 routing guard failures | Two reproduced under load. Both exited 0 selecting the same Git binary directly. A 92-case rerun then had one refusal at the final reapproval and 91 successes. All 13 cases in the three affected groups then exited 0, including that recurrence. Retain sensitivity to timing as a residual. No guard changes. |
| 2 rehearsal failures | The shell lacked rg and returned 127. Adding the installed ripgrep directory to the command path gave 15 of 15 at 9dcd1faf. |

```sh
PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_usage_controller.py
PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_guard.py
PATH="/Library/Developer/CommandLineTools/usr/bin:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_guard.py -k 'test_c2_pending_and_approved_same_write or test_pr135_roadmap_lifecycle or test_approval_survives_metadata_but_never_rebinds_a_changed_plan'
PATH="/Applications/ChatGPT.app/Contents/Resources/codex-cli/codex-path:$PATH" uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_workflow_routing_rehearsal.py::test_fresh_native_file_provenance
```

F5 reconciliation uses the item ID, never the suite exit alone. The five phases had 354 distinct retained IDs before recovery. The [40 distinct focused selections](close/selected.txt) collected 807 distinct cases including all 354. Each line records ordinal, count, SHA-256 of sorted LF-terminated IDs and command. All 807 executed successfully during the full run. The [supplement](phase-5/compatibility.ids) adds 151 checks with 45 overlapping. Of the 913 distinct [affected cases](close/affected.tsv), 892 succeeded in the full run, 19 needed repairs and two were added for the prior digest. All 151 supplemental cases succeeded in their complete focused groups. No required case was skipped or left unobserved.

The following plan commands exited 0 on cbe059ed and again at 3670d1e5. The subsequent test-only fixture edit is outside these selectors. The final observations were 71 core cases, six adoption cases and paired parity with 8 solo, 12 dual, 197 paths, 56 executable pairs and no skips. The final parity digest was 2e7226fa31d8e67ede4136a6f2f4e8c7a49813d57fb7e500352ab091ec5020dc.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k gnd_first_core
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'installed_adoption or gnd_first_adoption'
bash devtools/ci_local.sh parity
```

[Hosted phase checks](https://github.com/vasiloglou/dev-tools/actions/runs/49680733076/job/153029019888) succeeded only for the original published PR #169 head a9648259. The hosted matrix was skipped. Local evidence is separate. The owner authorized no publication.

## Independent coverage

The released helper's status check exited 0 on plan-r1 and the five complete phase packets. The replaced phase-1-r1 exited 1 on the current tree due to later edits and earns no product credit. The retained transport finding was resolved with the owner-authorized phase-1-r2. Each completed implementation review used explicit files under the helper's spec subject. Those were diff reviews. Of 18 findings in those five rounds, 15 were fixed and three rejected after reproduction attempts. No open blocker. The close review is a separate judgment. It includes the full supplemental authored diff and a verified manifest of the four rendered paths. It cannot establish an independent reread of every earlier repair or generated copy.

Plan review F1–F2 were rejected. F3 and F6 were covered by 003, F4 by 004, F7 by 005, F8 by 006 and the receipt checks, and F9 by 007 with the contrary model and complete tree comparison. F5 is measured below. The approved original plan SHA-256 is df4ea39f9d01c3dfe4cb73ab40a8765dc32853fdb838a1f1b69976388cee09b6. All 189 numbered evidence references in 001–008 matched their SHA-256 at each recording commit. The ordinary record protocol retains the owner's Gemini selection. The released native verifier requires Claude for a Codex driver. No native completion or attestation is claimed.

## Question sweep

| Source | Disposition and evidence |
|---|---|
| Plan Q1 · Which project selection and rollback boundaries were verified? | Closed by 004, 007 and 008. No setting defaults to Legacy. Preview does not write. Incremental selection identified the affected decisions. Native covered the new unit. Changing the default left approved work bound to its earlier selection and evidence. Explicit first, extend and new permissions remained separate. Reversing the setting did not undo an application. On disposable libraries the inverse restored every original path, mode and digest and the baseline calls. Drift and residuals blocked success. |
| Plan Q2 · Which decisions still require host logic and why? | Closed by 003–007. Pinned GND judges supported prerequisites, repair evidence and renewal. Git and filesystem identity, structured parsing, completeness of supplied observations, invocation and display remain with the host. The owner determines affected scope, evidence provenance and any unsupported external boundary. Missing proof or an unavailable required judgment holds. No second renewal policy runs in the adapter. |
| Plan Q3 · What historical inputs and consumer layouts remain unverified? | Closed as a bounded claim. Record 005 compared all 244 direct numbered records at 6746c007 with four installed readers. It did not assess arbitrary Markdown or retroactively validate old approvals. Records 004 and 007 cover isolated layouts. Both plugins ran both workflows with both harness paths. The library sync exercised roadmap with both harnesses and a standalone resolver. Live clients, independent consumer repositories, other historical releases, aliases beyond those tested and the hosted merge matrix remain outside local evidence. Record 008 covers only the supported upgrade population. |
| Records 001 and 002 | No open question. The corrected station preserved the ruling and original plan digest. |
| Record 003 · cost-source | Closed by 003 and 004. Of 1,678 source additions against 400, replay evidence used 612 and the component index 413. The remaining 653 included both approval adapters and paired delivery. Phase 2 narrowed the change to an existing selection reader and allowed for evidence separately. The 2,287 source additions included 1,513 replay lines and fit the revised estimate. |
| Records 004, 005, 006, 007 and 008 | No separate question. Their references to the plan and cost-source are answered above. |

## Refuted premises and refactoring

Retire the assumed hook inheritance and transport completeness in 003. The owner selected a measured controller, then one replacement with confirmed end markers. The scanner required a changed-proof check. Record 004 corrected the first missing wave prerequisite and distinguished an old approval from missing current evidence. Record 005 corrected assumptions about annotations, split calls, argument order and body aliases. Record 006 showed why a denial alone cannot verify attribution and which fixture reads occur. Record 007 distinguished two rollbacks. Record 008 corrected prior-release recognition and the incomplete test double. Each correction has a recorded implementation or verification response. No change to the six rules or original plan text is required. The separate scheduling amendment preserves the original selection.

The shared record reader deferred by 003 was delivered in 005. Retire moving unrelated phase commands as outside this milestone. Records 004–008 describe the retained readers and executed refactors. No unassigned refactor remains.

Compact review includes the exceptions. The larger affected table and selection list are summarized above. Their local digests follow.

    331cf54693d621c04601ca0f40956245ca5278a7d79395aa56fed2df2c5675cd  affected.tsv
    53fcc20ca0ae653bcb7c30a00ab242cdd1cbe5ce86813a927df33de9f228c3e6  exceptions.tsv
    cb48fdb7349622c7b8751fd885bc7bd1b0f0d01dd999aad920022cde0261c577  selected.txt

End of verification. Coverage marker GND-CLOSE-913-81-4.
