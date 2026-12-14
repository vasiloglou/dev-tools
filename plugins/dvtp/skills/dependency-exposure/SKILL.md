---
name: dependency-exposure
description: Preview which plans in a committed roadmap wave may share an interface. Use only when the owner explicitly requests this read-only check before dispatch.
argument-hint: "NN W --base FULL_SHA [--source-root src]"
disable-model-invocation: true
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

Run this read-only check from the project root before any protocol activity,
including intake, admission, capture or writes. Replace HARNESS with `claude`
or `codex` for the current client. Keep the original arguments verbatim.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py" resolve --project . --harness HARNESS --requested phase
```

Continue only on exit 0 with output `phase`. Otherwise report the conflict
or error and stop without writing. Keep all invocation restrictions and owner gates.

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
   if it differs from `src`. Use `--source-root .` for packages at the repository
   root. Put trusted Git on an absolute entry in `PATH`. Keep the preview local.
   File names and identifiers may be sensitive.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -S -B "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" --format json wave-exposure NN W --base FULL_SHA --harness HARNESS
```

3. On refusal, report the reason and stop the preview. On success, read
   `coverage` and `limitations` first. A partial result leaves evidence unknown.
   Even a complete result covers only these rules. An empty result cannot establish independence.
   A solo wave cannot expose a missing reader.

Read each pair from producer to consumer. Filter its witnesses by `kind`.

- A `read` matches a declared write scope, including directories, patterns and
  unit tests. A directory present at the base can be read with or without a
  trailing slash. Links and submodules on required paths cause a refusal.
- A `symbol` points to the first exact, case-sensitive mention in the
  consumer's `action`, `acceptance` or `verify` fields. A declaration of
  `Ledger.close` needs that full name. Plan headings, field
  labels and general instructions are outside this check. An ordinary word
  or an unrelated command can still match an identifier.
- An `import` points to an absolute Python `from` statement in a file the
  consumer owns at the base. Check the original name, line and module.
  A package initializer and a submodule can both match. Either could give
  a false alarm, so inspect both shared witnesses.

The preview skips standard library names when there is no local or declared
candidate. Other plain imports, relative, star, dynamic and unresolved imports
leave coverage partial. Repeated import limitations show a count and one site.
Check shared scopes manually. Keep common imports visible and consider
overlapping writes, declared prerequisites and unowned reads separately.

Ask the two plans what the interface returns and who checks its callers.
A person can coordinate, propose a change through the usual gates or proceed
unchanged. No scheduling, edits, messages, launch or spend follow from this
report. It runs neither project sources nor verification commands.

Before using a draft at dispatch, compare the repository, source root,
phase, wave, base, plan paths and SHA-256 values with the actual admission
and its approved inventory. Discard a mismatch. Keep the stable `input_id`
with the admission's distinct integration branch for each attempt, including
a restart. The preview never creates an admission or replaces `wave-start`.
