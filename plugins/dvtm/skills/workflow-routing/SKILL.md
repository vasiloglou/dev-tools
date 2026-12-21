---
name: workflow-routing
description: Set up or diagnose repository-scoped dev-tools workflow routing after installing or syncing its skills. Use for fresh adoption, mixed Codex and Claude Code delivery, and upgrades.
disable-model-invocation: true
---

> **Installed from the `dvtm` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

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
For Claude Code and Codex it also registers one `PostToolUse` and one `Stop`
observer, and for Claude Code one `UserPromptExpansion` observer, bound to the
companion's digest, and writes the installed skill names to `skills.json`, with
one list per harness: a harness is credited only with its own delivery's skills. In Codex a skill counts as used when a shell command
reads its installed `SKILL.md`; other shell commands cannot be classed as
reads, so a `read-only` or `clarify` turn that runs them, or a Claude Code
subagent, reports `unobservable`. A prompt that starts with `/<skill>` or `$<skill>` for an
installed skill binds the turn to that skill. In Claude Code a typed
`/<skill>` counts as use when Claude Code reports its expansion
(`UserPromptExpansion`), since it loads the skill without a tool call: only the
command that expanded is credited, by its resolved name, and none is with
`--disable-slash-commands`. The directive asks for a declaration in every turn and names the active
skill as `continue:<skill>` for a follow-up; a turn declared `read-only`,
`clarify` or `none` that used no skill keeps it active, also in Codex, where
its shell reads report `unobservable`. A `continue:<skill>` turn that does not
use the skill is `routed` only right after an observed use of it; a later one
reports `unobservable`, and the skill stays active. Rows after a turn's Stop,
with no new prompt receipt, form a `no-delivery` turn, unless their Stop reports
that a blocked Stop hook made the assistant continue. Codex's `workspace-write` sandbox keeps
`.git` read-only, so `declare` cannot write the journal there: it checks the declaration,
exits 0 and leaves the row to the Codex observer, which runs outside the sandbox and records
it from the command. No approval is needed. Each prompt's context then carries a turn token and the
`prompt.py declare` command for its route. The command starts with
`${CLAUDE_PLUGIN_ROOT}/bin/dvt-python` under sync delivery, otherwise with the absolute path of
the interpreter that ran the hook, so a Claude Code prefix allow rule can admit it;
`declare` reads the session from
`CLAUDE_CODE_SESSION_ID`, or `CODEX_THREAD_ID` in Codex, and refuses without
either. The observer keeps tool names and installed skill names,
never prompt text, in a private journal under the Git common directory.
`prompt.py report` prints each turn's verdict, or
`no journal for this worktree` when no prompt hook has written one. It skips
and counts journal lines it cannot read. If the
observer is missing, turns stay `open` or `unsettled`. Doctor names a
missing, edited or tampered observer.
After updating the delivered skills, preview and apply again. Resolve reported
ownership conflicts before changing the installed copies.

## Use GND first in both lanes

