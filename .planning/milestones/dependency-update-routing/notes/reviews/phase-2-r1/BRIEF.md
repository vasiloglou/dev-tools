# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the pilot contract using legal coordinator inputs. Check changed code for fitted examples, stale integration and unauthorized recipient exposure. Name only concrete high-impact failures. Limit to 250 words.

## The change under review

The work from `d9418cc8f6f6aff4d9be02675a212fc7efca8912` to the working tree at `d9418cc8f6f6` with uncommitted changes. Its diff is `.planning/milestones/dependency-update-routing/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-update-routing/notes/reviews/phase-2-r1/diff.patch` | `95ec03c10a50e49d46d7e703d5d676fd193c3dcc6379b1b30bd49a4bf7cf7a01` |
| `tests/dependency_routing_pilot.py` | `1f24f42cd26646fe39d90c020f0e9a1922dad8a7fc8507efaf88f60731f8a897` |
| `tests/fixtures/dependency_routing/PILOT.md` | `63ab3086944df5a46e7b05f12531f923e874bc3795b229958a82bfe98b54ed86` |
| `tests/test_dependency_routing.py` | `e1ee6300b306818bef2df351e12b0a126161184d11a4f4a6972ceda497f5cf60` |
| `.planning/milestones/dependency-update-routing/notes/phase-2-spec.md` | `a1d90b05b7d8d3ad80462df22383fd7b7ce890c5aa71e7f1a465212bfec74048` |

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
