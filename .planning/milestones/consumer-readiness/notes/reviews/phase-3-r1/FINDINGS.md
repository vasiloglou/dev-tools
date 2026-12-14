# Phase 3 · First review

The high-effort Gemini reviewer identified the last test file, tests/test_sync.py. The authored patch covers 715b1423 through 0c52a9fb. The static review did not execute probes or inspect generated copies, reach evidence or unchanged dependencies. Test commit 57fa4500 supplies 48 additional cases. The focused run exited 1 with 20 failing regressions and 28 successful controls. A separate control selection exited 0 on 41 cases.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Existing hook choice masks exception | yes | blocking | fixed | ec53df1d | r1_f1 checks a specific authorized phase after reconciliation, plus wrong scopes. |
| F2 | Override follows unused alias | no | blocking | rejected | — | r1_f2 tested both route modes with a metadata trap. The selected directory was honored. The positive control exited 96. |
| F3 | Valid nested alias | yes | blocking | fixed | ec53df1d | r1_f3 rejected an internal parent hop. Six unsafe cases remain refused. |
| F4 | Dirty ownership ignored | yes | blocking | fixed | ec53df1d | r1_f4 covers removed, staged, malformed, changed and redirected policy and stale preview. |
| F5 | Strict omissions | yes | blocking | fixed | ec53df1d | r1_f5 isolated the required omissions from unrelated units which already caused exit 5 in the reported example. |
| F6 | Plugin version fails round trip | yes | blocking | fixed | ec53df1d | r1_g1 wrote a leading-zero version then refused its own file. Test non-ASCII digits too. |
| F7 | Malformed input exceptions | no | hardening | rejected | — | r1_g2 returned the controlled refusal on the malformed document classes. |
| F8 | Unknown feature in schema 1 | no | completeness | rejected | — | r1_g3 requires refusal for a tenth unsupported identifier. New requirements within the current inventory remain detectable. |
| F9 | Legacy decline renewal | yes | blocking | fixed | ec53df1d | r1_g4 changes the requirement revision independently of inventory-only drift. |
| F10 | Symlinked source loses warning | no | hardening | rejected | — | r1_g5 retained the warning on the actual resolved sync path. |
| F11 | Canonical argument constraint | yes | hardening | rejected | — | r1_g6 confirms strict ancestors are intentional. Document the canonical path. |
| F12 | HEAD-only policy attributed to target | yes | blocking | fixed | ec53df1d | r1_g7 isolates the target and merge base from the later policy. |
| F13 | Wrong workflow for disabled client | no | hardening | rejected | — | r1_g8 shows no eligibility or acknowledgement. A proposal or enabled mismatch refused. |
| F14 | Explicit sync with custom destination | yes | blocking | fixed | ec53df1d | r1_g9 covers omitted entry and moved destination under a saved route. |

The reviewer numbered two separate lists from 1. F1–F5 correspond to Defects 1–5. F6–F14 correspond to Potential gaps 1–9, in order. One substantive round. Eight accepted blockers among fourteen reported items. No prior Phase 3 review repair created these findings. The ceiling is two per gate and sixteen overall. Stop on a majority of findings caused by repairs, majority completeness, or two consecutive flat or rising counts with declining severity. Settle runtime facts with regression cases.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Gemini | 14 | 0/14 | 8/14 | blocking | CHANGES_REQUESTED |
