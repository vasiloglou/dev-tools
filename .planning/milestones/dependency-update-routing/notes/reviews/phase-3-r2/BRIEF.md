# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Check the F1 and F2 repairs and the continuation guard in the current controller. Try to refute the recorded determination. All attempts are finished, no live use remains and the next phase retires the executable. Report concrete consequential defects only, <=180 words.

## The change under review

The work from `ec4768643d2213aeaa90be8c414f26f6a15ef14a` to the working tree at `f3feac2797ff` with uncommitted changes. Its diff is `.planning/milestones/dependency-update-routing/notes/reviews/phase-3-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-update-routing/notes/reviews/phase-3-r2/diff.patch` | `8aad3bfdb7d70d0955e41ad814d88a182cee1acffbf330a7f8598505c20cf0ee` |
| `.planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/FINDINGS.md` | `0a4e1abef646bf913d9c99a8685177c28a0c58bcc9595913beb92db7cc61207e` |
| `tests/dependency_trial.py` | `1fdb36c628971ed31252563ad37465e20288cbe7b979b6950768a6afca60f4cf` |
| `tests/test_dependency_trial.py` | `5d739a362b289c4c9782fda5c78699b59e9d26a512b445ec7bdae9ed0540a821` |
| `.planning/milestones/dependency-update-routing/notes/phase-3/continuation.md` | `bedae371bdf30c4049f16c9dfab0d8de0c2a880c71822eba2ad6afcbad3b58df` |
| `.planning/milestones/dependency-update-routing/notes/phase-3-spec.md` | `901da8148769de98420c8572bfd61efdc42726f42cd34ef809ab620bbc0d51d2` |
| `.planning/milestones/dependency-update-routing/notes/phase-3/baseline.md` | `a36bdf9daaafa00906c589f3f88c8ba90dffdd32c098c3a071433cd599f40f63` |
| `.planning/milestones/dependency-update-routing/notes/trial/RESULTS.md` | `e5614ecc8915346239ea52af86d625e245ba4a2fe48ff18b752d553eb6b68290` |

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
