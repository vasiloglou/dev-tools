# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review phase-5-r1 repairs F1 total declines and scope, F2 exhausted repository allowance vs independent once, F3 expiry or revocation vs fresh independent once or verified once resume. Check the exact repair diff against the scope. A once decision never dispatches under the standing grant. Evaluate normal behavior, tests, documentation and compatibility. Use only this packet. Report numbered findings with locations, expected, observed and user impact. Identify limitations and end with a supported verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A1 and A2 retain explicit delegation and independent measurement while reducing repeat consent and isolating trust changes.
- C2. A3 and A4 group only real differences and never convert missing authority or a refusal into standing use.
- C3. Dual installations resolve the active provider before intake and retain the private accounting lineage.

## The change under review

The work from `098cea27008bfb84de51656b64b698986b3c03fb` to the working tree at `39d15db2b4f0`. Its diff is `.planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/diff.patch`.
- Canonical phase diff from exact base to head. It includes all changed source, tests, site documentation and release controls under skills, devtools, tests, docs and agents. Additional whole files are context. Generated copies, component metadata, reach dispositions and planning history are checked separately.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/reviews/phase-5-r2/diff.patch` | `75884765c21a29874b7a94f27c896b350256c79ca89150415b18e4b011c2bd2c` |
| `.planning/milestones/milestone-permissions/notes/phase-5-spec.md` | `00f73e78c883e64581bc9d92f036f570f95e10a1d5ee24ea7f579d1677c61f2b` |
| `skills/milestone/process-phase/scripts/milestone_intake.py` | `fa4e685b0a061d54785c032375ffa98211457b3bbfd7c41181b654371f2620b8` |
| `tests/test_milestone_permissions_journey.py` | `2c162132dc3d99076b8ec3a843efbf73c3bc483258ebe8e583a68e065f993bd7` |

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
