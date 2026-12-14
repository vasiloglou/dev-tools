# Phase 2 implementation usage

The owner authorized one supervised Codex driver at a time in the linked checkout. The controller used the driver's actual submit and terminal events. Each turn also checked entry inside the session before editing. The journal, session identifiers and raw traces stay private. Counts below come from the completed checks. Reasoning is included in output.

The released 0.2.14 command prefix is `python3.13 -B $P/skills/coders/scripts/usage_capture.py`. With private arguments redacted, each row used the following commands in order.

    arm --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-2
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-2 --harness codex --session PRIVATE
    check --repo WORKTREE --journal PRIVATE --milestone mvp-first-planning --phase phase-2 --harness codex --session PRIVATE --completed PRIVATE

| Work | Driver | Arm | Entry | Completed | Observations | Fresh input | Cache read | Cache write | Output | Reasoning | Unknown rows | Trace issues |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Failing cases | codex/gpt-6.3-astra | 0 | 0 | 0 | 64 | 117306 | 7070592 | 0 | 21757 | 9830 | 0 | 0 |
| Prototype and approval | codex/gpt-6.3-astra | 0 | 0 | 0 | 133 | 195278 | 21295232 | 0 | 38116 | 10817 | 0 | 0 |
| Contract and scalar repairs | codex/gpt-6.3-astra | 0 | 0 | 0 | 88 | 105207 | 8572032 | 0 | 22161 | 10135 | 0 | 0 |
| Parameterized cases | codex/gpt-6.3-astra | 0 | 0 | 0 | 33 | 91449 | 2081408 | 0 | 7671 | 2051 | 0 | 0 |
