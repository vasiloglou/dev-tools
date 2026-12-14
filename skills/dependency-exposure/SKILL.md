---
name: dependency-exposure
description: Preview which plans in a committed roadmap wave may share an interface. Use only when the owner explicitly requests this read-only check before dispatch.
argument-hint: "NN W --base FULL_SHA [--source-root src]"
disable-model-invocation: true
---

# Who needs to agree on an interface?

Run only on explicit request. To decline, skip this preview and continue the
usual manual review and admission. A saved milestone uses its own spec and
assignments. Leave them in that workflow. Never invent a roadmap or change
a binding to get a report.

1. Confirm the project, phase, wave and full commit ID with the supervisor.
   A committed draft is enough. Use the project's trusted installation.
   For a renamed sync, find the delivered phase tool by its origin in
   `.devtools-receipt.json`. Keep the routing skill in the same skills folder.
2. From the project root replace HARNESS with `codex` or `claude`. Set
   `--source-root` to the directory that contains the top-level Python packages
   if it differs from `src`. Keep the preview local. File names and identifiers
   may be sensitive.

```sh
".devtools/bin/dvt-python" -I -S -B "{{devtools:skill_root}}/process-phase/scripts/phase_tool.py" --format json wave-exposure NN W --base FULL_SHA --harness HARNESS
```

3. On refusal, report the reason and stop the preview. On success, read
   `coverage` and `limitations` first. A partial result leaves evidence unknown.
   Even a complete result covers only these rules. An empty result cannot establish independence.
   A solo wave cannot expose a missing reader.

Read each pair from producer to consumer. Filter its witnesses by `kind`.
A `read` matches a declared write scope, including directories, patterns and
unit tests. A `symbol` is an exact mention of a declared addition in another
plan. An `import` points to an absolute Python `from` statement in a file
the consumer owns at the base. Check the original name, line and module.
Keep common imports visible. Shared scopes and ambiguous imports need manual
attribution. Relative, star and dynamic imports need separate inspection.
Keep overlapping writes, declared prerequisites and unowned reads separate.

Ask the two plans what the interface returns and who checks its callers.
A person can coordinate, propose a change through the usual gates or proceed
unchanged. No scheduling, edits, messages, launch or spend follow from this
report. It runs neither project sources nor verification commands.

Before using a draft at dispatch, compare the repository, source root,
phase, wave, base, plan paths and SHA-256 values with the actual admission
and its approved inventory. Discard a mismatch. Keep the stable `input_id`
with the admission's distinct integration branch for each attempt, including
a restart. The preview never creates an admission or replaces `wave-start`.
