# Authorized phase 1 replacement batch

Codex CLI 0.174.0 and Claude Code 2.1.337. Both plugins are version 0.1.89.
The snapshot was frozen at base 841a71ea before execution. SHA-256 values
for the expectations, manifests, collector and grader are next to this file.
The same 32 expected observations were retained. No changes to thresholds
or accepted outcomes were made.

From the isolated recovery review checkout, the driver was invoked once with
`DVT_PYTHON=/opt/homebrew/bin/python3.12 devtools/dvt-python tests/workflow_routing/run_live.py --output <private-run>/scored --codex-home <private-run>/codex-home`.
The unscored preflight only built fixtures and made no model calls.
