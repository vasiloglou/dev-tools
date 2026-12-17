# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the actual phase 3 diff for issue #172, starting with diff.patch. Assess the COUNTS runtime and tests independently, especially restart, partial usage arithmetic, missing bindings, identity counting, privacy and refusal. This packet covers the implemented runtime only. Collection guidance remains pending a separate measured turn and will be accounted for at close. Ignore generated repetition. Judge the installed probes, tests and the actual instructions. State observable defects only, with line and realistic case. Each finding MUST start a new line with F1: then F2: etc exactly once per ID. No numbered list. Keep it under 420 words and finish with exactly one VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `0e6fe4b2` to the working tree at `33124558b85b`. Its diff is `.planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r1/diff.patch`.
- new: .planning/milestones/desktop-usage-capture/evidence/phase-3/capture.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r1/diff.patch` | `7147ab8991a223b15b35f833f273752a15bcb9f9202e3ecb815e4bf63bca943a` |
| `.devtools/components/COMPONENTS.md` | `3177004f8bc725f20b1fa92f767f5d507bdcde768777770322e610667e0b481f` |
| `.devtools/components/modules/_root.md` | `00dda4d26cc939632b7414dfeac146bc81cdb07f6a16cc88b6e3cf9aa26769b7` |
| `.devtools/components/modules/skills.md` | `f79d29627ac4303b115b96fd33dd1ba9813fd5fa1310107e1169b1542c11c018` |
| `devtools/PLUGIN_VERSION` | `8dac04ed095a93b566f2817709084d1edff1cf338a57d2793c456e575b3aba73` |
| `devtools/ci_local.sh` | `1e3b44bcbf6a2b5ef87a456ab25d6197e0ac4a543dbf50eed9222cfedb278cc7` |
| `devtools/plugin_parity.py` | `d3fc63b59bbd6975c189618974ccdf44fed45f6fbd85f97067ff384693682fbf` |
| `devtools/release_plugins.py` | `901fbc7c8f14ac3746417896f2b4b86e5eb0bdf81cb523f18aac6727c51537d8` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `f192677a0cc5bc41336ed6420ded53e16327d81add1f4a28d81dc7ce83980c0c` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `b30a7c02a1d591aee5be2f949e54454821dca93ff038322467f665d1bcd6ceb0` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `943668a3d2e278ee103aeb476292e6fef12e87935ca1a7b0a435e88723831450` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `b30a7c02a1d591aee5be2f949e54454821dca93ff038322467f665d1bcd6ceb0` |
| `skills/coders/scripts/usage_accounting.py` | `b30a7c02a1d591aee5be2f949e54454821dca93ff038322467f665d1bcd6ceb0` |
| `tests/test_usage_capture.py` | `78fdd4b24f41b9b5488517f2f3737da9ac52278307b33952e87fc2e2c3ad4628` |
| `tests/test_usage_reporting.py` | `6da582622d2c202fbc59d0ade319c0e9f13d53fccd7c995490388cdf530c9d2d` |
| `.planning/milestones/desktop-usage-capture/evidence/phase-3/capture.json` | `8584348773c79d1454b9fb5a9dcc33bdfe9ae9fa86005d459933c9bbb451610f` |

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
