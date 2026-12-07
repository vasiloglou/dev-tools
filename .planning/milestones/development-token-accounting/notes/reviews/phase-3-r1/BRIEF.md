# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the Stage 3 product change substantiate scoped capture, lifecycle outcomes, overlapping history and review-text compatibility? Run ./check-packet and probe synthetic cases only. Do not run the live witness driver or open any private trace sources.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C3 captures both interactive routes and both review streams, with scoped phase boundaries and truthful unavailable evidence

## The change under review

The work from `811218aa2dc062721cf93bfb38e06a0f4dfaf5e4` to the working tree at `ff431924c65a`. Its diff is `.planning/milestones/development-token-accounting/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/notes/reviews/phase-3-r1/diff.patch` | `abfc3289f68ef64e8209ddf4fec95f6294663894a1abdc43364946bb8e5fdc9a` |
| `.devtools/components/COMPONENTS.md` | `23c32e0f6c7dc4a1aad7b0202e74643a6288bfe77d21bde195ad0a414482ab56` |
| `.planning/milestones/development-token-accounting/notes/phase-3-gate.md` | `b4b84e43be891c1379c0636f24b581346a2f57ae945cff81a5d7dabc55316f29` |
| `.planning/milestones/development-token-accounting/notes/phase-3-live-evidence.json` | `9e2174e79d4dfb17aeb3e69d952ebca3c3595ae5327388068661186b85c92232` |
| `.planning/milestones/development-token-accounting/notes/phase-3-spec.md` | `c46ab4acf6a3bead92fe9fc7e5ff0bf5725849c174c9e0df038e9640c76e7fa9` |
| `.planning/milestones/development-token-accounting/notes/phase-3-stream-witness.py` | `c735fef80b97e0503251517e86712e3582f7dd31838a2c36c69ad32de773ab98` |
| `devtools/PLUGIN_VERSION` | `d0bb6d812c4e90e51125d492f802f07ef44caa77d04b54c86f6fb6c1e2ade20e` |
| `docs/coders.html` | `e356454c2b9d6823325967c5aafe37221086127d40ef70d5d93475af232790ea` |
| `skills/coders/scripts/usage_accounting.py` | `ed601ff8495ba9f59d1dc03a1b87ac5242030b8fe30b051dea934a8cbabd5d29` |
| `skills/coders/scripts/usage_capture.py` | `e0130b431bea4634b03243d1db799c26cc781134b1b9b70f6da46a9a8d9f80cc` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `8d433fd547b2dfb308ab5ce6cd3505095205196ed5be2b659dab154b0f2f5cee` |
| `tests/test_usage_capture.py` | `7bfe8ee4918957fb716a49d94ebef7adc67d44263bec19d904bf9a3e9d2e5fb9` |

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
