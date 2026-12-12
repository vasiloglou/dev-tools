# Phase 1 recovery findings ledger

Claude Code exited 0 with `CHANGES_REQUESTED` and 12 findings. The independent checkout retains the exact paths of the 117 inputs named in the brief. This ledger distinguishes confirmed behavior from causal hypotheses. No open product findings or acceptance requirements were waived.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Claude's implicit intake or its inspection was denied. | yes | blocking | open | | Verified Skill denials in all eight Claude roadmap streams. Cause of the difference from milestone Skill calls remains unverified. A denied attempt does not establish successful intake. |
| F2 | Explicit Codex execution loads intake first. | yes | blocking | open | | Both streams show intake, then the explicit execution skill and a successful phase-state read. The generated guidance makes no explicit invocation exception. |
| F3 | The collector loses a skill read when another operand makes the command fail. | yes | completeness | open | | Codex mixed case 2 emitted the selected skill and inspected successfully. The file-read command returned 1 for a mistyped sibling path. Original score retained. |
| F4 | Six normalized observations depend on reconstructed initial state. | yes | completeness | open | | The reviewer and driver independently reconstructed equal bytes, modes, index, HEAD and refs at umask 077. A diagnostic reconstruction without the original umask yielded false mode changes. No calls were repeated. |
| F5 | The 282-test log predates the exact reviewed snapshot. | yes | completeness | open | | The final test file has 80 tests. The exact combined gate was rerun separately under pinned GND. See the recovery gate note. |
| F6 | Nested and custom sync paths do not resolve consistently. | yes | blocking | open | | Reproduced nested apply exiting 0 with a nonexistent default inspection path, and arbitrary custom location exiting 1. Actual discoverability of arbitrary destinations remains unproven. |
| F7 | Codex-only trees still contain Claude-specific gate and component paths. | yes | blocking | open | | Verified in the actual mixed fixture's delivered gates.json and Components skill. |
| F8 | Several approved outcomes are absent from the executable corpus. | yes | completeness | open | | The concurrent conflict, wrong namespace and valid-root expected keys remain unused. The review reproduced the concurrent behavior manually. |
| F9 | The recovery note's signature-only comparison no longer holds against the subsequent corpus. | yes | completeness | open | | Exact original digest verifies. Five original red failures report an undefined helper parameter. The signature-only comparison addressed the first green corpus before this recovery expanded it. |
| F10 | The normalizer recognizes a limited set of skill reads and delegation spellings. | yes | hardening | open | | The review reproduced omissions using synthetic events. The replacement traces did not contain those variants. |
| F11 | Newly created guidance and opt-in files ignore a restrictive umask. | yes | hardening | open | | A fresh Claude instruction file had mode 0644 after reapplying under umask 077. |
| F12 | The import matcher misclassifies some list and punctuation forms. | yes | hardening | open | | Source scanner skips list-indented continuation. Actual Claude import evaluation of punctuation and comments was not measured. |
