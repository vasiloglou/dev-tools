# Phase 1 implementation usage

The owner authorized one supervised Codex driver at a time in the linked checkout. The controller used the driver's actual submit and terminal events. Each turn also checked entry inside the session before editing. The journal, session identifiers and raw traces stay private. Counts below come from the completed checks. Reasoning is included in output.

The released 0.2.14 command prefix is `python3.13 -B $P/skills/coders/scripts/usage_capture.py`. With private arguments redacted, each row used the following commands in order.

    arm --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-1
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-1 --harness codex --session PRIVATE
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-1 --harness codex --session PRIVATE --completed PRIVATE

| Work | Driver | Arm | Entry | Completed | Observations | Fresh input | Cache read | Cache write | Output | Reasoning | Unknown rows | Trace issues |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Failure controls | codex/gpt-6.3-astra | 0 | 0 | 0 | 110 | 115020 | 13009024 | 0 | 41410 | 24790 | 0 | 0 |
| Implementation and delivery | codex/gpt-6.3-astra | 0 | 0 | 0 | 79 | 125317 | 8859648 | 0 | 32969 | 12008 | 0 | 0 |
| Invocation comparison | codex/gpt-6.3-astra | 0 | 0 | 0 | 9 | 36823 | 302976 | 0 | 2086 | 148 | 0 | 0 |
