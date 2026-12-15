# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review gnd-application-extension phase-2 against the approved plan, in particular Verify repairs to F1 through F3 against the first review. Round 1 examined the complete implementation diff since b12f8aeb. This packet contains every repair after the original review was retained at fc122109a7f6b4fca213afb2f6a36dc0bc844e02. Look for broken inputs, mode or ownership claims and regressions caused by those changes. The full JSON trial outputs are recorded separately by the supervisor. The owner selected auto=true and Gemini through close. Inspect the scoped artifacts read-only. Do not edit or run tests. Seek counterexamples and distinguish genuine defects from preferences. Give concrete reproductions and line references for material findings, each starting F1. or F2. etc. If none say No findings. End with a single verdict APPROVE or REQUEST CHANGES.

## The change under review

The work from `fc122109a7f6b4fca213afb2f6a36dc0bc844e02` to the working tree at `c76ad894cc78`. Its diff is `.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2/diff.patch` | `dede8c49e2d8dbbc9bfa763dd5fbb8e8eb602cf49ad25fef8d2315143bd5e9e3` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/executed.txt` | `e20b29bb6b06d37d201bc85607938004387700664345989eb1efd99ae615d995` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/trials.md` | `e51401cddbd3f4898e31e8bca045036cf89c89f72d3db86843bda18690b7b091` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/verification.md` | `1657be9fa61a065f4d22bb2a48a40f917d5b819087530a916999d58086dd97ab` |
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/FINDINGS.md` | `17ecab14714ff8179087bc46d05b7fb596e7f3c9ab7a6659ef6dd73a2deccd13` |
| `tests/fixtures/gnd-existing-applications/extension/README.md` | `e875eefc073c55d04274d0148c41796a22436353692ceb21e15988a7f88f79c7` |
| `tests/fixtures/gnd-existing-applications/extension/checkout.py` | `d2000bb54c6b204036dd69031477ec753c600b5f5018d4f0e9380186a94358bf` |
| `tests/test_gnd_existing_applications.py` | `13c7868e60e26e98fe432ba0c4796549597d1c1933a60c1fef9e10149ac83ae3` |
| `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` | `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b` |
| `.planning/milestones/gnd-application-extension/notes/phase-2-spec.md` | `6241ab65ac42f6b82f3ad335b5c12ddc819bfc8e7aa50a8528124520371e5b02` |
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/review.md` | `aba375edc67acd15a0a94f82a291927f07f485579b1c0950d717fae5987114e8` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/review-controls.md` | `48ea1ce0c3d3679c3880abd55e4730b26edc983c246e5da553268863400b9989` |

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
