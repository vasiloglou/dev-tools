# Close live check (close-r1 F2)

Claude Code, headless `claude -p`, in the phase 3 rehearsal clone with this
branch's routing applied by sync delivery. Prompts: a `/components` question,
"ok, thanks", and (second run) a follow-up question.

| Files | Allow rule given | Result |
|---|---|---|
| journal-quoted.jsonl, report-quoted.txt | `Bash("${DVT_PYTHON:-python3}" .devtools/workflow-routing/prompt.py:*)` | 2 turns, both unrouted |
| journal-unquoted.jsonl, report-unquoted.txt | `Bash(${DVT_PYTHON:-python3} .devtools/workflow-routing/prompt.py:*)` | 3 turns, all unrouted |
| denied-declarations.tsv | -- | every declare command Claude Code refused, from each run's permission_denials |

The directive's own command was refused in both forms; the model's fallback,
plain `python3`, matched no rule. A grep for the marker zq7mk3 finds nothing.

## After the F2 fix

| Files | Allow rule given | Result |
|---|---|---|
| journal-launcher.jsonl, report-launcher.txt | `Bash(.devtools/bin/dvt-python .devtools/workflow-routing/prompt.py:*)` | 3 turns (/components question, "ok, thanks", follow-up): routed (components), routed (continue:components), routed (continue:components); no declare command refused |

The directive now names `.devtools/bin/dvt-python` when the synced launcher
is a regular executable file, and keeps the quoted `"${DVT_PYTHON:-python3}"`
form otherwise (plugin delivery without the launcher).
