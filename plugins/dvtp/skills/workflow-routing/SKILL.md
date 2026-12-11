---
name: workflow-routing
description: Set up or diagnose repository-scoped dev-tools workflow routing after installing or syncing its skills. Use for fresh adoption, mixed Codex and Claude Code delivery, and upgrades.
disable-model-invocation: true
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

After installing or syncing every required route skill, run the delivered command with
the project's Python 3.11+ launcher:

```sh
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py preview --project PATH --workflow phase
```

Use `--workflow milestone` for milestone repositories.
Provide the selected `--codex` and `--claude` delivery values. Pass the exact active
plugin roots for plugin selections if the invoking harness cannot supply them.
Apply the same arguments with `apply` when the owner requests setup. Use
`doctor --project PATH` to diagnose existing wiring. Resolve conflicts with the
owner before changing the installed copies. Setup preserves existing workflow
authority and project policy.
