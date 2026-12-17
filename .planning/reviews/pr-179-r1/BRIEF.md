# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does PR #179 satisfy its claims, and what concrete regressions or uncovered inputs does it introduce? Assess the actual changes at the PR head, distinguishing retained historical patches from shipped code. Provide reproductions for findings and a terminal verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Live status and retained plan evidence now assign F1 through Fn per reviewer for sequential, top-level numbered bold titles.
- C2. Missing rows, gaps, restarts and mixed declarations remain errors.
- C3. Explicit finding IDs still work.
- C4. The native verifier also accepts configured Kimi phase and close reviews.
- C5. Compact phase packets carry the full patch, spec and file digests, and the helper checks the complete inventory before delivery.
- C6. The PR updates the docs and rebuilds both plugins at 0.2.57.
- C7. The retained close replay returned  on the updated branch.

## The change under review

Pull request #179, https://github.com/vasiloglou/dev-tools/pull/179, at head `334e6c3c0269f657f13fb5e0652d7151ebe343ac` (base `0ca95c183329b2dd78c159eab6f0e44e54c13c51`). Its diff is `.planning/reviews/pr-179-r1/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-179-r1/diff.patch` | `58bc82254b6bf6eb5f0e73f50a923f648d2c99d3b1b9751e48e3b1e5d7665194` |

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
