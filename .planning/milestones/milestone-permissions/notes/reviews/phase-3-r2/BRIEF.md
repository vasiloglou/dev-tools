# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the claims using only this packet. The first file is the exact canonical diff. No tool use. Give numbered findings F1 etc with precise locations, reproducible input and consequence, then verified claims, limits and the verdict. Distinguish actual failures under the documented assumptions from conjectures. Refute the U1 to U7 capture claims. Focus on loaded/inherited sources, changed installation identity, denial, signature and replay, exact commands, changes between preview and write, preserving routing and old usage gates, and installed probe reach. Separate a breaking input within the declared quiescent operator and trusted inventory assumptions from a residual outside them. Examine shared sources once when generated copies are equal. Give specific input, path, outcome and claim for every finding.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A known stale pair can be replaced exactly once after approval over the entire observed impact set. Ambiguity, disabled settings, drift, other scopes and invalid proof refuse.
- C2. Identical authenticated relocation retains the original grant, restrictions and counters. No repair grants client trust or supplies a missing usage observation.
- C3. Both installed providers have symmetric positive and negative evidence. The tests exercise the repaired pair using synthetic driver turns only.

## The change under review

The work from `afdf96466811893158f38bb79035b715063a5d5a` to the working tree at `d17ef2cdc25b`. Its diff is `.planning/milestones/milestone-permissions/notes/reviews/phase-3-r2/diff.patch`.
- Canonical phase diff from exact base to head. It includes all changed source, tests, site documentation and release controls under skills, devtools, tests, docs and agents. Additional whole files are context. Generated copies, component metadata, reach dispositions and planning history are checked separately.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/reviews/phase-3-r2/diff.patch` | `a522662818d35b744aeaa536b2200c360b5a40d36b7047ef4fd31a617ca1bea5` |
| `.planning/milestones/milestone-permissions/notes/phase-3-spec.md` | `b6553c078017139637e23aa2f1614fb9a109fed56262b458873716ecae3ee550` |
| `skills/milestone/process-phase/scripts/milestone_grants.py` | `bb96689b7eecd1d25a491fd69de2854090b9fa9517d0aca1071793af42fae483` |
| `skills/coders/scripts/usage_capture.py` | `80d7e0d5aea640c20cdae1c852f14dbb6173446c1c1a5669e6c1598bdeb8cb32` |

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
