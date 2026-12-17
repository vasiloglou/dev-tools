# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent refactoring review of #177 phase 1 at the tested revision before further edits. Inspect refactoring-input.patch, the cumulative implementation diff 899d574d..43fa3c03 with compact context. The ordinary tracked diff from the refactoring baseline is empty by design. Review the supplied code and tests for avoidable complexity, duplicate primitives, unnecessary checks and correctness defects. Try to refute the criteria, including legal cases absent from the fixtures. Identify exact path, counterexample, impact and smallest repair. Assess whether removing any new structure is warranted. Excluded from the compact input are generated files, project adoption records and the executable roadmap reviewer copy. The latter was previously a link and is byte-identical to its canonical milestone source. Both installations take it from the canonical source. State the last file you could read, report truncation, and distinguish omitted context from a product defect. No live client or gate results are claimed here.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Entry requires complete catalog coverage regardless of ownership. A read-only selector warns and a writable start can recover through Build or Update followed by a retry.
- C2. Reject ambiguous paths and unapproved exclusions. Preserve caller routing, diagnostic and clean checkout behavior and verify current source and uncached search results before reuse.
- C3. The shared implementation can serve the roadmap, milestone, plugins and directory sync without redundant branches.

## The change under review

The work from `43fa3c031f3775646ac5a665f281d30d8b5f036b` to the working tree at `43fa3c031f37`. Its diff is `.planning/milestones/required-component-index/notes/reviews/phase-1-refactoring/diff.patch`.
- new: .planning/milestones/required-component-index/evidence/phase-1/refactoring-input.patch (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/required-component-index/notes/reviews/phase-1-refactoring/diff.patch` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/required-component-index/evidence/phase-1/refactoring-input.patch` | `fd856811816685387f5f28a3b13024b4b90098caa66995cf6f26b9796d5acd9f` |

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
