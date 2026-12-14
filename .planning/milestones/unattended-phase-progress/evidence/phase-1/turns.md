# Measured phase turns

Only the authorized supervisor produced events. The released dvtm 0.2.14 capture script, canonical target, approved model, CLI and sole private journal were unchanged. Each row used a fresh thread. The transcript and actual identifiers stay private. No qualification counted here.

## p1-red

Verified checkout and model. The entry preceded all driver edits and the matching completion followed the terminal event. Output below is the supervising controller’s summary.

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1
arm exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>
entry exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>
completion exited 0 observations 39 tokens {'fresh_input': {'known': 56693, 'unknown_rows': 0}, 'cache_read': {'known': 2521600, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 14683, 'unknown_rows': 0}, 'reasoning_output': {'known': 4393, 'unknown_rows': 0}} issues {}
exit 0
```

## p1-green

Verified checkout and model. The entry preceded all driver edits and the matching completion followed the terminal event. Output below is the supervising controller’s summary.

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1
arm exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>
entry exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>
completion exited 0 observations 41 tokens {'fresh_input': {'known': 63217, 'unknown_rows': 0}, 'cache_read': {'known': 2698240, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 7348, 'unknown_rows': 0}, 'reasoning_output': {'known': 876, 'unknown_rows': 0}} issues {}
exit 0
```

## p1-repair

Verified checkout and model. The entry preceded all driver edits and the matching completion followed the terminal event. Output below is the supervising controller’s summary.

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1
arm exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>
entry exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>
completion exited 0 observations 16 tokens {'fresh_input': {'known': 29117, 'unknown_rows': 0}, 'cache_read': {'known': 590080, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 2141, 'unknown_rows': 0}, 'reasoning_output': {'known': 0, 'unknown_rows': 0}} issues {}
exit 0
```