Run the delivered `phase_tool.py adoption` from the project root. With no
setting, Native covers all applicable decisions before the first commit.
After it, Incremental covers new and materially changed decisions. Pin Native
to keep it across commits. Legacy is an explicit opt-out. For example,

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" adoption --preview incremental --format json
```

For a milestone sync missing the reader, sync `phase_tool.py` and
`milestone_state.py` from `skills/phase/process-phase/scripts/` into the
delivered process-phase scripts directory. Use the project's planning root.
Only on acceptance, save the proposed contents in `.devtools/gnd-adoption.json`
and commit. To decline, leave the file as found. To reverse a selection, commit
the previous contents or restore the file's absence. The original plan ruling
or approved roadmap plan set continues to govern work in progress.

For direct work including the fast lane, follow **GND-first** in
`${CLAUDE_PLUGIN_ROOT}/skills/components/references/rules.md`. Before coding,
declare the changed decisions or explain why the edit is procedural.
Check the actual diff and verify each verdict before finishing.
Refresh managed instructions with setup when upgrading.

## Readiness setup and upgrade troubleshooting

A keep-only sync can hide a new release. Disabled hooks can hide every startup
notice. Offer this extra review explicitly. Earlier routing-only installs keep
working without monitoring. Start from a trusted release outside the project.
For example, with P set to the selected plugin root and main the integration branch,

```sh
"$P/bin/dvt-python" -I -B "$P/skills/workflow-routing/scripts/setup.py" preview --project . --workflow phase --codex plugin --codex-plugin-root "$P" --readiness --target main
"$P/bin/dvt-python" -I -B "$P/skills/workflow-routing/scripts/setup.py" apply --project . --workflow phase --codex plugin --codex-plugin-root "$P" --readiness --target main --approve TOKEN
```

Use the actual workflow and either or both selected deliveries. For Claude use
`--claude plugin --claude-plugin-root "$P"`. For sync use `--claude sync` or
`--codex sync` and `--sync-root SOURCE` naming the trusted source checkout.
For sync only, run its `devtools/dvt-python` and external routing script.
Keep mixed settings aligned. Save an explicit integration ref. Without one,
HEAD gives only a local diagnostic. Never infer protected enforcement from it.

Review the actions and blocked decisions. The owner must approve this exact
preview before apply. Substitute the printed token and keep it local. Retry
interrupted writes with identical arguments and token. Re-preview changed
inputs, including changes to the reported setup facts for the proposed route.
Preserve custom hooks. After opt-in, include `--readiness` on updates.
The installer can replace an older reviewed declaration only when the receipt
and native group agree. Restore any edited definition before retrying.
The managed SessionStart command adds no capture producer. Follow the separate
choices, catalog validation, hook and CI instructions before relying on setup.

During fresh adoption, if the owner selects native Codex usage capture, continue
with **Native phase capture setup** in the installed coders skill. For the standard
dvt Git installation, preview its stable pair with `codex_hooks.py`. Do this
separately from routing, even without the monitor. Honor **Skip setup** and
existing sources. Do not add hooks for a stream controller.

### Developer permission

Configure the trusted launcher to supply an absolute `DVT_PYTHON` (3.11+)
and `DVT_READINESS_ROOT` naming that client's canonical external plugin or
sync source. Never take these from project code or settings. Each developer
chooses separately for each checkout, client and release. For example,

```sh
"$P/bin/dvt-python" -I -B "$P/skills/workflow-routing/scripts/setup.py" permission --project . --harness codex --decision allow --days 30
"$P/bin/dvt-python" -I -B "$P/skills/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested phase
```

Use `claude` for Claude Code. Allow authorizes read-only checks of project
and selected client configuration, local trial settings, delivery and Git
metadata. Only a scope digest, decision and expiry (1–365 days, default 30)
are stored privately under `$HOME/.local/state/dev-tools-readiness`.
`--decision decline` suppresses automatic notices. `--decision revoke`
removes the choice. Expiry or a changed scope requires a new decision.
Missing permission never authorizes inspecting client settings. A workflow
selector can still identify the saved route. Verify provider enablement
before work. When monitoring is off or permission is missing, get confirmation
from the developer and stop if unresolved. After an upgrade, review the
release before saving a new local decision. Revoke can remove an old grant.

On linked checkouts require the trusted client to provide `DVT_EFFECTIVE_HANDLERS`
in memory for the current event. Use version 1 JSON with `checkout` (canonical
root), `harness`, `session` matching event `session_id`, `definitions` (ordered
array of project hooks objects, then Claude local hooks or an empty object),
and `hooks` (the complete effective event map of flat handler lists, preserving
duplicates). For explicit entry supply the same current session through
`DVT_READINESS_SESSION`. Never reconstruct inheritance from project files.
If unavailable, stale or ambiguous, inspect before adding any producer.
Reconcile additional startup, prompt routing and guard handlers. Even when
capture was declined, investigate an unrecognized capture command before work.

Run resolve at first entry, on resume and after an upgrade, even with hooks disabled.
Keep stdout for the workflow and report stderr diagnostics, including the
catalog path or unresolved reader and its recovery. Resolution is read-only.
The selected entry skill consumes the structured admission hold under the
workflow entry contract in `${CLAUDE_PLUGIN_ROOT}/skills/components/references/build.md`.
Preserve explicit invocation for the roadmap skill. Reconcile
release, provider, target and choices before proceeding. Check doctor for
ownership conflicts. A settled trial choice needs no active trial. Healthy
silence proves neither activation nor admission. Require the existing fresh
turn gate at implementation. Live SessionStart remains unqualified on both
clients until trust and fresh firing are observed separately.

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
