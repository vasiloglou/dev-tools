# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the phase 1 diff meet the current spec and plan without breaking its consumers? Prioritize reproducible material failures. Inspect the scoped feature, test and documentation paths. Use read-only checks only. No other agents, no live services. Return a concise review.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The self-contained public example and answer key show both an existing owner signal and a strict reader failure. The controls catch regression, and the same inputs work in each installed reader and relocated sync.

## The change under review

The work from `bf83a17f` to the working tree at `7eff196291fe`. Its diff is `.planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/diff.patch` | `b0227b50313e9f9205e27cf738855e170d82ccf343b51c88c852eb5dbf3b0c44` |
| `docs/dependency-exposure.html` | `3a7a25d3a0a2683210810015bab74970c065e1b4a0ff9ec3156e32a48aeb5a09` |
| `docs/index.html` | `050b5067d9467d4df9455babf3cd6b6ce3f087ae5acbd40c9066908326b18318` |
| `examples/dependency-exposure/README.md` | `572a2d0f5429eca5d5194fe019993a4ad1d2eae05a5be3117efbcac525b3f93d` |
| `examples/dependency-exposure/round_trip.py` | `1bdd0833cf4763880cc021df02b3050436de409990dd6027cb7bae97e09a87dc` |
| `tests/test_dependency_exposure.py` | `272b7829a23a2379b625702e534796cb93eb2ee6fb30f69b4c84c9dd8ad91e5b` |
| `.planning/milestones/dependency-exposure/notes/phase-1-spec.md` | `13260c703d3fc617cd0209cf355a3d1e948cfabb1d20804a6320fa591fd441e8` |
| `.planning/milestones/dependency-exposure/notes/dependency-exposure-plan.md` | `c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773` |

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
