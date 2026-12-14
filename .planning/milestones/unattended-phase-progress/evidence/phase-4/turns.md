# Measured phase turns

Only the authorized supervisor produced events. The released dvtm 0.2.14 capture script, canonical target, approved model, CLI and sole private journal were unchanged. Each row used a fresh thread. The transcript and actual identifiers stay private. No qualification counted here.

## p4-red

Verified checkout and model. The entry preceded all driver edits and the matching completion followed the terminal event. Output below is the supervising controller’s summary.

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4
arm exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4 --harness codex --session <driver>
entry exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4 --harness codex --session <driver> --completed <entry>
completion exited 0 observations 13 tokens {'fresh_input': {'known': 34578, 'unknown_rows': 0}, 'cache_read': {'known': 583552, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 5832, 'unknown_rows': 0}, 'reasoning_output': {'known': 353, 'unknown_rows': 0}} issues {}
exit 0
```

## p4-green

Verified checkout and model. The entry preceded all driver edits and the matching completion followed the terminal event. Output below is the supervising controller’s summary.

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4
arm exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4 --harness codex --session <driver>
entry exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-4 --harness codex --session <driver> --completed <entry>
completion exited 0 observations 19 tokens {'fresh_input': {'known': 49580, 'unknown_rows': 0}, 'cache_read': {'known': 977536, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 5704, 'unknown_rows': 0}, 'reasoning_output': {'known': 431, 'unknown_rows': 0}} issues {}
exit 0
```
