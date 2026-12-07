# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the Phase 2 historical importer meet the spec for scope, disjoint counters, deduplication, coverage, and safe deterministic replay? Execute ./check-packet. Challenge the code with legal synthetic inputs only. The tracked pilot aggregate is available, but its private sources are outside review scope.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C2 recovers known totals from both source families, preserves coverage, and prevents unrelated work from entering the report

## The change under review

The work from `51f7b57c1a35008926c04c78e404880334be0f71` to the working tree at `a87e78a14b0d`. Its diff is `.planning/milestones/development-token-accounting/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/notes/reviews/phase-2-r1/diff.patch` | `1038adb12e79cde6d63443ef6ce934766b2d3aaab0d65b3de239b8c8b89d4c97` |
| `.devtools/components/COMPONENTS.md` | `ac3120d5e094b112f8443f3d5999196b0183e497ac2e51313a25cd789c70fe3d` |
| `.planning/milestones/development-token-accounting/notes/phase-2-gate.md` | `b995a3d19f45235e955751863be3283cef4e98b0fc919e957ca4beaa1627d55a` |
| `.planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.json` | `aa8fb3d9bd23c885c9accf2e26ccb9750c4184fc3fad07e0e174f99b62323a7d` |
| `.planning/milestones/development-token-accounting/notes/phase-2-spec.md` | `129a373294947a7d10a0f0023569f4bc80e431f0db8460b4a8af342fd2075b99` |
| `devtools/PLUGIN_VERSION` | `f9053f799affbb63b8aee3aae069e12943ea1e19d0d952a4449eea43c56ec94b` |
| `docs/coders.html` | `4f0e6276000f72a8d22c5a617d2857d0cedb23812758b0d454b7e19f2a3bf858` |
| `skills/coders/scripts/usage_accounting.py` | `e2d45c1d727a4458e6337ca73b499e52b12754dfff9c2e46924c5c0dde9fdc2b` |
| `tests/test_usage_accounting.py` | `d5dd9906eff148ab6da7de6d9b3f09b1b86a698f95af6e2156e98275d5c4d19d` |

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
