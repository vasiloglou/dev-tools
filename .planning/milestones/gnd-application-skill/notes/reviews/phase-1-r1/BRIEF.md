# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this example implement the approved phase 1 contract on GND 391db8de, and do the tests establish the application outcomes in both interpreter layouts?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A hypothetical post state is published only after acceptance.

## The change under review

The work from `75051be1` to the working tree at `75051be1cf19` with uncommitted changes. Its diff is `.planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/diff.patch`.
- new: examples/gnd-application/README.md (not tracked yet, so not in the diff: read it whole)
- new: examples/gnd-application/model.orm.yaml (not tracked yet, so not in the diff: read it whole)
- new: examples/gnd-application/select_number.py (not tracked yet, so not in the diff: read it whole)
- new: tests/test_gnd_application.py (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-skill/notes/reviews/phase-1-r1/diff.patch` | `746fdb47f3458d34d179adcbc74b935fb76304a60cc0bb98e4b5de4c2eaaa907` |
| `.planning/milestones/gnd-application-skill/notes/auto-intake.md` | `ac7bc8bfca6a723ac07df3a7c5abcc5612f352dd412976cf3719c985e12aabfd` |
| `examples/gnd-application/README.md` | `12b322e51337d13bddd3aa9f92e430a6d0a694613818987d3bb1ad80f7fea189` |
| `examples/gnd-application/model.orm.yaml` | `e01df701c35ebe022974389ad1e78ddf75ef5da1c9bf9d1c0a0156bdb03dddb3` |
| `examples/gnd-application/select_number.py` | `3bf8166e81481eb9c135d6032729a28a790730b3828904cc6a0e544e3983d663` |
| `tests/test_gnd_application.py` | `ecc13a4c98476941359ba739754f3253c777b9848f9e74c656fbe0da8dbf2325` |
| `.planning/milestones/gnd-application-skill/notes/phase-1-spec.md` | `bc53568388a38ec187889542418ff3ae6ab123bd5814cac40381f9cf33b62191` |
| `.planning/milestones/gnd-application-skill/notes/phase-1-spec-amendment.md` | `8b2b52c0d2e4cbf409c691d01e1242a7ce45a422ab637b6616e3196233fb429b` |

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
