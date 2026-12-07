# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the Phase 3 repairs resolve the recorded findings and sustain C3 across related paths? Run ./check-packet. Use synthetic probes only. Do not execute the live witness driver or access its private inputs.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C3 captures phase crossing and resumes, preserves scoped child and reviewer attribution, and keeps unavailable usage explicit

## The change under review

The work from `87f6fac7b37a726c38262513aa8c7221c9f23160` to the working tree at `98f676b88d76`. Its diff is `.planning/milestones/development-token-accounting/notes/reviews/phase-3-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/notes/reviews/phase-3-r2/diff.patch` | `b675d4d95f20e459c8ca88c813e43ebd0129711bd78b978d311cee696b8d9a71` |
| `.devtools/components/COMPONENTS.md` | `23c32e0f6c7dc4a1aad7b0202e74643a6288bfe77d21bde195ad0a414482ab56` |
| `.planning/milestones/development-token-accounting/notes/phase-3-gate.md` | `b4b84e43be891c1379c0636f24b581346a2f57ae945cff81a5d7dabc55316f29` |
| `.planning/milestones/development-token-accounting/notes/phase-3-live-evidence.json` | `31a81bb30b7c7049b603d4c16323b30414d0d3214b2c21255d062db743ec4dcf` |
| `.planning/milestones/development-token-accounting/notes/phase-3-spec.md` | `be882e045f58bf42697bd499470d665471bfb86f8d105717b6cd40fc4cbace42` |
| `.planning/milestones/development-token-accounting/notes/phase-3-stream-witness.py` | `c7dde26eaaba30b87339853065781956f8500fb2d860656f0fb0f617a8702fa5` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-3-r1/FINDINGS.md` | `ebcddb882aaa72473321ef94f3974f6ea2ae1891b4233a7abbbca324cc4e5cc5` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-3-r1/review.md` | `8126abe1e33006d4a01cfb21992352474fcb5a7235eeb6232180124f29b3d130` |
| `devtools/PLUGIN_VERSION` | `d0bb6d812c4e90e51125d492f802f07ef44caa77d04b54c86f6fb6c1e2ade20e` |
| `docs/coders.html` | `e356454c2b9d6823325967c5aafe37221086127d40ef70d5d93475af232790ea` |
| `skills/coders/scripts/usage_accounting.py` | `e976a503f0e36306c8be2c9865b51556a3a2317c71249dc2a1c9cc53b99d4470` |
| `skills/coders/scripts/usage_capture.py` | `13b786dd92c29d5a76cb5df7c285118adfa3b076b993b4b63a7fa30df92aaaa1` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `f5ca6998435a9bd27fad83b84827b5846029d6c5243fb0c82fd3745643dadbb1` |
| `tests/test_usage_capture.py` | `56eae68fdfe8ddfe230e8100435f90e50d58f44f218370c954914fbfb2fd1fcc` |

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
