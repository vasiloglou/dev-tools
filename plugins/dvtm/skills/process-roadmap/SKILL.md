---
name: process-roadmap
description: Preview dependencies across milestones or explicitly dispatch authorized workers through a qualified supervisor.
argument-hint: "NAME [preview | run workers=N] [select=SLUG,...]"
disable-model-invocation: true
---

> **Installed from the `dvtm` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

Run this read-only check from the project root before any protocol activity,
including intake, admission, capture or writes. Replace HARNESS with `claude`
or `codex` for the current client. Keep the original arguments verbatim.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py" resolve --project . --harness HARNESS --requested milestone
```

Continue only on exit 0 with output `milestone`. Otherwise report the conflict
or error and stop without writing. Keep all invocation restrictions and owner gates.

# Which milestone phase can proceed?

Invoke explicitly with `/dvtm:process-roadmap NAME [preview] [select=SLUG,...]` or
`/dvtp:process-roadmap NAME [preview] [select=SLUG,...]`. In a synced client, request `process-roadmap` by name.
Use the milestone workflow. Single-milestone planning and execution use their usual entries.

NAME identifies a committed manifest under the configured planning root. Bare NAME previews all milestones.
Pass a selection as one comma-separated `--select` value. Keep each argument literal.
See the [preview contract](references/preview.md) and [six-milestone manifest](examples/derivation-backends.json).

Run the trusted launcher and reader from the project root. Claude Code supplies `${CLAUDE_PLUGIN_ROOT}`.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/process-roadmap/scripts/roadmap.py" derivation-backends preview --select rule-backends --harness claude
```

In Codex, substitute the resolved plugin directory for RELEASE.

```sh
"RELEASE/bin/dvt-python" -I -B "RELEASE/skills/process-roadmap/scripts/roadmap.py" derivation-backends preview --select rule-backends --harness codex
```

For sync, deliver `skills/milestone/process-roadmap` alongside the workflow router and milestone phase skill.
Set LAUNCHER to the delivered `dvt-python` path and SKILLS to the configured skills directory in the sync receipt.
Substitute the current client for HARNESS.

```sh
"$LAUNCHER" -I -B "$SKILLS/process-roadmap/scripts/roadmap.py" derivation-backends --harness HARNESS
```

For dispatch use `/dvtm:process-roadmap NAME run workers=N` or
`/dvtp:process-roadmap NAME run workers=N` with an optional `select=SLUG,...`.
Map the positive limit to `--workers N` and the selection to `--select SLUG,...`.
The application must call the installed entry with its qualified external supervisor.
A standalone run exits 2 with setup guidance. Follow the [dispatch contract](references/dispatch.md)
for the host calls, required grants, synced dependencies and blocked outcomes.

Use `NAME status [select=SLUG,...]` with either plugin to read the preview rows and next actions without taking a lock. Use `NAME resume` to recover the host’s saved selection and worker limit. Resume accepts only the harness flag in the installed CLI. With LAUNCHER and SKILLS resolved from the installation, try both standalone entries from the coordinator checkout.

```sh
"$LAUNCHER" -I -B "$SKILLS/process-roadmap/scripts/roadmap.py" derivation-backends status --harness codex
"$LAUNCHER" -I -B "$SKILLS/process-roadmap/scripts/roadmap.py" derivation-backends resume --harness codex
```

Use `--harness claude` in Claude Code. Standalone status reports unknown workers and capacity. Standalone resume exits 2 requesting a supervisor.

For preview return the table or refusal. Standalone preview waits for unavailable decision verification and live observations.
A trusted host can supply these in process. An eligible row still requires a separate authority check.
