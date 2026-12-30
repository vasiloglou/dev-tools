# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the updated public PR diff and issue a final VERDICT. Focus on whether 7e73a40 corrects V1 (existing roots outside the growth classification scope) and F4 (sync must compare the resolved delivery release), including explicit sources and transient upstream snapshots. Identify any new blocking regressions. F1-F3 and F5-F7 were verified and deferred by the owner. Driver verification: both new regressions failed on 4784c1a; 160 focused tests exited 0 on this head; two fresh witness runs matched the new capture and the historical result apart from the proposed commit and tree IDs. You can issue a final read-only judgment without creating any fixtures; distinguish driver observations from your own. Return your verdict now, not a plan.

## The change under review

Pull request #82, https://github.com/vasiloglou/dev-tools/pull/82, at head `7e73a40fc258eb27e9a0064303403a2dfdfc5b67` (base `ad0331a6b3254afea55625bb625344955510f0f4`). Its diff is `.planning/reviews/pr-82-r3/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-82-r3/diff.patch` | `819db10b610ad2dbf2041a2177f1c67ade2d2ed62ac2c02e0ca44991545c2b59` |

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
