# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the phase 2 spec on this source-only projection of 2167cfd7 from d3b539d9. Check registration before dispatch, durable partial usage, independent driver, single reviewer writer, identity and overlap, privacy and legacy compatibility. The combined story expects 158 fresh, 42 cached and 28 output across 4 of 7 attempts. Focus on concrete reproducible errors. Limit answer to 500 words. Report any truncation. Start each finding with literal F1:, F2:, etc and give path, input, expected and actual. Finish with exactly VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `d3b539d9` to the working tree at `d3b539d9596c` with uncommitted changes. Its diff is `.planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2/diff.patch`.
- new: .planning/milestones/delegated-token-accounting/notes/phase-2-spec.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/delegated-token-accounting/notes/reviews/phase-2-r2/diff.patch` | `6342e60d4cb63070431908a0f9851371124f9713b6fbae9682c80e8f567c9a6d` |
| `skills/coders/scripts/usage_accounting.py` | `93b1db7f837556e9680a6713af4791a52ffa85a95f869255ed205204eccfa8a4` |
| `skills/coders/scripts/usage_capture.py` | `25487df772f08a32a5887b6402c5f94564f99ecc4e1e58865a5a9423b7199350` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `43206d14d4995f9627a1c2b2020e676cc861f245a0ce27cfd7a8a0302a0b80c8` |
| `.planning/milestones/delegated-token-accounting/notes/phase-2-spec.md` | `19146acdd37691b2045c8bfe857d509dc4cb9c8112c9d9efb878c758853be334` |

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
