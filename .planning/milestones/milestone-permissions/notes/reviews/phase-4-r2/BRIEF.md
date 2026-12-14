# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the exact repair diff and present source against the amended spec. Focus on phase-4-r1 F2 zero balance and F3 pending watcher compatibility, the local hook control, documented limits and MLX token cap. Use only this packet, no tools. Report numbered findings with expected, observed, location and concrete user impact. Distinguish limitations. End with a supported verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The private approved invocation and exact brief lead to a single synchronous local review, with a bounded response and no automatic cloud or controller use.
- C2. A reservation survives interruption, cumulative and per-milestone limits are respected, and duplicate attempts cannot spend the same call.
- C3. A local topic commit requires the requested staged inputs, existing hooks and attribution. Existing one-time workflow and panel rules continue.

## The change under review

The work from `4cf3bd1611d4033e143645713c19dbcfd108ce5f` to the working tree at `029ebe9c4722`. Its diff is `.planning/milestones/milestone-permissions/notes/reviews/phase-4-r2/diff.patch`.
- Canonical phase diff from exact base to head. It includes all changed source, tests, site documentation and release controls under skills, devtools, tests, docs and agents. Additional whole files are context. Generated copies, component metadata, reach dispositions and planning history are checked separately.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/reviews/phase-4-r2/diff.patch` | `037fdeec90ef31a19ba05c5448af165ed82a8b616658a3efecbe94a95ba8e5f8` |
| `.planning/milestones/milestone-permissions/notes/phase-4-spec.md` | `c4e8ac48cb4b765b1c50d5c7a30d467dc9627aecc3acaa503924c5f0a8edddd0` |
| `skills/milestone/process-phase/scripts/milestone_grants.py` | `b205904b4c1fb38553634469020d29d582d8f290c94c5c2b42720b9e9c7cd8cb` |
| `skills/milestone/process-phase/scripts/local_review.py` | `cfecaa83d9f3177c968976c95edfd52000a0557dd309c5eeaf4d2db569ba87bb` |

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
