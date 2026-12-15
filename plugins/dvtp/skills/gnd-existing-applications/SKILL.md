---
name: gnd-existing-applications
description: Use on explicit request to extend an existing GND application with an approved change plan, preserve its public behavior and verify the applied diff.
disable-model-invocation: true
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# Extend a modeled application

Start only when the user selects this skill. Obtain the approved plan, target,
GND revision and permitted changes. Stop if the authoritative model is missing
or conflicting. Keep the empty-directory rule for new applications.

## Freeze the baseline

1. Confirm the Python library and CLI share an environment. Check the
   get-nick-done distribution's direct_url.json against the approved repository
   and commit. Locate the pinned procedures with
   `python -c "from importlib.resources import files; print(files('gnd') / 'skills')"`.
2. Trace public commands, callers and tests to the model, populations, operations,
   bindings and generated outputs. Check generator provenance, the manifest and
   authored extensions. Snapshot the whole target, including modes, links, hidden
   and untracked files. Stop before writing for local edits, ambiguous ownership,
   aliases, path escapes or collisions.
3. For each approved ID, record what to preserve or change, implementation paths,
   model elements, fixed inputs, expected exits, diagnostics and effects. On an
   isolated copy run validation, conformance, required tests and the old commands.
   Stop on a broken baseline. Record expected failures of new cases separately.
   Keep evidence and disposable work outside the target.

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
elements are unchanged. Stop on unsupported changes or unexpected impact.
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
target. Stop on drift. Apply only that diff. Repeat validation, conformance,
public cases and the tree comparison on the result.

Keep the pin, inputs, working directories, commands, exits, streams, reports
and file differences. Link each ID to its replay, actual outcome and status.
Compare the full ID and case sets with the approved plan. Report incomplete
and list reasons for regressions, unexpected differences, partial writes,
missing evidence, skipped cases or unresolved IDs.
