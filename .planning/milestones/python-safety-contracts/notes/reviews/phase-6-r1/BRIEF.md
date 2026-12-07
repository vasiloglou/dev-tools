# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently walk through Fable 5.2's GitHub Pages guide for C6. Check the exact manifest and commands, authority and result claims against implementation, seeded replay and correction against the fixture, and measurement claims against the evidence. Identify blockers and distinguish factual mistakes from wording. The local check found one unbreakable test id at 390px and added break opportunities; current navigation, relative links, desktop and narrow preview pass. Access only listed evidence and relevant local source; no network tools.

## The change under review

The work from `e4c2180` to the working tree at `e4c218095aec` with uncommitted changes. Its diff is `.planning/milestones/python-safety-contracts/notes/reviews/phase-6-r1/diff.patch`.
- new: .planning/milestones/python-safety-contracts/notes/phase-6-author.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-6-r1/diff.patch` | `3a9d2950293a3b14d1889869a3db2b73fc30c131801d067b7e61449c2215aaca` |
| `docs/adopt.html` | `794a2cdb5df716681cdbb387856d24c9b771c4a5d1acda19bb87ec7cb3d95cf5` |
| `docs/components.html` | `b0b52854ed07a85c5b967cc7a8c55f9e60ae288e647fc5c2adb5eac35ee69012` |
| `docs/handoff.html` | `22582da0fc4fb95c3196b63deb27461def945c94539abdd0195bcd6cf6219b4c` |
| `docs/index.html` | `bbe67c2977f78fd50c05ca14f85ac32c1b7e627532a75c881f00cb5f62b7991a` |
| `docs/milestone.html` | `e64b401c265d2b4d4c482426ff90ba4ddb89004b842f0180aa557ad0ad49dc96` |
| `docs/python-safety-contracts.html` | `e90c1256b838e92052d5a9b56a63a31b44e7c391d093f80b192d9226805536ed` |
| `.planning/milestones/python-safety-contracts/notes/phase-6-author.json` | `2f4832241c44b1639e34d8d509cee11c456f888bda9817b25c9b777cd6b39c4a` |
| `.planning/milestones/python-safety-contracts/notes/phase-6-spec.md` | `674e37cc2b45ca5f5eeb12b86a8f4cc0c0e277e2973d8bbdfbc1dfcef462c1e5` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-pilot-summary.md` | `5a2abcd6d1015f6457dc642183b284a7e9a04a6b70b7181c2135c14ccc375388` |
| `.planning/milestones/python-safety-contracts/notes/phase-5-pilot.json` | `fdef1bfc33a0c7275747c4fbb586ebfd41f3f3af2d707d8d9ab90f0d3002ec76` |
| `skills/commit-checks/scripts/python_contracts.py` | `100ffcfa07f1893ac930ab64f63acde6eaad03a169b5e8818a7ca54090e75088` |
| `tests/test_python_safety_workflow.py` | `eb4100e9d1f961596c68e9077bc941b4d081a07b90c23dc8ff67d494b87e7502` |
| `tests/test_python_contracts.py` | `5d1d4a7313a80440f3cca159461d2708044f8557e7b6c4fbf260e07223a2234f` |
| `examples/python-safety/README.md` | `188a77ea8f74ee87e2f7de7aec5254d03a9a1e5a4f6825233021f5cc41b21683` |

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
