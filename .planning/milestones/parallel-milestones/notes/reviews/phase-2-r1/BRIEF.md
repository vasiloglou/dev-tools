# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review #171 Phase 2 at eb16d4b4. Find the top four or fewer concrete correctness defects. Prioritize actual scheduler, worker and reservation behavior. For each give F number, file and line, reproducer, expected versus actual and impact. Keep the answer under 650 words, state what you verified and could not check, and quote the last six words of the supplied answers to check delivery. The delivery limit requires a zero-context Git patch. It includes all changed source, tests, documentation, examples and delivery controls. The driver compared 14 duplicate installed files with their sources. Generated copies, plugin manifests, rendered skill entries, project records, component metadata, unchanged helpers and evidence are outside this packet. The approved expected outcomes follow the patch. Each leading tab after a plus sign represents four spaces in the original patch. Read these as spaces.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Only independently verified inputs and current grants permit effects. Each successor and close rechecks authority, proof and scope.
- C2. Milestones can overlap without violating worker and account limits, wave reservations or shared file freshness. Uncertain launches retain ownership until reconciled.
- C3. The evidence chain, stop handling and tests distinguish a verified result from a message or stale revision. Both installations and sync preserve existing behavior.

## The change under review

The work from `9d71819898edf940b1be4a3bf2a321b7fb7f5d44` to the working tree at `eb16d4b42d60`. Its diff is `.planning/milestones/parallel-milestones/notes/reviews/phase-2-r1/diff.patch`.
- The delivery limit requires a zero-context Git patch. It includes all changed source, tests, documentation, examples and delivery controls. The driver compared 14 duplicate installed files with their sources. Generated copies, plugin manifests, rendered skill entries, project records, component metadata, unchanged helpers and evidence are outside this packet. The approved expected outcomes follow the patch.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-milestones/notes/reviews/phase-2-r1/diff.patch` | `2109d251ddcbb30482b930adb265a64dd2e7d0e676eea59bc7e3ac1fd4eda4eb` |
| `.planning/milestones/parallel-milestones/notes/phase-2-answers/README.md` | `e4d3310c4d36d602a481399e92e0f1d7936702f56d71722affd3dcd5580e24dd` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
