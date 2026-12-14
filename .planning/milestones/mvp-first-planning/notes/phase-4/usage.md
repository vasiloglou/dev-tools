# Phase 4 implementation usage

The owner authorized one supervised Codex driver at a time in the linked checkout. The controller used the driver's actual submit and terminal events. Each turn also checked entry inside the session before editing. The journal, session identifiers and raw traces stay private. Counts below come from the completed checks. Reasoning is included in output.

The released 0.2.14 command prefix is `python3.13 -B $P/skills/coders/scripts/usage_capture.py`. With private arguments redacted, each row used the following commands in order.

    arm --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-4
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-4 --harness codex --session PRIVATE
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-4 --harness codex --session PRIVATE --completed PRIVATE

| Work | Driver | Arm | Entry | Completed | Observations | Fresh input | Cache read | Cache write | Output | Reasoning | Unknown rows | Trace issues |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original premise and gap controls | codex/gpt-6.3-astra | 0 | 0 | 0 | 29 | 76296 | 1951744 | 0 | 10658 | 3582 | 0 | 0 |
| Evidence readers, guidance and paired installations | codex/gpt-6.3-astra | 0 | 0 | 0 | 69 | 146318 | 8202240 | 0 | 26757 | 6592 | 0 | 0 |
| Independent decisions and literal note paths | codex/gpt-6.3-astra | 0 | 0 | 0 | 45 | 107276 | 4197120 | 0 | 17115 | 7999 | 0 | 0 |
| Isolate plan checks and disposable maintenance | codex/gpt-6.3-astra | 0 | 0 | 0 | 32 | 79309 | 2294656 | 0 | 8079 | 1323 | 0 | 0 |
| Check note paths before initialization | codex/gpt-6.3-astra | 0 | 0 | 0 | 24 | 61835 | 1384192 | 0 | 6808 | 2185 | 0 | 0 |
