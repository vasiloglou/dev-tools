---
name: process-roadmap
description: Preview which phase can proceed across milestones that exchange outputs. Invoke explicitly to inspect prerequisites, owner gates and worker availability.
argument-hint: "NAME [preview] [select=SLUG,...]"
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

Return the table or refusal. Standalone preview waits for unavailable decision verification and live observations.
A trusted host can supply these in process. An eligible row still requires a separate authority check.
