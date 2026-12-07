# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review only C5: paired timing denominator and five warm observations, seed versus natural reporting, subprocess cleanup, retained-object controls, and whether the deterministic recipe and rollout qualify their claims. Validate focused inputs and concise verdict, no full suite.

## The change under review

The work from `f6fef04` to the working tree at `f6fef04dfc37` with uncommitted changes. Its diff is `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/diff.patch`.
- new: .planning/milestones/python-safety-contracts/notes/phase-5-natural.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-5-pilot-summary.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-5-pilot.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-5-r1/diff.patch` | `7c25823738e614f7beabbc6b00a182a5726ce1cf4d79c24326be3e87b03d76ff` |
| `examples/python-safety/README.md` | `022f0308ca3210cf3a468281179fbee132fb720926230d2eb34910a1201a0f4e` |
| `examples/python-safety/pilot.py` | `faedd441f63f06314ebf443557b72e849610e6d20d5fd2e5e87036f2443b32fc` |
| `examples/python-safety/workloads.py` | `a70c3ff8c4ab97de6d49dae6b94a716b7b4d75325522ff1812ffb8c0ba7199ee` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-natural.json` | `6029f86e675e8d879e5fd845886f28de531db7d095ae05c51f6b78054545fb10` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-pilot-summary.md` | `eebb91083e4363f04436038e6e6f9caf15558b8499ed8c33a8460c694abae97d` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-pilot.json` | `fdef1bfc33a0c7275747c4fbb586ebfd41f3f3af2d707d8d9ab90f0d3002ec76` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-spec.md` | `7e41e136819e667486c3e2e74819ec6c485d95a3633b3cb450f4ae76fc39b08e` |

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
