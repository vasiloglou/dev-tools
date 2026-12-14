---
name: process-phase
description: Continue a roadmap phase under the project's existing workflow and owner gates.
argument-hint: "[NN|next] [--step discuss|specify|plan|implement|verify|close] [--mode guided|fast] [auto=true|auto=false]"
disable-model-invocation: true
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Continue a phase

Keep the original argument text verbatim, including quoting, phase or milestone
identifiers, flags and any explicit `auto=true` or `auto=false`. Do not interpret
the arguments as a shell command or infer delegation from the installed plugin.

Before acting, run this read-only check from the project root. Replace HARNESS
with `claude` or `codex` for the current client. On any error, report it and stop
without writing.

```sh
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py resolve --project . --harness HARNESS
```

- For `phase`, the execution skill is `dvtp:process-roadmap-phase`. Roadmap
  execution always requires explicit owner invocation. Keep the prototype
  gate on direct entry and resume. This alias cannot authorize `--run-pytest`.
- For `milestone`, the execution skill is `dvtp:process-milestone-phase`.

Only if the result is `phase`, read the corresponding installed skill and follow
its complete protocol with the original arguments and unchanged project settings.
Keep its owner gates and approval scope. This entry grants no tool permissions.

For the other result, return the fully qualified command above with the original
arguments verbatim for explicit owner continuation and stop without writing.
Do not invoke it, convert the project, start a trial or enable capture.

## Required phase token recording

Milestone callers follow [required phase token recording](../process-milestone-phase/SKILL.md#required-phase-token-recording)
only after the workflow check and with the required consent.

## Auto intake

For milestone delegation use the [auto intake](../process-milestone-phase/SKILL.md#auto-intake)
in the same installed protocol. A read-only request never authorizes execution.
