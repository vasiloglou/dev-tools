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
`doctor --project PATH` to diagnose existing wiring. Resolve conflicts with the
owner before changing the installed copies. Setup preserves existing workflow
authority and project policy.
