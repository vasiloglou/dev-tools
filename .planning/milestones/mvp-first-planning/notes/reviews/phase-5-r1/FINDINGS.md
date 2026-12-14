# Phase 5 review findings

Gemini 4 Neon requested changes on 9eff7a97. One reviewer is one reviewer. The coordinator reproduced the comparisons using the installed dvtm reader and a disposable merge history.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | First-parent replay omits the merge delta | no | hardening | rejected | — | On Git 2.54.0 a plan committed at A was edited on a side branch and merged with --no-ff at M. retained_drafts returned the approved bytes at A and the edited bytes at M. The final revision equaled HEAD. This checks the local Git behavior only. |
| F2 | A native approval refusal escapes the cost reader | no | hardening | rejected | — | The installed adapter defines Refusal(ValueError). The subclass check returned True and estimate_actual catches ValueError around estimate_history. |
| F3 | Reactivating three deferred IDs hides their transfers | yes | blocking | fixed | 414cc110 | test_planning_growth_r1_regression_reactivated confirms three distinct transfers against the initial version and one against the previous draft. |
| F4 | A rejected dated ruling supplies an estimate | yes | blocking | fixed | 414cc110 | test_estimate_actual_r1_regression_prose refuses a REJECTED suffix. The spec guidance states the supported decision forms. |
| F5 | Markdown examples can alter scope, sections, gate totals and §10 estimates | yes | blocking | fixed | 414cc110 | test_planning_growth_r1_regression_sections, roadmap_files and the prose controls isolate fences, section boundaries and files, including a misplaced estimate under §9. |

| Round | Seat | Findings | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 5 | No previous repair | 3/5 | Incorrect approval evidence | CHANGES_REQUESTED |

No completeness majority or trend. One focused repair review remains. Keep the reserved line syntax and document section boundaries. The reviewer had a static packet and could not check the Refusal definition or upstream roadmap writes. In the source, tests_approved runs dedup_init. Only plan_approved publishes the plan-set manifest and updates the state pointer after checking all accepted plans.

The focused round confirmed the original repairs by inspection and found two other heading regressions. See [round 2](../phase-5-r2/FINDINGS.md).
