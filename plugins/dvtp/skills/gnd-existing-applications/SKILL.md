---
name: gnd-existing-applications
description: Use for an authorized GND-first change to one part of an existing application or to extend its model.
disable-model-invocation: true
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Adopt or extend GND in an existing application

Use this skill for an authorized GND-first change or an explicit conversion.
Obtain explicit permission to change the application. The owner's request
can already cover the change. Use the approved plan or, in the fast lane,
the requested decision, first consumer and fixed example. Confirm the target,
pinned GND revision and permitted changes. Leave unrelated behavior alone.

Use `phase_tool.py adoption --permit first` for one unmodeled part or
`--permit extend` for a connected model. Add `--fast-lane ID`,
`--milestone NAME` or `--phase NN`. Check the route against the approved
scope. A route alone grants no permission.

For a single Boolean input include `--rule ID FILE.py:FUNCTION FACT=true|false`
for each decision as described in GND-first in
`components/references/rules.md`. Run from the project
root outside any empty generation destination. Use `--route-only` for a
read-only route inspection before applying a richer model.
For an isolated `--rule` change, bind the rule before coding, then repeat
the command with `--verify` in isolation. Stop on missing proof. The full
application procedure below applies when building or migrating an application
or changing its model beyond that single guard.

## Freeze the baseline

1. Confirm the Python library and CLI share an environment. Check the
   get-nick-done distribution's direct_url.json against the approved repository
   and commit. Locate the pinned procedures with
   `python -c "from importlib.resources import files; print(files('gnd') / 'skills')"`.
2. Trace public commands, callers, sources and tests. Inspect any model,
   populations, operations, bindings, generated outputs, manifest, generator
   provenance and authored extensions. Snapshot the whole target, including
   modes, links, hidden and untracked files. Stop before writing for local
   edits, ambiguous ownership, aliases, path escapes or collisions.
3. For each approved ID, record what to preserve or change, implementation paths,
   source evidence, model elements, fixed inputs, expected exits, diagnostics
   and effects. Run required tests and old commands on an isolated copy.
   Stop on a missing or failing baseline. Record expected failures of new
   cases separately. Keep evidence and disposable work outside the target.

## Choose the requested route

- For a connected model, verify ownership, validation, conformance and the
  actual operation behind the public call. On a first adoption request,
  report that extension applies and stop without writes. Proceed to the
  approved change when the request covers the extension.
- With no model or integration artifacts, confirm the request covers first adoption
  and a fresh destination for generated files. Follow recovery below.
- Stop without writes on partial, conflicting or ambiguous evidence, an
  occupied destination without a working integration, or a missing model
  for extension. Identify the conflict.

## Recover before changing policy

Follow the pinned gnd-model-from-code procedure and recovery contract on
the original copy. Run `gnd recovery inventory` for the approved roots.
Review the original claims and their limits. Require `gnd recovery verify`
to exit 0. Freeze the sources, model, verbalization and report together.

On a separate copy generate into the fresh subtree. Replace only the
selected decision with the recovered operation. Bind native facts from
validated inputs. Leave no fallback in the host. Format denials by failed
obligation ID in the approved priority order, independent of report order.
Validate, check conformance and match every original result and effect
before changing any rule. Prove the model controls the decision by changing
and removing it on disposable copies. Keep this evidence separate.

## Prepare the approved change

Reuse the existing model and bindings. Keep decisions and effects in GND.
For each necessary external observation explain what native inputs lack, its
authority, fact type and fully bound role names and types. Require a strict
Boolean result. Distinguish false from unavailable or invalid observations.
A bound lookup cannot enumerate a relation or establish full coverage.
Leave unsupported IDs unresolved. Use fixtures and avoid live writes.

For a model change follow the pinned gnd-change evolution procedure and its
contract on a copy. Prepare the complete candidate and exact declared delta.
Run `gnd evolve preview` with the approved inputs and options. Review the preview
against the plan, including source, proposal and candidate digests, validation,
verbalization, references, effects and downstream impact. Check that unrelated
elements are unchanged. For a new policy add a separate operation with
compatible references and switch the public caller after evolution. Stop
on destructive changes, in-place operation edits, unsupported changes or
unexpected impact.
Recheck every input and the reviewed preview immediately before
`gnd evolve apply`. Discard stale previews. Inspect publication and finalization
separately, since a failed check can follow a write. Stop on partial application.

Regenerate only approved generator-owned outputs using the pinned gnd-build
procedure. Preserve authored files outside the approved edits. Run
`gnd validate MODEL` and `gnd conformance MODEL PROJECT --format json`.
Require exit 0 and all assertions to run. Exercise old and new public calls,
including acceptance, each denial and unavailable inputs. Compare actual
observations, GND reports, process exits, output and state independently.
Publish only an accepted, acceptance-ready result with exit 0 and the exact
expected effect. Withhold hypothetical effects on every failure.

## Apply and account for every ID

Compare the whole candidate tree with the baseline. Before the first target
write, recheck ownership, every path, the approved diff and the unchanged
target. For adoption confirm the destination is still free. Stop on drift.
Apply only that diff. Repeat validation, conformance, public cases and the
tree comparison on the result.

## Rehearse rollback

Reversing the planning selection changes the default for future work. Restore
the setting's previous contents or absence using the saved preview.
An applied application needs its own rollback. On a disposable copy, first compare the
entire applied tree with the checked candidate. Stop on drift, including a
new file inside a generated directory. Restore only the approved edits from
the frozen baseline and remove only the paths introduced by adoption. Compare
every path, type, mode and file digest with the baseline, including hidden
entries and empty directories. Replay the original tests and public commands.
Hold on any residual path or changed result.

Keep the pin, inputs, working directories, commands, exits, streams, reports
and file differences. Link each ID to its replay, actual outcome and status.
Compare the full ID and case sets with the approved plan. Report incomplete
and list reasons for regressions, unexpected differences, partial writes,
missing evidence, skipped cases or unresolved IDs.
