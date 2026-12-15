# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review gnd-application-extension phase-1 against the approved plan, in particular E1–E3 and tests T1–T7. Challenge expected versus actual cases, typed provider necessity, effect vs hypothetical state, coverage and zero-write controls. This phase exercises a bounded fixture, with public workflow and installed trials due in phase 2.. The owner selected auto=true and Gemini through close. Inspect the scoped artifacts read-only. Do not edit or run tests. Seek counterexamples and distinguish genuine defects from preferences. Give concrete reproductions and line references for material findings, each starting F1. or F2. etc. If none say No findings. End with a single verdict APPROVE or REQUEST CHANGES.

## The change under review

The work from `cf581af66ceb6ddebc0a1a236ef104db2f304f43` to the working tree at `a1e3e671d0f8`. Its diff is `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1/diff.patch` | `54f6c71d480efaac4600f172a199c92b6a107b54beece1ec7577e5ce289807b1` |
| `.planning/milestones/gnd-application-extension/notes/auto-intake.md` | `a12b579d1c38ba1119ddba19e7597b78bf8ce7254bfb6bd343dfb3c894b946af` |
| `.planning/milestones/gnd-application-extension/notes/phase-1-spec.md` | `773d09ee9b7b380597bdd4cee9eece94e4fc5b093159f5382d538fd879009f9c` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/README.md` | `23909de58690a539a8049aed4ce4daa3e96fb5af1a4c7fc11fb844d93650691d` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/admission.json` | `81c6d6e5c587caa6c9c8d6ac461ad22dbd5792d5e2988fccda7be981ca7f2fe5` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/executed.txt` | `a31c28c183078c250869d2530bd5148ebe60baab55fa5348fa56037590232a81` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/hook.json` | `0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/observations.json` | `ff7e0b0664fb083826a5172a0aaae2396c983f40284e24c84a40f391691ed655` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/pytest.txt` | `1dd0f82a15c8a6d00d0ca6c0518e0d5921c6c2f7c37ac1aaffa364d167269a3f` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/reach-result.json` | `38d63993ed42e63aba2942a9b05288385e8e0c6e2d4a829be8bed30ea14f862f` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/reach-start.json` | `ad148dfc64b5c7822e30ea9cf4ca548cca6bec2bf8cb388bb5c5a0b874c98a36` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/red.txt` | `f8066de91ba0cdc0489767b69158ebe27a1ed2174dafe27e87dbbd2845225e5d` |
| `.planning/milestones/gnd-application-extension/notes/phase-1/verification.md` | `ffb092effb9e962d4ec06e4e24cc6e250c574cecd5ad676b8d93a49fde80a441` |
| `tests/fixtures/gnd-existing-applications/extension/roster.py` | `b7ffff5eace69551535cda19042eec8a04fd0b92b678ac7318a794aadf3eb069` |
| `tests/test_gnd_existing_applications.py` | `48534a6134c9ea23f2470f31272360ff543fc771c5187d6d36e80dafc8c93eab` |
| `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` | `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b` |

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
