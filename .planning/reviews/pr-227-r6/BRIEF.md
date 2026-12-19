# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this change do what it sets out to do for issue #226, and do the repairs for round pr-227-r5's findings F1 and F2 hold without breaking anything else?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. plan_obligations also takes the IDs of dvt-obligation lines in the reviewed draft that start in column one outside fences, under phase_tool.obligation_map's contract, each authorized in the stripped form a ledger cell is read in.
- C2. A declaration obligation_map would refuse, a non-string ID, or JSON too deep to decode authorizes no declared ID and raises nothing; fenced O-numbered rows authorize nothing.
- C3. status resolves obligations from the bytes the round read; when neither the brief's head nor the disk holds them it reports only that it cannot verify them.
- C4. The plugin parity catalog, CASE_SHA256 and the ci_local.sh and release_plugins.py pins match the reviewed reference docs and runner; plugin_parity.py exits 0.

## The change under review

Pull request #227, https://github.com/vasiloglou/dev-tools/pull/227, at head `cd20c78819724e8cca532a81e049a2cde862b1af` (base `58a3fd256f0412bcb2e2fcc71602900719f6383a`). Its diff is `.planning/reviews/pr-227-r6/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-227-r6/diff.patch` | `b741d22d83c3bfadc0ba69120d558e4a5acbe5b1f59b3c19e1d67ae45f29afa0` |
| `.planning/reviews/issue-226.md` | `033cb2ba47a5f9d1e1ed64da68b60658697a28963d8092985ff35f8693b2609e` |
| `.planning/reviews/pr-227-r5/review.md` | `1b653f60a28f762e35f518f3e03ed71e554740df92e07a98e89615f7c0068169` |
| `.planning/reviews/pr-227-r5/FINDINGS.md` | `1c479b8be49be95070375dc03bbc5e5ddb85393e249e530f3ea7db44796412ca` |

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
