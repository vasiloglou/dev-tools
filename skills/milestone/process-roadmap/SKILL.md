---
name: process-roadmap
description: Preview dependencies across milestones or explicitly dispatch authorized workers through a qualified supervisor.
argument-hint: "NAME [preview | run workers=N] [select=SLUG,...]"
disable-model-invocation: true
---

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

For preview return the table or refusal. Standalone preview waits for unavailable decision verification and live observations.
A trusted host can supply these in process. An eligible row still requires a separate authority check.
