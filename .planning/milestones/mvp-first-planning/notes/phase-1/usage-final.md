# Phase 1 implementation usage

The owner authorized one supervised Codex driver at a time in the linked checkout. The controller used the driver's actual submit and terminal events. Each turn also checked entry inside the session before editing. The journal, session identifiers and raw traces stay private. Counts below come from the completed checks. Reasoning is included in output.

The released 0.2.14 command prefix is `python3.13 -B $P/skills/coders/scripts/usage_capture.py`. With private arguments redacted, each row used the following commands in order.

    arm --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-1
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-1 --harness codex --session PRIVATE
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-1 --harness codex --session PRIVATE --completed PRIVATE

| Work | Driver | Arm | Entry | Completed | Observations | Fresh input | Cache read | Cache write | Output | Reasoning | Unknown rows | Trace issues |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Final counterexamples and repairs | codex/gpt-6.3-astra | 0 | 0 | 0 | 41 | 76098 | 3014656 | 0 | 11951 | 5445 | 0 | 0 |
