# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review gnd-application-adoption phase-2 against the approved plan, in particular Try to refute F1 and F2 repairs against the first review. The previous review covered the entire implementation diff since 3a422eb3. This packet contains all repairs from a72786bf7f36ea9d5da292786c059fa07a557c9e, the phase 2 plan, spec, updated fixture and tests. Inspect malformed reports and ownership, the difference between published effects and the hypothetical post-state that real pinned GND actually computes on violations, reversed evidence, connected versus partial integrations and zero writes. Recheck the actual cases and regression ability. The four larger JSON captures are compared separately by the supervisor. The owner selected auto=true and Gemini through close. Inspect the scoped artifacts read-only. Do not edit or run tests. Seek counterexamples and distinguish genuine defects from preferences. Give concrete reproductions and line references for material findings, each starting F1. or F2. etc. If none say No findings. End with a single verdict APPROVE or REQUEST CHANGES.

## The change under review

The work from `a72786bf7f36ea9d5da292786c059fa07a557c9e` to the working tree at `5aeac9777186`. Its diff is `.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2/diff.patch` | `561d69f6f40e16b1c0558db49cde4e05930071d5caca6352895be1411ff34b22` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/executed.txt` | `28acdb655490e97ca2f64de5d509d59d832f1fabc54a2fd7d2341c6c1c22b818` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/trials.md` | `beff5d4fc51ae6776e3eb9b944ac4ec5370a4be15cbcf8447daada18e154af17` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/verification.md` | `9f918e3b7dad824bd0beaeddd518e3d9ef5773348f55395631b985374d1df249` |
| `.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/FINDINGS.md` | `ae1091e5adacb9bbedcb46167ee873b7ba6bb473cf3642630bdda5172c9f5b8f` |
| `tests/fixtures/gnd-existing-applications/library/policy/src/renewal.py` | `df0a08fd2fc64851efe70ccf60e507dec836dddd191afe97a9348acf56f506c8` |
| `tests/test_gnd_application_adoption.py` | `3dc22e269484cad064bbfd0349f12c7e518af56f7f33f237effa171af1098960` |
| `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` | `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2-spec.md` | `d40d689d7829ed8a9c4c0c5d2db771be051c96582c1a4100e4269d86e99e62b7` |
| `.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1/review.md` | `5efc263d44cb279db89690fced867dc7d043f4363330c9526bb048cbe9ad1275` |
| `.planning/milestones/gnd-application-adoption/notes/phase-2/review-controls.md` | `b5f7ec4d27ff02c2f9c8766b12b4283fe8194b9e42452faca70b510ad3fdc858` |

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
