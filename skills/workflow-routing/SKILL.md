---
name: workflow-routing
description: Set up or diagnose repository-scoped dev-tools workflow routing after installing or syncing its skills. Use for fresh adoption, mixed Codex and Claude Code delivery, and upgrades.
disable-model-invocation: true
---

After installing or syncing every required route skill, run the delivered command with
the project's Python 3.11+ launcher:

```sh
.devtools/bin/dvt-python {{devtools:skill_root}}/workflow-routing/scripts/setup.py preview --project PATH --workflow phase
```

Use `--workflow milestone` for milestone repositories.
Provide the selected `--codex` and `--claude` delivery values. Pass the exact active
plugin roots for plugin selections if the invoking harness cannot supply them.
Apply the same arguments with `apply` when the owner requests setup. Use
`doctor --project PATH` to diagnose existing wiring.

Apply registers one project `UserPromptSubmit` handler per enabled harness and
installs its portable companion and ownership receipt under
`.devtools/workflow-routing/`. Keep them with the project hook settings. The
hook uses `DVT_PYTHON` or `python3` and needs Python 3.11 or newer.
After updating the delivered skills, preview and apply again. Resolve reported
ownership conflicts before changing the installed copies.

In Codex, open the trusted checkout and use `/hooks` to review and trust a new
or changed definition. In Claude Code, trust the checkout and restart the
session to reload project settings. Doctor verifies the files. Observe a real
prompt to verify activation. The callback supplies read-only workflow and
state facts, using `unknown` when it cannot bind them to this checkout.
The owning workflow still decides whether an owner gate permits changes.
