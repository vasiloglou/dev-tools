# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this diff move only plugins/dvtm and plugins/dvtp to the paths pin with correct digests and matching rulings, leave every other row content-pinned, and do CONTRIBUTING.md and docs/components.html now describe accurately when an approval is and is not needed (including ci_local.sh, scope-refresh and the routine proof regeneration the evidence records)? Is the evidence's reading of its own runs honest?

## The change under review

The work from `34e4d29ae1ee08f69c7cc473b0a11c486c1be51a` to the working tree at `cb6b55e3f711`. Its diff is `.planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/generated-scope-pins/notes/reviews/phase-3-r1/diff.patch` | `9ca2db4399f60be132ee6b183045dc78a086b3abcbff05b747cc42b0ea773ea7` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `48f204610134ca59c6fd5c953731f1fa8660c22307227884662c16c775b46a01` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `25c72f0d07f2853549f2fe1b3cc4e24f4809f2fe9c8c8b279e9068036b2d146c` |
| `.devtools/components/scope.json` | `773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e` |
| `.devtools/components/verification.json` | `0a59372bbb2454f0ea11eca8967984cd67ef41bbe730697be1cdac3dbb7342ce` |
| `.planning/milestones/generated-scope-pins/evidence/phase-3/scope-digest.md` | `8896f2fafb0cd9128d7b8eeb4ffe9652327a6784b4286ae11255d8ae1ae617d6` |
| `.planning/milestones/generated-scope-pins/notes/auto-intake.md` | `ece09023957ecffce909f996c36bd63a568565d39a1dc02bcebadb7c50a54127` |
| `.planning/milestones/generated-scope-pins/notes/phase-3-owner-waivers.md` | `6d7d48222e95ccd8da38ee731bdc45a238e941f0caf4eb50e5bf32531b001ef8` |
| `.planning/milestones/generated-scope-pins/notes/phase-3-reach-start.json` | `75f18db35afc862462289a3c178ec4a883a36c51dc459d82fd04cbe0e2244e49` |
| `.planning/milestones/generated-scope-pins/notes/phase-3-ruling.md` | `e9e310319078bb2f849bcbc4580750be77f6cbf61b072a10f4bbf822fb4b9c72` |
| `.planning/milestones/generated-scope-pins/notes/phase-3-spec.md` | `a62f210f57f5114e65c815c4321b70e3ea12f62c68958ede4255048d52a2275d` |
| `CONTRIBUTING.md` | `e0f3b70dd6918b66b86652b556767ad440f67f38e42512f5d2aabcc36bccbd48` |
| `docs/components.html` | `02c08bb729cd8e0bcfbea7d43d71f79a6b953369462928e4ca715587c1a1e7de` |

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
