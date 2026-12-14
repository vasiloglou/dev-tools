# Phase 3 implementation usage

The owner authorized one supervised Codex driver at a time in the linked checkout. The controller used the driver's actual submit and terminal events. Each turn also checked entry inside the session before editing. The journal, session identifiers and raw traces stay private. Counts below come from the completed checks. Reasoning is included in output.

The released 0.2.14 command prefix is `python3.13 -B $P/skills/coders/scripts/usage_capture.py`. With private arguments redacted, each row used the following commands in order.

    arm --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-3
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-3 --harness codex --session PRIVATE
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-3 --harness codex --session PRIVATE --completed PRIVATE

| Work | Driver | Arm | Entry | Completed | Observations | Fresh input | Cache read | Cache write | Output | Reasoning | Unknown rows | Trace issues |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Red cases | codex/gpt-6.3-astra | 0 | 0 | 0 | 51 | 120022 | 5511936 | 0 | 21652 | 7930 | 0 | 0 |
| Plan review and approval | codex/gpt-6.3-astra | 0 | 0 | 0 | 103 | 204710 | 15823104 | 0 | 45656 | 10052 | 0 | 0 |
| Separate the offline fixture | codex/gpt-6.3-astra | 0 | 0 | 0 | 17 | 60766 | 774144 | 0 | 3771 | 659 | 0 | 0 |
| Component descriptions | codex/gpt-6.3-astra | 0 | 0 | 0 | 9 | 39268 | 311552 | 0 | 1926 | 48 | 0 | 0 |
| Repair the first review findings | codex/gpt-6.3-astra | 0 | 0 | 0 | 54 | 121470 | 5711232 | 0 | 20801 | 7842 | 0 | 0 |
| Final panel, ID and mention regressions | codex/gpt-6.3-astra | 0 | 0 | 0 | 39 | 80307 | 3017472 | 0 | 14753 | 6577 | 0 | 0 |
