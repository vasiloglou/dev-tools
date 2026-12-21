# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can any scope row, ruling or member change that the spec says must be refused (ambiguous_scope) be accepted by the new reader, and can scope-refresh write any file when its checks refuse, or leave a partial write after a failure?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A paths pin accepts byte edits only; adding, removing or renaming a member, any other pin value, or a pin on one side only is ambiguous_scope
- C2. scope-refresh writes nothing unless every check other than the inventory holds, and writes all files or none

## The change under review

The work from `b312457fa2974be89566363a3ee6a4d71a7d236a` to the working tree at `db938cbe5a33`. Its diff is `.planning/milestones/generated-scope-pins/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/generated-scope-pins/notes/reviews/phase-1-r1/diff.patch` | `4c4e9790429069d2462fb0dd64e6a4a023217ee3791dc0518cfdfe4a92f067f1` |
| `.devtools/components/COMPONENTS.md` | `29e452faaca173b58b4049da761d7a978ed716ac606559cf4e93108dc430830f` |
| `.devtools/components/modules/skills.md` | `09e2a96763934dff9291cda91d5812d2bf81f6d6c51988127c5d424d7ef78f4d` |
| `.devtools/components/scope-rulings/ci-local.json` | `52d4da4103d897c921d13e09ea657154ba6c9eab3eeceed308118d6a71dcd341` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `fee94a3ba63e17433f8ad4844e1cf511f7d154746d1dd529a91b639f9d053fe6` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `3530a4dfd54bed6cfde6a19ed208afcc179946a48027387fef2caf931e07274e` |
| `.devtools/components/scope.json` | `dd03819e3db2019855b5099be32ea797795094c31a7983be36001de2084b0121` |
| `.devtools/components/verification.json` | `670e35d68a260483426cd542477c1ce3d967ce4b27ddc5d40b52c96fe2a55a14` |
| `devtools/PLUGIN_VERSION` | `5c4a143e5b3305de27e0a1415e559b392899dedb99bc2f0d12286ac8e45b1a48` |
| `devtools/ci_local.sh` | `e7b7db2d734c95b5c19b34f295866b03d58962a34343ff86c5cc58d643e57c89` |
| `devtools/plugin_parity.py` | `435e44f2c82e7f7d934f283c96a126ce7d82780e4caf0c728352c24a6c153036` |
| `devtools/release_plugins.py` | `96620a84a9e6d0dc27bda4a4d64a6f3f6e485a264d78e86c171c4c3f280aeb69` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `343fc0bf38da3cff260ebcfad710a0264f5583852d0717ef405751b8d72cec72` |
| `plugins/dvtm/skills/components/references/build.md` | `ea0e0bcae64024b21cb961464514ec902216d151dbf0871f555061269e478f1f` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `07b6943f193b2693bec3a167f45ee644b7b76d91954ec9b144ecba9f376ea9e8` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `f8027d74c874ac0766d475f680b3ff67af7a41b1a3245ee9a4f88e485bc978ae` |
| `plugins/dvtp/skills/components/references/build.md` | `ea0e0bcae64024b21cb961464514ec902216d151dbf0871f555061269e478f1f` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `07b6943f193b2693bec3a167f45ee644b7b76d91954ec9b144ecba9f376ea9e8` |
| `skills/components/references/build.md` | `9248ef3504ad56d0ca9936c39a99395e8c659ddb012d476036f0d6d686820059` |
| `skills/components/scripts/components_index.py` | `07b6943f193b2693bec3a167f45ee644b7b76d91954ec9b144ecba9f376ea9e8` |
| `tests/fixtures/plugin-parity/cells.json` | `d049a7c94188c9ac40a79ac663aedd476ba0875be68905008cf09659e384bae5` |
| `tests/test_commit_checks.py` | `af18645461e00ebde65723d284d9fc6444fe112587d0335a034f7d099839468d` |
| `.planning/milestones/generated-scope-pins/notes/phase-1-spec.md` | `2a90a8d94d796487c41b770d931a2421b49a88d52a8ff6af2cb5640f2087fa99` |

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
