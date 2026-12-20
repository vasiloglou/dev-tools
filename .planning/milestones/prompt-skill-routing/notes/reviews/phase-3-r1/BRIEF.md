# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

After this diff, does every turn the live rehearsal ran get its intended verdict for the right reason: a Claude /skill prompt counted as use only when Claude Code really loaded that skill, never for Codex or a $skill prompt, the directive asking for a declaration in every turn without changing the route forms, and nothing about the prompt text reaching the journal?

## The change under review

The work from `967b380b` to the working tree at `e358657a68de`. Its diff is `.planning/milestones/prompt-skill-routing/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-3-r1/diff.patch` | `9f52a01b1015bf8affd16aa5930b9110a9c9b158e41dc7c9471d1435364a918b` |
| `.devtools/components/COMPONENTS.md` | `728add052ca3aca0ab0a8a9df7ba6477392f35af216aaf28c0d26aa247491872` |
| `.devtools/components/modules/skills.md` | `0af180afd287d68c019f9210094251b629f161881e29e5dd35edccd370aaff78` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `8a04699641b56976efc185bcf43be17e2643d67577499819608201756ee684c8` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `9fffb716428321cbc79e00a71401d27d25f800e878c1463026f0f9d0a98e1efb` |
| `.devtools/components/scope.json` | `d2dede27c2c502641064bde159d7129e7394da65c9ba81299c18e1f77cbd260e` |
| `.devtools/reach-evidence.json` | `6947c26cec5d25f46c5e0e7680ae1852fa005c55a13d2a170e0dc4aefc3c2059` |
| `.planning/milestones/prompt-skill-routing/notes/auto-intake.md` | `3cd231259d1d8649ebe9dff0af6d07f2b70102e33f6ca179186d554fe54b1133` |
| `docs/adopt.html` | `5f31cb524cc9dbefaa1221f08dee8b018ef302f3a3726ffb4085d32be0e6b162` |
| `plugins/dvtm/skills/workflow-routing/scripts/prompt.py` | `33d085a9ffd17d179148cc5276846f269651747ab9c9c4500af8a5798a3f567b` |
| `plugins/dvtp/skills/workflow-routing/scripts/prompt.py` | `33d085a9ffd17d179148cc5276846f269651747ab9c9c4500af8a5798a3f567b` |
| `skills/workflow-routing/scripts/prompt.py` | `33d085a9ffd17d179148cc5276846f269651747ab9c9c4500af8a5798a3f567b` |
| `tests/test_workflow_routing_turns.py` | `2b606bfe552a8ce38140207e41213bdfc5f7989347b3e140198486f863d676e4` |
| `.planning/milestones/prompt-skill-routing/notes/phase-3-spec.md` | `745d51795bcf4f1fc9be88765e25d4ab2f5cc43625d7a4620ab10ac3e366b16f` |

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
