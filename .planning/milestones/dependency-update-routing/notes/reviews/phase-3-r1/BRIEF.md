# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the controller, accounting and adoption rules using the normal frozen schedule. Check for accidental treatment differences, unsafe fallback, and unsupported outcomes. Report concrete consequential defects only, at most 250 words. The live results are outside this code review.

## The change under review

The work from `c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d` to the working tree at `aa6afc2cdedf`. Its diff is `.planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/diff.patch` | `6fc9964b3938f68014d4857e4f5956444d4e82983f04e551bff6b49fcd8b850a` |
| `.planning/milestones/dependency-update-routing/notes/phase-3/freeze.md` | `343f24c8265c77d4d8f37d3e21126a07236fa520af2a9b2c5e42744d4509d81f` |
| `.planning/milestones/dependency-update-routing/notes/phase-3/preflight.md` | `ff3d676f024686dadbccda004e576184a4f03de6be9e1ff7e124e5c193b72b41` |
| `.planning/milestones/dependency-update-routing/notes/trial/README.md` | `cb642ec04a9a128ddf631b6b9ba2977dee53e33abecbfedabcff1fd1f9462504` |
| `tests/dependency_trial.py` | `ddcb65375eb33786340917310bb0cdb4bd3b10f2e9f32f95f2d8f25fd487ff16` |
| `tests/test_dependency_trial.py` | `c1c5e94f121eef321e3ea8dcf3f4c1c9e0134c1203df77e4479e6615f41367f9` |
| `.planning/milestones/dependency-update-routing/notes/phase-3-spec.md` | `901da8148769de98420c8572bfd61efdc42726f42cd34ef809ab620bbc0d51d2` |
| `.planning/milestones/dependency-update-routing/notes/dependency-update-routing-plan.md` | `2d418cfed768d1f9607e1a0a1f91d71467529cc48e999fc178a1b0c252604a51` |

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
