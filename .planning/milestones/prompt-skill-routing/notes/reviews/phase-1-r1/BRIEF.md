# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this diff implement the approved phase 1 spec, and where can a legal hook event, journal state or setup input produce a wrong verdict, a refused or accepted declaration contrary to the spec, prompt text in the journal, or a broken setup, doctor or existing hook?

## The change under review

The work from `fee0a39fe8d50f2837f149bb1481215d0fe84729` to the working tree at `0ba249fbcf78`. Its diff is `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/diff.patch` | `8fe1a6b29f6e7c8fcdd5be0c70549dd7094f9191eb665f19f528f6bf063f014b` |
| `.devtools/components/COMPONENTS.md` | `b7f2957ec5988114dbdcb9aed481276920f46c2025f72522dcabeed674a97060` |
| `.devtools/components/decisions/26cec77083ca4cb49fb36f6a7017ffe6.json` | `5577d47a179dc17fe254addcd338480af720da135371668864d72caa259f33fa` |
| `.devtools/components/decisions/36a64799088d4e7088cc9fe91368df11.json` | `7eb079b0cc7b7ce227f9ff2fa471c2c7dd3b2d42747fba7caca349675c8fb85e` |
| `.devtools/components/decisions/6813b13f5d0c486c8f433b05d1fe6e96.json` | `2d049d5cfb9b11ad8d03e7a01972a9a4371f6db1df65070d7cb375ed9e9b6a06` |
| `.devtools/components/modules/skills.md` | `295f915eb7f128e7a73bc6dde8db93812963fabdf3644482bbe720640ed2f380` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `f549ed4d4aa8896c45b73adfe30b93e8fe6617eabedc91167561bddd736e3184` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `0158f5ddaaa014fd0a263dda4cca20953844639d421dd0d89df824717240fd98` |
| `.devtools/components/scope.json` | `ff99caf0e62896ef33f291ec54198cc54e3dd55d2f4565974e3379157bf6b927` |
| `.devtools/components/verification.json` | `689b6285758c683c26958bd051a6fa8bc0a234b3d5cbbb4d0378096f57fedf99` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-REACH-START.json` | `21b585c8fdf25a3aa4357ccc82229d99ef9546d37a8b32785afeda13048deb8e` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-approval.json` | `28ad766e46d866da58462e5af6193f1ae3d53b10013c5de3bcd93231f8099bd7` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-progress.json` | `28a42add648770547433d2433c122c1fa3043f6b44ba1f62236d621acaf665d6` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-ruling.md` | `371ae26bd4d94e0814920433f0e0b25264554a9106cb6ee97f95a495a94454fc` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-spec.md` | `770d39193864918229f062771066bfd652f7ed49d220d9ac92280ee64d1c46d1` |
| `devtools/PLUGIN_VERSION` | `79458421b78f328cd7bf764d6371cf80e237ce5702a16e1c01e59266ee900733` |
| `docs/adopt.html` | `013fb4e67d5d094f0fafbe5bb97a5b0f9c667b195ce09954eaacb0d556992083` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `ef20a4cc01068ac735a6fd498dcce821c42afdf65265dcce53b38633900b32e7` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `50cd5bccb7b6dba714b1ff0f3eca51a591362bd1517bc1a37099385156fa80e6` |
| `plugins/dvtm/skills/workflow-routing/scripts/hook_setup.py` | `01613a0f21ef55725fa550be8bab34a1dccfbff1dd3c47baebc59ad284f732dc` |
| `plugins/dvtm/skills/workflow-routing/scripts/prompt.py` | `9a71093cb4f99b74f376dfe9ff2d981310d154bb6f71988646ac0c98ad5f4c47` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `05bfa03712c0ea5dc5930bac13cc9b822afb59ed4c574febe8e6882947e49ae9` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `034cc63f334b552dc524c33cf5a6eaabb71061530f609df10a98da5d72c365cc` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `8837702cb4557df68e65988233fbe65fd53895b05b1009a338416a1df4e856d1` |
| `plugins/dvtp/skills/workflow-routing/scripts/hook_setup.py` | `01613a0f21ef55725fa550be8bab34a1dccfbff1dd3c47baebc59ad284f732dc` |
| `plugins/dvtp/skills/workflow-routing/scripts/prompt.py` | `9a71093cb4f99b74f376dfe9ff2d981310d154bb6f71988646ac0c98ad5f4c47` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `05bfa03712c0ea5dc5930bac13cc9b822afb59ed4c574febe8e6882947e49ae9` |
| `skills/workflow-routing/SKILL.md` | `344c9a713a2dae37a7c4b128dc362d1d853aabe5c9d7a5791ae1cb044f0c8542` |
| `skills/workflow-routing/scripts/hook_setup.py` | `01613a0f21ef55725fa550be8bab34a1dccfbff1dd3c47baebc59ad284f732dc` |
| `skills/workflow-routing/scripts/prompt.py` | `9a71093cb4f99b74f376dfe9ff2d981310d154bb6f71988646ac0c98ad5f4c47` |
| `skills/workflow-routing/scripts/setup.py` | `05bfa03712c0ea5dc5930bac13cc9b822afb59ed4c574febe8e6882947e49ae9` |
| `tests/test_workflow_routing_hooks.py` | `ca349a99c324717273ff55fdcb7e78ceda17f76a2b1fba199dc19302d768757f` |
| `tests/test_workflow_routing_setup.py` | `f9712b7ad5bd88b5139283070fce5efd9f389a871079c0d2df7e48c2be672088` |
| `tests/test_workflow_routing_turns.py` | `11884ab30c5c194f115a486b69199fe439a0c4e79d6e830a625250968a2c796c` |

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
