# Findings ledger for phase-3-r2

Neon returned APPROVE. Local checks covered the three conditional observations in report order.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Possibly unused unquote_to_bytes | no | hardening | rejected | — | The retained inventory decoder uses it at skills/dev-handoff/scripts/handoff.py line 1195. |
| F2 | Local patch increment spans two numbers | yes | completeness | rejected | — | origin/main already has 0.1.94. Both generated manifests and devtools/PLUGIN_VERSION read 0.1.95. No publication. |
| F3 | Possibly unused shutil and stat | no | hardening | rejected | — | tests/test_agent_context.py uses stat at 178 and 186 and shutil.copytree at 358 in retained fixture controls. |

The coordinator compared source, docs, tests and ownership against 88f97e9f, ran the build check, and checked the frozen runner and observations separately. The report records the reviewer's narrower inspection scope.
