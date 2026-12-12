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
`doctor --project PATH` to diagnose existing wiring.

Apply registers one project `UserPromptSubmit` handler per enabled harness and
installs its portable companion and ownership receipt under
`.devtools/workflow-routing/`. Keep them with the project hook settings. The
hook uses `DVT_PYTHON` or `python3` and needs Python 3.11 or newer.
After updating the delivered skills, preview and apply again. Resolve reported
ownership conflicts before changing the installed copies.

The managed instructions tell both harnesses to read the installed owning
skill first, then read each authoritative file in its own tool call. A direct
answer about current state uses the same file reads. Wait for each result
before proceeding.

In Codex, open the trusted checkout and use `/hooks` to review and trust a new
or changed definition. In Claude Code, trust the checkout and restart the
session to reload project settings. Doctor verifies the files. Observe a real
prompt to verify activation. The callback supplies read-only workflow and
state facts, using `unknown` when it cannot bind them to this checkout.
The owning workflow still decides whether an owner gate permits changes.

Add `--write-guard` to preview and apply to also register a `PreToolUse`
handler for each enabled harness. Subsequent applies preserve the selection.
Apply with `--no-write-guard` to remove just that handler. A Codex companion
upgrade changes the definition and requires a new trust review.
Update older plugin or sync deliveries before enabling the guard if setup
reports missing guard support. Disabling the last harness removes managed
routing guidance and hooks while preserving existing Claude imports.

The guard covers Codex `apply_patch` at the worktree root and Claude Code
`Write` and `Edit`. A recognized pending gate blocks implementation writes.
To continue planning during a pending gate, keep every destination in the
current phase's planning files. For a milestone, use its phase spec or
`notes/auto-intake.md`. For a roadmap, use its state, roadmap, decisions,
or phase-prefixed Markdown in the current phase folder.

Roadmap approval requires corroborated committed `plan_approved` state on
the named phase branch and unchanged plans matching the committed plan set
or, for older workflows, the original approval transition.
Milestone approval support is limited to a current `docs(phase-N)` commit
that adds the delegated ruling naming the exact committed phase spec's
SHA-256 in `notes/auto-intake.md`. The working files must match that revision.
The ruling accepts plain or backtick-quoted `auto=true` and digest tokens.
Guard inputs larger than 1 MiB fail with a diagnostic. Split large writes.
When phase authority is ambiguous or outside these conventions, the guard
leaves the decision to the harness. A known pending gate also denies malformed
or unbound destinations, including a mixed planning and implementation patch.

The guard requests `onFailure: "block"` for these tools on harness versions
that support it. Use Claude Code 2.1.295 or later and a Codex build that
supports `onFailure` on synchronous `PreToolUse` command hooks. Check native
activation in a disposable worktree. Shell, MCP, other edit paths and disabled
or untrusted definitions are outside this guard. Use the repository's
commit-range check to enforce required commit evidence independently of hooks.
