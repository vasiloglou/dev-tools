# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the phase 5 canonical diff and context for installed permission intake. Examine behavior, compatibility, prompt fields, signed scope, balanced accounting, privacy, documentation and test coverage against the approved phase 5 spec and plan. Use only this packet. No tools or external activity. Report numbered findings F1, F2 etc with precise locations, expected and observed behavior and user impact. Identify limitations. Generated copies, reach and historical evidence are checked separately. Offline-only MLX is qualified. Live native client behavior remains outside scope. End with a supported verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A1 and A2 retain explicit delegation and independent measurement while reducing repeat consent and isolating trust changes.
- C2. A3 and A4 group only real differences and never convert missing authority or a refusal into standing use.
- C3. Dual installations resolve the active provider before intake and retain the private accounting lineage.

## The change under review

The work from `06d1ace34c27c9bb4e7d9bdbcdede63f90838e74` to the working tree at `54e267112954`. Its diff is `.planning/milestones/milestone-permissions/notes/reviews/phase-5-r1/diff.patch`.
- Canonical phase diff from exact base to head. It includes all changed source, tests, site documentation and release controls under skills, devtools, tests, docs and agents. Additional whole files are context. Generated copies, component metadata, reach dispositions and planning history are checked separately.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/reviews/phase-5-r1/diff.patch` | `195d95ca4a5f9affa63113a3b19b7d147acd94ed39e1d06acd2d32ce88cceb29` |
| `.planning/milestones/milestone-permissions/notes/phase-5-spec.md` | `00f73e78c883e64581bc9d92f036f570f95e10a1d5ee24ea7f579d1677c61f2b` |
| `.planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md` | `e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513` |
| `skills/milestone/process-phase/scripts/milestone_permissions.py` | `db45398235a413165e6adb7c1b478f14f193c5f911cd43dc958f541656dcbe1d` |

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
