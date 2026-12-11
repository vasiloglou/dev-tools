# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Refute the F1–F3 repairs or show a remaining blocking counterexample within the specified replay contract. Keep the review under 200 words. Do not add new requirements.

## The change under review

The work from `c8cbbfe09134f807c838b1d6c2a32d49d9f1daf1` to the working tree at `ccb91de71820` with uncommitted changes. Its diff is `.planning/milestones/dependency-update-routing/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-update-routing/notes/reviews/phase-1-r2/diff.patch` | `1b42c5c5f71d1d95dd6b3d744091e230995b410195bc91b4d70b63705bdf046a` |
| `.planning/milestones/dependency-update-routing/notes/reviews/phase-1-r1/FINDINGS.md` | `3a28b0a28dbf828df19b77c344e269ad77ecc62ee4e80dc23818e1d9221df1ce` |
| `tests/test_dependency_routing.py` | `ed7c8b5653ac45ab9e55995b01f9537048863ed8474b4fae1a0d4c441282b15c` |
| `.planning/milestones/dependency-update-routing/notes/phase-1-spec.md` | `4a430506acf595ce9c1463eaf10aa467b4c056052ca6fc78c914a77fcbbcd75a` |
| `tests/fixtures/dependency_routing/latest/manifest.json` | `c3fbb5362b130950bccdfb13922b353dc91e6d319c4cd7b429703407d26e1872` |
| `tests/fixtures/dependency_routing/latest/events.json` | `49a5f1b57f20743fc34f521da223448b757e6dc3a707a0654344c8df65627518` |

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
