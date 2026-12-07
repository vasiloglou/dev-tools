# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the Phase 2 repairs dispose of the recorded scope, retry and coverage findings and sustain the C2 claim across neighboring paths? Execute ./check-packet and challenge with legal synthetic inputs only. The private pilot and tools outside the packet are outside scope.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C2 records replayable known totals and coverage without including unrelated work

## The change under review

The work from `f04253932d4b73ab9fe71c564018c4b359ba70c4` to the working tree at `40f2662be247`. Its diff is `.planning/milestones/development-token-accounting/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/notes/reviews/phase-2-r2/diff.patch` | `f76425f66842a51cad161d43959fc5d3cf9873f6f6dfe33c33cefa4eb2cd2248` |
| `.devtools/components/COMPONENTS.md` | `ac3120d5e094b112f8443f3d5999196b0183e497ac2e51313a25cd789c70fe3d` |
| `.planning/milestones/development-token-accounting/notes/phase-2-gate.md` | `b995a3d19f45235e955751863be3283cef4e98b0fc919e957ca4beaa1627d55a` |
| `.planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.json` | `de6c0d76d435dd667ffd6cff65ef30aecae00d6d117997e8dfa9a3f11287944f` |
| `.planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.md` | `a8b9da2995c0dae9e85ba81d0bdd710a8439bd2c77470095acdf8da7cbdf62e7` |
| `.planning/milestones/development-token-accounting/notes/phase-2-spec.md` | `83252fa1876c23acaba74b05913ae2bdd76a92ce2841ebc47d0ab712b0e3ddc7` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-2-r1/FINDINGS.md` | `b679e1a4b6273d2a26350a78ccd976d27bc13ed2c30de21036c93fffcd9d8039` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-2-r1/review.md` | `f62e8e0a88d0afa515b807fd0351be9ed0658a1ae8f0e6d8d237fca5f5931a54` |
| `devtools/PLUGIN_VERSION` | `f9053f799affbb63b8aee3aae069e12943ea1e19d0d952a4449eea43c56ec94b` |
| `docs/coders.html` | `4f0e6276000f72a8d22c5a617d2857d0cedb23812758b0d454b7e19f2a3bf858` |
| `skills/coders/scripts/usage_accounting.py` | `dc9be762bc4cc786fb145e6b5888f7967e1af0c8e574ac75882f9fc81c58496b` |
| `tests/test_usage_accounting.py` | `95dfed6d0d3eb8ffc6c2fa23fc05ca67532c8608d154072492f098c75bc6f047` |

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
