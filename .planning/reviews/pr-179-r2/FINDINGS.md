# PR 179 · AGY supplemental review

The full PR packet was truncated in round 1. This review read all four named inputs for d04e30f7. AGY requested changes. One of three findings targeted the preceding repair. The other two concern the original verifier and fence handling.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Non-list punctuation treated as a numbered list | yes | blocking | fixed | cbe18adb | The 3.x and 1.py continuation lines and 2)**3 expression failed in test_plan_triage_numbered_findings_prose. Require list spacing while retaining malformed bold marker checks. |
| F2 | Native ambiguous findings lose their diagnostic | yes | hardening | fixed | cbe18adb | test_verified_native_declarations returned BAD_REVIEW on both exports. The native check now preserves FINDINGS and its message. The speculative traceback in ordinary status was not reproduced. Only plan_rows calls declarations there and it handles ValueError. |
| F3 | Four-space fenced examples leak explicit IDs | yes | blocking | fixed | cbe18adb | The F9 example failed on the installed helper. The 12-item live and replay case now embeds a fence under item 10. The prose tests also cover a dedent after a nested fence. |
