# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the reporting hook still assign an observation to the wrong unit or violate the approved phase 1 contract? Treat the owner amendment for Claude output in phase-1-spec.md as controlling. Legacy binding transitions and review semantics belong to phases 2 and 3. Use read-only inspection, no additional tests or network. Check actual consumers, both installed providers, GND mutations, reach evidence and regressions. Keep this review limited to the approved phase. Give each finding a unique F1. or F2. on its own line with reproduction and impact. End with a single explicit verdict.

## The change under review

The work from `901b424b435684d9e2c6f0f1aa478eb061439419` to the working tree at `402d718b76d5`. Its diff is `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/diff.patch` | `327513f204ba1f3b199b69ad20f42fdd51b29f3b9daefee4f7f4a8acfb246fd6` |
| `.devtools/automatic-usage/model.orm.yaml` | `87bcd819dfb58350551f9fb92fc38cd54c132304418e38174580ae68748399fc` |
| `.devtools/components/COMPONENTS.md` | `5c5362d5ac244963142eb0726ddca2ef4ba5ab3cab01ddd3c020cde28c5ae9aa` |
| `.devtools/components/modules/skills.md` | `19b490c1e67682e6dab4d66c9a281adef76e17539c6ee1079c6fd3869ffb0478` |
| `.devtools/components/verification.json` | `859f1343c04f5f45e39e6f42ef3fa3175d0f75522b1d380411d98917c2fc6698` |
| `.devtools/reach-evidence.json` | `93b6957150a9a0558565e155fcf521b9e5dfc731bd174b939290355a328e6bc8` |
| `.planning/milestones/automatic-token-attribution/notes/auto-intake.md` | `9010c0bb512061a9855330d67ebdfb02bf633058902a32b326db0954edd6f8c9` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-REACH-START.json` | `0cdb3287f60c90c8cfedbc10bfdafe93b8510416a66424bcdd3dc10325d426bf` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-approval.json` | `24c7eb06ffe39af18cd91399bff027ee7524ac5810f83055fbd3529527c21b9b` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-first-replay.md` | `6fee8a3e6762710ba859a4f40583c2400da18047313f4b72be39273c0fa1e745` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-progress.json` | `3a61144f7458847264013da1c924ea8e4c2262303cd25637c6a2dc2384c04634` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-ruling.md` | `67154341c737cff00ac3840a8d12bbc98f78fc756b96f4afe4ed83cc346954f8` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-spec.md` | `fd71a5d9ebda18e13549e4341bfb06c792e43ef9358c8fd4a8effceb949e03ea` |
| `devtools/PLUGIN_VERSION` | `986489ec745f6b45b3e46d0c11e947631c79c6703097e1a5d25624b11a8bec60` |
| `docs/coders.html` | `4ca0e9acb0947db013a518236f1a4b5ffb391155b593262672a346f3d12cde5e` |
| `docs/token-accounting.html` | `cfb8014b026bd8ca1ee8f004322e43054c9ec6f0a14cb569b4247b237bee6f11` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `bac37bf8653718f346e12ff628649b51263bc44961571608a94ff7009c9aa83f` |
| `plugins/dvtm/skills/coders/SKILL.md` | `ca719fc1910e996527d82ba580a5e6fddc713b6de461fb0a77d91b671c593bb1` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `1cf7a3ee939cb946f035a8f8e4b83e3fe302d3dcc61b2e7e751806d8b40b2c1e` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `d5e488dd517f02c532ecd54c117a9ce3b3e48c12d3cef4a5643d69495a87fe7d` |
| `plugins/dvtp/skills/coders/SKILL.md` | `6a9f6cee056d473ccc740f126d90930f24e9feefb161a21edc20ec59d2b980bc` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `1cf7a3ee939cb946f035a8f8e4b83e3fe302d3dcc61b2e7e751806d8b40b2c1e` |
| `skills/coders/SKILL.md` | `2718fd9db966fa9292238bc3802686e08931bee99ea38a1f4823c86639f1330c` |
| `skills/coders/scripts/usage_capture.py` | `1cf7a3ee939cb946f035a8f8e4b83e3fe302d3dcc61b2e7e751806d8b40b2c1e` |
| `tests/fixtures/plugin-parity/documents.json` | `4c827df494ae9d2a6297eb1008ab5821052c51f97d313e83971bdfc6dcebd862` |
| `tests/test_plugins.py` | `b0f0ac8ef395efefe1d01668197a85f8649f08c6fb66dfcb4d2be94bd526a315` |
| `tests/test_usage_capture.py` | `ba504790dc24774ac3ce318d571f66550bac04a375e61052121b39911e71acd5` |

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

Form your initial opinion independently. Compare the diff with its approved baseline.
For each material new or changed decision, check the following evidence.

- GND-first. Name the decision owner and guarded rule for each changed public outcome.
  Trace facts to sources. Unless Legacy applies, compare the diff with the declarations
  even when checks are clean. Challenge a procedural claim. Flag an undeclared policy or
  ignored verdict with an input and consumer. For an external predicate, inspect the unsupported
  capability, input and result contracts, unavailable case, scoped ruling and regression.
- MVP-first. Identify the first real input, public action, expected output and checkpoint.
  Challenge each prerequisite with an omission result or a scoped constraint.
- Structured inputs. Follow the existing reader from source bytes to typed values
  and check each consumer for a second parse of rendered output.
- General repairs. State the failed invariant. Reproduce the original case, then vary
  a legal input with the model fixed. For a modeled decision, try a changed model
  with the original input fixed. Show which public result changes in each challenge.
- Reuse first. Name the existing component, the search or implementation evidence,
  and what the change reuses, adapts or adds.
- Executable evidence. Record independent expected and observed public outcomes for
  the allowed case, refusal and bypass control. Report missing proof, a second decision
  owner or a reproduced failure against the affected change in the existing ledger.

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
