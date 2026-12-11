# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the agy migration on the canonical source, isolation, parser, history and panel contracts. Show concrete reproductions, including legal inputs missed by the tests. Exclude distribution copies, index and ontology metadata checked separately. Limit to 350 words and consequential defects only.

## The change under review

The work from `69804696264e4e8f74585e9a3de4c989921569c5` to the working tree at `69804696264e` with uncommitted changes. Its diff is `.planning/milestones/agy-review/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/milestones/agy-review/notes/phase-1/stream-amendment.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agy-review/notes/reviews/phase-1-r1/diff.patch` | `ae3f52f385859dfe48e1352d6183ac0eea29a011496578029daf243e9697386e` |
| `.devtools/review_tool.settings.json` | `e966594dcac7c0c25489eb185ee16db4b001078eaa40e4e4abb4a0ab8602ce7a` |
| `docs/phase.html` | `d2d1de286e2610b4870915a2f822840d1a5258705f2666151a51275042df5a0a` |
| `skills/milestone/process-phase/references/review-tool.md` | `3c50b806596e405ee97cd308b7697b29937a6d60878530982f1e7210cb0c09db` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `8993c70bed7f8d22848d07d28326dde4f3433de801d85b54433905be49580a0a` |
| `skills/review-panel/SKILL.md` | `633dd17779eb92084b1ce379e5e6146100b7152827c68a4fb3c58688be8395c1` |
| `tests/test_review_tool.py` | `3aa9ea8e20d2f90fa633374e528b1b55f75fde68bb88047664b7f44d393f83eb` |
| `.planning/milestones/agy-review/notes/phase-1/stream-amendment.md` | `2133abd8feb756b10768876584533eb9a6e338659525562e2d186b8b42dd801b` |
| `.planning/milestones/agy-review/notes/phase-1-spec.md` | `f2e266bfa4eb32d07cc14ec8b124ffe4f820c4fce3fd124a06e97d271955e224` |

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
