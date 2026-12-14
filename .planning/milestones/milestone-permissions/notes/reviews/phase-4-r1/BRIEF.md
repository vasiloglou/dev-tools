# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the supplied phase 4 canonical diff and spec against the stated behavior and project rules. Use only the packet, no tool use. Evaluate normal workflow correctness, accounting, compatibility, tests and documentation. Report numbered findings F1, F2 etc with exact locations, expected versus observed outcome and user impact. Separate verified claims from limitations. Do not request external qualification, live activity or a different reviewer. Automatic support is restricted to local offline MLX on macOS. Historical evidence and generated copies are checked separately by the coordinator. End with a supported verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The private approved invocation and exact brief lead to a single synchronous local review, with a bounded response and no automatic cloud or controller use.
- C2. A reservation survives interruption, cumulative and per-milestone limits are respected, and duplicate attempts cannot spend the same call.
- C3. A local topic commit requires the requested staged inputs, existing hooks and attribution. Existing one-time workflow and panel rules continue.

## The change under review

The work from `b12c23bb0813a594fa8de27aeecc9596b0919219` to the working tree at `265d5d91ea7d`. Its diff is `.planning/milestones/milestone-permissions/notes/reviews/phase-4-r1/diff.patch`.
- Canonical phase diff from exact base to head. It includes all changed source, tests, site documentation and release controls under skills, devtools, tests, docs and agents. Additional whole files are context. Generated copies, component metadata, reach dispositions and planning history are checked separately.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/reviews/phase-4-r1/diff.patch` | `96eb6fbb43e0c025ff5ac93924759d90e54f2c8cfb96af0c1745943ba9991e66` |
| `.planning/milestones/milestone-permissions/notes/phase-4-spec.md` | `c4e8ac48cb4b765b1c50d5c7a30d467dc9627aecc3acaa503924c5f0a8edddd0` |
| `.planning/milestones/milestone-permissions/notes/phase-4-launch-ceiling.md` | `571277a753d9d906f5828f2c28c7d569a59061bfa4a1ee2c1c4fe0ff6d4f1406` |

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
