# Phase 5 review findings

Gemini 4 Neon requested changes on 9eff7a97. One reviewer is one reviewer. The coordinator reproduced the comparisons using the installed dvtm reader and a disposable merge history.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | First-parent replay omits the merge delta | no | hardening | rejected | — | On Git 2.54.0 a plan committed at A was edited on a side branch and merged with --no-ff at M. retained_drafts returned the approved bytes at A and the edited bytes at M. The final revision equaled HEAD. This checks the local Git behavior only. |
| F2 | A native approval refusal escapes the cost reader | no | hardening | rejected | — | The installed adapter defines Refusal(ValueError). The subclass check returned True and estimate_actual catches ValueError around estimate_history. |
| F3 | Reactivating three deferred IDs hides their transfers | yes | blocking | open | — | Changing csv from deferred to producer phase-1 with consumer phase-2 gave four empty change sets. |
| F4 | A rejected dated ruling supplies an estimate | yes | blocking | open | — | The dated decision followed by REJECTED returned True. Noncanonical headers and uppercase digests may safely remain unknown. |
| F5 | Markdown examples can alter scope, sections, gate totals and §10 estimates | yes | blocking | open | — | A fenced estimate or a fenced # 11 items heading hid the real estimate. A fenced phase became real. A Verification heading in one plan counted an unrelated table in the next. |

| Round | Seat | Findings | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| 1 | Gemini 4 Neon | 5 | No previous repair | 3/5 | Incorrect approval evidence | CHANGES_REQUESTED |

No completeness majority or trend. One focused repair review remains. Keep the reserved line syntax and document section boundaries. The reviewer had a static packet and could not check the Refusal definition or upstream roadmap writes. In the source, tests_approved runs dedup_init. Only plan_approved publishes the plan-set manifest and updates the state pointer after checking all accepted plans.
