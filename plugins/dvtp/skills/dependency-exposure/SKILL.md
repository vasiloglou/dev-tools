---
name: dependency-exposure
description: Preview roadmap dependencies, compare a pinned candidate or score a hidden partition forecast offline. Run this read-only check only when the owner explicitly requests it.
argument-hint: "NN W --base FULL_SHA [--source-root src] [--missing-first | --candidate FULL_SHA --stage first|repair --manifest FILE --manifest-sha256 HEX]"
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

Run only on explicit request. To decline, skip the check and continue the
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

## Compare the first candidate or a repair

Only on explicit request, use the same project, base, source root, harness
and preview. The supervisor supplies a separate manifest for each observation.

1. Check the preview against `admitted.json` for this attempt. Match the
   phase, wave, base, original plan IDs and digests. Keep the preview's
   `input_id` and use the admission's `integration_branch` as `attempt`.
   A restart has its own attempt. Keep later plans outside this roster.
2. Before any repair, preserve the first assembled commit and each labeled
   track tip. Use full descendant commit IDs. For a solo plan use the
   candidate as its track. For parallel work keep distinct track tips.
   Record `first` or `repair` at observation time. To use `accepted.json`
   later, check its phase, wave, base, candidate and tracks against the saved
   observation. Acceptance alone cannot tell you which stage it was.
3. Ask for the supervisor's regular project-relative JSON file and the SHA-256
   saved separately when it was frozen (`shasum -a 256 FILE`). The digest
   binds the exact bytes, including the labels. It cannot verify that the
   original assignment was truthful. Never replace a missing pin with a fresh
   hash. This two-plan template shows all the required fields.

```json
{
  "version": 1, "phase": "03", "wave": 1, "input_id": "PREVIEW_ID",
  "attempt": "INTEGRATION_BRANCH", "stage": "first", "base": "BASE_ID",
  "candidate": "CANDIDATE_ID", "tracks": {"03-01": "TIP_A", "03-02": "TIP_B"}
}
```

4. Replace the placeholders with the saved values. Repeat the preview's
   `--source-root` if set. For a repair, use `--stage repair` with its
   own candidate, file and pin. If the first observation is missing, append
   only `--missing-first` to the preview command. Keep that unknown result.

```sh
"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" -I -S -B "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py" --format json wave-exposure NN W --base BASE_ID --harness HARNESS --candidate CANDIDATE_ID --stage first --manifest FILE --manifest-sha256 HEX
```

Read `data.comparison.coverage` and `limitations` first. Inspect `sites`
for new absolute imports of new top-level functions, async functions and
classes. Check `excluded` for prior names and helpers without a verified use.
In `changes`, compare `planned` scopes with the tracks that changed each path.
A path may have zero or several owners. A track change cannot prove who
wrote a line. If a definition disappears from one file and appears under
the same name in another, check for a move even if both files survive.
The comparison leaves such moves and new imports through re-exports,
conditional definitions or assignments uncredited. Coverage is partial.

`matches`, `extra_alerts` and `missed_pairs` compare the preview with distinct
directed `tracked` pairs at this stage. Both endpoints need a unique track
and matching candidate content. Count repeated imports once per pair.
Keep `planned` pairs separate. Only a first observation can earn
`first_matches`. Run the project's own reader or schema test separately.
Neither comparison changes wave admission or acceptance.

With partial coverage, keep confirmed matches and treat a null result as
unknown. Both `extra_alerts` and `missed_pairs` are null. Read `lower_bounds`
for the verified pairs in each category. A miss needs a complete preview.
An extra alert needs a complete candidate comparison. An empty lower bound
cannot establish that the total is zero.

## Test a partition forecast offline

A directory read can suggest a link without predicting the repair. A solo
writer can miss a reader entirely. On a separate explicit request, follow
the [shadow experiment](references/forecast.md) to measure these outcomes.
Score directions and repairs separately. Two calls can identify the same
repair by interface, affected role and failure mechanism even when only
one names a pair. A missing call leaves the vote incomplete.
Use the offline helper only with authorized local inputs. It cannot call
a model or dispatch work. For a hidden comparison the independent operator
keeps **both** the preview and forecasts away from the supervisor and workers.
Skip the experiment to keep the ordinary checks unchanged. A live trial,
transfer or spend needs separate owner approval.
