---
name: workflow-routing
description: Set up or diagnose repository-scoped dev-tools workflow routing after installing or syncing its skills. Use for fresh adoption, mixed Codex and Claude Code delivery, and upgrades.
disable-model-invocation: true
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

After installing or syncing the route skills, run the delivered Python 3.11+
launcher from the target worktree. Substitute the active delivery in this
roadmap preview for Codex.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py" preview --project . --workflow phase --codex DELIVERY
```

Use `--workflow milestone` for milestone repositories. Choose `plugin`, `sync`
or `disabled` separately for `--codex` and `--claude`. For plugin delivery
use `--codex plugin --codex-plugin-root PATH`.
Use `--claude-plugin-root PATH` for Claude Code unless it supplies its invoking
root. Use the selected installation's launcher and script.

Both plugins support either routing choice. Select the project's existing
workflow even when it differs from the package default. If both plugins are
enabled for one client, bind that client with `--codex-provider dvtm` or
`--claude-provider dvtp`, substituting the selected name. Use one provider
per plugin client. A cached copy alone establishes no choice.

Setup reads project enablement only. If both providers are enabled across
settings scopes, name the selected one. A missing project flag leaves a saved
binding in force. An explicit disable blocks that provider. Older plugin
routes without a binding belong to `dvtp` for phase and `dvtm` for milestone.
To keep an older route with both names enabled, bind its original provider.
Projects from before routing (including 0.1.96) use first setup. Select
their native workflow and provider explicitly. Leave existing plans in place.

Apply the same arguments with `apply` when the owner requests setup. Setup
saves the provider names with the workflow and hook receipt. Run
`doctor --project .` with the same plugin roots to check existing wiring.
Reconcile conflicting bindings before proceeding. Setup grants no delegation.

Apply registers one project `UserPromptSubmit` handler per enabled harness and
installs its portable companion and ownership receipt under
`.devtools/workflow-routing/`. Keep them with the project hook settings. The
hook uses `DVT_PYTHON` or `python3` and needs Python 3.11 or newer.
After updating the delivered skills, preview and apply again. Resolve reported
ownership conflicts before changing the installed copies.

For a guard change or companion upgrade, update all active deliveries first.
Select every active client again and supply each plugin root. Keep synced
planning and review settings aligned with the project. Use ordinary preview
and apply for a same-provider update. To disable a route or move between
plugin and sync, use that client's current installation while it is available.
Retire different installations one at a time.

To change a saved plugin binding, check the workflow, delivery and providers
in `.devtools/workflow-routing.json` against `.devtools/workflow-routing/hooks.json`.
Run the new provider's setup with `--replace-provider CLIENT OLD NEW` on both
preview and the owner-requested apply. For example, to keep a Codex roadmap
and Claude Code sync, set P to the enabled dvtm root and preview the change.

```sh
"$P/bin/dvt-python" "$P/skills/workflow-routing/scripts/setup.py" preview --project . \
  --workflow phase --codex plugin --codex-plugin-root "$P" --claude sync \
  --replace-provider codex dvtp dvtm
```

Change one binding at a time. Keep the guard and peer delivery unchanged.
Before apply, save the approved target and any active peer delivery outside
the project, including hidden files and executable modes. Keep the exact
apply command and roots.

An interrupted transfer can only finish forward. Leave the pending receipt
intact. Never edit or delete it or reverse the request. If either delivery
changed, preserve the newer files separately and restore the approved bytes
at the original roots from the saved copies. If the copies are unavailable,
stop until the exact releases can be restored. Rerun the original apply
including `--replace-provider`. After success omit that option, run doctor
with the current roots and confirm an ordinary preview shows no diff.
Keep pending decisions and locks in force.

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
