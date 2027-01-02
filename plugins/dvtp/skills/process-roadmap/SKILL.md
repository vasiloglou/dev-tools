---
name: process-roadmap
description: Preview, run or resume selected roadmap phases or named milestones. Dispatch workers only through a qualified supervisor.
argument-hint: "phases=LIST [preview | run workers=N [auto=true] | status [run-id=ID] | resume run-id=ID] OR NAME [preview | status | run workers=N | resume] [select=SLUG,...]"
disable-model-invocation: true
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

Before any protocol activity, choose exactly one read-only check by argument form.
Reject mixed forms before running either check. Never run both or retry with the other.
Keep the original arguments verbatim. From the project root replace HARNESS with
`claude` or `codex` for this client and use its selected provider.

For `phases=LIST` (`--phases LIST`), require `phase` for preview (default),
`run --workers N [--auto]`, `status [--run-id ID]` or `resume --run-id ID`.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py" resolve --project . --harness HARNESS --requested phase
```

For NAME without a phase list, require `milestone`.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py" resolve --project . --harness HARNESS --requested milestone
```

Continue only on exit 0 with the required workflow as output. Otherwise report the
conflict or error and stop without writing. Keep all invocation restrictions and owner gates.

# Process a roadmap

Choose the form first. Use the current client's selected provider and saved workflow.
Reject mixed forms before starting either protocol. Invoke this skill explicitly.

Keep the supervisor and integration checkout on the development machine.
For checks elsewhere follow [Remote runners](${CLAUDE_PLUGIN_ROOT}/skills/components/references/rules.md#remote-runners).

Start supervised runs in a private, persistent directory under
`~/.local/state/dev-tools-usage/`. Keep the isolated clone, worker checkouts,
launcher, reservations and capture state there across restarts. Supply the
directory as `host.run_dir`. Reconcile prior effects before resuming.
Use `prepare_draft` at admission to queue authorized, read-only successor
preparation even with one coder. Keep the worker limit for implementation.

Keep the strongest authorized reasoning model as the silent driver. It may
assign smaller approved models to bounded edits. Respect model and spending
limits. Never launch another agent just to select tools. Use the shared
capability registry in the usage controller. The driver chooses optional tools and
cannot waive a project requirement. In the existing response, list tools
skipped, why, the remaining risk and whether the choice should change.
Distinguish cached results, disabled checks and checks that actually ran.

At the first working slice, run the approved MVP example on real input.
Compare the observed public result with the owner's target before expanding.
If it misses, redirect the worker to the first missing input or unsupported
operation. Green helper tests and completed phases cannot replace the result.
Keep unrelated work moving. Reuse the existing checkpoint and progress event.

Whenever work starts, stops or changes, reconsider the whole selected graph.
Run ready work first. A blocked approval, test or dependency holds only the
work it governs. Prepare missing scope and assignments within the grant.

Default to focused checks during development and one combined regression on
the integrated revision. Keep stricter project checks and existing approvals.
For numbered phases pin `integrated_regression` in the run grant. Named
milestones keep their own required exit gates. Run the combined regression
at the project's integration gate, never on an arbitrary topic. Reuse only
results covering the same code, inputs, environment and policy.

For a combined PR, collect source issue links from the selected phases or
milestones. Follow **Close completed issues** in `handle-issue` against the
integrated result. Leave issues open if they still need work outside the selection.

While waiting for verification, review, a dependency or a decision, keep the supervisor responsive. Poll for at most
30 seconds at a time. Never occupy the session with a wait for the entire run.
Start independent work first. In automatic mode, when the only missing input
is the committed revision awaiting verification, start the authorized successor in an
isolated checkout if a coder is free. Follow the [supervisor contract](references/dispatch.md)
for `prepare_draft` and `retain_draft`. This applies to detached runs too. Keep the draft out
of integration until normal dependency checks succeed. Respect project gates,
scope and worker limits. Discard incompatible drafts and resume ordinary scheduling.

## Which numbered phases can proceed?

Keep the whole requested list through close and resume. The numbered worker
passes its grant’s selection to the phase tool. For direct execution or host
preparation, pass `--phases LIST` on the first activation or advance (or on
complete for a run already underway). Stop at the end of that selection.

On the phase workflow use `/dvtp:process-roadmap phases=17.1,17.2,17.3,17.4,17.5,17.6 preview`
or `/dvtm:process-roadmap phases=17.1,17.2,17.3,17.4,17.5,17.6 status`. Either plugin accepts
both operations. Map `phases=LIST` to `--phases LIST` with one literal comma list.
Default to `preview`. Bare `status` reads the same snapshot. Reject NAME and `select` with a phase list.

From the project root use Claude Code's plugin root or substitute Codex's resolved plugin directory for RELEASE.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -B "${CLAUDE_PLUGIN_ROOT}/skills/process-roadmap/scripts/roadmap.py" --phases 17.1,17.2,17.3,17.4,17.5,17.6 preview --harness claude
"RELEASE/bin/dvt-python" -I -B "RELEASE/skills/process-roadmap/scripts/roadmap.py" --phases 17.1,17.2,17.3,17.4,17.5,17.6 preview --harness codex
```

For sync use the [phase delivery and output contract](references/preview.md#selected-roadmap-phases).
Return the rows including holds on exit 0 or the diagnostic on exit 2. Standalone calls cannot
see private holds. A slot is provisional. Never start work from a preview or status report.

For either plugin, send `phases=LIST run workers=N auto=true` to the
[qualified host](references/dispatch.md#selected-roadmap-phases) as
`--phases LIST run --workers N --auto --harness codex`. Require a positive limit.
Omit `auto=true` and `--auto` unless the owner approves delegation. Keep the returned run ID and the same selection.
Map `phases=LIST status run-id=ID` or `phases=LIST resume run-id=ID` to
`--phases LIST status --run-id ID` or `--phases LIST resume --run-id ID` with the
current harness. Bound status is read-only. Resume restores the approved limits.

Run and resume require a measured Codex controller. Claude Code refuses execution
on its own route. Never switch clients or providers to retry. Without the supervisor
these requests and bound status exit 2 before launch. Report waits on exit 0 and
hold uncertain effects for reconciliation on exit 1.

## Which milestone phase can proceed?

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
